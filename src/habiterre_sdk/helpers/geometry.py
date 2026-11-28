"""Turn client geometries into the WKT the API expects. Requires the `geo` extra: pip install "habiterre-sdk[geo]"."""

from collections.abc import Mapping
from typing import Any

try:
    import numpy as np
    from numpy.typing import NDArray
    from pyproj import Transformer
    from shapely import MultiPolygon, Point, Polygon, from_wkt, make_valid, to_wkt, transform
    from shapely.geometry import shape
    from shapely.geometry.base import BaseGeometry
except ImportError as import_error:
    raise ImportError('Geometry helpers need the geo extra: pip install "habiterre-sdk[geo]"') from import_error

API_CRS = "EPSG:4326"
WKT_DECIMAL_PLACES = 7

GeometryInput = str | Mapping[str, Any] | BaseGeometry


def to_field_wkt(geometry: GeometryInput, source_crs: str = API_CRS) -> str:
    """Return a valid Polygon or MultiPolygon WKT in EPSG:4326 from WKT, GeoJSON, or a shapely geometry."""
    polygon = _to_polygon(make_valid(_reproject(_to_shape(geometry), source_crs)))
    return to_wkt(polygon, rounding_precision=WKT_DECIMAL_PLACES)


def to_point_wkt(longitude: float, latitude: float, source_crs: str = API_CRS) -> str:
    """Return a soil sample POINT WKT in EPSG:4326. Note the order: longitude first."""
    point = _reproject(Point(longitude, latitude), source_crs)
    return to_wkt(point, rounding_precision=WKT_DECIMAL_PLACES)


def _to_shape(geometry: GeometryInput) -> BaseGeometry:
    if isinstance(geometry, BaseGeometry):
        return geometry
    if isinstance(geometry, str):
        return from_wkt(geometry)
    return shape(dict(geometry))


def _reproject(geometry: BaseGeometry, source_crs: str) -> BaseGeometry:
    if source_crs == API_CRS:
        return geometry
    transformer = Transformer.from_crs(source_crs, API_CRS, always_xy=True)

    def project(coordinates: NDArray[np.float64]) -> NDArray[np.float64]:
        projected = np.empty_like(coordinates)
        projected[:, 0], projected[:, 1] = transformer.transform(coordinates[:, 0], coordinates[:, 1])
        return projected

    return transform(geometry, project)


def _to_polygon(geometry: BaseGeometry) -> Polygon | MultiPolygon:
    if isinstance(geometry, Polygon | MultiPolygon):
        return geometry
    polygons = [part for part in getattr(geometry, "geoms", []) if isinstance(part, Polygon)]
    if not polygons:
        raise ValueError(f"Field geometry must be a Polygon or MultiPolygon, got {geometry.geom_type}")
    return polygons[0] if len(polygons) == 1 else MultiPolygon(polygons)
