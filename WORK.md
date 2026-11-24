---
this_file: WORK.md
---

## 2026-11-23 — Documentation theme

Migrated the product guide to fly-january 0.2.1 with FontLab chrome labelled Echopy.
Two clean strict builds produced 61 byte-identical files. All 36 documentation
tests and 781 source tests passed. Browser interaction is reserved for the orchestrator.

## 2026-11-18 — Issue 271 generated installer candidate

Regenerated `install.vfpy` with Instamix 1.0.18, preserving project declarations and
runtime source. Exact reviewed-template byte parity and import-sentinel/wheel-order smoke checks pass. No repository-specific installer test was selected.
Task-owned graph impact/change analysis cannot resolve an index; structural caller
checks supplement this unavailable evidence. Full repository delivery gates,
independent cohort review and native qualification remain pending. No owner install ran.

## 2026-11-17 — Guarded common installer source candidate

Copied the exact common template shipped with Instamix 1.0.11. Provider reuse
requires migration/rollback capabilities and bootstrap checks entry context.
Added only the existing `src_docs/md/llms.txt` to the sdist input allowlist:
the full extracted suite reproduced its omission as a missing-file failure.
The index bytes, runtime, tests, dependency floors and legal files are unchanged.

The unchanged normal pre-push hook passed 776 tests with zero skips in 232.45 s
(238.29 s total). It selected no changed production modules, so this adds no
production-module coverage claim. Installer AST/compile and Ruff 0.14.10 pass.
The repaired sdist gate passed its outer case in 130.17 s and all 776 shipped
source tests with zero skips in 123.47 s, on managed arm64 CPython 3.11.14.
Real temporary wheel/sdist installs retain the overlay, metadata, origin and
payload assertions. The prior missing-input failures remain dated evidence.

Independent final review, current graph qualification, main/CI delivery,
committed matching archives and release/download checks remain. Full consumer,
owner recovery, installed FontLab, Windows and native qualification stay open.
No installer, provider bootstrap, owner-folder or native operation ran. The
inherited broad Ruff baseline is not green. Historical sections retain their
original scope.


## 2026-11-17 — Issue 257 Tasks 1–3

Added the Proteus and MCP reference overlays, keyword-only `fontpr` signatures,
`llms.txt`, and removed the `fontlabpr` shim. Full report:
`WORK/issue257/task-1-3-report.md` in the workspace root. Gates: `./test.sh` 766
passed in 87 s; `tests_docs` 36 passed; ruff clean on new and changed tooling.
`verify-identities` could not run because the raw capture is not present locally.

## 2026-11-15 — Shared installer source alignment

Copied the reviewed shared installer exactly: dependency constraints and managed origins remain protected; inactive conditional dependencies are filtered before sibling execution in the resolver target Python. FontLab imports remain standard-library-only. Package identity, runtime APIs, dependency declarations, scripts, bundles and legal files are unchanged. The real source-archive check now includes the exact root installer; the prior omission was reproduced before the single allowlist addition.

Focused checks: 6 passed in 3.23s. This qualifies the local source candidate only. Independent review, combined-main/full delivery gates, genuine release/downloads, installed provider closure and admitted FontLab/native workflows remain separate. No owner-folder installation or native operation ran.



## Packaging source/main delivery addendum — 2026-11-14

This addendum supersedes only the packaging starting-main and next-delivery statements in the historical sdist qualification section below; its original bytes remain historical observations.

The shipped-test sdist input fix reached main as source `15c9fdbb9bdc5e29699386b2b4a8e88a05d1821b`, followed by generated child `2061e202099ee894bba1af6b2c958a4c2a8b8560`. Independent source/main delivery review passed with qualifications. The unchanged normal pre-push gate passed 705 cases in 125.89 seconds; no production module changed and no new production coverage claim is made. The separately required extracted-sdist gate passed its outer case and all 705 inner cases. Exact-source Documentation run 43591905194, attempt 1, passed jobs 132438223744 and 132438304361, 36 docs cases each. The generated child changes only sitemap XML/gzip.

This closes only packaging source/main delivery. Local docs remain 35 passed / one inherited filename-only failure, Ruff 0.14.10 retains 7,374 findings, and provenance, licence, provider, installer, native, owner-install and private Pages gates remain separate. No new release or installation is claimed.

Four canonical preservation observations matched. Owned peer raw-index bytes drifted despite matching captured stage entries and payloads; cause, complete flags and continuous/global preservation remain unproved. No index was restored. Hook case IDs were not captured separately; inner artifact case IDs and statuses were captured.

## Sdist test-input qualification — 2026-11-14

Scope: include the existing inputs required by shipped source tests. Actual main and latest stable are 957a8a3 / v1.1.14. Earlier WORK bytes are preserved in the private task archive (SHA256 `2d412ebea7ee39f8ed669f1dcccbffdaf21fbb12e123c1eb8bfd0ada42f40492`); no old entries were removed.

- Reproduced genuine v1.1.14 sdist failure: one selected failure and one setup error. The new complete artifact regression failed before the manifest fix: 252 failed, 445 passed, seven errors.
- Added 20 explicit tracked inputs to the sdist: 18 raw generated Python declarations, coverage.json and tools/capture_fl.py. No raw capture, legacy corpus or wheel payload was added. Existing licences and attribution are retained.
- The first source run passed 705 cases including the full artifact regression, with all original 704 extracted-sdist cases passing. Its 163-second runtime duplicated the suite, so default discovery now keeps all original tests plus a fast payload/mode test that reuses the existing build fixture. The complete artifact regression is a separately required packaging/release command, documented in AGENTS and README. The fast negative check rejects the genuine incomplete v1.1.14 archive. The final fast default suite passes 705 cases with zero skips in 77.35 seconds; every original 704 case ID and status is retained. The fast case takes 0.225 seconds using the shared artifact fixture. The separate complete artifact gate is retained in the private report. CPython 3.11.18, arm64, genuine VCS version, editable origin and Homebrew Git were asserted before the source suite. Runtime production modules and installer are unchanged; no new production-module coverage claim is made.
- Strict locked docs build passes; all 55 output files keep bytes, sizes and raw modes at the actual source epoch. Docs tests retain 35 passes and one existing filename-only diff failure. Ruff 0.14.10 retains 7,374 findings; the new regression has no Ruff findings.

Next: independently review the complete candidate and its private archive/origin/control evidence; reconcile fresh main before controller delivery. Native capture, FL provenance, per-file attribution, changed installer coverage, owner installation, full providers and private Pages holds remain open. No host, installer, release or publication was performed here.

# Work in progress

## 2026-11-14 — Functional work order documented

Updated AGENTS, PLAN and TODO to prioritize useful functional changes and compatible package boundaries, with detailed testing deferred. Existing backlog and prior records are retained. Documentation preservation and policy consistency were checked; no runtime, installed or native checks ran in this documentation-only pass.

Next: continue remaining FontGate guidance from captured declarations and reconcile overlays, aliases and provenance with pythonqtside/Fly consumers before the later full capture and installed-cohort pass.

Earlier WORK.md (40,111 bytes, SHA256 `14dbb88e75ca20c111c21cff9b6e52cb6be92179bebdf239c56e1cb9ceefdbe4`) is archived on the owner's workspace data volume (not public) under `issue250/work-archives/` (Issue 250). Completed work is in CHANGELOG.md; open work is in TODO.md and PLAN.md.
