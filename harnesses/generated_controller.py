"""Isolated execution boundary for VLM-generated visual gameplay controllers.

Generated source runs in a persistent, networkless Docker container. The host sends
only public observations and receives JSON proposals; browser input remains outside
the container and is dispatched by the episode ActionExecutor.
"""

from __future__ import annotations

import ast
import asyncio
import base64
import contextlib
import json
import hashlib
import logging
import shutil
import time
import uuid
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from harnesses.actions import ActionContract, ActionPlan, CompiledActionProgram
from harnesses.base import HarnessContext, HarnessObservation
from harnesses.macros import ActionProgramError, compile_action_program

LOGGER = logging.getLogger(__name__)


RUNTIME_IMAGE = "gca-controller-runtime:py312-pillow13-numpy22-opencv412-v2"
DECISION_BUDGET_S = 0.150
MAX_SOURCE_BYTES = 32_000
MAX_RECENT_IMAGES = 5
MAX_IPC_MESSAGE_BYTES = 16 * 1024 * 1024
_ALLOWED_IMPORTS = {"math", "statistics", "random", "collections", "itertools", "PIL", "vision", "numpy", "cv2"}


@dataclass(frozen=True, slots=True)
class GeneratedControllerSpec:
    source: str
    objective: str
    mechanics: tuple[str, ...]
    applicability: str
    expected_progress: tuple[str, ...]
    termination_conditions: tuple[str, ...]
    handoff_conditions: tuple[str, ...]
    max_age_s: float = 30.0
    max_lifetime_s: float = 120.0
    scene_dependent: bool = True
    conditions: dict[str, Any] | None = None
    ongoing_conditions: dict[str, Any] | None = None

    @property
    def version(self) -> str:
        return hashlib.sha256(self.source.encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True, slots=True)
class GeneratedControllerResult:
    actions: tuple[dict[str, Any], ...] = ()
    macro_program: CompiledActionProgram | None = None
    progress: float | None = None
    confidence: float | None = None
    handoff_reason: str | None = None
    raw: dict[str, Any] | None = None
    decision_latency_s: float = 0.0
    release_inputs: bool = False


class ControllerSourceError(ValueError):
    """Controller code violates the V6 source/interface policy."""


def validate_controller_source(source: str) -> None:
    if not isinstance(source, str) or not source.strip():
        raise ControllerSourceError("controller source must be a non-empty string")
    if len(source.encode("utf-8")) > MAX_SOURCE_BYTES:
        raise ControllerSourceError(f"controller source exceeds {MAX_SOURCE_BYTES} bytes")
    try:
        tree = ast.parse(source, mode="exec")
    except SyntaxError as exc:
        raise ControllerSourceError(f"controller syntax error: {exc.msg} at line {exc.lineno}") from exc
    controller = next((node for node in tree.body
                       if isinstance(node, ast.ClassDef) and node.name == "Controller"), None)
    if controller is None:
        raise ControllerSourceError("source must define class Controller")
    methods = {node.name: node for node in controller.body if isinstance(node, ast.FunctionDef)}
    required = {"initialize", "process", "terminate"}
    if not required <= methods.keys():
        raise ControllerSourceError(f"Controller must define {', '.join(sorted(required))}")
    expected = {"initialize": 2, "process": 2, "terminate": 2}
    for name, count in expected.items():
        method = methods[name]
        if len(method.args.args) != count or method.args.vararg or method.args.kwarg:
            raise ControllerSourceError(f"Controller.{name} must be a synchronous method with {count - 1} argument(s)")
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = ([item.name.split(".", 1)[0] for item in node.names]
                     if isinstance(node, ast.Import) else [str(node.module or "").split(".", 1)[0]])
            denied = set(names) - _ALLOWED_IMPORTS
            if denied:
                raise ControllerSourceError(f"imports are not allowlisted: {', '.join(sorted(denied))}")
        if isinstance(node, ast.Name) and node.id in {"eval", "exec", "compile", "open", "__import__"}:
            raise ControllerSourceError(f"forbidden capability name: {node.id}")


def _image_payload(path: Path | None) -> str | None:
    if path is None or not path.is_file():
        return None
    return base64.b64encode(path.read_bytes()).decode("ascii")


def effective_decision_budget_s(started_at: float, configured_cap_s: float,
                                boundary_deadline_s: float | None) -> float:
    """Cap work by both the configured budget and the next scheduled input boundary."""
    if boundary_deadline_s is None:
        return max(0.0, configured_cap_s)
    return max(0.0, min(configured_cap_s, boundary_deadline_s - started_at))


def serialize_observation(observation: HarnessObservation, *,
                          known_observation_ids: set[str] | None = None) -> dict[str, Any]:
    # VLM history may delete its scratch copy after upload; the archived episode frame
    # remains stable for an inference response that activates after that cleanup.
    current_screenshot = observation.screenshot_archive_path or observation.screenshot_path
    recent = []
    known = known_observation_ids or set()
    for index, frame in enumerate(observation.recent_observations[-MAX_RECENT_IMAGES:]):
        frame_id = f"{observation.episode_id}:{frame.frame_number if frame.frame_number is not None else round(frame.t, 3)}"
        if frame_id in known:
            continue
        recent.append({"t": frame.t, "image_png_b64": _image_payload(frame.screenshot_path)})
    return {
        "episode_id": observation.episode_id,
        "observation_id": observation.observation_id,
        "step_index": observation.step_index,
        "game_time_s": observation.t,
        "captured_at_monotonic_s": observation.captured_at_monotonic_s,
        "remaining_s": observation.remaining_s,
        "screenshot_png_b64": _image_payload(current_screenshot),
        "recent_observations": recent,
        "previous_outcome": {
            "actions": list(observation.action_outcome.actions) if observation.action_outcome else [],
            "input_events": list(observation.action_outcome.input_events) if observation.action_outcome else [],
            "execution_events": list(observation.action_outcome.execution_events) if observation.action_outcome else [],
            "errors": list(observation.action_outcome.errors) if observation.action_outcome else [],
            "program_status": observation.action_outcome.program_status if observation.action_outcome else None,
            "program_reason": observation.action_outcome.program_reason if observation.action_outcome else None,
        },
        "public_info": dict(observation.public_info or {}),
        "held_state": dict(observation.held_state or {}),
        "program_left_s": observation.program_left_s,
        "scene_id": observation.scene_id,
        "game_knowledge": ({"facts": [{"key": fact.key, "value": fact.value,
                                        "confidence": fact.confidence,
                                        "source_observation_id": fact.source_observation_id}
                                       for fact in observation.game_knowledge.facts]}
                           if observation.game_knowledge else None),
    }


def controller_validation_sequence(observation: HarnessObservation, *,
                                   max_frames: int = 3) -> tuple[HarnessObservation, ...]:
    """Build a bounded chronological screenshot replay for isolated dry-run checks."""
    limit = max(1, min(3, int(max_frames)))
    rows = []
    for frame in observation.recent_observations:
        path = Path(frame.screenshot_path)
        timestamp = frame.captured_at_monotonic_s
        if (path.is_file() and timestamp is not None and
                float(timestamp) < float(observation.captured_at_monotonic_s or observation.t)):
            rows.append((float(timestamp), frame))
    rows.sort(key=lambda item: item[0])
    history = rows[-(limit - 1):] if limit > 1 else []
    current_path = observation.screenshot_archive_path or observation.screenshot_path
    sequence = []
    for _timestamp, frame in history:
        frame_number = frame.frame_number
        observation_id = (f"{observation.episode_id}:{frame_number}"
                          if frame_number is not None else
                          f"{observation.episode_id}:{frame.t:.3f}")
        sequence.append(replace(observation,
            step_index=frame_number if frame_number is not None else observation.step_index,
            t=float(frame.t), screenshot_path=Path(frame.screenshot_path),
            screenshot_archive_path=None, previous_result=None, action_outcome=None,
            held_state={"keys": [], "buttons": []}, program_left_s=None,
            last_action=None, frame_number=frame_number, observation_id=observation_id,
            captured_at_monotonic_s=frame.captured_at_monotonic_s,
            capture_completed_monotonic_s=frame.capture_completed_monotonic_s,
            capture_timestamp_uncertain=frame.capture_timestamp_uncertain,
            recent_observations=(), frame_history=()))
    if current_path is not None and Path(current_path).is_file():
        sequence.append(replace(observation, screenshot_path=Path(current_path),
            screenshot_archive_path=None, recent_observations=(), frame_history=()))
    return tuple(sequence[-limit:])


async def dry_run_controller(runtime: "IsolatedControllerRuntime",
                             context: HarnessContext,
                             observations: tuple[HarnessObservation, ...]
                             ) -> tuple[GeneratedControllerResult, ...]:
    """Run a controller in its isolated worker over ordered, non-dispatched frames."""
    if not observations:
        raise ValueError("controller dry-run requires at least one screenshot observation")
    await runtime.start(context, observations[0])
    sequence = observations[1:] or observations
    results = []
    for observation in sequence:
        results.append(await runtime.decide(observation))
    return tuple(results)


def controller_context(context: HarnessContext, *, controller_id: str,
                       decision_budget_s: float = DECISION_BUDGET_S) -> dict[str, Any]:
    game = context.game
    controls = getattr(getattr(game, "player", None), "controls", None)
    role_context = getattr(getattr(game, "player", None), "context", None)
    return {
        "game_id": context.game_id,
        "objective": str(getattr(game, "game_rules", "")),
        "task": str(getattr(context.task, "task_prompt", "")) if context.task else "",
        "controls": str(getattr(role_context, "control_notes", "")),
        "allowed_keys": sorted(str(key) for key in (getattr(controls, "allowed_keys", ()) or ())),
        "lifecycle_keys": sorted(str(key) for key in (getattr(controls, "lifecycle_keys", ()) or ())),
        "allow_mouse": bool(getattr(controls, "allow_clicks", True)),
        "viewport": {"width": int(getattr(game, "width", 1280)),
                     "height": int(getattr(game, "height", 720))},
        "seed": context.seed,
        "controller_id": controller_id,
        "decision_budget_ms": round(decision_budget_s * 1000),
        "api_version": "gca.controller.v1",
        "allowed_imports": sorted(_ALLOWED_IMPORTS),
    }


class IsolatedControllerRuntime:
    """One persistent generated controller process with bounded JSON-line IPC."""

    def __init__(self, source: str, *, controller_id: str | None = None,
                 decision_budget_s: float = DECISION_BUDGET_S,
                 image: str = RUNTIME_IMAGE, cpu_limit: float = 2.0,
                 memory_limit_mb: int = 1024):
        validate_controller_source(source)
        if decision_budget_s <= 0 or decision_budget_s > 0.2:
            raise ValueError("controller decision budget must be in (0, 0.2] seconds")
        self.source = source
        self.controller_id = controller_id or f"generated:{uuid.uuid4().hex}"
        self.decision_budget_s = decision_budget_s
        self.image = image
        if cpu_limit <= 0 or memory_limit_mb < 128:
            raise ValueError("sandbox CPU and memory limits must be positive and memory >=128 MB")
        self.cpu_limit = cpu_limit
        self.memory_limit_mb = memory_limit_mb
        self.process: asyncio.subprocess.Process | None = None
        self._stderr_task: asyncio.Task | None = None
        self._stderr_tail = bytearray()
        self._closed = False
        self._context: HarnessContext | None = None
        self._allowed_keys: set[str] = set()
        self._allow_mouse = True
        self._viewport = (1280, 720)
        self.started_at_monotonic_s: float | None = None
        self.terminated_at_monotonic_s: float | None = None
        self.termination_reason: str | None = None
        self.smoke_result: GeneratedControllerResult | None = None
        self.container_name: str | None = None
        self.container_absence_verified: bool | None = None
        self.docker_rm_client_returncodes: list[int | None] = []
        self._decision_generation = 0
        self._sent_history_ids: set[str] = set()
        self._cleanup_task: asyncio.Task | None = None
        self._decision_deadline_monotonic_s: float | None = None
        self._context_payload: dict[str, Any] | None = None

    _verified_images: set[str] = set()
    _image_lock: asyncio.Lock | None = None
    _image_lock_loop: asyncio.AbstractEventLoop | None = None

    @staticmethod
    def docker_available() -> bool:
        return shutil.which("docker") is not None

    @classmethod
    async def ensure_image(cls, *, image: str = RUNTIME_IMAGE,
                           project_root: Path | None = None) -> None:
        loop = asyncio.get_running_loop()
        if cls._image_lock is None or cls._image_lock_loop is not loop:
            cls._image_lock = asyncio.Lock()
            cls._image_lock_loop = loop
        async with cls._image_lock:
            if image in cls._verified_images:
                return
            inspect = await asyncio.create_subprocess_exec(
                "docker", "image", "inspect", image,
                stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
            try:
                await asyncio.wait_for(inspect.wait(), timeout=5.0)
            except TimeoutError:
                inspect.kill()
                await inspect.wait()
                raise RuntimeError("checking the generated-controller runtime image timed out")
            if inspect.returncode == 0:
                cls._verified_images.add(image)
                return
            root = project_root or Path(__file__).resolve().parents[1]
            context_dir = root / "harnesses" / "generated"
            proc = await asyncio.create_subprocess_exec(
                "docker", "build", "-t", image, "-f",
                str(context_dir / "Dockerfile"), str(context_dir),
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT,
            )
            try:
                output, _ = await asyncio.wait_for(proc.communicate(), timeout=300)
            except TimeoutError:
                proc.kill()
                await proc.wait()
                raise RuntimeError("building the generated-controller runtime image timed out")
            if proc.returncode:
                raise RuntimeError(f"generated-controller runtime image build failed: {output[-4000:].decode(errors='replace')}")
            cls._verified_images.add(image)

    async def start(self, context: HarnessContext, observation: HarnessObservation | None = None) -> None:
        if not self.docker_available():
            raise RuntimeError("Docker is required for isolated generated controller execution")
        await self.ensure_image(image=self.image)
        self._context = context
        game = context.game
        controls = getattr(getattr(game, "player", None), "controls", None)
        self._allowed_keys = (set(getattr(controls, "allowed_keys", ()) or ()) |
                              set(getattr(controls, "lifecycle_keys", ()) or ()))
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        self._viewport = (int(getattr(game, "width", 1280)), int(getattr(game, "height", 720)))
        worker = Path(__file__).with_name("generated_controller_worker.py").resolve()
        behaviors = Path(__file__).parent / "cpu" / "behaviors.py"
        perception = Path(__file__).parent / "cpu" / "perception.py"
        self.container_name = f"gca-controller-{uuid.uuid4().hex[:12]}"
        args = ["docker", "run", "-i", "--rm", "--name", self.container_name,
                "--network", "none", "--read-only", "--user", "65534:65534",
                "--cpus", str(self.cpu_limit), "--memory", f"{self.memory_limit_mb}m", "--pids-limit", "16",
                "--cap-drop", "ALL",
                "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=64m",
                "--mount", f"type=bind,src={worker},dst=/opt/gca/worker.py,readonly",
                "--mount", f"type=bind,src={behaviors.resolve()},dst=/opt/gca/behaviors.py,readonly",
                "--mount", f"type=bind,src={perception.resolve()},dst=/opt/gca/perception.py,readonly",
                self.image, "python", "-u", "/opt/gca/worker.py"]
        try:
            self.process = await asyncio.wait_for(asyncio.create_subprocess_exec(
                *args, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE, limit=1_000_000,
            ), timeout=5.0)
        except TimeoutError as exc:
            raise RuntimeError("starting the isolated controller worker timed out") from exc
        self.started_at_monotonic_s = time.monotonic()
        self._stderr_task = asyncio.create_task(self._drain_stderr())
        self._context_payload = controller_context(
            context, controller_id=self.controller_id,
            decision_budget_s=self.decision_budget_s)
        if observation is None:
            return
        await self.initialize(observation)

    async def initialize(self, observation: HarnessObservation) -> None:
        if self.process is None or self._closed or self._context_payload is None:
            raise RuntimeError("generated controller worker is not launch-ready")
        try:
            initial_observation = await asyncio.wait_for(
                asyncio.to_thread(serialize_observation, observation), timeout=1.0)
            payload = {"op": "initialize", "source": self.source,
                       "context": self._context_payload,
                       "observation": initial_observation}
            await asyncio.wait_for(self._send(payload), timeout=1.0)
            reply = await self._read(timeout_s=1.0)
        except asyncio.CancelledError:
            await self.close("initialization_cancelled")
            raise
        except TimeoutError:
            await self.close("initialization_timeout")
            raise
        if not reply.get("ok"):
            raise RuntimeError(str(reply.get("error", "controller initialization failed")))
        self._sent_history_ids.update(
            f"{observation.episode_id}:{frame.frame_number if frame.frame_number is not None else round(frame.t, 3)}"
            for frame in observation.recent_observations[-MAX_RECENT_IMAGES:])

    async def decide(self, observation: HarnessObservation, *,
                     deadline_monotonic_s: float | None = None) -> GeneratedControllerResult:
        if self.process is None or self._closed:
            raise RuntimeError("generated controller worker is not active")
        started = time.monotonic()
        boundary = (deadline_monotonic_s if deadline_monotonic_s is not None
                    else self._decision_deadline_monotonic_s)
        decision_deadline = started + self.decision_budget_s
        if boundary is not None:
            decision_deadline = min(decision_deadline, boundary)

        def remaining() -> float:
            return max(0.0, decision_deadline - time.monotonic())

        def require_time() -> float:
            value = remaining()
            if value <= 0:
                raise TimeoutError("controller decision deadline exceeded")
            return value

        if remaining() <= 0:
            raise TimeoutError("no controller decision budget remains before the execution boundary")
        generation = self._decision_generation
        try:
            public_observation = await asyncio.wait_for(
                asyncio.to_thread(serialize_observation, observation,
                                  known_observation_ids=self._sent_history_ids),
                timeout=require_time(),
            )
            encoded = await asyncio.wait_for(asyncio.to_thread(
                lambda: json.dumps({"op": "observe", "observation": public_observation},
                                   separators=(",", ":")).encode()), timeout=require_time())
            if len(encoded) > MAX_IPC_MESSAGE_BYTES:
                raise ValueError("controller observation exceeds the bounded IPC message size")
            await asyncio.wait_for(self._send_encoded(encoded), timeout=require_time())
            reply = await self._read(timeout_s=require_time())
        except TimeoutError:
            await self.close("decision_deadline_exceeded")
            raise
        except asyncio.CancelledError:
            await self.close("decision_cancelled")
            raise
        if generation != self._decision_generation or self._closed:
            raise RuntimeError("controller result arrived after authority was revoked")
        if not reply.get("ok"):
            raise RuntimeError(str(reply.get("error", "controller decision failed")))
        self._sent_history_ids.update(
            f"{observation.episode_id}:{frame.frame_number if frame.frame_number is not None else round(frame.t, 3)}"
            for index, frame in enumerate(observation.recent_observations[-MAX_RECENT_IMAGES:]))
        try:
            result = await asyncio.wait_for(asyncio.to_thread(
                self._validate_output, reply.get("output"), observation), timeout=require_time())
        except TimeoutError:
            await self.close("decision_output_validation_deadline_exceeded")
            raise
        if time.monotonic() >= decision_deadline:
            await self.close("decision_deadline_exceeded_after_validation")
            raise TimeoutError("controller decision completed after its absolute deadline")
        if (generation != self._decision_generation or self._closed or
                self.process is None or self.process.returncode is not None):
            raise RuntimeError("controller result arrived after authority was revoked or runtime exited")
        latency = time.monotonic() - started
        return replace(result, decision_latency_s=latency)

    def _validate_output(self, raw: Any, observation: HarnessObservation) -> GeneratedControllerResult:
        if not isinstance(raw, dict):
            raise ValueError("controller output must be a JSON object")
        actions = raw.get("actions", [])
        if not isinstance(actions, list) or len(actions) > 1:
            raise ValueError("controller output actions must contain at most one action")
        actions = [dict(action) if isinstance(action, dict) else action for action in actions]
        if actions and isinstance(actions[0], dict) and actions[0].get("action") == "tap":
            tap = actions[0]
            if not isinstance(tap.get("key"), str) or "count" in tap:
                raise ValueError("controller tap alias requires exactly one key press")
            actions[0] = {"action": "press_key", "key": tap["key"],
                          "duration": tap.get("duration", 0.05)}
        normalized: tuple[dict[str, Any], ...] = ()
        if actions:
            from harnesses.actions import validate_competition_actions
            normalized = tuple(validate_competition_actions(
                actions, allowed_keys=self._allowed_keys or None,
                allow_clicks=self._allow_mouse, viewport=self._viewport).actions)
            if any(action.get("action") in {"report_broken", "wait"} for action in normalized):
                raise ValueError("controller may not report a game broken; use an empty action to wait")
            if self._allowed_keys:
                for action in normalized:
                    keys = action.get("keys", ()) if action.get("action") in {"set_keys", "press_keys"} else (action.get("key"),)
                    if any(key and key not in self._allowed_keys for key in keys):
                        raise ValueError("controller action contains a key outside public controls")
            if any(action.get("action") in {"click", "click_hold", "drag", "scroll"}
                   for action in normalized) and not self._allow_mouse:
                raise ValueError("controller action uses mouse input disabled by public controls")
            width, height = self._viewport
            for action in normalized:
                for x_name, y_name in (("x", "y"), ("x1", "y1"), ("x2", "y2")):
                    if x_name in action and y_name in action and not (
                            0 <= float(action[x_name]) < width and
                            0 <= float(action[y_name]) < height):
                        raise ValueError("controller action coordinate is outside the viewport")
        progress = raw.get("progress")
        confidence = raw.get("confidence")
        for name, value in (("progress", progress), ("confidence", confidence)):
            if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float))
                                      or not 0 <= float(value) <= 1):
                raise ValueError(f"controller {name} must be between zero and one")
        handoff = raw.get("handoff_reason")
        if handoff is not None and not isinstance(handoff, str):
            raise ValueError("handoff_reason must be a string or null")
        macro = None
        macro_source = raw.get("macro_source")
        if macro_source:
            if not isinstance(macro_source, str):
                raise ValueError("macro_source must be a string")
            try:
                macro = compile_action_program(macro_source, allowed_keys=self._allowed_keys or None,
                    allow_mouse=self._allow_mouse, width=self._viewport[0], height=self._viewport[1],
                    max_horizon_s=5.0)
            except (ActionProgramError, TypeError, ValueError) as exc:
                raise ValueError(f"invalid controller macro: {exc}") from exc
        release_inputs = raw.get("release_inputs", False)
        if not isinstance(release_inputs, bool):
            raise ValueError("release_inputs must be boolean")
        return GeneratedControllerResult(tuple(normalized), macro,
                                         float(progress) if progress is not None else None,
                                         float(confidence) if confidence is not None else None,
                                         handoff or None, raw, release_inputs=release_inputs)

    async def _send(self, value: dict[str, Any]) -> None:
        message = json.dumps(value, separators=(",", ":")).encode()
        await self._send_encoded(message)

    async def _send_encoded(self, encoded: bytes) -> None:
        if self.process is None or self.process.stdin is None:
            raise RuntimeError("controller worker stdin is closed")
        if len(encoded) + 1 > MAX_IPC_MESSAGE_BYTES:
            raise ValueError("controller IPC message exceeds configured limit")
        self.process.stdin.write(encoded + b"\n")
        await self.process.stdin.drain()

    async def _read(self, *, timeout_s: float) -> dict[str, Any]:
        if self.process is None or self.process.stdout is None:
            raise RuntimeError("controller worker stdout is closed")
        line = await asyncio.wait_for(self.process.stdout.readline(), timeout=timeout_s)
        if not line:
            raise RuntimeError(f"controller worker exited: {bytes(self._stderr_tail).decode(errors='replace')[-1000:]}")
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            raise RuntimeError("controller worker returned invalid JSON") from exc
        if not isinstance(value, dict):
            raise RuntimeError("controller worker returned a non-object response")
        return value

    async def _drain_stderr(self) -> None:
        if self.process is None or self.process.stderr is None:
            return
        while True:
            chunk = await self.process.stderr.read(1024)
            if not chunk:
                return
            self._stderr_tail.extend(chunk)
            del self._stderr_tail[:-8192]

    async def close(self, reason: str = "closed") -> None:
        if self._closed:
            return
        self._closed = True
        self._decision_generation += 1
        self.termination_reason = reason
        self.terminated_at_monotonic_s = time.monotonic()
        self.cleanup_status = "scheduled"
        self.cleanup_errors: list[str] = []
        self.cleanup_forced = False
        self.cleanup_finished_monotonic_s: float | None = None
        self._cleanup_task = asyncio.create_task(self._cleanup())

    def _cleanup_error(self, stage: str, exc: BaseException | str) -> None:
        errors = getattr(self, "cleanup_errors", None)
        if errors is not None:
            errors.append(f"{stage}: {exc}"[:300])
        LOGGER.error("Generated controller cleanup failed at %s: %s", stage, exc,
                     exc_info=(type(exc), exc, exc.__traceback__)
                     if isinstance(exc, BaseException) else False)

    async def _container_exists(self) -> bool | None:
        """Return verified container presence; None means Docker state is unknown."""
        if not self.container_name:
            self.container_absence_verified = True
            return False
        client = None
        try:
            client = await asyncio.wait_for(asyncio.create_subprocess_exec(
                "docker", "inspect", self.container_name,
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            ), timeout=0.5)
            _, stderr = await asyncio.wait_for(client.communicate(), timeout=0.75)
            if client.returncode == 0:
                self.container_absence_verified = False
                return True
            message = (stderr or b"").decode(errors="replace").lower()
            if "no such container" in message or "no such object" in message:
                self.container_absence_verified = True
                return False
            self.container_absence_verified = None
            self._cleanup_error("container_inspect", f"{client.returncode}: {message[-200:]}")
            return None
        except Exception as exc:
            self.container_absence_verified = None
            self._cleanup_error("container_inspect", exc)
            if client is not None and client.returncode is None:
                with contextlib.suppress(ProcessLookupError):
                    client.kill()
                try:
                    await asyncio.wait_for(client.wait(), timeout=0.25)
                except Exception as wait_exc:
                    self._cleanup_error("container_inspect_process_wait", wait_exc)
            return None

    async def _remove_and_verify_container(self) -> bool:
        """Retry forced removal and independently verify the container is absent."""
        if not self.container_name:
            return True
        for attempt in range(2):
            command = None
            try:
                command = await asyncio.wait_for(asyncio.create_subprocess_exec(
                    "docker", "rm", "-f", self.container_name,
                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
                ), timeout=0.5)
                _, stderr = await asyncio.wait_for(command.communicate(), timeout=1.0)
                self.docker_rm_client_returncodes.append(command.returncode)
                if command.returncode != 0:
                    message = (stderr or b"").decode(errors="replace").lower()
                    if "no such container" not in message and "no such object" not in message:
                        self._cleanup_error("docker_rm_exit", f"{command.returncode}: {message[-200:]}")
            except Exception as exc:
                self.docker_rm_client_returncodes.append(
                    command.returncode if command is not None else None)
                self.cleanup_forced = True
                self._cleanup_error("docker_rm_client", exc)
                if command is not None and command.returncode is None:
                    with contextlib.suppress(ProcessLookupError):
                        command.kill()
                    try:
                        await asyncio.wait_for(command.wait(), timeout=0.25)
                    except Exception as wait_exc:
                        self._cleanup_error("docker_rm_process_wait", wait_exc)
            present = await self._container_exists()
            if present is False:
                return True
            if attempt == 0:
                self.cleanup_forced = True
        self._cleanup_error("container_removal_unverified", "container still exists or Docker state is unknown")
        return False

    async def _cleanup(self) -> None:
        process = self.process
        worker_was_running = process is not None and process.returncode is None
        graceful_worker_exit = process is None or process.returncode is not None
        try:
            if process is not None and process.returncode is None:
                try:
                    if process.stdin is not None and not process.stdin.is_closing():
                        await asyncio.wait_for(
                            self._send({"op": "terminate", "reason": self.termination_reason or "closed"}),
                            timeout=0.15)
                        if process.stdout is not None and process.returncode is None:
                            await asyncio.wait_for(process.stdout.readline(), timeout=0.15)
                        if process.returncode is None:
                            await asyncio.wait_for(process.wait(), timeout=0.35)
                        graceful_worker_exit = process.returncode is not None
                except Exception as exc:
                    self._cleanup_error("graceful_termination", exc)
                if process.returncode is None:
                    self.cleanup_forced = True
                    try:
                        process.terminate()
                    except ProcessLookupError:
                        pass
                    except Exception as exc:
                        self._cleanup_error("worker_terminate", exc)
                if process.returncode is None:
                    try:
                        await asyncio.wait_for(process.wait(), timeout=0.5)
                    except TimeoutError:
                        self.cleanup_forced = True
                        try:
                            process.kill()
                        except ProcessLookupError:
                            pass
                        except Exception as exc:
                            self._cleanup_error("worker_kill", exc)
                        try:
                            await asyncio.wait_for(process.wait(), timeout=1.0)
                        except TimeoutError as exc:
                            self._cleanup_error("worker_kill_wait", exc)
                    except Exception as exc:
                        self._cleanup_error("worker_wait", exc)
                        self.cleanup_forced = True
                        try:
                            process.kill()
                        except Exception as kill_exc:
                            self._cleanup_error("worker_kill", kill_exc)
                if process.returncode is None:
                    self._cleanup_error("worker_termination_unverified", "process is still running")
                elif process.returncode != 0 and not self.cleanup_forced:
                    self._cleanup_error("worker_exit", f"unexpected return code {process.returncode}")
        except Exception as exc:
            self._cleanup_error("worker_cleanup", exc)
        if self.container_name:
            await self._remove_and_verify_container()
        if self._stderr_task is not None:
            self._stderr_task.cancel()
            try:
                await asyncio.wait_for(asyncio.gather(self._stderr_task, return_exceptions=True),
                                       timeout=0.25)
            except TimeoutError as exc:
                self._cleanup_error("stderr_drain", exc)
        self.cleanup_finished_monotonic_s = time.monotonic()
        worker_resolved = process is None or process.returncode is not None
        container_resolved = await self._container_exists() is False if self.container_name else True
        if self.cleanup_forced and worker_resolved and container_resolved:
            self.cleanup_status = "forced_with_errors" if self.cleanup_errors else "forced"
        elif self.cleanup_errors:
            self.cleanup_status = "failed"
        elif worker_was_running and graceful_worker_exit and container_resolved:
            self.cleanup_status = "graceful"
        elif not worker_was_running and container_resolved:
            self.cleanup_status = "completed"
        else:
            self.cleanup_status = "failed"

    async def force_cleanup(self) -> None:
        """Best-effort bounded hard stop used if graceful cleanup exceeds its budget."""
        self.cleanup_forced = True
        process = self.process
        if process is not None and process.returncode is None:
            try:
                process.kill()
            except ProcessLookupError:
                pass
            except Exception as exc:
                self._cleanup_error("forced_worker_kill", exc)
            try:
                await asyncio.wait_for(process.wait(), timeout=1.0)
            except Exception as exc:
                self._cleanup_error("forced_worker_termination", exc)
        container_resolved = await self._remove_and_verify_container()
        self.cleanup_finished_monotonic_s = time.monotonic()
        if self.cleanup_errors and self.cleanup_forced:
            self.cleanup_status = "forced_with_errors"
        elif self.cleanup_errors:
            self.cleanup_status = "failed"
        elif ((process is None or process.returncode is not None) and container_resolved):
            self.cleanup_status = "forced"
        else:
            self.cleanup_status = "failed"

    async def wait_closed(self, timeout_s: float = 3.0) -> None:
        if self._cleanup_task is not None:
            try:
                await asyncio.wait_for(asyncio.shield(self._cleanup_task), timeout=timeout_s)
            except TimeoutError:
                await self.force_cleanup()
                raise


__all__ = ["ControllerSourceError", "DECISION_BUDGET_S", "GeneratedControllerResult",
           "GeneratedControllerSpec", "IsolatedControllerRuntime",
           "controller_context", "effective_decision_budget_s", "serialize_observation",
           "controller_validation_sequence", "dry_run_controller",
           "validate_controller_source"]
