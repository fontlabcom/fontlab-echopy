# this_file: generated/PythonQt/__init__.py
# Generated from native API metadata; edit enrichment inputs, then merge.
"Native API for PythonQt."

from __future__ import annotations
from typing import Any
from fontlab_echopy._runtime import bind as _bind, unavailable as _unavailable


class BoolResult:
    "Result object that is useful for bool* arguments\n\nNative bases: object"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        "Native constructor; consult class documentation for supported overloads."
        _unavailable("PythonQt.BoolResult")


Config: Any
Debug: Any
Qt: Any
QtCore: Any
QtGui: Any
QtNetwork: Any
QtOpenGL: Any
QtSvg: Any
QtUiTools: Any
QtXmlPatterns: Any
private: Any

__all__ = [
    "BoolResult",
    "Config",
    "Debug",
    "Qt",
    "QtCore",
    "QtGui",
    "QtNetwork",
    "QtOpenGL",
    "QtSvg",
    "QtUiTools",
    "QtXmlPatterns",
    "private",
]
_bind(globals(), "PythonQt")
