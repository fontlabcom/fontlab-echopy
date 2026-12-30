---
this_file: AGENTS.md
---

# Guide for changing fontlab-echopy

Echopy gives FontLab's native modules (`fontlab`, `fontgate`, `fontpr`, `FL` and
`PythonQt`) readable source: small lazy `.py` facades and complete `.pyi` files.
fontlab-python-docs builds its native reference from it. In the FontLab scripting
workspace, read the workspace `AGENTS.md` and `DECISIONS.md` first; this file adds
the rules of this repository. Then read [PLAN.md](PLAN.md) and [TODO.md](TODO.md).

## Owner priority: functional progress first (2026-11-15)

Future agents must make large, swift advances in working functionality. Prioritize visible user problems and useful, coherent feature increments. This instruction sets the work order and supersedes older requirements to complete exhaustive testing or build test infrastructure before ordinary implementation.

Keep packages coherent and compatible. Check shared APIs, imports and lazy aliases, data formats, dependency direction, object ownership and lifetime, installers, launchers and examples. Update affected providers and consumers together; preserve existing supported behavior and avoid dependency cycles.

During implementation, use the smallest meaningful smoke checks and focused regression tests for the changed behavior and affected package boundaries. Detailed testing, exhaustive coverage, broad performance studies and full acceptance matrices can follow in a later testing pass. Do not let test harnesses, sandbox/supervisor design, repeated unchanged suites, evidence machinery or review paperwork become the main project. Build such infrastructure only when a concrete functional defect or necessary safety constraint requires it.

Record deferred checks and known limits plainly. Do not call untested native, installed or published behavior verified. Keep existing mandatory delivery hooks, preservation rules, licence/privacy obligations, repository exclusions and explicit native/publication holds intact. When one action is held, continue other authorized functional work instead of expanding unrelated infrastructure.

Choose the next substantial useful feature or shared fix and carry its affected providers and consumers together. Timebox supporting investigation; once focused checks establish a usable increment, continue functionality work. Queue detailed testing for a later pass with its concrete remaining checks instead of letting test infrastructure displace product delivery.

## Layout

| Path | Content |
| --- | --- |
| `src/fontlab_echopy/` | Merged declarations, runtime (`_runtime`, `extensions`, `api91`) and `tooling/` |
| `src/echopy/` | Import alias |
| `generated/` | Raw declarations from the capture |
| `patches/manual.json` | Maintained docs, types and extensions |
| `enrichment/` | Overlays from Qt, Proteus and the FontLab MCP specification |
| `reports/` | Coverage and pipeline reports |
| `tests/`, `tests_artifacts/`, `tests_docs/` | Source, sdist and site tests |
| `src_docs/` | Site source; `docs/` is generated |

## Commands

```sh
uv sync --extra test --extra enrich
./test.sh                                                       # source tests
uv run --extra test python -m pytest -q tests_artifacts/test_sdist.py  # packaging changes and releases
uv build
```

- The package needs Python 3.11 or later. FontLab for macOS uses arm64 Python 3.11; check its architecture with `lipo -archs`.
- `./test.sh` also checks the contents of a real sdist. The separate `tests_artifacts` run executes every shipped test from an unpacked sdist. Run both for packaging changes and releases.
- Site: use a Python 3.13 environment with `src_docs/requirements.txt` (hash-locked), then `sh src_docs/build.sh` and `python -m unittest discover -s tests_docs -v`. The pre-push gate does not run `tests_docs`.
- Every README section below `# FontLab Echopy` must also be in a page of `src_docs/md`, word for word. A site test checks this.
- A push to `main` rebuilds `docs/`, commits it and checks it with a second build. Do not edit `docs/` by hand. The workflow must not request Pages builds itself; a test checks that.

## Generated and pinned files

- Never edit `generated/`, the merged declarations below `src/fontlab_echopy/` or their aliases by hand, and do not run a formatter over the repository. Change `patches/manual.json` or the tooling and regenerate. `--format` on `merge` and `pipeline` runs Ruff before the hashes are written.
- Apply the four overlays in the README order: qt5, fontlab-proteus, fontpr-mcp, manual.
- A standalone merge keeps `_identities.json` while the capture identity, `merge.unmatched` and the maintained extension keys stay the same. Otherwise `pipeline` or `identities` must derive it again.
- Rebuild the reference overlays with `proteus-docs` and `mcp-docs` from local paths, for example untracked links below `vendor/`. Run `llms` after a merge. Keep these inputs out of Git.
- `enrichment/qt5.json`, `reports/`, `_provenance.json` and `_identities.json` are generated. Keep them in step with the code that made them.
- `MIGRATION.json` records hashes. Leave it unchanged. Some checkouts also carry `legacy/README.md`, `legacy/source.tar.gz` and `licenses/aidus-legacy-LICENSE`; keep them byte for byte. The legacy introspector is proprietary and must not get into a distribution.
- `install.vfpy` is shared: keep it byte-identical in every installer repository.
- Keep the licence texts and `NOTICE`. Qt documentation is GFDL-1.3, PySide2 declarations are LGPL-3.0.

## Scope

- Declare only the native bindings `fontlab`, `fontgate`, `fontpr`, `FL` and `PythonQt.*`. Glyphs, Cocoa and vanilla belong to fontlab-glyport, `fontlabapp_shim` to fontlab-fontlabapp and `aidus_code_tools` to fontlab-aidus-agentus. `fontlab_echopy.MOVED` makes the old names raise `ImportError`.
- `fontlabpr` does not exist in FontLab. Do not add it again or invent an API for it. Document a missing native API as missing.
- Old, separate candidates (Issue 207) and their recorded test results describe their own source only. Compare them with the current code before you use them. Issue 123 stays paused.

## Rules for code that runs in FontLab

- `run_python` stops a script after 5 seconds. Keep the `.py` facades small and lazy; the full declarations stay in `.pyi`. Capture large modules in several short calls.
- A capture reads the API only. Never read property values generically: `QSvgRenderer.currentFrame` on an empty renderer crashes FontLab. Look up names on the class or use `indexOfProperty`. Do not probe arbitrary FontGate attributes.
- Never call a native constructor with arguments that are not proven in the C++ source. A wrong count has crashed FontLab and lost open documents.
- Never read `flPackage.fgPackage` on a package that is not registered: it raises once, then crashes.
- FontLab 9.2.9835 never frees the strings and `fl*` objects that its getters return ([fontlab/fl#8772](https://github.com/Fontlab/fl/issues/8772)). In a loop over a whole font, read names and layers from `package.fgPackage`. FontGate cuts the location off a layer name (`Brace:wt=400` becomes `Brace`), so never use its layer names to find such layers; read those from `flGlyph.layers`.
- PythonQt has no `QtWidgets`; the widgets are in `PythonQt.QtGui`. Never create a `QApplication` or load PySide2, PyQt or Qt 6 libraries in FontLab. The PySide2 wheels are reference text only.
- `flLayer.isMasterLayer`, `isMaskLayer` and `isService` are Boolean properties in the current binding. Check them against the build before you write an overlay.
- Do not change open fonts during a capture. A new native capture still needs the owner's go-ahead (workspace decision D30).
- Source tests, imports and `.pyi` checks do not prove native behavior. Run the installed wheel in FontLab with `examples/native_smoke.py` and record the FontLab build.

## Live font testing in FontLab (owner instruction, 2026-11-10)

Test, verify and edit in the font that is open in FontLab 9. Don't hold back
because the owner might be working on it. Just work in it. If no font is open,
open a VFJ from `~/Desktop` first (File > Open, or `fontlab.flPackage(path)`
and `flWorkspace.instance().addPackage`). Those VFJs are for agents. Add glyphs,
kerning pairs, elements, contours, masters or anything else the test needs,
and save the files when that helps. This replaces older rules that required an
empty FontLab session or forbade editing open fonts. Only one native run at a
time: use the workspace's shared lock. Don't quit or restart FontLab, and don't
close fonts from Python, because that has crashed the host. Never touch FontLab
preferences, the Output panel and folders, or the global update queues.

## Changes, review and delivery

- Before you edit a symbol, find its callers, tests, exports and documentation. Use the code graph for impact and check stale, empty or unknown results against the source. Check the graph changes again before a commit.
- Work in a separate clone or worktree of the current `origin/main`. FontLab loads the owner's checkout, so a change there is live. Never pull, switch, reset, stash or clean it.
- Keep at least 80% coverage for every production module that you change. A reviewer who did not write the change must check it before the commit.
- Before you integrate, fetch `origin/main` again, keep both sides' work and all CHANGELOG, PLAN and TODO entries, and run the checks on the merged result. Push through the pre-push hook. Never use `--no-verify`, never force-push and never rewrite published history. Then check the remote commit and its CI run.
- Delegated agents never commit, push or tag. Use one writer for each worktree.
- Before you remove an old branch or file, prove that its work is integrated and that nobody uses it, and keep a recoverable copy of unique work. Keep sealed reports, licences, archives and private data.
- Never publish credentials, private configuration, private paths or private source.
- CHANGELOG holds finished, checked work. TODO holds open work and native checks that still have to run. PLAN holds the larger remaining work. WORK.md holds the current round only.
- Report FontLab, FontGate and pyfontgate defects only as detailed issues in [fontlab/fl](https://github.com/fontlab/fl/issues), with a reproduction and a suggested change. Do not open pull requests for them and never edit the local C++ source.
- For graph work in a separate clone, set `GITNEXUS_HOME` and `GITNEXUS_STORAGE_PATH` to two folders of your own before the first call. Do not use the global MCP defaults, `list-repos`, setup or bootstrap there, and do not edit the global registry. Record the command and settings. If an index lands outside your folders, keep the evidence and get a review before you repair only your own entry; never restore an old copy of the whole registry.

## Release

1. Put the new version at the top of CHANGELOG and commit everything. `release.py` commits all pending changes, untracked files included.
2. Run the pre-push gate by hand first, because the script makes the tag before the push.
3. Run `./release.py`. `uvx gitnextver` commits and tags, `./build.py` builds the tag, then the branch and the tag are pushed together. Every pushed `vX.Y.Z` tag starts `release.yml`, which makes the GitHub release and uploads to PyPI with trusted publishing; no token is needed. `./publish.py` does the same and waits for PyPI.
4. Check the tag, the CI run, the GitHub release and the files on PyPI.

Never move or make again a `v0.2.*` tag. Install only released, checked packages into the
FontLab 9 user folder, and record the installed version first so that it can be restored.
