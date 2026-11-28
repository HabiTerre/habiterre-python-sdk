import pytest

from habiterre_sdk import Credentials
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
)

TEST_PROJECT_ID = "00000000-0000-0000-0000-000000000001"
TEST_POLYGON = (
    "POLYGON((-89.2472 40.4675,-89.2519 40.4674,-89.2519 40.4710,-89.2488 40.4710,-89.2473 40.4710,-89.2472 40.4675))"
)


@pytest.fixture
def credentials() -> Credentials:
    return Credentials(client_id="test-client", client_secret="test-secret")


@pytest.fixture
def inventory_order() -> InventoryOrder:
    return InventoryOrder.model_validate(
        {
            "project_id": TEST_PROJECT_ID,
            "name": "Test order",
            "fields": [
                InventoryField(
                    geometry=TEST_POLYGON,
                    user_fid="field-001",
                    crop=[
                        Crop(
                            year=2025,
                            type=CropType.CORN,
                            season=Season.SUMMER,
                            termination_method=TerminationMethod.MECHANICAL_HARVEST__GRAIN,
                        )
                    ],
                    tillage=[Tillage(date="2025-10-20", type=TillageType.NO_TILLAGE)],
                    fertilizer=[
                        Fertilizer(
                            date="2025-04-15",
                            method=FertilizerMethod.BROADCAST,
                            inhibitor=False,
                            types=[
                                FertilizerProduct(
                                    type=FertilizerType.UREA,
                                    rate=FertilizerRate(unit=FertilizerRateUnit.LBS_AC, value=150),
                                )
                            ],
                        )
                    ],
                )
            ],
        }
    )
