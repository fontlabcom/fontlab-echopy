# this_file: tests/test_provenance_refresh.py
"""Regeneration must never ship stale native coverage or overlay identities."""

import hashlib
import json
import shutil

import pytest

from fontlab_echopy.tooling.generate import generate
from fontlab_echopy.tooling.merge import merge


def test_merge_when_capture_changes_then_packaged_provenance_refreshes_and_sources_survive(
    tmp_path,
):
    raw, output = tmp_path / "raw", tmp_path / "output"
    output.mkdir()
    original_sources = [
        {"repository": "https://example.com/original", "revision": "original-revision"}
    ]
    (output / "_provenance.json").write_text(
        json.dumps({"sources": original_sources, "native_coverage": {"stale": True}})
    )
    generate(
        {"modules": {"fontlab": {"namespace": {"classes": [{"name": "Node"}]}}}}, raw
    )
    overlay = tmp_path / "manual.json"
    overlay.write_text(
        json.dumps({"fontlab.Node": {"doc": "Readable node documentation."}})
    )
    merge(raw, output, [overlay])
    proof = json.loads((output / "_provenance.json").read_text())
    assert proof["sources"] == original_sources, "migration source history changed"
    assert proof["native_coverage"]["modules"]["fontlab"]["classes"] == 1
    assert (
        proof["overlays"][0]["sha256"]
        == hashlib.sha256(overlay.read_bytes()).hexdigest()
    )
    assert (
        proof["merged_outputs"]["fontlab.pyi"]
        == hashlib.sha256((output / "fontlab.pyi").read_bytes()).hexdigest()
    )


def test_merge_when_formatted_then_hash_final_outputs_only(tmp_path, monkeypatch):
    import subprocess
    from pathlib import Path

    from fontlab_echopy.tooling.cli import main

    raw, output = tmp_path / "raw", tmp_path / "output"
    raw.mkdir()
    (raw / "fontlab.py").write_text("class Node: ...\n")
    output.mkdir()
    (output / "helper.py").write_text("keep = True\n")

    def format_outputs(command, **kwargs):
        assert command[:3] == ["ruff", "format", "--"]
        assert kwargs["check"]
        for path in command[3:]:
            with Path(path).open("a") as stream:
                stream.write("# formatted\n")

    monkeypatch.setattr(shutil, "which", lambda name: name)
    monkeypatch.setattr(subprocess, "run", format_outputs)
    main(["merge", str(raw), str(output), "--format"])
    proof = json.loads((output / "_provenance.json").read_text())
    assert (output / "_provenance.json").read_text().startswith('{\n\t"')
    assert (output / "helper.py").read_text() == "keep = True\n"
    for filename, digest in proof["merged_outputs"].items():
        data = (output / filename).read_bytes()
        assert data.endswith(b"# formatted\n")
        assert hashlib.sha256(data).hexdigest() == digest


def test_format_when_ruff_missing_then_no_output(tmp_path, monkeypatch, capsys):
    from fontlab_echopy.tooling.cli import main

    monkeypatch.setattr(shutil, "which", lambda name: None)
    output = tmp_path / "output"
    with pytest.raises(SystemExit) as exc:
        main(["merge", str(tmp_path / "raw"), str(output), "--format"])
    assert exc.value.code == 2
    assert "--format requires ruff on PATH" in capsys.readouterr().err
    assert not output.exists()
