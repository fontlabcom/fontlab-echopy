---
this_file: WORK.md
---

## 2026-12-23 — T04 FontLab 9.2 declarations

Compared the merged names with the 9.2.9835 source. The clean Python 3.11 baseline
had 777 passes and four failures from stale provenance. Merged the four overlays
with 26,136 applied and no unmatched keys, refreshed the source index, formatted
the outputs with Ruff and recomputed the output hashes after formatting.
With `FONTLAB_API_JSON` set to Proteus’s `Resources/fontlab_python_api.json`,
`./test.sh` passed all 782 tests. The standalone comparison skipped as intended
without the variable. No live FontLab calls or new capture.

## 2026-11-24 — Release and planning housekeeping

The release workflow publishes the tagged archives through GitHub OIDC in the
`pypi` environment. The owner must configure the matching trusted publisher on
PyPI. Local verification covered the workflow and release scripts. The wheel
and sdist built from `200eeaa` both contain `FL.py` and `FL.pyi`.

PLAN and TODO retain the open installed, native, downstream and delivery checks.
Issue 123 stays paused and private Pages operations remain owner-held.

Verification passed: 781 source tests, 36 documentation tests and the
extracted-sdist gate (one outer test). The release workflow passed actionlint,
and Bash syntax checks passed for the build, release and publish scripts.
