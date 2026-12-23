---
this_file: README.md
---

## Install in FontLab

To install into FontLab 9, open `install.vfpy` from a checkout in FontLab
(double-click it or drop it onto FontLab), then restart FontLab. The file is a
stub that requires Instamix 1.0.21 or later and can bootstrap it from local
sources, local wheels or PyPI. Instamix installs into FontLab's
`site-packages` and records the install under the extension id
`com.fontlab.echopy`. [Instamix source](https://github.com/fontlabcom/fontlab-python-instamix)

## Development status — 2026-12-23

Checked native member names against FontLab 9.2.9835 source. Live FontLab and
installed-release checks are pending.

## Repository and development

`src/` contains runtime routing and tooling; `generated/` contains raw declarations. `patches/`, `enrichment/` and `reports/` hold maintained overlays, inputs and reports. `tests/` checks source contracts.

Run `uv sync --extra test --extra enrich`, then `./test.sh`. The wrapper runs `uv run --extra test python -m pytest -q`. Build artifacts with `uv build`; capture requires a separate owned-host session.

The pre-push gate runs the repository tests and a lint check.

The default source suite includes a fast real-sdist input payload check using the shared build fixture. From a checkout, packaging changes and releases additionally require `uv run --extra test python -m pytest -q tests_artifacts/test_sdist.py`; this separate gate builds an sdist and runs every shipped source test from its extracted inputs. Run both commands. The full artifact gate stays outside default test discovery to keep routine source tests quick.

Keep runtime, ordinary installed artifacts, native workflows and published documentation as separate acceptance results. Track open checks in [TODO.md](TODO.md), the implementation route in [PLAN.md](PLAN.md), and dated evidence in [CHANGELOG.md](CHANGELOG.md).

## Publishing to PyPI

Run `./publish.sh` with an authenticated GitHub CLI and a configured PyPI trusted publisher. Its first step, `./release.sh`, can commit pending changes, including untracked files. It pushes the branch and tag and builds the release. The publish script then dispatches `release.yml` for that tag. GitHub Actions builds the tagged source, attaches the archives to the GitHub release and uploads them to PyPI using Trusted Publishing in the `pypi` environment.

## Documentation source and build

The product guide starts at [src_docs/md/index.md](src_docs/md/index.md). The build locks fly-january to 0.4.0 and uses its remote theme assets with the FontLab menu and footer. Build and test it in the separate Python 3.13 docs environment.

```sh
uv venv --python 3.13 .docs-venv
. .docs-venv/bin/activate
uv pip install --python .docs-venv/bin/python --require-hashes -r src_docs/requirements.txt
sh src_docs/build.sh
python -m unittest discover -s tests_docs -v
```

The [source repository](https://github.com/fontlabcom/fontlab-echopy) and [documentation site](https://code.fontlab.com/fontlab-echopy/) are public. The main-branch documentation workflow checks source/output lineage and rebuilt site byte parity.

# FontLab Echopy

Use FontLab's native Python API with source-readable definitions, annotations,
and enriched documentation. `fontlab_echopy` and `echopy` share the same modules.

```python
from echopy import fontlab as fl, fontgate as fg, fontpr
node = fl.flNode(12, 34)  # Inside FontLab: the original native flNode.
```

Install the wheel into a Python directory on FontLab's interpreter path. Python
3.11 or newer is required. Set `FONTLAB_SITE_PACKAGES` to the host's
`python/<version>/site-packages` directory under its FontLab data folder.
Set `ECHOPY_WHEEL` to the built wheel file. PySide2 is used only for reference.

```sh
uv pip install --target "$FONTLAB_SITE_PACKAGES" "$ECHOPY_WHEEL"
# From this checkout, including generation/enrichment dependencies:
uv sync --extra test --extra enrich
```

Generation checks native-to-Python name mappings before writing output. If two
spellings would become the same declaration, it raises a collision error naming
the owner and spellings; it does not replace an existing output tree with partial
results. The preflight also refuses top-level names mapping to `Any`, `globals`, `_bind`,
`_unavailable`, `_echopy_native`, `_echopy_name`, `_echopy_aliases` or
`_echopy_unavailable`, which are
used by generated facades. It covers these conflicts, not every possible write
failure or every reserved-name interaction.

Generated static/class method decorators use a private `builtins` alias selected
to avoid captured module and class-member names, including normalized spellings.
Captured names such as `staticmethod` and `classmethod` remain exposed. This
protects the generated declarations without adding those names to the refusal
list; merged runtime facades remain lazy. Native capture/refresh is a separate gate.

## Runtime contract

Classes, constructors, functions, constants, and results delegate to native
objects. `fl.flNode is fontlab.flNode` and native `isinstance`/argument conversion
keep working. Module attributes remain live; assigning an attribute delegates
back to the native namespace. Deleting a native attribute also removes it from
facade lookup and `dir()`; cached declarations do not restore a deleted value.
Accepted native names beginning `_echopy_` and their sanitized aliases share
current native reads, writes and deletion. The three exact internal state names
`_echopy_native`, `_echopy_name` and `_echopy_aliases` remain local; child facade
installation remains import bookkeeping.
Canonical `.pyi` sidecars contain complete readable
class/member declarations, signatures and documentation. Small `.py` facades
bind native symbols without compiling the large documentation source, keeping
imports within the host execution deadline. The native classes remain
the runtime authority: their `__doc__` and `inspect.signature` are not rewritten.

Outside FontLab, source modules import for documentation. Calling a declared
native function or constructing a native class raises `NativeUnavailable`.
Offline imports materialize the sidecar declarations; this costs more time and
memory than native imports. Static documentation tools can read them directly.
Native-valued attributes are annotated but cannot be read outside the host.
Top-level native spellings that are Python keywords or contain punctuation have
sanitized source aliases in newly generated declarations, including functions
and annotated values. Inside the host, alias reads, writes and deletes use the
original native spelling and follow later native reassignment. Outside the host,
annotation-only values remain absent; aliases do not invent placeholder values.
Existing merged facades retain their alias mappings. This tooling repair still
requires a reviewed capture/generated refresh and native acceptance.

New generation also retains captured documentation for module-level annotated
attributes, constants and namespaces. Maintained overlays can supply their docs
and type through the declared Python identifier, including a sanitized alias.
Those declarations remain annotation-only outside FontLab. This tooling repair
does not refresh the existing native captures or generated reference.

Unknown signatures deliberately use annotated `*args, **kwargs`. PySide2
reference overloads are labeled as upstream signatures because PythonQt calling
conventions differ. Only unanimous primitive types strengthen native signatures.

Generation preserves a single captured constructor signature and its documentation.
Explicit Python static/class constructors retain their descriptor binding and
unbound signatures, including inherited constructors. No constructor is invoked
during capture. Known Python instance methods and constructors retain their actual receiver name;
generation does not add `self` when that receiver is spelled differently. Unknown
native descriptors keep the conservative fallback until their binding is known.
Multiple constructor records retain all evidence under a variadic declaration;
the generator does not choose an overload. Missing constructor metadata keeps the
legacy fallback. This does not qualify constructor behavior in a newer host.

`fontpr` is captured separately; its tool functions take keyword arguments only.
Echopy ships no `fontlabpr` shim: the current FontLab source registers no such
module, only `fontpr`. PythonQt includes every discovered child, including
Config, Debug, private and BoolResult, even when the child cannot be imported as
a real Python module. C++ nested/template names have sanitized source aliases;
original names remain available through `getattr`.

The FontLab 9.2 declarations cover layer masks and bones, glyph order, file
tags, preferences and the two `fontpr` layer geometry tools. Assign a new
`flLayerBones` value to save edits to a layer's bones. For
`fontpr.set_layer_geometry`, supply a mask, bones, or both. An empty elements
list clears that collection. Use `dry_run=True` to validate without editing.

Use a `QByteArray` with `getObjectsFromJsonData` in FontLab 9.1.9812.
Passing `bytes` crashed that build. Starting with 9.1.9813, the converter
also accepts `bytes`, `bytearray` and `str`.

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

## Scope

Echopy shims only FontLab's native bindings: `fontlab`, `fontgate`, `fontpr`,
`FL` and `PythonQt.*`. It does not emulate other APIs. The `FL` module (FontLab 5
compatibility, `from FL import *`) is shipped as `fontlab_echopy.FL` (136
names, 30 classes, from a native FontLab 9 capture). To refresh it, run
`tools/capture_fl.py` in a checkout with fontlab-remopy (read-only, several
short host calls). Pass `--base` with the full capture and `--output` with a
local capture path outside the checkout, then generate and merge that file.

Packages that earlier releases generated here now belong to their producers:
`GlyphsApp`, `vanilla`, `AppKit`, `Cocoa`, `Foundation`, `objc` to
fontlab-glyport, `fontlabapp_shim` to fontlab-fontlabapp and `aidus_code_tools`
to fontlab-aidus-code. `fontlab_echopy.<name>` for those raises `ImportError`
naming the new home.

## Extensions and immutable classes

```python
from fontlab_echopy.extensions import get_extension, install_extensions, layer_names
names = layer_names(glyph)
status = install_extensions()
```

The layer helpers work on original native objects. Installation adds only absent
methods to mutable native classes and reports immutable classes explicitly.
Maintained patch bodies are compiled into `_patch_extensions.py` by merge;
installation reads that generated registry. For any immutable class, use
`get_extension("fontlab.flGlyph.layer_names")(glyph)` to call its patch directly.
In the tested host, flGlyph cannot receive convenience methods, while QWidget
accepts `echopy_object_name`. The standalone helpers remain available in both
cases. Existing native methods are never replaced by convenience fallbacks.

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

## Document the actual native names

The enriched Python source is also the documentation authority for the live
`fontlab`, `fontgate`, `fontpr`, `FL` and `PythonQt.*` namespaces.
Capture inside FontLab first, then generate/enrich/merge outside it. Qt HTML
becomes structured Markdown docstrings: paragraphs, lists, links, tables and
code examples remain readable in the generated Python sidecars.

```sh
uv run fontlab-echopy docnames .build/native-names
```

This exports explicit Python aliases, with source/output SHA-256 provenance,
instead of copying declarations. Configure the mkdocstrings Python handler with
that directory and Echopy's source/install directory in `paths`,
`allow_inspection: false`, and `preload_modules: [fontlab_echopy]`. Then
`::: fontlab.flNode` documents the actual native name from the enriched source.
Keep these aliases on the documentation loader path; the live runtime continues
to use FontLab's original objects.

Install the `docs` extra in the documentation environment and use the Griffe extension
`fontlab_echopy.tooling.griffe_native.NativeNamespaceExtension` in the handler's
`options.extensions`. It preserves native classes such as `PythonQt.BoolResult`
whose empty pseudo-namespace would otherwise shadow their class declaration.
The alias manifest retains that namespace's source evidence. No native import
or method invocation is required to build the reference.

Code-shadow-derived code uses Apache-2.0. Qt reference documentation retains
GFDL-1.3 and PySide2 declarations LGPL-3.0 terms. See `NOTICE` and `licenses/`.
The legacy Aidus introspector retains its original proprietary license and is
archived only; it is not part of either installable distribution.

## Status

The v0.2.0 release verified an installed wheel in FontLab. The FontLab 9.2
declarations in this release were checked against binding source. Live FontLab
and installed-release checks are pending.

## Archive preservation in this delivery

`MIGRATION.json` records the historical inputs. The proprietary legacy
introspector is held separately from this checkout and its distributions.
