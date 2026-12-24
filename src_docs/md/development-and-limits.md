---
this_file: src_docs/md/development-and-limits.md
---

# Development and limits

## Regeneration

The inputs and outputs are independent:

- `generated/`: raw source generated from native metadata.
- `patches/manual.json`: maintained docs, typing, and explicit extensions.
- `enrichment/qt5.json`: fetched and parsed upstream documentation/signatures.
- `enrichment/fontlab-proteus.json` and `enrichment/fontpr-mcp.json`: reference overlays.
- `src/fontlab_echopy/`: merged declarations, runtime support and tools.
- `src/echopy/`: import alias package.
- `reports/`: native coverage and upstream URLs, hashes and coverage gaps.

Discovery unions advertised names with direct namespace dictionary keys, retaining
public API names hidden by a custom `__dir__`. PythonQt child discovery also
uses a snapshot of loaded module names and qualified imports for children absent
from root attributes. Root objects take precedence over registry/import objects;
nested registry paths identify their immediate child. Ordinary discovery failures
remain explicit in capture and generation reports; an absent optional child is
distinguished from a missing dependency. Failed root getters are not retried,
and execution deadlines/interrupts propagate. This tooling repair does not
refresh the retained captures or establish native completeness. Existing native
capture holds remain applicable.

First run `examples/capture_in_fontlab.py` inside FontLab. It writes an API-only
capture to your user cache, with no member limits and no method calls. Captures
are local inputs, not distribution contents. Then, from this checkout:

```sh
uv run fontlab-echopy generate ~/.cache/fontlab-echopy/native.json generated
uv run --extra enrich fontlab-echopy enrich ~/.cache/fontlab-echopy/native.json enrichment/qt5.json \
  --cache .cache/upstream
uv run fontlab-echopy merge generated src/fontlab_echopy --format \
  --overlay enrichment/qt5.json --overlay enrichment/fontlab-proteus.json \
  --overlay enrichment/fontpr-mcp.json --overlay patches/manual.json
```

With `--format`, `merge` and `pipeline` run `ruff format` on merged files before
recording their hashes. Put `ruff` on PATH before using the option.

`enrichment/fontlab-proteus.json` comes from FontLab's Proteus API articles and
`enrichment/fontpr-mcp.json` from the FontLab MCP specification. Rebuild them
when those sources change. Supply local reference paths, for example under
an untracked `vendor/` directory:

```sh
uv run fontlab-echopy proteus-docs --api-docs vendor/api-docs --output enrichment/fontlab-proteus.json
uv run fontlab-echopy mcp-docs --mcp-json vendor/mcp/fontlab-mcp.json --output enrichment/fontpr-mcp.json
```

After merging the rebuilt overlays, refresh the index:

```sh
uv run fontlab-echopy llms --output src_docs/md/llms.txt
```

Reference prose replaces placeholder class leads such as `flGlyph representation`; constructors, native bases, manual notes (under
`Supplemental documentation:`) and `Source:` lines follow it. `fontpr` tool
stubs get keyword-only signatures from the MCP input schemas. The MCP overlay
writer also supplies reviewed fallback declarations for the two 9.2 geometry
tools.
`src_docs/md/llms.txt` is a compact index of the `fontlab`, `fontgate`, `fontpr`
and `FL` classes and functions, published at the site root.

The repeatable one-command equivalent captures inside FontLab if `--capture`
is omitted. Outside FontLab, supply a previously captured file:

```sh
uv run --extra enrich fontlab-echopy pipeline --capture ~/.cache/fontlab-echopy/native.json \
  --raw generated --output src/fontlab_echopy --qt-cache .cache/upstream \
  --qt-overlay enrichment/qt5.json --overlay enrichment/fontlab-proteus.json \
  --overlay enrichment/fontpr-mcp.json --overlay patches/manual.json --reports reports
```

The pipeline also writes `_identities.json` into the merged package: every
captured scope, name, class member and constructor, the capture hash, the
native spelling of each sanitized identity (`QPainter::PixmapFragment` →
`QPainter__PixmapFragment`, `QWidget.raise` → `QWidget.raise_`), maintained
extensions, unmatched overlay targets and enrichment gaps. Documentation builds
reconcile their coverage against it without the raw capture. A standalone
`merge` keeps `_identities.json` when the recorded capture identity, unmatched
overlay targets and maintained extension keys are unchanged. Raw input without
a capture identity leaves the recorded identity in place. To refresh or check
the manifest without regenerating sidecars:

```sh
uv run fontlab-echopy identities path/to/native.json src/fontlab_echopy
uv run fontlab-echopy verify-identities path/to/native.json src/fontlab_echopy
```

Both refuse a capture other than the generation input recorded in
`_provenance.json`, and fail when two native names map to one source name.

`pipeline --retain PythonQt` regenerates every other module from the new
capture but keeps PythonQt's raw files, stubs, coverage and identity rows from
the earlier one. Its rows go to `_retained_identities.json`, and
`_provenance.json` `retained_scopes` records their source capture and hash;
`verify-identities` fails if that file changes. Use it when a capture is
incomplete for one module, such as a fresh session that has not yet registered
the `PythonQt.private` wrappers. Omit `--qt-cache` and `--qt-overlay` with this
option. Pass the existing Qt overlay as the first `--overlay` instead.
Retained scopes are pinned
by hash, and the hash sits in `_provenance.json` inside the package, so a
coordinated edit of both files would pass; they cannot be re-derived from a
capture until a full recapture replaces them.

With `--qt-cache`, the pipeline writes the Qt overlay to `--qt-overlay` or to
`qt-overlay.json` inside the cache. It reads the overlays supplied through
`--overlay` in order. Regenerating raw output leaves merged output untouched
until merge. Put the manual overlay last to give it precedence. The merge
reports unmatched overlay targets.
The CLI accepts older `pseudopackages_api_docs.json` captures as well.
Host execution deadlines propagate as errors. Large captures should run from
FontLab’s scripting surface; MCP users must split introspection into bounded
namespace calls to respect its fixed execution deadline.

Qt enrichment queries official PyPI for the latest PySide2 release, downloads
one wheel for architecture-independent `.pyi` extraction, checks its SHA256,
then fetches official Qt 5 class/member documentation. It intersects native
names and includes QtWidgets definitions under PythonQt.QtGui where present.
Downloads stay in the supplied cache. All matching classes are processed by
default; `enrich --max-classes N` is only for limited experiments, recorded in
the coverage report. PySide6 needs separate Qt6 mappings and native Qt-version
checks; changing the package name alone would not be a valid transition.

## Verification and building

```sh
./test.sh
uv build
# Inside FontLab against the installed wheel:
# execute examples/native_smoke.py
```

Versioning uses Git tags through hatch-vcs. `WORK.md` records local checks;
`CHANGELOG.md` records delivered behavior. `MIGRATION.json` retains source
revision/file hashes, including uncommitted source, and accounts for excluded
build/cache artifacts.

Griffe (also used by mkdocstrings) resolves the canonical source and stub pairs:

```python
import griffe
api = griffe.load("fontlab_echopy", allow_inspection=False, prefer_stubs_docs=True)
print(api.get_member("PythonQt.QtGui.QWidget.resize").docstring.value)
```

Source-only consumers that ignore `.pyi` files see the runtime facade; configure
stub support as above to retain the complete enriched documentation.

## Status

The identities come from a capture in FontLab 9.1.9813; those of PythonQt come
from an earlier capture. The names that FontLab 9.2 added were compared with the source of the 9.2.9835 bindings, not captured.
Checks of the installed package in FontLab 9.2 are still open.

## Archive preservation in this delivery

`MIGRATION.json` records the historical inputs. The proprietary legacy
introspector is held separately from this checkout and its distributions.

## Qualification boundary

The [published site](https://code.fontlab.com/fontlab-echopy/) builds from
checked-in source. Native execution, capture and installed artifacts require
separate checks.
