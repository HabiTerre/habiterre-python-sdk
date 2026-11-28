import pytest
from shapely import from_wkt

from habiterre_sdk.helpers import chunk_fields, kg_per_ha_to_lbs_per_ac, liters_per_ha_to_gal_per_ac
from habiterre_sdk.helpers.geometry import to_field_wkt, to_point_wkt


def test_kg_per_ha_to_lbs_per_ac() -> None:
    assert kg_per_ha_to_lbs_per_ac(100) == pytest.approx(89.2179)


def test_liters_per_ha_to_gal_per_ac() -> None:
    assert liters_per_ha_to_gal_per_ac(100) == pytest.approx(10.6907)


def test_chunk_fields_splits_at_limit() -> None:
    actual_chunks = chunk_fields(list(range(2500)))
    assert [len(chunk) for chunk in actual_chunks] == [1000, 1000, 500]


def test_chunk_fields_rejects_size_over_limit() -> None:
    with pytest.raises(ValueError):
        chunk_fields([1, 2, 3], size=1001)


def test_to_field_wkt_accepts_geojson() -> None:
    input_geojson = {
        "type": "Polygon",
        "coordinates": [[[-89.25, 40.46], [-89.24, 40.46], [-89.24, 40.47], [-89.25, 40.47], [-89.25, 40.46]]],
    }
    actual_wkt = to_field_wkt(input_geojson)
    assert actual_wkt.startswith("POLYGON")


def test_to_field_wkt_reprojects_utm_to_wgs84() -> None:
    input_wkt = "POLYGON((300000 4480000,301000 4480000,301000 4481000,300000 4481000,300000 4480000))"
    actual_polygon = from_wkt(to_field_wkt(input_wkt, source_crs="EPSG:32616"))
    longitude, latitude = actual_polygon.exterior.coords[0]
    assert -91 < longitude < -88
    assert 40 < latitude < 41


def test_to_field_wkt_repairs_self_intersecting_polygon() -> None:
    input_bowtie = "POLYGON((0 0,1 1,1 0,0 1,0 0))"
    actual_geometry = from_wkt(to_field_wkt(input_bowtie))
    assert actual_geometry.is_valid
    assert actual_geometry.geom_type in ("Polygon", "MultiPolygon")


def test_to_field_wkt_rejects_points() -> None:
    with pytest.raises(ValueError):
        to_field_wkt("POINT(-89.25 40.46)")


def test_to_point_wkt_uses_longitude_first() -> None:
    assert to_point_wkt(-90.0851, 40.53223) == "POINT (-90.0851 40.53223)"
