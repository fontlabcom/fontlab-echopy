---
this_file: PLAN.md
---

# Remaining work

## A FontLab 9.2 capture

The declarations for FontLab 9.2 were added from the source of the bindings. A new
capture in FontLab 9.2 replaces that evidence and gives Docs a complete identity list.
A fresh session does not register all `PythonQt.private` wrappers: the 9.1.9813 session
showed five where the older capture has 221. Run FontLab actions first and keep the
old PythonQt identities until the new ones are proven. Keep the `api91` version record
and its QByteArray guard as long as FontLab 9.1.9812 is supported. Do not add names
that FontLab lacks, such as `fontlabpr` or Qt 6.

The capture needs the owner's go-ahead and one native run at a time. Compare actual
namespaces, time limits, sanitized names and collisions before the declarations,
identities and provenance are generated again.

## Better class documentation

`fontgate.pyi` has 121 classes; 46 have maintained notes. Write the missing notes from
captured declarations and licensed references, starting with the classes that script
authors use most. Then check pythonqtside, Fly and the Docs build.

## Producers and consumers

Compare the separate Issue 207 candidate with the current layout of Glyport, App and
Aidus. Issue 201 removed the old `shims` command, so its generator must be qualified or
recovered before the source-derived shims change. Choose one exact set of source
versions, build the wheel and the complete sdist, and run the installed consumers and
the authored examples on that set. Issue 123 stays paused; keep its open checks.

## Installer and licences

Qualify the shared installer on macOS and Windows together with the other packages.
Finish the per-file licence review (Issue 250, question 5).
