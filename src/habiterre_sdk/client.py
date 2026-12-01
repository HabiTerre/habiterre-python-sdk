"""Sync and async HTTP clients for the HabiTerre API."""

import asyncio
import os
import time
from dataclasses import dataclass, field
from typing import Any, Self

import httpx

from habiterre_sdk.errors import OrderTimeout, raise_for_response
from habiterre_sdk.models import DryRunResult, Order, SubmittedOrder

DEFAULT_BASE_URL = "https://api.habiterre.com"
DEFAULT_TIMEOUT_SECONDS = 60.0
DEFAULT_TOKEN_LIFETIME_SECONDS = 3600
TOKEN_REFRESH_MARGIN_SECONDS = 60
DEFAULT_POLL_INTERVAL_SECONDS = 60.0
DEFAULT_WAIT_TIMEOUT_SECONDS = 6 * 3600.0
CLIENT_ID_ENV = "HABITERRE_CLIENT_ID"
CLIENT_SECRET_ENV = "HABITERRE_CLIENT_SECRET"
FINISHED_STATUS = "ORDER_FINISHED"

JsonObject = dict[str, Any]


@dataclass(frozen=True)
class Credentials:
    client_id: str
    client_secret: str = field(repr=False)

    @classmethod
    def from_env(cls) -> Self:
        """Read credentials from HABITERRE_CLIENT_ID and HABITERRE_CLIENT_SECRET."""
        return cls(client_id=os.environ[CLIENT_ID_ENV], client_secret=os.environ[CLIENT_SECRET_ENV])


@dataclass
class _Token:
    value: str = field(default="", repr=False)
    expires_at: float = 0.0

    def is_valid(self) -> bool:
        return bool(self.value) and time.monotonic() < self.expires_at - TOKEN_REFRESH_MARGIN_SECONDS

    def update(self, response: httpx.Response) -> None:
        raise_for_response(response)
        body: JsonObject = response.json()
        self.value = body["access_token"]
        self.expires_at = time.monotonic() + float(body.get("expires_in", DEFAULT_TOKEN_LIFETIME_SECONDS))


def _require_https(base_url: httpx.URL, allow_insecure_http: bool) -> None:
    if base_url.scheme != "https" and not allow_insecure_http:
        raise ValueError(
            f"base_url must use https; credentials and tokens are sent to it (got {base_url.scheme}://). "
            "Pass allow_insecure_http=True only for local test servers."
        )


def _token_request(credentials: Credentials) -> dict[str, Any]:
    return {
        "url": "/oauth2/token",
        "data": {
            "grant_type": "client_credentials",
            "client_id": credentials.client_id,
            "client_secret": credentials.client_secret,
        },
    }


def _order_request(order: Order, *, dry_run: bool, url: str = "/orders") -> dict[str, Any]:
    return {
        "url": url,
        "params": {"dry_run": "true"} if dry_run else None,
        "content": order.model_dump_json(by_alias=True, exclude_none=True),
        "headers": {"Content-Type": "application/json"},
    }


def _field_boundary_request(project_id: str, latitude: float, longitude: float) -> dict[str, Any]:
    return {
        "url": "/field_boundaries",
        "params": {"latitude": str(latitude), "longitude": str(longitude)},
        "headers": {"project_id": project_id},
    }


def _report_params(user_fids: list[str] | None) -> dict[str, str] | None:
    return {"user_fid": ",".join(user_fids)} if user_fids else None


def _read_json(response: httpx.Response) -> JsonObject:
    raise_for_response(response)
    return response.json()


def _read_submitted_order(response: httpx.Response) -> SubmittedOrder:
    return SubmittedOrder.model_validate(_read_json(response)["data"])


def _read_dry_run(response: httpx.Response) -> DryRunResult:
    return DryRunResult.model_validate(_read_json(response))


def _order_status(order: JsonObject) -> str:
    return str(order.get("data", order).get("status", ""))


class Client:
    """Synchronous HabiTerre API client. Fetches and refreshes the OAuth2 token automatically."""

    def __init__(
        self,
        credentials: Credentials | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        http_client: httpx.Client | None = None,
        allow_insecure_http: bool = False,
    ) -> None:
        self._credentials = credentials or Credentials.from_env()
        self._http = http_client or httpx.Client(base_url=base_url, timeout=timeout)
        _require_https(self._http.base_url, allow_insecure_http)
        self._token = _Token()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def close(self) -> None:
        self._http.close()

    def validate_order(self, order: Order) -> DryRunResult:
        """Dry run: validate the order on the server without creating it or using quota."""
        return _read_dry_run(self._send("POST", **_order_request(order, dry_run=True)))

    def create_order(self, order: Order) -> SubmittedOrder:
        """Submit the order. Run validate_order first; this call uses quota."""
        return _read_submitted_order(self._send("POST", **_order_request(order, dry_run=False)))

    def update_order(self, order_id: str, order: Order) -> SubmittedOrder:
        """Replace an order that is still ORDER_SUBMITTED. Raises OrderConflict once it is processing or finished."""
        request = _order_request(order, dry_run=False, url=f"/orders/{order_id}")
        return _read_submitted_order(self._send("PUT", **request))

    def get_order(self, order_id: str) -> JsonObject:
        return _read_json(self._send("GET", url=f"/orders/{order_id}"))

    def delete_order(self, order_id: str) -> None:
        """Delete an order and return its quota. Raises OrderConflict once it is processing or finished."""
        raise_for_response(self._send("DELETE", url=f"/orders/{order_id}"))

    def wait_for_order(
        self,
        order_id: str,
        *,
        poll_interval: float = DEFAULT_POLL_INTERVAL_SECONDS,
        timeout: float = DEFAULT_WAIT_TIMEOUT_SECONDS,
    ) -> JsonObject:
        """Poll until the order is ORDER_FINISHED (reports are ready), then return it. Raises OrderTimeout."""
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            order = self.get_order(order_id)
            if _order_status(order) == FINISHED_STATUS:
                return order
            time.sleep(poll_interval)
        raise OrderTimeout(f"Order {order_id} was not {FINISHED_STATUS} after {timeout} seconds")

    def get_ecosys_report(self, order_id: str, user_fids: list[str] | None = None) -> JsonObject:
        return _read_json(self._send("GET", url=f"/reports/ecosys/{order_id}", params=_report_params(user_fids)))

    def get_comet_planner_report(self, order_id: str, user_fids: list[str] | None = None) -> JsonObject:
        url = f"/reports/comet-planner/{order_id}"
        return _read_json(self._send("GET", url=url, params=_report_params(user_fids)))

    def get_field_boundary(self, project_id: str, latitude: float, longitude: float) -> JsonObject:
        """Return the field boundary on file at a point. Each lookup uses field boundary quota."""
        return _read_json(self._send("GET", **_field_boundary_request(project_id, latitude, longitude)))

    def _send(self, method: str, **request: Any) -> httpx.Response:
        if not self._token.is_valid():
            self._token.update(self._http.post(**_token_request(self._credentials)))
        headers = {**request.pop("headers", {}), "Authorization": f"Bearer {self._token.value}"}
        return self._http.request(method, headers=headers, **request)


class AsyncClient:
    """Asynchronous HabiTerre API client with the same methods as Client."""

    def __init__(
        self,
        credentials: Credentials | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        http_client: httpx.AsyncClient | None = None,
        allow_insecure_http: bool = False,
    ) -> None:
        self._credentials = credentials or Credentials.from_env()
        self._http = http_client or httpx.AsyncClient(base_url=base_url, timeout=timeout)
        _require_https(self._http.base_url, allow_insecure_http)
        self._token = _Token()
        self._token_lock = asyncio.Lock()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()

    async def close(self) -> None:
        await self._http.aclose()

    async def validate_order(self, order: Order) -> DryRunResult:
        """Dry run: validate the order on the server without creating it or using quota."""
        return _read_dry_run(await self._send("POST", **_order_request(order, dry_run=True)))

    async def create_order(self, order: Order) -> SubmittedOrder:
        """Submit the order. Run validate_order first; this call uses quota."""
        return _read_submitted_order(await self._send("POST", **_order_request(order, dry_run=False)))

    async def update_order(self, order_id: str, order: Order) -> SubmittedOrder:
        """Replace an order that is still ORDER_SUBMITTED. Raises OrderConflict once it is processing or finished."""
        request = _order_request(order, dry_run=False, url=f"/orders/{order_id}")
        return _read_submitted_order(await self._send("PUT", **request))

    async def get_order(self, order_id: str) -> JsonObject:
        return _read_json(await self._send("GET", url=f"/orders/{order_id}"))

    async def delete_order(self, order_id: str) -> None:
        """Delete an order and return its quota. Raises OrderConflict once it is processing or finished."""
        raise_for_response(await self._send("DELETE", url=f"/orders/{order_id}"))

    async def wait_for_order(
        self,
        order_id: str,
        *,
        poll_interval: float = DEFAULT_POLL_INTERVAL_SECONDS,
        timeout: float = DEFAULT_WAIT_TIMEOUT_SECONDS,
    ) -> JsonObject:
        """Poll until the order is ORDER_FINISHED (reports are ready), then return it. Raises OrderTimeout."""
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            order = await self.get_order(order_id)
            if _order_status(order) == FINISHED_STATUS:
                return order
            await asyncio.sleep(poll_interval)
        raise OrderTimeout(f"Order {order_id} was not {FINISHED_STATUS} after {timeout} seconds")

    async def get_ecosys_report(self, order_id: str, user_fids: list[str] | None = None) -> JsonObject:
        url = f"/reports/ecosys/{order_id}"
        return _read_json(await self._send("GET", url=url, params=_report_params(user_fids)))

    async def get_comet_planner_report(self, order_id: str, user_fids: list[str] | None = None) -> JsonObject:
        url = f"/reports/comet-planner/{order_id}"
        return _read_json(await self._send("GET", url=url, params=_report_params(user_fids)))

    async def get_field_boundary(self, project_id: str, latitude: float, longitude: float) -> JsonObject:
        """Return the field boundary on file at a point. Each lookup uses field boundary quota."""
        return _read_json(await self._send("GET", **_field_boundary_request(project_id, latitude, longitude)))

    async def _send(self, method: str, **request: Any) -> httpx.Response:
        async with self._token_lock:
            if not self._token.is_valid():
                self._token.update(await self._http.post(**_token_request(self._credentials)))
        headers = {**request.pop("headers", {}), "Authorization": f"Bearer {self._token.value}"}
        return await self._http.request(method, headers=headers, **request)
