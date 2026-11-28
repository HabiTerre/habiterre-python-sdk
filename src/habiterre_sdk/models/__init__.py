"""Typed request models for the HabiTerre API, generated from the public OpenAPI spec."""

from habiterre_sdk.models._generated import (
    AnimalSpecies,
    BulkDensity,
    CpsCode,
    CropType,
    DryRunResult,
    FertilizerMethod,
    FertilizerProduct,
    FertilizerRate,
    FertilizerType,
    ManureCarbonRate,
    ManureForm,
    ManureNitrogenRate,
    ManurePhosphorusRate,
    ManureRate,
    NitrogenRate,
    PhosphorusRate,
    PlantingDensity,
    PlantingDensityUnit,
    PotassiumRate,
    RateUnit,
    ResidueRemovalMethod,
    ResidueRemovalPercentage,
    Season,
    SoilOrganicCarbon,
    SoilSampleDepth,
    TerminationMethod,
    TillageType,
    Yield,
    YieldUnit,
)
from habiterre_sdk.models._generated import Crop1Request as Crop
from habiterre_sdk.models._generated import Fertilizer1Request as Fertilizer
from habiterre_sdk.models._generated import InterventionFieldRequest as InterventionField
from habiterre_sdk.models._generated import InterventionOrderSubmittedRequest as InterventionOrder
from habiterre_sdk.models._generated import InventoryFieldRequest as InventoryField
from habiterre_sdk.models._generated import InventoryOrderSubmittedRequest as InventoryOrder
from habiterre_sdk.models._generated import Manure1 as Manure
from habiterre_sdk.models._generated import SoilSample1 as SoilSample
from habiterre_sdk.models._generated import Tillage1Request as Tillage
from habiterre_sdk.models.responses import SubmittedField, SubmittedOrder

Order = InterventionOrder | InventoryOrder

__all__ = [
    "AnimalSpecies",
    "BulkDensity",
    "CpsCode",
    "Crop",
    "CropType",
    "DryRunResult",
    "Fertilizer",
    "FertilizerMethod",
    "FertilizerProduct",
    "FertilizerRate",
    "FertilizerType",
    "InterventionField",
    "InterventionOrder",
    "InventoryField",
    "InventoryOrder",
    "Manure",
    "ManureCarbonRate",
    "ManureForm",
    "ManureNitrogenRate",
    "ManurePhosphorusRate",
    "ManureRate",
    "NitrogenRate",
    "Order",
    "PhosphorusRate",
    "PlantingDensity",
    "PlantingDensityUnit",
    "PotassiumRate",
    "RateUnit",
    "ResidueRemovalMethod",
    "ResidueRemovalPercentage",
    "Season",
    "SoilOrganicCarbon",
    "SoilSample",
    "SoilSampleDepth",
    "SubmittedField",
    "SubmittedOrder",
    "TerminationMethod",
    "Tillage",
    "TillageType",
    "Yield",
    "YieldUnit",
]
