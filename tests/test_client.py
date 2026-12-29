import json

import httpx
import pytest
import respx

from habiterre_sdk import AsyncClient, Client, Credentials, OrderConflict, QuotaExceeded, ValidationFailed
from habiterre_sdk.models import InventoryOrder

BASE_URL = "https://api.test"
TOKEN_RESPONSE = {"access_token": "token-123", "expires_in": 3600, "token_type": "Bearer"}
DRY_RUN_RESPONSE = {"valid": True, "field_count": 1, "total_acreage": 79.42}
CREATED_RESPONSE = {
    "data": {
        "order_id": "00000000-0000-0000-0000-000000000002",
        "project_id": "00000000-0000-0000-0000-000000000001",
        "status": "ORDER_SUBMITTED",
        "fields": [{"user_fid": "field-001"}],
    },
    "metadata": {"version": "v1.0.0"},
}


def _client(credentials: Credentials) -> Client:
    return Client(credentials, http_client=httpx.Client(base_url=BASE_URL))


@respx.mock
def test_validate_order_sends_dry_run_with_bearer_token(
    credentials: Credentials, inventory_order: InventoryOrder
) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_orders = respx.post(f"{BASE_URL}/orders").respond(json=DRY_RUN_RESPONSE)
    actual_result = _client(credentials).validate_order(inventory_order)
    actual_request = mock_orders.calls.last.request
    assert actual_result.valid is True
    assert actual_request.url.params["dry_run"] == "true"
    assert actual_request.headers["Authorization"] == "Bearer token-123"
    assert json.loads(actual_request.content)["fields"][0]["user_fid"] == "field-001"


@respx.mock
def test_create_order_returns_submitted_order_without_dry_run(
    credentials: Credentials, inventory_order: InventoryOrder
) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_orders = respx.post(f"{BASE_URL}/orders").respond(201, json=CREATED_RESPONSE)
    actual_order = _client(credentials).create_order(inventory_order)
    assert actual_order.order_id == CREATED_RESPONSE["data"]["order_id"]
    assert actual_order.fields[0].user_fid == "field-001"
    assert "field_id" not in actual_order.fields[0].model_dump()
    assert "dry_run" not in mock_orders.calls.last.request.url.params


@respx.mock
def test_create_order_sends_and_returns_grower_id(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    order_body = inventory_order.model_dump(mode="json")
    order_body["fields"][0]["grower_id"] = "grower-001"
    order_with_grower = InventoryOrder.model_validate(order_body)
    response_with_grower = json.loads(json.dumps(CREATED_RESPONSE))
    response_with_grower["data"]["fields"][0]["grower_id"] = "grower-001"
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_orders = respx.post(f"{BASE_URL}/orders").respond(201, json=response_with_grower)
    actual_order = _client(credentials).create_order(order_with_grower)
    assert json.loads(mock_orders.calls.last.request.content)["fields"][0]["grower_id"] == "grower-001"
    assert actual_order.fields[0].grower_id == "grower-001"


@respx.mock
def test_create_order_ignores_internal_field_id(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    response_with_internal_id = json.loads(json.dumps(CREATED_RESPONSE))
    response_with_internal_id["data"]["fields"][0]["field_id"] = "00000000-0000-0000-0000-000000000003"
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(201, json=response_with_internal_id)
    actual_order = _client(credentials).create_order(inventory_order)
    assert actual_order.fields[0].user_fid == "field-001"
    assert "field_id" not in actual_order.fields[0].model_dump()


@respx.mock
def test_token_is_reused_between_calls(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    mock_token = respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(json=DRY_RUN_RESPONSE)
    input_client = _client(credentials)
    input_client.validate_order(inventory_order)
    input_client.validate_order(inventory_order)
    assert mock_token.call_count == 1


@respx.mock
def test_400_raises_validation_failed_with_message(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    expected_message = "{'fields': {0: {'crop': {0: {'year': ['Missing data for required field.']}}}}}"
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(400, json={"message": expected_message})
    with pytest.raises(ValidationFailed) as actual_error:
        _client(credentials).validate_order(inventory_order)
    assert actual_error.value.message == expected_message


@respx.mock
def test_429_raises_quota_exceeded(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(429, json={"message": "Quota limit exceeded"})
    with pytest.raises(QuotaExceeded):
        _client(credentials).create_order(inventory_order)


@respx.mock
def test_wait_for_order_returns_once_finished(credentials: Credentials) -> None:
    order_id = "abc"
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_order = respx.get(f"{BASE_URL}/orders/{order_id}").mock(
        side_effect=[
            httpx.Response(200, json={"data": {"status": "ORDER_SUBMITTED"}}),
            httpx.Response(200, json={"data": {"status": "ORDER_PROCESSING"}}),
            httpx.Response(200, json={"data": {"status": "ORDER_FINISHED"}}),
        ]
    )
    actual_order = _client(credentials).wait_for_order(order_id, poll_interval=0)
    assert actual_order["data"]["status"] == "ORDER_FINISHED"
    assert mock_order.call_count == 3


@respx.mock
def test_report_sends_comma_separated_user_fids(credentials: Credentials) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_report = respx.get(f"{BASE_URL}/reports/ecosys/abc").respond(json={"data": {}})
    _client(credentials).get_ecosys_report("abc", user_fids=["f1", "f2"])
    assert mock_report.calls.last.request.url.params["user_fid"] == "f1,f2"


def test_credentials_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HABITERRE_CLIENT_ID", "env-id")
    monkeypatch.setenv("HABITERRE_CLIENT_SECRET", "env-secret")
    assert Credentials.from_env() == Credentials(client_id="env-id", client_secret="env-secret")


@respx.mock
async def test_async_validate_order(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(json=DRY_RUN_RESPONSE)
    async with AsyncClient(credentials, http_client=httpx.AsyncClient(base_url=BASE_URL)) as input_client:
        actual_result = await input_client.validate_order(inventory_order)
    assert actual_result.field_count == 1


@respx.mock
def test_update_order_puts_to_order_url(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    order_id = CREATED_RESPONSE["data"]["order_id"]
    mock_put = respx.put(f"{BASE_URL}/orders/{order_id}").respond(json=CREATED_RESPONSE)
    actual_order = _client(credentials).update_order(order_id, inventory_order)
    assert actual_order.order_id == order_id
    assert "dry_run" not in mock_put.calls.last.request.url.params


@respx.mock
def test_update_order_409_raises_order_conflict(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.put(f"{BASE_URL}/orders/abc").respond(409, json={"message": "Order abc has status ORDER_FINISHED"})
    with pytest.raises(OrderConflict):
        _client(credentials).update_order("abc", inventory_order)


@respx.mock
def test_get_field_boundary_sends_project_header_and_coordinates(credentials: Credentials) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    mock_boundary = respx.get(f"{BASE_URL}/field_boundaries").respond(json={"geometry": "POLYGON((...))"})
    actual_boundary = _client(credentials).get_field_boundary("project-1", latitude=40.53223, longitude=-90.0851)
    actual_request = mock_boundary.calls.last.request
    assert actual_boundary == {"geometry": "POLYGON((...))"}
    assert actual_request.headers["project_id"] == "project-1"
    assert actual_request.url.params["latitude"] == "40.53223"
    assert actual_request.url.params["longitude"] == "-90.0851"


def test_credentials_repr_hides_secret(credentials: Credentials) -> None:
    assert credentials.client_secret not in repr(credentials)


def test_client_rejects_non_https_base_url(credentials: Credentials) -> None:
    with pytest.raises(ValueError, match="https"):
        Client(credentials, base_url="http://api.habiterre.com")


def test_async_client_rejects_non_https_http_client(credentials: Credentials) -> None:
    with pytest.raises(ValueError, match="https"):
        AsyncClient(credentials, http_client=httpx.AsyncClient(base_url="http://localhost:8000"))


def test_client_allows_http_when_explicitly_enabled(credentials: Credentials) -> None:
    Client(credentials, base_url="http://localhost:8000", allow_insecure_http=True).close()


@respx.mock
def test_access_token_is_not_shown_in_repr(credentials: Credentials, inventory_order: InventoryOrder) -> None:
    respx.post(f"{BASE_URL}/oauth2/token").respond(json=TOKEN_RESPONSE)
    respx.post(f"{BASE_URL}/orders").respond(json=DRY_RUN_RESPONSE)
    input_client = _client(credentials)
    input_client.validate_order(inventory_order)
    assert TOKEN_RESPONSE["access_token"] not in repr(input_client._token)  # pyright: ignore[reportPrivateUsage]
