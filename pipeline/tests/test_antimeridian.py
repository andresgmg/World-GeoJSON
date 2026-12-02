from __future__ import annotations

from wgj.antimeridian import crosses, split_geometry


def _area(ring: list[list[float]]) -> float:
    return 0.5 * abs(
        sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))
    )


def _longitudes(geom: dict) -> list[float]:
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    return [p[0] for poly in polys for ring in poly for p in ring]


def test_a_geometry_inside_the_range_is_returned_as_is() -> None:
    g = {"type": "Polygon", "coordinates": [[[170, -10], [179, -10], [179, -5], [170, -10]]]}
    assert not crosses(g)
    assert split_geometry(g) is g


def test_a_ring_cut_at_180_upstream_is_left_alone() -> None:
    # Natural Earth's Chukotka: an edge running along x = 180 is not a crossing.
    g = {
        "type": "Polygon",
        "coordinates": [[[175, 60], [180, 60], [180, 70], [175, 70], [175, 60]]],
    }
    assert split_geometry(g) is g


def test_coordinates_past_180_are_cut_into_two_polygons() -> None:
    # A Fiji-like square from 178° to 182° (= −178°).
    g = {
        "type": "Polygon",
        "coordinates": [[[178, -18], [182, -18], [182, -16], [178, -16], [178, -18]]],
    }
    out = split_geometry(g)
    assert out["type"] == "MultiPolygon"
    assert len(out["coordinates"]) == 2
    assert all(-180 <= x <= 180 for x in _longitudes(out))
    total = sum(_area(poly[0]) for poly in out["coordinates"])
    assert abs(total - 8) < 1e-9


def test_a_jump_from_plus_to_minus_179_is_cut() -> None:
    g = {
        "type": "Polygon",
        "coordinates": [[[179, -18], [-179, -18], [-179, -16], [179, -16], [179, -18]]],
    }
    assert crosses(g)
    out = split_geometry(g)
    assert out["type"] == "MultiPolygon"
    wests = sorted(min(p[0] for p in poly[0]) for poly in out["coordinates"])
    assert wests == [-180, 179]
    assert abs(sum(_area(poly[0]) for poly in out["coordinates"]) - 4) < 1e-9


def test_a_hole_follows_its_shell() -> None:
    shell = [[178, -20], [182, -20], [182, -14], [178, -14], [178, -20]]
    hole = [[178.5, -19], [179.5, -19], [179.5, -18], [178.5, -18], [178.5, -19]]
    out = split_geometry({"type": "Polygon", "coordinates": [shell, hole]})
    east_of_179 = [poly for poly in out["coordinates"] if min(p[0] for p in poly[0]) >= 178]
    assert len(east_of_179) == 1 and len(east_of_179[0]) == 2


def test_other_parts_of_a_multipolygon_are_kept() -> None:
    keep = [[[10, 10], [11, 10], [11, 11], [10, 10]]]
    cut = [[[179, 0], [181, 0], [181, 1], [179, 1], [179, 0]]]
    out = split_geometry({"type": "MultiPolygon", "coordinates": [keep, cut]})
    assert out["coordinates"][0] is keep
    assert len(out["coordinates"]) == 3
