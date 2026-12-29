# Generated from spec/openapi.json by scripts/generate_models.sh. Do not edit by hand.

from __future__ import annotations

from typing import Annotated, Literal
from pydantic import Field, RootModel
from habiterre_sdk.models._base import HabiTerreModel
from uuid import UUID
from enum import StrEnum
from datetime import date as date_aliased


class Geometry(RootModel[str]):
    root: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]


class GrowerId(RootModel[str]):
    root: Annotated[
        str,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ]


class FieldModel(HabiTerreModel):
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    grower_id: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ] = None


class OrderBase(HabiTerreModel):
    project_id: Annotated[UUID, Field(description="The project ID under which this order will be submitted.")]
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[FieldModel],
        Field(description="A list of field objects containing geometry and field historical information."),
    ]


class CpsCode(StrEnum):
    FIELD_309 = "309"
    FIELD_311 = "311"
    FIELD_313 = "313"
    FIELD_314 = "314"
    FIELD_315 = "315"
    FIELD_316 = "316"
    FIELD_317 = "317"
    FIELD_318 = "318"
    FIELD_319 = "319"
    FIELD_320 = "320"
    FIELD_324 = "324"
    FIELD_325 = "325"
    FIELD_326 = "326"
    FIELD_327 = "327"
    FIELD_328 = "328"
    FIELD_329 = "329"
    FIELD_330 = "330"
    FIELD_331 = "331"
    FIELD_332 = "332"
    FIELD_333 = "333"
    FIELD_334 = "334"
    FIELD_338 = "338"
    FIELD_340 = "340"
    FIELD_342 = "342"
    FIELD_345 = "345"
    FIELD_350 = "350"
    FIELD_351 = "351"
    FIELD_353 = "353"
    FIELD_355 = "355"
    FIELD_356 = "356"
    FIELD_359 = "359"
    FIELD_360 = "360"
    FIELD_362 = "362"
    FIELD_366 = "366"
    FIELD_367 = "367"
    FIELD_368 = "368"
    FIELD_371 = "371"
    FIELD_372 = "372"
    FIELD_373 = "373"
    FIELD_374 = "374"
    FIELD_375 = "375"
    FIELD_376 = "376"
    FIELD_378 = "378"
    FIELD_379 = "379"
    FIELD_380 = "380"
    FIELD_381 = "381"
    FIELD_382 = "382"
    FIELD_383 = "383"
    FIELD_384 = "384"
    FIELD_386 = "386"
    FIELD_388 = "388"
    FIELD_390 = "390"
    FIELD_391 = "391"
    FIELD_393 = "393"
    FIELD_394 = "394"
    FIELD_395 = "395"
    FIELD_396 = "396"
    FIELD_397 = "397"
    FIELD_398 = "398"
    FIELD_399 = "399"
    FIELD_400 = "400"
    FIELD_402 = "402"
    FIELD_410 = "410"
    FIELD_412 = "412"
    FIELD_420 = "420"
    FIELD_422 = "422"
    FIELD_423 = "423"
    FIELD_428 = "428"
    FIELD_430 = "430"
    FIELD_432 = "432"
    FIELD_436 = "436"
    FIELD_441 = "441"
    FIELD_442 = "442"
    FIELD_443 = "443"
    FIELD_447 = "447"
    FIELD_449 = "449"
    FIELD_450 = "450"
    FIELD_453 = "453"
    FIELD_457 = "457"
    FIELD_460 = "460"
    FIELD_462 = "462"
    FIELD_464 = "464"
    FIELD_468 = "468"
    FIELD_472 = "472"
    FIELD_484 = "484"
    FIELD_490 = "490"
    FIELD_500 = "500"
    FIELD_511 = "511"
    FIELD_512 = "512"
    FIELD_516 = "516"
    FIELD_520 = "520"
    FIELD_521 = "521"
    FIELD_522 = "522"
    FIELD_527 = "527"
    FIELD_528 = "528"
    FIELD_533 = "533"
    FIELD_543 = "543"
    FIELD_548 = "548"
    FIELD_550 = "550"
    FIELD_554 = "554"
    FIELD_555 = "555"
    FIELD_557 = "557"
    FIELD_558 = "558"
    FIELD_560 = "560"
    FIELD_561 = "561"
    FIELD_566 = "566"
    FIELD_570 = "570"
    FIELD_572 = "572"
    FIELD_574 = "574"
    FIELD_575 = "575"
    FIELD_576 = "576"
    FIELD_578 = "578"
    FIELD_580 = "580"
    FIELD_582 = "582"
    FIELD_584 = "584"
    FIELD_585 = "585"
    FIELD_587 = "587"
    FIELD_588 = "588"
    FIELD_590 = "590"
    FIELD_591 = "591"
    FIELD_592 = "592"
    FIELD_595 = "595"
    FIELD_600 = "600"
    FIELD_601 = "601"
    FIELD_603 = "603"
    FIELD_604 = "604"
    FIELD_605 = "605"
    FIELD_606 = "606"
    FIELD_607 = "607"
    FIELD_608 = "608"
    FIELD_609 = "609"
    FIELD_610 = "610"
    FIELD_612 = "612"
    FIELD_614 = "614"
    FIELD_620 = "620"
    FIELD_627 = "627"
    FIELD_629 = "629"
    FIELD_630 = "630"
    FIELD_632 = "632"
    FIELD_633 = "633"
    FIELD_634 = "634"
    FIELD_635 = "635"
    FIELD_636 = "636"
    FIELD_638 = "638"
    FIELD_640 = "640"
    FIELD_642 = "642"
    FIELD_643 = "643"
    FIELD_644 = "644"
    FIELD_645 = "645"
    FIELD_646 = "646"
    FIELD_647 = "647"
    FIELD_649 = "649"
    FIELD_654 = "654"
    FIELD_655 = "655"
    FIELD_656 = "656"
    FIELD_657 = "657"
    FIELD_658 = "658"
    FIELD_659 = "659"
    FIELD_660 = "660"
    FIELD_666 = "666"
    FIELD_670 = "670"
    FIELD_672 = "672"
    FIELD_329_340 = "329+340"


class CropType(StrEnum):
    ALFALFA = "Alfalfa"
    BARLEY = "Barley"
    CANOLA = "Canola"
    CHICK_PEAS = "Chick Peas"
    CORN = "Corn"
    COTTON = "Cotton"
    DRY_BEANS = "Dry Beans"
    DURUM_WHEAT = "Durum Wheat"
    FLAXSEED = "Flaxseed"
    HEMP = "Hemp"
    LENTILS = "Lentils"
    MUSTARD = "Mustard"
    OATS = "Oats"
    PEA_CANOLA = "Pea-Canola"
    PEA_OATS = "Pea-Oats"
    PEAS = "Peas"
    RICE = "Rice"
    SAFFLOWER = "Safflower"
    SORGHUM = "Sorghum"
    SOYBEANS = "Soybeans"
    SPRING_WHEAT = "Spring Wheat"
    SUGARBEETS = "Sugarbeets"
    SWEET_CORN = "Sweet Corn"
    WINTER_WHEAT = "Winter Wheat"
    FALLOW_IDLE_CROPLAND = "Fallow/Idle Cropland"
    COVER_CROP___LEGUME = "Cover crop - legume"
    COVER_CROP___NON_LEGUME = "Cover crop - non-legume"
    OTHER_HARVESTED_CROPS = "Other Harvested Crops"


class Season(StrEnum):
    SUMMER = "Summer"
    WINTER = "Winter"


class YieldUnit(StrEnum):
    BU_AC = "bu/ac"
    LBS_AC = "lbs/ac"
    TONS_AC = "tons/ac"
    FIELD__HARVEST_EFFICIENCY = "% harvest efficiency"
    CWT_AC = "cwt/ac"


class Yield(HabiTerreModel):
    unit: Annotated[YieldUnit, Field(description="The yield unit.", title="YieldUnit")]
    value: Annotated[float, Field(description="The yield value.", examples=[216])]


class PlantingDensityUnit(StrEnum):
    SEEDS_AC = "seeds/ac"
    LBS_AC = "lbs/ac"


class PlantingDensity(HabiTerreModel):
    unit: Annotated[PlantingDensityUnit, Field(description="The planting density unit.", title="PlantingDensityUnit")]
    value: Annotated[float, Field(description="The planting density value.", examples=[30])]


class TerminationMethod(StrEnum):
    MECHANICAL_HARVEST__GRAIN = "Mechanical harvest; grain"
    MECHANICAL_HARVEST__SILAGE = "Mechanical harvest; silage"
    GRAZING = "Grazing"
    HERBICIDE_APPLICATION = "Herbicide application"
    WINTER_KILL_FROST = "Winter kill/frost"
    INCORPORATION = "Incorporation"
    MOWING = "Mowing"
    ROLLING_CRIMPING = "Rolling/crimping"


class ResidueRemovalMethod(StrEnum):
    NONE = "None"
    BURNING = "Burning"
    GRAZING = "Grazing"
    MECHANICAL_REMOVAL_BALING = "Mechanical removal/baling"


class ResidueRemovalPercentage(StrEnum):
    FIELD_25_ = "<25%"
    FIELD_25_50_ = "25-50%"
    FIELD_50_75_ = "50-75%"
    FIELD_75_ = ">75%"


class CropTypeSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class PlantingDateSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class TerminationDateSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class IrrigationSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class YieldSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class CropDataSource(HabiTerreModel):
    crop_type: Annotated[
        CropTypeSource | None, Field(description="Source for the crop type mapping (F/G/C)", title="CropTypeSource")
    ] = None
    planting_date: Annotated[
        PlantingDateSource | None, Field(description="Source for the planting date (F/G/C)", title="PlantingDateSource")
    ] = None
    termination_date: Annotated[
        TerminationDateSource | None,
        Field(description="Source for the termination date (F/G/C)", title="TerminationDateSource"),
    ] = None
    irrigation: Annotated[
        IrrigationSource | None, Field(description="Source for the irrigation flag (F/G/C)", title="IrrigationSource")
    ] = None
    yield_: Annotated[
        YieldSource | None, Field(alias="yield", description="Source for the yield value (F/G/C)", title="YieldSource")
    ] = None


class CropRequest(HabiTerreModel):
    year: Annotated[
        int,
        Field(
            description="The year during which a crop was grown. If the planting year differs from the harvesting year, the planting year should be used.",
            examples=[2020],
        ),
    ]
    type: Annotated[CropType, Field(description="The crop type grown.", title="CropType")]
    season: Annotated[Season, Field(description="The season during which the crop was grown.", title="Season")]
    yield_: Annotated[
        Yield | None,
        Field(
            alias="yield",
            description="The crop yield. Optional for Corn (with termination_method as Mechanical harvest; grain) & Soybeans, required for the rest.",
            title="Yield",
        ),
    ] = None
    planting_date: Annotated[
        date_aliased | None, Field(description="The date when the crop was planted.", examples=["2020-06-15"])
    ] = None
    planting_density: Annotated[
        PlantingDensity | None, Field(description="The planting density of the crop.", title="PlantingDensity")
    ] = None
    termination_date: Annotated[
        date_aliased | None, Field(description="The date when the crop was terminated.", examples=["2020-10-28"])
    ] = None
    termination_method: Annotated[
        TerminationMethod, Field(description="The method used for terminating the crop.", title="TerminationMethod")
    ]
    irrigation: Annotated[
        bool | None, Field(description="Indicates whether irrigation was used for the crop.", examples=[True])
    ] = None
    residual_removal_method_after_termination: Annotated[
        ResidueRemovalMethod | None,
        Field(
            description="The method used for residual removal after termination.",
            examples=["Grazing"],
            title="ResidueRemovalMethod",
        ),
    ] = None
    residual_removal_percentage_after_termination: Annotated[
        ResidueRemovalPercentage | None,
        Field(description="The percentage of residual removal after termination.", title="ResidueRemovalPercentage"),
    ] = None


class CropResponse(HabiTerreModel):
    year: Annotated[
        int,
        Field(
            description="The year during which a crop was grown. If the planting year differs from the harvesting year, the planting year should be used.",
            examples=[2020],
        ),
    ]
    type: Annotated[CropType, Field(description="The crop type grown.", title="CropType")]
    season: Annotated[Season, Field(description="The season during which the crop was grown.", title="Season")]
    yield_: Annotated[
        Yield | None,
        Field(
            alias="yield",
            description="The crop yield. Optional for Corn (with termination_method as Mechanical harvest; grain) & Soybeans, required for the rest.",
            title="Yield",
        ),
    ] = None
    planting_date: Annotated[
        date_aliased | None, Field(description="The date when the crop was planted.", examples=["2020-06-15"])
    ] = None
    planting_density: Annotated[
        PlantingDensity | None, Field(description="The planting density of the crop.", title="PlantingDensity")
    ] = None
    termination_date: Annotated[
        date_aliased | None, Field(description="The date when the crop was terminated.", examples=["2020-10-28"])
    ] = None
    termination_method: Annotated[
        TerminationMethod, Field(description="The method used for terminating the crop.", title="TerminationMethod")
    ]
    irrigation: Annotated[
        bool | None, Field(description="Indicates whether irrigation was used for the crop.", examples=[True])
    ] = None
    residual_removal_method_after_termination: Annotated[
        ResidueRemovalMethod | None,
        Field(
            description="The method used for residual removal after termination.",
            examples=["Grazing"],
            title="ResidueRemovalMethod",
        ),
    ] = None
    residual_removal_percentage_after_termination: Annotated[
        ResidueRemovalPercentage | None,
        Field(description="The percentage of residual removal after termination.", title="ResidueRemovalPercentage"),
    ] = None
    data_source: Annotated[
        CropDataSource | None,
        Field(
            description="Per-attribute source attribution for this crop record. readOnly, pipeline-computed.",
            title="CropDataSource",
        ),
    ] = None


class TillageType(StrEnum):
    DEEP_TILLAGE__DEEPER_THAN_10_IN_ = "Deep tillage (deeper than 10 in)"
    MEDIUM_TILLAGE__5___10_IN_ = "Medium tillage (5 - 10 in)"
    SHALLOW_TILLAGE__1___4_IN_ = "Shallow tillage (1 - 4 in)"
    STRIP_TILLAGE = "Strip tillage"
    POST_PLANTING_TILLAGE = "Post-planting tillage"
    FALLOW_TILLAGE = "Fallow tillage"
    NO_TILLAGE = "No tillage"


class TillageDataSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class TillageRequest(HabiTerreModel):
    date: Annotated[date_aliased, Field(description="Tillage date.", examples=["2020-11-05"])]
    type: Annotated[TillageType, Field(description="The type of tillage performed.", title="TillageType")]
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original tillage name. Stored for reference. It does not select the tillage type.",
            examples=["Minimal Tillage"],
            max_length=255,
        ),
    ] = None


class TillageResponse(HabiTerreModel):
    date: Annotated[date_aliased, Field(description="Tillage date.", examples=["2020-11-05"])]
    type: Annotated[TillageType, Field(description="The type of tillage performed.", title="TillageType")]
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original tillage name. Stored for reference. It does not select the tillage type.",
            examples=["Minimal Tillage"],
            max_length=255,
        ),
    ] = None
    data_source: Annotated[
        TillageDataSource | None,
        Field(
            description="Source attribution for this record.\n- `F`: Farmer-provided\n- `G`: Gap-filled by the pipeline\n- `C`: Corrected by the pipeline\n",
            title="TillageDataSource",
        ),
    ] = None


class FertilizerMethod(StrEnum):
    BANDED = "Banded"
    BROADCAST = "Broadcast"
    BROADCAST_WITH_INCORPORATION = "Broadcast with incorporation"
    INJECTION__SUB_SURFACE_BANDED = "Injection/ sub-surface banded"
    IRRIGATION_FERTIGATION = "Irrigation/fertigation"


class FertilizerType(StrEnum):
    FIELD_10_34_0__STARTER_ = "10-34-0 (Starter)"
    ANHYDROUS_AMMONIA = "Anhydrous Ammonia"
    ATS = "ATS"
    CUSTOM_BLEND__LIQUID_ = "Custom Blend (liquid)"
    KTS = "KTS"
    UAN_28 = "UAN-28"
    UAN_32 = "UAN-32"
    AMMONIUM_NITRATE = "Ammonium Nitrate"
    AMS = "AMS"
    CUSTOM_BLEND__SOLID_ = "Custom Blend (solid)"
    DAP = "DAP"
    K_MAG = "K Mag"
    MAP = "MAP"
    MESZ_12_40 = "MESZ 12-40"
    NPSZ_12_45 = "NPSZ 12-45"
    POTASH = "Potash"
    UREA = "Urea"
    POTASSIUM_SULFATE = "Potassium Sulfate"
    ESN__SLOW_RELEASE_ = "ESN (Slow Release)"
    SUPER_U__SLOW_RELEASE_ = "Super U (Slow Release)"
    TSP = "TSP"
    LIME = "Lime"


class FertilizerRateUnit(StrEnum):
    LBS_AC = "lbs/ac"
    GAL_AC = "gal/ac"


class FertilizerRate(HabiTerreModel):
    unit: Annotated[FertilizerRateUnit, Field(description="The unit of rate.", title="FertilizerRateUnit")]
    value: Annotated[float, Field(description="The value of rate.", examples=[515], ge=0.0)]


class NitrogenRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of nitrogen rate.")]
    value: Annotated[float, Field(description="The value of nitrogen rate.", examples=[175], ge=0.0)]


class PhosphorusRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of phosphorous rate.")]
    value: Annotated[float, Field(description="The value of phosphorous rate.", examples=[26], ge=0.0)]


class PotassiumRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of potassium rate.")]
    value: Annotated[float, Field(description="The value of potassium rate.", examples=[50], ge=0.0)]


class FertilizerProduct(HabiTerreModel):
    type: Annotated[
        FertilizerType,
        Field(description="The type of fertilizer.", examples=["Custom Blend (liquid)"], title="FertilizerType"),
    ]
    rate: Annotated[
        FertilizerRate,
        Field(
            description="Product rate. Required for every named fertilizer type, in gal/ac for liquids and lbs/ac for solids. Custom Blend (liquid) and Custom Blend (solid) store n_rate, p_rate, and k_rate instead; still send rate so a named product cannot omit it.",
            title="FertilizerRate",
        ),
    ]
    n_rate: Annotated[NitrogenRate | None, Field(description="Nitrogen rate.", title="NitrogenRate")] = None
    p_rate: Annotated[PhosphorusRate | None, Field(description="Phosphorous rate.", title="PhosphorusRate")] = None
    k_rate: Annotated[PotassiumRate | None, Field(description="Potassium rate.", title="PotassiumRate")] = None
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original product name. Stored for reference. It does not select the fertilizer type or the rates.",
            examples=["ITAFOS (11-52-0)"],
            max_length=255,
        ),
    ] = None


class FertilizerDataSource(StrEnum):
    F = "F"
    G = "G"
    C = "C"


class FertilizerRequest(HabiTerreModel):
    date: Annotated[date_aliased, Field(description="Fertilizer date.", examples=["2020-04-01"])]
    method: Annotated[
        FertilizerMethod, Field(description="The method of fertilizer application.", title="FertilizerMethod")
    ]
    types: Annotated[
        list[FertilizerProduct],
        Field(
            description="Fertilizer application type and rates.",
            examples=[
                [
                    {
                        "type": "UAN-28",
                        "rate": {"unit": "gal/ac", "value": 20},
                        "n_rate": {"unit": "lbs/ac", "value": 30},
                        "p_rate": {"unit": "lbs/ac", "value": 15},
                        "k_rate": {"unit": "lbs/ac", "value": 10},
                    }
                ]
            ],
        ),
    ]
    inhibitor: Annotated[bool, Field(description="Indicates the presence of an inhibitor.", examples=[True])]
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original name for this application. Stored for reference. It does not select the method or the products.",
            examples=["Side Band (At Seeding)"],
            max_length=255,
        ),
    ] = None


class FertilizerResponse(HabiTerreModel):
    date: Annotated[date_aliased, Field(description="Fertilizer date.", examples=["2020-04-01"])]
    method: Annotated[
        FertilizerMethod, Field(description="The method of fertilizer application.", title="FertilizerMethod")
    ]
    types: Annotated[
        list[FertilizerProduct],
        Field(
            description="Fertilizer application type and rates.",
            examples=[
                [
                    {
                        "type": "UAN-28",
                        "rate": {"unit": "gal/ac", "value": 20},
                        "n_rate": {"unit": "lbs/ac", "value": 30},
                        "p_rate": {"unit": "lbs/ac", "value": 15},
                        "k_rate": {"unit": "lbs/ac", "value": 10},
                    }
                ]
            ],
        ),
    ]
    inhibitor: Annotated[bool, Field(description="Indicates the presence of an inhibitor.", examples=[True])]
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original name for this application. Stored for reference. It does not select the method or the products.",
            examples=["Side Band (At Seeding)"],
            max_length=255,
        ),
    ] = None
    data_source: Annotated[
        FertilizerDataSource | None,
        Field(
            description="Source attribution for this record.\n- `F`: Farmer-provided\n- `G`: Gap-filled by the pipeline\n- `C`: Corrected by the pipeline\n",
            title="FertilizerDataSource",
        ),
    ] = None


class ManureForm(StrEnum):
    LAGOON_LIQUID = "Lagoon liquid"
    SLURRY_LIQUID = "Slurry liquid"
    SEMI_DRY = "Semi-dry"
    DRY = "Dry"


class AnimalSpecies(StrEnum):
    DAIRY_COW = "Dairy cow"
    BEEF_COW = "Beef cow"
    HOGS = "Hogs"
    POULTRY = "Poultry"
    HORSE = "Horse"
    SHEEP = "Sheep"
    STRAW = "Straw"
    OTHERS = "Others"


class ManureRateUnit(StrEnum):
    GAL_AC = "gal/ac"
    LBS_AC = "lbs/ac"


class ManureRate(HabiTerreModel):
    unit: Annotated[ManureRateUnit, Field(description="The unit of the rate.", title="ManureRateUnit")]
    value: Annotated[float, Field(description="The value of the rate.", examples=[18525], ge=0.0)]


class ManureCarbonRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of the carbon rate.")]
    value: Annotated[float, Field(description="The value of the carbon rate.", examples=[3705], ge=0.0)]


class ManureNitrogenRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of the nitrogen rate.")]
    value: Annotated[int, Field(description="The value of the nitrogen rate.", examples=[195], ge=0)]


class ManurePhosphorusRate(HabiTerreModel):
    unit: Annotated[Literal["lbs/ac"], Field(description="The unit of the phosphorus rate.")]
    value: Annotated[float, Field(description="The value of the phosphorus rate.", examples=[80], ge=0.0)]


class Manure(HabiTerreModel):
    date: Annotated[date_aliased, Field(description="Manure date.", examples=["2020-07-01"])]
    form: Annotated[ManureForm, Field(description="The form of manure.", title="ManureForm")]
    animal_species: Annotated[
        AnimalSpecies, Field(description="The species of animal generating the manure.", title="AnimalSpecies")
    ]
    rate: Annotated[ManureRate, Field(description="Manure rate.", title="ManureRate")]
    c_rate: Annotated[ManureCarbonRate | None, Field(description="Carbon rate.", title="ManureCarbonRate")] = None
    n_rate: Annotated[ManureNitrogenRate | None, Field(description="Nitrogen rate.", title="ManureNitrogenRate")] = None
    p_rate: Annotated[
        ManurePhosphorusRate | None, Field(description="Phosphorous rate.", title="ManurePhosphorusRate")
    ] = None
    raw_type: Annotated[
        str | None,
        Field(
            description="The client's original manure name. Stored for reference. It does not select the form, species, or rates.",
            examples=["Hog manure"],
            max_length=255,
        ),
    ] = None


class SoilSampleDepth(StrEnum):
    FIELD_0_15CM = "0-15cm"
    FIELD_0_30CM = "0-30cm"
    FIELD_0_60CM = "0-60cm"


class SoilOrganicCarbon(HabiTerreModel):
    unit: Annotated[Literal["g C kg-1"], Field(description="The unit of the soc (grams of carbon per kilogram).")]
    value: Annotated[float, Field(description="The value of the soc.", examples=[14.01], gt=0.0)]


class BulkDensity(HabiTerreModel):
    unit: Annotated[Literal["Mg m-3"], Field(description="The unit of the bulk_density (megagrams per cubic meter).")]
    value: Annotated[float, Field(description="The value of the bulk_density.", examples=[0.21], gt=0.0)]


class SoilSample(HabiTerreModel):
    date: Annotated[
        date_aliased, Field(description="Date on which the soil samples are taken.", examples=["2020-07-01"])
    ]
    depth: Annotated[
        SoilSampleDepth,
        Field(
            description="Depth identifies the soil layer for which the average soc and bulk density is measured.\n- “0-15cm” means clients will provide the average of SOC and bulk density from 0cm to 15cm.\n- “0-30cm” means clients will provide the average of SOC and bulk density from 0cm to 30cm.\n- “0-60cm” means clients will provide the average of SOC and bulk density from 0cm to 60cm.",
            title="SoilSampleDepth",
        ),
    ]
    geometry: Annotated[
        str,
        Field(
            description="WKT representation of the field point (latitude and longitude) where the soil sample was taken from. The geometry type is Point. If the latitude/longitude has more than 7 decimal places, it would be rounded off to 7 decimal places.",
            examples=["POINT(-90.0851 40.53223)"],
        ),
    ]
    soc: Annotated[
        SoilOrganicCarbon,
        Field(description="Soil organic carbon measured on the sampled point.", title="SoilOrganicCarbon"),
    ]
    bulk_density: Annotated[
        BulkDensity, Field(description="Bulk density measured on the sampled point.", title="BulkDensity")
    ]


class InterventionFieldRequest(HabiTerreModel):
    geometry: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    grower_id: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ] = None
    year_of_practice_change: Annotated[
        int, Field(description="The year of adopting the new practice.", examples=[2020])
    ]
    cps_code: CpsCode | None = None
    crop: Annotated[list[CropRequest], Field(description="A list of crop data objects on the field.", title="CropList")]
    tillage: Annotated[
        list[TillageRequest], Field(description="A list of tillage data objects on the field.", title="TillageList")
    ]
    fertilizer: Annotated[
        list[FertilizerRequest],
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ]
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None
    soil_samples: Annotated[
        list[SoilSample] | None, Field(description="A list of soil data objects on the field.", title="SoilSampleList")
    ] = None


class InterventionFieldResponse(HabiTerreModel):
    geometry: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    grower_id: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ] = None
    year_of_practice_change: Annotated[
        int, Field(description="The year of adopting the new practice.", examples=[2020])
    ]
    cps_code: CpsCode | None = None
    crop: Annotated[
        list[CropResponse], Field(description="A list of crop data objects on the field.", title="CropList")
    ]
    tillage: Annotated[
        list[TillageResponse], Field(description="A list of tillage data objects on the field.", title="TillageList")
    ]
    fertilizer: Annotated[
        list[FertilizerResponse],
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ]
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None
    soil_samples: Annotated[
        list[SoilSample] | None, Field(description="A list of soil data objects on the field.", title="SoilSampleList")
    ] = None


class InterventionOrderSubmittedRequest(HabiTerreModel):
    project_id: Annotated[UUID, Field(description="The project ID under which this order will be submitted.")]
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[InterventionFieldRequest],
        Field(description="A list of field objects containing geometry and field historical information."),
    ]


class InterventionOrderSubmittedResponse(HabiTerreModel):
    project_id: Annotated[UUID, Field(description="The project ID under which this order will be submitted.")]
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[InterventionFieldResponse],
        Field(description="A list of field objects containing geometry and field historical information."),
    ]


class InventoryFieldRequest(HabiTerreModel):
    geometry: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    grower_id: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ] = None
    year_of_practice_change: Annotated[
        int | None, Field(description="The year of adopting the new practice.", examples=[None])
    ] = None
    cps_code: CpsCode | None = None
    crop: Annotated[list[CropRequest], Field(description="A list of crop data objects on the field.", title="CropList")]
    tillage: Annotated[
        list[TillageRequest], Field(description="A list of tillage data objects on the field.", title="TillageList")
    ]
    fertilizer: Annotated[
        list[FertilizerRequest],
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ]
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None
    soil_samples: Annotated[
        list[SoilSample] | None, Field(description="A list of soil data objects on the field.", title="SoilSampleList")
    ] = None


class InventoryFieldResponse(HabiTerreModel):
    geometry: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    grower_id: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to the grower who farms this field. Like `user_fid`, it is for the client's record keeping, so fields and their results can be grouped by grower. HabiTerre does not validate it.",
            examples=["grower-001"],
        ),
    ] = None
    year_of_practice_change: Annotated[
        int | None, Field(description="The year of adopting the new practice.", examples=[None])
    ] = None
    cps_code: CpsCode | None = None
    crop: Annotated[
        list[CropResponse], Field(description="A list of crop data objects on the field.", title="CropList")
    ]
    tillage: Annotated[
        list[TillageResponse], Field(description="A list of tillage data objects on the field.", title="TillageList")
    ]
    fertilizer: Annotated[
        list[FertilizerResponse],
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ]
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None
    soil_samples: Annotated[
        list[SoilSample] | None, Field(description="A list of soil data objects on the field.", title="SoilSampleList")
    ] = None


class InventoryOrderSubmittedRequest(HabiTerreModel):
    project_id: Annotated[UUID, Field(description="The project ID under which this order will be submitted.")]
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[InventoryFieldRequest],
        Field(description="A list of field objects containing geometry and field historical information."),
    ]


class InventoryOrderSubmittedResponse(HabiTerreModel):
    project_id: Annotated[UUID, Field(description="The project ID under which this order will be submitted.")]
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[InventoryFieldResponse],
        Field(description="A list of field objects containing geometry and field historical information."),
    ]


class DryRunResult(HabiTerreModel):
    valid: Annotated[bool, Field(description="Always `true`. Invalid orders return `400` instead.", examples=[True])]
    field_count: Annotated[int, Field(description="Number of fields in the order.", examples=[1])]
    total_acreage: Annotated[
        float, Field(description="Total area of all field boundaries, in acres.", examples=[79.42])
    ]


class Status(StrEnum):
    ORDER_SUBMITTED = "ORDER_SUBMITTED"
    ORDER_PROCESSING = "ORDER_PROCESSING"
    ORDER_FINISHED = "ORDER_FINISHED"


class OrderIdAndStatus(HabiTerreModel):
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the crop and carbon data via `GET /reports`"
        ),
    ] = None


class InterventionOrderResponse(HabiTerreModel):
    project_id: Annotated[
        UUID | None, Field(description="The project ID under which this order will be submitted.")
    ] = None
    project_type: Annotated[
        str | None,
        Field(description="The order will be submitted under Intervention project.", examples=["Intervention"]),
    ] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[FieldModel] | None,
        Field(description="A list of field objects containing geometry and field historical information."),
    ] = None


class InventoryOrderResponse(HabiTerreModel):
    project_id: Annotated[
        UUID | None, Field(description="The project ID under which this order will be submitted.")
    ] = None
    project_type: Annotated[
        str | None, Field(description="The order will be submitted under Inventory project.", examples=["Inventory"])
    ] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    fields: Annotated[
        list[FieldModel] | None,
        Field(description="A list of field objects containing geometry and field historical information."),
    ] = None


class InterventionOrderWithId(OrderIdAndStatus, InterventionOrderResponse):
    pass


class InventoryOrderWithId(OrderIdAndStatus, InventoryOrderResponse):
    pass


class ApiMetadata(HabiTerreModel):
    component: Annotated[str | None, Field(examples=["api"])] = None
    version: Annotated[str | None, Field(description="Contains API version information", examples=["v1.0.0"])] = None


class OrderFull(HabiTerreModel):
    data: Annotated[
        InterventionOrderWithId | InventoryOrderWithId | None, Field(description="Contains the order details")
    ] = None
    metadata: Annotated[
        ApiMetadata | None,
        Field(
            description="An object containing metadata related to the processing of field information",
            title="ApiMetadata",
        ),
    ] = None


class ErrorInvalidOrdersBody(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(
            description="A human-readable message describing the error",
            examples=["{'fields': {0: {'crop': {1: {'year': ['Missing data for required field.']}}}}}"],
        ),
    ] = None


class ErrorExpiredAccessToken(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(description="A human-readable message describing the error", examples=["The incoming token has expired"]),
    ] = None


class Error(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(description="A human-readable message describing the error", examples=["A message describing error"]),
    ] = None


class ErrorTooManyRequests(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(
            description="Too Many Requests",
            examples=['The user has sent too many requests in a given amount of time ("rate limiting")'],
        ),
    ] = None


class ErrorInternalServerError(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(description="A human-readable message describing the error", examples=["INTERNAL SERVER ERROR"]),
    ] = None


class ErrorNoSuchOrder(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(
            description="A human-readable message describing the error", examples=["Order with such ID does not exist"]
        ),
    ] = None


class ErrorOrderAlreadyProcessing(HabiTerreModel):
    message: Annotated[
        str | None,
        Field(
            description="Conflict",
            examples=[
                "Order 0b6f3c1e-2a4d-4e8b-9c1a-5d7e8f9a0b1c has status ORDER_FINISHED; only ORDER_SUBMITTED orders can be changed or deleted"
            ],
        ),
    ] = None


class ReportBase(HabiTerreModel):
    project_id: Annotated[UUID | None, Field(description="Project identifier")] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the ecosys and comet-planner reports."
        ),
    ] = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None


class EnergyUseFromFarmMachinery(HabiTerreModel):
    on_farm_energy: Annotated[float | None, Field(description="On-farm energy emissions (Ton CO2-eq/ac/yr).")] = None
    manure_application: Annotated[
        float | None, Field(description="Manure application energy emissions (Ton CO2-eq/ac/yr).")
    ] = None


class UpstreamManufacturing(HabiTerreModel):
    fertilizer: Annotated[float | None, Field(description="Fertilizer manufacturing emissions (Ton CO2-eq/ac/yr).")] = (
        None
    )
    chemicals: Annotated[float | None, Field(description="Chemical manufacturing emissions (Ton CO2-eq/ac/yr).")] = None


class OnFarmGhgEmissions(HabiTerreModel):
    soc: Annotated[float | None, Field(description="Soil organic carbon emissions (Ton CO2-eq/ac/yr).")] = None
    n2o_direct: Annotated[float | None, Field(description="Direct N2O emissions (Ton CO2-eq/ac/yr).")] = None
    n2o_indirect: Annotated[float | None, Field(description="Indirect N2O emissions (Ton CO2-eq/ac/yr).")] = None
    ch4: Annotated[float | None, Field(description="Methane emissions (Ton CO2-eq/ac/yr).")] = None


class FinalOutput(HabiTerreModel):
    net_emission_factor: Annotated[float | None, Field(description="Net emission factor (Ton CO2-eq/ac/yr).")] = None
    emission_factor: Annotated[float | None, Field(description="Emission factor (Ton CO2-eq/ac/yr).")] = None
    removal: Annotated[float | None, Field(description="Carbon removal (Ton CO2-eq/ac/yr).")] = None


class Factual(HabiTerreModel):
    energy_use_from_farm_machinery: Annotated[
        EnergyUseFromFarmMachinery | None, Field(description="Energy use from farm machinery emissions.")
    ] = None
    upstream_manufacturing: Annotated[
        UpstreamManufacturing | None, Field(description="Upstream manufacturing emissions.")
    ] = None
    on_farm_ghg_emissions: Annotated[OnFarmGhgEmissions | None, Field(description="On-farm GHG emissions.")] = None
    final_output: Annotated[FinalOutput | None, Field(description="Final LCA output values.")] = None


class Counterfactual(HabiTerreModel):
    energy_use_from_farm_machinery: Annotated[
        EnergyUseFromFarmMachinery | None, Field(description="Energy use from farm machinery emissions.")
    ] = None
    upstream_manufacturing: Annotated[
        UpstreamManufacturing | None, Field(description="Upstream manufacturing emissions.")
    ] = None
    on_farm_ghg_emissions: Annotated[OnFarmGhgEmissions | None, Field(description="On-farm GHG emissions.")] = None
    final_output: Annotated[FinalOutput | None, Field(description="Final LCA output values.")] = None


class SourceItem(HabiTerreModel):
    year: Annotated[int, Field(description="Reporting year for the emission breakdown.")]
    factual: Annotated[
        Factual | None,
        Field(
            description="Factual scenario LCA emission layers.\nEmission categories whose values are all null are omitted from the response.\n"
        ),
    ] = None
    counterfactual: Annotated[
        Counterfactual | None,
        Field(
            description="Counterfactual scenario LCA emission layers.\nEmission categories whose values are all null are omitted from the response.\n"
        ),
    ] = None


class CropItem(HabiTerreModel):
    type: Annotated[str, Field(description="Mapped crop type name.")]
    source: Annotated[list[SourceItem], Field(description="Per-year emission sources for this crop type.")]


class EmissionBreakdown(HabiTerreModel):
    subfield_id: Annotated[int, Field(description="Subfield identifier.")]
    crop: Annotated[list[CropItem], Field(description="Emission breakdown entries grouped by crop type.")]


class EcosysYearlyData(HabiTerreModel):
    dsoc: Annotated[
        float | None,
        Field(
            description="Annual changes in SOC (Soil Organic Carbon) at the top 30 cm of soil (positive means carbon sequestration)\n- **Unit**: Ton CO2, eq per acre per year\n"
        ),
    ] = None
    n2o_direct: Annotated[
        float | None, Field(description="Annual direct N2O emissions\n- **Unit**: Ton CO2, eq per acre per year\n")
    ] = None
    n2o_indirect: Annotated[
        float | None, Field(description="Annual indirect N2O emissions\n- **Unit**: Ton CO2, eq per acre per year\n")
    ] = None
    ch4: Annotated[
        float | None, Field(description="Annual methane emissions\n- **Unit**: Ton CO2, eq per acre per year\n")
    ] = None
    ghg: Annotated[
        float | None,
        Field(
            description="Annual total GHG emissions is calculated by adding SOC emissions (negative of dSOC), direct and indirect N2O emissions, and CH4 emissions together\n- **Unit**: Ton CO2, eq per acre per year\n"
        ),
    ] = None


class PipelineVersion(HabiTerreModel):
    input_processing_pipeline: Annotated[
        str | None,
        Field(
            description="Habiterre input processing pipeline version",
            examples=["442fbb65e8a70bc7d6795f93436e0eb16928ba3e282a579b0ea27eb8376c1369"],
        ),
    ] = None
    modeling_pipeline: Annotated[
        str | None,
        Field(
            description="Habiterre modelling pipeline version",
            examples=["ec70f4e022a56dc9f4908cd59c4400cc622e399593e19a04e886ab99ce9d0127"],
        ),
    ] = None
    ecosys_ht: Annotated[
        str | None, Field(description="Habiterre ecosys model version", examples=["Ecosys_HT v1.0"])
    ] = None


class PipelineMetadata(HabiTerreModel):
    component: Annotated[str | None, Field(examples=["pipeline"])] = None
    version: Annotated[
        PipelineVersion | None, Field(description="Contains pipeline version information", title="PipelineVersion")
    ] = None


class InterventionPracticeDataRequest(HabiTerreModel):
    subfield_id: Annotated[float | None, Field(description="Subfield identifier.")] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    crop: Annotated[
        list[CropRequest] | None, Field(description="A list of crop data objects on the field.", title="CropList")
    ] = None
    tillage: Annotated[
        list[TillageRequest] | None,
        Field(description="A list of tillage data objects on the field.", title="TillageList"),
    ] = None
    fertilizer: Annotated[
        list[FertilizerRequest] | None,
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ] = None
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None


class InterventionPracticeDataResponse(HabiTerreModel):
    subfield_id: Annotated[float | None, Field(description="Subfield identifier.")] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    crop: Annotated[
        list[CropResponse] | None, Field(description="A list of crop data objects on the field.", title="CropList")
    ] = None
    tillage: Annotated[
        list[TillageResponse] | None,
        Field(description="A list of tillage data objects on the field.", title="TillageList"),
    ] = None
    fertilizer: Annotated[
        list[FertilizerResponse] | None,
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ] = None
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None


class EcosysDatum(HabiTerreModel):
    year: Annotated[int | None, Field(description="Reporting year for GHG data.", examples=[2021])] = None
    factual: Annotated[EcosysYearlyData | None, Field(description="Factual ghg data.")] = None
    counterfactual: Annotated[EcosysYearlyData | None, Field(description="Counterfactual ghg data.")] = None


class InterventionEcosysResponseRequest(HabiTerreModel):
    field_id: Annotated[UUID | None, Field(description="UUID for the field")] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    practice_data: Annotated[
        list[InterventionPracticeDataRequest] | None, Field(description="Historical and practice change year data")
    ] = None
    emission_breakdown: Annotated[
        list[EmissionBreakdown] | None,
        Field(
            description="Per-subfield, per-crop LCA emission breakdown. null when LCA data is not available.\n",
            examples=[
                [
                    {
                        "subfield_id": 0,
                        "crop": [
                            {
                                "type": "Spring Wheat",
                                "source": [
                                    {
                                        "year": 2023,
                                        "factual": {
                                            "energy_use_from_farm_machinery": {
                                                "on_farm_energy": 0.0969,
                                                "manure_application": 0,
                                            },
                                            "upstream_manufacturing": {"fertilizer": 0.1327, "chemicals": 0.0085},
                                            "on_farm_ghg_emissions": {
                                                "soc": 0.77,
                                                "n2o_direct": 0.02,
                                                "n2o_indirect": 0.21,
                                                "ch4": -0.06,
                                            },
                                            "final_output": {
                                                "net_emission_factor": 1.1086,
                                                "emission_factor": 1.1641,
                                                "removal": 0,
                                            },
                                        },
                                    }
                                ],
                            },
                            {
                                "type": "Alfalfa",
                                "source": [
                                    {
                                        "year": 2020,
                                        "factual": {
                                            "on_farm_ghg_emissions": {
                                                "soc": -0.33,
                                                "n2o_direct": 0.74,
                                                "n2o_indirect": 0.19,
                                                "ch4": -0.03,
                                            }
                                        },
                                    }
                                ],
                            },
                        ],
                    }
                ]
            ],
        ),
    ] = None
    ecosys_data: Annotated[
        list[EcosysDatum] | None,
        Field(
            description="Ecosys GHG results for the field.",
            examples=[
                [
                    {"year": 2018, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {"year": 2019, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {"year": 2020, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {
                        "year": 2021,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                    {
                        "year": 2022,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                    {
                        "year": 2023,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                ]
            ],
        ),
    ] = None
    metadata: PipelineMetadata | None = None


class InterventionEcosysResponseResponse(HabiTerreModel):
    field_id: Annotated[UUID | None, Field(description="UUID for the field")] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    practice_data: Annotated[
        list[InterventionPracticeDataResponse] | None, Field(description="Historical and practice change year data")
    ] = None
    emission_breakdown: Annotated[
        list[EmissionBreakdown] | None,
        Field(
            description="Per-subfield, per-crop LCA emission breakdown. null when LCA data is not available.\n",
            examples=[
                [
                    {
                        "subfield_id": 0,
                        "crop": [
                            {
                                "type": "Spring Wheat",
                                "source": [
                                    {
                                        "year": 2023,
                                        "factual": {
                                            "energy_use_from_farm_machinery": {
                                                "on_farm_energy": 0.0969,
                                                "manure_application": 0,
                                            },
                                            "upstream_manufacturing": {"fertilizer": 0.1327, "chemicals": 0.0085},
                                            "on_farm_ghg_emissions": {
                                                "soc": 0.77,
                                                "n2o_direct": 0.02,
                                                "n2o_indirect": 0.21,
                                                "ch4": -0.06,
                                            },
                                            "final_output": {
                                                "net_emission_factor": 1.1086,
                                                "emission_factor": 1.1641,
                                                "removal": 0,
                                            },
                                        },
                                    }
                                ],
                            },
                            {
                                "type": "Alfalfa",
                                "source": [
                                    {
                                        "year": 2020,
                                        "factual": {
                                            "on_farm_ghg_emissions": {
                                                "soc": -0.33,
                                                "n2o_direct": 0.74,
                                                "n2o_indirect": 0.19,
                                                "ch4": -0.03,
                                            }
                                        },
                                    }
                                ],
                            },
                        ],
                    }
                ]
            ],
        ),
    ] = None
    ecosys_data: Annotated[
        list[EcosysDatum] | None,
        Field(
            description="Ecosys GHG results for the field.",
            examples=[
                [
                    {"year": 2018, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {"year": 2019, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {"year": 2020, "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0}},
                    {
                        "year": 2021,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                    {
                        "year": 2022,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                    {
                        "year": 2023,
                        "factual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                        "counterfactual": {"dsoc": 0, "n2o_direct": 0, "n2o_indirect": 0, "ch4": 0, "ghg": 0},
                    },
                ]
            ],
        ),
    ] = None
    metadata: PipelineMetadata | None = None


class InventoryPracticeDataRequest(HabiTerreModel):
    subfield_id: Annotated[float | None, Field(description="Subfield identifier.")] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    crop: Annotated[
        list[CropRequest] | None, Field(description="A list of crop data objects on the field.", title="CropList")
    ] = None
    tillage: Annotated[
        list[TillageRequest] | None,
        Field(description="A list of tillage data objects on the field.", title="TillageList"),
    ] = None
    fertilizer: Annotated[
        list[FertilizerRequest] | None,
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ] = None
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None


class InventoryPracticeDataResponse(HabiTerreModel):
    subfield_id: Annotated[float | None, Field(description="Subfield identifier.")] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    crop: Annotated[
        list[CropResponse] | None, Field(description="A list of crop data objects on the field.", title="CropList")
    ] = None
    tillage: Annotated[
        list[TillageResponse] | None,
        Field(description="A list of tillage data objects on the field.", title="TillageList"),
    ] = None
    fertilizer: Annotated[
        list[FertilizerResponse] | None,
        Field(description="A list of fertilizer data objects on the field.", title="FertilizerList"),
    ] = None
    manure: Annotated[
        list[Manure] | None, Field(description="A list of manure data objects on the field.", title="ManureList")
    ] = None


class InventoryEcosysResponseRequest(HabiTerreModel):
    field_id: Annotated[UUID | None, Field(description="UUID for the field")] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    practice_data: Annotated[
        list[InventoryPracticeDataRequest] | None, Field(description="Historical and practice change year data")
    ] = None
    emission_breakdown: Annotated[
        list[EmissionBreakdown] | None,
        Field(
            description="Per-subfield, per-crop LCA emission breakdown. null when LCA data is not available.\n",
            examples=[
                [
                    {
                        "subfield_id": 0,
                        "crop": [
                            {
                                "type": "Spring Wheat",
                                "source": [
                                    {
                                        "year": 2023,
                                        "factual": {
                                            "energy_use_from_farm_machinery": {
                                                "on_farm_energy": 0.0969,
                                                "manure_application": 0,
                                            },
                                            "upstream_manufacturing": {"fertilizer": 0.1327, "chemicals": 0.0085},
                                            "on_farm_ghg_emissions": {
                                                "soc": 0.77,
                                                "n2o_direct": 0.02,
                                                "n2o_indirect": 0.21,
                                                "ch4": -0.06,
                                            },
                                            "final_output": {
                                                "net_emission_factor": 1.1086,
                                                "emission_factor": 1.1641,
                                                "removal": 0,
                                            },
                                        },
                                    }
                                ],
                            },
                            {
                                "type": "Alfalfa",
                                "source": [
                                    {
                                        "year": 2020,
                                        "factual": {
                                            "on_farm_ghg_emissions": {
                                                "soc": -0.33,
                                                "n2o_direct": 0.74,
                                                "n2o_indirect": 0.19,
                                                "ch4": -0.03,
                                            }
                                        },
                                    }
                                ],
                            },
                        ],
                    }
                ]
            ],
        ),
    ] = None
    metadata: PipelineMetadata | None = None


class InventoryEcosysResponseResponse(HabiTerreModel):
    field_id: Annotated[UUID | None, Field(description="UUID for the field")] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    practice_data: Annotated[
        list[InventoryPracticeDataResponse] | None, Field(description="Historical and practice change year data")
    ] = None
    emission_breakdown: Annotated[
        list[EmissionBreakdown] | None,
        Field(
            description="Per-subfield, per-crop LCA emission breakdown. null when LCA data is not available.\n",
            examples=[
                [
                    {
                        "subfield_id": 0,
                        "crop": [
                            {
                                "type": "Spring Wheat",
                                "source": [
                                    {
                                        "year": 2023,
                                        "factual": {
                                            "energy_use_from_farm_machinery": {
                                                "on_farm_energy": 0.0969,
                                                "manure_application": 0,
                                            },
                                            "upstream_manufacturing": {"fertilizer": 0.1327, "chemicals": 0.0085},
                                            "on_farm_ghg_emissions": {
                                                "soc": 0.77,
                                                "n2o_direct": 0.02,
                                                "n2o_indirect": 0.21,
                                                "ch4": -0.06,
                                            },
                                            "final_output": {
                                                "net_emission_factor": 1.1086,
                                                "emission_factor": 1.1641,
                                                "removal": 0,
                                            },
                                        },
                                    }
                                ],
                            },
                            {
                                "type": "Alfalfa",
                                "source": [
                                    {
                                        "year": 2020,
                                        "factual": {
                                            "on_farm_ghg_emissions": {
                                                "soc": -0.33,
                                                "n2o_direct": 0.74,
                                                "n2o_indirect": 0.19,
                                                "ch4": -0.03,
                                            }
                                        },
                                    }
                                ],
                            },
                        ],
                    }
                ]
            ],
        ),
    ] = None
    metadata: PipelineMetadata | None = None


class InterventionReportDataRequest(HabiTerreModel):
    project_id: Annotated[UUID | None, Field(description="Project identifier")] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the ecosys and comet-planner reports."
        ),
    ] = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None
    project_type: Annotated[
        str | None, Field(description="The type of project for this order.", examples=["Intervention"])
    ] = None
    fields: Annotated[
        list[InterventionEcosysResponseRequest] | None,
        Field(description="A list of field objects containing ecosys report."),
    ] = None


class InterventionReportDataResponse(HabiTerreModel):
    project_id: Annotated[UUID | None, Field(description="Project identifier")] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the ecosys and comet-planner reports."
        ),
    ] = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None
    project_type: Annotated[
        str | None, Field(description="The type of project for this order.", examples=["Intervention"])
    ] = None
    fields: Annotated[
        list[InterventionEcosysResponseResponse] | None,
        Field(description="A list of field objects containing ecosys report."),
    ] = None


class InterventionReportRequest(HabiTerreModel):
    data: Annotated[
        InterventionReportDataRequest | None,
        Field(description="Contains the ecosys data", title="InterventionReportData"),
    ] = None


class InterventionReportResponse(HabiTerreModel):
    data: Annotated[
        InterventionReportDataResponse | None,
        Field(description="Contains the ecosys data", title="InterventionReportData"),
    ] = None


class InventoryReportDataRequest(HabiTerreModel):
    project_id: Annotated[UUID | None, Field(description="Project identifier")] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the ecosys and comet-planner reports."
        ),
    ] = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None
    project_type: Annotated[
        str | None, Field(description="The type of project for this order.", examples=["Inventory"])
    ] = None
    fields: Annotated[
        list[InventoryEcosysResponseRequest] | None,
        Field(description="A list of field objects containing ecosys report."),
    ] = None


class InventoryReportDataResponse(HabiTerreModel):
    project_id: Annotated[UUID | None, Field(description="Project identifier")] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Annotated[
        Status | None,
        Field(
            description="Status of the order. Once the status is `ORDER_FINISHED`, the user can fetch the ecosys and comet-planner reports."
        ),
    ] = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None
    project_type: Annotated[
        str | None, Field(description="The type of project for this order.", examples=["Inventory"])
    ] = None
    fields: Annotated[
        list[InventoryEcosysResponseResponse] | None,
        Field(description="A list of field objects containing ecosys report."),
    ] = None


class InventoryReportRequest(HabiTerreModel):
    data: Annotated[
        InventoryReportDataRequest | None, Field(description="Contains the ecosys data", title="InventoryReportData")
    ] = None


class InventoryReportResponse(HabiTerreModel):
    data: Annotated[
        InventoryReportDataResponse | None, Field(description="Contains the ecosys data", title="InventoryReportData")
    ] = None


class EcosysRequest(RootModel[InterventionReportRequest | InventoryReportRequest]):
    root: Annotated[
        InterventionReportRequest | InventoryReportRequest, Field(description="Successful response with ecosys data")
    ]


class EcosysResponse(RootModel[InterventionReportResponse | InventoryReportResponse]):
    root: Annotated[
        InterventionReportResponse | InventoryReportResponse, Field(description="Successful response with ecosys data")
    ]


class ProjectId(RootModel[UUID]):
    root: Annotated[UUID, Field(description="Project identifier")]


class CometPlannerYearlyData(HabiTerreModel):
    carbon_dioxide: Annotated[
        float | None, Field(description="Amount of carbon dioxide in metric tons", examples=[6.73])
    ] = None
    nitrogen: Annotated[float | None, Field(description="Amount of nitrogen in metric tons", examples=[-1.81])] = None
    methane: Annotated[float | None, Field(description="Amount of methane in metric tons", examples=[0])] = None
    total_co2_equivalent: Annotated[
        float | None, Field(description="Total carbon dioxide equivalent in metric tons", examples=[4.92])
    ] = None


class Year(HabiTerreModel):
    carbon_dioxide: Annotated[
        float | None, Field(description="Amount of carbon dioxide in metric tons", examples=[6.73])
    ] = None
    nitrogen: Annotated[float | None, Field(description="Amount of nitrogen in metric tons", examples=[-1.81])] = None
    methane: Annotated[float | None, Field(description="Amount of methane in metric tons", examples=[0])] = None
    total_co2_equivalent: Annotated[
        float | None, Field(description="Total carbon dioxide equivalent in metric tons", examples=[4.92])
    ] = None


class CometPlannerData(HabiTerreModel):
    year: Annotated[Year | None, Field(description="CPS year")] = None


class CometPlannerField(HabiTerreModel):
    field_id: Annotated[UUID | None, Field(description="UUID for the field")] = None
    comet_planner_data: Annotated[
        CometPlannerData | None,
        Field(
            description="Comet planner data",
            examples=[
                {"2024": {"carbon_dioxide": 6.73, "nitrogen": -1.81, "methane": 0, "total_co2_equivalent": 4.92}}
            ],
        ),
    ] = None
    geometry: Annotated[
        str | None,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ] = None
    user_fid: Annotated[
        str | None,
        Field(
            description="The custom ID that the client assigns to this field. Note that this ID is intended be used as record keeping purposes by the client (like a tag). HabiTerre will only enforce this ID is unique within the same order, and will still generate a separate UUID for each field.",
            examples=["123-456-789"],
        ),
    ] = None


class CometPlannerReport(HabiTerreModel):
    fields: Annotated[
        list[CometPlannerField] | None, Field(description="A list of field objects containing ecosys report.")
    ] = None
    name: Annotated[str | None, Field(description="Order Name.", examples=["My new order"])] = None
    crs: Annotated[
        str | None,
        Field(description="The Coordinate Reference System (CRS) for the field boundary geometries in this order."),
    ] = "EPSG:4326"
    status: Status | None = None
    order_id: Annotated[UUID | None, Field(description="UUID for the order")] = None


class ApiVersion(HabiTerreModel):
    API: Annotated[str | None, Field(examples=["v1.0.0"])] = None


class CometPlanner(HabiTerreModel):
    data: Annotated[
        CometPlannerReport | None,
        Field(description="Contains the conservation planning data", title="CometPlannerReport"),
    ] = None
    version: Annotated[ApiVersion | None, Field(description="Contains API version information", title="ApiVersion")] = (
        None
    )


class FieldBoundary(HabiTerreModel):
    field_boundaries: Annotated[
        str,
        Field(
            description="WKT representation of the field boundary. The geometry type is either Polygon or MultiPolygon.",
            examples=[
                "POLYGON((-89.24726711599621 40.46755654139153,-89.25193022313758 40.46749158563945,-89.25198919321441 40.47102820419912,\n-89.24885929937489 40.471054844245025,-89.24739184746409 40.471071959939735,-89.24726711599621 40.46755654139153))\n"
            ],
        ),
    ]
