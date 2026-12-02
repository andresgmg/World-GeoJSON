"""Intermediate levels: the ones between ADM1 and the municipal tier."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from wgj import fetch, paths, validate
from wgj import finalize as fz
from wgj.geojson_io import serialise
from wgj.registry import intermediate_levels

ENTRY = {
    "municipal_level": "ADM4",
    "source": "geoboundaries",
    "intermediate_levels": {
        "ADM3": {"en": "Province", "es": "Provincia"},
        "ADM2": {"en": "Region", "es": "Región"},
    },
}


def square(x: float, y: float, size: float = 1.0) -> dict:
    ring = [[x, y], [x + size, y], [x + size, y + size], [x, y + size], [x, y]]
    return {"type": "Polygon", "coordinates": [ring]}


def feat(level: str, name: str, geometry: dict, **extra: str) -> dict:
    props = {"shapeName": name, "shapeISO": "", "shapeGroup": "XXX", "shapeType": level}
    props.update(extra)
    return {
        "type": "Feature",
        "id": f"XXX:{level}:{name}",
        "properties": props,
        "geometry": geometry,
    }


def test_intermediate_levels_are_ordered() -> None:
    assert intermediate_levels(ENTRY) == ["ADM2", "ADM3"]
    assert intermediate_levels({"municipal_level": "ADM2"}) == []


def test_intermediate_and_municipal_levels_hang_off_adm1(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    d = tmp_path / "XXX"
    (d / "ADM4").mkdir(parents=True)
    adm1 = [feat("ADM1", "North", square(0, 0), shapeISO="XX-N")]
    adm1[0]["id"] = "XXX:ADM1:XX-N"
    (d / "XXX_ADM1.geojson").write_bytes(serialise(adm1))
    (d / "XXX_ADM2.geojson").write_bytes(
        serialise([feat("ADM2", "Hills", square(0, 0), adm1ISO="XX-N", src_shape_id="A")])
    )
    (d / "XXX_ADM3.geojson").write_bytes(
        serialise([feat("ADM3", "Lake", square(0, 0, 0.5), adm1ISO="XX-N", src_shape_id="B")])
    )
    muni = [feat("ADM4", "Town", square(0, 0, 0.25), adm1ISO="XX-N", src_shape_id="C")]
    (d / "XXX_ADM4.geojson").write_bytes(serialise(muni))
    (d / "ADM4" / "XX-N.geojson").write_bytes(serialise(muni))
    monkeypatch.setattr(fz, "countries", lambda: {"XXX": ENTRY})

    c = fz.Country(d)
    c.finalize()
    props = {
        p.name: json.loads(b)["features"][0]["properties"]
        for p, b in c.outputs.items()
        if p.parent == d
    }
    for name in ("XXX_ADM2.geojson", "XXX_ADM3.geojson", "XXX_ADM4.geojson"):
        assert props[name]["adm1ISO"] == "XX-N"
        assert props[name]["parentISO"] == "XX-N"
        assert props[name]["parentID"] == "XXX:ADM1:XX-N"

    # Idempotent: a second pass over its own output changes nothing.
    c.write()
    again = fz.Country(d)
    again.finalize()
    assert again.stale() == []


def test_registry_rejects_an_intermediate_level_outside_the_range(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    good = {
        "iso_a2": "XX",
        "m49_region": "Southern Europe",
        "name": {"en": "X", "es": "X"},
        **ENTRY,
    }
    bad = {**good, "municipal_level": "ADM3"}  # ADM3 is not above ADM3
    monkeypatch.setattr(validate, "raw_registry", lambda _name: {"XXX": good})
    report = validate.Report()
    validate.check_registry(report)
    assert report.ok

    monkeypatch.setattr(validate, "raw_registry", lambda _name: {"XXX": bad})
    report = validate.Report()
    validate.check_registry(report)
    assert not report.ok


def test_fetch_plans_intermediate_levels(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(fetch, "countries", lambda: {"XXX": ENTRY})
    catalogue = [
        {
            "boundaryISO": "XXX",
            "boundaryType": lvl,
            "boundaryLicense": "Public Domain",
            "gjDownloadURL": f"https://example.org/{lvl}",
        }
        for lvl in ("ADM1", "ADM2", "ADM3", "ADM4", "ADM5")
    ]
    monkeypatch.setattr(fetch, "geoboundaries_catalogue", lambda: catalogue)
    accepted, _ = fetch.plan({"XXX"})
    assert sorted(r["level"] for r in accepted) == ["ADM1", "ADM2", "ADM3", "ADM4"]


@pytest.mark.mapshaper
def test_build_intermediate_only_joins_the_committed_adm1(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    if shutil.which("node") is None or not (paths.REPO / "node_modules" / "mapshaper").exists():
        pytest.skip("node + mapshaper not installed (npm ci)")
    from wgj.sources import geoboundaries as gb

    cache = tmp_path / "cache"
    (cache / "geoboundaries").mkdir(parents=True)
    out = tmp_path / "earth"
    (out / "XXX").mkdir(parents=True)
    monkeypatch.setattr(gb, "CACHE", cache)
    monkeypatch.setattr(gb, "earth", lambda: out)

    # Committed ADM1: the published shapeISO is empty, the key is in the id.
    adm1 = [feat("ADM1", "West", square(0, 0, 2)), feat("ADM1", "East", square(2, 0, 2))]
    adm1[0]["id"], adm1[1]["id"] = "XXX:ADM1:west", "XXX:ADM1:east"
    committed = serialise(adm1)
    (out / "XXX" / "XXX_ADM1.geojson").write_bytes(committed)

    src = {
        "type": "FeatureCollection",
        "features": [
            feat("ADM2", "A", square(0.2, 0.2), shapeID="S1"),
            feat("ADM2", "B", square(2.2, 0.2), shapeID="S2"),
            feat("ADM2", "Sea", square(10, 10), shapeID="S3"),
        ],
    }
    (cache / "geoboundaries" / "XXX_ADM2.geojson").write_text(json.dumps(src), "utf-8")

    entry = {**ENTRY, "intermediate_levels": {"ADM2": {"en": "R", "es": "R"}}}
    results = gb.build_intermediate_only("XXX", entry)

    assert [r["level"] for r in results] == ["ADM2"]
    assert results[0]["unassigned"] == 1
    built = json.loads((out / "XXX" / "XXX_ADM2.geojson").read_text("utf-8"))
    parents = {f["properties"]["shapeName"]: f["properties"]["adm1ISO"] for f in built["features"]}
    assert parents == {"A": "west", "B": "east", "Sea": "unassigned"}
    assert not (out / "XXX" / "ADM2").exists()  # never split
    assert (out / "XXX" / "XXX_ADM1.geojson").read_bytes() == committed
