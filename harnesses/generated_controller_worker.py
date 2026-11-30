"""JSON-lines worker entrypoint; execute only inside the constrained runtime image."""

from __future__ import annotations

import json
import base64
import io
import sys
import traceback
import contextlib
from typing import Any
from PIL import Image


ALLOWED_IMPORTS = {"math", "statistics", "random", "collections", "itertools", "PIL", "vision", "numpy", "cv2"}


def _safe_import(name: str, globals=None, locals=None, fromlist=(), level=0):
    root = name.split(".", 1)[0]
    if root not in ALLOWED_IMPORTS:
        raise ImportError(f"module {root!r} is not allowlisted")
    if root == "vision":
        return _VisionAPI
    return __import__(name, globals, locals, fromlist, level)


SAFE_BUILTINS = {
    "__build_class__": __build_class__, "__import__": _safe_import,
    "abs": abs, "all": all, "any": any, "bool": bool, "bytes": bytes,
    "callable": callable, "chr": chr, "dict": dict, "enumerate": enumerate,
    "Exception": Exception, "float": float, "getattr": getattr, "hasattr": hasattr,
    "int": int, "isinstance": isinstance, "iter": iter, "len": len, "list": list,
    "max": max, "min": min, "next": next, "object": object, "print": print,
    "range": range, "repr": repr, "reversed": reversed, "round": round,
    "set": set, "slice": slice, "sorted": sorted, "str": str, "sum": sum,
    "super": super, "tuple": tuple, "ValueError": ValueError, "zip": zip,
}


class _Vision:
    @staticmethod
    def open_png(encoded: str):
        """Decode the public screenshot payload as a detached PIL image."""
        return Image.open(io.BytesIO(base64.b64decode(encoded))).convert("RGB")


class _VisionAPI:
    open_png = staticmethod(_Vision.open_png)


def reply(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload, separators=(",", ":"), allow_nan=False) + "\n")
    sys.stdout.flush()


def main() -> int:
    controller = None
    context = None
    for raw in sys.stdin:
        try:
            message = json.loads(raw)
            operation = message.get("op")
            if operation == "initialize":
                context = message.get("context") or {}
                context["initial_observation"] = message.get("observation") or {}
                namespace = {"__builtins__": SAFE_BUILTINS, "__name__": "gca_generated_controller",
                             "vision": _Vision()}
                with contextlib.redirect_stdout(sys.stderr):
                    exec(compile(message["source"], "<generated-controller>", "exec"), namespace, namespace)
                controller = namespace["Controller"]()
                with contextlib.redirect_stdout(sys.stderr):
                    controller.initialize(context)
                reply({"ok": True, "api_version": "gca.controller.v1"})
            elif operation == "observe":
                if controller is None:
                    raise RuntimeError("controller is not initialized")
                with contextlib.redirect_stdout(sys.stderr):
                    output = controller.process(message.get("observation") or {})
                reply({"ok": True, "output": output})
            elif operation == "terminate":
                if controller is not None:
                    with contextlib.redirect_stdout(sys.stderr):
                        controller.terminate(str(message.get("reason") or "terminated"))
                reply({"ok": True})
                return 0
            else:
                raise ValueError(f"unknown operation: {operation}")
        except BaseException as exc:
            reply({"ok": False, "error": f"{type(exc).__name__}: {exc}",
                   "traceback": traceback.format_exc(limit=3)[-1200:]})
    if controller is not None:
        try:
            controller.terminate("stdin_closed")
        except BaseException:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
