# this_file: tests/test_fontlab_api.py
"""Compare the merged declarations with Proteus/Resources/fontlab_python_api.json."""

import ast
import json
import os
from pathlib import Path

import pytest

from fontlab_echopy.tooling.generate import source_name

STUB = Path(__file__).resolve().parents[1] / "src/fontlab_echopy/fontlab.pyi"

# build_python_api_spec.py retains FL7 methods absent from the 9.2 binding tables.
LEGACY = {
    "flCanvas": {"clear"},
    "flContour": {
        "addInterval",
        "addMarker",
        "addMarkers",
        "appendMarkers",
        "checkFa",
        "clearIntervals",
        "clearMarkers",
        "convertClToT",
        "convertExToCl",
        "convertTtoCl",
        "getIntervals",
        "getSideOf",
        "intervals",
        "markers",
        "removeMarker",
    },
    "flGlyph": {"getFastFontGateData", "issele"},
    "flLayer": {"fillFgHints"},
    "flPackage": {"collectShapes"},
    "flPreferences": {
        "setEnabledHorizontalTextBlockAlignment",
        "textBlockAlignmentCenter",
    },
}


def test_fontlab_stub_covers_native_names() -> None:
    path = os.getenv("FONTLAB_API_JSON")
    if not path:
        pytest.skip("Set FONTLAB_API_JSON to Proteus/Resources/fontlab_python_api.json")

    api = json.loads(Path(path).read_text(encoding="utf-8"))
    tree = ast.parse(STUB.read_text(encoding="utf-8"))
    classes = {node.name: node for node in tree.body if isinstance(node, ast.ClassDef)}
    missing = set(api["fl"]["fn"]) - {
        n.name for n in tree.body if isinstance(n, ast.FunctionDef)
    }
    # Registration commented out or compiled out in 9.2.
    for name in set(api["fl"]["c"]) - {"flContourMarker", "flPropertiesProcessor"}:
        if name not in classes:
            missing.add(name)
            continue
        if name in {"YPanelManager", "YPanelWidget"}:
            continue  # Only the Qt wrappers were observed in the host.
        entry = api["c"][name]
        # pd contains current binding properties. p also contains historical aliases.
        expected = {
            p.removeprefix(f"fontlab.{name}.")
            for p in entry.get("pd", entry.get("p", ()))
        }
        expected.update(entry["m"])
        expected.update(entry.get("s", ()))
        expected.difference_update(LEGACY.get(name, ()))
        expected.discard("removeProperty")  # Historical flObject method and its copies.
        # Disabled by PROPERTIES_PROCESSING_FL_OFF.
        expected.difference_update(
            {"propertiesProcessor", "initPropertiesProcessor", "bindCapProperties"}
        )
        body = classes[name].body
        actual = {n.name for n in body if isinstance(n, ast.FunctionDef)}
        actual.update(n.target.id for n in body if isinstance(n, ast.AnnAssign))
        missing.update(
            f"{name}.{member}"
            for member in expected
            if not member.startswith("_") and source_name(member) not in actual
        )
    assert not missing, sorted(missing)
