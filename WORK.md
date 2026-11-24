---
this_file: WORK.md
---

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
