import json

import pytest
from pydantic import ValidationError

from habiterre_sdk.models import Crop, InventoryOrder, Yield, YieldUnit


def test_order_serializes_yield_with_api_name(inventory_order: InventoryOrder) -> None:
    input_crop = inventory_order.fields[0].crop[0].model_copy(update={"yield_": Yield(unit=YieldUnit.BU_AC, value=210)})
    actual_json = json.loads(input_crop.model_dump_json(by_alias=True, exclude_none=True))
    assert actual_json["yield"] == {"unit": "bu/ac", "value": 210}
    assert "yield_" not in actual_json


def test_order_dump_uses_exact_enum_strings(inventory_order: InventoryOrder) -> None:
    actual_json = json.loads(inventory_order.model_dump_json(by_alias=True, exclude_none=True))
    actual_field = actual_json["fields"][0]
    assert actual_field["crop"][0]["type"] == "Corn"
    assert actual_field["crop"][0]["termination_method"] == "Mechanical harvest; grain"
    assert actual_field["tillage"][0]["type"] == "No tillage"


def test_crop_rejects_unknown_crop_type() -> None:
    input_crop = {"year": 2025, "type": "Alfafa", "season": "Summer", "termination_method": "Grazing"}
    with pytest.raises(ValidationError):
        Crop.model_validate(input_crop)


def test_crop_rejects_unknown_keys() -> None:
    input_crop = {
        "year": 2025,
        "type": "Corn",
        "season": "Summer",
        "termination_method": "Grazing",
        "variety": "P1197",
    }
    with pytest.raises(ValidationError):
        Crop.model_validate(input_crop)


def test_crop_rejects_unknown_season() -> None:
    input_crop = {"year": 2025, "type": "Corn", "season": "Spring", "termination_method": "Grazing"}
    with pytest.raises(ValidationError):
        Crop.model_validate(input_crop)


def test_fertilizer_rate_rejects_negative_value() -> None:
    from habiterre_sdk.models import FertilizerRate

    with pytest.raises(ValidationError):
        FertilizerRate.model_validate({"unit": "lbs/ac", "value": -1})


def test_raw_type_is_optional_and_kept_on_stored_records() -> None:
    from habiterre_sdk.models import Fertilizer, FertilizerProduct, Manure, Tillage

    product = FertilizerProduct.model_validate(
        {
            "type": "Custom Blend (solid)",
            "rate": {"unit": "lbs/ac", "value": 40},
            "n_rate": {"unit": "lbs/ac", "value": 4.4},
            "p_rate": {"unit": "lbs/ac", "value": 20.8},
            "k_rate": {"unit": "lbs/ac", "value": 0},
            "raw_type": "ITAFOS (11-52-0)",
        }
    )
    tillage = Tillage.model_validate(
        {"date": "2026-05-01", "type": "Shallow tillage (1 - 4 in)", "raw_type": "Minimal Tillage"}
    )
    application = Fertilizer.model_validate(
        {
            "date": "2026-05-11",
            "method": "Banded",
            "inhibitor": False,
            "types": [product],
            "raw_type": "Side Band (At Seeding)",
        }
    )
    manure = Manure.model_validate(
        {
            "date": "2026-04-01",
            "form": "Dry",
            "animal_species": "Hogs",
            "rate": {"unit": "lbs/ac", "value": 1000},
            "raw_type": "Hog manure",
        }
    )
    assert product.raw_type == "ITAFOS (11-52-0)"
    assert tillage.raw_type == "Minimal Tillage"
    assert application.raw_type == "Side Band (At Seeding)"
    assert manure.raw_type == "Hog manure"
    assert "raw_type" not in Crop.model_fields


def test_raw_type_rejects_a_name_longer_than_the_stored_column() -> None:
    from habiterre_sdk.models import FertilizerProduct

    with pytest.raises(ValidationError):
        FertilizerProduct.model_validate(
            {
                "type": "Urea",
                "rate": {"unit": "lbs/ac", "value": 100},
                "raw_type": "x" * 256,
            }
        )
