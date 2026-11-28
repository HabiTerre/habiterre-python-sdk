"""Turn field_records.csv + boundaries.geojson into a HabiTerre Inventory order.

Run:  uv run --all-extras python examples/csv-to-order/build_order.py [--validate]
--validate sends a dry run (needs HABITERRE_CLIENT_ID, HABITERRE_CLIENT_SECRET, HABITERRE_PROJECT_ID).
"""

import csv
import json
import os
import sys
from datetime import date, datetime
from pathlib import Path

from habiterre_sdk import Client, ValidationFailed
from habiterre_sdk.helpers import kg_per_ha_to_lbs_per_ac, liters_per_ha_to_gal_per_ac
from habiterre_sdk.helpers.geometry import to_field_wkt
from habiterre_sdk.models import (
    Crop,
    CropType,
    Fertilizer,
    FertilizerMethod,
    FertilizerProduct,
    FertilizerRate,
    FertilizerRateUnit,
    FertilizerType,
    InventoryField,
    InventoryOrder,
    Season,
    TerminationMethod,
    Tillage,
    TillageType,
    Yield,
    YieldUnit,
)

HERE = Path(__file__).parent
SOURCE_CRS = "EPSG:32616"
EXAMPLE_PROJECT_ID = "00000000-0000-0000-0000-000000000000"

# Mappings a person reviewed and approved. Anything not listed here stops the script instead of being guessed.
CROPS = {"corn": CropType.CORN, "soy beans": CropType.SOYBEANS, "alfafa": CropType.ALFALFA}
TERMINATION = {
    CropType.CORN: TerminationMethod.MECHANICAL_HARVEST__GRAIN,
    CropType.SOYBEANS: TerminationMethod.MECHANICAL_HARVEST__GRAIN,
    CropType.ALFALFA: TerminationMethod.MOWING,
}
TILLAGE = {"no-till": TillageType.NO_TILLAGE, "chisel plow": TillageType.MEDIUM_TILLAGE__5___10_IN_}
PRODUCTS = {"uan 32": FertilizerType.UAN_32, "potash": FertilizerType.POTASH}
METHODS = {"broadcast": FertilizerMethod.BROADCAST}
YIELD_UNITS = {"bu/a": YieldUnit.BU_AC, "bu/ac": YieldUnit.BU_AC}
RATE_CONVERSIONS = {
    "L/ha": (liters_per_ha_to_gal_per_ac, FertilizerRateUnit.GAL_AC),
    "kg/ha": (kg_per_ha_to_lbs_per_ac, FertilizerRateUnit.LBS_AC),
}


def parse_date(text: str) -> date:
    return datetime.strptime(text, "%m/%d/%Y").date()


def normalize_name(name: str) -> str:
    return name.strip().lower().replace(" ", "_")


def load_boundaries(path: Path) -> dict[str, str]:
    collection = json.loads(path.read_text())
    return {
        normalize_name(feature["properties"]["FIELD"]): to_field_wkt(feature["geometry"], source_crs=SOURCE_CRS)
        for feature in collection["features"]
    }


def build_crop(row: dict[str, str]) -> Crop:
    crop_type = CROPS[row["Crop"].strip().lower()]
    crop_yield = Yield(unit=YIELD_UNITS[row["Yield Unit"]], value=float(row["Yield"])) if row["Yield"] else None
    return Crop(
        year=int(row["Year"]),
        type=crop_type,
        season=Season.SUMMER,
        termination_method=TERMINATION[crop_type],
        planting_date=parse_date(row["Planted"]),
        termination_date=parse_date(row["Harvested"]) if row["Harvested"] else None,
        yield_=crop_yield,
    )


def build_tillage(row: dict[str, str]) -> list[Tillage]:
    if not row["Tillage"]:
        return []
    return [Tillage(date=parse_date(row["Tillage Date"]), type=TILLAGE[row["Tillage"].strip().lower()])]


def build_fertilizer(row: dict[str, str]) -> list[Fertilizer]:
    if not row["Product"]:
        return []
    convert, unit = RATE_CONVERSIONS[row["Rate Unit"]]
    product = FertilizerProduct(
        type=PRODUCTS[row["Product"].strip().lower()],
        rate=FertilizerRate(unit=unit, value=round(convert(float(row["Rate"])), 2)),
    )
    return [
        Fertilizer(
            date=parse_date(row["Applied"]),
            method=METHODS[row["Method"].strip().lower()],
            inhibitor=False,
            types=[product],
        )
    ]


def build_order(project_id: str) -> InventoryOrder:
    boundaries = load_boundaries(HERE / "boundaries.geojson")
    with (HERE / "field_records.csv").open(newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))
    missing = [row["Field Name"] for row in rows if normalize_name(row["Field Name"]) not in boundaries]
    if missing:
        raise SystemExit(f"No boundary for: {', '.join(missing)}")
    fields = [
        InventoryField(
            user_fid=normalize_name(row["Field Name"]),
            geometry=boundaries[normalize_name(row["Field Name"])],
            crop=[build_crop(row)],
            tillage=build_tillage(row),
            fertilizer=build_fertilizer(row),
        )
        for row in rows
    ]
    return InventoryOrder(project_id=project_id, name="CSV example 2025", fields=fields)


def main() -> None:
    order = build_order(os.environ.get("HABITERRE_PROJECT_ID", EXAMPLE_PROJECT_ID))
    (HERE / "order.json").write_text(order.model_dump_json(by_alias=True, exclude_none=True, indent=2) + "\n")
    print(f"Wrote order.json with {len(order.fields)} fields")
    if "--validate" not in sys.argv:
        return
    with Client() as client:
        try:
            print(client.validate_order(order))
        except ValidationFailed as error:
            raise SystemExit(f"Dry run failed: {error.message}") from error


if __name__ == "__main__":
    main()
