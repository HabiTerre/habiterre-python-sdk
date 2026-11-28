"""Convert metric rates to the units the HabiTerre API accepts (lbs/ac, gal/ac, tons/ac)."""

POUNDS_PER_ACRE_PER_KILOGRAM_PER_HECTARE = 0.892179
GALLONS_PER_ACRE_PER_LITER_PER_HECTARE = 0.106907
SHORT_TONS_PER_ACRE_PER_TONNE_PER_HECTARE = 0.446090


def kg_per_ha_to_lbs_per_ac(value: float) -> float:
    return value * POUNDS_PER_ACRE_PER_KILOGRAM_PER_HECTARE


def liters_per_ha_to_gal_per_ac(value: float) -> float:
    """US gallons."""
    return value * GALLONS_PER_ACRE_PER_LITER_PER_HECTARE


def tonnes_per_ha_to_tons_per_ac(value: float) -> float:
    """Metric tonnes per hectare to US short tons per acre."""
    return value * SHORT_TONS_PER_ACRE_PER_TONNE_PER_HECTARE
