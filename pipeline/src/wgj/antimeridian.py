"""Cut polygons that cross the antimeridian, as RFC 7946 §3.1.9 asks.

Natural Earth and most geoBoundaries files already arrive cut at 180°, so on
the data published so far this is a no-op. Oceania is where it stops being
one: an upstream ring may run past 180° (Fiji, Kiribati, Tuvalu, the
Chathams) or jump from +179.9 to −179.9 between two vertices, which a
renderer draws as a band across the whole map.

`split_geometry` unwraps each ring so consecutive vertices are never more than
180° apart, clips it to each 360°-wide window it touches and shifts the pieces
back into −180…180. Pure Python (Sutherland–Hodgman against two half-planes),
so `wgj finalize` keeps needing no GIS library. Holes are clipped to the same
window as their shell. A geometry that needs no cut is returned unchanged,
the same object, so finalize stays byte-stable on everything else.
"""

from __future__ import annotations

import math
from typing import Any

Ring = list[list[float]]
Polygon = list[Ring]


def _unwrap(ring: Ring) -> Ring:
    """The ring with ±360 added where consecutive longitudes jump by more than 180°."""
    out: Ring = []
    offset = 0.0
    prev: float | None = None
    for pt in ring:
        x = pt[0]
        if prev is not None:
            d = x + offset - prev
            if d > 180:
                offset -= 360
            elif d < -180:
                offset += 360
        nx = x + offset
        out.append([nx, *pt[1:]])
        prev = nx
    return out


def _clip(ring: Ring, x0: float, keep_right: bool) -> Ring:
    """Sutherland–Hodgman against the vertical line x = x0."""

    def inside(p: list[float]) -> bool:
        return p[0] >= x0 if keep_right else p[0] <= x0

    def cut(a: list[float], b: list[float]) -> list[float]:
        t = (x0 - a[0]) / (b[0] - a[0])
        return [x0, a[1] + t * (b[1] - a[1])]

    pts = ring[:-1] if len(ring) > 1 and ring[0] == ring[-1] else ring
    out: Ring = []
    for i, cur in enumerate(pts):
        prev = pts[i - 1]
        if inside(cur):
            if not inside(prev):
                out.append(cut(prev, cur))
            out.append(cur)
        elif inside(prev):
            out.append(cut(prev, cur))
    if out:
        out.append(list(out[0]))
    return out


def _area(ring: Ring) -> float:
    return 0.5 * sum(
        ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1)
    )


def _in_range(ring: Ring) -> bool:
    return all(-180 <= p[0] <= 180 for p in ring)


def _crosses(polygon: Polygon) -> bool:
    for ring in polygon:
        if not _in_range(ring):
            return True
        if any(abs(ring[i + 1][0] - ring[i][0]) > 180 for i in range(len(ring) - 1)):
            return True
    return False


def _split_polygon(polygon: Polygon) -> list[Polygon]:
    rings = [_unwrap(r) for r in polygon]
    xs = [p[0] for r in rings for p in r]
    lo = math.floor((min(xs) + 180) / 360)
    hi = math.floor((max(xs) + 180) / 360)
    pieces: list[Polygon] = []
    for k in range(lo, hi + 1):
        west, east, shift = k * 360 - 180, k * 360 + 180, -k * 360
        clipped = []
        for ring in rings:
            r = _clip(_clip(ring, west, keep_right=True), east, keep_right=False)
            if len(r) >= 4 and abs(_area(r)) > 0:
                clipped.append([[round(p[0] + shift, 9), p[1]] for p in r])
            elif not clipped:
                break  # no shell in this window: its holes are not either
        if clipped:
            pieces.append(clipped)
    return pieces


def crosses(geometry: dict[str, Any]) -> bool:
    """True when a Polygon or MultiPolygon needs cutting at 180°."""
    t = geometry.get("type")
    if t == "Polygon":
        return _crosses(geometry["coordinates"])
    if t == "MultiPolygon":
        return any(_crosses(p) for p in geometry["coordinates"])
    return False


def split_geometry(geometry: dict[str, Any]) -> dict[str, Any]:
    """The geometry cut at the antimeridian; the same object when no cut is needed."""
    if not crosses(geometry):
        return geometry
    polys = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    out: list[Polygon] = []
    for poly in polys:
        out.extend(_split_polygon(poly) if _crosses(poly) else [poly])
    if len(out) == 1:
        return {"type": "Polygon", "coordinates": out[0]}
    return {"type": "MultiPolygon", "coordinates": out}
