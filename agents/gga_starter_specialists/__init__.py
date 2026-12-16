"""Lazily import the four public solvers copied from the starter notebook."""

from __future__ import annotations

from importlib import import_module


_FACTORIES = {
    "OffLineController": (".off_line", "Solver"),
    "BlarglikeController": (".blarglike", "Solver"),
    "ArcadeTracker": (".asteroid_capitalist", "ArcadeTracker"),
    "CaveBuilder": (".cavebots", "CaveBuilder"),
}


def __getattr__(name: str):
    try:
        module_name, class_name = _FACTORIES[name]
    except KeyError as exc:
        raise AttributeError(name) from exc
    return getattr(import_module(module_name, __name__), class_name)


def factory(name: str):
    """Return one notebook solver constructor without importing other solvers."""
    return getattr(__import__(__name__, fromlist=[name]), name)


__all__ = [*_FACTORIES, "factory"]
