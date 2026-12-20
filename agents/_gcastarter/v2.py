"""Dedicated GCA Starter V2 gameplay and strategic execution path."""
from __future__ import annotations

import asyncio
import hashlib
import json
import re
import time
import tempfile
import uuid
from collections import deque
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import numpy as np

from harnesses.actions import ActionPlan
from harnesses.base import Decision
from agents._gcastarter.strategic_scripts import (
    ScriptLibrary, ScriptPriorityQueue, action_to_script, cpu_arm_to_script,
    expire_position_specific_findings, format_execution_history,
    limit_findings_words,
    script_step_to_action, select_strategic_script_catalogue, strategic_response_schema,
)
from agents._gcastarter.strategic_images import prepare_strategic_screenshot
from agents._gcastarter.visuals import grayscale_thumbnail as _gray

STRATEGIC_INTERVAL_S = 10.0
STRATEGIC_SCREENSHOT_INTERVAL_S = 0.6
STRATEGIC_CONTEXT_WINDOW_S = 10.0


class VisualTitleMatcher:
    """Match a remembered lifecycle screen despite changes in a few image regions."""

    TILE_WIDTH = 8
    TILE_HEIGHT = 6
    TILE_MAE_LIMIT = 10.0
    MATCH_FRACTION = 0.80

    def __init__(self, reference: np.ndarray):
        self.reference = np.asarray(reference, dtype=np.float32).copy()

    def similarity(self, image: np.ndarray) -> float:
        candidate = np.asarray(image, dtype=np.float32)
        if candidate.shape != self.reference.shape or candidate.ndim != 2:
            return 0.0
        height, width = candidate.shape
        matching, total = 0, 0
        for top in range(0, height, self.TILE_HEIGHT):
            for left in range(0, width, self.TILE_WIDTH):
                ref = self.reference[top:top + self.TILE_HEIGHT,
                                     left:left + self.TILE_WIDTH]
                cur = candidate[top:top + self.TILE_HEIGHT,
                                 left:left + self.TILE_WIDTH]
                if ref.size and float(np.abs(ref - cur).mean()) <= self.TILE_MAE_LIMIT:
                    matching += 1
                total += 1
        return matching / total if total else 0.0

    def matches(self, image: np.ndarray) -> bool:
        return self.similarity(image) >= self.MATCH_FRACTION


def _verified_script_step_record(observation: Any, previous: Mapping[str, Any]) -> dict[str, Any]:
    """Serialize the shared authoritative physical execution record."""
    from agents._gcastarter.execution_verification import verify_script_step

    outcome = getattr(observation, "action_outcome", None)
    if outcome is None and isinstance(getattr(observation, "previous_result", None), Mapping):
        outcome = observation.previous_result.get("action_outcome")
    dispatches = list(getattr(outcome, "input_events", ()) or ()) if outcome else []
    completions = list(getattr(outcome, "execution_events", ()) or ()) if outcome else []
    step = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
    record = verify_script_step(script_id=previous.get("script_id"),
        script_execution_id=previous.get("script_execution_id"),
        step_index=int(previous.get("step_index", 0)),
        requested_inputs={"keys": step.get("keys", ()),
            "mouse_buttons": step.get("mouse_buttons", ()),
            "mouse_position": step.get("mouse_position"), "wheel": step.get("wheel", 0)},
        requested_duration_ms=float(previous.get("dispatched_ms", 0)),
        dispatch_events=[row for row in dispatches if isinstance(row, Mapping)],
        completion_events=[row for row in completions if isinstance(row, Mapping)],
        frame_duration_ms=float(previous.get("frame_duration_ms", 50.0)),
        viewport=tuple(previous.get("viewport", (1280.0, 720.0))))
    return record.to_dict()


def _verified_script_step_outcome(observation: Any, previous: Mapping[str, Any]) -> str:
    return str(_verified_script_step_record(observation, previous)["status"])


class StarterReasoningMemory:
    """Bounded, episode-local reasoning context shared with later model requests."""

    MAX_ENTRIES = 5
    MAX_TOKENS = 512
    _HEADER = "Previous reasoning:\n"

    def __init__(self, *, tokenizer: Any | None = None, model: str = "gamescaling"):
        self.entries: list[tuple[float, str]] = []
        self.tokenizer = tokenizer if tokenizer is not None else self._load_tokenizer(model)
        self._last_reasoning: str | None = None

    @staticmethod
    def _load_tokenizer(model: str):
        override = os.environ.get("GCASTARTER_TOKENIZER")
        if override:
            candidate = Path(override).expanduser()
            if candidate.is_dir():
                candidate = candidate / "tokenizer.json"
            if not candidate.is_file():
                raise RuntimeError(f"GCASTARTER_TOKENIZER does not point to a tokenizer.json: {candidate}")
            from tokenizers import Tokenizer
            return Tokenizer.from_file(str(candidate))

        if str(model).lower() in {"gpt-6-luna", "codex", "codex_app_server"}:
            import tiktoken
            return tiktoken.get_encoding("o200k_base")

        model_id = ("Qwen/Qwen3.5-0.8B" if str(model).lower() == "gamescaling"
                    else str(model))
        direct = Path(model_id).expanduser()
        candidates = [direct / "tokenizer.json"] if direct.is_dir() else []
        cache_roots = []
        for env_name in ("HF_HUB_CACHE", "HUGGINGFACE_HUB_CACHE"):
            if os.environ.get(env_name):
                cache_roots.append(Path(os.environ[env_name]).expanduser())
        cache_roots.append(Path.home() / ".cache" / "huggingface" / "hub")
        repo_dirname = "models--" + model_id.replace("/", "--")
        for cache_root in dict.fromkeys(cache_roots):
            repo_dir = cache_root / repo_dirname
            ref = repo_dir / "refs" / "main"
            if ref.is_file():
                candidates.append(repo_dir / "snapshots" / ref.read_text().strip() / "tokenizer.json")
            candidates.extend(sorted((repo_dir / "snapshots").glob("*/tokenizer.json"), reverse=True))
        path = next((candidate for candidate in candidates if candidate.is_file()), None)
        if path is None:
            raise RuntimeError(
                f"No local tokenizer found for GCA Starter model {model_id!r}; "
                "set GCASTARTER_TOKENIZER to its tokenizer.json path")
        from tokenizers import Tokenizer
        return Tokenizer.from_file(str(path))

    def _encode(self, text: str) -> list[int]:
        encode = self.tokenizer.encode
        try:
            encoded = encode(text, add_special_tokens=False)
        except TypeError:
            encoded = encode(text)
        return list(encoded.ids if hasattr(encoded, "ids") else encoded)

    def _decode(self, token_ids: list[int]) -> str:
        try:
            return self.tokenizer.decode(token_ids, skip_special_tokens=True)
        except TypeError:
            return self.tokenizer.decode(token_ids)

    def _token_count(self, text: str) -> int:
        return len(self._encode(text))

    def clear(self) -> None:
        self.entries.clear()
        self._last_reasoning = None

    @classmethod
    def _render_entries(cls, entries: list[tuple[float, str]]) -> str:
        if not entries:
            return ""
        rows = [f"[{elapsed:.2f}s] {text}" for elapsed, text in entries]
        return cls._HEADER + "\n".join(rows)

    def render(self) -> str:
        return self._render_entries(self.entries)

    def add(self, elapsed_s: float, reasoning: str | None) -> bool:
        text = str(reasoning or "").strip()
        if not text or self._last_reasoning == text:
            return False
        self._last_reasoning = text
        self.entries.append((float(elapsed_s), text))
        while len(self.entries) > self.MAX_ENTRIES:
            self.entries.pop(0)
        while self.entries and self._token_count(self.render()) > self.MAX_TOKENS:
            if len(self.entries) > 1:
                self.entries.pop(0)
                continue
            elapsed, text = self.entries[0]
            token_ids = self._encode(text)
            low, high = 0, len(token_ids)
            while low < high:
                middle = (low + high + 1) // 2
                clipped = self._decode(token_ids[:middle]).rstrip()
                candidate = self._render_entries([(elapsed, clipped)])
                if self._token_count(candidate) <= self.MAX_TOKENS:
                    low = middle
                else:
                    high = middle - 1
            clipped = self._decode(token_ids[:low]).rstrip()
            if clipped and self._token_count(self._render_entries([(elapsed, clipped)])) <= self.MAX_TOKENS:
                self.entries[0] = (elapsed, clipped)
            else:
                self.entries.clear()
        return bool(self.entries)


class GcaStarterV2Mixin:
    """V2-only strategic scripts, lifecycle and execution decisions."""

    def _initialize_v2_configuration(self, config: Mapping[str, Any]) -> None:
        self._strategic_interval_s = float(config.get(
            "gcastarter_llm_frequency_s", STRATEGIC_INTERVAL_S))
        self._strategic_initial_wait_s = float(config.get(
            "gcastarter_initial_wait_s", STRATEGIC_INTERVAL_S))
        self._strategic_max_scripts = int(config.get("gcastarter_max_scripts", 30))
        self._strategic_max_words = int(config.get("gcastarter_max_words", 50))
        self._strategic_screenshot_frequency_s = float(config.get(
            "gcastarter_screenshot_frequency_s", STRATEGIC_SCREENSHOT_INTERVAL_S))
        if not np.isfinite(self._strategic_interval_s) or self._strategic_interval_s <= 0:
            raise ValueError("GCA Starter LLM frequency must be a positive number of seconds")
        if not np.isfinite(self._strategic_initial_wait_s) or self._strategic_initial_wait_s < 0:
            raise ValueError("GCA Starter initial LLM wait must be a non-negative number of seconds")
        if self._strategic_max_scripts < 0 or self._strategic_max_words < 0:
            raise ValueError("GCA Starter strategic output limits must be non-negative")
        if (not np.isfinite(self._strategic_screenshot_frequency_s) or
                self._strategic_screenshot_frequency_s <= 0):
            raise ValueError("GCA Starter screenshot frequency must be a positive number of seconds")

    def _reset_v2_episode_state(self) -> None:
        self._script_queue = ScriptPriorityQueue()
        self._lifecycle_scripts = {"start": [], "restart": []}
        self._lifecycle_script_ids = set()
        self._title_matcher = None
        self._lifecycle_state = "start"
        self._gameplay_confirmed = False
        self._last_successful_restart_script_id = None
        self._lifecycle_recovery = None
        self._lifecycle_recommendations = {"start": [], "restart": []}
        self._strategic_task = None
        self._strategic_completed = None
        self._strategic_request_id = None
        self._strategic_request_started_at = None
        self._next_strategic_at = self._strategic_initial_wait_s
        self._strategic_screenshots = deque(maxlen=32)
        self._strategic_capture_counter = 0
        self._strategic_capture_counter = 0
        self._strategic_history = deque(maxlen=200)
        self._previous_recommended_script_ids = []
        self._newly_registered_script_ids = []
        self._previous_script = None
        self._active_script = None
        self._active_script_step = 0
        self._active_script_source = "gcastarter_cpu_script"
        self._active_script_request_id = None
        self._active_script_execution_id = None
        self._queued_batch_request_id = None
        self._script_origin_request_ids = {}
        self._active_step_remaining_ms = 0
        self._strategic_submission = None
        self._strategic_context_generation = 0
        self._gameplay_title_invalidated = False
        self._strategic_scene_id = None

    def _activate_v2_episode(self, context, game, player_context) -> None:
        self._reset_v2_episode_state()
        controls = getattr(getattr(context.game, "player", None), "controls", None)
        allowed = set(self._allowed_keys)
        allowed.update(str(key) for key in (getattr(controls, "lifecycle_keys", ()) or ()))
        self._script_library = ScriptLibrary(allowed_keys=allowed,
            allow_mouse=self._allow_mouse)
        self._load_standard_script_library()
        script_arms = []
        for arm in list(self.explorer.arms):
            try:
                script = self._script_library.register_cpu_script(cpu_arm_to_script(arm))
            except ValueError:
                continue
            script_arms.append(("script", script["script_id"]))
        declared_start = list(getattr(controls, "start_keys", ()) or
                              self.explorer.brief.get("start_keys", ()))
        declared_restart = list(getattr(controls, "restart_keys", ()) or
                                self.explorer.brief.get("restart_keys", ()))
        instructions = " ".join((str(getattr(player_context, "control_notes", "") or ""),
            str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")))
        any_key_starts = bool(re.search(
            r"\bany\s+(?:keyboard\s+)?key\b.{0,40}\b(start|begin|play)\b|"
            r"\b(start|begin|play)\b.{0,40}\bany\s+(?:keyboard\s+)?key\b",
            instructions, flags=re.IGNORECASE))
        self._register_v2_lifecycle_scripts(allowed, declared_start, declared_restart,
                                             any_key_starts=any_key_starts)
        standard_gameplay = [("script", script_id)
            for script_id in self._script_library.scripts
            if script_id not in self._lifecycle_script_ids]
        self.explorer.arms = self._v2_exploration_arms(list(dict.fromkeys(
            [*script_arms, *standard_gameplay])))
        self._v2_script_arms = set(self.explorer.arms)
        self.explorer.last_elapsed = -1.0
        if getattr(self, "_strategic_temp", None) is not None:
            self._strategic_temp.cleanup()
        self._strategic_temp = tempfile.TemporaryDirectory(prefix="gcastarter-v2-")

    def _ground_model_action(self, action: Mapping[str, Any]) -> bool:
        if getattr(self, "backend", "gamescaling") == "codex_app_server":
            from harnesses.actions import ActionContractError, validate_competition_actions
            try:
                validate_competition_actions([action], allowed_keys=self._allowed_keys,
                    allow_clicks=self._allow_mouse, viewport=self._viewport, max_actions=1)
                return True
            except (ActionContractError, TypeError, ValueError):
                return False
        if action.get("action") != "gamescaling_chunk":
            return False
        steps = action.get("steps")
        if not isinstance(steps, list) or len(steps) != 6:
            return False
        for step in steps:
            if not isinstance(step, Mapping):
                return False
            keys = {str(key) for key in step.get("keys", ()) or ()}
            if self._allowed_keys and not keys <= self._allowed_keys:
                return False
            if step.get("buttons") and not self._allow_mouse:
                return False
            if step.get("wheel") and not self._allow_mouse:
                return False
        return True

    def _request_finished(self, task: asyncio.Task, observation, generation: int) -> None:
        if self._task is not task or generation != self._request_generation:
            return
        self._task = None
        try:
            result = task.result()
            decision = getattr(result, "decision", result)
            plan = getattr(decision, "plan", None)
            candidates = list(getattr(plan, "actions", ()) or ())
            provider = getattr(decision, "provider_metadata", None)
            if self.backend == "codex_app_server":
                response_valid = (len(candidates) <= 1 and
                    (not candidates or self._ground_model_action(candidates[0])))
            else:
                response_valid = (isinstance(provider, Mapping) and
                    provider.get("gamescaling_parsed") is True and len(candidates) <= 1 and
                    (not candidates or self._ground_model_action(candidates[0])))
            if response_valid and isinstance(self.reasoning_memory, StarterReasoningMemory):
                self.reasoning_memory.add(observation.t, getattr(decision, "thinking", None))
            self._proposal = (result, float(observation.t), observation.episode_id)
        except asyncio.CancelledError:
            pass
        except Exception as exc:
            self._metrics["gcastarter_inference_errors"] = int(
                self._metrics.get("gcastarter_inference_errors", 0)) + 1
            self._last_trace = {"gcastarter_inference_error": f"{type(exc).__name__}: {exc}"[:240]}

    def _submit(self, observation) -> None:
        if getattr(self, "cpu_only", False) or self.client is None:
            return
        if self._task is None:
            generation = self._request_generation
            memory = self.reasoning_memory.render()
            self._task = asyncio.create_task(self.client.decide(
                observation, reasoning_memory=memory))
            self._task.add_done_callback(lambda task: self._request_finished(
                task, observation, generation))

    @staticmethod
    def _proposal_fresh(meta: tuple[Any, float, str | None], observation) -> bool:
        _proposal, source_elapsed, episode_id = meta
        age = float(observation.t) - source_elapsed
        return bool(0.0 <= age <= 4.0 and episode_id == observation.episode_id)

    @staticmethod
    def _cpu_action(action: Mapping[str, Any]) -> dict[str, Any]:
        return dict(action)

    def _previous_cpu_action_confirmed(self, observation) -> bool:
        """Whether the preceding visual interval followed an executed explorer action."""
        if getattr(self, "_last_action_source", None) not in {
                "gcastarter_cpu", "gcastarter_opener",
                "gcastarter_repetition_cpu_fallback", "gcastarter_cpu_script",
                "gcastarter_opener_script", "gcastarter_strategic_script"}:
            return False
        previous = getattr(self, "_previous_script", None)
        return bool(isinstance(previous, Mapping) and
                    _verified_script_step_outcome(observation, previous) == "completed")

    def _reset_v2_explorer(self, info: Mapping[str, Any], elapsed_s: float) -> None:
        self.explorer.reset_game(info)
        arms = []
        for cpu_arm in list(self.explorer.arms):
            try:
                script = self._script_library.register_cpu_script(cpu_arm_to_script(cpu_arm))
            except ValueError:
                continue
            arms.append(("script", script["script_id"]))
        standard_gameplay = [("script", script_id)
            for script_id in (self._script_library.scripts if self._script_library else ())
            if script_id not in getattr(self, "_lifecycle_script_ids", set())]
        self.explorer.arms = self._v2_exploration_arms(list(dict.fromkeys(
            [*arms, *standard_gameplay])))
        # NotebookExplorer normally resets once on its first screenshot.
        # V2 has already rebuilt the script arms from that screenshot's controls.
        self.explorer.last_elapsed = float(elapsed_s) - 0.001

    def _register_v2_lifecycle_scripts(self, allowed: set[str],
                                      start_keys: list[str],
                                      restart_keys: list[str], *,
                                      any_key_starts: bool = False) -> None:
        """Build an isolated, control-grounded set of lifecycle scripts."""
        self._lifecycle_scripts = getattr(self, "_lifecycle_scripts", {
            "start": [], "restart": []})
        self._lifecycle_script_ids = set(getattr(self, "_lifecycle_script_ids", set()))
        if self._script_library is None:
            return

        # Existing documented lifecycle inputs lead. Common controls remain
        # fallbacks only when the public control set supports them.
        start_fallbacks = ([key for key in sorted(allowed)
                            if key not in {"Space", "Enter"}]
                           if any_key_starts else [])
        start_order = list(dict.fromkeys([*start_keys, "Space", "Enter", *start_fallbacks]))
        restart_order = list(dict.fromkeys([*restart_keys, "r", "Space", "Enter"]))
        key_names = {"Space": "space", "Enter": "enter", "r": "r"}

        for role, keys in (("start", start_order), ("restart", restart_order)):
            for key in keys:
                if key not in allowed:
                    continue
                token = key_names.get(key, re.sub(r"[^A-Za-z0-9]+", "-", key).strip("-").lower())
                script_id = f"{role}-{token}"
                script = {"script_id": script_id, "steps": [{
                    "keys": [key], "mouse_buttons": [], "mouse_position": None,
                    "wheel": 0, "duration_ms": 100}]}
                self._script_library.register_cpu_script(script)
                self._lifecycle_scripts[role].append(script_id)
                self._lifecycle_script_ids.add(script_id)

        if self._allow_mouse:
            for role in ("start", "restart"):
                for suffix, point in (("click-center", [0.5, 0.5]),
                                      ("click-lower-center", [0.5, 0.625])):
                    script_id = f"{role}-{suffix}"
                    self._script_library.register_cpu_script({"script_id": script_id,
                        "steps": [{"keys": [], "mouse_buttons": ["left"],
                            "mouse_position": point, "wheel": 0, "duration_ms": 50}]})
                    self._lifecycle_scripts[role].append(script_id)
                    self._lifecycle_script_ids.add(script_id)

        # Keep explicitly documented controls and common keys first, while
        # retaining every compatible standard JSON lifecycle candidate.
        for role, ordered_keys in (("start", start_order), ("restart", restart_order)):
            tokens = [key_names.get(key, re.sub(r"[^A-Za-z0-9]+", "-", key).strip("-").lower())
                      for key in ordered_keys]
            preferred = [f"{role}-{token}" for token in tokens]
            existing = self._lifecycle_scripts[role]
            self._lifecycle_scripts[role] = list(dict.fromkeys([
                *(script_id for script_id in preferred if script_id in self._script_library.scripts),
                *existing]))

    def _load_standard_script_library(self) -> None:
        """Load all control-compatible standard scripts from the shared JSON library."""
        if self._script_library is None:
            return
        path = Path(__file__).parent / "script_library.json"
        entries = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(entries, list):
            raise ValueError(f"standard GCA Starter script library must be an array: {path}")
        for entry in entries:
            try:
                script = self._script_library.register_cpu_script(entry)
            except (TypeError, ValueError):
                continue
            role = script["script_id"].split("-", 1)[0]
            if role in {"start", "restart"}:
                self._lifecycle_scripts[role].append(script["script_id"])
                self._lifecycle_script_ids.add(script["script_id"])

    def _v2_exploration_arms(self, arms: list[tuple[Any, ...]]) -> list[tuple[Any, ...]]:
        """Exclude lifecycle-only scripts from adaptive gameplay exploration."""
        lifecycle_ids = set(getattr(self, "_lifecycle_script_ids", set()))
        return [arm for arm in arms if not (
            isinstance(arm, tuple) and len(arm) > 1 and arm[0] == "script" and
            str(arm[1]) in lifecycle_ids)]

    @staticmethod
    def _lifecycle_release_chunk() -> dict[str, Any]:
        return {"action": "gamescaling_chunk", "steps": [
            {"keys": [], "buttons": [], "wheel": 0, "duration_ms": 33}
            for _ in range(6)], "release_at_end": False, "gamescaling_native": True}

    def _invalidate_stale_gameplay_recommendations(self) -> None:
        self._strategic_context_generation = int(
            getattr(self, "_strategic_context_generation", 0)) + 1
        queue = getattr(self, "_script_queue", None)
        if queue is not None:
            queue.replace([])
        self._previous_recommended_script_ids = []
        self._previous_strategic_findings = expire_position_specific_findings(
            getattr(self, "_previous_strategic_findings", ""),
            int(getattr(self, "_strategic_max_words", 50)))

    def _lifecycle_decision(self, observation, gray: np.ndarray,
                            previous: Mapping[str, Any] | None,
                            physical_status: str) -> tuple[bool, dict[str, Any] | None]:
        """Run one sequential, verified start/active/restart recovery flow."""
        if self._title_matcher is None:
            self._title_matcher = VisualTitleMatcher(gray)
        title_match = self._title_matcher.matches(gray)
        now = float(observation.t)
        if getattr(self, "_lifecycle_state", None) not in {"start", "active", "restart"}:
            self._lifecycle_state = "active" if getattr(self, "_gameplay_confirmed", False) else "start"
        if title_match and self._lifecycle_state == "active":
            self._lifecycle_state = "restart"
            self._gameplay_confirmed = True
            self._invalidate_stale_gameplay_recommendations()
        if self._lifecycle_state == "active":
            return False, None
        kind = self._lifecycle_state
        recovery = self._lifecycle_recovery
        if not isinstance(recovery, dict) or recovery.get("kind") != kind:
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_step_remaining_ms = 0
            self._script_queue.replace([])
            recovery = {"kind": kind, "candidate": None, "attempted": [],
                "verified_steps": set(), "active_observations": 0}
            self._lifecycle_recovery = recovery

        # A lifecycle candidate only becomes eligible for transition credit after
        # all its ordered steps have verified physical execution.
        if previous and previous.get("source") == "gcastarter_lifecycle_script":
            if physical_status == "completed":
                recovery["verified_steps"].add(int(previous.get("step_index", 0)))
            if self._active_script is None and previous.get("script_id") == recovery.get("candidate"):
                expected = int(previous.get("step_count", 1))
                recovery["candidate_verified"] = len(recovery["verified_steps"]) >= expected
                if not recovery["candidate_verified"]:
                    recovery["attempted"].append(str(recovery["candidate"]))
                    recovery["candidate"] = None

        if not title_match:
            recovery["active_observations"] += 1
            if recovery.get("candidate_verified") and recovery["active_observations"] >= 2:
                successful_id = str(recovery.get("last_candidate") or "")
                if kind == "restart" and successful_id in self._script_library.scripts:
                    self._last_successful_restart_script_id = successful_id
                self._lifecycle_state = "active"
                self._gameplay_confirmed = True
                self._lifecycle_recovery = None
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
                return False, None
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_step_remaining_ms = 0
            self.explorer.arm = None
            return True, self._lifecycle_release_chunk()
        recovery["active_observations"] = 0
        self.explorer.arm = None

        if recovery.get("candidate_verified"):
            failed_candidate = recovery.get("candidate")
            if failed_candidate:
                recovery["attempted"].append(str(failed_candidate))
            recovery["candidate"] = None
            recovery["candidate_verified"] = False
            recovery["verified_steps"] = set()

        if self._active_script is None:
            recommendations = list(getattr(self, "_lifecycle_recommendations", {}).get(kind, ()))
            standard = list(getattr(self, "_lifecycle_scripts", {}).get(kind, ()))
            if kind == "restart":
                last = getattr(self, "_last_successful_restart_script_id", None)
                candidates = list(dict.fromkeys([*([last] if last else []), *recommendations, *standard]))
            else:
                candidates = list(dict.fromkeys([*recommendations, *standard]))
            selected_id = next((item for item in candidates
                                if item not in recovery["attempted"] and
                                item in self._script_library.scripts), None)
            if selected_id is None:
                # All candidates were tried. Begin another pass immediately;
                # recovery remains the owner until a fresh transition is verified.
                recovery["attempted"] = []
                recovery["verified_steps"] = set()
                recovery["candidate_verified"] = False
                selected_id = next((item for item in candidates
                                    if item in self._script_library.scripts), None)
            if selected_id is None:
                return True, self._lifecycle_release_chunk()
            self._active_script = self._script_library.scripts[selected_id]
            self._active_script_step = 0
            self._active_script_execution_id = uuid.uuid4().hex
            self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
            self._active_script_source = "gcastarter_lifecycle_script"
            self._active_script_request_id = getattr(self, "_script_origin_request_ids", {}).get(selected_id)
            recovery["candidate"] = selected_id
            recovery["last_candidate"] = selected_id
            recovery["verified_steps"] = set()
            recovery["candidate_verified"] = False

        script_id = self._active_script["script_id"]
        step = self._active_script["steps"][self._active_script_step]
        final_chunk = (self._active_step_remaining_ms <= 198 and
                       self._active_script_step == len(self._active_script["steps"]) - 1)
        action, dispatched_ms = self._script_action_chunk(self._active_script,
            self._active_script_step, self._active_step_remaining_ms,
            final_chunk=final_chunk)
        if not recovery.get("release_sent"):
            action["steps"] = [{"keys": [], "buttons": [], "wheel": 0,
                                "duration_ms": 33}, *action.get("steps", [])]
            recovery["release_sent"] = True
        self._previous_script = {"t": now, "script_id": script_id,
            "step_index": self._active_script_step, "step_count": len(self._active_script["steps"]),
            "dispatched_ms": dispatched_ms, "step": dict(step),
            "viewport": getattr(self, "_viewport", (1280, 720)),
            "frame_duration_ms": 1000.0 / max(1.0, float(getattr(observation, "fps", 20) or 20)),
            "source": "gcastarter_lifecycle_script",
            "request_id": self._active_script_request_id,
            "script_execution_id": getattr(self, "_active_script_execution_id", None)}
        return True, action

    def _strategic_system_prompt(self) -> str:
        profile = self._strategic_prompt_profile()
        return str(profile["system_prompt"]).format(
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 50)))

    def _strategic_prompt_profile(self) -> dict[str, Any]:
        path = (Path(__file__).parent / "prompt_profiles" /
            f"strategic_scripts_v2_{self.strategic_prompt_variant}.json")
        return json.loads(path.read_text(encoding="utf-8"))

    def _record_strategic_screenshot(self, observation) -> None:
        elapsed = float(observation.t)
        screenshot_frequency = float(getattr(self, "_strategic_screenshot_frequency_s",
            STRATEGIC_SCREENSHOT_INTERVAL_S))
        if (self._strategic_screenshots and
                elapsed - self._strategic_screenshots[-1][0] + 1e-9 < screenshot_frequency):
            return
        path = getattr(observation, "screenshot_path", None)
        if path is not None and Path(path).is_file():
            screenshot = Path(path)
        else:
            image = getattr(observation, "image_bytes", None)
            if not isinstance(image, (bytes, bytearray)):
                return
            sample_index = getattr(observation, "observation_index", None)
            if sample_index is None:
                sample_index = int(getattr(self, "_strategic_capture_counter", 0))
                self._strategic_capture_counter = sample_index + 1
            screenshot = Path(self._strategic_temp.name) / (
                f"observation-{sample_index}.jpg")
            screenshot.write_bytes(bytes(image))
        self._strategic_screenshots.append((elapsed,
            str(getattr(observation, "observation_id", "")), screenshot))

    def _strategic_prompt(self, now: float) -> tuple[str, list[Path], list[dict[str, Any]]]:
        context = self._context
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        controls_obj = getattr(player, "controls", None)
        game_name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                        getattr(game, "title", None) or "the game")
        game_rules = str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")
        controls = str(getattr(getattr(player, "context", None), "control_notes", "") or "")
        screenshots = sorted(
            ((t, oid, path) for t, oid, path in self._strategic_screenshots
             if t >= now - STRATEGIC_CONTEXT_WINDOW_S - 0.01),
            key=lambda item: item[0])[-10:]
        history = [dict(row) for row in self._strategic_history
                   if float(row.get("t", -1)) >= now - STRATEGIC_CONTEXT_WINDOW_S - 0.01]
        library = (self._script_library.scripts if self._script_library is not None else {})
        recently_executed = []
        recent_seen = set()
        for row in reversed(history):
            script_id = str(row.get("script_id") or "")
            if script_id and script_id not in recent_seen:
                recently_executed.append(script_id)
                recent_seen.add(script_id)
        lifecycle_groups = (getattr(self, "_lifecycle_scripts", {}).get("start", ()),
                            getattr(self, "_lifecycle_scripts", {}).get("restart", ()))
        lifecycle_ids = [script_id for index in range(max(map(len, lifecycle_groups), default=0))
            for group in lifecycle_groups if index < len(group)
            for script_id in (group[index],)]
        catalogue = select_strategic_script_catalogue(library,
            lifecycle_ids=lifecycle_ids,
            recently_executed_ids=recently_executed,
            recommended_ids=getattr(self, "_previous_recommended_script_ids", ()),
            newly_registered_ids=getattr(self, "_newly_registered_script_ids", ()),
            limit=30)
        findings = limit_findings_words(
            str(getattr(self, "_previous_strategic_findings", "") or ""),
            min(50, int(getattr(self, "_strategic_max_words", 50))))
        profile = self._strategic_prompt_profile()
        prompt = str(profile["user_prompt"]).format(
            game_name=game_name, game_rules=game_rules, controls=controls,
            screenshot_index=" ".join(f"{t:g}:{oid}" for t, oid, _ in screenshots),
            execution_history=format_execution_history(history),
            script_library="\n".join(f"{script['script_id']}: {script['description']}"
                                     for script in catalogue),
            previous_findings=findings or "None yet",
            llm_frequency_s=float(getattr(self, "_strategic_interval_s", STRATEGIC_INTERVAL_S)),
            screenshot_frequency_s=float(getattr(self, "_strategic_screenshot_frequency_s",
                STRATEGIC_SCREENSHOT_INTERVAL_S)),
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 50)))
        return prompt, [path for _, _, path in screenshots], [
            {"t": t, "observation_id": oid} for t, oid, _ in screenshots]

    def _submit_strategic_request(self, observation) -> bool:
        if self._strategic_task is not None or self._script_library is None:
            return False
        prompt, images, image_index = self._strategic_prompt(float(observation.t))
        if not images:
            self._metrics["gcastarter_strategic_skipped_no_screenshots"] = int(
                self._metrics.get("gcastarter_strategic_skipped_no_screenshots", 0)) + 1
            return False
        llm_images = [prepare_strategic_screenshot(path, self._strategic_temp.name)
                      for path in images]
        request_id = uuid.uuid4().hex
        self._strategic_request_id = request_id
        self._strategic_request_started_at = time.monotonic()
        self._strategic_submission = {"request_id": request_id, "prompt": prompt,
            "system_prompt": self._strategic_system_prompt(),
            "strategic_prompt_variant": self.strategic_prompt_variant,
            "reasoning_effort": (getattr(self.client, "effort", "medium")
                if getattr(self, "backend", None) == "codex_app_server" else
                getattr(self.client, "reasoning_effort", None)),
            "images": images, "image_index": image_index, "observation": observation,
            "source_observation_id": getattr(observation, "observation_id", None),
            "context_generation": int(getattr(self, "_strategic_context_generation", 0)),
            "request_started_monotonic": self._strategic_request_started_at}
        writer = getattr(self, "_trace_writer", None)
        if writer is not None:
            writer.emit("model.request.created", {"request_id": request_id,
                "request_type": "strategic_scripts", "model": self.strategic_model_id,
                "strategic_prompt_variant": self.strategic_prompt_variant,
                "reasoning_effort": self._strategic_submission["reasoning_effort"],
                "source_observation_id":
                    getattr(observation, "observation_id", None),
                "screenshot_observation_ids": [item["observation_id"] for item in image_index]},
                elapsed_s=observation.t, correlations={"request_id": request_id,
                    "observation_id": getattr(observation, "observation_id", None)},
                critical=False)
        self._metrics["gcastarter_strategic_requests"] = int(
            self._metrics.get("gcastarter_strategic_requests", 0)) + 1
        self._strategic_task = asyncio.create_task(self.client.run_structured(
            prompt=prompt, image_paths=llm_images, schema=strategic_response_schema(
                max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_words=int(getattr(self, "_strategic_max_words", 50)))))
        task = self._strategic_task
        task.add_done_callback(lambda completed: self._strategic_request_finished(
            completed, request_id, float(observation.t)))
        return True

    def _schedule_strategic_request(self, observation) -> None:
        """Submit an overdue request and advance only after a real submission.

        If inference crosses one or more cadence boundaries, the next request
        starts as soon as the prior response is harvested. The next deadline is
        then placed on the first future cadence boundary to avoid request gaps
        and catch-up bursts.
        """
        if (getattr(self, "cpu_only", False) or
                hasattr(self, "client") and self.client is None):
            return
        now = float(observation.t)
        if now < self._next_strategic_at:
            return
        if not self._submit_strategic_request(observation):
            return
        while self._next_strategic_at <= now:
            self._next_strategic_at += self._strategic_interval_s

    def _strategic_request_finished(self, task: asyncio.Task, request_id: str,
                                    source_elapsed: float) -> None:
        if self._strategic_task is not task or request_id != self._strategic_request_id:
            return
        self._strategic_task = None
        try:
            payload, latency = task.result()
            self._strategic_completed = (request_id, payload, float(latency), None,
                                         source_elapsed, time.monotonic())
        except asyncio.CancelledError:
            self._strategic_completed = (request_id, None, 0.0, "cancelled", source_elapsed,
                                         time.monotonic())
        except Exception as exc:
            self._strategic_completed = (request_id, None, 0.0,
                f"{type(exc).__name__}: {exc}"[:240], source_elapsed, time.monotonic())

    def _harvest_strategic_response(self, observation) -> None:
        completed, self._strategic_completed = self._strategic_completed, None
        if completed is None:
            return
        request_id, result, latency, error, source_elapsed, response_arrived = completed
        submission = self._strategic_submission or {}
        self._strategic_submission = None
        writer = getattr(self, "_trace_writer", None)
        if error:
            self._metrics["gcastarter_strategic_errors"] = int(
                self._metrics.get("gcastarter_strategic_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "failed",
                    "error": error, "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]}, None,
                    metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "failed", "error": error,
                        "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "response_elapsed_s": observation.t,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
            return
        if submission.get("context_generation", 0) != int(
                getattr(self, "_strategic_context_generation", 0)):
            self._metrics["gcastarter_strategic_invalidated_responses"] = int(
                self._metrics.get("gcastarter_strategic_invalidated_responses", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "status": "invalidated", "reason": "gameplay lifecycle context changed",
                    "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            return
        try:
            parsed = dict(result["parsed"]) if isinstance(result, Mapping) and isinstance(
                result.get("parsed"), Mapping) else result["parsed"]
            if isinstance(parsed, dict) and isinstance(parsed.get("findings"), str):
                parsed["findings"] = limit_findings_words(parsed["findings"],
                    int(getattr(self, "_strategic_max_words", 50)))
            validation = self._script_library.validate_response(parsed,
                max_new_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_findings_words=int(getattr(self, "_strategic_max_words", 50)))
            lifecycle_ids = set(getattr(self, "_lifecycle_script_ids", set()))
            lifecycle_ids.update(validation.lifecycle_recommendations["start"])
            lifecycle_ids.update(validation.lifecycle_recommendations["restart"])
            queue_ids = [script_id for script_id in validation.recommended_script_ids
                         if script_id not in lifecycle_ids]
            queue_ids.extend(item["script_id"] for item in validation.registered_scripts
                             if item["script_id"] not in lifecycle_ids)
            origin_request_ids = getattr(self, "_script_origin_request_ids", None)
            if not isinstance(origin_request_ids, dict):
                origin_request_ids = {}
                self._script_origin_request_ids = origin_request_ids
            for script in validation.registered_scripts:
                origin_request_ids[script["script_id"]] = request_id
                arm = ("script", script["script_id"])
                if script["script_id"] not in lifecycle_ids and arm not in self.explorer.arms:
                    self.explorer.arms.append(arm)
            self._script_queue.replace(queue_ids)
            self._lifecycle_recommendations = {
                kind: [script_id for script_id in validation.lifecycle_recommendations[kind]
                       if script_id in self._script_library.scripts]
                for kind in ("start", "restart")}
            for kind in ("start", "restart"):
                for script_id in self._lifecycle_recommendations[kind]:
                    origin_request_ids[script_id] = request_id
            self._queued_batch_request_id = request_id
            self._previous_recommended_script_ids = list(validation.recommended_script_ids)
            self._newly_registered_script_ids = [item["script_id"]
                for item in validation.registered_scripts]
            self._previous_strategic_findings = limit_findings_words(validation.findings,
                int(getattr(self, "_strategic_max_words", 50)))
            self._metrics["gcastarter_strategic_registered_scripts"] = int(
                self._metrics.get("gcastarter_strategic_registered_scripts", 0)) + len(
                    validation.registered_scripts)
            event = {"request_id": request_id, "request_type": "strategic_scripts",
                "model": self.strategic_model_id,
                "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                "reasoning_effort": submission.get("reasoning_effort"),
                "status": "valid", "latency_s": latency,
                "source_observation_id": submission.get("source_observation_id"),
                "proposed_script_count": len(result.get("parsed", {}).get("new_scripts", [])),
                "recommended_script_ids": validation.recommended_script_ids,
                "registered_script_ids": [item["script_id"] for item in validation.registered_scripts],
                "lifecycle_recommendations": validation.lifecycle_recommendations,
                "rejected_lifecycle_recommendations": {
                    kind: [script_id for script_id in result.get("parsed", {}).get(
                        "lifecycle_recommendations", {}).get(kind, [])
                        if script_id not in self._script_library.scripts]
                    for kind in ("start", "restart")},
                "registered_scripts": validation.registered_scripts,
                "rejected_scripts": validation.rejected_scripts,
                "rejected_recommendations": validation.rejected_recommendations,
                "replaced_queue": True, "queue": list(self._script_queue),
                "findings": validation.findings}
            if writer is not None:
                writer.emit("model.response", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
                writer.emit("gcastarter.strategic_scripts", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]},
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation": event}, metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "valid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
        except Exception as exc:
            self._metrics["gcastarter_strategic_validation_errors"] = int(
                self._metrics.get("gcastarter_strategic_validation_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "invalid",
                    "error": f"{type(exc).__name__}: {exc}"[:240], "latency_s": latency},
                    elapsed_s=observation.t, correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self.debug_dump_writer.submit({
                    "system_prompt": submission.get("system_prompt"),
                    "prompt": submission.get("prompt"),
                    "images": [{"type": "localImage", "path": str(path)}
                               for path in submission.get("images", [])]},
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation_error": f"{type(exc).__name__}: {exc}"[:240]},
                    metadata={"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "status": "invalid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})

    def _script_action_chunk(self, script: Mapping[str, Any], step_index: int,
                             remaining_ms: int, *, final_chunk: bool) -> tuple[dict[str, Any], int]:
        step = script["steps"][step_index]
        if int(step["wheel"]):
            action = script_step_to_action(step, viewport=self._viewport)
            return action, int(step["duration_ms"])
        duration = min(int(remaining_ms), 198)
        slices, rest = [], duration
        position = step.get("mouse_position")
        point = None if position is None else (
            min(self._viewport[0] - 1, max(0, round(float(position[0]) * self._viewport[0]))),
            min(self._viewport[1] - 1, max(0, round(float(position[1]) * self._viewport[1]))))
        while rest > 0:
            part = min(33, rest)
            item = {"keys": list(step["keys"]), "buttons": list(step["mouse_buttons"]),
                "wheel": 0, "duration_ms": part}
            if point is not None:
                item.update(x=point[0], y=point[1])
            slices.append(item)
            rest -= part
        if final_chunk:
            slices.append({"keys": [], "buttons": [], "wheel": 0, "duration_ms": 0})
        action = {"action": "gamescaling_chunk", "steps": slices,
            "release_at_end": False, "gamescaling_native": True}
        if point is not None:
            action["mouse_endpoint"] = point
        return action, duration

    @staticmethod
    def _action_succeeded(observation) -> bool:
        result = getattr(observation, "previous_result", None)
        if not isinstance(result, Mapping) or result.get("errors") or result.get("error"):
            return False
        if result.get("actions"):
            return True
        # The official GGA runtime returns its accepted tool result directly
        # (`ok`/`tool`); the internal `actions` list is not present there.
        return bool(result.get("ok") is True and
                    str(result.get("tool") or "").casefold() not in {"", "skip", "wait"} and
                    not result.get("notice"))

    @staticmethod
    def _action_continues_native_sequence(observation) -> bool:
        """True when GGA's skip means a native sequence is still executing."""
        result = getattr(observation, "previous_result", None)
        return (isinstance(result, Mapping) and not result.get("errors") and
                not result.get("error") and result.get("ok") is True and
                str(result.get("tool") or "").casefold() == "skip")

    async def _decide_script_v2(self, observation):
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.capture_observation(observation)
        info = dict(observation.public_info or {})
        self._viewport = (int(info.get("width", 1280)), int(info.get("height", 720)))
        if not getattr(self, "cpu_only", False):
            self._record_strategic_screenshot(observation)
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        gray = _gray(bytes(image))
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {})
        episode_restarted = (float(observation.t) < float(self.explorer.last_elapsed) or
                float(observation.t) == float(self.explorer.last_elapsed) and
                not observation.previous_result)
        if episode_restarted:
            self._reset_v2_explorer(info, float(observation.t))
            self._title_matcher = None
            self._gameplay_confirmed = False
            self._lifecycle_recovery = None
            self._lifecycle_state = "start"
            self._gameplay_title_invalidated = False
            self._strategic_context_generation = int(
                getattr(self, "_strategic_context_generation", 0)) + 1
        scene_id = getattr(observation, "scene_id", None)
        previous_scene_id = getattr(self, "_strategic_scene_id", None)
        if (not episode_restarted and previous_scene_id is not None and scene_id is not None and
                str(previous_scene_id) != str(scene_id)):
            self._invalidate_stale_gameplay_recommendations()
            self._gameplay_title_invalidated = True
        self._strategic_scene_id = scene_id
        cpu_action = self._cpu_action(self.explorer.step(cpu_observation,
            reward_eligible=self._previous_cpu_action_confirmed(observation)))
        succeeded = self._action_succeeded(observation)
        previous, self._previous_script = self._previous_script, None
        physical = "unverified"
        if previous is not None:
            physical = _verified_script_step_outcome(observation, previous)
            record = {"t": previous["t"], "script_id": previous["script_id"],
                "step_index": previous["step_index"], "accepted": succeeded,
                "physical_execution_status": physical,
                "physical_execution_verified": physical == "completed",
                "visual_response": round(float(self.explorer.diff), 4),
                "source": previous["source"]}
            record["execution_record"] = _verified_script_step_record(observation, previous)
            self._strategic_history.append(record)
            if previous.get("request_id"):
                record["request_id"] = previous["request_id"]
        if self._active_script is not None and previous is not None:
            if physical == "completed":
                self._active_step_remaining_ms = max(0,
                    self._active_step_remaining_ms - int(previous["dispatched_ms"]))
                if self._active_step_remaining_ms == 0:
                    self._active_script_step += 1
                    if self._active_script_step >= len(self._active_script["steps"]):
                        self._active_script = None
                        self._active_script_step = 0
                        self._active_script_execution_id = None
                    else:
                        self._active_step_remaining_ms = int(
                            self._active_script["steps"][self._active_script_step]["duration_ms"])
            elif not self._action_continues_native_sequence(observation):
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
        if not getattr(self, "cpu_only", False):
            self._harvest_strategic_response(observation)
        now = float(observation.t)
        if not getattr(self, "cpu_only", False):
            self._schedule_strategic_request(observation)

        lifecycle_handled, chosen = self._lifecycle_decision(
            observation, gray, previous, physical)
        if lifecycle_handled:
            source = ("gcastarter_lifecycle_script" if self._previous_script is not None
                      else "gcastarter_lifecycle_wait")
            request_id = None
        else:
            source = self._active_script_source if self._active_script is not None else "gcastarter_cpu_script"
            request_id = self._active_script_request_id if self._active_script is not None else None
            if self._active_script is None:
                next_id = self._script_queue.pop_next()
                if next_id is not None and self._script_library is not None:
                    self._active_script = self._script_library.scripts[next_id]
                    self._active_script_step = 0
                    self._active_script_execution_id = uuid.uuid4().hex
                    self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                    source = "gcastarter_strategic_script"
                    request_id = self._queued_batch_request_id
                    self._active_script_source = source
                    self._active_script_request_id = request_id
                elif cpu_action and cpu_action.get("action") == "script_ref":
                    self._active_script = self._script_library.scripts.get(str(cpu_action["script_id"]))
                    self._active_script_step = 0
                    self._active_script_execution_id = uuid.uuid4().hex
                    self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                    source = "gcastarter_cpu_script"
                    self._active_script_source = source
                    self._active_script_request_id = None
                elif cpu_action and self.explorer.last_kind != "opener":
                    script_id = f"cpu-opener-{uuid.uuid4().hex[:12]}"
                    script = action_to_script(cpu_action, script_id=script_id,
                                              viewport=self._viewport)
                    if script is not None:
                        self._active_script = self._script_library.register_cpu_script(script)
                        self._active_script_step = 0
                        self._active_script_execution_id = uuid.uuid4().hex
                        self._active_step_remaining_ms = int(self._active_script["steps"][0]["duration_ms"])
                        source = ("gcastarter_opener_script" if self.explorer.last_kind == "opener"
                                  else "gcastarter_cpu_script")
                        self._active_script_source = source
                        self._active_script_request_id = None
            if self._active_script is not None:
                source = self._active_script_source
                request_id = self._active_script_request_id
                script_id = self._active_script["script_id"]
                arm = ("script", script_id)
                if arm not in self.explorer.arms and script_id not in self._lifecycle_script_ids:
                    self.explorer.arms.append(arm)
                self.explorer.arm = arm
                self.explorer.arm_age = 0
                final_chunk = (self._active_step_remaining_ms <= 198 and
                               self._active_script_step == len(self._active_script["steps"]) - 1)
                chosen, dispatched_ms = self._script_action_chunk(self._active_script,
                    self._active_script_step, self._active_step_remaining_ms,
                    final_chunk=final_chunk)
                self._previous_script = {"t": now, "script_id": script_id,
                    "step_index": self._active_script_step, "dispatched_ms": dispatched_ms,
                    "step": dict(self._active_script["steps"][self._active_script_step]),
                    "viewport": self._viewport,
                    "frame_duration_ms": 1000.0 / max(1.0, float(info.get("fps") or 20)),
                    "idle_step": not (self._active_script["steps"][self._active_script_step].get("keys") or
                        self._active_script["steps"][self._active_script_step].get("mouse_buttons") or
                        self._active_script["steps"][self._active_script_step].get("wheel") or
                        self._active_script["steps"][self._active_script_step].get("mouse_position") is not None),
                    "source": source, "request_id": request_id,
                    "script_execution_id": self._active_script_execution_id}
            else:
                self.explorer.arm = None
                chosen = None
            action_id = self._debug_selected_action(observation, chosen, source,
                "strategic_priority_queue" if source == "gcastarter_strategic_script"
                else "notebook_script_explorer", request_id=request_id)
        if lifecycle_handled:
            action_id = self._debug_selected_action(observation, chosen, source,
                "visual_title_screen_lifecycle_recovery")
        self._last_action_source = source if chosen is not None else None
        self._last_trace = {"gcastarter_selected_source": source,
            "gcastarter_script_queue_depth": len(list(self._script_queue)),
            "gcastarter_lifecycle_state": self._lifecycle_state,
            "gcastarter_lifecycle_owner": "cpu"}
        if getattr(self, "_trace_writer", None) is not None:
            script_steps = (self._active_script.get("steps", [])
                            if self._active_script is not None else [])
            identity_steps = [{**step, "keys": sorted(step.get("keys", [])),
                "mouse_buttons": sorted(step.get("mouse_buttons", []))}
                for step in script_steps]
            self._trace_writer.emit("gcastarter.script_arbitration", {
                "selected_source": source if chosen is not None else "none",
                "script_id": self._previous_script.get("script_id") if self._previous_script else None,
                "script_identity": (hashlib.sha256(json.dumps(
                    identity_steps, sort_keys=True,
                    separators=(",", ":")).encode("utf-8")).hexdigest()
                    if self._active_script is not None else None),
                "step_index": (self._previous_script.get("step_index")
                    if self._previous_script else None),
                "dispatched_ms": (self._previous_script.get("dispatched_ms")
                    if self._previous_script else None),
                "request_id": (self._previous_script.get("request_id")
                    if self._previous_script else None),
                "script_execution_id": (self._previous_script.get("script_execution_id")
                    if self._previous_script else None),
                "queue_depth": len(list(self._script_queue)),
                "lifecycle_state": self._lifecycle_state,
                "lifecycle_owner": "cpu",
                "viewport_width": self._viewport[0], "viewport_height": self._viewport[1],
                "observation_id": observation.observation_id}, elapsed_s=now,
                correlations={"observation_id": observation.observation_id,
                    **({"request_id": self._previous_script["request_id"]}
                       if self._previous_script and self._previous_script.get("request_id") else {})},
                critical=False)
        return SimpleNamespace(controller_id="gcastarter_cpu",
            decision=Decision(plan=ActionPlan(actions=[chosen] if chosen is not None else []),
                note=source, provider_metadata={
                    **({"gcastarter_debug_action_id": action_id} if action_id else {}),
                    **({"script_id": self._previous_script["script_id"],
                        "script_execution_id": self._previous_script["script_execution_id"],
                        "script_step_index": self._previous_script["step_index"],
                        "script_request_id": self._previous_script.get("request_id")}
                       if self._previous_script else {})}))

