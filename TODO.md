---
this_file: TODO.md
---

# Open tasks

## In FontLab

- [ ] Capture the native identities again in FontLab 9.2 (the current capture is from 9.1.9813). Run FontLab actions first, so that `PythonQt.private` is complete, then drop `--retain PythonQt`. Afterwards remove the 26 names from `REVIEWED_SOURCE_ADDITIONS` in fontlab-python-docs `scripts/reconcile_coverage.py`.
- [ ] In the same session check name discovery, errors and the 5-second limit, aliases, docstrings, identities and provenance against the new capture.
- [ ] Check the installed package in FontLab 9.2: masks, bones, glyph order, file tags, preferences, both layer geometry tools and the JSON input types.
- [ ] Check the remaining 9.1 behavior: `penParameters` writes, `expandStroke`, `makeStroke`, `inktrap_len`, presentation overrides and refresh. Then move the results into the class notes in `patches/manual.json`.
- [ ] Check sanitized names in FontLab: read, write, delete, collisions, reserved names and duplicate records.
- [ ] Check decorator names, receiver names, static, class and inherited constructors and top-level aliases in captured, generated and installed code.
- [ ] Settle the seven native class overlays (workspace decision D46): documentation only, or a live check.
- [ ] Run the root installer and the Script and Extension workflows in FontLab for macOS and Windows, including recovery of the owner's files.

## Declarations and documentation

- [ ] Replace the 43 placeholder introductions of `fontgate` classes. Write notes for the 75 classes that have none and raise the count in `tests/test_manual_class_docs.py` with each batch.
- [ ] Replace the "undocumented" summaries of the `FL` constants `a*`, `cRECT_*`, `cTO_*` and `ft*` when a probe or FontLab 5 source shows their values and callers.
- [ ] Review the 82 Proteus entries that have no place in the current capture. Keep unresolved names.
- [ ] Check the signatures of `fgBrush`, `fgCapParams` and `fgShape.makeStroke` in the pyfontgate source.
- [ ] Refresh `reports/qt-enrichment.json` and the `qt_enrichment` provenance record with a cached `--qt-cache` run.
- [ ] Check text-signature provenance, separate `__new__`/`__init__` and MRO evidence, and the required Qt diagnostics on newly generated output.
- [ ] Check the six supplemental class texts in an editor that uses the installed stubs (hover and completion).

## Code

- [ ] When Ruff fails during `merge --format`, the merged files are new but `_provenance.json` is old (`tooling/merge.py`). Write both or none.
- [ ] The `ImportError` for `aidus_code_tools` names `fontlab-aidus-code`. Change it to `fontlab-aidus-agentus` in `MOVED` and in the README text about it.

## Packages and consumers

- [ ] Compare the Issue 207 candidate and its five catalogues with current Glyport, App, Aidus, pythonqtside and Fly. Choose exact source versions before anything is generated.
- [ ] Qualify or recover the old producer tool before the 13 source-derived shims are generated again. The App shim needs its own generator (`fontlabapp.shimgen` or a replacement) and a real capture.
- [ ] Build the wheel from the complete sdist and compare it with the released wheel. Run ordinary installed consumers and the authored examples for each catalogue: discovery, compounds, descriptions, production Info, Unicode lookup, sidebar, generation, connected, parent-aware and manager state. Compare origins, hashes, declarations, overlays and archive files.
- [ ] Keep open for those catalogues: current font and file, private and default resources, Foundation, CoreFoundation, CoreGraphics and CoreText calls, and the original workflows.
- [ ] Finish the Issue 271 installer review: graph check, independent review and the released archives, including `llms.txt` in the sdist.

## Licences, site and cleanup

- [ ] Confirm Apache-2.0 for each FontLab-authored file in `src/`, `tools/`, `enrichment/` and `tests/` and add SPDX headers. Match PySide2-derived files to NOTICE and the LGPL and GFDL texts. Keep the Qt commercial licence text.
- [ ] Look at the [published site](https://code.fontlab.com/fontlab-echopy/) in the light theme.
- [ ] Explain the old documentation diff that listed file names only (compare bytes and modes with Git index refresh off). Review the 7,374 old Ruff 0.14.10 findings without editing generated files to silence them.
- [ ] Check old branches and files for unique work and users before removing them.
