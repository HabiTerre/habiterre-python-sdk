# HabiTerre Python SDK

Typed Python client for the [HabiTerre API](https://developers.habiterre.com). Build GHG quantification orders from your own data, validate them with a dry run, submit them, and fetch reports.

- Python 3.11+
- Pydantic v2 models generated from the public OpenAPI spec, so every allowed value (crops, fertilizers, tillage types, units) is an enum and typos fail before anything is sent.
- Sync (`Client`) and async (`AsyncClient`) clients on httpx, with automatic OAuth2 token refresh.

## Install

```bash
pip install "habiterre-sdk @ git+https://github.com/HabiTerre/habiterre-python-sdk@v0.1.0"

# With geometry helpers (reprojection, GeoJSON/shapefile geometry to WKT):
pip install "habiterre-sdk[geo] @ git+https://github.com/HabiTerre/habiterre-python-sdk@v0.1.0"
```

## Quickstart

Your HabiTerre contact sends you a `client_id`, a `client_secret`, a `project_id` and a summary of your project settings (type, project year, country, quotas). See [Your project](https://developers.habiterre.com/#tag/Get-started) for what each setting means for your orders.

Set your credentials as environment variables (never hard-code them):

```bash
export HABITERRE_CLIENT_ID=...
export HABITERRE_CLIENT_SECRET=...
```

Your credentials and access token are sent to `base_url` (default `https://api.habiterre.com`). Only point it at a host you trust; the client refuses non-HTTPS URLs. Avoid HTTP debug logging or httpx event hooks that log request bodies, since the token request contains your client secret.

```python
from habiterre_sdk import Client, ValidationFailed
from habiterre_sdk.models import (
    Crop,
    CropType,
    InventoryField,
    InventoryOrder,
    Season,
    TerminationMethod,
    Tillage,
    TillageType,
)

order = InventoryOrder(
    project_id="<your project id>",
    name="Spring 2025 baseline",
    fields=[
        InventoryField(
            user_fid="field-001",
            geometry="POLYGON((-89.2472 40.4675,-89.2519 40.4674,-89.2519 40.4710,-89.2472 40.4710,-89.2472 40.4675))",
            crop=[
                Crop(
                    year=2025,
                    type=CropType.CORN,
                    season=Season.SUMMER,
                    termination_method=TerminationMethod.MECHANICAL_HARVEST__GRAIN,
                )
            ],
            tillage=[Tillage(date="2025-10-20", type=TillageType.NO_TILLAGE)],
        )
    ],
)

with Client() as client:  # reads HABITERRE_CLIENT_ID / HABITERRE_CLIENT_SECRET
    try:
        result = client.validate_order(order)  # POST /orders?dry_run=true: nothing is created or charged
        print(result.field_count, result.total_acreage)
    except ValidationFailed as error:
        print(error.message)  # keyed by field path, e.g. {'fields': {0: {'crop': {0: {'year': [...]}}}}}

    submitted = client.create_order(order)  # the real submission
    client.wait_for_order(submitted.order_id)
    report = client.get_ecosys_report(submitted.order_id)
```

## Helpers

| Helper | Use |
|--------|-----|
| `to_field_wkt(geometry, source_crs=...)` | WKT, GeoJSON or shapely geometry in any CRS to a valid EPSG:4326 Polygon/MultiPolygon WKT (`geo` extra) |
| `to_point_wkt(longitude, latitude)` | Soil sample point WKT, longitude first (`geo` extra) |
| `kg_per_ha_to_lbs_per_ac`, `liters_per_ha_to_gal_per_ac`, `tonnes_per_ha_to_tons_per_ac` | Metric to the US units the API accepts |
| `chunk_fields(fields)` | Split large field lists into orders of at most 1000 fields |

## Errors

| Exception | HTTP status |
|-----------|-------------|
| `ValidationFailed` | 400: the message names the invalid field and the accepted values or range |
| `AuthError` | 401 / 403 |
| `OrderConflict` | 409: the order is processing or finished, so it can't be updated or deleted |
| `QuotaExceeded` | 429 |
| `HabiTerreError` | Any other non-2xx (base class of all of the above) |

## Using an AI coding tool

Point your assistant at this README and https://developers.habiterre.com/llms.txt. A good starting prompt:

> Read my CSV and boundary file, map each column to the habiterre_sdk models, build the order, and run `validate_order`. Fix only the fields named in any error, never invent values, and ask me before calling `create_order`.

See [examples/csv-to-order](examples/csv-to-order) for a full CSV + boundary file to order walkthrough.

## Development

```bash
uv sync --all-extras
uv run ruff check . && uv run pyright && uv run pytest
./scripts/update_spec.sh   # pull the latest published spec and regenerate models
```

`src/habiterre_sdk/models/_generated.py` is generated. Do not edit it by hand; CI fails if it does not match `spec/openapi.json`.
