"""Exceptions raised by the HabiTerre client, one per API failure the caller can act on."""

import httpx


class HabiTerreError(Exception):
    """Base error. `status_code` and `message` come from the API response."""

    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(f"{status_code}: {message}")
        self.status_code = status_code
        self.message = message


class ValidationFailed(HabiTerreError):
    """400: the order is invalid. `message` names each invalid value and where it is."""


class AuthError(HabiTerreError):
    """401 or 403: the credentials are wrong, expired, or not allowed to use this project."""


class OrderConflict(HabiTerreError):
    """409: the order is processing or finished, so it can no longer be updated or deleted."""


class QuotaExceeded(HabiTerreError):
    """429: the project has no quota left, or too many requests were sent."""


class OrderTimeout(Exception):
    """The order did not finish processing within the wait time."""


_ERRORS_BY_STATUS: dict[int, type[HabiTerreError]] = {
    400: ValidationFailed,
    401: AuthError,
    403: AuthError,
    409: OrderConflict,
    429: QuotaExceeded,
}


def raise_for_response(response: httpx.Response) -> None:
    """Raise the matching HabiTerreError if the response is not successful."""
    if response.is_success:
        return
    error_class = _ERRORS_BY_STATUS.get(response.status_code, HabiTerreError)
    raise error_class(response.status_code, _read_message(response))


def _read_message(response: httpx.Response) -> str:
    try:
        body = response.json()
    except ValueError:
        return response.text
    if isinstance(body, dict) and "message" in body:
        return str(body["message"])  # pyright: ignore[reportUnknownArgumentType]
    return response.text
