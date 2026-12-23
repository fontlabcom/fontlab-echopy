# this_file: tests/test_bones.py
"""Check the 9.2 geometry overlay against a capture that predates bones."""

import ast
from pathlib import Path

import pytest

from fontlab_echopy.tooling.merge import merge


@pytest.fixture
def stub(tmp_path: Path) -> str:
    raw = tmp_path / "raw"
    raw.mkdir()
    (raw / "fontlab.py").write_text("class flLayer: ...\n")
    merge(raw, tmp_path, [Path(__file__).parents[1] / "patches/manual.json"])
    return (tmp_path / "fontlab.pyi").read_text()


def test_get_bones_layer_when_unavailable_then_none(stub: str) -> None:
    assert "def getBonesLayer(self, create: bool) -> flLayer | None:" in stub
    assert "None" in stub.split("def getBonesLayer", 1)[1].split('"""')[1]


def test_bones_constructor_when_merged_then_both_fields_optional(stub: str) -> None:
    bones = stub.split("class flLayerBones:", 1)[1]
    assert (
        "def __init__(self, shapes: list[flShape]=..., metadata: dict[str, Any]=...) -> None:"
        in bones
    )


@pytest.mark.parametrize("name", ["mask", "bones"])
def test_geometry_when_merged_then_documents_copy_and_ignored_writes(
    stub: str, name: str
) -> None:
    layer = next(
        n
        for n in ast.parse(stub).body
        if isinstance(n, ast.ClassDef) and n.name == "flLayer"
    )
    for field, doc in zip(layer.body, layer.body[1:], strict=False):
        if isinstance(field, ast.AnnAssign) and field.target.id == name:
            text = ast.literal_eval(doc.value)
            assert "copy" in text and "silently" in text and "instance" in text
            return
    pytest.fail(f"missing flLayer.{name}")
