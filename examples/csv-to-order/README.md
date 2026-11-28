# Example: CSV to order

A worked example of turning typical farm records into a HabiTerre order. All data here is synthetic.

| File | What it is |
|---|---|
| `field_records.csv` | One row per field: inconsistent names, a misspelled crop, metric rates, US date format |
| `boundaries.geojson` | Field boundaries in UTM zone 16N (EPSG:32616), as many shapefile exports are |
| `build_order.py` | The script an AI assistant produced from the prompt below |
| `order.json` | The order the script writes |

## The prompt

> Read `field_records.csv` and `boundaries.geojson`, propose a mapping from each column to the habiterre_sdk order models as a table, and list any values that don't match an allowed value. Wait for me to confirm the mapping before writing code. Then build the order with habiterre_sdk and run `validate_order`. Never invent values, and ask me before calling `create_order`.

## The mapping it proposed (and we confirmed)

| CSV | Order field | Transformation |
|---|---|---|
| `Field Name` | `user_fid`, and the boundary match | Lower-cased, spaces to `_` (`North Farm` → `north_farm`) |
| boundary `geometry` | `geometry` | `to_field_wkt(..., source_crs="EPSG:32616")` |
| `Crop` | `crop[].type` | `corn` → `Corn`, `Soy beans` → `Soybeans`, `Alfafa` → `Alfalfa` |
| (none) | `crop[].termination_method` | Grain harvest for corn and soybeans, mowing for alfalfa (confirmed with grower) |
| `Planted`, `Harvested` | `planting_date`, `termination_date` | `MM/DD/YYYY` → `YYYY-MM-DD` |
| `Yield`, `Yield Unit` | `crop[].yield` | `bu/a` → `bu/ac`; left out when blank |
| `Tillage` | `tillage[].type` | `No-till` → `No tillage`, `Chisel plow` → `Medium tillage (5 - 10 in)` (confirmed with grower) |
| `Product`, `Rate`, `Rate Unit` | `fertilizer[].types[]` | `UAN 32` → `UAN-32` at 280 L/ha → 29.93 gal/ac; `Potash` at 120 kg/ha → 107.06 lbs/ac |
| `Method` | `fertilizer[].method` | `broadcast` → `Broadcast` |

Values the assistant could not map on its own (season, termination method, the chisel plow depth) were asked, not guessed.

## Run it

```bash
uv run --all-extras python examples/csv-to-order/build_order.py              # writes order.json
uv run --all-extras python examples/csv-to-order/build_order.py --validate   # also runs the dry run
```

`--validate` needs `HABITERRE_CLIENT_ID`, `HABITERRE_CLIENT_SECRET` and `HABITERRE_PROJECT_ID`. A passing dry run returns `DryRunResult(valid=True, field_count=3, total_acreage=...)`; a failing one prints the API's error, which names the field to fix.
