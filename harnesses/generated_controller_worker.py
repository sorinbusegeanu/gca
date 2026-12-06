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
try:
    from harnesses.cpu.behaviors import (FollowPathConfig, extract_path_centerline,
        follow_path_step, follow_target, avoid_threat, intercept_target,
        maintain_position, repeat_interaction, rotational_steering,
        plan_spatial_action)
except ModuleNotFoundError:  # isolated runtime mounts only the approved pure helper
    import importlib.util
    _perception_spec = importlib.util.spec_from_file_location(
        "gca_controller_perception", "/opt/gca/perception.py")
    if _perception_spec is None or _perception_spec.loader is None:
        raise RuntimeError("approved controller perception helpers are unavailable")
    _perception_module = importlib.util.module_from_spec(_perception_spec)
    sys.modules[_perception_spec.name] = _perception_module
    _perception_spec.loader.exec_module(_perception_module)
    _spec = importlib.util.spec_from_file_location("gca_controller_behaviors", "/opt/gca/behaviors.py")
    if _spec is None or _spec.loader is None:
        raise RuntimeError("approved controller behavior helpers are unavailable")
    _module = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = _module
    _spec.loader.exec_module(_module)
    FollowPathConfig = _module.FollowPathConfig
    follow_path_step = _module.follow_path_step
    extract_path_centerline = _module.extract_path_centerline
    follow_target = _module.follow_target
    avoid_threat = _module.avoid_threat
    intercept_target = _module.intercept_target
    maintain_position = _module.maintain_position
    repeat_interaction = _module.repeat_interaction
    rotational_steering = _module.rotational_steering
    plan_spatial_action = _module.plan_spatial_action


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


def _follow_path_step(player, path, *, controls, lookahead_px=48.0,
                     completion_radius_px=18.0, max_waypoints=128,
                     previous_progress_px=0.0):
    """Return a JSON-compatible next action from a bounded pixel path."""
    result = follow_path_step(player, path, FollowPathConfig(
        controls=dict(controls), lookahead_px=float(lookahead_px),
        completion_radius_px=float(completion_radius_px),
        max_waypoints=max(1, min(128, int(max_waypoints)))),
        previous_progress_px=float(previous_progress_px))
    return {"action": result.action, "target": result.target,
            "complete": result.complete, "reason": result.reason,
            "progress_px": result.progress_px,
            "lateral_deviation_px": result.lateral_deviation_px}


def _extract_path_centerline(image, color_ranges, *, color_space="RGB",
                             horizontal=True, samples=64, min_pixels=2):
    return extract_path_centerline(image, color_ranges, color_space=color_space,
        horizontal=bool(horizontal), samples=max(2, min(128, int(samples))),
        min_pixels=max(1, int(min_pixels)))


class _Vision:
    @staticmethod
    def open_png(encoded: str):
        """Decode the public screenshot payload as a detached PIL image."""
        return Image.open(io.BytesIO(base64.b64decode(encoded))).convert("RGB")

    follow_path_step = staticmethod(_follow_path_step)
    extract_path_centerline = staticmethod(_extract_path_centerline)
    follow_target = staticmethod(follow_target)
    avoid_threat = staticmethod(avoid_threat)
    intercept_target = staticmethod(intercept_target)
    maintain_position = staticmethod(maintain_position)
    repeat_interaction = staticmethod(repeat_interaction)
    rotational_steering = staticmethod(rotational_steering)
    plan_spatial_action = staticmethod(plan_spatial_action)


class _VisionAPI:
    open_png = staticmethod(_Vision.open_png)
    follow_path_step = staticmethod(_follow_path_step)
    extract_path_centerline = staticmethod(_extract_path_centerline)
    follow_target = staticmethod(follow_target)
    avoid_threat = staticmethod(avoid_threat)
    intercept_target = staticmethod(intercept_target)
    maintain_position = staticmethod(maintain_position)
    repeat_interaction = staticmethod(repeat_interaction)
    rotational_steering = staticmethod(rotational_steering)
    plan_spatial_action = staticmethod(plan_spatial_action)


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
