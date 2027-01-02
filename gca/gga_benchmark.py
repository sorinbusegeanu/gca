"""Run the GGA public practice games through shared VLM, CPU, and hybrid agents."""

from __future__ import annotations

import asyncio
import contextlib
import dataclasses
import json
import subprocess
import math
import os
import re
import shutil
import csv
import hashlib
import heapq
import itertools
import statistics
import logging
import sys
import time
import tempfile
import traceback
import uuid
from collections import OrderedDict, deque
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Mapping

import yaml

from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from catalog.models import load_model
from env.action_executor import ActionExecutor
from env.browser_manager import BrowserConfig, BrowserGameManager
from env.game_launcher import GameLauncher
from harnesses.base import (
    ActionOutcome,
    Decision,
    HarnessContext,
    HarnessObservation,
    ObservationFrame,
    PublicTaskInstructions,
)
from harnesses.capabilities import CAPABILITY_FIELDS, CapabilityConfig
from harnesses.actions import validate_competition_actions
from harnesses.vlm import VLMConfig, VLMHarness
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.hybrid import (HybridHarness, V71_RESPONSE_SCHEMA_VERSION,
    V80_RESPONSE_SCHEMA_VERSION, V81_RESPONSE_SCHEMA_VERSION,
    V81B_RESPONSE_SCHEMA_VERSION, V81C_RESPONSE_SCHEMA_VERSION,
    V81D_RESPONSE_SCHEMA_VERSION, V81F_RESPONSE_SCHEMA_VERSION)
from harnesses.lifecycle import _ocr_image
from harnesses.tactical import TacticalServerManager
from harnesses.macros import (COORDINATE_REGION_MAX_DISTANCE,
                              CompiledActionProgram, MacroExecutor)
from harnesses.runtime import GameplayController
from tools.trace import TraceWriter
from tools.trace.render import render_episode, render_tree
from tools.trace.writer import redact_multimodal_request

LOGGER = logging.getLogger(__name__)

from .benchmark import DEFAULT_MODEL, _model_profile, _slug
from .benchmark_console import (format_v4_console_table as _format_v4_console_table,
    print_v4_console_summary, v4_trace_metrics as _v4_trace_metrics,
    write_step3_operation_timing_report)
from .benchmark_results import aggregate_gga_metrics, append_gga_run_result_row
from .gga import (
    GGA_DECISION_INTERVAL_S,
    GGA_DECISION_LIMIT_S,
    GGA_DEFAULT_DURATION_S,
    OFFICIAL_GAME_ORDER,
    aggregate_gga_scores,
    game_seed,
    load_practice_games,
    load_ds01_games,
    next_decision_boundary,
    normalize_gga_score,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
_TRACE_WRITERS: dict[Path, TraceWriter] = {}


def _capability_mapping(args: Any, profile: Mapping[str, Any] | None = None) -> dict[str, bool]:
    """Resolve every capability from the typed defaults, profile and CLI overrides."""
    defaults = dataclasses.asdict(CapabilityConfig())
    profile_values = (profile or {}).get("capabilities", {})
    retired_fields = {"controller_replay_validation", "controller_effectiveness_monitoring"}
    if not isinstance(profile_values, Mapping) or set(profile_values) - set(CAPABILITY_FIELDS) - retired_fields:
        raise ValueError("execution profile contains unknown capability fields")
    defaults.update({key: value for key, value in profile_values.items()
                     if key in CAPABILITY_FIELDS})
    resolved: dict[str, bool] = {}
    strict = bool((profile or {}).get("strict_protocol"))
    for name, default in defaults.items():
        supplied = getattr(args, name, None)
        if supplied is not None and not isinstance(supplied, bool):
            raise SystemExit(f"capability {name} must be boolean")
        if strict and supplied is not None and supplied is not default:
            label = getattr(args, "benchmark_version", None) or "profile"
            raise SystemExit(f"{label} requires capability {name}={default}")
        value = default if supplied is None else supplied
        setattr(args, name, value)
        resolved[name] = value
    return dataclasses.asdict(CapabilityConfig.from_mapping(resolved))


def _tactical_server_interpreter(args: Any, *, project_root: Path = PROJECT_ROOT) -> str:
    def preserve_environment_path(value: str | Path) -> str:
        # Do not resolve python symlinks: a venv's `bin/python` commonly points
        # at the system executable while its directory determines the packages.
        path = Path(value).expanduser()
        return str(path if path.is_absolute() else (Path.cwd() / path))

    configured = getattr(args, "tactical_server_interpreter", None)
    if configured:
        return preserve_environment_path(configured)
    configured = os.environ.get("GCA_TACTICAL_SERVER_PYTHON")
    if configured:
        return preserve_environment_path(configured)
    isolated = project_root / ".venv-sglang" / "bin" / "python"
    if isolated.is_file() and os.access(isolated, os.X_OK):
        return preserve_environment_path(isolated)
    return sys.executable


class _RamScreenshotStore:
    """Bounded RAM frame store; files are materialized only for path consumers."""
    def __init__(self, episode_id: str, *, capacity: int = 512,
                 max_bytes: int = 128 * 1024 * 1024):
        import threading
        root = Path("/dev/shm")
        if not root.is_dir() or not os.access(root, os.W_OK):
            root = Path(tempfile.gettempdir())
        self.directory = root / f"gca-v88-{os.getpid()}" / _slug(episode_id)
        self.episode_id = episode_id
        self.capacity = max(8, capacity)
        self.max_bytes = max(1, int(max_bytes))
        self._entries: OrderedDict[Path, dict[str, Any]] = OrderedDict()
        self._owners: dict[str, set[Path]] = {}
        self._frame_paths: dict[int, Path] = {}
        self._bytes = 0
        self._lock = threading.RLock()
        self.last_materialization_s = 0.0
        self.metrics = {"frames_registered": 0, "bytes_retained": 0,
            "materializations": 0, "materialization_s": 0.0,
            "materialization_failures": 0, "evictions": 0}

    def store(self, frame_id: int, data: bytes, suffix: str, *,
              alias_frame_ids: tuple[int, ...] | list[int] = ()) -> Path:
        target = self.directory / f"frame_{int(frame_id):08d}{suffix}"
        blob = bytes(data)
        with self._lock:
            if target in self._entries:
                self._entries.move_to_end(target)
                for alias in alias_frame_ids:
                    self._frame_paths[int(alias)] = target
                return target
            while (len(self._entries) >= self.capacity or self._bytes + len(blob) > self.max_bytes):
                expired = next((path for path, entry in self._entries.items()
                                if not entry["owners"]), None)
                if expired is None:
                    raise BufferError("all RAM screenshots are leased; frame capacity exhausted")
                entry = self._entries.pop(expired)
                self._bytes -= entry["size"]
                for alias, alias_path in list(self._frame_paths.items()):
                    if alias_path == expired:
                        self._frame_paths.pop(alias, None)
                self.metrics["evictions"] += 1
                if entry["materialized"]:
                    with contextlib.suppress(OSError):
                        expired.unlink()
            self._entries[target] = {"data": blob, "size": len(blob), "owners": set(),
                                     "materialized": False, "frame_id": int(frame_id)}
            self._bytes += len(blob)
            self._frame_paths[int(frame_id)] = target
            for alias in alias_frame_ids:
                self._frame_paths[int(alias)] = target
            self.metrics["frames_registered"] += 1
            self.metrics["bytes_retained"] = self._bytes
        return target

    def has(self, path: Path) -> bool:
        with self._lock:
            return path in self._entries

    def frame_capture(self, frame_id: int):
        """Return a stable in-memory capture for evidence tied to a source frame."""
        from types import SimpleNamespace
        wanted = int(frame_id)
        with self._lock:
            path = self._frame_paths.get(wanted)
            entry = self._entries.get(path) if path is not None else None
            if entry is not None:
                self._entries.move_to_end(path)
                return SimpleNamespace(
                    compressed_data=bytes(entry["data"]), path=path,
                    metadata={"frame_id": wanted, "episode_id": self.episode_id})
        return None

    def pin(self, paths: tuple[Path, ...] | list[Path], owner: str) -> None:
        with self._lock:
            owned = self._owners.setdefault(owner, set())
            for path in paths:
                entry = self._entries.get(Path(path))
                if entry is not None:
                    entry["owners"].add(owner)
                    owned.add(Path(path))

    def release(self, owner: str) -> None:
        with self._lock:
            for path in self._owners.pop(owner, set()):
                entry = self._entries.get(path)
                if entry is not None:
                    entry["owners"].discard(owner)

    def _materialize(self, paths: tuple[Path, ...]) -> tuple[Path, ...]:
        ready = []
        for path in paths:
            with self._lock:
                entry = self._entries.get(Path(path))
                if entry is None:
                    if Path(path).is_file():
                        ready.append(Path(path))
                    continue
                if not entry["materialized"]:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(entry["data"])
                    entry["materialized"] = True
                self._entries.move_to_end(path)
                ready.append(path)
        return tuple(ready)

    async def materialize_paths(self, paths: tuple[Path, ...] | list[Path]) -> bool:
        started = time.perf_counter()
        try:
            ready = await asyncio.to_thread(self._materialize, tuple(Path(path) for path in paths))
        except OSError:
            self.metrics["materialization_failures"] += 1
            raise
        finally:
            self.last_materialization_s = time.perf_counter() - started
            self.metrics["materializations"] += 1
            self.metrics["materialization_s"] += self.last_materialization_s
        required = [Path(path) for path in paths if Path(path).parent == self.directory]
        return all(path in ready for path in required)

    def close(self) -> None:
        with self._lock:
            self._entries.clear()
            self._owners.clear()
            self._frame_paths.clear()
            self._bytes = 0
            self.metrics["bytes_retained"] = 0
        with contextlib.suppress(OSError):
            shutil.rmtree(self.directory)


def _episode_image_reference(path: Path, episode_dir: Path, *, frame_id: int | None = None) -> str:
    try:
        return str(path.relative_to(episode_dir))
    except ValueError:
        return f"ram://{frame_id if frame_id is not None else path.stem}"


def _evidence_priority(reason: str, capture: Any, observation_id: str) -> int:
    if reason == "final_state":
        return 110
    if reason == "initial_state":
        return 100
    if any(state in reason for state in ("entity_tracking_source:appeared:",
            "entity_tracking_source:missing:", "entity_tracking_source:reacquired:")):
        if ":player" in reason:
            return 105
        if any(role in reason for role in
                (":target", ":resource", ":threat", ":interactable", ":objective")):
            return 99
    if "entity_tracking_absence" in reason:
        return 98 if any(role in reason for role in
            (":player", ":target", ":resource", ":threat", ":interactable", ":objective")) else 70
    if "entity_tracking_failure" in reason:
        return 96
    if any(token in reason for token in ("failure", "timeout", "rejection", "regression", "death")):
        return 90
    if reason in {"lifecycle_transition", "objective_reward", "objective_completion"}:
        return 70
    if reason == "controller_failure_or_handoff":
        return 80
    if reason == "entity_discovery_source":
        # Keep the exact frame used to validate durable discovery definitions.
        # It may displace ordinary samples and tracking samples, but remains
        # below initial and final episode states.
        return 97
    if reason.startswith("abti_visual_pair:"):
        # Decision frames are sampled explicitly and are more useful than
        # ordinary periodic screenshots, while remaining below critical states.
        return 82
    if reason.startswith("abti_debug_functional:"):
        return 84
    if "entity_tracking_source:moved:player" in reason:
        return 100
    if "entity_tracking_source" in reason:
        # Preserve the exact frame behind a published detection so its box can
        # be audited later, even when ordinary screenshots are evicted.
        return 96
    return 10


def _evidence_victim(evidence: Mapping[int, Mapping[str, Any]], incoming_priority: int) -> int | None:
    """Choose strictly lower-priority evidence; equal-value evidence is retained."""
    victim = min(evidence, key=lambda ident: evidence[ident]["priority"], default=None)
    return victim if victim is not None and evidence[victim]["priority"] < incoming_priority else None


def _record_tactical_physical_dispatch(harness: HybridHarness, dispatched: dict[str, Any],
        event: dict[str, Any], *, event_at: float, episode_started: float,
        seen_execution_ids: set[str], trace_writer: TraceWriter) -> bool:
    request_id = dispatched.get("tactical_request_id")
    if not request_id or event.get("event") not in {"keydown", "mousedown", "input_dispatched"}:
        return False
    execution_id = str(dispatched.get("execution_id") or dispatched.get("parent_execution_id") or "")
    if not execution_id or execution_id in seen_execution_ids:
        return False
    seen_execution_ids.add(execution_id)
    record = {"request_id": request_id, "candidate_id": dispatched.get("candidate_id"),
        "execution_id": execution_id,
        "parent_execution_id": dispatched.get("parent_execution_id"),
        "observation_id": dispatched.get("source_observation_id"),
        "input_event_id": dispatched.get("event_id"), "input_event": event.get("event"),
        "action": dispatched.get("action"), "input_dispatch_monotonic_s": event_at}
    recommendation = getattr(harness, "last_trace", {}).get("tactical_recommendation") or {}
    record["objective_id"] = recommendation.get("objective_id")
    record["scene_id"] = recommendation.get("scene_id")
    for field in ("behavior", "target_id", "expected_effect"):
        record[field] = recommendation.get(field)
    record["changed_cpu_decision"] = bool(recommendation.get("changed_cpu_decision"))
    record["arbitrated_at_monotonic_s"] = recommendation.get("arbitrated_at_monotonic_s")
    if isinstance(record["arbitrated_at_monotonic_s"], (int, float)):
        dispatch_latency = max(0.0, event_at - float(record["arbitrated_at_monotonic_s"]))
        record["arbitration_to_dispatch_s"] = dispatch_latency
        metrics_existing = harness.metrics.get("tactical") or {}
        metrics_existing.setdefault("arbitration_to_dispatch_s", []).append(dispatch_latency)
    else:
        record["arbitration_to_dispatch_s"] = None
    harness.record_tactical_dispatch(record)
    metrics = harness.metrics.get("tactical") or {}
    metrics["dispatched"] = int(metrics.get("dispatched", 0)) + 1
    metrics["dispatch_event_count"] = int(metrics.get("dispatch_event_count", 0)) + 1
    trace_writer.emit("tactical.action_dispatch", record,
        elapsed_s=max(0.0, event_at - episode_started),
        correlations={key: record[key] for key in
            ("request_id", "execution_id", "observation_id") if record.get(key)}, critical=True)
    return True

_VERSION_EXECUTION_PROFILES = {
    "V8.1b-control": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1b-control-run2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1b": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1b-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1c": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1c-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1d": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1d-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1d-run2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1d-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1e": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "low", "model_thinking": "low", "response_mode": "v8.1b-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1f": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1f-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1f-run2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium", "response_mode": "v8.1f-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.1-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.1b-repeat": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.1b-coaching",
        "objective_reward_mode": "disabled", "duration_s_per_game": 300.0,
        "runs": 1, "repeat_same_seed": True, "agent": "hybrid"},
    "V8.2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.3": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.4": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.5": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.6": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.6.1": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.6.2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True}},
    "V8.7": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True,
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True,
        "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.1": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.2": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.3": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.4": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.5": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.6": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.8.7": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": "coach",
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "tactical_vlm": True, "artifact_profile": "lean",
        "capabilities": {"entity_discovery": True, "entity_tracking": True,
            "dynamic_cpu_candidates": True, "semantic_learning": True,
            "reusable_behaviors": True, "productive_persistence": True,
            "mechanics_experiments": True, "continuous_capture": True,
            "tactical_vlm": True}},
    "V8.2a": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.1b-coaching",
        "objective_reward_mode": "observe", "duration_s_per_game": 300.0,
        "runs": 1, "repeat_same_seed": True, "agent": "hybrid"},
    "V8.2b": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.1b-coaching",
        "objective_reward_mode": "learn", "duration_s_per_game": 300.0,
        "runs": 1, "repeat_same_seed": True, "agent": "hybrid"},
    "V8.2c": {"hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.1b-coaching",
        "objective_reward_mode": "coach", "duration_s_per_game": 300.0,
        "runs": 1, "repeat_same_seed": True, "agent": "hybrid"},
    "V8.0-corrected": {"hybrid_config": "V8.0", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.0-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V8.0": {"hybrid_config": "V8.0", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v8.0-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
    "V7.1": {"hybrid_config": "V7.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "response_mode": "v7.1-coaching",
        "duration_s_per_game": 300.0, "agent": "hybrid"},
}

# Matched tactical-effectiveness protocol. These profiles intentionally share
# every gameplay setting; A removes only the tactical worker, B retains its
# existing numeric 384px contract, and C enables structured proposals and crops.
_V888_COMMON = {**_VERSION_EXECUTION_PROFILES["V8.8.7"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V8.8.7"]["capabilities"])}
_VERSION_EXECUTION_PROFILES["V8.8.8-A"] = {**_V888_COMMON,
    "tactical_vlm": False, "capabilities": {**_V888_COMMON["capabilities"], "tactical_vlm": False},
    "tactical_response_mode": "numeric", "tactical_max_image": 384,
    "tactical_adaptive_visual_input": False}
_VERSION_EXECUTION_PROFILES["V8.8.8-B"] = {**_V888_COMMON,
    "tactical_vlm": True, "tactical_response_mode": "numeric", "tactical_max_image": 384,
    "tactical_adaptive_visual_input": False}
_VERSION_EXECUTION_PROFILES["V8.8.8-C"] = {**_V888_COMMON,
    "tactical_vlm": True, "tactical_response_mode": "structured", "tactical_max_image": 768,
    "tactical_adaptive_visual_input": True, "tactical_max_visual_crops": 4,
    "tactical_max_output_tokens": 128}
_VERSION_EXECUTION_PROFILES["V8.8.8"] = _VERSION_EXECUTION_PROFILES["V8.8.8-C"]
# V8.8.9 retains the complete-system runtime configuration. Its code changes
# restore action/lifecycle/reward observability; gameplay acceptance remains a
# separate benchmark gate.
_VERSION_EXECUTION_PROFILES["V8.8.9"] = dict(_VERSION_EXECUTION_PROFILES["V8.8.8"])
_VERSION_EXECUTION_PROFILES["V8.8.9"]["capabilities"] = {
    **_VERSION_EXECUTION_PROFILES["V8.8.9"]["capabilities"], "slow_llm": True}
_VERSION_EXECUTION_PROFILES["V9"] = {
    **_VERSION_EXECUTION_PROFILES["V8.8.9"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V8.8.9"]["capabilities"]),
    "runtime": "official-kaggle-gga",
}
_VERSION_EXECUTION_PROFILES["V10"] = {
    **_VERSION_EXECUTION_PROFILES["V9"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V9"]["capabilities"],
        "spatial_world_model": True},
    "profile_description": "V9 official runtime with spatial understanding and world modelling",
}
_VERSION_EXECUTION_PROFILES["V10-A"] = {
    **_VERSION_EXECUTION_PROFILES["V9"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V9"]["capabilities"],
        "spatial_world_model": False},
    "profile_description": "V10 controlled baseline with spatial world modelling disabled",
}
_VERSION_EXECUTION_PROFILES["V10-B"] = {
    **_VERSION_EXECUTION_PROFILES["V10"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10"]["capabilities"]),
    "profile_description": "V10 controlled treatment with spatial world modelling enabled",
}
_VERSION_EXECUTION_PROFILES["V10.1"] = {
    **_VERSION_EXECUTION_PROFILES["V10"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V10"]["capabilities"],
        "autonomous_object_discovery": True},
    "profile_description": "V10 with autonomous CPU visual object discovery and tracking",
}
_VERSION_EXECUTION_PROFILES["V10.2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.1"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V10.1"]["capabilities"],
        "robust_spatial_correlation": True,
        "visual_navigation_reconstruction": True,
        "spatial_control_primitives": True,
        "controller_replay_validation": True,
        "controller_effectiveness_monitoring": True},
    # Structured tactical replies may include an optional visual finding. The
    # previous 128-token cap truncated these replies before the decision closed.
    "tactical_max_output_tokens": 256,
    "profile_description": "V10.1 with complete spatial planning and monitored generated controllers",
}
_VERSION_EXECUTION_PROFILES["V10.2.0"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2"]["capabilities"]),
    "profile_description": "V10.2.0 patch baseline",
}
_VERSION_EXECUTION_PROFILES["V10.2.1"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.0"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.0"]["capabilities"]),
    "profile_description": "V10.2.1 with the Blarglike startup action-starvation correction",
}
_VERSION_EXECUTION_PROFILES["V10.2.2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.1"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.1"]["capabilities"]),
    "profile_description": "V10.2.2 with discrete fallback, objective reward, tactical and trace corrections",
}
_VERSION_EXECUTION_PROFILES["V10.2.3"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.2"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.2"]["capabilities"]),
    "profile_description": "V10.2.3 grounds direct tactical actions in the current CPU candidate set",
}
_VERSION_EXECUTION_PROFILES["V10.2.4"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.3"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.3"]["capabilities"]),
    "profile_description": "V10.2.4 preserves official-frame OCR provenance when CPU visual features are pending",
}
_VERSION_EXECUTION_PROFILES["V10.2.5"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.4"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.4"]["capabilities"]),
    "profile_description": "V10.2.5 allows bounded latency for official-frame OCR while preserving freshness checks",
}
_VERSION_EXECUTION_PROFILES["V10.2.6"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.5"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.5"]["capabilities"]),
    "profile_description": "V10.2.6 recognizes lower-screen lifecycle banners and their explicit recovery controls",
}
_VERSION_EXECUTION_PROFILES["V10.2.7"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.6"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.6"]["capabilities"]),
    "profile_description": "V10.2.7 preserves full bounded gameplay instructions in tactical requests",
}
_VERSION_EXECUTION_PROFILES["V10.2.8"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.7"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.7"]["capabilities"]),
    "profile_description": "V10.2.8 includes recent confirmed physical actions in tactical context when effects are unavailable",
}
_VERSION_EXECUTION_PROFILES["V10.2.9"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.8"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.8"]["capabilities"]),
    "profile_description": "V10.2.9 separates public goals from complete control instructions in tactical requests",
}
_VERSION_EXECUTION_PROFILES["V10.2.10"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.9"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.9"]["capabilities"]),
    "profile_description": "V10.2.10 propagates separated goal and control text through tactical worker submission",
}
_VERSION_EXECUTION_PROFILES["V10.2.11"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.10"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.10"]["capabilities"]),
    "profile_description": "V10.2.11 registers typed objective indicators during initial understanding and prevents known non-player tracks from becoming the spatial player",
}
_VERSION_EXECUTION_PROFILES["V10.2.12"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.11"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.11"]["capabilities"]),
    "profile_description": "V10.2.12 keeps typed initial objective indicators while using a compact response schema to bound initialization latency",
}
_VERSION_EXECUTION_PROFILES["V10.2.13"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.12"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.12"]["capabilities"]),
    "profile_description": "V10.2.13 recognizes generic collision feedback in OCR so causal movement actions can be suppressed after confirmed wall or obstacle impacts",
}
_VERSION_EXECUTION_PROFILES["V10.2.14"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.13"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.13"]["capabilities"]),
    "profile_description": "V10.2.14 deduplicates persistent OCR rejection cues and attributes uncertain-timestamp cues by ordered game time when recent dispatches agree on the action identity",
}
_VERSION_EXECUTION_PROFILES["V10.2.15"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.14"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.14"]["capabilities"]),
    "profile_description": "V10.2.15 records identity-consensus rejection attribution and causal dispatch references in penalty and selection telemetry",
}
_VERSION_EXECUTION_PROFILES["V10.2.16"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.15"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.15"]["capabilities"]),
    "profile_description": "V10.2.16 preserves official physical dispatch IDs through OCR rejection attribution and action-selection telemetry",
}
_VERSION_EXECUTION_PROFILES["V10.2.17"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.16"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.16"]["capabilities"]),
    "profile_description": "V10.2.17 fixes numeric objective OCR TSV output so objective progress measurements can feed reward attribution and CPU learning",
}
_VERSION_EXECUTION_PROFILES["V10.2.18"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.17"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.17"]["capabilities"]),
    "profile_description": "V10.2.18 prioritizes initial objective understanding before optional strategic reasoning and records objective-stage latency",
}
_VERSION_EXECUTION_PROFILES["V10.2.19"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.18"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.18"]["capabilities"]),
    "profile_description": "V10.2.19 combines validated visual player identity with input-motion evidence and preserves identity across supported track changes",
}
_VERSION_EXECUTION_PROFILES["V10.2.20"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.19"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.19"]["capabilities"]),
    "profile_description": "V10.2.20 adds objective-directed tactical behaviour contracts and carries intent, target and expected-effect evidence through CPU selection and physical dispatch",
}
_VERSION_EXECUTION_PROFILES["V10.2.21"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.20"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.20"]["capabilities"]),
    "profile_description": "V10.2.21 records objective measurement baselines, unchanged values, confirmation resets and reward-learning status; ABTI no longer treats absent progress evidence as failed learning",
}
_VERSION_EXECUTION_PROFILES["V10.2.22"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.21"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.21"]["capabilities"]),
    "profile_description": "V10.2.22 improves G1-G6 ABTI attribution, corrects behaviour/action reporting and objective-learning effectiveness, and compacts repeated trace evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.23"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.22"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.22"]["capabilities"]),
    "profile_description": "V10.2.23 distinguishes action-trial termination from observed gameplay outcomes in G3 reports",
}
_VERSION_EXECUTION_PROFILES["V10.2.24"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.23"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.23"]["capabilities"]),
    "tactical_response_mode": "numeric",
    "tactical_max_output_tokens": 16,
    "profile_description": "V10.2.24 uses the bounded candidate-alias tactical contract to reduce structured-response truncation",
}
_VERSION_EXECUTION_PROFILES["V10.2.25"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.24"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.24"]["capabilities"]),
    "profile_description": "V10.2.25 rejects non-discriminative visual-template thresholds and preserves first-seen event evidence for confidence-gated, physically attributed objective rewards",
}
_VERSION_EXECUTION_PROFILES["V10.2.26"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.25"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.25"]["capabilities"]),
    "profile_description": "V10.2.26 lets repeated fresh preferred tactical recommendations interrupt a different active CPU trial, while retaining lifecycle ownership and advisory thresholds",
}
_VERSION_EXECUTION_PROFILES["V10.2.27"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.26"],
    "capabilities": dict(_VERSION_EXECUTION_PROFILES["V10.2.26"]["capabilities"]),
    "profile_description": "V10.2.27 preserves provisional object appearance across spatial track reassociation, reports fresh grounded player positions, and prioritizes terminal-banner OCR before full-frame scans",
}
_VERSION_EXECUTION_PROFILES["V10.2.28"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.27"],
    "profile_description": "V10.2.28 initializes the primary and current objective with a compact evidence-grounded request and low per-request reasoning effort; subsequent strategic requests retain medium effort",
    "objective_initialization_reasoning_effort": "low",
}
_VERSION_EXECUTION_PROFILES["V10.2.29"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.28"],
    "profile_description": "V10.2.29 forwards the compact low-effort objective initialization profile through the official GGA adapter while preserving medium effort for subsequent strategic requests",
}
_VERSION_EXECUTION_PROFILES["V10.2.30"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.29"],
    "profile_description": "V10.2.30 safely reacquires source-grounded player templates outside stale seed regions using unique appearance matches and records identity evidence for ABTI",
}
_VERSION_EXECUTION_PROFILES["V10.2.31"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.30"],
    "profile_description": "V10.2.31 bounds full-frame player-template reacquisition by downsampling to 640 pixels and a single scale, preserving viewport coordinates and conservative match validation",
}
_VERSION_EXECUTION_PROFILES["V10.2.32"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.31"],
    "profile_description": "V10.2.32 schedules behavior development from current gameplay opportunities, instantiates the six reusable behaviors from validated tracks/mechanics/navigation, preserves productive behavior selection, and traces the behavior lifecycle",
}
_VERSION_EXECUTION_PROFILES["V10.2.33"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.32"],
    "profile_description": "V10.2.33 retries missing player discovery despite accepted non-player detectors and completes reusable behavior target, obstacle, arbitration, dispatch and ABTI lifecycle handling",
}
_VERSION_EXECUTION_PROFILES["V10.2.34"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.33"],
    "profile_description": "V10.2.34 keeps validated player-template perception available in uncertain lifecycle states within the same scene, allowing active-state confirmation and behavior prerequisites without granting gameplay input ownership",
}
_VERSION_EXECUTION_PROFILES["V10.2.35"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.34"],
    "profile_description": "V10.2.35 converts simultaneous behavior key actions into the official GGA sequence protocol so selected closed-loop behavior steps are physically dispatched",
}
_VERSION_EXECUTION_PROFILES["V10.2.36"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.35"],
    "profile_description": "V10.2.36 fixes behavior-selection trace construction to use the declared ControllerProposal decision note, preventing valid behavior decisions from failing before official input dispatch",
}
_VERSION_EXECUTION_PROFILES["V10.2.37"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.36"],
    "profile_description": "V10.2.37 reassesses an unproductive primitive after its minimum observation window when a fresh, untried reusable behavior becomes applicable, allowing objective-directed behavior trials without interrupting confirmed productive actions",
}
_VERSION_EXECUTION_PROFILES["V10.2.38"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.37"],
    "profile_description": "V10.2.38 advances lifecycle-entry objectives after verified gameplay begins, refreshes objective-scoped guidance and behaviors, and safely attributes rewards to repeated actions from one stable behavior candidate",
}
_VERSION_EXECUTION_PROFILES["V10.2.39"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.38"],
    "profile_description": "V10.2.39 also advances lifecycle-entry objectives when the initial objective model arrives after active gameplay has already been confirmed",
}
_VERSION_EXECUTION_PROFILES["V10.2.40"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.39"],
    "profile_description": "V10.2.40 includes screenshot-grounded progress indicators in fast objective initialization and reserves per-frame visual detector service for the player template",
}
_VERSION_EXECUTION_PROFILES["V10.2.41"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.40"],
    "profile_description": "V10.2.41 preserves validated progress indicators returned by entity discovery and retains lifecycle recovery macro ownership through execution and terminal verification",
}
_VERSION_EXECUTION_PROFILES["V10.2.42"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.41"],
    "profile_description": "V10.2.42 prioritizes bounded fresh player-template work, preserves fresh coaching goals across objective-model adaptation, advances lifecycle objectives phrased as input instructions, and requires causal action semantics for compact objective indicators",
}
_VERSION_EXECUTION_PROFILES["V10.2.43"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.42"],
    "profile_description": "V10.2.43 allows OCR-independent regional objective measurement after confirmed active-state evidence, matches generic movement indicator semantics to directional dispatches, and preserves player identity across motion-verified track reassociation",
}
_VERSION_EXECUTION_PROFILES["V10.2.44"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.43"],
    "profile_description": "V10.2.44 additionally recognizes the discovered arrow_key_step action semantic for causal attribution to confirmed directional input dispatches",
}
_VERSION_EXECUTION_PROFILES["V10.2.45"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.44"],
    "profile_description": "V10.2.45 reports a player as currently localized only when identity evidence refers to a present fresh track or an explicit bounded occlusion prediction",
}
_VERSION_EXECUTION_PROFILES["V10.2.46"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.45"],
    "profile_description": "V10.2.46 additionally attributes repeated confirmed same-candidate same-action trials across refined context keys to the latest applicable learning context, retaining ambiguity safeguards",
}
_VERSION_EXECUTION_PROFILES["V10.2.47"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.46"],
    "profile_description": "V10.2.47 retains the V10.2.45 fresh-track localization and V10.2.46 objective reward attribution corrections, steers follow-target with one cardinal input for discrete controls, and aligns the minimal coaching situation parser limit with its 50-word response contract",
}
_VERSION_EXECUTION_PROFILES["V10.2.48"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.47"],
    "profile_description": "V10.2.48 also applies one-cardinal-input steering to intercept-target, follow-path, and maintain-position behaviors when their documented controls are discrete",
}
_VERSION_EXECUTION_PROFILES["V10.2.49"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.48"],
    "profile_description": "V10.2.49 recognizes title prompts such as 'Press Any Key to Begin!' as lifecycle-entry objectives, so an initial objective response arriving after verified active play advances immediately to the current gameplay objective",
}
_VERSION_EXECUTION_PROFILES["V10.2.50"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.49"],
    "profile_description": "V10.2.50 maps compact objective-discovery attribution metadata into the runtime indicator extraction contract, allowing discovered progress indicators to register and be measured",
}
_VERSION_EXECUTION_PROFILES["V10.2.51"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.50"],
    "profile_description": "V10.2.51 additionally matches discovered canonical action-kind constraints such as press_key:ArrowDown to the exact physical action, enabling causal objective reward attribution without broadening action eligibility",
}
_VERSION_EXECUTION_PROFILES["V10.2.52"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.51"],
    "profile_description": "V10.2.52 recovers structured tactical action responses that omit behavior text by deriving a bounded label from the returned action, while preserving strict validation for other response kinds",
}
_VERSION_EXECUTION_PROFILES["V10.2.53"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.52"],
    "profile_description": "V10.2.53 adapts compact progress-indicator attribution metadata to the strict runtime schema and matches canonical action kinds to exact physical actions for conservative objective reward attribution",
}
_VERSION_EXECUTION_PROFILES["V10.2.54"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.53"],
    "profile_description": "V10.2.54 retains player templates whose normalized search region is smaller than the source crop by a few pixels, expanding only within a bounded pixel margin and area ratio",
}
_VERSION_EXECUTION_PROFILES["V10.2.55"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.54"],
    "profile_description": "V10.2.55 preserves the V10.2.54 gameplay profile and fixes ABTI classification of namespaced finding IDs, using portable escaped artifact paths so saved investigations can complete",
}
_VERSION_EXECUTION_PROFILES["V10.2.56"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.55"],
    "profile_description": "V10.2.56 retains a recent confirmed spatial player identity against weaker provisional candidates, records final tactical influence after current arbitration, and accepts namespaced ABTI finding IDs and path:function investigation references",
}
_VERSION_EXECUTION_PROFILES["V10.2.57"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.56"],
    "profile_description": "V10.2.57 preserves the V10.2.56 gameplay configuration and reports measured player-position coverage across spatial observations and active-gameplay observations, so a single recent position cannot imply sustained localization",
}
_VERSION_EXECUTION_PROFILES["V10.2.58"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.57"],
    "capabilities": {key: value for key, value in
        _VERSION_EXECUTION_PROFILES["V10.2.57"]["capabilities"].items()
        if key not in {"controller_replay_validation", "controller_effectiveness_monitoring"}},
    "profile_description": "V10.2.58 removes executable Python controller generation and Docker execution; strategic behavior plans use validated native reusable behaviors",
}
_VERSION_EXECUTION_PROFILES["V10.2.59"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.58"],
    "profile_description": "V10.2.59 routes detected gameplay failures into evidence-linked corrective adaptations and persists bounded per-game learned knowledge for fresh-observation revalidation across episodes",
}
_VERSION_EXECUTION_PROFILES["V10.2.60"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.59"],
    "profile_description": "V10.2.60 adds priority and resumable sequential native behavior plans with fresh tracked spatial predicates and completion/failure-driven CPU candidate selection",
}
_VERSION_EXECUTION_PROFILES["V10.2.61-lumine2"] = {
    "agent": "lumine2", "runs": 1, "artifact_profile": "lean",
    "strict_protocol": True,
    "capabilities": {name: False for name in CAPABILITY_FIELDS},
    "profile_description": "Opt-in standalone Lumine 2 gameplay profile with the original GGA adapter protocol",
}
_VERSION_EXECUTION_PROFILES["V10.2.62-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.61-lumine2"],
    "profile_description": "Standalone Lumine 2 profile with episode-stable official prompts, official image preprocessing, server-owned reasoning history and reference-compatible action parsing",
}
_VERSION_EXECUTION_PROFILES["V10.2.63-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.62-lumine2"],
    "profile_description": "Lumine result aggregation uses persisted agent call and latency metrics when standard model trace events are absent, and reports unavailable token usage as N/A",
}
_VERSION_EXECUTION_PROFILES["V10.2.64-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.63-lumine2"],
    "duration_s_per_game": 60.0,
    "profile_description": "Standalone Lumine 2 hardens server readiness, official input semantics, asynchronous inference accounting, and ABTI evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.65-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.64-lumine2"],
    "profile_description": "Lumine consumes the official current JPEG directly, requests image-only observations, and persists trace screenshots asynchronously",
}
_VERSION_EXECUTION_PROFILES["V10.2.66-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.65-lumine2"],
    "profile_description": "Lumine loads game-specific English prompts using the official game plus mode template composition",
}
_VERSION_EXECUTION_PROFILES["V10.2.67-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.66-lumine2"],
    "profile_description": "Lumine game-specific English prompts with ABTI correctly omitting an unset objective override",
}
_VERSION_EXECUTION_PROFILES["V10.2.68-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.67-lumine2"],
    "profile_description": "Lumine composes stable episode prompts from public metadata for known and unseen games",
}
_VERSION_EXECUTION_PROFILES["V10.2.70-lumine2-cpu"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.68-lumine2"],
    "agent": "lumine2-cpu", "duration_s_per_game": 60.0,
    "profile_description": "Lumine2 gameplay with exclusive generic CPU lifecycle, visual monitoring, and recovery assistance",
}
_VERSION_EXECUTION_PROFILES["V10.2.72-lumine2-cpu"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.70-lumine2-cpu"],
    "profile_description": "CPU-assisted Lumine safely records lifecycle transition strings during visual monitoring",
}
_VERSION_EXECUTION_PROFILES["V10.2.71-lumine2"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.68-lumine2"],
    "profile_description": "Lumine dynamic prompts map resized-image mouse deltas, visible click controls, and title-screen initialization",
}
_VERSION_EXECUTION_PROFILES["V10.2.73-lumine2-force15"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.71-lumine2"],
    "profile_description": "Standalone Lumine2 with the matched server configuration at 15 forced thinking steps",
}
_VERSION_EXECUTION_PROFILES["V10.2.74-lumine2-cpu-force15"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.72-lumine2-cpu"],
    "profile_description": "CPU-assisted Lumine2 with the matched server configuration at 15 forced thinking steps",
}
_VERSION_EXECUTION_PROFILES["V10.2.75-lumine2-cpu-arbitration"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.74-lumine2-cpu-force15"],
    "profile_description": "CPU action candidates arbitrate lifecycle, recovery, ineffective, and unavailable Lumine actions while Lumine remains preferred during normal gameplay",
}
_VERSION_EXECUTION_PROFILES["V10.2.76-lumine2-cpu-verified-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.75-lumine2-cpu-arbitration"],
    "profile_description": "CPU recovery requires observed failure of a dispatched non-wait Lumine action and a current visually grounded action supported by public mechanics; stagnation alone retains Lumine ownership",
}
_VERSION_EXECUTION_PROFILES["V10.2.77-lumine2-execution-history"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.73-lumine2-force15"],
    "profile_description": "Lumine2 receives screenshot-indexed confirmed action feedback across Lumine and CPU-owned turns",
}
_VERSION_EXECUTION_PROFILES["V10.2.77-lumine2-cpu-execution-history"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.76-lumine2-cpu-verified-recovery"],
    "profile_description": "CPU-assisted Lumine2 receives screenshot-indexed confirmed action feedback across controller handoffs",
}
_VERSION_EXECUTION_PROFILES["V10.2.78-lumine2-cpu-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.77-lumine2-cpu-execution-history"],
    "profile_description": "CPU recovery recognizes semantically repeated ineffective input and prolonged inactivity, using only current visually grounded alternatives; productive gameplay and intentional waiting preserve Lumine ownership",
}
_VERSION_EXECUTION_PROFILES["V10.2.79-lumine2-history-sync"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.77-lumine2-execution-history"],
    "profile_description": "Lumine2 execution history uses server-confirmed observation indices, action-only corrections for known screenshots, and screenshots for unseen intermediate observations",
}
_VERSION_EXECUTION_PROFILES["V10.2.79-lumine2-cpu-history-sync"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.78-lumine2-cpu-recovery"],
    "profile_description": "CPU-assisted Lumine2 uses server-confirmed indexed execution history and grounded, fresh recovery candidates with semantic failure matching and consistent cooldowns",
}
_VERSION_EXECUTION_PROFILES["V10.2.80-lumine2-history-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.79-lumine2-history-sync"],
    "profile_description": "Standalone Lumine2 delays latest-action feedback for one successful indexed turn, then reconciles it as an older screenshot/action pair to avoid expired decode checkpoints",
}
_VERSION_EXECUTION_PROFILES["V10.2.80-lumine2-cpu-history-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.79-lumine2-cpu-history-sync"],
    "profile_description": "CPU-assisted Lumine2 delays latest-action feedback for one successful indexed turn, then reconciles it as an older screenshot/action pair to avoid expired decode checkpoints",
}
_VERSION_EXECUTION_PROFILES["V10.2.81-lumine2-cpu-grounded-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.80-lumine2-cpu-history-recovery"],
    "profile_description": "CPU-assisted Lumine2 recovery validates action-associated waiting and attributed progress, selects the highest-ranked grounded candidate, validates tracked and untracked mouse targets, retains recovery through unresolved failure, and preserves per-slice mouse direction signatures",
}
_VERSION_EXECUTION_PROFILES["V10.2.82-lumine2-lifecycle-ownership"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.80-lumine2-history-recovery"],
    "profile_description": "Standalone Lumine2 is gated behind CPU lifecycle ownership until positive active-game confirmation; generic Play recognition accepts visible controls instructions and grounded OCR target regions",
}
_VERSION_EXECUTION_PROFILES["V10.2.82-lumine2-cpu-lifecycle-ownership"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.81-lumine2-cpu-grounded-recovery"],
    "profile_description": "CPU lifecycle ownership persists through startup, uncertain states, overlays and terminal recovery; lifecycle dispatch is physically verified before Lumine2 receives active gameplay",
}
_VERSION_EXECUTION_PROFILES["V10.2.83-lumine2-lifecycle-candidate-fix"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.82-lumine2-lifecycle-ownership"],
    "profile_description": "Standalone Lumine2 lifecycle ownership with immutable-safe construction of grounded CPU candidates",
}
_VERSION_EXECUTION_PROFILES["V10.2.83-lumine2-cpu-lifecycle-candidate-fix"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.82-lumine2-cpu-lifecycle-ownership"],
    "profile_description": "CPU-assisted Lumine2 lifecycle ownership with immutable-safe construction of grounded CPU candidates",
}
_VERSION_EXECUTION_PROFILES["V10.2.84-lumine2-gameplay-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.83-lumine2-lifecycle-candidate-fix"],
    "profile_description": "Standalone Lumine2 CPU recovery ranks a native continuous-fire action only against a current visually tracked moving target when public controls explicitly describe mouse aiming and firing",
}
_VERSION_EXECUTION_PROFILES["V10.2.84-lumine2-cpu-gameplay-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.83-lumine2-cpu-lifecycle-candidate-fix"],
    "profile_description": "CPU-assisted Lumine2 recovery ranks a native continuous-fire action only against a current visually tracked moving target when public controls explicitly describe mouse aiming and firing",
}
_VERSION_EXECUTION_PROFILES["V10.2.85-lumine2-async-cpu-execution"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.84-lumine2-gameplay-recovery"],
    "profile_description": "CPU selects a grounded native action on every active observation while serialized Lumine2 inference runs asynchronously as an additional fresh action proposal source; delayed Lumine slices are revalidated against current controls and visual targets, and actual dispatched inputs remain cumulatively acknowledged",
}
_VERSION_EXECUTION_PROFILES["V10.2.85-lumine2-cpu-async-execution"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.84-lumine2-cpu-gameplay-recovery"],
    "profile_description": "CPU selects a grounded native action on every active observation while serialized Lumine2 inference runs asynchronously as an additional fresh action proposal source; delayed Lumine slices are revalidated against current controls and visual targets, and actual dispatched inputs remain cumulatively acknowledged",
}
_VERSION_EXECUTION_PROFILES["V10.2.86-lumine2-cpu-first-selection"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.85-lumine2-async-cpu-execution"],
    "profile_description": "Continuous CPU selection ranks grounded asynchronous Lumine proposals against CPU candidates, preserves candidates with attributed positive effects, and records terminal inference, selected action, lifecycle owner and physical execution evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.86-lumine2-cpu-cpu-first-selection"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.85-lumine2-cpu-async-execution"],
    "profile_description": "Continuous CPU selection ranks grounded asynchronous Lumine proposals against CPU candidates, preserves candidates with attributed positive effects, and records terminal inference, selected action, lifecycle owner and physical execution evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.87-lumine2-shared-candidate-pool"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.86-lumine2-cpu-first-selection"],
    "profile_description": "CPU and Lumine native proposals share the CPU exploration scorer; proposals retain freshness-scoped reconsideration, and executed Lumine actions receive the same verified effect learning and trace attribution as CPU actions",
}
_VERSION_EXECUTION_PROFILES["V10.2.87-lumine2-cpu-shared-candidate-pool"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.86-lumine2-cpu-cpu-first-selection"],
    "profile_description": "CPU and Lumine native proposals share the CPU exploration scorer; proposals retain freshness-scoped reconsideration, and executed Lumine actions receive the same verified effect learning and trace attribution as CPU actions",
}
_VERSION_EXECUTION_PROFILES["V10.2.88-lumine2-shared-candidate-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.87-lumine2-shared-candidate-pool"],
    "profile_description": "Lumine proposals preserve native action slices and share CPU exploration scoring and verified effect evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.88-lumine2-cpu-spatial-feedback"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.87-lumine2-cpu-shared-candidate-pool"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V10.2.87-lumine2-cpu-shared-candidate-pool"]["capabilities"],
        "spatial_world_model": True, "robust_spatial_correlation": True,
        "autonomous_object_discovery": True},
    "profile_description": "Continuous CPU selection and asynchronous Lumine proposals share an input-correlated spatial world model; verified movement displacement and blockage outcomes update candidate preferences",
}
_VERSION_EXECUTION_PROFILES["V10.2.89-lumine2-proposal-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.88-lumine2-shared-candidate-corrections"],
    "profile_description": "Fresh Lumine proposals are revalidated against current visual and spatial evidence; native action slices preserve ordered control intent and share semantic effectiveness evidence with CPU candidates",
}
_VERSION_EXECUTION_PROFILES["V10.2.89-lumine2-cpu-proposal-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.88-lumine2-cpu-spatial-feedback"],
    "profile_description": "Continuous CPU selection and asynchronous Lumine inference use fresh grounded proposals, shared eligibility fallback, semantic action evidence, and per-candidate arbitration traces",
}
_VERSION_EXECUTION_PROFILES["V10.2.90-lumine2-cpu-rare-hue-proposals"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.89-lumine2-cpu-proposal-corrections"],
    "profile_description": "CPU spatial tracking supplements palette components with bounded frame-relative HSV rarity proposals so compact, antialiased entities remain available to shared movement-effect correlation",
}
_VERSION_EXECUTION_PROFILES["V10.2.91-lumine2-cpu-closed-loop-feedback"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.90-lumine2-cpu-rare-hue-proposals"],
    "profile_description": "Spatial tracking retains compact hue-distinctive entities; family-level arrow instructions ground all allowed directions, and viewport-scaled displacement filtering prevents pixel jitter from rewarding blocked movement timing",
}
_VERSION_EXECUTION_PROFILES["V10.2.92-lumine2-cpu-preserved-action-coverage"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.91-lumine2-cpu-closed-loop-feedback"],
    "profile_description": "The CPU candidate selected by assessment is preserved through grounding and physical dispatch, retaining primitive coverage order and trial identity for shared effect learning",
}
_VERSION_EXECUTION_PROFILES["V10.2.93-lumine2-cpu-restartable-attempt-lifecycle"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.92-lumine2-cpu-preserved-action-coverage"],
    "profile_description": "The shared CPU/Lumine controller preserves selector coverage and classifies explicit restart prompts as recoverable failed attempts so lifecycle control can restart play",
}
_VERSION_EXECUTION_PROFILES["V10.2.94-lumine2-cpu-restartable-attempt-lifecycle"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.93-lumine2-cpu-restartable-attempt-lifecycle"],
    "profile_description": "Explicit keyboard restart prompts outrank generic success text and invoke the existing permitted-key recovery path; selector coverage, physical trial identity, spatial state and movement feedback remain enabled",
}
_VERSION_EXECUTION_PROFILES["V10.2.95-lumine2-cpu-quoted-restart-prompts"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.94-lumine2-cpu-restartable-attempt-lifecycle"],
    "profile_description": "Restart OCR accepts nested straight and typographic quotes around permitted keys, retaining the recoverable-attempt lifecycle path",
}
_VERSION_EXECUTION_PROFILES["V10.2.96-lumine2-cpu-canonical-action-metrics"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.95-lumine2-cpu-quoted-restart-prompts"],
    "profile_description": "Official benchmark actions count completed high-level executions once, using successful runner steps only when execution trace records are unavailable",
}
_VERSION_EXECUTION_PROFILES["V10.2.97-lumine2-cpu-busy-reset-recovery"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.96-lumine2-cpu-canonical-action-metrics"],
    "profile_description": "Lumine reset waits and retries on SASH HTTP 409 while inference is busy; benchmark action metrics count canonical high-level completions once",
}
_VERSION_EXECUTION_PROFILES["V10.2.98-lumine2-cpu-kaggle-smoke-startup"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.97-lumine2-cpu-busy-reset-recovery"],
    "profile_description": "The Kaggle CPU lifecycle smoke scene exposes an explicit public W-to-start cue so the lifecycle owner can physically begin before active-game Lumine inference is scheduled",
}
_VERSION_EXECUTION_PROFILES["V10.2.99-lumine2-cpu-frontier-navigation"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.98-lumine2-cpu-kaggle-smoke-startup"],
    "profile_description": "When no validated semantic target is visible, the shared spatial model routes only through confirmed traversable cells and proposes one adjacent unknown frontier step",
}
_VERSION_EXECUTION_PROFILES["V10.2.100-lumine2-cpu-frontier-arbitration"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.99-lumine2-cpu-frontier-navigation"],
    "profile_description": "Refresh current visual and spatial candidates before CPU selection, and trace whether frontier route direction matches the selected action",
}
_VERSION_EXECUTION_PROFILES["V10.2.101-lumine2-cpu-persistent-frontier-routing"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.100-lumine2-cpu-frontier-arbitration"],
    "profile_description": "Keep fresh eligible frontier route first steps in control across physical trials while shared action-effect rejection can still disqualify unproductive directions",
}
_VERSION_EXECUTION_PROFILES["V10.2.102-lumine2-cpu-success-banner-precedence"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.101-lumine2-cpu-persistent-frontier-routing"],
    "profile_description": "Classify explicit success banners before restart instructions so recoverable success screens retain their correct lifecycle state",
}
_VERSION_EXECUTION_PROFILES["V10.2.103-lumine2-cpu-clear-visual-association"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.102-lumine2-cpu-success-banner-precedence"],
    "profile_description": "Keep mutually clear nearest visual tracks associated through locally ambiguous match graphs while withholding identity when costs remain tied",
}
_VERSION_EXECUTION_PROFILES["V10.2.104-lumine2-cpu-smart-quote-restart-dispatch"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.103-lumine2-cpu-clear-visual-association"],
    "profile_description": "Extract explicitly instructed lifecycle keys when OCR nests straight and typographic quotes around the key",
}
_VERSION_EXECUTION_PROFILES["V10.2.105-lumine2-cpu-spatial-arbitration-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.104-lumine2-cpu-smart-quote-restart-dispatch"],
    "profile_description": "Attribute movement feedback to completed physical intervals, preserve camera and grid-stable spatial memory, route across fresh reachable objectives and invalidate Lumine proposals across gameplay attempts",
}
_VERSION_EXECUTION_PROFILES["V10.2.106-lumine2-cpu-direct-fresh-proposals"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.105-lumine2-cpu-spatial-arbitration-corrections"],
    "profile_description": "Execute the newest fresh grounded Lumine proposal at the next CPU arbitration boundary while preserving lifecycle, control and visual-target validation",
}
_VERSION_EXECUTION_PROFILES["V10.2.93-gamescaling-cpu-proposals"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.92-lumine2-cpu-preserved-action-coverage"],
    "agent": "gamescaling", "duration_s_per_game": 60.0,
    "profile_description": "V8.1b continuous CPU execution and shared effectiveness scoring with asynchronous, history-grounded GameScaling vLLM proposals",
}
_VERSION_EXECUTION_PROFILES["V10.2.94-gamescaling-independent-cpu-adapter"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.93-gamescaling-cpu-proposals"],
    "profile_description": "GameScaling owns an independent CPU lifecycle and continuous candidate-selection loop, with asynchronous six-slice proposals ranked by the shared explorer",
}
_VERSION_EXECUTION_PROFILES["V10.2.95-gamescaling-history-grounding-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.94-gamescaling-independent-cpu-adapter"],
    "profile_description": "GameScaling proposal freshness, lifecycle invalidation, shared candidate eligibility, mouse grounding, windowed actual-action history and episode-safe inference are corrected",
}
_VERSION_EXECUTION_PROFILES["V10.2.96-gamescaling-direct-fresh-proposals"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.95-gamescaling-history-grounding-corrections"],
    "profile_description": "Execute the newest fresh grounded GameScaling proposal at the next CPU arbitration boundary while preserving lifecycle, control and visual-target validation",
}
_VERSION_EXECUTION_PROFILES["V10.2.107-gamescaling-continuous-inference"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.96-gamescaling-direct-fresh-proposals"],
    "profile_description": "Run serialized asynchronous GameScaling inference across uncertain and non-active lifecycle states, and report actual HTTP request calls",
}
_VERSION_EXECUTION_PROFILES["V10.2.108-gamescaling-shared-spatial-feedback"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.107-gamescaling-continuous-inference"],
    "profile_description": "Feed screenshot-tracked, input-correlated spatial state and navigation suggestions into the shared CPU and model candidate pool for GameScaling",
}
_VERSION_EXECUTION_PROFILES["V10.2.109-gcastarter-gamescaling"] = {
    "agent": "gcastarter", "duration_s_per_game": 300.0, "runs": 1,
    "repeat_same_seed": True, "artifact_profile": "lean",
    "profile_description": "Notebook-derived generic visual explorer with asynchronous GameScaling vLLM action proposals",
}
_VERSION_EXECUTION_PROFILES["V10.2.110-gamescaling-inference-accounting"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.108-gamescaling-shared-spatial-feedback"],
    "profile_description": "Canonical per-request GameScaling accounting with correlated proposal arbitration and confirmed execution evidence",
}
_VERSION_EXECUTION_PROFILES["V10.2.111-closed-loop-resource-memory-foundation"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.110-gamescaling-inference-accounting"],
    "profile_description": "Consume fresh screenshot-grounded resource budgets in spatial routing and persist confirmed adaptive-explorer action effects for context-matched revalidation",
}
_VERSION_EXECUTION_PROFILES["V10.2.112-gcastarter-notebook-parity"] = {
    "agent": "gcastarter", "duration_s_per_game": 300.0, "runs": 1,
    "repeat_same_seed": True, "artifact_profile": "lean",
    "profile_description": "Notebook-faithful generic explorer and background planner with GameScaling vLLM inference, held-input persistence and four-second proposal freshness",
}
_VERSION_EXECUTION_PROFILES["V10.2.113-closed-loop-feedback"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.111-closed-loop-resource-memory-foundation"],
    "capabilities": {
        **_VERSION_EXECUTION_PROFILES["V10.2.111-closed-loop-resource-memory-foundation"]["capabilities"],
        "entity_discovery": True,
    },
    "profile_description": "Use verified route-step outcomes, observed directional resource costs, persistent route/action effects and fresh predicted collision risk in the shared GameScaling and Lumine2 candidate selector",
}
_VERSION_EXECUTION_PROFILES["V10.2.114-ordered-collision-path"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.113-closed-loop-feedback"],
    "profile_description": "Preserve ordered multi-step movement trajectories when scoring fresh predicted collision risk",
}
_VERSION_EXECUTION_PROFILES["V10.2.115-gcastarter-model-select"] = {
    "agent": "gcastarter", "duration_s_per_game": 300.0, "runs": 1,
    "repeat_same_seed": True, "artifact_profile": "lean",
    "profile_description": "Notebook-faithful GCA Starter with a selectable GameScaling or Qwen3.5-0.8B served multimodal model; both use the GameScaling six-slice response contract",
}
_VERSION_EXECUTION_PROFILES["V10.2.118-gcastarter-codex-app-server"] = {
    "agent": "gcastarter", "duration_s_per_game": 300.0, "runs": 1,
    "repeat_same_seed": True, "artifact_profile": "lean",
    "profile_description": "Notebook-faithful GCA Starter with persistent Codex app-server inference using GPT-6-Luna at medium reasoning effort",
}
_VERSION_EXECUTION_PROFILES["V1.0-GCA-Starter"] = {
    "agent": "gcastarter", "version_namespace": "gcastarter", "starter_version": "V1.0",
    "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
    "artifact_profile": "lean",
    "profile_description": "GCA Starter baseline before M01 reasoning memory; preserves the notebook explorer and selectable inference backends",
}
_VERSION_EXECUTION_PROFILES["V1.1-GCA-Starter"] = {
    "agent": "gcastarter", "version_namespace": "gcastarter", "starter_version": "V1.1",
    "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
    "artifact_profile": "lean",
    "profile_description": "GCA Starter M01 reasoning memory: reuse up to five valid prior model reasoning outputs, bounded to 512 UTF-8 bytes per episode as a conservative token upper bound",
}
_VERSION_EXECUTION_PROFILES["V1.1.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1-GCA-Starter"],
    "starter_version": "V1.1.1",
    "profile_description": "GCA Starter V1.1.1 records every model request round-trip, including failures, and reports aggregate P99 after the per-game scores",
}
_VERSION_EXECUTION_PROFILES["V1.1.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.1-GCA-Starter"],
    "starter_version": "V1.1.2",
    "profile_description": "GCA Starter V1.1.2 enforces reasoning memory with the model tokenizer, retains valid parsed reasoning without executable actions, and resets CPU suppression at episode activation",
}
_VERSION_EXECUTION_PROFILES["V1.1.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.2-GCA-Starter"],
    "starter_version": "V1.1.3",
    "profile_description": "GCA Starter V1.1.3 prints a timestamped game-start line immediately before each episode",
}
_VERSION_EXECUTION_PROFILES["V1.1.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.3-GCA-Starter"],
    "starter_version": "V1.1.4",
    "profile_description": "GCA Starter V1.1.4 reports per-call P99 from official runtime response traces and prints game starts on the official execution path",
}
_VERSION_EXECUTION_PROFILES["V1.1.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.4-GCA-Starter"],
    "starter_version": "V1.1.5",
    "profile_description": "GCA Starter V1.1.5 prints the official unweighted overall normalized score after per-game scores",
}
_VERSION_EXECUTION_PROFILES["V1.1.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.5-GCA-Starter"],
    "starter_version": "V1.1.6",
    "profile_description": "GCA Starter V1.1.6 uses compact HH:MM:SS game-start timestamps",
}
_VERSION_EXECUTION_PROFILES["V1.2.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.1.6-GCA-Starter"],
    "starter_version": "V1.2.0",
    "profile_description": "GCA Starter V1.2.0 adds an opt-in Agent57-inspired score-driven strategy controller; disabled by default",
}
_VERSION_EXECUTION_PROFILES["V1.2.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.0-GCA-Starter"],
    "starter_version": "V1.2.1",
    "profile_description": "GCA Starter V1.2.1 adds opt-in asynchronous raw inference prompt and answer dumps",
}
_VERSION_EXECUTION_PROFILES["V1.2.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.1-GCA-Starter"],
    "starter_version": "V1.2.2",
    "profile_description": "GCA Starter V1.2.2 adds a configurable per-game duration; default remains 300 seconds",
}
_VERSION_EXECUTION_PROFILES["V1.2.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.2-GCA-Starter"],
    "starter_version": "V1.2.3",
    "profile_description": "GCA Starter V1.2.3 restores opt-in asynchronous debug evidence, raw ABTI publishing, response P99 coverage, and Agent57 learning-loop traces while preserving V1.2.2 gameplay behavior",
}
_VERSION_EXECUTION_PROFILES["V1.2.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.3-GCA-Starter"],
    "starter_version": "V1.2.4",
    "profile_description": "GCA Starter V1.2.4 retains V1.2.3 gameplay behavior and publishes only summary Markdown to ABTI from debug runs",
}
_VERSION_EXECUTION_PROFILES["V1.2.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.4-GCA-Starter"],
    "starter_version": "V1.2.5",
    "profile_description": "GCA Starter V1.2.5 applies offline gameplay prompt D with Qwen's six-step JSON action schema and Agent57 score prompt B when enabled",
}
_VERSION_EXECUTION_PROFILES["V1.2.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.5-GCA-Starter"],
    "starter_version": "V1.2.6",
    "profile_description": "GCA Starter V1.2.6 adds selectable gameplay prompt profiles D, F and G, and Agent57 score-reading profiles B, D and E; defaults remain D and B",
}
_VERSION_EXECUTION_PROFILES["V1.2.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.6-GCA-Starter"],
    "starter_version": "V1.2.7",
    "profile_description": "GCA Starter V1.2.7 reports P95 successful model call-to-response-body latency; request failures are excluded and local response parsing is outside the measured interval",
}
_VERSION_EXECUTION_PROFILES["V1.2.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.7-GCA-Starter"],
    "starter_version": "V1.2.8",
    "profile_description": "GCA Starter V1.2.8 defaults to the Qwen3.5-0.8B model and checks the OpenAI-compatible model endpoint before starting gameplay, preventing silent CPU-only runs when inference is unavailable",
}
_VERSION_EXECUTION_PROFILES["V1.2.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.8-GCA-Starter"],
    "starter_version": "V1.2.9",
    "profile_description": "GCA Starter V1.2.9 adds an optional 60-second, two-game fast-evaluation CLI profile; standard runs remain four games at 300 seconds each",
}
_VERSION_EXECUTION_PROFILES["V1.2.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.9-GCA-Starter"],
    "starter_version": "V1.2.10",
    "profile_description": "GCA Starter V1.2.10 exposes Agent57 score prompt A alongside B, D and E; default remains B",
}
_VERSION_EXECUTION_PROFILES["V1.2.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.10-GCA-Starter"],
    "starter_version": "V1.2.11",
    "profile_description": "GCA Starter V1.2.11 supports all configured offline gameplay prompt variants A-G at runtime, including the single-action A protocol and C reasoning settings",
}
_VERSION_EXECUTION_PROFILES["V1.2.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.11-GCA-Starter"],
    "starter_version": "V1.2.12",
    "profile_description": "GCA Starter V1.2.12 gates explorer rewards on confirmed CPU actions, confirms successful native sequences for Agent57, and imports debug events into title-suffixed episode directories",
}
_VERSION_EXECUTION_PROFILES["V1.2.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.12-GCA-Starter"],
    "starter_version": "V1.2.13",
    "profile_description": "GCA Starter V1.2.13 changes the --fasteval default duration to 100 seconds per game; explicit duration overrides and standard benchmark duration are unchanged",
}
_VERSION_EXECUTION_PROFILES["V2.0.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.13-GCA-Starter"],
    "starter_version": "V2.0.0", "starter_architecture": "script_v2",
    "model": "gpt-6-luna", "reasoning_effort": "medium",
    "profile_description": "GCA Starter V2.0.0 uses CPU-selected gameplay scripts and asynchronous GPT-6-Luna strategic recommendations every 30 seconds",
}
_VERSION_EXECUTION_PROFILES["V2.0.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.0-GCA-Starter"],
    "starter_version": "V2.0.1",
    "profile_description": "GCA Starter V2.0.1 fixes strategic script response latency reporting",
}
_VERSION_EXECUTION_PROFILES["V2.0.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.1-GCA-Starter"],
    "starter_version": "V2.0.2",
    "profile_description": "GCA Starter V2.0.2 appends trace-backed and GPT-6-Luna visual post-mortem analysis to each evaluation",
}
_VERSION_EXECUTION_PROFILES["V2.0.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.2-GCA-Starter"],
    "starter_version": "V2.0.3",
    "profile_description": "GCA Starter V2.0.3 publishes evaluation results, sysout and post-mortem Markdown files to the ABTI mirror",
}
_VERSION_EXECUTION_PROFILES["V2.0.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.3-GCA-Starter"],
    "starter_version": "V2.0.4",
    "profile_description": "GCA Starter V2.0.4 detects sparse visual activity as lifecycle stagnation and probes lower-center start targets",
}
_VERSION_EXECUTION_PROFILES["V2.0.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.4-GCA-Starter"],
    "starter_version": "V2.0.5",
    "profile_description": "GCA Starter V2.0.5 centers the lower start probe on observed normalized y=0.625",
}
_VERSION_EXECUTION_PROFILES["V2.0.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.5-GCA-Starter"],
    "starter_version": "V2.0.6",
    "profile_description": "GCA Starter V2.0.6 prioritizes publicly documented lifecycle keys during stagnant-screen recovery",
}
_VERSION_EXECUTION_PROFILES["V2.0.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.6-GCA-Starter"],
    "starter_version": "V2.0.7",
    "profile_description": "GCA Starter V2.0.7 adds script consolidation after post-mortem analysis and clearer script/evidence summaries",
}
_VERSION_EXECUTION_PROFILES["V2.0.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.7-GCA-Starter"],
    "starter_version": "V2.0.8",
    "profile_description": "GCA Starter V2.0.8 adds opt-in Qwen3.8-27B strategic inference through the configured local OpenAI-compatible API",
}
_VERSION_EXECUTION_PROFILES["V2.0.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.8-GCA-Starter"],
    "starter_version": "V2.0.9",
    "profile_description": "GCA Starter V2.0.9 separates script-candidate assessments from retention decisions and emits definitions only for retained scripts, including an empty recommendation list",
}
_VERSION_EXECUTION_PROFILES["V2.0.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.9-GCA-Starter"],
    "starter_version": "V2.0.10",
    "profile_description": "GCA Starter V2.0.10 adds an opt-in strategy-focused V2 prompt variant while preserving the existing prompt as default",
}
_VERSION_EXECUTION_PROFILES["V2.0.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.10-GCA-Starter"],
    "starter_version": "V2.0.11",
    "profile_description": "GCA Starter V2.0.11 recognizes its initial title screen, isolates lifecycle scripts, and verifies restart recovery",
}
_VERSION_EXECUTION_PROFILES["V2.0.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.11-GCA-Starter"],
    "starter_version": "V2.0.12",
    "profile_description": "GCA Starter V2.0.12 correlates lifecycle transitions with dispatched scripts across official GGA skip continuations",
}
_VERSION_EXECUTION_PROFILES["V2.0.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.12-GCA-Starter"],
    "starter_version": "V2.0.13",
    "profile_description": "GCA Starter V2.0.13 confirms action-correlated title transitions after repeated stable non-title observations",
}
_VERSION_EXECUTION_PROFILES["V2.0.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.13-GCA-Starter"],
    "starter_version": "V2.0.14",
    "profile_description": "GCA Starter V2.0.14 maps lifecycle arbitration evidence into ABTI capability health",
}
_VERSION_EXECUTION_PROFILES["V2.0.15-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.14-GCA-Starter"],
    "starter_version": "V2.0.15",
    "profile_description": "GCA Starter V2.0.15 adds the Strata-hosted Qwen4 strategic model option",
}
_VERSION_EXECUTION_PROFILES["V2.0.16-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.15-GCA-Starter"],
    "starter_version": "V2.0.16",
    "profile_description": "GCA Starter V2.0.16 preserves strategic recommendations during bounded lifecycle recovery and supports strategic lifecycle scripts",
}
_VERSION_EXECUTION_PROFILES["V2.0.17-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.16-GCA-Starter"],
    "starter_version": "V2.0.17",
    "profile_description": "GCA Starter V2.0.17 requests strategic guidance every 10 seconds using the latest 10 once-per-second screenshots and 10-second execution history",
}
_VERSION_EXECUTION_PROFILES["V2.0.18-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.17-GCA-Starter"],
    "starter_version": "V2.0.18",
    "profile_description": "GCA Starter V2.0.18 omits post-mortem and script-consolidation status lines from stdout and sysout",
}
_VERSION_EXECUTION_PROFILES["V2.0.19-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.18-GCA-Starter"],
    "starter_version": "V2.0.19",
    "profile_description": "GCA Starter V2.0.19 uses compact version-timestamp-agent run folder names",
}
_VERSION_EXECUTION_PROFILES["V2.0.20-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.19-GCA-Starter"],
    "starter_version": "V2.0.20",
    "profile_description": "GCA Starter V2.0.20 loads standard and lifecycle scripts from the authoritative JSON library and prioritizes the last successful restart script",
}
_VERSION_EXECUTION_PROFILES["V2.0.21-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.20-GCA-Starter"],
    "starter_version": "V2.0.21",
    "profile_description": "GCA Starter V2.0.21 adds --fasteval5 for five fast-eval repetitions and per-game average score reporting",
}
_VERSION_EXECUTION_PROFILES["V2.0.22-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.21-GCA-Starter"],
    "starter_version": "V2.0.22",
    "profile_description": "GCA Starter V2.0.22 retries lifecycle recovery after a bounded cooldown when the title screen remains visible",
}
_VERSION_EXECUTION_PROFILES["V2.0.23-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.22-GCA-Starter"],
    "starter_version": "V2.0.23",
    "profile_description": "GCA Starter V2.0.23 reports the mean of repeated official-run aggregates",
}
_VERSION_EXECUTION_PROFILES["V2.0.24-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.23-GCA-Starter"],
    "starter_version": "V2.0.24",
    "profile_description": "GCA Starter V2.0.24 updates the --qwen4 model ID to qwen4-35b-a3b-compact",
}
_VERSION_EXECUTION_PROFILES["V2.0.25-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.24-GCA-Starter"],
    "starter_version": "V2.0.25",
    "profile_description": "GCA Starter V2.0.25 reports P50 median and P95 strategic model response latency",
}
_VERSION_EXECUTION_PROFILES["V2.0.26-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.25-GCA-Starter"],
    "starter_version": "V2.0.26",
    "profile_description": "GCA Starter V2.0.26 adds concise step-derived script descriptions to the runtime library and strategic catalogue",
}
_VERSION_EXECUTION_PROFILES["V2.0.27-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.26-GCA-Starter"],
    "starter_version": "V2.0.27",
    "profile_description": "GCA Starter V2.0.27 requests low reasoning effort for Qwen4 through Strata",
}
_VERSION_EXECUTION_PROFILES["V2.0.28-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.27-GCA-Starter"],
    "starter_version": "V2.0.28",
    "profile_description": "GCA Starter V2.0.28 fixes lifecycle recovery candidate retention, confirmed CPU feedback, native sequence continuation, standard gameplay pool reset and incomplete FastEval5 reporting",
}
_VERSION_EXECUTION_PROFILES["V2.0.29-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.28-GCA-Starter"],
    "starter_version": "V2.0.29",
    "profile_description": "GCA Starter V2.0.29 exposes local inference reasoning effort through --reasoning while preserving Qwen4 low as its default",
}
_VERSION_EXECUTION_PROFILES["V2.0.30-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.29-GCA-Starter"],
    "starter_version": "V2.0.30",
    "profile_description": "GCA Starter V2.0.30 aligns script consolidation validation with the executable library's optional derived description metadata and complete lifecycle seeds",
}
_VERSION_EXECUTION_PROFILES["V2.0.31-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.30-GCA-Starter"],
    "starter_version": "V2.0.31",
    "profile_description": "GCA Starter V2.0.31 adds Qwen4 reasoning off and xhigh CLI options matching the Strata Qwen4 API contract",
}
_VERSION_EXECUTION_PROFILES["V2.0.32-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.31-GCA-Starter"],
    "starter_version": "V2.0.32",
    "profile_description": "GCA Starter V2.0.32 makes strategic LLM request cadence configurable with --llm-freq, default 10 seconds",
}
_VERSION_EXECUTION_PROFILES["V2.0.33-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.32-GCA-Starter"],
    "starter_version": "V2.0.33",
    "profile_description": "GCA Starter V2.0.33 compresses the strategic prompt catalogue and execution history while preserving gameplay context and schema",
}
_VERSION_EXECUTION_PROFILES["V2.0.34-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.33-GCA-Starter"],
    "starter_version": "V2.0.34",
    "profile_description": "GCA Starter V2.0.34 bounds strategic response size in the prompt, response schema and runtime validator",
}
_VERSION_EXECUTION_PROFILES["V2.0.35-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.34-GCA-Starter"],
    "starter_version": "V2.0.35",
    "profile_description": "GCA Starter V2.0.35 proportionally resizes only strategic LLM screenshots above 800,000 pixels",
}
_VERSION_EXECUTION_PROFILES["V2.0.36-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.35-GCA-Starter"],
    "starter_version": "V2.0.36",
    "profile_description": "GCA Starter V2.0.36 samples every third game observation and allows four new strategic scripts with 100-word findings",
}
_VERSION_EXECUTION_PROFILES["V2.0.37-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.36-GCA-Starter"],
    "starter_version": "V2.0.37",
    "profile_description": "GCA Starter V2.0.37 allows 30 new scripts and 218 findings words per strategic response, matching V2.0.33 observed output headroom",
}
_VERSION_EXECUTION_PROFILES["V2.0.38-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.37-GCA-Starter"],
    "starter_version": "V2.0.38",
    "profile_description": "GCA Starter V2.0.38 exposes CLI limits for new scripts, findings words and screenshot sample frequency",
}
_VERSION_EXECUTION_PROFILES["V2.0.39-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.38-GCA-Starter"],
    "starter_version": "V2.0.39",
    "profile_description": "GCA Starter V2.0.39 fixes lifecycle retry exhaustion, FastEval5 debug isolation and execution-backed script consolidation",
}
_VERSION_EXECUTION_PROFILES["V2.0.40-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.39-GCA-Starter"],
    "starter_version": "V2.0.40",
    "profile_description": "GCA Starter V2.0.40 adds a configurable initial wait before the first strategic LLM request, separate from the recurring --llm-freq cadence",
}
_VERSION_EXECUTION_PROFILES["V2.0.41-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.40-GCA-Starter"],
    "starter_version": "V2.0.41",
    "profile_description": "GCA Starter V2.0.41 preserves overdue strategic request deadlines while inference is pending and submits the latest observation immediately when the request slot is released",
}
_VERSION_EXECUTION_PROFILES["V2.0.42-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.41-GCA-Starter"],
    "starter_version": "V2.0.42",
    "profile_description": "GCA Starter V2.0.42 changes strategic findings into cumulative game memory, raises its default word budget to 150 and preserves up to 150 words of prior findings",
}
_VERSION_EXECUTION_PROFILES["V2.0.43-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.42-GCA-Starter"],
    "starter_version": "V2.0.43",
    "profile_description": "GCA Starter V2.0.43 uses cumulative evidence-grounded findings, distinguishes screenshot pixel change from score and caps prior memory and default findings at 50 words",
}
_VERSION_EXECUTION_PROFILES["V2.0.44-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.43-GCA-Starter"],
    "starter_version": "V2.0.44",
    "profile_description": "GCA Starter V2.0.44 adds per-response strategic findings analysis to each post-mortem using the existing screenshot review, with exact prompt memory, request screenshots and subsequent execution evidence",
}
_VERSION_EXECUTION_PROFILES["V2.0.45-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.44-GCA-Starter"],
    "starter_version": "V2.0.45",
    "profile_description": "GCA Starter V2.0.45 adds mutually exclusive --fasteval3, running three FastEval game repetitions and requiring complete finite scores before reporting averages; existing --fasteval and --fasteval5 behavior is preserved",
}
_VERSION_EXECUTION_PROFILES["V2.0.46-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.45-GCA-Starter"],
    "starter_version": "V2.0.46",
    "profile_description": "GCA Starter V2.0.46 retains successful LLM-generated restart scripts with priority, records originating request and script invocation IDs through continued execution, and verifies consolidation evidence by invocation, ordered steps, and confirmed durations",
}
_VERSION_EXECUTION_PROFILES["V2.0.48-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.46-GCA-Starter"],
    "starter_version": "V2.0.48",
    "profile_description": "GCA Starter V2.0.48 adds --cpu mode for CPU script selection without model initialization or inference requests",
}
_VERSION_EXECUTION_PROFILES["V2.0.49-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.48-GCA-Starter"],
    "starter_version": "V2.0.49",
    "profile_description": "GCA Starter V2.0.49 writes each run directly under data/experiments/<run-id>",
}
_VERSION_EXECUTION_PROFILES["V2.0.50-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.49-GCA-Starter"],
    "starter_version": "V2.0.50",
    "profile_description": "GCA Starter V2.0.50 verifies script steps from correlated physical dispatch and native completion events; separates accepted and verified history; invalidates stale gameplay recommendations and bounds strategic memory",
}
_VERSION_EXECUTION_PROFILES["V2.0.51-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.50-GCA-Starter"],
    "starter_version": "V2.0.51",
    "profile_description": "GCA Starter V2.0.51 writes compact V2 trace headers and event records, consolidates screenshot retention and routine decision timing, and adapts trace consumers without changing gameplay behavior",
}
_VERSION_EXECUTION_PROFILES["V2.0.52-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.51-GCA-Starter"],
    "starter_version": "V2.0.52",
    "profile_description": "GCA Starter V2.0.52 accepts CPU-only backend selection from --cpu and omits model endpoint configuration from CPU runs",
}
_VERSION_EXECUTION_PROFILES["V2.0.53-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.52-GCA-Starter"],
    "starter_version": "V2.0.53",
    "profile_description": "GCA Starter V2.0.53 isolates V2 gameplay in its own module, uses a continuous start/active/restart lifecycle flow, and shares one physical execution verifier across learning, strategic history, post-mortem and consolidation",
}
_VERSION_EXECUTION_PROFILES["V2.0.54-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.53-GCA-Starter"],
    "starter_version": "V2.0.54",
    "profile_description": "GCA Starter V2.0.54 uses a dedicated V2 CLI and configuration, invokes the official GGA runtime directly, and keeps CPU-only gameplay independent of strategic inference configuration",
}
_VERSION_EXECUTION_PROFILES["V2.0.55-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.54-GCA-Starter"],
    "starter_version": "V2.0.55",
    "profile_description": "GCA Starter V2.0.55 accumulates native dispatch, continuation and completion evidence across observations, verifies concurrent physical input and frame-quantized canonical step duration, and allows independently verified lifecycle transitions to resume CPU gameplay",
}
_VERSION_EXECUTION_PROFILES["V2.0.56-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.55-GCA-Starter"],
    "starter_version": "V2.0.56",
    "profile_description": "GCA Starter V2.0.56 removes legacy tactical proposal handling and Agent57 state from the standalone V2 policy, resets findings per episode, and consistently applies configured findings limits",
}
_VERSION_EXECUTION_PROFILES["V2.1.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.0.56-GCA-Starter"],
    "starter_version": "V2.1.0",
    "profile_description": "GCA Starter V2.1.0 isolates the standalone V2 policy from legacy tactical and Agent57 state, clears strategic findings on episode reset, and applies the configured findings word budget consistently",
}
_VERSION_EXECUTION_PROFILES["V2.1.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.0-GCA-Starter"],
    "starter_version": "V2.1.1",
    "profile_description": "GCA Starter V2.1.1 verifies physical action duration with runtime frames or dispatch game time, confirms lifecycle transitions from distinct visual observations independently of candidate execution verification, and resumes CPU script selection",
}
_VERSION_EXECUTION_PROFILES["V2.1.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.1-GCA-Starter"],
    "starter_version": "V2.1.2",
    "profile_description": "GCA Starter V2.1.2 avoids lifecycle inputs at startup without public start cues, retains verified restart candidates while waiting for a visual transition, and preserves execution evidence alignment when dispatches lack terminal records across episode resets",
}
_VERSION_EXECUTION_PROFILES["V2.1.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.2-GCA-Starter"],
    "starter_version": "V2.1.3",
    "profile_description": "GCA Starter V2.1.3 records confirmed action termination separately from observation arrival, verifies complete input and timing evidence with frame tolerance, and advances or waits on script steps according to terminal execution state",
}
_VERSION_EXECUTION_PROFILES["V2.1.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.3-GCA-Starter"],
    "starter_version": "V2.1.4",
    "profile_description": "GCA Starter V2.1.4 requires per-chunk timing and input hold evidence, rejects stale pointer-state carryover and pointer-only idle evidence, preserves pending V2 decisions, handles direct action frames safely, and keeps restart detection available when restart controls are declared without start cues",
}
_VERSION_EXECUTION_PROFILES["V2.1.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.4-GCA-Starter"],
    "starter_version": "V2.1.5",
    "profile_description": "GCA Starter V2.1.5 verifies hold duration only for requested keyboard and mouse-button holds, derives completion duration from confirmed runtime timing, rejects mixed clock domains and zero-duration holds, and measures overlap for simultaneous inputs",
}
_VERSION_EXECUTION_PROFILES["V2.1.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.5-GCA-Starter"],
    "starter_version": "V2.1.6",
    "profile_description": "GCA Starter V2.1.6 preserves CPU recovery selection, drops scripts after terminal unverified chunks, records mouse-only dispatches, rejects failed continuations, requires relevant native completion evidence, and aligns postmortem activity and consolidation with confirmed physical execution",
}
_VERSION_EXECUTION_PROFILES["V2.1.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.6-GCA-Starter"],
    "starter_version": "V2.1.7",
    "profile_description": "GCA Starter V2.1.7 propagates runtime-confirmed terminal frames, accepts physical press/release intervals without redundant termination evidence, verifies all native dispatches and unexpected scrolls, filters unsupported CPU recovery actions, separates declared lifecycle controls from generic fallback scripts, and uses physical dispatch timestamps in offline analysis",
}
_VERSION_EXECUTION_PROFILES["V2.1.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.7-GCA-Starter"],
    "starter_version": "V2.1.8",
    "profile_description": "GCA Starter V2.1.8 anchors terminal frames to runtime-confirmed native program horizons rather than delayed observation arrival, retains pending classification for intermediate chunks, advances frame-quantized completed steps without zero-length follow-ups, treats native wheel input as a completed impulse, and includes confirmed persistent held inputs in postmortem activity intervals",
}
_VERSION_EXECUTION_PROFILES["V2.1.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.8-GCA-Starter"],
    "starter_version": "V2.1.9",
    "profile_description": "GCA Starter V2.1.9 stores runtime FPS for initial and continued native programs, publishes scheduled physical input edges only after their runtime frames are confirmed and drops pending future edges on interruption, separates non-final step completion from frame-rounding tolerance, verifies wheel impulses independently of target pointer coordinates, and closes postmortem held-input intervals from confirmed release feedback",
}
_VERSION_EXECUTION_PROFILES["V2.1.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.9-GCA-Starter"],
    "starter_version": "V2.1.10",
    "profile_description": "GCA Starter V2.1.10 reconstructs each canonical native sequence once from the runtime-confirmed start frame, correlates runtime slices to canonical indices and preserves stable pending event timestamps across continuations; both intermediate and final script steps require the full requested physical key/button hold duration; offline verification prioritizes runtime-confirmed starts; postmortem counts only actual input as activity and leaves repeated empty feedback inside one continuous inactivity interval",
}
_VERSION_EXECUTION_PROFILES["V2.1.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.10-GCA-Starter"],
    "starter_version": "V2.1.11",
    "profile_description": "GCA Starter V2.1.11 accepts frame-quantized physical holds within one frame while preserving rejection of larger shortfalls; script continuation time is reduced by verified physical hold duration and zero-duration continuation is prevented; confirmed runtime held input contradictions are mismatches; mouse coordinates use explicit pixel or normalized coordinate-space metadata, including near-origin pixel coordinates",
}
_VERSION_EXECUTION_PROFILES["V2.1.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.11-GCA-Starter"],
    "starter_version": "V2.1.12",
    "profile_description": "GCA Starter V2.1.12 calculates expected script duration using nearest whole-frame runtime quantization, retains unexecuted duration across intermediate chunks, checks requested inputs against confirmed held state through the combined hold interval while allowing release at the quantized endpoint, and reads lifecycle FPS from observation public information consistently with gameplay execution",
}
_VERSION_EXECUTION_PROFILES["V2.1.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.12-GCA-Starter"],
    "starter_version": "V2.1.13",
    "profile_description": "GCA Starter V2.1.13 shares exact ties-to-even runtime frame quantization across GGA dispatch timestamps, canonical sequence timing, native termination frames and execution verification; cumulative durations quantize from program start independent of starting frame; feedback held-key/button snapshots are checked during the expected physical hold interval, with valid release boundaries preserved",
}
_VERSION_EXECUTION_PROFILES["V2.1.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.13-GCA-Starter"],
    "starter_version": "V2.1.14",
    "profile_description": "GCA Starter V2.1.14 quantizes each canonical script step once to runtime frames, tracks remaining duration and native chunks in frames so cumulative execution is exact at supported FPS values, and verifies explicit keyboard or mouse-button releases against the final runtime-held state while allowing held inputs across intermediate chunks",
}
_VERSION_EXECUTION_PROFILES["V2.2.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.1.14-GCA-Starter"],
    "starter_version": "V2.2.0",
    "profile_description": "GCA Starter V2.2.0 adds a selectable score-focused V3 strategic prompt with Understand, Evaluate, Decide, Compose and Learn sections and cumulative MECHANICS, EFFECTIVE, INEFFECTIVE and OBJECTIVE findings; V1 remains the default and V1/V2 prompt profiles are unchanged",
}
_VERSION_EXECUTION_PROFILES["V2.2.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.2.0-GCA-Starter"],
    "starter_version": "V2.2.1",
    "profile_description": "GCA Starter V2.2.1 recognizes MECHANICS, EFFECTIVE, INEFFECTIVE and OBJECTIVE V3 cumulative-memory headings during lifecycle or scene invalidation, expiring stale position-specific sections while preserving durable findings in other sections; V1/V2 memory headings remain supported",
}
_VERSION_EXECUTION_PROFILES["V2.3.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.2.1-GCA-Starter"],
    "starter_version": "V2.3.0",
    "profile_description": "GCA Starter V2.3.0 adds an independent CPU Start_Restart feature using OCR-grounded start and terminal cues, localized visible controls, public restart-key extraction, three-screenshot stability assessment and fresh visual transition verification; lifecycle actions use the shared native script executor and post-mortem reports per-game verified recovery time",
}
_VERSION_EXECUTION_PROFILES["V2.4.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.3.0-GCA-Starter"],
    "starter_version": "V2.4.0",
    "profile_description": "GCA Starter V2.4.0 adds --eval-start-restart, a CPU-only evaluation mode that independently assesses screenshot-grounded start/restart opportunities, verifies physical actions and active-screen transitions, retains relevant screenshots and evidence, reports per-game success and recovery latency, and skips strategic post-game analysis",
}
_VERSION_EXECUTION_PROFILES["V2.4.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.0-GCA-Starter"],
    "starter_version": "V2.4.1",
    "profile_description": "GCA Starter V2.4.1 improves generic Start_Restart OCR with scaled and thresholded Tesseract passes, fuzzy lifecycle phrases, and OCR inside visually detected button contours; it adds localized visual recovery references, evaluates fresh active screenshots during recovery, recognizes non-title terminal transitions, and correlates each recovery result with its current action",
}
_VERSION_EXECUTION_PROFILES["V2.4.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.1-GCA-Starter"],
    "starter_version": "V2.4.2",
    "profile_description": "GCA Starter V2.4.2 restores the V2.4.0 single-pass OCR as the primary path and runs bounded alternatives only when that pass is inconclusive; OCR timeouts preserve prior results and button-region attempts are capped. Lifecycle recognition requires contextual screen evidence, evaluator transitions need two fresh active observations, physical actions correlate by recovery attempt, and unresolved opportunities at episode end count as failures",
}
_VERSION_EXECUTION_PROFILES["V2.4.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.2-GCA-Starter"],
    "starter_version": "V2.4.3",
    "profile_description": "GCA Starter V2.4.3 prevents a lifecycle recovery attempt from being created while a gameplay native script is still executing, so the first grounded recovery action is not discarded by the runtime's pending-execution gate. It preserves V2.4.2 OCR, contextual lifecycle recognition and independent evaluation corrections",
}
_VERSION_EXECUTION_PROFILES["V2.4.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.3-GCA-Starter"],
    "starter_version": "V2.4.4",
    "profile_description": "GCA Starter V2.4.4 confirms a lifecycle transition when a physically verified recovery action is followed by two fresh observations that no longer match the recognized lifecycle screen. This supports active game screens without textual HUD labels while preserving contextual lifecycle and independent evaluation requirements",
}
_VERSION_EXECUTION_PROFILES["V2.4.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.4-GCA-Starter"],
    "starter_version": "V2.4.5",
    "profile_description": "GCA Starter V2.4.5 reuses the Start_Restart screenshot OCR result in the independent recovery evaluator, avoiding a second synchronous Tesseract pass that pushed lifecycle decisions past the native runtime deadline. It retains correlated terminal execution feedback when OCR is pending, so an expired runtime action ID cannot strand lifecycle recovery or discard the first active-screen confirmation",
}
_VERSION_EXECUTION_PROFILES["V2.4.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.5-GCA-Starter"],
    "starter_version": "V2.4.6",
    "profile_description": "GCA Starter V2.4.6 binds asynchronous lifecycle OCR results to their submitted source screenshots, retains matched deferred execution feedback until its recovery attempt is processed, and keeps the original lifecycle reference through retries and inconclusive transition observations",
}
_VERSION_EXECUTION_PROFILES["V2.4.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.6-GCA-Starter"],
    "starter_version": "V2.4.7",
    "profile_description": "GCA Starter V2.4.7 captures a newly recognized start or restart screen as the recovery reference before returning for an in-flight native action, so the next observation cannot mistake a previous opportunity's reference for the current one",
}
_VERSION_EXECUTION_PROFILES["V2.5.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.4.7-GCA-Starter"],
    "starter_version": "V2.5.0",
    "profile_description": "GCA Starter V2.5.0 coordinates CPU observation and action selection, asynchronous strategic inference, Start_Restart ownership, pending native execution, gameplay script continuation and explorer-ranked strategic recommendations in one responsive decision loop",
}
_VERSION_EXECUTION_PROFILES["V2.6.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.5.0-GCA-Starter"],
    "starter_version": "V2.6.0",
    "profile_description": "GCA Starter V2.6.0 adds --no-postmortem to stop after gameplay and final score and model-response-time reporting, skipping post-game visual analysis and script consolidation",
}
_VERSION_EXECUTION_PROFILES["V2.6.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.6.0-GCA-Starter"],
    "starter_version": "V2.6.1",
    "profile_description": "GCA Starter V2.6.1 permits supported CPU opening controls during gameplay ownership, reports failed lifecycle script registration to Start_Restart, and follows its owns_input arbitration result",
}
_VERSION_EXECUTION_PROFILES["V2.7.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.6.1-GCA-Starter"],
    "starter_version": "V2.7.0",
    "profile_description": "GCA Starter V2.7.0 adds asynchronous PP-OCRv5 Mobile shadow observations to debug runs and exponentially decays CPU novelty and reselection weights over 30 seconds of gameplay; it retains the V2.6.0 --no-postmortem option",
}
_VERSION_EXECUTION_PROFILES["V2.7.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.0-GCA-Starter"],
    "starter_version": "V2.7.1",
    "profile_description": "GCA Starter V2.7.1 removes CPU opener sequences and static-screen recovery triggering; normal CPU exploration owns gameplay selection while Start_Restart exclusively owns lifecycle recovery. It retains asynchronous debug-only PP-OCRv5 shadow mode, exponential novelty/reselection decay, and V2.6.0 --no-postmortem",
}
_VERSION_EXECUTION_PROFILES["V2.7.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.1-GCA-Starter"],
    "starter_version": "V2.7.2",
    "profile_description": "GCA Starter V2.7.2 always publishes run summaries and stdout to ABTI, with debug evidence still gated by --debug",
}
_VERSION_EXECUTION_PROFILES["V2.7.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.2-GCA-Starter"],
    "starter_version": "V2.7.3",
    "profile_description": "GCA Starter V2.7.3 returns a gameplay action on every CPU selection, repeats the current UCB arm between reselections, ages arms across actual selections, and measures held-step progress only from verified hold duration; it retains Start_Restart lifecycle ownership, PP-OCR shadow mode, exponential CPU decay, and V2.7.2 always-published run summaries",
}
_VERSION_EXECUTION_PROFILES["V2.7.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.3-GCA-Starter"],
    "starter_version": "V2.7.4",
    "profile_description": "GCA Starter V2.7.4 counts Start_Restart recovery only after input ownership is acquired, correlates each opportunity with a unique recovery ID, invalidates stale gameplay recommendations once per recovery transition, and content-addresses lifecycle scripts so current selected coordinates cannot be replaced by older registrations; it retains V2.7.3 CPU selection and verified duration behavior",
}
_VERSION_EXECUTION_PROFILES["V2.7.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.4-GCA-Starter"],
    "starter_version": "V2.7.5",
    "profile_description": "GCA Starter V2.7.5 counts completed official GGA executions using the execution ID in trace correlations, deduplicating terminal execution and feedback events; it retains V2.7.4 recovery accounting, lifecycle context invalidation, action-specific recovery script IDs, continuous CPU actions and verified step duration behavior",
}
_VERSION_EXECUTION_PROFILES["V2.7.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.5-GCA-Starter"],
    "starter_version": "V2.7.6",
    "profile_description": "GCA Starter V2.7.6 verifies frame-quantized mouse press and release edges without treating a same-frame empty runtime-held snapshot as an intervening release; it retains V2.7.5 completed official action accounting",
}
_VERSION_EXECUTION_PROFILES["V2.7.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.6-GCA-Starter"],
    "starter_version": "V2.7.7",
    "profile_description": "GCA Starter V2.7.7 starts and closes the PP-OCRv5 shadow worker in the standalone script_v2 policy when debug mode is enabled, emitting correlated PP-OCR events; it retains V2.7.6 recovery click verification",
}
_VERSION_EXECUTION_PROFILES["V2.7.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.7-GCA-Starter"],
    "starter_version": "V2.7.8",
    "profile_description": "GCA Starter V2.7.8 routes declared lifecycle keys through direct StartRestart handling, hides lifecycle script options from strategic prompts and excludes scripts containing those keys from CPU gameplay selection; games without declared lifecycle keys retain the existing script fallback",
}
_VERSION_EXECUTION_PROFILES["V2.7.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.8-GCA-Starter"],
    "starter_version": "V2.7.9",
    "profile_description": "GCA Starter V2.7.9 makes StartRestart the sole lifecycle owner, removes lifecycle entries and generation from the strategic library, removes lifecycle_recommendations from the LLM prompt/schema, and gives the full catalogue to gameplay scripts",
}
_VERSION_EXECUTION_PROFILES["V2.8.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.7.9-GCA-Starter"],
    "starter_version": "V2.8.0",
    "profile_description": "GCA Starter V2.8.0 removes the persistent executable script library, starts each episode with controls-derived CPU exploration, keeps discovered scripts through in-game restarts, caps cumulative findings at 300 words, and consolidates non-executable transferable advice into memory.md at episode completion",
}
_VERSION_EXECUTION_PROFILES["V2.8.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.8.0-GCA-Starter"],
    "starter_version": "V2.8.1",
    "profile_description": "GCA Starter V2.8.1 returns input to CPU gameplay after a start action terminates while StartRestart continues visual transition assessment; unchanged screens can trigger its existing retry, while changed screens confirm gameplay and persistent start text is ignored outside the saved title reference",
}
_VERSION_EXECUTION_PROFILES["V3.0.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V2.8.1-GCA-Starter"],
    "starter_version": "V3.0.0",
    "profile_description": "GCA Starter V3.0.0 uses empty per-game script libraries seeded by engine controls, retains discovered scripts through in-game restarts, assigns lifecycle decisions solely to StartRestart, maintains 300-word per-game strategic findings, and reads packaged transferable memory that is consolidated only by the separate training workflow",
}
_VERSION_EXECUTION_PROFILES["V3.0.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.0.0-GCA-Starter"],
    "starter_version": "V3.0.1",
    "profile_description": "GCA Starter V3.0.1 assesses lifecycle transitions before consuming strategic responses or scheduling requests, clears stale short-term evidence on game-time and context resets, preserves cumulative findings and durable memory, expires only explicit temporary SPATIAL findings, filters gameplay scripts using engine-declared lifecycle keys, and applies the configured script limit to the prompt catalogue and response",
}
_VERSION_EXECUTION_PROFILES["V3.1.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.0.1-GCA-Starter"],
    "starter_version": "V3.1.0",
    "profile_description": "GCA Starter V3.1.0 exposes OCR, lifecycle and visual analysis as typed game-independent tools with common structured evidence and uncertainty results; the harness invokes them through their interfaces while preserving CPU, asynchronous PP-OCR shadow and StartRestart cadence and ownership",
}
_VERSION_EXECUTION_PROFILES["V3.1.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.0-GCA-Starter"],
    "starter_version": "V3.1.1",
    "profile_description": "GCA Starter V3.1.1 extends typed game-independent tools with asynchronous visible cumulative score reads through GetScore and adds positive score deltas to verified CPU script rewards, preserving missing readings and resetting the score baseline when score decreases or restart recovery begins",
}
_VERSION_EXECUTION_PROFILES["V3.1.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.1-GCA-Starter"],
    "starter_version": "V3.1.2",
    "profile_description": "GCA Starter V3.1.2 extends typed game-independent tools with stateless GetScore extraction; the CPU reward function retains the last valid cumulative score, calculates score deltas, reuses the baseline for null readings, and resets it on score decrease or restart recovery",
}
_VERSION_EXECUTION_PROFILES["V3.1.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.2-GCA-Starter"],
    "starter_version": "V3.1.3",
    "profile_description": "GCA Starter V3.1.3 recognizes lifecycle cues on unstable active screens, recognizes contextual Play menus with localized targets, resets confirmed-action evidence at each new recovery transition, and reports gameplay duration from evaluator or observation events without teardown time",
}
_VERSION_EXECUTION_PROFILES["V3.1.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.3-GCA-Starter"],
    "starter_version": "V3.1.4",
    "profile_description": "GCA Starter V3.1.4 recognizes dollar, pound and euro-prefixed numeric HUD values as score identifiers in addition to labeled score text",
}
_VERSION_EXECUTION_PROFILES["V3.1.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.4-GCA-Starter"],
    "starter_version": "V3.1.5",
    "profile_description": "GCA Starter V3.1.5 recognizes labeled scores, currency values, point-suffixed values, and a unique standalone numeric score counter without guessing between multiple standalone counters",
}
_VERSION_EXECUTION_PROFILES["V3.1.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.5-GCA-Starter"],
    "starter_version": "V3.1.6",
    "profile_description": "GCA Starter V3.1.6 reports common resource counters through GetHealth, including Energy, Iron and Stone, preserves named indicators when OCR cannot read the number, and leaves resource-only screenshots without a score as missing",
}
_VERSION_EXECUTION_PROFILES["V3.1.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.6-GCA-Starter"],
    "starter_version": "V3.1.7",
    "profile_description": "GCA Starter V3.1.7 separates current score from high score, ignores unlabeled numeric counters, preserves decimal and current/maximum resource readings, and correlates delayed score deltas with their source observation and verified script execution",
}
_VERSION_EXECUTION_PROFILES["V3.1.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.7-GCA-Starter"],
    "starter_version": "V3.1.8",
    "profile_description": "GCA Starter V3.1.8 invalidates cached lifecycle OCR when an overlapping 90x60 source-resolution region changes, even if whole-screen similarity remains above the cache threshold",
}
_VERSION_EXECUTION_PROFILES["V3.1.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.8-GCA-Starter"],
    "starter_version": "V3.1.9",
    "profile_description": "GCA Starter V3.1.9 attributes score deltas only when verified invocations in their OCR observation interval identify one script arm, leaves multi-arm intervals unattributed, and applies lifecycle score-context invalidation before reward processing",
}
_VERSION_EXECUTION_PROFILES["V3.2.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.1.9-GCA-Starter"],
    "starter_version": "V3.2.0",
    "profile_description": "GCA Starter V3.2.0 lets the strategic model identify generic score and resource indicators with normalized HUD boxes, retains and updates those boxes in per-episode strategic state, and recognizes known regions directly with PP-OCR crops alongside full-screen detection",
}
_VERSION_EXECUTION_PROFILES["V3.2.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.0-GCA-Starter"],
    "starter_version": "V3.2.1",
    "profile_description": "GCA Starter V3.2.1 combines fresh Tesseract and PP-OCR lifecycle evidence in the existing StartRestart controller; recovery cues from either OCR engine override generic active-game recognition, while PP-OCR evidence is correlated to its source screenshot and other OCR capabilities keep their existing roles",
}
_VERSION_EXECUTION_PROFILES["V3.2.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.1-GCA-Starter"],
    "starter_version": "V3.2.2",
    "profile_description": "GCA Starter V3.2.2 records source-correlated score calculations, applied reward and rewarded script ID, and logs score baseline resets with their reason and prior value without changing reward calculation",
}
_VERSION_EXECUTION_PROFILES["V3.2.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.2-GCA-Starter"],
    "starter_version": "V3.2.3",
    "profile_description": "GCA Starter V3.2.3 combines source-correlated Tesseract and PP-OCR lifecycle evidence in the existing StartRestart controller; either engine's fresh recovery cue takes priority over generic active recognition, and stale PP-OCR results are rejected using the existing screenshot freshness check",
}
_VERSION_EXECUTION_PROFILES["V3.2.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.3-GCA-Starter"],
    "starter_version": "V3.2.4",
    "profile_description": "GCA Starter V3.2.4 ignores isolated OCR score decreases until lifecycle recognition resets the baseline, rejects score readings outside active gameplay, and attributes gains to verified script invocations that overlap the score interval even when they finish after the screenshot",
}
_VERSION_EXECUTION_PROFILES["V3.2.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.4-GCA-Starter"],
    "starter_version": "V3.2.5",
    "profile_description": "GCA Starter V3.2.5 renames the current gameplay coordinator module and policy mixin to descriptive gameplay names and gives retained-screenshot lifecycle and numeric-crop OCR subprocesses enough time to finish under the full test workload",
}
_VERSION_EXECUTION_PROFILES["V3.2.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.5-GCA-Starter"],
    "starter_version": "V3.2.6",
    "profile_description": "GCA Starter V3.2.6 keeps StartRestart ownership through recognized recovery and active-state confirmation, refreshes candidates from current same-state screens and combined Tesseract and PP-OCR controls, and records one recovery outcome across retries and intermediate screens",
}
_VERSION_EXECUTION_PROFILES["V3.2.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.6-GCA-Starter"],
    "starter_version": "V3.2.8",
    "profile_description": "GCA Starter V3.2.8 keeps StartRestart input ownership throughout recognized recovery and active-state confirmation, refreshes candidates from current screens and newly combined Tesseract and PP-OCR controls, and records one recovery opportunity across sequential screens and retries",
}
_VERSION_EXECUTION_PROFILES["V3.2.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.8-GCA-Starter"],
    "starter_version": "V3.2.9",
    "profile_description": "GCA Starter V3.2.9 tracks valid named PP-OCR objective indicator values and maxima across source screenshots, preserves baselines across missing readings, resets them on lifecycle context invalidation, and logs numeric direction alongside overlapping verified script executions; reward, CPU selection and strategic behavior are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.9-GCA-Starter"],
    "starter_version": "V3.2.10",
    "profile_description": "GCA Starter V3.2.10 keeps StartRestart input ownership throughout recognized recovery and active-state confirmation, refreshes candidates from current screens and newly combined Tesseract and PP-OCR controls, and records one recovery opportunity across sequential screens and retries",
}
_VERSION_EXECUTION_PROFILES["V3.2.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.10-GCA-Starter"],
    "starter_version": "V3.2.11",
    "profile_description": "GCA Starter V3.2.11 tracks valid named PP-OCR objective indicator values and maxima across source screenshots, preserves baselines across missing readings, resets them on lifecycle context invalidation, and logs numeric direction alongside overlapping verified script executions; reward, CPU selection and strategic behavior are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.11-GCA-Starter"],
    "starter_version": "V3.2.12",
    "profile_description": "GCA Starter V3.2.12 keeps StartRestart input ownership throughout recognized recovery and active-state confirmation, refreshes candidates from current screens and newly combined Tesseract and PP-OCR controls, and records one recovery opportunity across sequential screens and retries",
}
_VERSION_EXECUTION_PROFILES["V3.2.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.12-GCA-Starter"],
    "starter_version": "V3.2.13",
    "profile_description": "GCA Starter V3.2.13 adds debug-only PP-OCR gameplay text capture and strategic LLM assessment of explicit failure messages against source-correlated executed scripts; postmortem reports per-game message and script counts and repeated executions, while gameplay behavior remains unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.13-GCA-Starter"],
    "starter_version": "V3.2.14",
    "profile_description": "GCA Starter V3.2.14 permits asynchronous strategic LLM recovery assistance after StartRestart exhausts grounded controls or cannot confirm an executed recovery attempt, supplies the current screen, controls, lifecycle assessment and attempt history, and passes an optional validated key or visible-button click back to StartRestart for execution; normal gameplay reasoning and rewards are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.15-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.14-GCA-Starter"],
    "starter_version": "V3.2.15",
    "profile_description": "GCA Starter V3.2.15 binds each strategic recovery recommendation to its source screenshot and rejects it when StartRestart's existing visual similarity checks detect a changed recovery screen, allowing fresh assistance within the same recovery opportunity; recovery ownership and gameplay behavior remain unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.16-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.15-GCA-Starter"],
    "starter_version": "V3.2.16",
    "profile_description": "GCA Starter V3.2.16 adds debug-only strategic assessment of recent script executions using verified physical status, pixel changes, source-correlated score and health/resource indicator deltas, and before/after observation screenshots; postmortem reports per-game assessment coverage, outcome counts and effective/ineffective counts per script; gameplay decisions, rewards and recovery are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.17-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.16-GCA-Starter"],
    "starter_version": "V3.2.17",
    "profile_description": "GCA Starter V3.2.17 extends debug postmortem output with per-game coverage of physical, visual, score, health, resource and paired screenshot evidence for strategic script outcome assessments, and clarifies that model outcome labels and evidence availability are not causal or validated measures of script effectiveness; gameplay behavior is unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.18-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.17-GCA-Starter"],
    "starter_version": "V3.2.18",
    "profile_description": "GCA Starter V3.2.18 adds debug-only recommendation freshness metrics correlated by original strategic request, script and execution IDs; the per-game postmortem reports median and P95 request-to-response, response-to-execution and total recommendation age, plus total age by A03 outcome; gameplay behavior is unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.19-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.18-GCA-Starter"],
    "starter_version": "V3.2.19",
    "profile_description": "GCA Starter V3.2.19 extends debug-only observation evidence with passive/action-associated/uncertain indicator progress attribution, source-grounded current game state, stale spatial recommendation checks, repeated ineffective script/failure patterns, and validated execution/outcome evidence references; gameplay behavior, rewards, selection and recovery are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.20-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.19-GCA-Starter"],
    "starter_version": "V3.2.20",
    "profile_description": "GCA Starter V3.2.20 adds Meta Muse-Glimmer 1.5 30B through the existing OpenAI-compatible Strata endpoint as an opt-in strategic model; CPU gameplay and existing model choices are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.21-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.20-GCA-Starter"],
    "starter_version": "V3.2.21",
    "profile_description": "GCA Starter V3.2.21 retains opt-in Meta Muse-Glimmer 1.5 30B support and persists exact structured strategic execution history, validates fresh strategic recovery clicks as candidate additions, assesses all verified executions with explicit uncertainty for missing visual evidence, pairs recovery outcomes by stable recovery ID and original classification, and reports OCR-recognized messages separately from strategic failure assessments; gameplay selection and reward behavior are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.22-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.21-GCA-Starter"],
    "starter_version": "V3.2.22",
    "profile_description": "GCA Starter V3.2.22 schedules strategic requests independently of CPU decisions, prepares screenshots and prompts in background workers from the latest observation/execution snapshot, and records correlated P01-P12 scheduling, preparation, OCR, callback, inference, debug queue and CPU measurements for per-game postmortem; gameplay prompts, selection, recovery and reward remain unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.23-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.22-GCA-Starter"],
    "starter_version": "V3.2.23",
    "profile_description": "GCA Starter V3.2.23 fixes B38-B45: accepts prepared requests across same-context observations, schedules by monotonic deadlines without waiting for gameplay harvest, survives inference cancellation and can restart, carries request-scoped execution evidence and full preparation timing, cancels and invalidates prior-context inference on episode reset, and consistently grounds and classifies strategic mouse recovery actions; gameplay behavior and reward calculation are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.24-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.23-GCA-Starter"],
    "starter_version": "V3.2.24",
    "profile_description": "GCA Starter V3.2.24 retains opt-in Meta Muse-Glimmer 1.5 30B and resolves the Glimmer backend to the first model advertised by its configured OpenAI-compatible endpoint rather than requiring a fixed model ID; other model preflight behavior is unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.25-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.24-GCA-Starter"],
    "starter_version": "V3.2.25",
    "profile_description": "GCA Starter V3.2.25 resolves both Qwen4 and Glimmer model IDs from the first model advertised by their configured OpenAI-compatible endpoints rather than requiring fixed IDs; Qwen3.8 validation is unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.26-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.25-GCA-Starter"],
    "starter_version": "V3.2.26",
    "profile_description": "GCA Starter V3.2.26 fixes B46-B49: rearms the independent strategic scheduler after inference completion, cancellation or failure, retries preparation and submission failures only after the configured monotonic interval, and measures P07 from the intended inference deadline to actual scheduler activation; context validation and action arbitration are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.27-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.26-GCA-Starter"],
    "starter_version": "V3.2.27",
    "profile_description": "GCA Starter V3.2.27 adds --ppocr-off to disable PP-OCR processing for a run; PP-OCR remains enabled by default and other OCR capabilities are unchanged",
}
_VERSION_EXECUTION_PROFILES["V3.2.28-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.27-GCA-Starter"],
    "starter_version": "V3.2.28",
    "profile_description": "GCA Starter V3.2.28 retains --ppocr-off and fixes standalone PP-OCR score feedback wiring, converts explicitly instructed mouse buttons and coordinates into CPU candidates, grounds lifecycle clicks in current visible controls, and selects the installed Paddle CUDA device for asynchronous PP-OCRv5 with CPU fallback",
}
_VERSION_EXECUTION_PROFILES["V3.2.29-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.28-GCA-Starter"],
    "starter_version": "V3.2.29",
    "profile_description": "GCA Starter V3.2.29 removes debug-only OCR and outcome assessments from strategic LLM requests and response schemas, uses the configured llm-freq interval for temporal evidence, supplies compact harness-extracted gameplay feedback, and bounds estimated system, text, schema and image input to 3000 tokens while retaining raw evidence in debug logs",
}
_VERSION_EXECUTION_PROFILES["V3.2.30-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.29-GCA-Starter"],
    "starter_version": "V3.2.30",
    "profile_description": "GCA Starter V3.2.30 grounds recovery clicks in visible UI targets, associates OCR failure feedback conservatively with one verified action, connects standalone PP-OCR score extraction to cumulative CPU reward, preserves exact execution evidence references, parses specified mouse buttons and explicit target coordinates into CPU candidates, and runs asynchronous PP-OCRv5 on an available Paddle CUDA device with CPU fallback",
}
_VERSION_EXECUTION_PROFILES["V3.2.31-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.30-GCA-Starter"],
    "starter_version": "V3.2.31",
    "profile_description": "GCA Starter V3.2.31 moves four transferable strategic principles from cross-game memory into every strategic prompt profile and consolidates training memory as structured lessons filtered against prompt principles and existing memory with semantic deduplication",
}
_VERSION_EXECUTION_PROFILES["V3.2.32-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.31-GCA-Starter"],
    "starter_version": "V3.2.32",
    "profile_description": "GCA Starter V3.2.32 automatically connects PP-OCR workers to the resident server launched by tools/start_ppocr.sh, correlates FIFO requests with JSON-log responses, supports auto/on/off server selection through GCA_PPOCR_STANDALONE, and falls back to a local worker when auto mode finds no server",
}
_VERSION_EXECUTION_PROFILES["V3.2.33-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.32-GCA-Starter"],
    "starter_version": "V3.2.33",
    "profile_description": "GCA Starter V3.2.33 removes standalone PP-OCR server integration and reuses one local CUDA-capable PP-OCR worker across game episodes, closing it only when the agent closes",
}
_VERSION_EXECUTION_PROFILES["V3.2.34-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.33-GCA-Starter"],
    "starter_version": "V3.2.34",
    "profile_description": "GCA Starter V3.2.34 fixes strategic request freshness, recovery handoff, input budgeting and memory consolidation",
}
_VERSION_EXECUTION_PROFILES["V3.2.35-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.34-GCA-Starter"],
    "starter_version": "V3.2.35",
    "profile_description": "GCA Starter V3.2.35 fixes recovery target grounding, strategic recovery candidate retries, post-game outcome assessment, score extraction, control registration, token budgeting, objective context and scheduler timing",
}
_VERSION_EXECUTION_PROFILES["V3.2.36-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.35-GCA-Starter"],
    "starter_version": "V3.2.36",
    "profile_description": "GCA Starter V3.2.36 corrects postmortem eligibility, execution measurement coverage, failure and OCR assessment, strategic recommendation attribution, lifecycle intervals, scheduler metrics and causal evidence validation",
}
_VERSION_EXECUTION_PROFILES["V3.2.37-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.36-GCA-Starter"],
    "starter_version": "V3.2.37",
    "profile_description": "GCA Starter V3.2.37 removes duplicate OCR prompt evidence, retries incomplete execution-assessment batches with explicit uncertain fallbacks, separates invocation and native execution evidence, validates ineffective-action findings per execution, preserves additional actionable memory, validates prepared requests against episode/lifecycle/recovery context, terminalizes requests before clearing metadata, and keeps PP-OCR workers alive after publication failures",
}
_VERSION_EXECUTION_PROFILES["V3.2.38-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.37-GCA-Starter"],
    "starter_version": "V3.2.38",
    "profile_description": "GCA Starter V3.2.38 records strategic scheduler eligibility and request submission state, preserves independent postmortem stages when visual review fails, enforces request-size limits including system prompt, schema and image payloads, splits oversized batches by actual batch length, and corrects lifecycle Play recognition and current-screen recovery target reuse",
}
_VERSION_EXECUTION_PROFILES["V3.2.39-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.38-GCA-Starter"],
    "starter_version": "V3.2.39",
    "profile_description": "GCA Starter V3.2.39 keeps strategic scheduling independent of gameplay callbacks while using the latest observation after late inference, bounds execution-assessment screenshot payloads, validates OCR and strategic assessment completeness with uncertain fallbacks, salvages individually valid visual evidence, runs independent Codex postmortem stages in separate sessions, retries PP-OCR initialization after bounded intervals, and keeps consolidated OCR evidence compact with complete source history",
}
_VERSION_EXECUTION_PROFILES["V3.2.40-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.39-GCA-Starter"],
    "starter_version": "V3.2.40",
    "profile_description": "GCA Starter V3.2.40 salvages valid per-screenshot visual assessments and retries only missing rows; grounds strategic applicability in source and execution-time screenshots; validates execution IDs, script IDs and observation references before acceptance and retries only unresolved executions; reports GPT, fallback and unassessed coverage against the canonical eligible population; preserves distinct OCR regions with stable region IDs; recreates failed PP-OCR subprocess processors after the bounded retry interval; and verifies Codex app-server postmortem stage isolation for parallel sessions",
}
_VERSION_EXECUTION_PROFILES["V3.2.41-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.40-GCA-Starter"],
    "starter_version": "V3.2.41",
    "profile_description": "GCA Starter V3.2.41 rebuilds strategic retry screenshot payloads from only unresolved recommendations and preserves accepted rows across splits; validates, evidence-checks and consolidates visual problems against accepted screenshot states; keeps execution validation failure reasons per invocation; supplies OCR classifications with temporally relevant executed-action evidence and retries bad execution associations without discarding valid message classifications; splits reappearing OCR text into separate consecutive-presence intervals; and applies bounded PP-OCR subprocess startup and inference read timeouts with process termination and retry. Parallel app-server stages remain enabled because isolated backend instances are supported and no local evidence confirmed contention",
}
_VERSION_EXECUTION_PROFILES["V3.3.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.2.41-GCA-Starter"],
    "starter_version": "V3.3.0",
    "profile_description": "GCA Starter V3.3.0 replaces the multi-stage postmortem LLM fan-out with at most one structured representative assessment per game and one cross-game synthesis. Deterministic trace metrics remain complete; up to eight event-selected screenshots and correlated execution, lifecycle, OCR, strategy, memory and script evidence feed each game assessment. Four game requests run in isolated Codex sessions concurrently, the cross-game request follows, all serialized inputs are bounded by the app-server limit, and failed calls are recorded unavailable without retries. Exact per-execution GPT assessments are no longer requested",
}
_VERSION_EXECUTION_PROFILES["V3.3.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.0-GCA-Starter"],
    "starter_version": "V3.3.1",
    "profile_description": "GCA Starter V3.3.1 validates aggregate postmortem request sizes against the exact system prompt; balances screenshots and representative execution, OCR and strategic evidence across the full timeline; counts requests at the size-checked client submission boundary; retains structured data during request compaction and reports omitted-record summaries; supplies deterministic recovery, failure and strategic metrics to cross-game synthesis even when game assessments fail; and avoids creating an unused coordinator backend when isolated Codex sessions are supported",
}
_VERSION_EXECUTION_PROFILES["V3.3.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.1-GCA-Starter"],
    "starter_version": "V3.3.2",
    "profile_description": "GCA Starter V3.3.2 preserves V3.3.1 postmortem behavior and validates aggregate postmortem request sizes against the exact system prompt. It releases gameplay input when Start_Restart candidates are exhausted while preserving unresolved recovery context for strategic assistance; keeps permitted gameplay keys as generic recovery fallbacks; retains asynchronous OCR source mappings until result publication; shares score deltas conservatively across multiple verified candidate arms; gives each new strategic recommendation one CPU selection opportunity before resuming UCB; retains compact cumulative older execution and failure evidence in strategic prompts; and shares OCR failure penalties when several verified executions are plausible causes",
}
_VERSION_EXECUTION_PROFILES["V3.3.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.2-GCA-Starter"],
    "starter_version": "V3.3.3",
    "profile_description": "GCA Starter V3.3.3 preserves V3.3.2 recovery and postmortem corrections, including releases gameplay input when Start_Restart candidates are exhausted; validates aggregate postmortem request sizes; and fixes strategic inference starvation when lifecycle recognition remains unknown or a start/restart recovery is unresolved. The independent scheduler submits normal strategic gameplay requests in unknown state and recovery requests for an identified lifecycle context without waiting for candidate exhaustion; current unknown-state screenshots are retained as request evidence",
}
_VERSION_EXECUTION_PROFILES["V1.3.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.2.2-GCA-Starter"],
    "starter_version": "V1.3.0",
    "profile_description": "GCA Starter V1.3.0 adds opt-in asynchronous, correlated gameplay evidence capture and offline score, response and contribution analysis",
}
_VERSION_EXECUTION_PROFILES["V1.3.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.3.0-GCA-Starter"],
    "starter_version": "V1.3.1",
    "profile_description": "GCA Starter V1.3.1 copies raw opt-in debug evidence directories and stdout to ABTI without ZIP packaging",
}
_VERSION_EXECUTION_PROFILES["V1.4.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.3.1-GCA-Starter"],
    "starter_version": "V1.4.0",
    "profile_description": "GCA Starter V1.4.0 uses Qwen3.5-0.8B through the OpenAI-compatible endpoint with structured JSON actions, no thinking, validated controls, six 33 ms slices, and five confirmed screenshot/action pairs",
}
_VERSION_EXECUTION_PROFILES["V1.4.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.0-GCA-Starter"],
    "starter_version": "V1.4.1",
    "profile_description": "GCA Starter V1.4.1 adds per-game context and vLLM JSON-schema constrained score extraction while preserving null-score abstention and Agent57 reward behavior",
}
_VERSION_EXECUTION_PROFILES["V1.4.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.1-GCA-Starter"],
    "starter_version": "V1.4.2",
    "profile_description": "GCA Starter V1.4.2 uses normalized absolute Qwen mouse coordinates, preserves null cursor axes, and positions the cursor before mouse-button action slices",
}
_VERSION_EXECUTION_PROFILES["V1.4.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.2-GCA-Starter"],
    "starter_version": "V1.4.3",
    "profile_description": "GCA Starter V1.4.3 omits cursor coordinates for null/null Qwen actions so keyboard-only actions preserve the current cursor position",
}
_VERSION_EXECUTION_PROFILES["V1.4.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.3-GCA-Starter"],
    "starter_version": "V1.4.4",
    "profile_description": "GCA Starter V1.4.4 constrains Qwen structured output to available mouse controls and applies scroll once across six action slices",
}
_VERSION_EXECUTION_PROFILES["V1.4.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.4-GCA-Starter"],
    "starter_version": "V1.4.5",
    "profile_description": "GCA Starter V1.4.5 includes Qwen inference response latencies in official benchmark results for the runner's P99 summary",
}
_VERSION_EXECUTION_PROFILES["V1.4.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.5-GCA-Starter"],
    "starter_version": "V1.4.6",
    "profile_description": "GCA Starter V1.4.6 exposes Agent57 action confirmation, score reward attribution, sequence replay and UCB selection through asynchronous debug events",
}
_VERSION_EXECUTION_PROFILES["V1.4.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.6-GCA-Starter"],
    "starter_version": "V1.4.7",
    "profile_description": "GCA Starter V1.4.7 uses game.game_rules for Qwen and score-reader prompts and includes normalized lifecycle keys in Qwen schemas, validation, grounding and execution",
}
_VERSION_EXECUTION_PROFILES["V1.4.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V1.4.7-GCA-Starter"],
    "starter_version": "V1.4.8",
    "profile_description": "GCA Starter V1.4.8 uses signed relative Qwen mouse deltas, applied once per action window, while retaining game rules and lifecycle controls",
}
_VERSION_EXECUTION_PROFILES["V10.2.116-gamescaling-spatial-deadline-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.114-ordered-collision-path"],
    "profile_description": "Preserve semantic and tracking evidence in GameScaling spatial state; correlate route learning to confirmed selected actions; expire stale spatial and inference state at its gameplay deadline",
}
_VERSION_EXECUTION_PROFILES["V10.2.117-lumine2-cpu-spatial-inference-corrections"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.106-lumine2-cpu-direct-fresh-proposals"],
    "profile_description": "Require fresh localized spatial state, attribute route outcomes to confirmed final winners, and continuously submit deadline-bounded Lumine requests with attempt-scoped proposal provenance",
}
_VERSION_EXECUTION_PROFILES["V10.2.119-lumine2-cpu-shared-spatial-controller"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.117-lumine2-cpu-spatial-inference-corrections"],
    "profile_description": "Use the shared generalist spatial controller for confirmed movement learning and route-step verification across CPU and Lumine proposals",
}
_VERSION_EXECUTION_PROFILES["V10.2.119-gamescaling-shared-spatial-controller"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2.116-gamescaling-spatial-deadline-corrections"],
    "profile_description": "Use the shared generalist spatial controller for confirmed movement learning and route-step verification across CPU and GameScaling proposals",
}
_VERSION_EXECUTION_PROFILES["V10.3"] = {
    **_VERSION_EXECUTION_PROFILES["V10.2"],
    "capabilities": {**_VERSION_EXECUTION_PROFILES["V10.2"]["capabilities"],
        "visual_navigation_reconstruction": True},
    "profile_description": "Compatibility alias for the completed V10.2 spatial profile",
}
_VERSION_EXECUTION_PROFILES["V10.3.1"] = {
    **_VERSION_EXECUTION_PROFILES["V10.3"],
    "profile_description": "V10.3.1 fixes stable adaptive candidate identity and preserves explicit unversioned hybrid settings",
}

# Cumulative ablation profiles share one execution path and change only the
# capability introduced at each stage. E14 matches the canonical V8.8.9 setup.
_E889_CAPS = {name: False for name in (
    "entity_discovery", "entity_tracking", "dynamic_cpu_candidates",
    "semantic_learning", "reusable_behaviors", "productive_persistence",
    "mechanics_experiments", "continuous_capture", "slow_llm", "tactical_vlm")}
_E889_REWARD_MODE = "disabled"
_E889_TACTICAL_MODE = "numeric"
_E889_STAGES = [
    ("V8.8.9-E01", "CPU-only primitive exploration", None, None, None),
    ("V8.8.9-E02", "continuous capture", "continuous_capture", None, None),
    ("V8.8.9-E03", "slow LLM", "slow_llm", None, None),
    ("V8.8.9-E04", "entity discovery", "entity_discovery", None, None),
    ("V8.8.9-E05", "entity tracking", "entity_tracking", None, None),
    ("V8.8.9-E06", "dynamic CPU candidates", "dynamic_cpu_candidates", None, None),
    ("V8.8.9-E07", "objective rewards and coaching", None, "coach", None),
    ("V8.8.9-E08", "semantic learning", "semantic_learning", None, None),
    ("V8.8.9-E09", "reusable behaviors", "reusable_behaviors", None, None),
    ("V8.8.9-E10", "productive persistence", "productive_persistence", None, None),
    ("V8.8.9-E11", "mechanics experiments", "mechanics_experiments", None, None),
    ("V8.8.9-E12", "fast LLM numeric selection", "tactical_vlm", None, "numeric"),
    ("V8.8.9-E13", "structured tactical proposals", None, None, "structured"),
    ("V8.8.9-E14", "adaptive tactical visual input", None, None, "adaptive"),
]
for label, added, capability, reward_mode, tactical_mode in _E889_STAGES:
    if capability:
        _E889_CAPS[capability] = True
    if reward_mode is not None:
        _E889_REWARD_MODE = reward_mode
    if tactical_mode in {"numeric", "structured"}:
        _E889_TACTICAL_MODE = tactical_mode
    profile = {
        "hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "response_mode": "v8.1b-coaching", "objective_reward_mode": _E889_REWARD_MODE,
        "duration_s_per_game": 300.0, "runs": 1, "repeat_same_seed": True,
        "agent": "hybrid", "artifact_profile": "lean", "strict_protocol": True,
        "profile_description": added, "capabilities": dict(_E889_CAPS),
        "tactical_vlm": bool(_E889_CAPS["tactical_vlm"]),
        "tactical_response_mode": _E889_TACTICAL_MODE,
        "tactical_max_image": 384, "tactical_adaptive_visual_input": False,
        "tactical_max_visual_crops": 4, "tactical_max_output_tokens": 16,
    }
    if label.endswith("E13"):
        profile["tactical_response_mode"] = "structured"
    if label.endswith("E14"):
        canonical = _VERSION_EXECUTION_PROFILES["V8.8.9"]
        profile.update({key: value for key, value in canonical.items()
                        if key not in {"capabilities"}})
        profile["capabilities"] = dict(canonical["capabilities"])
        profile["capabilities"]["slow_llm"] = True
        profile.update({"strict_protocol": True,
            "profile_description": added,
            "tactical_response_mode": "structured",
            "tactical_max_image": 768,
            "tactical_adaptive_visual_input": True,
            "tactical_max_visual_crops": 4,
            "tactical_max_output_tokens": 128})
    _VERSION_EXECUTION_PROFILES[label] = profile


def _version_sort_key(label: str, registration_order: int = 0) -> tuple[Any, ...]:
    """Order registered labels by numeric version, then natural suffix."""
    match = re.match(r"^[vV]?(\d+(?:\.\d+)*)(.*)$", str(label))
    if not match:
        return ((), (), registration_order)
    numbers = [int(part) for part in match.group(1).split(".")]
    while len(numbers) > 1 and numbers[-1] == 0:
        numbers.pop()
    suffix = tuple(
        (0, int(token)) if token.isdigit() else (1, token.casefold())
        for token in re.findall(r"\d+|[A-Za-z]+", match.group(2))
    )
    return (tuple(numbers), suffix, registration_order)


_VERSION_EXECUTION_PROFILES["V3.3.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.3-GCA-Starter"],
    "starter_version": "V3.3.4",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.3-GCA-Starter"]["profile_description"] +
        "; V3.3.4 adds explicit trace outcomes for strategic scheduler startup, preparation failures, submission failures and unexpected task exits. Failed preparation or submission is retried instead of silently losing the strategic request loop",
}

_VERSION_EXECUTION_PROFILES["V3.3.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.4-GCA-Starter"],
    "starter_version": "V3.3.5",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.4-GCA-Starter"]["profile_description"] +
        "; V3.3.5 compresses the V3 strategic system prompt so the configured 3,000-token input limit can retain a current screenshot and the required response schema",
}

_VERSION_EXECUTION_PROFILES["V3.3.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.5-GCA-Starter"],
    "starter_version": "V3.3.6",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.5-GCA-Starter"]["profile_description"] +
        "; V3.3.6 revalidates delayed strategic recovery clicks against the OCR-labeled target region when background animation makes full-frame freshness inconclusive, while rejecting clicks when that target itself has changed",
}

_VERSION_EXECUTION_PROFILES["V3.3.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.6-GCA-Starter"],
    "starter_version": "V3.3.7",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.6-GCA-Starter"]["profile_description"] +
        "; V3.3.7 uses a compact recovery-only structured schema and recent attempt history so lifecycle assistance remains within the shared 3,000-token request limit",
}

_VERSION_EXECUTION_PROFILES["V3.3.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.7-GCA-Starter"],
    "starter_version": "V3.3.8",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.7-GCA-Starter"]["profile_description"] +
        "; V3.3.8 compacts indicator, gameplay-feedback and objective-reading sections in the strategic request budget while retaining the latest objective measurement",
}

_VERSION_EXECUTION_PROFILES["V3.3.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.8-GCA-Starter"],
    "starter_version": "V3.3.9",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.8-GCA-Starter"]["profile_description"] +
        "; V3.3.9 adds a final prompt compaction path retaining game rules, controls, the latest screenshot identity and newest objective evidence when normal section reductions still exceed the request cap",
}

_VERSION_EXECUTION_PROFILES["V3.3.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.9-GCA-Starter"],
    "starter_version": "V3.3.10",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.9-GCA-Starter"]["profile_description"] +
        "; V3.3.10 explicitly tells the strategic model to use existing catalogue IDs only as recommendations and reserve new_scripts for new unique IDs and behaviours",
}

_VERSION_EXECUTION_PROFILES["V3.3.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.10-GCA-Starter"],
    "starter_version": "V3.3.11",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.10-GCA-Starter"]["profile_description"] +
        "; V3.3.11 promotes an exact same-ID and same-step script replay to a recommendation while continuing to reject conflicting redefinitions",
}

_VERSION_EXECUTION_PROFILES["V3.3.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.11-GCA-Starter"],
    "starter_version": "V3.3.12",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.11-GCA-Starter"]["profile_description"] +
        "; V3.3.12 continues lifecycle transition and confirmed-action processing while asynchronous OCR is pending or stale",
}

_VERSION_EXECUTION_PROFILES["V3.3.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.12-GCA-Starter"],
    "starter_version": "V3.3.13",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.12-GCA-Starter"]["profile_description"] +
        "; V3.3.13 does not reward idle scripts for unrelated pixel animation or visual novelty, while retaining cumulative score-delta rewards",
}

_VERSION_EXECUTION_PROFILES["V3.3.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.13-GCA-Starter"],
    "starter_version": "V3.3.14",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.13-GCA-Starter"]["profile_description"] +
        "; V3.3.14 computes strategic submission intervals across recovery and gameplay request types, matching the shared scheduler's actual request sequence",
}

_VERSION_EXECUTION_PROFILES["V3.3.15-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.14-GCA-Starter"],
    "starter_version": "V3.3.15",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.14-GCA-Starter"]["profile_description"] +
        "; V3.3.15 renders measurement coverage using the reconstructed execution population instead of the separate recorded-A03 population",
}

_VERSION_EXECUTION_PROFILES["V3.3.16-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.15-GCA-Starter"],
    "starter_version": "V3.3.16",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.15-GCA-Starter"]["profile_description"] +
        "; V3.3.16 asks strategic reasoning to shorten action horizons and re-observe in dynamic scenes, based on observed long stale action sequences and late plateaus",
}

_VERSION_EXECUTION_PROFILES["V3.3.17-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.16-GCA-Starter"],
    "starter_version": "V3.3.17",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.16-GCA-Starter"]["profile_description"] +
        "; V3.3.17 accepts delayed PP-OCR lifecycle evidence when its labeled recovery target remains visually unchanged",
}

_VERSION_EXECUTION_PROFILES["V3.3.18-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.17-GCA-Starter"],
    "starter_version": "V3.3.18",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.17-GCA-Starter"]["profile_description"] +
        "; V3.3.18 excludes spatial LLM scripts at selection time when their source observation is older than one configured strategic interval",
}

_VERSION_EXECUTION_PROFILES["V3.3.19-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.18-GCA-Starter"],
    "starter_version": "V3.3.19",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.18-GCA-Starter"]["profile_description"] +
        "; V3.3.19 expires stale spatial scripts at each native chunk boundary as well as at selection",
}

_VERSION_EXECUTION_PROFILES["V3.3.20-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.19-GCA-Starter"],
    "starter_version": "V3.3.20",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.19-GCA-Starter"]["profile_description"] +
        "; V3.3.20 applies spatial freshness expiry to scripts grounded in strategic spatial findings, including key-only routes",
}

_VERSION_EXECUTION_PROFILES["V3.3.21-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.20-GCA-Starter"],
    "starter_version": "V3.3.21",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.20-GCA-Starter"]["profile_description"] +
        "; V3.3.21 checks spatial recommendation age using monotonic source and decision timestamps",
}

_VERSION_EXECUTION_PROFILES["V3.3.22-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.21-GCA-Starter"],
    "starter_version": "V3.3.22",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.21-GCA-Starter"]["profile_description"] +
        "; V3.3.22 deduplicates repeated evidence references before validating structured postmortem results",
}

_VERSION_EXECUTION_PROFILES["V3.3.23-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.22-GCA-Starter"],
    "starter_version": "V3.3.23",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.22-GCA-Starter"]["profile_description"] +
        "; V3.3.23 directs strategic reasoning to change repeated movement/interaction after failure and weigh verified progress against resource cost",
}

_VERSION_EXECUTION_PROFILES["V3.3.24-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.23-GCA-Starter"],
    "starter_version": "V3.3.24",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.23-GCA-Starter"]["profile_description"] +
        "; V3.3.24 preserves new strategic script variants that collide with existing IDs by assigning deterministic content-derived IDs, without replacing existing scripts",
}

_VERSION_EXECUTION_PROFILES["V3.3.25-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.24-GCA-Starter"],
    "starter_version": "V3.3.25",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.24-GCA-Starter"]["profile_description"] +
        "; V3.3.25 applies OCR failure feedback to each newly completed verified execution while the failure message persists, once per execution",
}

_VERSION_EXECUTION_PROFILES["V3.3.26-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.25-GCA-Starter"],
    "starter_version": "V3.3.26",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.25-GCA-Starter"]["profile_description"] +
        "; V3.3.26 forces CPU arm reselection immediately after direct failure feedback penalizes the currently selected arm",
}

_VERSION_EXECUTION_PROFILES["V3.3.27-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.26-GCA-Starter"],
    "starter_version": "V3.3.27",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.26-GCA-Starter"]["profile_description"] +
        "; V3.3.27 excludes a directly penalized arm for the next selection, with fallback if no alternative remains",
}

_VERSION_EXECUTION_PROFILES["V3.3.28-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.27-GCA-Starter"],
    "starter_version": "V3.3.28",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.27-GCA-Starter"]["profile_description"] +
        "; V3.3.28 capability health measures OCR-to-CPU failure feedback using the actual runtime penalty event",
}

_VERSION_EXECUTION_PROFILES["V3.3.29-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.28-GCA-Starter"],
    "starter_version": "V3.3.29",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.28-GCA-Starter"]["profile_description"] +
        "; V3.3.29 prioritizes each new strategic batch at the next completed native-action boundary, shares ambiguous verified score progress, removes pixel-change-only learning, and keeps direct failure exclusions until objective progress or context change",
}

_VERSION_EXECUTION_PROFILES["V3.3.30-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.29-GCA-Starter"],
    "starter_version": "V3.3.30",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.29-GCA-Starter"]["profile_description"] +
        "; V3.3.30 labels final evaluator score separately from observed score peaks, reports runtime score-reward events independently of formal A03 assessments, and limits zero OCR classifications to recorded postmortem evidence",
}

_VERSION_EXECUTION_PROFILES["V3.3.31-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.30-GCA-Starter"],
    "starter_version": "V3.3.31",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.30-GCA-Starter"]["profile_description"] +
        "; V3.3.31 supports selecting one official practice game with --game",
}

_VERSION_EXECUTION_PROFILES["V3.3.32-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.31-GCA-Starter"],
    "starter_version": "V3.3.32",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.31-GCA-Starter"]["profile_description"] +
        "; V3.3.32 requires generated scripts to match described controls and semantics, and avoids near-coordinate variants of failed actions without fresh target evidence",
}

_VERSION_EXECUTION_PROFILES["V3.3.33-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.32-GCA-Starter"],
    "starter_version": "V3.3.33",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.32-GCA-Starter"]["profile_description"] +
        "; V3.3.33 limits a failed interaction family to one new grounded probe before outcome reassessment",
}

_VERSION_EXECUTION_PROFILES["V3.3.34-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.32-GCA-Starter"],
    "starter_version": "V3.3.34",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.32-GCA-Starter"]["profile_description"] +
        "; V3.3.34 restores the V3.3.32 strategic prompt after V3.3.33's additional failed-probe limit was not followed by the model and scored below the validated comparison mean",
}

_VERSION_EXECUTION_PROFILES["V3.3.35-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.34-GCA-Starter"],
    "starter_version": "V3.3.35",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.34-GCA-Starter"]["profile_description"] +
        "; V3.3.35 allows one physically completed alternate from a directly failed control family, then excludes sibling variants until objective progress or context change",
}

_VERSION_EXECUTION_PROFILES["V3.3.36-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.34-GCA-Starter"],
    "starter_version": "V3.3.36",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.34-GCA-Starter"]["profile_description"] +
        "; V3.3.36 restores exact-signature failure exclusion after V3.3.35's single Cavebots run scored below the best comparable results; no causal score effect was established",
}

_VERSION_EXECUTION_PROFILES["V3.3.37-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.36-GCA-Starter"],
    "starter_version": "V3.3.37",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.36-GCA-Starter"]["profile_description"] +
        "; V3.3.37 refreshes Start_Restart candidates when lifecycle classification changes during a pending native execution",
}

_VERSION_EXECUTION_PROFILES["V3.3.38-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.37-GCA-Starter"],
    "starter_version": "V3.3.38",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.37-GCA-Starter"]["profile_description"] +
        "; V3.3.38 records the exact image-path count passed with each strategic request in the request trace and debug inference events",
}

_VERSION_EXECUTION_PROFILES["V3.3.39-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.38-GCA-Starter"],
    "starter_version": "V3.3.39",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.38-GCA-Starter"]["profile_description"] +
        "; V3.3.39 caps non-image strategic prompt content at 1,000 estimated tokens, keeps up to ten selected screenshots outside that text budget, and logs text-token estimate plus actual attached-image count",
}

_VERSION_EXECUTION_PROFILES["V3.3.40-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.39-GCA-Starter"],
    "starter_version": "V3.3.40",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.39-GCA-Starter"]["profile_description"] +
        "; V3.3.40 adds selectable V4 strategic system and user prompt profiles while preserving V1-V3",
}

_VERSION_EXECUTION_PROFILES["V3.3.41-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.40-GCA-Starter"],
    "starter_version": "V3.3.41",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.40-GCA-Starter"]["profile_description"] +
        "; V3.3.41 clarifies the V4 script catalogue as script IDs and descriptions",
}

_VERSION_EXECUTION_PROFILES["V3.3.42-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.41-GCA-Starter"],
    "starter_version": "V3.3.42",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.41-GCA-Starter"]["profile_description"] +
        "; V3.3.42 adds --llm-img to configure the maximum screenshots attached to each strategic request",
}

_VERSION_EXECUTION_PROFILES["V3.3.43-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.42-GCA-Starter"],
    "starter_version": "V3.3.43",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.42-GCA-Starter"]["profile_description"] +
        "; V3.3.43 preserves V4 game, control, screenshot and catalogue context in the final prompt-budget fallback",
}

_VERSION_EXECUTION_PROFILES["V3.3.44-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.43-GCA-Starter"],
    "starter_version": "V3.3.44",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.43-GCA-Starter"]["profile_description"] +
        "; V3.3.44 retains recent executed-action history in the final V4 prompt-budget fallback",
}

_VERSION_EXECUTION_PROFILES["V3.3.45-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.44-GCA-Starter"],
    "starter_version": "V3.3.45",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.44-GCA-Starter"]["profile_description"] +
        "; V3.3.45 adaptively reduces compact prompt sections to fit the 1,000-token text limit",
}

_VERSION_EXECUTION_PROFILES["V3.3.46-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.45-GCA-Starter"],
    "starter_version": "V3.3.46",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.45-GCA-Starter"]["profile_description"] +
        "; V3.3.46 generates deterministic trace-based postmortems without embedded LLM assessments",
}

_VERSION_EXECUTION_PROFILES["V3.3.47-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.46-GCA-Starter"],
    "starter_version": "V3.3.47",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.46-GCA-Starter"]["profile_description"] +
        "; V3.3.47 corrects deterministic script invocation status, registration, repeated-action and episode evidence metrics",
}

_VERSION_EXECUTION_PROFILES["V3.3.48-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.47-GCA-Starter"],
    "starter_version": "V3.3.48",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.47-GCA-Starter"]["profile_description"] +
        "; V3.3.48 compares normalized benchmark repetitions to current and best references using one-sided Welch tests",
}

_VERSION_EXECUTION_PROFILES["V3.3.49-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.48-GCA-Starter"],
    "starter_version": "V3.3.49",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.48-GCA-Starter"]["profile_description"] +
        "; V3.3.49 uses the configured evaluation seed for each training game",
}

_VERSION_EXECUTION_PROFILES["V3.3.50-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.49-GCA-Starter"],
    "starter_version": "V3.3.50",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.49-GCA-Starter"]["profile_description"] +
        "; V3.3.50 prevents health-like indicator labels from entering score extraction and restores configured recommendation freshness in postmortems",
}

_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.50"}

_VERSION_EXECUTION_PROFILES["V3.3.51-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.50-GCA-Starter"],
    "starter_version": "V3.3.51",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.50-GCA-Starter"]["profile_description"] +
        "; V3.3.51 reports evaluator best as benchmark raw score in deterministic postmortems",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.51"}

_VERSION_EXECUTION_PROFILES["V3.3.52-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.51-GCA-Starter"],
    "starter_version": "V3.3.52",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.51-GCA-Starter"]["profile_description"] +
        "; V3.3.52 records aggregate paired Tesseract/PP-OCR metrics in debug runs",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.52"}

_VERSION_EXECUTION_PROFILES["V3.3.53-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.52-GCA-Starter"],
    "starter_version": "V3.3.53",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.52-GCA-Starter"]["profile_description"] +
        "; V3.3.53 records source-correlated OCR comparison failures",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.53"}

_VERSION_EXECUTION_PROFILES["V3.3.54-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.53-GCA-Starter"],
    "starter_version": "V3.3.54",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.53-GCA-Starter"]["profile_description"] +
        "; V3.3.54 adds normalized score, objective-indicator and visual exploration CPU reward",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.54"}

_VERSION_EXECUTION_PROFILES["V3.3.55-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.54-GCA-Starter"],
    "starter_version": "V3.3.55",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.54-GCA-Starter"]["profile_description"] +
        "; V3.3.55 tightens reward attribution and benchmark-comparison validity; "
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.55"}

_VERSION_EXECUTION_PROFILES["V3.3.56-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.55-GCA-Starter"],
    "starter_version": "V3.3.56",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.55-GCA-Starter"]["profile_description"] +
        "; V3.3.56 prevents visual exploration reward from resolving explicit action failures",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.56"}

_VERSION_EXECUTION_PROFILES["V3.3.57-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.56-GCA-Starter"],
    "starter_version": "V3.3.57",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.56-GCA-Starter"]["profile_description"] +
        "; V3.3.57 raises the strategic non-image text input budget from 1,000 to 2,000 tokens",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.57"}

_VERSION_EXECUTION_PROFILES["V3.3.58-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.57-GCA-Starter"],
    "starter_version": "V3.3.58",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.57-GCA-Starter"]["profile_description"] +
        "; V3.3.58 uses asynchronous PP-OCR as the sole lifecycle text recognizer in GCA gameplay",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.58"}

_VERSION_EXECUTION_PROFILES["V3.3.59-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.58-GCA-Starter"],
    "starter_version": "V3.3.59",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.58-GCA-Starter"]["profile_description"] +
        "; V3.3.59 prevents a positive active-game classification from being overridden by similarity to the initial screen",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.59"}

_VERSION_EXECUTION_PROFILES["V3.3.60-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.59-GCA-Starter"],
    "starter_version": "V3.3.60",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.59-GCA-Starter"]["profile_description"] +
        "; V3.3.60 requires lifecycle OCR evidence before visual similarity can trigger recovery from confirmed active gameplay",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.60"}

_VERSION_EXECUTION_PROFILES["V3.3.61-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.60-GCA-Starter"],
    "starter_version": "V3.3.61",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.60-GCA-Starter"]["profile_description"] +
        "; V3.3.61 lets an in-progress gameplay script finish before using a newly returned strategic priority batch",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.61"}

_VERSION_EXECUTION_PROFILES["V3.3.62-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.61-GCA-Starter"],
    "starter_version": "V3.3.62",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.61-GCA-Starter"]["profile_description"] +
        "; V3.3.62 only credits objective indicator progress when execution attribution is action-associated",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.62"}

_VERSION_EXECUTION_PROFILES["V3.3.63-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.62-GCA-Starter"],
    "starter_version": "V3.3.63",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.62-GCA-Starter"]["profile_description"] +
        "; V3.3.63 treats OCR-recognized unreachable-target messages as explicit gameplay failure feedback",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.63"}

_VERSION_EXECUTION_PROFILES["V3.3.64-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.63-GCA-Starter"],
    "starter_version": "V3.3.64",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.63-GCA-Starter"]["profile_description"] +
        "; V3.3.64 prevents coordinate-only retries after reachability, range, blockage or path failures",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.64"}

_VERSION_EXECUTION_PROFILES["V3.3.65-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.64-GCA-Starter"],
    "starter_version": "V3.3.65",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.64-GCA-Starter"]["profile_description"] +
        "; V3.3.65 explicitly limits duplicate coordinate/duration variants in strategic responses",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.65"}

_VERSION_EXECUTION_PROFILES["V3.3.66-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.65-GCA-Starter"],
    "starter_version": "V3.3.66",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.65-GCA-Starter"]["profile_description"] +
        "; V3.3.66 excludes candidate scripts containing a directly failed physical input step",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.66"}

_VERSION_EXECUTION_PROFILES["V3.3.67-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.66-GCA-Starter"],
    "starter_version": "V3.3.67",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.66-GCA-Starter"]["profile_description"] +
        "; V3.3.67 unchanged-resource maintenance reward does not clear an explicit action failure",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.67"}

_VERSION_EXECUTION_PROFILES["V3.3.68-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.67-GCA-Starter"],
    "starter_version": "V3.3.68",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.67-GCA-Starter"]["profile_description"] +
        "; V3.3.68 reuses existing script IDs for exact duplicate executable steps",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.68"}
_VERSION_EXECUTION_PROFILES["V3.3.69-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.68-GCA-Starter"],
    "starter_version": "V3.3.69",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.68-GCA-Starter"]["profile_description"] +
        "; V3.3.69 deduplicates scripts with reordered simultaneous keys or mouse buttons",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.69"}
_VERSION_EXECUTION_PROFILES["V3.3.70-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.69-GCA-Starter"],
    "starter_version": "V3.3.70",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.69-GCA-Starter"]["profile_description"] +
        "; V3.3.70 FastEval3 defaults to all four official practice games, with --game selecting one",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.70"}
_VERSION_EXECUTION_PROFILES["V3.3.71-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.70-GCA-Starter"],
    "starter_version": "V3.3.71",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.70-GCA-Starter"]["profile_description"] +
        "; V3.3.71 adds selectable V5 strategic gameplay plans with objective, ordered steps and progress",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.71"}
_VERSION_EXECUTION_PROFILES["V3.3.72-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.71-GCA-Starter"],
    "starter_version": "V3.3.72",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.71-GCA-Starter"]["profile_description"] +
        "; V3.3.72 lifecycle recovery recognizes fused mission-success and completion text from OCR",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.72"}

_VERSION_EXECUTION_PROFILES["V3.3.73-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.72-GCA-Starter"],
    "starter_version": "V3.3.73",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.72-GCA-Starter"]["profile_description"] +
        "; V3.3.73 retries inconclusive punctuation-only lifecycle OCR with contrast normalization",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.73"}
_VERSION_EXECUTION_PROFILES["V3.3.74-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.73-GCA-Starter"],
    "starter_version": "V3.3.74",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.73-GCA-Starter"]["profile_description"] +
        "; V3.3.74 adds atomic structured episode memory updates and limits gameplay plans to 50 words",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.74"}
_VERSION_EXECUTION_PROFILES["V3.3.75-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.74-GCA-Starter"],
    "starter_version": "V3.3.75",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.74-GCA-Starter"]["profile_description"] +
        "; V3.3.75 empties packaged shared memory and disables automatic training accumulation while retaining the explicit consolidator infrastructure",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.75"}
_VERSION_EXECUTION_PROFILES["V3.3.76-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.75-GCA-Starter"],
    "starter_version": "V3.3.76",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.75-GCA-Starter"]["profile_description"] +
        "; V3.3.76 aggregates interval execution outcomes by script and verifies the exact history text submitted after prompt compaction",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.76"}
_VERSION_EXECUTION_PROFILES["V3.3.77-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.76-GCA-Starter"],
    "starter_version": "V3.3.77",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.76-GCA-Starter"]["profile_description"] +
        "; V3.3.77 exposes one asynchronous PP-OCRv5 service as the sole OCR engine for lifecycle and gameplay observations, removing the obsolete Tesseract comparison path",
}
_VERSION_EXECUTION_PROFILES["V3.3.78-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.77-GCA-Starter"],
    "starter_version": "V3.3.78",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.77-GCA-Starter"]["profile_description"] +
        "; V3.3.78 keeps score, objective and visual reward weights fixed at 0.50, 0.35 and 0.15, counts unique script execution attempts for UCB, attributes objective outcomes per script and requires same-execution grouped progress for productive resource consumption; any-key lifecycle instructions select only declared controls",
}
_VERSION_EXECUTION_PROFILES["V3.3.79-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.78-GCA-Starter"],
    "starter_version": "V3.3.79",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.78-GCA-Starter"]["profile_description"] +
        "; V3.3.79 validates PP-OCR score and resource confidence, resolves conflicting scores, treats unlabelled currency as a resource, preserves reliable full-screen resources over unreliable targeted readings, broadens instruction extraction, groups text by vertical alignment and horizontal proximity, and logs callback publication failures without stopping the worker",
}
_VERSION_EXECUTION_PROFILES["V3.3.80-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.79-GCA-Starter"],
    "starter_version": "V3.3.80",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.79-GCA-Starter"]["profile_description"] +
        "; V3.3.80 applies strategic script, recommendation, objective, memory and plan changes as one staged transaction, keeps all valid new scripts in the CPU pool while queuing only explicit validated recommendations, and correlates completions only with matching request metadata",
}
_VERSION_EXECUTION_PROFILES["V3.3.81-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.80-GCA-Starter"],
    "starter_version": "V3.3.81",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.80-GCA-Starter"]["profile_description"] +
        "; V3.3.81 checks spatial applicability per script target, preserves persistent interface targets while scene memory remains valid, applies one eligibility gate to strategic and CPU script choices, and reconciles exhausted partial execution from accumulated physical evidence",
}
_VERSION_EXECUTION_PROFILES["V3.3.82-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.81-GCA-Starter"],
    "starter_version": "V3.3.82",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.81-GCA-Starter"]["profile_description"] +
        "; V3.3.82 omits the redundant Evidence references chapter from rendered postmortem Markdown while retaining structured evidence references in postmortem JSON",
}
_VERSION_EXECUTION_PROFILES["V3.3.83-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.82-GCA-Starter"],
    "starter_version": "V3.3.83",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.82-GCA-Starter"]["profile_description"] +
        "; V3.3.83 interrupts failed active scripts at native boundaries, yields ineffective scripts to new strategic recommendations while preserving productive ones, retains unevaluated recommendation queues, retries rejected CPU candidates, preserves original request provenance, and traces CPU UCB and strategic recommendation influence independently",
}
_VERSION_EXECUTION_PROFILES["V3.3.84-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.83-GCA-Starter"],
    "starter_version": "V3.3.84",
    "starter_architecture": "strategic_scripts",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.83-GCA-Starter"]["profile_description"] +
        "; V3.3.84 renames active GCA Starter implementation components by functional responsibility and retains version identifiers only for compatibility formats, selectable prompt profiles, and historical records",
}
_VERSION_EXECUTION_PROFILES["V3.3.85-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.84-GCA-Starter"],
    "starter_version": "V3.3.85",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.84-GCA-Starter"]["profile_description"] +
        "; V3.3.85 treats a visually changed, unclassified screen after a completed lifecycle action as active gameplay by default, while keeping the recovery outcome unconfirmed",
}
_VERSION_EXECUTION_PROFILES["V3.3.86-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.85-GCA-Starter"],
    "starter_version": "V3.3.86",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.85-GCA-Starter"]["profile_description"] +
        "; V3.3.86 final prompt fallback continues from the already compacted text instead of rebuilding oversized history and episode memory",
}
_VERSION_EXECUTION_PROFILES["V3.3.87-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.86-GCA-Starter"],
    "starter_version": "V3.3.87",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.86-GCA-Starter"]["profile_description"] +
        "; V3.3.87 tracks persistent OCR failure-message events, preserves uncertain execution associations without CPU penalties, and redelivers event revisions with original source evidence to strategic requests",
}
_VERSION_EXECUTION_PROFILES["V3.3.88-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.87-GCA-Starter"],
    "starter_version": "V3.3.88",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.87-GCA-Starter"]["profile_description"] +
        "; V3.3.88 iteratively refits the complete strategic fallback prompt against the measured text-token limit, bounding growing memory, execution history and feedback while retaining the current game context and objective evidence",
}
_VERSION_EXECUTION_PROFILES["V3.3.89-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.88-GCA-Starter"],
    "starter_version": "V3.3.89",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.88-GCA-Starter"]["profile_description"] +
        "; V3.3.89 raises the strategic text-only input limit from 2,000 to 3,000 tokens and preserves the existing section-aware fallback below that limit",
}
_VERSION_EXECUTION_PROFILES["V3.3.90-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.89-GCA-Starter"],
    "starter_version": "V3.3.90",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.89-GCA-Starter"]["profile_description"] +
        "; V3.3.90 validates V5 memory and plan fields consistently, rejects normalized keyboard aliases, requires exact script-step evidence correlation and canonical requests, verifies held input and physical parameters conservatively, and counts failed recognition responses with finite score values only",
}
_VERSION_EXECUTION_PROFILES["V3.3.91-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.90-GCA-Starter"],
    "starter_version": "V3.3.91",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.90-GCA-Starter"]["profile_description"] +
        "; V3.3.91 invalidates spatial scripts and prepared strategic requests on context generation changes, releases terminal verification accumulators after attribution, prunes unreferenced request metadata, and bounds unharvested strategic completions to one",
}
_VERSION_EXECUTION_PROFILES["V3.3.92-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.91-GCA-Starter"],
    "starter_version": "V3.3.92",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.91-GCA-Starter"]["profile_description"] +
        "; V3.3.92 recognizes fused lifecycle phrases with a single trailing OCR character error",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.92"}
_VERSION_EXECUTION_PROFILES["V3.3.93-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.92-GCA-Starter"],
    "starter_version": "V3.3.93",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.92-GCA-Starter"]["profile_description"] +
        "; V3.3.93 preserves valid gameplay recommendations when optional indicator records or an episode-memory batch violate their own validation constraints",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.93"}
_VERSION_EXECUTION_PROFILES["V3.3.94-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.93-GCA-Starter"],
    "starter_version": "V3.3.94",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.93-GCA-Starter"]["profile_description"] +
        "; V3.3.94 recognizes a standalone PP-OCR restart label with one trailing glyph error as lifecycle recovery evidence",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.94"}
_VERSION_EXECUTION_PROFILES["V3.3.95-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.94-GCA-Starter"],
    "starter_version": "V3.3.95",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.94-GCA-Starter"]["profile_description"] +
        "; V3.3.95 asks the V5 strategic controller to distinguish the player from targets and track spatial identity across screenshots and executed movement",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.95"}
_VERSION_EXECUTION_PROFILES["V3.3.96-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.95-GCA-Starter"],
    "starter_version": "V3.3.96",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.95-GCA-Starter"]["profile_description"] +
        "; V3.3.96 preserves valid gameplay recommendations and the prior plan when a proposed optional plan exceeds its contract limits",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.96"}
_VERSION_EXECUTION_PROFILES["V3.3.97-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.96-GCA-Starter"],
    "starter_version": "V3.3.97",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.96-GCA-Starter"]["profile_description"] +
        "; V3.3.97 rechecks late PP-OCR recovery results before score attribution and gameplay selection",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.97"}
_VERSION_EXECUTION_PROFILES["V3.3.98-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.97-GCA-Starter"],
    "starter_version": "V3.3.98",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.97-GCA-Starter"]["profile_description"] +
        "; V3.3.98 rejects adjacent labeled values when extracting an unlabeled targeted score crop",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.98"}
_VERSION_EXECUTION_PROFILES["V3.3.99-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.98-GCA-Starter"],
    "starter_version": "V3.3.99",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.98-GCA-Starter"]["profile_description"] +
        "; V3.3.99 requests complete, non-overlapping objective indicator boxes including each current value",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.99"}


def latest_registered_version(agent: str,
                              registry: Mapping[str, Mapping[str, Any]] | None = None) -> str:
    """Return the numerically latest registered profile compatible with agent."""
    profiles = _VERSION_EXECUTION_PROFILES if registry is None else registry
    declared_default = [
        (label, index) for index, (label, profile) in enumerate(profiles.items())
        if profile.get("agent", "hybrid") == agent and
        profile.get("starter_version") == _ACTIVE_STARTER_VERSION.get(agent)
    ]
    if declared_default:
        return max(declared_default,
            key=lambda item: _version_sort_key(item[0], item[1]))[0]
    compatible = [
        (label, index) for index, (label, profile) in enumerate(profiles.items())
        if profile.get("agent", "hybrid") == agent and
        re.match(r"^[vV]?\d+(?:\.\d+)*", str(label))
    ]
    if agent == "gcastarter":
        starter_profiles = [
            (label, index) for label, index in compatible
            if profiles[label].get("version_namespace") == "gcastarter"
        ]
        if starter_profiles:
            compatible = starter_profiles
    if not compatible:
        raise ValueError(f"No registered benchmark version is compatible with agent {agent!r}")
    return max(compatible,
        key=lambda item: _version_sort_key(item[0], item[1]))[0]


def resolve_registered_version(agent: str, requested: str | None = None,
                               registry: Mapping[str, Mapping[str, Any]] | None = None) -> str:
    """Keep explicit labels; otherwise select the latest compatible registry entry."""
    if agent == "gcastarter" and requested in {
            "V4.0.0", "V4.0.1", "V4.0.2", "V4.0.3", "V4.0.4", "V4.0.5",
            "V4.0.6", "V4.0.7", "V4.0.8", "V4.0.9", "V4.0.10", "V4.0.11",
            "V4.0.12", "V4.1.0", "V4.2.0", "V4.2.1", "V4.2.2", "V4.2.3",
            "V4.2.4", "V4.2.5", "V4.2.6", "V4.2.7", "V4.2.8", "V4.2.9",
            "V4.2.10", "V4.2.11", "V4.3.0", "V4.4.0", "V4.5.0", "V4.5.1",
            "V4.5.2", "V4.5.3", "V4.5.4", "V4.5.5", "V4.5.6", "V4.5.7",
            "V4.5.8", "V4.5.9"} and registry is None:
        return f"{requested}-GCA-Starter"
    return str(requested) if requested is not None else latest_registered_version(agent, registry)


def _version_execution_profile(version: Any) -> dict[str, Any]:
    label = str(version or "")
    direct = _VERSION_EXECUTION_PROFILES.get(label)
    if direct is not None:
        return direct
    match = re.fullmatch(r"(V8\.2[abc])-seed\d+", label, re.IGNORECASE)
    if match:
        base = next((key for key in ("V8.2a", "V8.2b", "V8.2c")
                     if key.lower() == match.group(1).lower()), None)
        return _VERSION_EXECUTION_PROFILES.get(base, {}) if base else {}
    return {}


def _objective_initialization_hybrid_options(version: Any) -> dict[str, str]:
    """Profile-scoped options that must reach HybridHarness through the GGA adapter."""
    effort = _version_execution_profile(version).get(
        "objective_initialization_reasoning_effort")
    return ({"objective_initialization_reasoning_effort": str(effort)}
            if effort else {})


def _resolve_starter_gamescaling_max_tokens(args, profile: Mapping[str, Any]) -> int:
    """Keep explicit CLI values while applying the selected Starter profile default."""
    override = getattr(args, "gamescaling_max_tokens", None)
    if override is not None:
        value = int(override)
    else:
        value = int(profile.get("starter_gamescaling_max_tokens", 512))
    if value <= 0:
        raise SystemExit("--gamescaling-max-tokens must be positive")
    return value


def _resolve_version_execution_profile(args, *, selected_ids: tuple[str, ...],
                                       duration_s: float, run_count: int,
                                       base_seed: int) -> str | None:
    """Resolve and validate version-labelled execution settings before gameplay."""
    version = getattr(args, "benchmark_version", None)
    profile = _version_execution_profile(version) or None
    v82_seed_label = re.fullmatch(r"(V8\.2[abc])-seed(\d+)", str(version or ""), re.IGNORECASE)
    if v82_seed_label and base_seed != int(v82_seed_label.group(2)):
        raise SystemExit(f"{version} label requires --seed {v82_seed_label.group(2)}")
    if profile is None and v82_seed_label:
        base_label = next((key for key in ("V8.2a", "V8.2b", "V8.2c")
                           if key.lower() == v82_seed_label.group(1).lower()), None)
        profile = _VERSION_EXECUTION_PROFILES.get(base_label) if base_label else None
    if profile is None:
        _capability_mapping(args)
        return getattr(args, "hybrid_config", None)
    actual_agent = getattr(args, "agent", None) or "hybrid"
    if profile.get("agent") in {"lumine2", "lumine2-cpu", "gamescaling", "gcastarter"}:
        if actual_agent != profile["agent"]:
            raise SystemExit(f"{version} requires agent={profile['agent']}; got {actual_agent!r}")
        args.agent = actual_agent
        return getattr(args, "hybrid_config", None)
    if actual_agent != profile["agent"]:
        raise SystemExit(f"{version} requires agent={profile['agent']}; got {actual_agent!r}")
    args.agent = actual_agent
    configured = getattr(args, "hybrid_config", None)
    if configured not in (None, profile["hybrid_config"]):
        raise SystemExit(f"{version} requires hybrid_config={profile['hybrid_config']}; got {configured!r}")
    args.hybrid_config = profile["hybrid_config"]
    _capability_mapping(args, profile)
    for field, expected in (("model", profile["model"]),
                            ("reasoning_effort", profile["reasoning_effort"])):
        actual = getattr(args, field, None)
        if actual != expected:
            raise SystemExit(f"{version} requires {field}={expected}; got {actual!r}")
    expected_thinking = profile.get("model_thinking", "medium")
    thinking = getattr(args, "model_thinking", None)
    if thinking not in (None, expected_thinking):
        raise SystemExit(f"{version} requires model_thinking={expected_thinking}; got {thinking!r}")
    args.model_thinking = expected_thinking
    mode = getattr(args, "hybrid_response_mode", None)
    if mode not in (None, "strategic", profile["response_mode"]):
        raise SystemExit(f"{version} requires response_mode={profile['response_mode']}; got {mode!r}")
    args.hybrid_response_mode = profile["response_mode"]
    configured_reward_mode = getattr(args, "objective_reward_mode", None)
    expected_reward_mode = profile.get("objective_reward_mode")
    if (expected_reward_mode and configured_reward_mode not in (None, expected_reward_mode) and
            (version != latest_registered_version("hybrid") or profile.get("strict_protocol"))):
        raise SystemExit(f"{version} requires objective_reward_mode={expected_reward_mode}; got {configured_reward_mode!r}")
    args.objective_reward_mode = configured_reward_mode or expected_reward_mode or "disabled"
    expected_runs = int(profile.get("runs", 1))
    # Profile runs define the standard default; explicit --runs may add
    # repetitions for any version without changing the profile's base setup.
    runs_valid = run_count >= expected_runs
    seed_valid = base_seed == int(v82_seed_label.group(2)) if v82_seed_label else base_seed == 67
    duration_valid = (isinstance(duration_s, (int, float)) and not isinstance(duration_s, bool)
        and math.isfinite(float(duration_s)) and duration_s > 0)
    if profile.get("strict_protocol"):
        strict_settings = {
            "tactical_response_mode": profile.get("tactical_response_mode"),
            "tactical_max_image": profile.get("tactical_max_image"),
            "tactical_adaptive_visual_input": profile.get("tactical_adaptive_visual_input"),
        }
        for name, expected_value in strict_settings.items():
            if expected_value is None:
                continue
            actual = getattr(args, name, None)
            if actual is not None and actual != expected_value:
                raise SystemExit(f"{version} requires {name}={expected_value}; got {actual!r}")
            setattr(args, name, expected_value)
        has_ds01 = bool(set(selected_ids).intersection(load_ds01_games()))
        if (not has_ds01 and
                (tuple(selected_ids) != tuple(OFFICIAL_GAME_ORDER) or
                 float(duration_s) != 300.0 or run_count != 1 or base_seed != 67 or
                 getattr(args, "artifact_profile", "lean") != "lean")):
            raise SystemExit(f"{version} requires the four official games, 300 seconds, one run, seed 67, lean artifacts and headless execution")
    if (not duration_valid or not selected_ids
            or not set(selected_ids).issubset(set(OFFICIAL_GAME_ORDER) | set(load_ds01_games()))
            or not runs_valid or not seed_valid or getattr(args, "headless", True) is not True):
        repetition_rule = f"at least {expected_runs}"
        seed_rule = (f"seed {v82_seed_label.group(2)}" if v82_seed_label else "seed 67")
        raise SystemExit(f"{version} requires official games, a positive duration per game, {repetition_rule} run(s), {seed_rule}, headless")
    features = _v51_features(args)
    return profile["hybrid_config"]


def _v51_features(args) -> dict[str, bool]:
    return {
        "temporal_memory": bool(getattr(args, "v51_temporal_memory", True)),
        "strategic_context": bool(getattr(args, "v51_strategic_context", True)),
        "action_effect_adaptation": bool(getattr(args, "v51_action_effect_adaptation", True)),
        "strategic_guidance": bool(getattr(args, "v51_strategic_guidance", True)),
        "macro_execution": bool(getattr(args, "v51_macro_execution", True)),
    }


def _hybrid_profile(model: str, effort: str, endpoint: str | None = None,
                    max_tokens: int | None = None) -> Path:
    """Resolve V3 model IDs through catalog profiles; GPT uses the Codex profile."""
    if model in {"gpt-6-luna", "gpt-6", "gpt-6.1-luna"}:
        target = _model_profile(model, effort)
        resolved = yaml.safe_load(target.read_text(encoding="utf-8"))
        resolved["request_timeout"] = min(float(resolved.get("request_timeout", 180)), 85.0)
    else:
        profile = load_model(model)
        resolved = profile.to_mapping()
    if resolved.get("backend") == "http_chat":
        endpoint = endpoint or os.environ.get(
            f"GCA_{model.upper().replace('-', '_')}_ENDPOINT"
        ) or os.environ.get("GCA_MODEL_ENDPOINT")
        # A catalog profile can point at a provider-specific local server (for
        # example Strata on :8080). Preserve it unless a run/environment override
        # was explicitly supplied. Profiles with only `serve` retain the historical
        # SGLang default.
        endpoint = endpoint or resolved.get("base_url") or resolved.get("endpoint")
        if not endpoint and (resolved.get("serve") or {}).get("engine") == "sglang":
            endpoint = "http://127.0.0.1:30000/v1"
        if endpoint:
            resolved.pop("endpoint", None)
            resolved["base_url"] = endpoint.rstrip("/")
    resolved["request_timeout"] = min(float(resolved.get("request_timeout", 180)), 85.0)
    if max_tokens is not None:
        if max_tokens < 1:
            raise ValueError("model max output tokens must be positive")
        resolved["max_tokens"] = int(max_tokens)
        # A thinking preset may itself carry a token limit. Preserve the explicit
        # run/profile budget regardless of which thinking mode is selected.
        for thinking_options in resolved.get("thinking", {}).values():
            if isinstance(thinking_options, dict) and "max_tokens" in thinking_options:
                thinking_options["max_tokens"] = int(max_tokens)
    cache = PROJECT_ROOT / ".cache" / "model_profiles"
    cache.mkdir(parents=True, exist_ok=True)
    token_suffix = f"-tokens-{int(max_tokens)}" if max_tokens is not None else ""
    target = cache / f"{_slug(model)}-{effort}-hybrid{token_suffix}.yaml"
    target.write_text(yaml.safe_dump(resolved, sort_keys=False), encoding="utf-8")
    return target


SCORE_READ_SCRIPT = r"""({gameId, elapsed}) => {
  const finite = x => typeof x === 'number' && Number.isFinite(x);
  if (gameId === 'off_line' && typeof score === 'number') {
    return {value: Math.floor(score / 10), source: 'window.score'};
  }
  if (gameId === 'blarglike' && window.global && finite(global.gmlplayer_score)) {
    return {value: global.gmlplayer_score, source: 'GameMaker global.gmlplayer_score'};
  }
  if (gameId === 'asteroid_capitalist') {
    const root = globalThis.__gcaAsteroidState;
    if (root) {
      const hits = [];
      const seen = new Set();
      const walk = (obj, path, depth) => {
        if (!obj || (typeof obj !== 'object' && typeof obj !== 'function') || seen.has(obj) || depth > 4) return;
        seen.add(obj);
        for (const key of Object.keys(obj).slice(0, 150)) {
          let value;
          try { value = obj[key]; } catch (_) { continue; }
          const name = `${path}.${key}`;
          if (finite(value) && /score|money|dollar|cash/i.test(key)) hits.push({path:name,value});
          else if (value && typeof value === 'object' && /world|player|state|game|user|session/i.test(key)) walk(value,name,depth+1);
        }
      };
      walk(root, 'state', 0);
      if (hits.length) return {value: Math.max(...hits.map(x => x.value)), source: hits[0].path, candidates:hits};
    }
  }
  if (gameId === 'cavebots') {
    const state = globalThis.__gcaCavebotsEvaluator;
    if (state && finite(state.survival_seconds)) {
      return {
        value: state.survival_seconds,
        source: 'local Go/WASM evaluator: floor(creepBaseLevel / creepsEvolutionRate)',
        battle_id: state.battle_id,
        started: state.started,
        active: state.active,
        victory: state.victory,
        defeat: state.defeat,
        difficulty: state.difficulty,
        creep_base_level: state.creep_base_level,
        evolution_rate: state.evolution_rate,
      };
    }
    return null;
  }
  return null;
}"""


def _write_jsonl(path: Path, event: dict[str, Any]) -> None:
    writer = _TRACE_WRITERS.get(path.parent)
    if writer is not None and writer.artifact_profile == "lean":
        instrumentation_started = time.perf_counter()
        kind = path.stem
        event_type = {
            "observations": "observation.available", "decisions": "agent.decision",
            "actions": "action.execution", "inputs": "input.dispatched",
            "states": "evaluator.score", "macros": "macro.lifecycle",
        }.get(kind, f"artifact.{kind}")
        correlations = {key: event.get(key) for key in (
            "request_id", "proposal_id", "controller_id", "macro_id", "execution_id",
            "observation_id", "decision_index", "step") if event.get(key) is not None}
        payload = event
        if kind in {"model_requests", "model_responses"}:
            payload = {key: value for key, value in event.items()
                if key not in {"request_payload", "serialized_request", "system_prompt",
                               "prompt", "raw_response", "image_parts", "screenshot_references"}}
            if event.get("request_payload") is not None:
                payload["context_summary"] = str(event["request_payload"])[:2000]
            if event.get("screenshot_references"):
                payload["screenshot_frame_ids"] = [item.get("frame_id") for item in
                    event["screenshot_references"] if isinstance(item, dict)]
        elif kind == "decisions":
            keep = {"step", "elapsed_s", "decision_started_monotonic_s",
                "decision_completed_monotonic_s", "inference_latency_s", "decision_latency_s",
                "screenshot_capture_latency_s", "action", "observation_id", "source_frame_id",
                "executed_actions", "usage", "finish_reason", "controller_id", "proposal_valid",
                "assessment", "macro_runtime", "timeout", "error", "selected_execution_mode",
                "decision_phase_latency_s", "observation_processing_s", "materialization_latency_s",
                "decision_phase_monotonic_s", "execution_latency_s", "phase_attribution"}
            payload = {key: value for key, value in event.items() if key in keep}
            hybrid = event.get("hybrid") or {}
            if isinstance(hybrid, dict):
                payload["hybrid"] = {key: hybrid.get(key) for key in (
                    "scene_id", "selected_execution_mode", "lifecycle", "objective_reward_events",
                    "action_effects", "internal_reward_updates", "guidance_effect", "tactical_recommendation",
                    "execution_lifecycle_owner", "decision_phase_latency_s",
                    "decision_phase_monotonic_s", "entity_tracking")
                    if hybrid.get(key) is not None}
            explorer = event.get("explorer") or {}
            if isinstance(explorer, dict):
                payload["explorer"] = {key: explorer.get(key) for key in (
                    "trial_horizon_s", "selected_action_index", "internal_reward_updates",
                    "selected_candidate_id", "selected_trial_id", "recovery_count")
                    if explorer.get(key) is not None}
        writer.record_producer_overhead(time.perf_counter() - instrumentation_started)
        writer.emit(event_type, payload, elapsed_s=event.get("elapsed_s", event.get("t")),
                    correlations=correlations,
                    critical=event_type in {"input.dispatched", "evaluator.score", "action.execution"})
        return
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, allow_nan=False) + "\n")
    if writer is not None and path.name not in {"trace.jsonl", "model_requests.jsonl", "model_responses.jsonl"}:
        kind = path.stem
        event_type = {
            "observations": "observation.available", "decisions": "agent.decision",
            "actions": "action.execution", "inputs": "input.dispatched",
            "states": "evaluator.score", "macros": "macro.lifecycle",
        }.get(kind, f"artifact.{kind}")
        correlations = {key: event.get(key) for key in (
            "request_id", "proposal_id", "controller_id", "macro_id", "execution_id",
            "observation_id", "decision_index", "step") if event.get(key) is not None}
        critical = event_type in {"input.dispatched", "evaluator.score", "action.execution"}
        writer.emit(event_type, event, elapsed_s=event.get("elapsed_s", event.get("t")),
                    correlations=correlations, critical=critical)


def _entity_tracking_trace(harness: HybridHarness) -> dict[str, Any]:
    """Return a compact snapshot of fresh entity evidence and worker health."""
    tracks = harness._current_entity_evidence()
    worker = getattr(harness, "entity_worker", None)
    rows = [{key: row.get(key) for key in (
        "track_id", "entity_type", "semantic_role", "bbox", "centroid", "velocity",
        "confidence", "missed_observations", "observation_id", "source_observation_id",
        "frame_id", "captured_at_monotonic_s", "freshness_s", "episode_id", "scene_id",
        "detector_revision", "coordinate_space") if key in row} for row in tracks[:32]]
    worker_metrics = (worker.performance_snapshot()
        if worker is not None and callable(getattr(worker, "performance_snapshot", None))
        else None)
    detector_rows = []
    for description in getattr(harness, "visual_entity_descriptions", ()):
        tracker = getattr(harness, "visual_entity_trackers", {}).get(description.entity_type)
        detector_rows.append({
            "entity_type": description.entity_type,
            "semantic_role": description.semantic_role,
            "recognition_method": description.recognition_method,
            "search_region": description.region,
            "template_region": description.template_region,
            "template_threshold": description.template_threshold,
            "shape": description.shape,
            "min_area": description.min_area,
            "max_area": description.max_area,
            "applicable_scenes": list(description.applicable_scenes),
            "applicable_lifecycle_states": list(description.applicable_lifecycle_states),
            "revision": getattr(harness, "_entity_detector_revisions", {}).get(
                description.entity_type),
            "track_count": len(getattr(tracker, "tracks", {})) if tracker is not None else 0,
            "search_pending": bool(getattr(tracker, "has_pending_search", False))
                if tracker is not None else False,
        })
    return {"track_count": len(rows), "tracks": rows, "worker": worker_metrics,
            "detectors": detector_rows}


def _record_abti_functional_debug_transition(trace_writer, capture, observation_id: str,
        elapsed_s: float, trace: Mapping[str, Any], decision, action: Any,
        previous_signatures: dict[str, str], queue_evidence: Callable[..., Any],
        execution_feedback: Any = None) -> dict[str, str]:
    """Record changed functional snapshots for any harness and artifact profile."""
    def encode(value: Any) -> str:
        return json.dumps(value, sort_keys=True, ensure_ascii=False, default=str,
            separators=(",", ":"))

    def point(row: Mapping[str, Any]):
        value = row.get("centroid_viewport_px") or row.get("centroid") or row.get("position")
        if isinstance(value, (list, tuple)) and len(value) >= 2:
            try:
                return [round(float(value[0]) / 8), round(float(value[1]) / 8)]
            except (TypeError, ValueError):
                return None
        box = row.get("bbox")
        if isinstance(box, (list, tuple)) and len(box) >= 4:
            try:
                return [round((float(box[0]) + float(box[2]) / 2) / 8),
                        round((float(box[1]) + float(box[3]) / 2) / 8)]
            except (TypeError, ValueError):
                return None
        return None

    trace = trace if isinstance(trace, Mapping) else {}
    snapshots: dict[str, Any] = {}
    objective = trace.get("current_objective") or trace.get("objective") or trace.get("current_objective_id")
    if objective is not None:
        snapshots["G1"] = {"objective": objective,
            "objective_id": trace.get("current_objective_id")}

    lifecycle = trace.get("lifecycle") if isinstance(trace.get("lifecycle"), Mapping) else {}
    tracking = trace.get("entity_tracking") or {}
    if isinstance(tracking, Mapping):
        tracks = tracking.get("tracks") or tracking.get("entities") or []
    elif isinstance(tracking, list):
        tracks = tracking
    else:
        tracks = []
    relevant = []
    player = None
    for row in tracks[:32] if isinstance(tracks, list) else []:
        if not isinstance(row, Mapping):
            continue
        role = str(row.get("semantic_role") or row.get("entity_type") or "unknown")
        role_lower = role.lower()
        velocity = row.get("velocity")
        if isinstance(velocity, (list, tuple)):
            try:
                velocity = [round(float(value), 1) for value in velocity[:2]]
            except (TypeError, ValueError):
                velocity = None
        confidence = row.get("confidence")
        if isinstance(confidence, (int, float)):
            confidence = round(float(confidence), 2)
        item = {"track_id": row.get("track_id"), "role": role,
            "state": row.get("state") or row.get("status"), "position_bucket": point(row),
            "velocity": velocity, "confidence": confidence,
            "health": row.get("health"), "resource_state": row.get("resource_state"),
            "threat_level": row.get("threat_level")}
        if role_lower in {"player", "avatar", "player_character"}:
            player = item
        if any(token in role_lower for token in
                ("player", "avatar", "enemy", "monster", "threat", "projectile", "resource",
                 "foe", "creep", "npc", "collectible", "pickup", "powerup", "objective", "hazard",
                 "exit", "door", "goal", "target")):
            relevant.append(item)
    if lifecycle or tracking or trace.get("spatial_state"):
        player_bucket = player.get("position_bucket") if isinstance(player, Mapping) else None
        for entity in relevant:
            position_bucket = entity.get("position_bucket")
            if player_bucket and position_bucket and entity is not player:
                entity["relative_to_player_bucket"] = [
                    position_bucket[index] - player_bucket[index] for index in range(2)]
        snapshots["G2"] = {"lifecycle": lifecycle.get("state"),
            "player": player or trace.get("player_state"),
            "entities": sorted(relevant, key=lambda row: str(row.get("track_id") or row.get("role"))),
            "spatial_state": trace.get("spatial_state"),
            "scene_changed": trace.get("scene_changed")}

    guidance = trace.get("guidance_effect") if isinstance(trace.get("guidance_effect"), Mapping) else {}
    rationale = (trace.get("selection_rationale") or trace.get("decision_rationale") or
        trace.get("response_reason") or guidance.get("reason") or guidance.get("rationale"))
    intended_effect = (trace.get("selected_expected_effect") or trace.get("expected_effect") or
        trace.get("intended_effect") or guidance.get("expected_effect") or guidance.get("effect"))
    mode = trace.get("selected_execution_mode") or getattr(decision, "selected_execution_mode", None)
    if decision is not None or action is not None or intended_effect is not None or rationale is not None:
        snapshots["G3"] = {"action": action, "mode": mode,
            "intended_effect": intended_effect, "selection_rationale": rationale,
            "candidate_id": trace.get("selected_candidate_id") or trace.get("cpu_candidate_id"),
            "strongest_alternative": trace.get("strongest_alternative"),
            "decision_state": "no_action_selected" if action is None else "action_selected"}

    execution = execution_feedback
    if isinstance(execution_feedback, Mapping):
        execution = {"actions": execution_feedback.get("actions"),
            "errors": execution_feedback.get("errors"),
            "interrupted": execution_feedback.get("interrupted"),
            "execution_id": execution_feedback.get("execution_id")}
    no_action_selected = decision is not None and action is None
    if execution is not None or trace.get("execution_lifecycle_owner") or no_action_selected:
        snapshots["G4"] = {"execution_feedback": execution,
            "execution_owner": trace.get("execution_lifecycle_owner"),
            "dispatch_state": "no_action_selected" if no_action_selected else "action_or_feedback_recorded"}

    rewards = trace.get("objective_reward_events") or trace.get("objective_progress")
    if rewards:
        snapshots["G5"] = {"progress_or_rewards": rewards}
    learning = trace.get("internal_reward_updates") or trace.get("objective_reward_learning_updates")
    learned = trace.get("learned_mechanics") or trace.get("learned_penalty_effect")
    if learning or learned:
        snapshots["G6"] = {"learning_updates": learning, "learned_knowledge": learned}

    signatures = {group: encode(snapshot) for group, snapshot in snapshots.items()}
    changed = [group for group, signature in signatures.items()
        if previous_signatures.get(group) != signature]
    previous_signatures.update(signatures)
    if not changed:
        return previous_signatures
    reason = "abti_debug_functional:" + "+".join(changed)
    queue_evidence(capture, observation_id, reason)
    summaries = {"G1": "objective understanding changed", "G2": "game state changed",
        "G3": "selected behaviour changed", "G4": "execution state changed",
        "G5": "objective progress changed", "G6": "learning state changed"}
    trace_writer.emit("abti.functional_transition", {
        "groups": changed, "signatures": {group: signatures[group] for group in changed},
        "snapshots": {group: snapshots[group] for group in changed},
        "summaries": {group: summaries[group] for group in changed}, "action": action,
    }, elapsed_s=elapsed_s, correlations={"observation_id": observation_id}, critical=True)
    return previous_signatures


def _screenshot_reference(episode_dir: Path, value: Any) -> dict[str, Any] | None:
    if not isinstance(value, dict) or not value.get("path"):
        return None
    source = Path(str(value["path"]))
    if not source.is_file():
        return {**value, "path": None, "available": False}
    target = episode_dir / "screenshots" / source.name
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        try:
            os.link(source, target)
        except OSError:
            shutil.copyfile(source, target)
    return {**value, "path": str(target.relative_to(episode_dir)), "available": True}


def _score_improves(current: float | None, candidate: float, direction: str) -> bool:
    if not math.isfinite(candidate):
        return False
    if current is None:
        return True
    return candidate < current if direction == "minimize" else candidate > current


def _prepare_game_directory(game_id: str, source: Path) -> Path:
    """Serve a patched copy only where a public bundle exposes a useful closure."""
    if game_id not in {"asteroid_capitalist", "cavebots"}:
        return source
    target = Path(__file__).resolve().parents[1] / ".cache" / "gga_runtime" / game_id
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
    if game_id == "asteroid_capitalist":
        app = source / "app.js"
        original = app.read_text(encoding="utf-8")
        anchor = "x.game=Et,x.app=Ct"
        if original.count(anchor) != 1:
            raise RuntimeError("Asteroid Capitalist score hook no longer matches the pinned app.js build")
        patched = original.replace(anchor, anchor + ",globalThis.__gcaAsteroidState=x", 1)
        (target / "app.js").write_text(patched, encoding="utf-8")
    else:
        instrumentation = source / "local_evaluator"
        # Keep build inputs out of the served game directory; only the runtime copy
        # at the expected main.wasm path is reachable by the browser.
        evaluator_copy = target / "local_evaluator"
        if evaluator_copy.exists():
            shutil.rmtree(evaluator_copy)
        for name in ("main.wasm", "wasm_exec.js"):
            artifact = instrumentation / name
            if not artifact.is_file():
                raise RuntimeError(
                    f"Cavebots local evaluator artifact missing: {artifact}; "
                    "build it with tools/cavebots/build_local.sh"
                )
            shutil.copy2(artifact, target / name)
    return target


def _adapt_gga_actions(game_id: str, actions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep Cavebots taps down long enough for its frame-polled Go input loop."""
    if game_id != "cavebots":
        return actions
    adapted: list[dict[str, Any]] = []
    for action in actions:
        if action.get("action") != "click":
            adapted.append(action)
            continue
        click_hold = dict(action)
        click_hold["action"] = "click_hold"
        try:
            duration = float(click_hold.get("duration", 0.2))
        except (TypeError, ValueError):
            duration = 0.2
        click_hold["duration"] = max(0.2, duration)
        adapted.append(click_hold)
    return adapted


def _find_visible_play_target(image_data: bytes, *, executable: str,
                              viewport: tuple[int, int]) -> dict[str, Any] | None:
    """Find the visible PLAY label in a screenshot and map its box to viewport pixels."""
    from io import BytesIO
    from PIL import Image, ImageEnhance, ImageOps

    with Image.open(BytesIO(image_data)) as opened:
        image = opened.convert("RGB")
    image_width, image_height = image.size
    crop_box = (round(image_width * .275), round(image_height * .29),
                round(image_width * .725), round(image_height * .74))
    crop = image.crop(crop_box).resize(
        (max(1, (crop_box[2] - crop_box[0]) * 2),
         max(1, (crop_box[3] - crop_box[1]) * 2)),
        Image.Resampling.BICUBIC)
    crop = ImageEnhance.Contrast(ImageOps.grayscale(crop)).enhance(3.0)
    buffer = BytesIO()
    crop.save(buffer, format="PNG")
    result = subprocess.run(
        [executable, "stdin", "stdout", "--psm", "6", "-c", "tessedit_create_tsv=1"],
        input=buffer.getvalue(), capture_output=True, timeout=2.0, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Tesseract could not read the startup screenshot: "
                           f"{result.stderr.decode('utf-8', errors='replace')[-500:]}")
    # Tesseract TSV places recognized text in the final field without CSV
    # escaping. OCR can emit literal quotes (and even newlines) in that field;
    # the default CSV dialect treats those as structural quotes and merges
    # subsequent rows, hiding valid words such as PLAY. TSV has no quoting
    # contract here, so parse it with quoting disabled.
    rows = csv.DictReader(
        result.stdout.decode("utf-8", errors="replace").splitlines(),
        delimiter="\t", quoting=csv.QUOTE_NONE,
    )
    for row in rows:
        if str(row.get("text", "")).strip().casefold() != "play":
            continue
        try:
            confidence = float(row.get("conf", -1))
            left, top = float(row["left"]), float(row["top"])
            width, height = float(row["width"]), float(row["height"])
        except (TypeError, ValueError, KeyError):
            continue
        if confidence < 40 or width <= 0 or height <= 0:
            continue
        # The screenshot is mapped to CSS viewport coordinates, then the
        # magnified crop's word box is mapped back to original screenshot pixels.
        scale = 2.0
        x_image = crop_box[0] + (left + width / 2) / scale
        y_image = crop_box[1] + (top + height / 2) / scale
        x_view = x_image * viewport[0] / image_width
        y_view = y_image * viewport[1] / image_height
        return {"text": "PLAY", "confidence": confidence,
                "box_image_px": [crop_box[0] + left / scale,
                    crop_box[1] + top / scale, width / scale, height / scale],
                "center_viewport_px": [round(x_view, 2), round(y_view, 2)],
                "image_size": [image_width, image_height],
                "viewport_size": [viewport[0], viewport[1]]}
    return None


async def _initialize_f02_cavebots_ui(page, *, controls: RoleControls,
                                      episode_dir: Path,
                                      browser_errors: list[str]) -> dict[str, Any]:
    """Initialize Cavebots through the visible public PLAY control before timing."""
    diag_dir = episode_dir / "startup_diagnostics"
    await asyncio.to_thread(diag_dir.mkdir, parents=True, exist_ok=True)
    diagnostics: dict[str, Any] = {
        "source": "test_only_public_ui_setup", "game_id": "cavebots",
        "input_excluded_from_agent_metrics": True, "screenshots": {},
        "physical_input_events": [], "browser_input_acknowledgements": [],
        "browser_errors_before": list(browser_errors),
    }

    async def screenshot(label: str) -> bytes:
        request_started = time.monotonic()
        data = await page.screenshot(type="jpeg", quality=92, full_page=False)
        completed = time.monotonic()
        path = diag_dir / f"{label}.jpg"
        await asyncio.to_thread(path.write_bytes, data)
        diagnostics["screenshots"][label] = {
            "path": str(path.relative_to(episode_dir)),
            "capture_started_monotonic_s": request_started,
            "capture_completed_monotonic_s": completed,
            "fresh": True,
        }
        return data

    try:
        await page.wait_for_function(
            "() => !!window.__gcaCavebotsEvaluator", timeout=15_000)
        diagnostics["game_ready_monotonic_s"] = time.monotonic()
        await page.bring_to_front()
        await page.evaluate("""() => {
          try { window.focus(); document.body.focus(); } catch (_) {}
          window.__gcaStartupInputAcks = [];
          for (const name of ['mousemove','mousedown','mouseup','click']) {
            document.addEventListener(name, event => {
              const canvas = document.querySelector('canvas');
              const rect = canvas ? canvas.getBoundingClientRect() : null;
              window.__gcaStartupInputAcks.push({type:name, x:event.clientX,
                y:event.clientY, button:event.button, trusted:event.isTrusted,
                target:event.target?.tagName || null,
                targetIsCanvas:!!canvas && event.target === canvas,
                canvasRect:rect ? {x:rect.x,y:rect.y,width:rect.width,height:rect.height}:null,
                eventTimeMs:event.timeStamp});
            }, true);
          }
        }""")
        page_state = await page.evaluate("""() => ({focused:document.hasFocus(),
          viewport:{width:innerWidth,height:innerHeight},
          canvas:(()=>{const c=document.querySelector('canvas'); if(!c)return null;
            const r=c.getBoundingClientRect(); return {x:r.x,y:r.y,width:r.width,height:r.height};})()})""")
        diagnostics["browser_state_before"] = page_state
        if not page_state.get("focused"):
            raise RuntimeError("Cavebots page did not acquire browser focus")
        canvas = page_state.get("canvas")
        if not isinstance(canvas, dict) or canvas.get("width", 0) <= 0 or canvas.get("height", 0) <= 0:
            raise RuntimeError("Cavebots canvas geometry is unavailable")
        before_score = await page.evaluate(SCORE_READ_SCRIPT,
            {"gameId": "cavebots", "elapsed": 0})
        diagnostics["evaluator_before"] = before_score
        if before_score.get("started") or before_score.get("active"):
            raise RuntimeError("Cavebots was not on its title screen before the test click")

        before_image = await screenshot("before")
        tesseract = shutil.which("tesseract")
        if not tesseract:
            raise RuntimeError("Tesseract is not available on the GCA runtime PATH")
        diagnostics["tesseract_executable"] = tesseract
        title_ocr = await asyncio.to_thread(_ocr_image, diag_dir / "before.jpg", tesseract)
        diagnostics["title_ocr"] = title_ocr[:1000]
        target = await asyncio.to_thread(_find_visible_play_target, before_image,
            executable=tesseract, viewport=(int(page_state["viewport"]["width"]),
                                            int(page_state["viewport"]["height"])))
        diagnostics["visible_play_control"] = target
        if target is None:
            raise RuntimeError("Tesseract did not find PLAY in the current Cavebots screenshot")
        x, y = target["center_viewport_px"]
        if not (canvas["x"] <= x <= canvas["x"] + canvas["width"] and
                canvas["y"] <= y <= canvas["y"] + canvas["height"]):
            raise RuntimeError("OCR-derived PLAY target lies outside the current canvas")
        diagnostics["requested_action"] = {
            "action": "click_hold", "button": "left", "x": x, "y": y,
            "coordinate_space": "viewport_pixels", "duration_s": 0.2,
            "source": "Tesseract PLAY word box in current screenshot"}

        def record_setup_input(event: dict[str, Any]) -> None:
            diagnostics["physical_input_events"].append({
                **event, "dispatch_monotonic_s": time.monotonic()})

        setup_executor = ActionExecutor(page, controls, on_input=record_setup_input)
        adapted = _adapt_gga_actions("cavebots", [{"action": "click", "x": x, "y": y}])
        if not adapted or adapted[0].get("action") != "click_hold" or adapted[0].get("duration") != .2:
            raise RuntimeError("Cavebots PLAY click did not receive the 200 ms runtime adaptation")
        diagnostics["adapted_action"] = dict(adapted[0])
        action_task = asyncio.create_task(setup_executor.execute(adapted[0]))
        wait_deadline = time.monotonic() + 2.0
        while not action_task.done() and not any(
                event.get("event") == "mousedown" for event in diagnostics["physical_input_events"]):
            if time.monotonic() >= wait_deadline:
                action_task.cancel()
                raise RuntimeError("PLAY click produced no acknowledged physical mouse-down")
            await asyncio.sleep(.005)
        if any(event.get("event") == "mousedown" for event in diagnostics["physical_input_events"]):
            await screenshot("during")
        await action_task
        after_image = await screenshot("after_click")
        diagnostics["browser_input_acknowledgements"] = await page.evaluate(
            "() => (window.__gcaStartupInputAcks || []).slice()")
        diagnostics["screen_pixel_difference"] = await asyncio.to_thread(
            _image_difference_fraction, before_image, after_image)

        verify_deadline = time.monotonic() + 5.0
        last_verify_s = time.monotonic()
        verify_number = 0
        latest_score = before_score
        while time.monotonic() < verify_deadline:
            latest_score = await page.evaluate(SCORE_READ_SCRIPT,
                {"gameId": "cavebots", "elapsed": 0})
            if latest_score.get("started") and latest_score.get("active") and \
                    int(latest_score.get("battle_id", 0)) > 0:
                break
            await page.wait_for_timeout(100)
            if time.monotonic() - last_verify_s >= .4:
                verify_number += 1
                await screenshot(f"verify_{verify_number:02d}")
                last_verify_s = time.monotonic()
        diagnostics["evaluator_after"] = latest_score
        diagnostics["battle_started_monotonic_s"] = time.monotonic() if latest_score.get("started") else None
        if not latest_score.get("started") or not latest_score.get("active") or \
                int(latest_score.get("battle_id", 0)) <= 0:
            raise RuntimeError("Cavebots did not confirm battle startup after the PLAY click")
        confirmed_image = await screenshot("battle_confirmed")
        diagnostics["screen_pixel_difference_to_battle"] = await asyncio.to_thread(
            _image_difference_fraction, before_image, confirmed_image)
        if diagnostics["screen_pixel_difference_to_battle"] < .01:
            raise RuntimeError("Evaluator reported a battle, but the fresh screenshot did not visibly transition")
        diagnostics["success"] = True
    except Exception as exc:
        diagnostics["success"] = False
        diagnostics["error"] = f"{type(exc).__name__}: {exc}"
        if not diagnostics["screenshots"].get("after_failure"):
            try:
                await screenshot("after_failure")
            except Exception as screenshot_exc:
                diagnostics["failure_screenshot_error"] = (
                    f"{type(screenshot_exc).__name__}: {screenshot_exc}")
                LOGGER.warning("Could not capture startup failure screenshot: %s",
                               diagnostics["failure_screenshot_error"], exc_info=True)
    diagnostics["browser_errors_after"] = list(browser_errors)
    diagnostics["browser_errors_new"] = diagnostics["browser_errors_after"][
        len(diagnostics["browser_errors_before"]):]
    diagnostics["completed_monotonic_s"] = time.monotonic()
    manifest = diag_dir / "startup_diagnostics.json"
    await asyncio.to_thread(manifest.write_text, json.dumps(diagnostics, indent=2, default=str))
    return diagnostics


def _image_difference_fraction(first: bytes, second: bytes) -> float:
    from io import BytesIO
    from PIL import Image, ImageChops, ImageStat
    with Image.open(BytesIO(first)) as left, Image.open(BytesIO(second)) as right:
        left = left.convert("RGB")
        right = right.convert("RGB").resize(left.size)
        mean = ImageStat.Stat(ImageChops.difference(left, right)).mean
    return sum(mean) / (3.0 * 255.0)


def _adapt_compiled_macro(game_id: str, program: CompiledActionProgram,
                          *, max_horizon_s: float = 5.0) -> CompiledActionProgram:
    """Apply the ordinary GGA input adaptation and enforce its real time budget."""
    actions = _adapt_gga_actions(game_id, [dict(action) for action in program.actions])
    duration_s = 0.0
    for action in actions:
        if action.get("action") == "key_chunk":
            duration_s += sum(float(step.get("duration", 0.0))
                              for step in action.get("steps", ()))
        else:
            duration_s += float(action.get("duration", 0.0))
    duration_s = round(duration_s, 6)
    if duration_s > max_horizon_s:
        raise ValueError(
            f"adapted macro duration {duration_s:.3f}s exceeds {max_horizon_s:.3f}s horizon")
    return replace(program, actions=tuple(actions), duration_s=duration_s)


def _adapt_and_validate_macro(
    harness: HybridHarness,
    proposal,
    program: CompiledActionProgram,
    *,
    game_id: str,
    max_horizon_s: float,
    validate_action: Callable[[list[dict[str, Any]]], list[dict[str, Any]]],
) -> CompiledActionProgram:
    """Complete runtime adaptation and validation before recording compile success."""
    try:
        adapted = _adapt_compiled_macro(game_id, program, max_horizon_s=max_horizon_s)
        validated = tuple(validate_action([action])[0] for action in adapted.actions)
    except (TypeError, ValueError) as exc:
        harness._record_runtime_macro_compilation(proposal, success=False, reason=str(exc))
        raise
    adapted = replace(adapted, actions=validated)
    harness._record_runtime_macro_compilation(proposal, success=True)
    return adapted


def _validated_cpu_macro_fallback(harness: HybridHarness, game_id: str,
                                  validate_action: Callable[[list[dict[str, Any]]], list[dict[str, Any]]]
                                  ) -> list[dict[str, Any]]:
    """Return the preselected CPU action when a macro fails runtime checks."""
    trace = getattr(harness, "last_trace", {})
    action = trace.get("cpu_action") if isinstance(trace, dict) else None
    if not isinstance(action, dict):
        return []
    return validate_action(_adapt_gga_actions(game_id, [action]))


def _macro_scene_transitioned(source_scene_id: str | None,
                             current_scene_id: str | None) -> bool:
    """Scene identity, not ordinary frame difference, protects a running macro."""
    return source_scene_id is not None and current_scene_id is not None and source_scene_id != current_scene_id


def _observation_events(inputs: list[dict[str, Any]], executions: list[dict[str, Any]],
                        capture_start: float, *,
                        running_context: dict[str, dict[str, Any]] | None = None
                        ) -> tuple[tuple[dict[str, Any], ...], list[dict[str, Any]]]:
    """Consume only input and execution evidence available before capture begins."""
    ready_inputs = [event for event in inputs
                    if event.get("input_dispatch_monotonic_s", float("inf")) < capture_start]
    inputs[:] = [event for event in inputs if event not in ready_inputs]
    input_ids = {event.get("execution_id") for event in ready_inputs}
    if running_context is not None:
        for event in executions:
            if event.get("state") == "running" and event.get("execution_id"):
                running_context[event["execution_id"]] = event
    terminal_ids = {event.get("execution_id") for event in executions
                    if event.get("state") in {"completed", "failed", "cancelled"} and
                    event.get("completed_at_monotonic_s", float("inf")) < capture_start}
    ready_executions = []
    pending = []
    for event in executions:
        timestamp = event.get("completed_at_monotonic_s", event.get("started_at_monotonic_s",
                    event.get("scheduled_at_monotonic_s", event.get("observed_at_monotonic_s", float("inf")))))
        if timestamp < capture_start and (event.get("execution_id") in input_ids or
                                           event.get("execution_id") in terminal_ids):
            ready_executions.append(event)
        else:
            pending.append(event)
    executions[:] = pending
    if running_context is not None:
        represented = {event.get("execution_id") for event in ready_executions}
        for execution_id in input_ids - represented:
            if execution_id in running_context:
                ready_executions.append(running_context[execution_id])
        for execution_id in terminal_ids:
            running_context.pop(execution_id, None)
    return tuple(ready_inputs), ready_executions


def _confirmed_pair_execution_ids(pre_action_observation_id: str,
                                  input_events: tuple[dict[str, Any], ...] | list[dict[str, Any]]) -> list[str]:
    """Return physical dispatches explicitly sourced from a sampled decision."""
    return list(dict.fromkeys(str(event["execution_id"]) for event in input_events
        if isinstance(event, dict) and event.get("execution_id") and
        event.get("source_observation_id") == pre_action_observation_id and
        event.get("input_dispatch_monotonic_s") is not None))


def _record_macro_input_dispatch(harness: HybridHarness, proposal: Any,
                                 macro_id: str, context: dict[str, Any]) -> None:
    if proposal is None or context.get("parent_execution_id") != macro_id:
        return
    if any(item.get("macro_id") == macro_id and item.get("state") == "input_dispatched"
           for item in harness.metrics["macro_events"]):
        return
    harness.metrics["macro_events"].append({
        "macro_id": macro_id, "proposal_id": proposal.proposal_id,
        "controller_id": getattr(proposal, "controller_id", None) or harness.controller_id,
        "execution_owner": f"macro:{macro_id}", "state": "input_dispatched",
        "execution_id": context.get("execution_id"),
    })
    event = next((item for item in reversed(harness.metrics["response_mode_events"])
                  if item.get("proposal_id") == proposal.proposal_id), None)
    if event is not None and event.get("executed_mode") is None:
        harness._record_macro_selection(proposal, mode="macro",
            execution_owner=f"macro:{macro_id}", executed=True)


def _macro_completion_status(*, errors: bool, horizon_reached: bool,
                             completed_actions: int, total_actions: int,
                             interrupted: bool = False) -> str:
    if interrupted:
        return "interrupted"
    if errors:
        return "execution_failed"
    if completed_actions == total_actions:
        return "completed"
    return "horizon_exhausted" if horizon_reached else "execution_failed"


class _MacroTargetValidationError(RuntimeError):
    """Raised when a coordinate target cannot be verified before dispatch."""


def _latest_observation(observation: HarnessObservation | None,
                        frames: deque[ObservationFrame]) -> HarnessObservation | None:
    if observation is None:
        return None
    if frames and frames[-1].t > observation.t:
        frame = frames[-1]
        return replace(observation, t=frame.t, captured_at_monotonic_s=frame.captured_at_monotonic_s,
                       capture_completed_monotonic_s=frame.capture_completed_monotonic_s,
                       screenshot_path=frame.screenshot_path, screenshot_archive_path=frame.screenshot_path)
    return observation


async def _wait_for_post_action_observation(
    get_latest: Callable[[], HarnessObservation | None],
    frames: deque[ObservationFrame],
    updated: asyncio.Event,
    *, after_monotonic_s: float,
) -> HarnessObservation:
    """Wait inside the macro execution budget until a newer image is persisted."""
    while True:
        updated.clear()
        observation = _latest_observation(get_latest(), frames)
        if (observation is not None and observation.captured_at_monotonic_s is not None and
                observation.captured_at_monotonic_s > after_monotonic_s):
            return observation
        await updated.wait()


def _game_context(game, seed: int, action_contract) -> HarnessContext:
    # These profiles are transcribed from the public GGA game instructions in
    # games.json. Lifecycle inputs are valid for model programs but omitted from
    # ordinary CPU exploration so restarts are deliberate.
    profiles = {
        "asteroid_capitalist": ({"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "w", "a", "s", "d"}, {}, set(), True),
        "blarglike": ({"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "r"},
                       {key: "discrete" for key in ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight")}, {"r"}, False),
        "cavebots": ({"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "q", "w", "e", "r"},
                     {**{key: "continuous" for key in ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight")},
                      **{key: "discrete" for key in ("q", "w", "e", "r")}}, set(), True),
        "off_line": ({"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"},
                     {key: "continuous" for key in ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight")}, {"Space"}, False),
    }
    allowed, semantics, lifecycle, mouse = profiles[game.game_id]
    controls = RoleControls(allowed_keys=allowed, hold_duration=0.2, allow_clicks=mouse,
                            input_semantics=semantics, lifecycle_keys=lifecycle)
    definition = GameDefinition(
        game_name=game.game_id,
        game_rules=game.description,
        game_roles=[PlayerRole(
            name="player",
            controls=controls,
            context=RoleContext(
                role_description="Use only the rendered game screen, the public brief, and recent frames.",
                control_notes=game.controls,
            ),
        )],
        width=game.width,
        height=game.height,
    )
    prompt = (
        f"Official public GGA practice game: {game.title} ({game.genre}).\n"
        f"Goal: {game.description}\nControls: {game.controls}\n"
        "The game runs in real time at 20 FPS. Decisions align to a grid every four "
        "frames (200 ms); your action takes effect at a grid point after it is returned. "
        "An action duration is in seconds and cannot exceed 10 seconds. A reply has a "
        "90-second deadline.\n"
        "The game runs continuously while you reason. Choose a useful keyboard or mouse action; "
        "include a duration in seconds when an input should be held."
    )
    return HarnessContext(
        game_id=game.game_id,
        game=definition,
        task=PublicTaskInstructions(task_prompt=prompt),
        action_contract=action_contract,
        seed=seed,
    )


async def _until_boundary(started: float, now: float | None = None) -> None:
    current = time.monotonic() if now is None else now
    elapsed = current - started
    boundary = next_decision_boundary(elapsed)
    await asyncio.sleep(max(0.0, started + boundary - current))


def _decision_tick(elapsed_s: float, previous_tick: int) -> tuple[int, int]:
    """Return the observed decision tick and the number skipped since the prior tick."""
    tick = max(1, round(elapsed_s / GGA_DECISION_INTERVAL_S))
    return tick, max(0, tick - previous_tick - 1) if previous_tick else 0


def _input_control_identity(event: dict[str, Any]) -> str | None:
    """Normalize key and mouse down/up identities for held-input accounting."""
    kind = str(event.get("event", ""))
    if kind in {"keydown", "keyup"}:
        key = event.get("key")
        return f"key:{key}" if key else None
    if kind in {"mousedown", "mouseup"}:
        button = event.get("button_name")
        if not button:
            raw = event.get("button", 0)
            button = {0: "left", 1: "middle", 2: "right"}.get(raw, str(raw))
        return f"mouse:{button}"
    return None


def cpu_fallback_frequency(cpu_fallback_decisions: int, episode_decisions: int) -> float:
    """Share of episode decision ticks executed by the autonomous CPU explorer."""
    return round(max(0, cpu_fallback_decisions) / max(1, episode_decisions), 6)


def same_owned_held_action(action: dict[str, Any], executor: ActionExecutor,
                           held_execution: dict[str, Any], controller_id: str) -> bool:
    """Skip a redundant set_keys only when executor state and ownership both agree."""
    if action.get("action") != "set_keys":
        return False
    normalized = executor._parse_action(action)
    return bool(normalized and set(normalized.get("keys", ())) == executor._pressed_keys
                and held_execution.get("controller_id") == controller_id)


def same_running_cpu_execution(action: dict[str, Any], execution_context: Mapping[str, Any],
                               *, controller_id: str, candidate_id: str | None,
                               trial_id: str | None,
                               urgent_interruption: bool = False) -> bool:
    """Whether a running physical action still belongs to this CPU trial.

    Decision cadence is independent of command duration: a fresh decision that
    retains the same candidate and trial must not cancel its in-flight command.
    """
    if (urgent_interruption or execution_context.get("state") != "running" or not trial_id or
            execution_context.get("controller_id") != controller_id or
            execution_context.get("candidate_id") != candidate_id or
            execution_context.get("trial_id") != trial_id):
        return False
    current = execution_context.get("action")
    if not isinstance(current, Mapping):
        return False
    keys = ("action", "key", "keys", "duration", "x", "y", "button", "button_name")
    def identity(value: Mapping[str, Any]) -> tuple[Any, ...]:
        return tuple((key, tuple(sorted(value.get(key) or ())) if key == "keys" else value.get(key))
                     for key in keys if key in value)
    return identity(action) == identity(current)


def should_defer_finite_cpu_action(execution_context: Mapping[str, Any], *,
                                   cpu_controller_id: str, proposed_controller_id: str,
                                   execution_active: bool, urgent_interruption: bool) -> bool:
    """Keep a same-owner finite command alive until it completes unless urgency wins."""
    action = execution_context.get("action")
    return bool(execution_active and not urgent_interruption and
        execution_context.get("state") == "running" and
        execution_context.get("controller_id") == cpu_controller_id == proposed_controller_id and
        isinstance(action, Mapping) and action.get("action") != "set_keys")


def input_event_confirms_action_dispatch(action: Mapping[str, Any] | None,
                                        event: Mapping[str, Any]) -> bool:
    """Match the first physical event that actually begins a high-level action."""
    kind = str((action or {}).get("action", ""))
    event_kind = str(event.get("event", ""))
    from harnesses.actions import normalize_key
    def canonical_key(value: Any) -> str | None:
        if isinstance(value, str) and value.isspace():
            return "Space"
        return normalize_key(str(value)) if value is not None else None
    if kind in {"press_key", "press_keys", "key_chunk"}:
        if event_kind != "keydown":
            return False
        if kind == "press_key":
            requested = ((action or {}).get("key"),)
        elif kind == "key_chunk":
            steps = (action or {}).get("steps") or (action or {}).get("chunk") or ()
            first_step = next((step for step in steps if isinstance(step, Mapping)), {})
            requested = tuple(first_step.get("keys", ()))
        else:
            requested = tuple((action or {}).get("keys", ()))
        actual = canonical_key(event.get("key"))
        return bool(actual and any(canonical_key(key) == actual for key in requested))
    if kind == "set_keys":
        if event_kind != "set_keys_applied":
            return False
        requested = {normalize_key(str(key)) for key in (action or {}).get("keys", ())}
        actual = {normalize_key(str(key)) for key in event.get("keys", ())}
        return requested == actual
    if kind in {"click", "click_hold", "drag"}:
        if event_kind != "mousedown":
            return False
        requested_button = str((action or {}).get("button", (action or {}).get("button_name", "left"))).casefold()
        actual_button = event.get("button_name") or {0: "left", 1: "middle", 2: "right"}.get(
            event.get("button", 0), str(event.get("button")))
        if requested_button != str(actual_button).casefold():
            return False
        if kind != "drag" and "x" in (action or {}) and "y" in (action or {}):
            try:
                return (abs(float(event.get("client_x")) - float((action or {})["x"])) <= 1.0 and
                        abs(float(event.get("client_y")) - float((action or {})["y"])) <= 1.0)
            except (TypeError, ValueError):
                return False
        return True
    if kind == "mouse_move":
        if event_kind != "mousemove":
            return False
        try:
            return (abs(float(event.get("client_x")) - float((action or {}).get("x"))) <= 1.0 and
                    abs(float(event.get("client_y")) - float((action or {}).get("y"))) <= 1.0)
        except (TypeError, ValueError):
            return False
    if kind == "scroll":
        try:
            return (event_kind == "wheel" and
                float(event.get("delta_x", 0)) == float((action or {}).get("delta_x", 0)) and
                float(event.get("delta_y", 0)) == float((action or {}).get("delta_y", 0)))
        except (TypeError, ValueError):
            return False
    return False


def physical_control_identity(event: Mapping[str, Any]) -> str | None:
    """Return a stable key/button identity for held-input provenance tracking."""
    event_kind = str(event.get("event", "")).lower()
    if event_kind in {"keydown", "keyup"}:
        key = event.get("key")
        return f"key:{str(key).strip().casefold()}" if key is not None else None
    if event_kind in {"mousedown", "mouseup"}:
        button = event.get("button_name") or {0: "left", 1: "middle", 2: "right"}.get(
            event.get("button"), str(event.get("button", "left")))
        return f"mouse:{str(button).strip().casefold()}"
    return None


def attach_physical_input_origin(dispatched: dict[str, Any],
                                 origins: dict[str, dict[str, Any]]) -> None:
    """Keep a release linked to the physical dispatch that began its hold."""
    identity = physical_control_identity(dispatched)
    event_kind = str(dispatched.get("event", "")).lower()
    if identity is None:
        return
    if event_kind in {"keydown", "mousedown"}:
        origins[identity] = {
            "event_id": dispatched.get("event_id"),
            "execution_id": dispatched.get("execution_id"),
            "candidate_id": dispatched.get("candidate_id"),
            "trial_id": dispatched.get("trial_id"),
            "source_observation_id": dispatched.get("source_observation_id"),
            "context_key": dispatched.get("context_key"),
            "scene_id": dispatched.get("scene_id"),
            "dispatch_monotonic_s": dispatched.get("input_dispatch_monotonic_s"),
        }
    elif event_kind in {"keyup", "mouseup"}:
        origin = origins.pop(identity, None)
        if origin is not None:
            # Top-level fields retain the current logical trial; the nested
            # origin identifies the physical input interval being closed.
            dispatched["physical_input_origin"] = origin


async def _sample_frames(
    manager: BrowserGameManager,
    *,
    started: float,
    output: Path,
    counter: list[int],
    result: deque[ObservationFrame],
    stop: asyncio.Event,
    updated: asyncio.Event | None = None,
    ram_store: _RamScreenshotStore | None = None,
) -> None:
    while not stop.is_set():
        # Preserve a compact frame strip across long model calls. At one frame per
        # second the eight-frame cap spans typical GPT response latency without
        # accumulating thousands of duplicate intermediate screenshots.
        try:
            await asyncio.wait_for(stop.wait(), timeout=1.0)
            break
        except TimeoutError:
            pass
        if stop.is_set() or manager.page is None:
            break
        try:
            capture_result = await manager.capture_screenshot_with_metadata(f"gga_frame_{counter[0]:08d}.png")
            capture_completed = time.monotonic()
            capture_metadata = capture_result.metadata
            source_capture_time = capture_metadata.get("captured_at_monotonic_s")
            capture_started = capture_completed
            if isinstance(source_capture_time, (int, float)) and source_capture_time <= capture_completed:
                capture_started = float(source_capture_time)
            timestamp_uncertain = bool(capture_metadata.get("timestamp_uncertain", False))
            if not isinstance(source_capture_time, (int, float)) or source_capture_time > capture_completed:
                timestamp_uncertain = True
            suffix = capture_result.path.suffix or ".png"
            if ram_store is not None:
                target = ram_store.store(int(capture_metadata.get("frame_id", counter[0])),
                    capture_result.compressed_data, suffix)
            else:
                target = output / "frames" / f"frame_{counter[0]:08d}{suffix}"
                if not manager.archive_screenshot(capture_result, (target,)):
                    LOGGER.warning("Frame archive queue full; retained in-memory frame %s", target)
            result.append(ObservationFrame(t=capture_started - started, screenshot_path=target,
                captured_at_monotonic_s=capture_started,
                capture_completed_monotonic_s=capture_completed,
                capture_timestamp_uncertain=timestamp_uncertain))
            if updated is not None:
                updated.set()
            counter[0] += 1
        except Exception:
            # A missed history sample does not end gameplay; the next current image
            # remains the authoritative observation.
            LOGGER.warning("Continuous history screenshot failed at frame %d; the current observation remains authoritative",
                           counter[0], exc_info=True)
            continue


async def _sample_scores(
    manager: BrowserGameManager,
    *,
    game,
    started: float,
    duration_s: float,
    output: Path,
    best: list[float | None],
    source: list[str | None],
    estimated: list[bool],
    stop: asyncio.Event,
) -> None:
    """Poll trusted state separately from the observation path, at the scorer's 1 Hz."""
    while not stop.is_set():
        if manager.page is None:
            return
        elapsed = min(duration_s, max(0.0, time.monotonic() - started))
        try:
            reading = await manager.page.evaluate(SCORE_READ_SCRIPT, {
                "gameId": game.game_id,
                "elapsed": elapsed,
            })
        except Exception as exc:
            reading = {"error": f"{type(exc).__name__}: {exc}"}
        value = reading.get("value") if isinstance(reading, dict) else None
        if isinstance(value, (int, float)) and math.isfinite(float(value)):
            current = float(value)
            if _score_improves(best[0], current, game.direction):
                best[0] = current
            source[0] = str(reading.get("source") or "unknown")
            estimated[0] = bool(reading.get("estimated"))
        _write_jsonl(output / "states.jsonl", {
            "t": round(elapsed, 3),
            "reading": reading,
            "best": best[0],
        })
        try:
            await asyncio.wait_for(stop.wait(), timeout=1.0)
        except asyncio.TimeoutError:
            pass


async def _release_inputs(executor: ActionExecutor, *, context: dict[str, Any] | None = None,
                          owner: dict[str, Any] | None = None) -> dict[str, Any]:
    if context is not None:
        context.clear()
        context.update({**(owner or {}), "state": "releasing"})
    try:
        return await executor.release_all_inputs()
    finally:
        if context is not None:
            context.clear()


async def _execute_program(
    executor: ActionExecutor,
    actions: list[dict[str, Any]],
    execution_metrics: dict[str, Any],
    observation_capture_started_at: float,
    action_events_path: Path | None = None,
    decision_index: int | None = None,
    *,
    record_observation_to_action: bool = True,
    execution_id: str | None = None,
    controller_id: str | None = None,
    candidate_id: str | None = None,
    trial_id: str | None = None,
    context_key: str | None = None,
    scene_id: str | None = None,
    source_observation_id: str | None = None,
    tactical_request_id: str | None = None,
    execution_events: list[dict[str, Any]] | None = None,
    execution_context: dict[str, Any] | None = None,
    on_action_completed: Callable[[Mapping[str, Any], float, float, Mapping[str, Any]], None] | None = None,
) -> list[dict[str, Any]]:
    for action in actions:
        action_execution_id = f"{execution_id or uuid.uuid4().hex}:{uuid.uuid4().hex[:8]}"
        action_started_at = time.monotonic()
        event_base = {"execution_id": action_execution_id,
                      "parent_execution_id": execution_id,
                      "controller_id": controller_id, "candidate_id": candidate_id,
                      "trial_id": trial_id,
                      "context_key": context_key,
                      "scene_id": scene_id,
                      "source_observation_id": source_observation_id,
                      "tactical_request_id": tactical_request_id,
                      "action": action, "scheduled_at_monotonic_s": action_started_at,
                      "observation_to_action_latency_s": (
                          max(0.0, action_started_at - observation_capture_started_at)
                          if record_observation_to_action else None),
                      "state": "scheduled"}
        if execution_events is not None:
            execution_events.append(dict(event_base))
        if execution_context is not None:
            execution_context.clear()
            execution_context.update({**event_base, "state": "running"})
        if execution_events is not None:
            execution_events.append({**event_base, "state": "running",
                                    "started_at_monotonic_s": time.monotonic()})
        try:
            await executor.execute(action)
        except asyncio.CancelledError as cancellation:
            completed_at = time.monotonic()
            cancellation_reason = str(cancellation) or "unspecified_cancellation"
            if action_events_path is not None:
                _write_jsonl(action_events_path, {
                    "action": action, "started_at_monotonic_s": action_started_at,
                    "completed_at_monotonic_s": completed_at,
                    "completion_latency_s": completed_at - action_started_at,
                    **event_base, "decision_index": decision_index, "status": "cancelled",
                    "state": "cancelled", "cancellation_reason": cancellation_reason,
                })
            if execution_events is not None:
                execution_events.append({**event_base, "state": "cancelled",
                    "completed_at_monotonic_s": completed_at,
                    "cancellation_reason": cancellation_reason})
            raise
        except Exception as exc:
            completed_at = time.monotonic()
            execution_metrics.setdefault("action_completion_s", []).append(max(0.0, completed_at - action_started_at))
            if action_events_path is not None:
                _write_jsonl(action_events_path, {"action": action, "started_at_monotonic_s": action_started_at,
                                                  "completed_at_monotonic_s": completed_at,
                                                  "completion_latency_s": completed_at - action_started_at,
                                                  "decision_index": decision_index,
                                                  **event_base, "status": "error", "state": "failed",
                                                  "error": f"{type(exc).__name__}: {exc}"})
            if execution_events is not None:
                execution_events.append({**event_base, "state": "failed",
                                         "error": f"{type(exc).__name__}: {exc}",
                                         "completed_at_monotonic_s": completed_at})
            return [{"action": action, "reason": f"{type(exc).__name__}: {exc}"}]
        finally:
            if execution_context is not None and execution_context.get("execution_id") == action_execution_id:
                execution_context.clear()
        completed_at = time.monotonic()
        execution_metrics.setdefault("action_completion_s", []).append(max(0.0, completed_at - action_started_at))
        if action_events_path is not None:
            _write_jsonl(action_events_path, {"action": action, "started_at_monotonic_s": action_started_at,
                                              "completed_at_monotonic_s": completed_at,
                                              "completion_latency_s": completed_at - action_started_at,
                                              "decision_index": decision_index,
                                              **event_base, "status": "complete", "state": "completed"})
        if execution_events is not None:
            execution_events.append({**event_base, "state": "completed",
                                     "completed_at_monotonic_s": completed_at})
        if on_action_completed is not None:
            on_action_completed(action, action_started_at, completed_at, event_base)
        execution_metrics["effective_actions"] = execution_metrics.get("effective_actions", 0) + 1
        if record_observation_to_action:
            execution_metrics.setdefault("observation_to_action_s", []).append(
                max(0.0, action_started_at - observation_capture_started_at)
            )
    return []


async def _replace_program(
    executor: ActionExecutor,
    manager: BrowserGameManager,
    running: asyncio.Task | None,
    actions: list[dict[str, Any]],
    execution_metrics: dict[str, Any],
    observation_capture_started_at: float,
    action_events_path: Path | None = None,
    decision_index: int | None = None,
    *,
    execution_id: str | None = None,
    controller_id: str | None = None,
    candidate_id: str | None = None,
    trial_id: str | None = None,
    context_key: str | None = None,
    scene_id: str | None = None,
    source_observation_id: str | None = None,
    tactical_request_id: str | None = None,
    execution_events: list[dict[str, Any]] | None = None,
    execution_context: dict[str, Any] | None = None,
    release_owner: dict[str, Any] | None = None,
    preserve_inputs_for_same_owner_key_transition: bool = False,
    preserve_running_same_trial: bool = False,
    on_action_completed: Callable[[Mapping[str, Any], float, float, Mapping[str, Any]], None] | None = None,
) -> asyncio.Task | None:
    if not actions:
        return running
    if (running is not None and not running.done() and preserve_running_same_trial and
            same_running_cpu_execution(actions[0], execution_context or {},
                controller_id=str(controller_id or ""), candidate_id=candidate_id,
                trial_id=trial_id)):
        return running
    if running is not None and not running.done():
        running.cancel("replaced_by_new_execution")
        with contextlib.suppress(asyncio.CancelledError, Exception):
            await running
    same_owner_key_transition = bool(
        preserve_inputs_for_same_owner_key_transition and
        len(actions) == 1 and actions[0].get("action") == "set_keys" and
        release_owner and release_owner.get("controller_id") == controller_id
    )
    if not same_owner_key_transition:
        await _release_inputs(executor, context=execution_context, owner=release_owner)
    return asyncio.create_task(_execute_program(
        executor, actions, execution_metrics, observation_capture_started_at,
        action_events_path, decision_index, execution_id=execution_id,
        controller_id=controller_id, candidate_id=candidate_id,
        trial_id=trial_id,
        context_key=context_key,
        scene_id=scene_id,
        source_observation_id=source_observation_id,
        tactical_request_id=tactical_request_id,
        execution_events=execution_events,
        execution_context=execution_context,
        on_action_completed=on_action_completed,
    ))


async def _run_game(
    *,
    game,
    harness: VLMHarness | GameplayController,
    seed: int,
    duration_s: float,
    output: Path,
    run_id: str,
    game_index: int,
    artifact_profile: str = "lean",
    abti_debug: bool = False,
) -> dict[str, Any]:
    episode_id = f"{run_id}_{game.game_id}"
    metrics_at_episode_start = getattr(harness, "metrics", {}) or {}
    model_response_samples = metrics_at_episode_start.get("model_response_latency_s", ())
    model_response_latency_start = len(model_response_samples)
    episode_dir = output / "episodes" / episode_id
    episode_dir.mkdir(parents=True, exist_ok=True)
    trace_writer = TraceWriter(episode_dir, run_id=run_id, game_id=game.game_id,
                               episode_id=episode_id, artifact_profile=artifact_profile)
    setattr(harness, "trace_writer", trace_writer)
    if isinstance(harness, HybridHarness):
        harness._lean_artifacts = artifact_profile == "lean"
        harness.tactical_worker.event_sink = lambda kind, payload: trace_writer.emit(
            kind, payload, elapsed_s=max(0.0, time.monotonic() - trace_writer.started),
            correlations={key: payload.get(key) for key in
                ("request_id", "episode_id", "observation_id", "source_frame_id", "execution_id")
                if payload.get(key) is not None}, critical=kind == "tactical.response")
    if os.environ.get("GCA_DATASET_CAPTURE") == "1":
        from tools.prompt_eval.dataset_capture import EpisodeRequestJournal
        request_journal = EpisodeRequestJournal(episode_dir, trace_writer)
        if isinstance(harness, HybridHarness):
            harness.vlm.request_capture = request_journal.record_prepared_request
        elif isinstance(harness, VLMHarness):
            harness.request_capture = request_journal.record_prepared_request
    _TRACE_WRITERS[episode_dir] = trace_writer
    if artifact_profile == "lean":
        _TRACE_WRITERS[output] = trace_writer
    ram_store = _RamScreenshotStore(episode_id) if artifact_profile == "lean" else None
    evidence_frame_ids: set[int] = set()
    evidence_pending_ids: set[int] = set()
    evidence_meta: dict[int, dict[str, Any]] = {}
    evidence_queue: list[tuple[int, int, Any, str, str]] = []
    entity_evidence_samples: dict[str, tuple[float, tuple[float, float], int]] = {}
    evidence_sequence = itertools.count()
    evidence_worker_task: asyncio.Task | None = None
    latest_capture_result = None
    pending_abti_visual_pair: dict[str, Any] | None = None
    abti_visual_pair_counts = {"cpu": 0, "tactical": 0, "strategic": 0}
    abti_visual_pair_limit = 18 if abti_debug else 6
    abti_visual_pair_component_limit = 6 if abti_debug else 2
    previous_functional_signature: dict[str, str] = {}
    episode_result: dict[str, Any] | None = None
    trace_metrics: dict[str, Any] = {}

    async def retain_evidence(capture, observation_id: str, reason: str) -> None:
        if capture is None or not capture.compressed_data:
            return
        frame_id = int(capture.metadata.get("frame_id", -1))
        priority = _evidence_priority(reason, capture, observation_id)
        if frame_id < 0 or frame_id in evidence_frame_ids or frame_id in evidence_pending_ids:
            return
        ordinary_count = sum(1 for item in evidence_meta.values() if item["priority"] < 90)
        if priority < 90 and ordinary_count >= 90 and frame_id not in evidence_frame_ids:
            trace_writer.emit("evidence.screenshot_dropped", {
                "frame_id": frame_id, "observation_id": observation_id,
                "reason": "reserved_capacity_for_late_critical_evidence",
                "priority": priority}, correlations={"observation_id": observation_id}, critical=True)
            return
        victim = None
        if len(evidence_frame_ids) >= 100:
            victim = _evidence_victim(evidence_meta, priority)
            if victim is None:
                trace_writer.emit("evidence.screenshot_dropped", {
                    "frame_id": frame_id, "observation_id": observation_id,
                    "reason": "episode_evidence_limit", "priority": priority},
                    correlations={"observation_id": observation_id}, critical=True)
                return
        evidence_pending_ids.add(frame_id)
        def encode_jpeg() -> bytes:
            suffix = str(getattr(capture, "path", "")).lower()
            if suffix.endswith((".jpg", ".jpeg")) and bytes(capture.compressed_data).startswith(b"\xff\xd8"):
                return bytes(capture.compressed_data)
            from PIL import Image
            from io import BytesIO
            with Image.open(BytesIO(capture.compressed_data)) as image:
                output_buffer = BytesIO()
                image.convert("RGB").save(output_buffer, format="JPEG", quality=88, optimize=True)
                return output_buffer.getvalue()
        try:
            payload = await asyncio.to_thread(encode_jpeg)
            relative = f"evidence/frame_{frame_id:08d}.jpg"
            target = episode_dir / relative
            if not manager._screenshotter.schedule_archive(payload, (target,)):
                trace_writer.emit("evidence.screenshot_dropped", {
                    "frame_id": frame_id, "observation_id": observation_id,
                    "reason": "archive_queue_full", "priority": reason},
                    correlations={"observation_id": observation_id}, critical=True)
                evidence_frame_ids.discard(frame_id)
                evidence_pending_ids.discard(frame_id)
                return
            persisted = await manager.await_screenshot_paths((target,))
            if not persisted or not target.is_file():
                trace_writer.emit("evidence.screenshot_dropped", {
                    "frame_id": frame_id, "observation_id": observation_id,
                    "reason": "archive_write_failed", "priority": reason},
                    correlations={"observation_id": observation_id}, critical=True)
                evidence_frame_ids.discard(frame_id)
                evidence_pending_ids.discard(frame_id)
                return
            if victim is not None and victim in evidence_meta:
                victim_meta = evidence_meta.pop(victim)
                evidence_frame_ids.discard(victim)
                victim_path = episode_dir / victim_meta["path"]
                with contextlib.suppress(OSError):
                    await asyncio.to_thread(victim_path.unlink)
                trace_writer.emit("evidence.screenshot_evicted", {
                    "frame_id": victim, "path": victim_meta["path"],
                    "reason": "replaced_by_higher_priority_evidence",
                    "replacement_frame_id": frame_id}, critical=True)
            evidence_pending_ids.discard(frame_id)
            evidence_frame_ids.add(frame_id)
            evidence_meta[frame_id] = {"priority": priority, "path": relative, "reason": reason}
            trace_writer.emit("evidence.screenshot_retained", {
                "frame_id": frame_id, "observation_id": observation_id,
                "path": relative, "reason": reason},
                correlations={"observation_id": observation_id}, critical=True)
        except Exception as exc:
            trace_writer.emit("evidence.screenshot_dropped", {
                "frame_id": frame_id, "observation_id": observation_id,
                "reason": f"encode_failed:{type(exc).__name__}", "priority": reason},
                correlations={"observation_id": observation_id}, critical=True)
            evidence_frame_ids.discard(frame_id)
            evidence_pending_ids.discard(frame_id)

    def queue_evidence(capture, observation_id: str, reason: str) -> None:
        nonlocal evidence_worker_task
        if capture is None or not capture.compressed_data:
            return
        frame_id = int(capture.metadata.get("frame_id", -1))
        if frame_id < 0:
            return
        rank = _evidence_priority(reason, capture, observation_id)
        if frame_id in evidence_frame_ids:
            meta = evidence_meta.get(frame_id)
            if meta is not None and rank > int(meta.get("priority", 0)):
                previous_reason = meta.get("reason")
                meta.update({"priority": rank, "reason": reason})
                trace_writer.emit("evidence.screenshot_priority_upgraded", {
                    "frame_id": frame_id, "path": meta["path"],
                    "previous_reason": previous_reason, "reason": reason,
                    "priority": rank}, critical=True)
            return
        if frame_id in evidence_pending_ids:
            for index, item in enumerate(evidence_queue):
                if int(item[2].metadata.get("frame_id", -1)) == frame_id:
                    if rank > -item[0]:
                        evidence_queue[index] = (-rank, item[1], item[2], observation_id, reason)
                        heapq.heapify(evidence_queue)
                        trace_writer.emit("evidence.screenshot_priority_upgraded", {
                            "frame_id": frame_id, "reason": reason,
                            "priority": rank, "state": "queued"}, critical=True)
                    break
            return
        if len(evidence_queue) >= 16:
            worst = max(range(len(evidence_queue)), key=lambda idx: evidence_queue[idx][0])
            if evidence_queue[worst][0] < -rank:
                trace_writer.emit("evidence.screenshot_dropped", {
                    "frame_id": frame_id, "observation_id": observation_id,
                    "reason": "bounded_evidence_queue_priority", "priority": rank}, critical=True)
                return
            dropped = evidence_queue.pop(worst)
            heapq.heapify(evidence_queue)
            dropped_id = int(dropped[2].metadata.get("frame_id", -1))
            evidence_pending_ids.discard(dropped_id)
            trace_writer.emit("evidence.screenshot_dropped", {
                "frame_id": dropped_id, "observation_id": dropped[3],
                "reason": "replaced_in_bounded_evidence_queue", "priority": -dropped[0]},
                critical=True)
        evidence_pending_ids.add(frame_id)
        heapq.heappush(evidence_queue, (-rank, next(evidence_sequence), capture,
                                       observation_id, reason))
        if evidence_worker_task is None or evidence_worker_task.done():
            async def drain_evidence() -> None:
                while evidence_queue:
                    _rank, _seq, item, obs_id, item_reason = heapq.heappop(evidence_queue)
                    evidence_pending_ids.discard(int(item.metadata.get("frame_id", -1)))
                    await retain_evidence(item, obs_id, item_reason)
            evidence_worker_task = asyncio.create_task(drain_evidence())

    # Entity-track transitions originate in the visual worker thread. Marshal
    # evidence requests back to the episode loop so queue state and archival
    # ordering remain single-writer and deterministic.
    if isinstance(harness, HybridHarness):
        evidence_loop = asyncio.get_running_loop()

        def retain_entity_evidence_frame(frame, reason: str) -> None:
            capture = SimpleNamespace(
                compressed_data=bytes(frame.compressed_rgb),
                path=f"frame_{int(frame.frame_id):08d}.jpg",
                metadata={"frame_id": int(frame.frame_id),
                          "episode_id": str(frame.episode_id)},
            )
            evidence_loop.call_soon_threadsafe(
                queue_evidence, capture,
                f"{frame.episode_id}:frame:{frame.frame_id}", reason)

        harness._retain_entity_evidence_frame = retain_entity_evidence_frame
    trace_writer.emit("episode.started", {"seed": seed, "duration_s": duration_s}, critical=True)
    if artifact_profile == "diagnostic":
        (episode_dir / "inputs.jsonl").touch()
    video_dir = episode_dir / "video_tmp"
    if artifact_profile == "diagnostic":
        video_dir.mkdir()
    served_dir = _prepare_game_directory(game.game_id, game.directory)
    launcher = GameLauncher(
        game_name=served_dir.name,
        base_dir=served_dir.parent,
    )
    manager: BrowserGameManager | None = None
    executor: ActionExecutor | None = None
    macro_executor: MacroExecutor | None = None
    program: asyncio.Task | None = None
    active_macro: CompiledActionProgram | None = None
    active_macro_proposal = None
    active_macro_started_at: float | None = None
    video_obj = None
    started: float | None = None
    raw_best: float | None = None
    reader_source: str | None = None
    reader_estimated = False
    sampled_best: list[float | None] = [None]
    sampled_source: list[str | None] = [None]
    sampled_estimated = [False]
    stop_score_sampling: asyncio.Event | None = None
    score_sampler: asyncio.Task | None = None
    decisions = observations = 0
    usage: dict[str, int] = {}
    inference: list[float] = []
    observation_latency: list[float] = []
    action_latency: list[float] = []
    decision_timeouts = 0
    execution_metrics: dict[str, Any] = {
        "effective_actions": 0,
        "observation_to_action_s": [],
        "action_completion_s": [],
        "scheduling_jitter_s": [],
        "missed_boundaries": 0,
    }
    visual_processing_samples: list[dict[str, Any]] = []
    visual_consumed_frame_ids: set[tuple[str, int]] = set()
    visual_assessment_frame_ids: set[tuple[str, int]] = set()
    visual_duplicate_frame_observations = 0
    visual_stale_frame_ids: set[tuple[str, int]] = set()
    visual_cross_episode_observations = 0
    action_failures = 0
    action_reply_at: float | None = None
    last_decision_at: float | None = None
    program_started_at: float | None = None
    program_duration_s = 0.0
    previous_tick = 0
    held_buttons: set[str] = set()
    pointer: list[float] | None = None
    previous_result: dict[str, Any] | None = None
    actual_inputs_since_observation: list[dict[str, Any]] = []
    execution_events_since_observation: list[dict[str, Any]] = []
    running_execution_contexts: dict[str, dict[str, Any]] = {}
    execution_context: dict[str, Any] = {}
    response_dispatches: dict[str, tuple[str, str, str]] = {}
    tactical_dispatch_identities: set[str] = set()
    held_execution: dict[str, Any] = {}
    physical_control_origins: dict[str, dict[str, Any]] = {}
    frames: deque[ObservationFrame] = deque(maxlen=8)
    latest_observation: HarnessObservation | None = None
    latest_observation_updated = asyncio.Event()
    capture_in_progress = False
    last_macro_action_completed_at: float | None = None
    previous_processing_phases: dict[str, float] = {}
    frame_counter = [0]
    try:
        url = launcher.start()
        manager = BrowserGameManager(BrowserConfig(
            game_url=url,
            width=game.width,
            height=game.height,
            headless=True,
            speed_multiplier=1.0,
            random_seed=seed,
            block_external_network=True,
            record_video_dir=video_dir if artifact_profile == "diagnostic" else None,
            record_video_size=(game.width, game.height) if artifact_profile == "diagnostic" else None,
            persist_screenshots=artifact_profile == "diagnostic",
            capture_mode=("screencast" if isinstance(harness, HybridHarness) and
                          harness.capabilities.continuous_capture else "periodic"),
        ))
        if isinstance(harness, HybridHarness):
            manager._screenshotter.visual_context_provider = lambda: (
                getattr(harness, "scene_id", None),
                getattr(getattr(harness, "lifecycle_manager", None), "state", None))
            if ram_store is not None:
                harness._materialize_screenshot_paths = ram_store.materialize_paths
                harness._ram_screenshot_store = ram_store
            else:
                harness._materialize_screenshot_paths = manager.await_screenshot_paths
        await manager.start(wait_actionable=False)
        if isinstance(harness, HybridHarness):
            for worker in harness.enable_visual_workers():
                manager._screenshotter.frame_preprocessor.subscribe(worker)
        if manager.page is None:
            raise RuntimeError("browser page did not start")
        # Warm the CDP session and capture path outside the timed episode. This
        # frame is never inserted into the scored observation sequence.
        await manager.warmup_screenshot("gga_capture_warmup.png")
        video_obj = manager.page.video if artifact_profile == "diagnostic" else None
        context = _game_context(game, seed, harness.action_contract)
        cpu_controller = isinstance(harness, (AdaptiveExplorer, HybridHarness))
        await manager.page.evaluate("() => { try { window.focus(); document.body.focus(); } catch (_) {} }")
        # Functional CPU-isolation runs may need the public menu opened before
        # timing starts when lifecycle startup recognition is the independent
        # variable. This is deliberately opt-in and never enters CPU execution
        # or learning traces as an agent action.
        if os.environ.get("GCA_F02_TEST_PUBLIC_UI_START") == "1":
            if game.game_id != "cavebots":
                raise ValueError("GCA_F02_TEST_PUBLIC_UI_START is only valid for Cavebots")
            test_ui_start = await _initialize_f02_cavebots_ui(
                manager.page, controls=context.game.player.controls,
                episode_dir=episode_dir, browser_errors=manager.browser_errors)
            trace_writer.emit("test.public_ui_setup", test_ui_start, elapsed_s=0.0,
                correlations={"episode_id": episode_id}, critical=True)
            if not test_ui_start.get("success"):
                raise RuntimeError("F02 Cavebots test-only initialization failed: " +
                                   str(test_ui_start.get("error", "unknown startup failure")))
        started = time.monotonic()
        manager._screenshotter.begin_episode(started, episode_id=episode_id)
        stop_score_sampling = asyncio.Event()
        score_sampler = asyncio.create_task(_sample_scores(
            manager,
            game=game,
            started=started,
            duration_s=duration_s,
            output=episode_dir,
            best=sampled_best,
            source=sampled_source,
            estimated=sampled_estimated,
            stop=stop_score_sampling,
        ))
        if cpu_controller:
            await harness.activate(context)
        else:
            await harness.reset(context, preserve_history=game_index > 0)
        def confirm_completed_cpu_action(action: Mapping[str, Any], started_at: float,
                                         completed_at: float, event: Mapping[str, Any]) -> None:
            # `wait` has no low-level input event. Its verified executor start
            # and successful completion form the dispatch evidence instead.
            if not cpu_controller or action.get("action") != "wait":
                return
            explorer = harness.explorer if isinstance(harness, HybridHarness) else harness
            candidate = event.get("candidate_id")
            trial = event.get("trial_id")
            if candidate and trial:
                explorer.confirm_physical_dispatch(str(candidate), str(trial), started_at)
        def record_input(event: dict[str, Any]) -> None:
            nonlocal action_reply_at, pointer
            dispatch_started_at = time.monotonic()
            if cpu_controller:
                explorer = harness.explorer if isinstance(harness, HybridHarness) else harness
                execution_id = execution_context.get("execution_id")
                candidate_id = execution_context.get("candidate_id")
                action_context = execution_context.get("action")
                if input_event_confirms_action_dispatch(
                        action_context if isinstance(action_context, Mapping) else None, event):
                    trial_id = execution_context.get("trial_id")
                    confirm = getattr(explorer, "confirm_physical_dispatch", None)
                    if candidate_id and confirm is not None:
                        confirm(str(candidate_id), trial_id, dispatch_started_at)
                if (capture_in_progress and execution_id and candidate_id and
                        input_event_confirms_action_dispatch(
                            action_context if isinstance(action_context, Mapping) else None, event)):
                    explorer.defer_pending_outcome(execution_id, candidate_id)
            dispatch_context = None
            if cpu_controller:
                active_explorer = harness.explorer if isinstance(harness, HybridHarness) else harness
                features = active_explorer.assessor.last_features
                if features is not None:
                    dispatch_context = active_explorer._context_key(features)
            parent_id = execution_context.get("parent_execution_id")
            attribution = response_dispatches.pop(parent_id, None)
            if attribution is not None and isinstance(harness, HybridHarness):
                proposal_id, mode, owner = attribution
                harness._record_macro_selection(SimpleNamespace(proposal_id=proposal_id),
                    mode=mode, execution_owner=owner, executed=True)
            if isinstance(harness, HybridHarness) and active_macro_proposal is not None:
                _record_macro_input_dispatch(harness, active_macro_proposal,
                                             active_macro_id, execution_context)
            dispatched = {"event_id": uuid.uuid4().hex,
                          **(execution_context if execution_context else {}), **dict(event),
                          "dispatch_context_key": dispatch_context,
                          "episode_id": episode_id,
                          "input_dispatch_monotonic_s": time.monotonic()}
            attach_physical_input_origin(dispatched, physical_control_origins)
            if "client_x" in dispatched:
                dispatched["coordinate_space"] = "pixels"
            actual_inputs_since_observation.append(dispatched)
            if len(actual_inputs_since_observation) > 128:
                del actual_inputs_since_observation[:-128]
            event_at = dispatch_started_at
            if isinstance(harness, HybridHarness):
                _record_tactical_physical_dispatch(harness, dispatched, event,
                    event_at=event_at, episode_started=started,
                    seen_execution_ids=tactical_dispatch_identities,
                    trace_writer=trace_writer)
            _write_jsonl(episode_dir / "inputs.jsonl", {
                "t": round(event_at - started, 6),
                "decision_index": max(0, decisions - 1),
                "input_dispatch_monotonic_s": event_at,
                **dispatched,
            })
            if event.get("event") == "mousemove":
                pointer = [float(event["client_x"]), float(event["client_y"])]
            elif event.get("event") == "mousedown":
                held_buttons.add(str(event.get("button_name") or {
                    0: "left", 1: "middle", 2: "right",
                }.get(event.get("button"), "left")))
            elif event.get("event") == "mouseup":
                held_buttons.discard(str(event.get("button_name") or {
                    0: "left", 1: "middle", 2: "right",
                }.get(event.get("button"), "left")))
            if action_reply_at is not None:
                action_latency.append(round(max(0.0, event_at - action_reply_at), 6))
                action_reply_at = None

        executor = ActionExecutor(manager.page, context.game.player.controls, on_input=record_input)
        game_controls = context.game.player.controls

        def validate_actions(actions: list[dict[str, Any]]) -> list[dict[str, Any]]:
            return validate_competition_actions(
                actions, allowed_keys=game_controls.allowed_keys,
                lifecycle_keys=game_controls.lifecycle_keys,
                allow_clicks=game_controls.allow_clicks,
                viewport=(game.width, game.height), max_actions=1,
                max_simultaneous_keys=int((getattr(harness, "public_info", {}) or {}).get("max_keys", 8)),
            ).actions
        async def release_macro_inputs() -> None:
            await _release_inputs(executor, context=execution_context, owner=held_execution)

        macro_executor = MacroExecutor(
            SimpleNamespace(release_all_inputs=release_macro_inputs),
            max_horizon_s=getattr(harness, "macro_horizon_s", 5.0))
        trace_path = episode_dir / "decisions.jsonl"
        observation_path = episode_dir / "observations.jsonl"
        action_events_path = episode_dir / "actions.jsonl"
        macro_events_path = episode_dir / "macros.jsonl"
        macro_events_path.touch()

        def collect_program_outcome() -> None:
            nonlocal program, previous_result, action_failures
            nonlocal active_macro, active_macro_started_at, program_started_at
            nonlocal active_macro_proposal
            if program is None or not program.done() or program.cancelled():
                return
            finished_program = program
            program = None
            completed_errors: list[dict[str, Any]] = []
            try:
                result = finished_program.result()
                if isinstance(result, list):
                    completed_errors = result
            except _MacroTargetValidationError as exc:
                completed_errors = [{"reason": str(exc), "kind": "macro_target_validation"}]
            except Exception as exc:
                completed_errors = [{"reason": f"{type(exc).__name__}: {exc}"}]
            target_invalidated = any(
                error.get("kind") == "macro_target_validation" for error in completed_errors)
            if active_macro is not None:
                now = time.monotonic()
                executor_start = macro_executor.started_at_monotonic_s if macro_executor else None
                executor_end = macro_executor.terminated_at_monotonic_s if macro_executor else None
                duration = max(0.0, (executor_end or now) -
                               (executor_start or active_macro_started_at or now))
                horizon_reached = bool(macro_executor and macro_executor.horizon_reached)
                completion_status = _macro_completion_status(
                    errors=bool(completed_errors), horizon_reached=horizon_reached,
                    completed_actions=macro_executor.completed_action_count if macro_executor else 0,
                    total_actions=len(active_macro.actions), interrupted=target_invalidated)
                harness.metrics["macro_seconds"] += duration
                harness.metrics["macro_duration_samples_s"].append(duration)
                if completion_status == "execution_failed":
                    harness.metrics["macro_execution_failures"] += 1
                    harness.metrics["proposal_execution_failures"] += 1
                    reasons = harness.metrics.setdefault("macro_interrupt_reasons", {})
                    reasons["execution_failure"] = int(reasons.get("execution_failure", 0)) + 1
                    macro_status = "execution_failed"
                    macro_reason = "execution_failure"
                elif completion_status == "interrupted":
                    macro_status = "interrupted"
                    macro_reason = (completed_errors[0].get("reason")
                                    if completed_errors else "coordinate_target_invalidated")
                elif completion_status == "horizon_exhausted":
                    macro_status = "horizon_exhausted"
                    macro_reason = "horizon_reached" if horizon_reached else "incomplete_action_sequence"
                else:
                    macro_status = "completed"
                    macro_reason = None
                previous_result = {
                    **(previous_result or {}),
                    "macro_event": {"status": macro_status, "reason": macro_reason,
                                    "source": active_macro.source, "duration_s": duration,
                                    "macro_id": active_macro_proposal.macro_id
                                    if active_macro_proposal else None},
                }
                execution_events_since_observation.append({
                    "execution_id": (active_macro_proposal.macro_id if active_macro_proposal else "macro"),
                    "controller_id": (getattr(active_macro_proposal, "controller_id", None)
                                      or getattr(harness, "controller_id", "hybrid")),
                    "state": ("failed" if completion_status in {"execution_failed", "horizon_exhausted"} else
                              "cancelled" if completion_status == "interrupted" else macro_status),
                    "completion_status": macro_reason,
                    "duration_s": duration,
                    "completed_at_monotonic_s": (macro_executor.terminated_at_monotonic_s
                        if macro_executor else None) or now,
                    "source_observation_id": (active_macro_proposal.request.observation_id
                                              if active_macro_proposal else None),
                })
                if isinstance(harness, HybridHarness) and active_macro_proposal:
                    terminal_state = ("execution_failed" if completion_status == "execution_failed"
                                      else macro_status)
                    terminal_recorded = harness._record_macro_terminal(
                        active_macro_proposal, state=terminal_state, reason=macro_reason)
                    if terminal_recorded:
                        harness.metrics["macro_events"][-1].update({
                            "started_at_monotonic_s": macro_executor.started_at_monotonic_s if macro_executor else None,
                            "terminated_at_monotonic_s": macro_executor.terminated_at_monotonic_s if macro_executor else now,
                            "duration_s": duration,
                        })
                        if (completion_status == "completed" and
                                getattr(harness, "response_mode", None) in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", "v8.1b-coaching", "v8.1c-coaching", "v8.1d-coaching", "v8.1f-coaching"}):
                            harness.metrics["macro_execution_successes"] += 1
                _write_jsonl(macro_events_path, {
                    "status": macro_status,
                    "reason": macro_reason,
                    "elapsed_s": round((now - started) if started else 0.0, 4),
                    "duration_s": round(duration, 6),
                    "started_at_monotonic_s": executor_start,
                    "terminated_at_monotonic_s": executor_end or now,
                    "error": completed_errors[0] if completed_errors else None,
                    "source": active_macro.source,
                })
                active_macro = None
                active_macro_proposal = None
                active_macro_started_at = None
                program_started_at = None
            if completed_errors and not target_invalidated:
                action_failures += len(completed_errors)
                previous_result = {
                    **(previous_result or {}),
                    "errors": completed_errors,
                }

        async def interrupt_active_macro(reason: str) -> None:
            nonlocal active_macro, active_macro_started_at, program, program_started_at, previous_result
            nonlocal active_macro_proposal
            if active_macro is None:
                return
            if program is not None and program.done():
                collect_program_outcome()
            if active_macro is None:
                return
            if macro_executor is not None:
                await macro_executor.interrupt()
            now = time.monotonic()
            executor_start = macro_executor.started_at_monotonic_s if macro_executor else None
            executor_end = macro_executor.terminated_at_monotonic_s if macro_executor else None
            duration = max(0.0, (executor_end or now) -
                           (executor_start or active_macro_started_at or now))
            harness.metrics["macro_seconds"] += duration
            harness.metrics["macro_duration_samples_s"].append(duration)
            reasons = harness.metrics.setdefault("macro_interrupt_reasons", {})
            reasons[reason] = int(reasons.get(reason, 0)) + 1
            previous_result = {
                **(previous_result or {}),
                "macro_event": {"status": "completed" if reason == "objective_condition_completed" else "interrupted", "reason": reason,
                                "source": active_macro.source, "duration_s": duration,
                                "macro_id": active_macro_proposal.macro_id
                                if active_macro_proposal else None},
            }
            execution_events_since_observation.append({
                "execution_id": (active_macro_proposal.macro_id if active_macro_proposal else "macro"),
                "controller_id": (getattr(active_macro_proposal, "controller_id", None)
                                  or getattr(harness, "controller_id", "hybrid")),
                "state": "completed" if reason == "objective_condition_completed" else "cancelled",
                "completion_status": reason,
                "duration_s": duration,
                "completed_at_monotonic_s": now,
                "source_observation_id": (active_macro_proposal.request.observation_id
                                          if active_macro_proposal else None),
            })
            if isinstance(harness, HybridHarness) and active_macro_proposal:
                terminal_state = ("completed" if reason == "objective_condition_completed"
                                  else "interrupted")
                if harness._record_macro_terminal(
                        active_macro_proposal, state=terminal_state, reason=reason):
                    harness.metrics["macro_events"][-1].update({
                        "started_at_monotonic_s": macro_executor.started_at_monotonic_s if macro_executor else None,
                        "terminated_at_monotonic_s": macro_executor.terminated_at_monotonic_s if macro_executor else now,
                        "duration_s": duration,
                    })
            _write_jsonl(macro_events_path, {
                "status": "completed" if reason == "objective_condition_completed" else "interrupted",
                "elapsed_s": round((now - started) if started else 0.0, 4),
                "duration_s": round(duration, 6),
                "started_at_monotonic_s": executor_start,
                "terminated_at_monotonic_s": executor_end or now,
                "reason": reason,
                "source": active_macro.source,
            })
            active_macro = None
            active_macro_proposal = None
            active_macro_started_at = None
            program = None
            program_started_at = None

        async def execute_compiled_macro(
            compiled: CompiledActionProgram, *, capture_started_at: float,
            decision_index: int, execution_id: str, source_observation_id: str,
        ) -> None:
            assert macro_executor is not None
            first_action = True

            async def execute_one(action: dict[str, Any]) -> None:
                nonlocal first_action, last_macro_action_completed_at
                coordinate_sensitive = any(key in action for key in ("x", "y", "x1", "y1", "x2", "y2"))
                if (coordinate_sensitive and isinstance(harness, HybridHarness) and
                        getattr(harness, "response_mode", None) in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", "v8.1b-coaching", "v8.1c-coaching", "v8.1d-coaching", "v8.1f-coaching"}):
                    current_observation = _latest_observation(latest_observation, frames)
                    if (last_macro_action_completed_at is not None and
                            (current_observation is None or
                             current_observation.captured_at_monotonic_s is None or
                             current_observation.captured_at_monotonic_s <= last_macro_action_completed_at)):
                        current_observation = await _wait_for_post_action_observation(
                            lambda: latest_observation, frames, latest_observation_updated,
                            after_monotonic_s=last_macro_action_completed_at)
                    failures = (harness._applicability_failures(
                        active_macro_proposal, current_observation, during_execution=True,
                        actions=[action]) if current_observation is not None and
                        active_macro_proposal is not None else ["coordinate_region_evidence_unavailable"])
                    if failures:
                        raise _MacroTargetValidationError(
                            "coordinate target failed pre-dispatch validation: " + ",".join(failures))
                action = validate_actions([action])[0]
                errors = await _execute_program(
                    executor, [action], execution_metrics, capture_started_at,
                    action_events_path, decision_index,
                    record_observation_to_action=first_action,
                    execution_id=execution_id,
                    controller_id=(getattr(active_macro_proposal, "controller_id", None)
                                   or getattr(harness, "controller_id", "hybrid")),
                    source_observation_id=source_observation_id,
                    execution_events=execution_events_since_observation,
                    execution_context=execution_context,
                )
                first_action = False
                if errors:
                    raise RuntimeError(str(errors[0].get("reason", "macro action failed")))
                last_macro_action_completed_at = time.monotonic()

            await macro_executor.run(compiled, execute_one)

        while time.monotonic() - started < duration_s:
            loop_started_at = time.monotonic()
            if not cpu_controller or observations == 0:
                await _until_boundary(started)
            boundary_wait_completed_at = time.monotonic()
            collect_program_outcome()
            pre_capture_completed_at = time.monotonic()
            remaining = max(0.0, duration_s - (time.monotonic() - started))
            capture_start = time.monotonic()
            capture_in_progress = True
            captured_held_keys = sorted(executor._pressed_keys)
            captured_held_execution = dict(held_execution)
            captured_held_buttons = sorted(held_buttons)
            captured_pointer = list(pointer) if pointer is not None else None
            tick, missed = _decision_tick(capture_start - started, previous_tick)
            if previous_tick:
                execution_metrics["missed_boundaries"] += missed
                if missed:
                    trace_writer.emit("runtime.missed_decision_boundaries", {
                        "missed": missed, "previous_tick": previous_tick, "current_tick": tick,
                        "previous_observation_id": f"{episode_id}:{observations - 1}",
                        "observation_id": f"{episode_id}:{observations}",
                        "scheduled_boundary_monotonic_s": started + tick * GGA_DECISION_INTERVAL_S,
                        "first_skipped_deadline_monotonic_s": started + (previous_tick + 1) * GGA_DECISION_INTERVAL_S,
                        "loop_started_monotonic_s": loop_started_at,
                        "capture_started_monotonic_s": capture_start,
                        "previous_decision_processing_phases_s": dict(previous_processing_phases),
                        "boundary_lateness_s": round(
                            capture_start - (started + tick * GGA_DECISION_INTERVAL_S), 6),
                        "attribution": "see runtime.observation_timing events for adjacent observations",
                    }, elapsed_s=capture_start - started,
                        correlations={"observation_id": f"{episode_id}:{observations}"}, critical=True)
            previous_tick = tick
            jitter = abs((capture_start - started) - tick * GGA_DECISION_INTERVAL_S)
            execution_metrics["scheduling_jitter_s"].append(jitter)
            if artifact_profile == "diagnostic":
                trace_writer.emit("runtime.scheduling", {"tick": tick,
                    "jitter_s": jitter, "decision_interval_s": GGA_DECISION_INTERVAL_S},
                    elapsed_s=capture_start - started,
                    correlations={"observation_id": f"{episode_id}:{observations}"})
            capture_result = await manager.capture_screenshot_with_metadata(f"gga_obs_{observations:06d}.png")
            latest_capture_result = capture_result
            shot = capture_result.path
            capture_completed = time.monotonic()
            capture_metadata = dict(capture_result.metadata)
            source_visual_frame = capture_result.visual_frame
            if source_visual_frame is not None:
                if source_visual_frame.episode_id != episode_id:
                    visual_cross_episode_observations += 1
                if (time.monotonic() - source_visual_frame.captured_at_monotonic_s) > .2:
                    visual_stale_frame_ids.add(
                        (source_visual_frame.episode_id, source_visual_frame.frame_id))
                frame_identity = (source_visual_frame.episode_id, source_visual_frame.frame_id)
                if frame_identity in visual_consumed_frame_ids:
                    visual_duplicate_frame_observations += 1
                else:
                    visual_consumed_frame_ids.add(frame_identity)
            visual_processing_samples.append({
                "frame_id": capture_metadata.get("frame_id"),
                "visual_frame_id": capture_metadata.get("visual_frame_id"),
                "episode_id": capture_metadata.get("episode_id", episode_id),
                "source": capture_metadata.get("source"),
                "captured_at_monotonic_s": capture_metadata.get("captured_at_monotonic_s"),
                "timestamp_uncertain": capture_metadata.get("timestamp_uncertain"),
                "timestamp_uncertainty_s": capture_metadata.get("timestamp_uncertainty_s"),
                "receipt_monotonic_s": capture_metadata.get("receipt_monotonic_s"),
                "capture_fps": capture_metadata.get("capture_fps_observed"),
                "screencast_arrival_fps": capture_metadata.get("screencast_arrival_fps_observed"),
                "frame_age_s": capture_metadata.get("frame_age_s"),
                "frame_received_age_s": capture_metadata.get("frame_received_age_s"),
                "preprocessing_latency_s": capture_metadata.get("preprocessing_latency_s"),
                "screencast_frames_received": capture_metadata.get("screencast_frames_received"),
                "screencast_frames_accepted": capture_metadata.get("screencast_frames_accepted"),
                "screencast_frames_throttled": capture_metadata.get("screencast_frames_throttled"),
                "screencast_acknowledged": capture_metadata.get("screencast_acknowledged"),
                "screencast_ack_failures": capture_metadata.get("screencast_ack_failures"),
                "screencast_rejected_stale": capture_metadata.get("screencast_rejected_stale"),
                "preprocessing_s": capture_metadata.get("visual_preprocessing_s"),
                "queue_occupancy": capture_metadata.get("visual_preprocessing_queue_occupancy"),
                "dropped_frames": capture_metadata.get("visual_preprocessing_dropped"),
                "preprocessor_performance": capture_metadata.get("visual_preprocessing_performance"),
                "visual_worker_performance": capture_metadata.get("visual_worker_performance"),
                "primitive_latency_s": capture_metadata.get("visual_primitive_latency_s"),
                "primitive_dropped": capture_metadata.get("visual_primitive_dropped"),
            })
            source_capture_time = capture_metadata.get("captured_at_monotonic_s")
            capture_start = capture_completed
            if isinstance(source_capture_time, (int, float)) and source_capture_time <= capture_completed:
                capture_start = float(source_capture_time)
            image_suffix = capture_result.path.suffix or ".png"
            observation_id = f"{episode_id}:{observations}"
            if artifact_profile == "lean" and ram_store is not None:
                source_frame_id = int(capture_metadata.get("frame_id", observations))
                visual_frame_id = capture_metadata.get("visual_frame_id")
                agent_shot = ram_store.store(source_frame_id,
                    capture_result.compressed_data, image_suffix,
                    alias_frame_ids=((int(visual_frame_id),)
                        if visual_frame_id is not None else ()))
                saved_shot = agent_shot
                screenshot_alias = agent_shot
                archive_queued = None
                archive_enqueued_at = None
                if observations == 0:
                    queue_evidence(capture_result, observation_id, "initial_state")
            else:
                saved_shot = episode_dir / "observations" / f"observation_{observations:06d}{image_suffix}"
                agent_shot = episode_dir / "agent_observations" / saved_shot.name
                screenshot_alias = episode_dir / "screenshots" / saved_shot.name
                archive_queued = manager.archive_screenshot(capture_result,
                    (saved_shot, agent_shot, screenshot_alias))
                archive_enqueued_at = time.monotonic()
                if not archive_queued:
                    trace_writer.emit("runtime.screenshot_archive_deferred", {
                        "observation_id": observation_id,
                        "paths": [str(saved_shot), str(agent_shot), str(screenshot_alias)],
                        "reason": "archive_queue_full; bounded RAM fallback retained",
                    }, elapsed_s=capture_start - started,
                        correlations={"observation_id": observation_id})
            obs_t = time.monotonic() - started
            screenshot_latency = time.monotonic() - capture_start
            observation_latency.append(screenshot_latency)
            current_input_events, current_execution_events = _observation_events(
                actual_inputs_since_observation, execution_events_since_observation, capture_start,
                running_context=running_execution_contexts)
            interval_parent_ids = {item.get("parent_execution_id") for item in current_execution_events}
            interval_exec_ids = {item.get("execution_id") for item in current_execution_events}
            if (captured_held_keys and captured_held_execution and
                    captured_held_execution.get("execution_id") not in interval_parent_ids and
                    captured_held_execution.get("execution_id") not in interval_exec_ids):
                current_execution_events.append({
                    **captured_held_execution, "state": "running",
                    "held_keys": captured_held_keys,
                    "observed_at_monotonic_s": capture_start,
                })
            observation_result = dict(previous_result or {})
            if current_input_events:
                observation_result["actual_inputs"] = current_input_events
            if current_execution_events:
                observation_result["execution_events"] = current_execution_events
            if pending_abti_visual_pair is not None:
                confirmed_execution_ids = _confirmed_pair_execution_ids(
                    pending_abti_visual_pair["observation_id"], current_input_events)
                if confirmed_execution_ids:
                    pair_id = pending_abti_visual_pair["pair_id"]
                    queue_evidence(capture_result, observation_id,
                                   f"abti_visual_pair:{pair_id}:post")
                    trace_writer.emit("abti.visual_action_pair", {
                        "pair_id": pair_id,
                        "component": pending_abti_visual_pair["component"],
                        "pre_action_observation_id": pending_abti_visual_pair["observation_id"],
                        "post_action_observation_id": observation_id,
                        "execution_ids": confirmed_execution_ids[:8],
                        "confirmed_physical_execution": True,
                    }, correlations={"observation_id": observation_id,
                        "pre_action_observation_id": pending_abti_visual_pair["observation_id"]},
                        critical=True)
                    pending_abti_visual_pair = None
                else:
                    pending_abti_visual_pair["waited_observations"] += 1
                    if pending_abti_visual_pair["waited_observations"] >= 5:
                        trace_writer.emit("abti.visual_action_pair_unavailable", {
                            "pair_id": pending_abti_visual_pair["pair_id"],
                            "pre_action_observation_id": pending_abti_visual_pair["observation_id"],
                            "reason": "no_confirmed_physical_execution_within_five_observations",
                        }, correlations={"observation_id": observation_id}, critical=True)
                        pending_abti_visual_pair = None
            observation = HarnessObservation(
                step_index=decisions,
                t=obs_t,
                screenshot_path=agent_shot,
                screenshot_archive_path=saved_shot,
                visual_frame=capture_result.visual_frame,
                visual_results={key: capture_metadata.get(key) for key in (
                    "color_analysis", "visual_primitive_latency_s", "visual_primitive_dropped",
                    "visual_preprocessing_queue_occupancy", "visual_preprocessing_dropped",
                    "capture_fps_observed", "frame_age_s")},
                previous_result=observation_result,
                remaining_s=remaining,
                episode_id=episode_id,
                observation_id=f"{episode_id}:{observations}",
                captured_at_monotonic_s=capture_start,
                capture_completed_monotonic_s=capture_completed,
                capture_timestamp_uncertain=bool(capture_metadata.get("timestamp_uncertain", False)),
                action_outcome=ActionOutcome.from_result(observation_result),
                frame_history=tuple((frame.t, frame.screenshot_path) for frame in frames if frame.screenshot_path != saved_shot),
                recent_observations=tuple(
                    frame for frame in frames if frame.screenshot_path != saved_shot
                ),
                public_info={
                    "fps": 20,
                    "grid_frames": 4,
                    "watchdog_frames": 2,
                    "max_keys": 8,
                    "max_steps": 200,
                    "width": game.width,
                    "height": game.height,
                    "decision_deadline_monotonic_s": started + next_decision_boundary(
                        max(0.0, time.monotonic() - started)),
                },
                held_state={
                    "keys": captured_held_keys,
                    "buttons": captured_held_buttons,
                    "pointer": captured_pointer,
                },
                program_left_s=(
                    max(0.0, program_duration_s - (time.monotonic() - program_started_at))
                    if program_started_at is not None and program is not None and not program.done()
                    else 0.0
                ),
                last_action=previous_result or {},
                frame_number=round(obs_t * 20),
            )
            latest_observation = observation
            latest_observation_updated.set()
            observations += 1
            _write_jsonl(observation_path, {
                "step": observations - 1,
                "observation_id": observation.observation_id,
                "frame_id": capture_metadata.get("frame_id"),
                "episode_id": episode_id,
                "elapsed_s": round(obs_t, 4),
                "remaining_s": round(remaining, 4),
                "screenshot": (_episode_image_reference(screenshot_alias, episode_dir,
                    frame_id=capture_metadata.get("frame_id"))
                    if artifact_profile == "diagnostic" else None),
                "history_frames": len(observation.frame_history),
                "screenshot_capture_latency_s": round(screenshot_latency, 6),
                "capture_started_monotonic_s": capture_start,
                "capture_completed_monotonic_s": capture_completed,
                "capture_source": capture_metadata.get("source"),
                "capture_timestamp_monotonic_s": capture_metadata.get("captured_at_monotonic_s"),
                "capture_episode_id": capture_metadata.get("episode_id", episode_id),
                "capture_timestamp_uncertainty_s": capture_metadata.get("timestamp_uncertainty_s"),
                "capture_timestamp_uncertain": capture_metadata.get("timestamp_uncertain"),
                "loop_started_monotonic_s": loop_started_at,
                "boundary_wait_completed_monotonic_s": boundary_wait_completed_at,
                "pre_capture_completed_monotonic_s": pre_capture_completed_at,
                "archive_enqueued_monotonic_s": archive_enqueued_at,
                "scheduled_boundary_monotonic_s": started + tick * GGA_DECISION_INTERVAL_S,
                "boundary_lateness_s": round(
                    capture_start - (started + tick * GGA_DECISION_INTERVAL_S), 6),
            })
            if artifact_profile == "diagnostic":
                trace_writer.emit("runtime.observation_timing", {
                "observation_id": observation.observation_id,
                "decision_tick": tick,
                "capture_phase": "startup" if observations == 1 else "steady_state",
                "missed_boundaries": missed,
                "loop_started_monotonic_s": loop_started_at,
                "boundary_wait_completed_monotonic_s": boundary_wait_completed_at,
                "pre_capture_completed_monotonic_s": pre_capture_completed_at,
                "capture_started_monotonic_s": capture_start,
                "capture_completed_monotonic_s": capture_completed,
                "archive_enqueued_monotonic_s": archive_enqueued_at,
                "capture_provenance": capture_metadata,
                "archive_queue_accepted": archive_queued,
                "screenshot_capture_latency_s": round(screenshot_latency, 6),
                "scheduled_boundary_monotonic_s": started + tick * GGA_DECISION_INTERVAL_S,
                "boundary_lateness_s": round(
                    capture_start - (started + tick * GGA_DECISION_INTERVAL_S), 6),
                }, elapsed_s=obs_t, correlations={"observation_id": observation.observation_id})

            stop_sampling = asyncio.Event()
            sampler = asyncio.create_task(_sample_frames(
                manager, started=started, output=episode_dir,
                counter=frame_counter, result=frames, stop=stop_sampling,
                updated=latest_observation_updated,
                ram_store=ram_store,
            ))
            call_started = time.monotonic()
            if visual_processing_samples:
                source_visual_frame = capture_result.visual_frame
                visual_processing_samples[-1]["cpu_consumption_monotonic_s"] = call_started
                visual_processing_samples[-1]["frame_age_at_cpu_consumption_s"] = (
                    max(0.0, call_started - source_visual_frame.captured_at_monotonic_s)
                    if source_visual_frame is not None else None)
                if (source_visual_frame is not None and
                        call_started - source_visual_frame.captured_at_monotonic_s > .2 and
                        source_visual_frame.episode_id == episode_id):
                    visual_stale_frame_ids.add(
                        (source_visual_frame.episode_id, source_visual_frame.frame_id))
            previous_capture_request_id = None
            if isinstance(harness, VLMHarness) and harness.request_capture is not None:
                previous_capture_request_id = harness.capture_request_id
                harness.capture_request_id = f"{episode_id}:{decisions}"
            decision_completed_at: float | None = None
            decision_outcome = "failure"
            if isinstance(harness, VLMHarness):
                trace_writer.emit("model.request.created", {
                    "model_id": config.get("model"), "deadline_s": GGA_DECISION_LIMIT_S,
                }, elapsed_s=obs_t, correlations={
                    "request_id": f"{episode_id}:{decisions}",
                    "observation_id": observation.observation_id,
                }, critical=True)
            try:
                if cpu_controller:
                    proposal = await harness.decide(observation)
                    decision = proposal.decision
                    signal = getattr(harness, "_last_signal", None)
                    if (source_visual_frame is not None and signal is not None and
                            signal.new_evidence and signal.confidence > 0 and
                            signal.source_frame_id == source_visual_frame.frame_id and
                            signal.observation_id ==
                                f"{source_visual_frame.episode_id}:{source_visual_frame.frame_id}"):
                        visual_assessment_frame_ids.add(
                            (source_visual_frame.episode_id, source_visual_frame.frame_id))
                    proposal_valid = proposal.is_valid_for(observation, time.monotonic())
                    if not proposal_valid:
                        if isinstance(harness, HybridHarness):
                            harness.discard_pending_outcome()
                        decision = Decision(plan=decision.plan.empty(), note="stale CPU controller proposal")
                else:
                    proposal = None
                    proposal_valid = True
                    decision = await asyncio.wait_for(
                        harness.step(observation), timeout=GGA_DECISION_LIMIT_S
                    )
                decision_completed_at = time.monotonic()
                decision_outcome = "success"
            except asyncio.TimeoutError:
                decision_completed_at = time.monotonic()
                decision_outcome = "timeout"
                decision_timeouts += 1
                stop_sampling.set()
                await sampler
                timed_out_decision_s = time.monotonic() - call_started
                inference.append(timed_out_decision_s)
                previous_result = {"errors": [{"reason": "official 90 second decision deadline exceeded"}]}
                if isinstance(harness, VLMHarness):
                    timeout_event = {"request_id": f"{episode_id}:{decisions}",
                        "observation_id": observation.observation_id, "state": "timeout",
                        "latency_s": timed_out_decision_s,
                        "error": "official 90 second decision deadline exceeded"}
                    _write_jsonl(episode_dir / "model_responses.jsonl", timeout_event)
                    trace_writer.emit("model.response", timeout_event, elapsed_s=obs_t,
                        correlations={"request_id": timeout_event["request_id"],
                                      "observation_id": observation.observation_id}, critical=True)
                decisions += 1
                if artifact_profile == "lean":
                    queue_evidence(capture_result, observation.observation_id, "decision_timeout")
                _write_jsonl(trace_path, {
                    "step": decisions - 1,
                    "elapsed_s": round(obs_t, 4),
                    "inference_latency_s": timed_out_decision_s,
                    "decision_latency_s": timed_out_decision_s,
                    "screenshot_capture_latency_s": round(screenshot_latency, 6),
                    "timeout": True,
                    "action": None,
                })
                break
            except Exception as exc:
                decision_completed_at = time.monotonic()
                decision_outcome = "failure"
                stop_sampling.set()
                await sampler
                failure_latency = time.monotonic() - call_started
                if artifact_profile == "lean":
                    queue_evidence(capture_result, observation.observation_id, "decision_or_controller_failure")
                action_failures += 1
                if isinstance(harness, VLMHarness):
                    client = getattr(harness, "_client", None)
                    interaction = client.pop_logged_interaction() if client is not None else None
                    request_id = (harness.capture_request_id or observation.observation_id
                                  if harness.request_capture is not None
                                  else f"{episode_id}:{decisions}")
                    if isinstance(interaction, dict) and interaction.get("raw_message_sent"):
                        request_payload, image_parts = redact_multimodal_request(
                            interaction["raw_message_sent"])
                        request_record = {"request_id": request_id,
                            "observation_id": observation.observation_id,
                            "created_at_monotonic_s": call_started,
                            "request_payload": request_payload, "image_parts": image_parts,
                            "model_id": config.get("model"),
                            "request_attempts": interaction.get("request_attempts"),
                            "screenshot_references": [{"path": _episode_image_reference(
                                screenshot_alias, episode_dir, frame_id=capture_metadata.get("frame_id")),
                                "role": "current", "captured_at_gameplay_s": obs_t}]}
                        if harness.request_capture is None:
                            _write_jsonl(episode_dir / "model_requests.jsonl", request_record)
                            trace_writer.emit("model.request", request_record, elapsed_s=obs_t,
                                correlations={"request_id": request_id,
                                              "observation_id": observation.observation_id}, critical=True)
                    failure_event = {"request_id": request_id,
                        "observation_id": observation.observation_id, "state": "failed",
                        "latency_s": failure_latency,
                        "request_attempts": (interaction.get("request_attempts")
                            if isinstance(interaction, dict) else None),
                        "error": f"{type(exc).__name__}: {exc}"}
                    _write_jsonl(episode_dir / "model_responses.jsonl", failure_event)
                    trace_writer.emit("model.response", failure_event, elapsed_s=obs_t,
                        correlations={"request_id": failure_event["request_id"],
                                      "observation_id": observation.observation_id}, critical=True)
                _write_jsonl(trace_path, {"step": decisions, "elapsed_s": round(obs_t, 4),
                    "error": f"{type(exc).__name__}: {exc}", "decision_latency_s": failure_latency})
                break
            finally:
                if isinstance(harness, VLMHarness) and harness.request_capture is not None:
                    harness.capture_request_id = previous_capture_request_id
                capture_in_progress = False
                stop_sampling.set()
                await sampler
                completed_at = decision_completed_at or time.monotonic()
            if isinstance(harness, HybridHarness):
                previous_processing_phases = dict(
                    harness.last_trace.get("decision_phase_latency_s") or {})
                previous_processing_phases["observation_processing"] = max(
                    0.0, call_started - capture_completed)
                previous_processing_phases["decision_to_completion"] = max(
                    0.0, completed_at - call_started)
                if artifact_profile == "diagnostic":
                    trace_writer.emit("runtime.decision_timing", {
                    "observation_id": observation.observation_id,
                    "decision_started_monotonic_s": call_started,
                    "decision_completed_monotonic_s": completed_at,
                    "decision_latency_s": round(completed_at - call_started, 6),
                    "outcome": decision_outcome,
                    }, elapsed_s=time.monotonic() - started,
                        correlations={"observation_id": observation.observation_id})
            macro_proposal = (
                proposal.macro_proposal
                if proposal is not None and isinstance(harness, HybridHarness)
                else None
            )
            if (isinstance(harness, HybridHarness) and active_macro is not None and
                    active_macro_proposal is not None and
                    _macro_scene_transitioned(active_macro_proposal.request.source_scene_id,
                                              harness.last_trace.get("scene_id"))):
                await interrupt_active_macro("scene_change")
            if (isinstance(harness, HybridHarness) and active_macro is not None and
                    active_macro_proposal is not None and
                    not harness._applicability_matches(active_macro_proposal, observation,
                                                      during_execution=True)):
                await interrupt_active_macro("applicability_changed")
            if (isinstance(harness, HybridHarness) and active_macro is not None and
                    harness._pending_execution_interrupt_reason):
                await interrupt_active_macro(harness._pending_execution_interrupt_reason)
            if (isinstance(harness, HybridHarness) and active_macro is not None and
                    harness.explorer.last_survival_signal is not None and
                    (harness.explorer.last_survival_signal.health_loss or
                     harness.explorer.last_survival_signal.threat_closing)):
                await interrupt_active_macro("survival_threat")
            inference_s = time.monotonic() - call_started
            inference.append(inference_s)
            decisions += 1
            candidate_trace = getattr(harness, "last_trace", {})
            trace = candidate_trace if isinstance(candidate_trace, Mapping) else {}
            lifecycle = trace.get("lifecycle") or {}
            if abti_debug:
                planned_action = decision.plan.actions[0] if decision.plan.actions else None
                debug_trace = dict(trace)
                if isinstance(harness, HybridHarness):
                    explorer = harness.explorer
                    scores = list(getattr(explorer, "last_selection_scores", ()) or ())
                    candidate_id = trace.get("selected_candidate_id") or trace.get("cpu_candidate_id")
                    selected_score = next((row for row in scores
                        if str(row.get("candidate_id") or "") == str(candidate_id)), None)
                    if selected_score:
                        selected_index = selected_score.get("index")
                        if isinstance(selected_index, int) and 0 <= selected_index < len(explorer.candidates):
                            try:
                                debug_trace.setdefault("selected_expected_effect",
                                    explorer._expected_effect(explorer.candidates[selected_index]))
                            except (AttributeError, TypeError, ValueError):
                                pass
                        terms = selected_score.get("score_components") or {
                            key: value for key, value in selected_score.items()
                            if key.endswith(("_bonus", "_preference", "_penalty")) and
                                isinstance(value, (int, float)) and value != 0}
                        rationale = ", ".join(f"{key}={value:.3g}" for key, value in
                            sorted(terms.items(), key=lambda item: -abs(float(item[1])))[:4]
                            if isinstance(value, (int, float)))
                        if rationale:
                            debug_trace.setdefault("selection_rationale", "selected score terms: " + rationale)
                    alternatives = [row for row in scores if str(row.get("candidate_id") or "") !=
                        str(candidate_id)]
                    if alternatives:
                        alternative = max(alternatives,
                            key=lambda row: float(row.get("final_score", row.get("score", float("-inf")))))
                        alternative_index = alternative.get("index")
                        alternative_action = (explorer.candidates[alternative_index]
                            if isinstance(alternative_index, int) and
                            0 <= alternative_index < len(explorer.candidates) else alternative.get("action"))
                        alternative_effect = alternative.get("expected_effect")
                        if alternative_effect is None and alternative_action is not None:
                            try:
                                alternative_effect = explorer._expected_effect(alternative_action)
                            except (AttributeError, TypeError, ValueError):
                                pass
                        debug_trace.setdefault("strongest_alternative", {
                            "candidate_id": alternative.get("candidate_id"),
                            "score": alternative.get("final_score", alternative.get("score")),
                            "action": alternative_action,
                            "expected_effect": alternative_effect})
                previous_functional_signature = _record_abti_functional_debug_transition(
                    trace_writer, capture_result, observation.observation_id, obs_t,
                    debug_trace, decision, planned_action, previous_functional_signature,
                    queue_evidence, execution_feedback=previous_result)
            if artifact_profile == "lean" and isinstance(harness, HybridHarness):
                significant_reason = None
                if lifecycle.get("transition"):
                    significant_reason = "lifecycle_transition"
                elif trace.get("objective_reward_events"):
                    significant_reason = "objective_reward"
                elif trace.get("learned_penalty_effect"):
                    significant_reason = "action_rejection_or_learning"
                elif trace.get("proposal_id"):
                    significant_reason = "strategic_decision"
                request_routes = harness.metrics.get("capability_request_routes", ())
                latest_route = request_routes[-1] if request_routes else {}
                if (latest_route.get("request_type") == "entity_discovery" and
                        latest_route.get("observation_id") == observation.observation_id):
                    significant_reason = "entity_discovery_source"
                if significant_reason:
                    queue_evidence(capture_result, observation.observation_id, significant_reason)
                # Keep bounded visual pairs for later independent assessment.
                # The next observation is retained only after the runtime has
                # confirmed a physical execution; sampling never changes policy.
                if pending_abti_visual_pair is None and sum(abti_visual_pair_counts.values()) < abti_visual_pair_limit:
                    component = ("cpu" if cpu_controller else
                        "tactical" if trace.get("tactical_recommendation") else "strategic")
                    if abti_visual_pair_counts[component] < abti_visual_pair_component_limit:
                        pair_id = f"{episode_id}:abti:{decisions - 1}"
                        queue_evidence(capture_result, observation.observation_id,
                                       f"abti_visual_pair:{pair_id}:pre")
                        pending_abti_visual_pair = {"pair_id": pair_id, "waited_observations": 0,
                            "component": component,
                            "observation_id": observation.observation_id}
                        abti_visual_pair_counts[component] += 1
            if decision.model_request and not isinstance(harness, HybridHarness):
                request_payload, image_parts = redact_multimodal_request(decision.model_request)
                request_id = f"{episode_id}:{decisions - 1}"
                screenshot_refs = []
                if artifact_profile == "lean":
                    frame_id = int(capture_metadata.get("frame_id", -1))
                    if frame_id in evidence_frame_ids:
                        screenshot_refs.append({"frame_id": frame_id,
                            "observation_id": observation.observation_id,
                            "path": f"evidence/frame_{frame_id:08d}.jpg", "available": True})
                else:
                    for reference in decision.model_screenshot_references or [{
                        "path": str(saved_shot), "role": "current", "captured_at_gameplay_s": obs_t,
                    }]:
                        archived = _screenshot_reference(episode_dir, reference)
                        if archived is not None:
                            screenshot_refs.append(archived)
                request_record = {
                    "request_id": request_id, "observation_id": observation.observation_id,
                    "created_at_monotonic_s": call_started,
                    "request_payload": request_payload, "image_parts": image_parts,
                    "screenshot_references": screenshot_refs,
                    "model_id": config.get("model"),
                    "model_configuration": config.get("resolved_inference_configuration"),
                }
                response_record = {
                    "request_id": request_id, "observation_id": observation.observation_id,
                    "response_arrived_monotonic_s": time.monotonic(),
                    "raw_response": decision.model_raw_response or decision.model_output,
                    "parsed_actions": decision.plan.actions, "finish_reason": decision.finish_reason,
                    "usage": decision.usage, "provider_metadata": decision.provider_metadata,
                    "inference_latency_s": inference_s,
                }
                if harness.request_capture is None:
                    _write_jsonl(episode_dir / "model_requests.jsonl", request_record)
                    trace_writer.emit("model.request", request_record, elapsed_s=obs_t,
                        correlations={"request_id": request_id,
                                      "observation_id": observation.observation_id}, critical=True)
                _write_jsonl(episode_dir / "model_responses.jsonl", response_record)
                trace_writer.emit("model.response", response_record, elapsed_s=obs_t,
                    correlations={"request_id": request_id,
                                  "observation_id": observation.observation_id}, critical=True)
            if decision.usage:
                for key, value in decision.usage.items():
                    if isinstance(value, (int, float)) and not isinstance(value, bool):
                        usage[key] = usage.get(key, 0) + int(value)
            action = decision.plan.actions[0] if decision.plan.actions else None
            try:
                executed_actions = validate_actions(
                    _adapt_gga_actions(game.game_id, decision.plan.actions))
            except (ValueError, TypeError) as exc:
                executed_actions = []
                action_failures += 1
                if isinstance(harness, HybridHarness):
                    harness.metrics["proposal_execution_failures"] += 1
                previous_result = {"actions": [], "errors": [{"reason": f"action validation: {exc}"}]}
            if artifact_profile == "lean" and isinstance(harness, HybridHarness):
                live_trace = harness.last_trace
                hybrid_record = {key: live_trace.get(key) for key in (
                    "scene_id", "selected_execution_mode", "lifecycle", "objective_reward_events",
                    "action_effects", "internal_reward_updates", "guidance_effect",
                    "tactical_recommendation", "execution_lifecycle_owner",
                    "decision_phase_latency_s", "decision_phase_monotonic_s",
                    "entity_tracking")
                    if live_trace.get(key) is not None}
                # Keep entity-recognition evidence in the authoritative lean
                # trace. Older in-process harnesses may not populate the
                # expanded trace snapshot, so read the validated published
                # worker result here while the current observation is known.
                if harness.capabilities.entity_tracking:
                    entity_snapshot = _entity_tracking_trace(harness)
                    hybrid_record["entity_tracking"] = entity_snapshot
                    # Retain the exact source images behind published entity
                    # rows while they are still in the bounded RAM frame ring.
                    # This makes later box overlays auditable and prevents the
                    # ordinary evidence cap from evicting all detection frames.
                    if ram_store is not None:
                        for row in entity_snapshot.get("tracks", ()):
                            source_frame_id = row.get("frame_id")
                            if source_frame_id is None:
                                continue
                            track_id = str(row.get("track_id") or
                                f"{row.get('entity_type')}:{row.get('semantic_role')}")
                            try:
                                source_s = float(row.get("captured_at_monotonic_s"))
                                centroid = tuple(float(value) for value in row.get("centroid", ()))
                                if len(centroid) != 2 or not all(math.isfinite(value) for value in centroid):
                                    continue
                            except (TypeError, ValueError, OverflowError):
                                continue
                            previous = entity_evidence_samples.get(track_id)
                            moved = (previous is not None and
                                math.dist(previous[1], centroid) >= 20.0)
                            reappeared = (previous is not None and
                                previous[2] > 0 and int(row.get("missed_observations", 0)) == 0)
                            time_sample = previous is None or source_s - previous[0] >= 2.5
                            if not (previous is None or moved or reappeared or time_sample):
                                continue
                            entity_evidence_samples[track_id] = (source_s, centroid,
                                int(row.get("missed_observations", 0)))
                            source_capture = ram_store.frame_capture(int(source_frame_id))
                            if source_capture is not None:
                                queue_evidence(source_capture,
                                    str(row.get("source_observation_id") or
                                        f"{episode_id}:{source_frame_id}"),
                                    "entity_tracking_source")
                explorer_record = {
                    "internal_reward_updates": list(harness.last_reward_updates),
                    "recovery_count": harness.recovery_count,
                    "trial_horizon_s": harness.last_trial_horizon_s,
                    "selected_action_index": live_trace.get("selected_candidate_index"),
                    "selected_candidate_id": live_trace.get("selected_candidate_id"),
                    "selected_trial_id": live_trace.get("selected_trial_id"),
                }
            else:
                hybrid_record = dict(harness.last_trace) if isinstance(harness, HybridHarness) else None
                explorer_record = ({"action_effectiveness": {
                    f"{context}:{action}": values for (context, action), values in harness.stats.items()},
                    "internal_reward_updates": list(harness.last_reward_updates),
                    "recovery_count": harness.recovery_count,
                    "objectives": list(harness.objective_categories),
                    "trial_horizon_s": harness.last_trial_horizon_s,
                    "selected_action_index": (explorer_for_trace.last_selected_action_index
                        if (explorer_for_trace := (harness.explorer if isinstance(harness, HybridHarness)
                            else harness if isinstance(harness, AdaptiveExplorer) else None)) else None),
                    "selected_candidate_id": (explorer_for_trace.last_selected_candidate_id
                        if explorer_for_trace else None),
                    "selected_trial_id": (explorer_for_trace.last_selected_trial_id
                        if explorer_for_trace else None)}
                    if cpu_controller else None)
            _write_jsonl(trace_path, {
                "step": decisions - 1,
                "source_frame_id": capture_metadata.get("frame_id"),
                "elapsed_s": round(obs_t, 4),
                "decision_started_monotonic_s": call_started,
                "decision_completed_monotonic_s": time.monotonic(),
                "inference_latency_s": round(inference_s, 6),
                "decision_latency_s": round(inference_s, 6),
                "screenshot_capture_latency_s": round(screenshot_latency, 6),
                "observation_processing_s": round(max(0.0, call_started - capture_completed), 6),
                "materialization_latency_s": (round(float(getattr(
                    getattr(harness, "_ram_screenshot_store", None), "last_materialization_s", 0.0)), 6)
                    if isinstance(harness, HybridHarness) else 0.0),
                "execution_latency_s": round(max(0.0, time.monotonic() - call_started), 6),
                "phase_attribution": (dict(harness.last_trace.get("decision_phase_latency_s") or {})
                    if isinstance(harness, HybridHarness) else {}),
                "decision_phase_monotonic_s": (dict(harness.last_trace.get(
                    "decision_phase_monotonic_s") or {}) if isinstance(harness, HybridHarness) else {}),
                "action": action,
                "observation_id": observation.observation_id,
                "held_state": observation.held_state,
                "program_left_s": observation.program_left_s,
                "executed_actions": executed_actions,
                "usage": decision.usage,
                "previous_action_result": previous_result,
                "finish_reason": decision.finish_reason,
                "thinking": decision.thinking,
                "controller_id": harness.controller_id if cpu_controller else "vlm",
                "proposal_valid": proposal_valid,
                "assessment": (
                    {
                        "visual_change": harness._last_signal.visual_change,
                        "stagnated": harness._last_signal.stagnated,
                        "evidence": list(harness._last_signal.evidence),
                        "confidence": harness._last_signal.confidence,
                        "source_frame_id": harness._last_signal.source_frame_id,
                        "measured_at_monotonic_s": harness._last_signal.measured_at_monotonic_s,
                        "new_evidence": harness._last_signal.new_evidence,
                    } if cpu_controller and harness._last_signal else None
                ),
                "explorer": explorer_record,
                "hybrid": hybrid_record,
                "macro_runtime": ({
                    "active": active_macro is not None,
                    "source": active_macro.source if active_macro else None,
                    "scene_id": getattr(harness, "scene_id", None),
                } if isinstance(harness, HybridHarness) else None),
            })
            # Ownership revocation and physical release are immediate on the control
            # path; only the successor's new press waits for its 200 ms grid boundary.
            proposed_controller_id = (proposal.controller_id if proposal is not None
                                      else getattr(harness, "controller_id", "vlm"))
            proposed_candidate_id = (
                proposal.candidate_id if proposal is not None else
                harness.last_trace.get("cpu_candidate_id") if isinstance(harness, HybridHarness) else None
            )
            proposed_trial_id = (proposal.candidate_trial_id if proposal is not None else None)
            explorer_for_execution = (harness.explorer if isinstance(harness, HybridHarness) else
                                       harness if isinstance(harness, AdaptiveExplorer) else None)
            trial_event = (getattr(explorer_for_execution, "last_trial_event", None) or {})
            trial_interrupt_reason = trial_event.get("interruption_reason")
            urgent_cpu_interrupt = trial_interrupt_reason in {
                "confirmed_rejection", "objective_regression", "emerging_threat",
                "confirmed_scene_transition", "candidate_unavailable",
            } or bool(proposal is not None and "visual lifecycle" in
                      str(proposal.decision.note or ""))
            same_owner_finite_action = bool(
                cpu_controller and macro_proposal is None and active_macro is None and
                proposal is not None and proposed_controller_id == getattr(harness, "controller_id", None) and
                should_defer_finite_cpu_action(execution_context,
                    cpu_controller_id=str(getattr(harness, "controller_id", "")),
                    proposed_controller_id=proposed_controller_id,
                    execution_active=program is not None and not program.done(),
                    urgent_interruption=urgent_cpu_interrupt)
            )
            preserve_running_cpu_execution = bool(
                not urgent_cpu_interrupt and (same_owner_finite_action or (cpu_controller and macro_proposal is None and
                    proposal is not None and proposed_controller_id == getattr(harness, "controller_id", None) and
                    len(executed_actions) == 1 and program is not None and not program.done() and
                    same_running_cpu_execution(executed_actions[0], execution_context,
                        controller_id=proposed_controller_id, candidate_id=proposed_candidate_id,
                        trial_id=proposed_trial_id, urgent_interruption=urgent_cpu_interrupt)))
            )
            same_owner_key_transition = bool(
                cpu_controller and len(executed_actions) == 1 and
                executed_actions[0].get("action") == "set_keys" and held_execution and
                held_execution.get("controller_id") == proposed_controller_id and
                not urgent_cpu_interrupt
            )
            if (proposal is not None and proposal.release_inputs and
                    not same_owner_key_transition and not preserve_running_cpu_execution):
                handoff_reason = ("lifecycle_action_priority"
                    if "visual lifecycle" in str(proposal.decision.note or "") else
                    str(trial_interrupt_reason) if (proposal.controller_id ==
                        getattr(harness, "controller_id", None) and trial_interrupt_reason) else
                    "controller_handoff")
                if active_macro is not None:
                    await interrupt_active_macro(handoff_reason)
                elif program is not None and not program.done():
                    program.cancel(handoff_reason)
                    with contextlib.suppress(asyncio.CancelledError, Exception):
                        await program
                    program = None
                    collect_program_outcome()
                await _release_inputs(executor, context=execution_context, owner=held_execution)
                held_execution.clear()
            elif preserve_running_cpu_execution and trace_writer is not None:
                trace_writer.emit("action.execution_retained", {
                    "execution_id": execution_context.get("execution_id"),
                    "candidate_id": execution_context.get("candidate_id"),
                    "trial_id": execution_context.get("trial_id"),
                    "requested_candidate_id": proposed_candidate_id,
                    "requested_trial_id": proposed_trial_id,
                    "reason": ("same_cpu_trial" if execution_context.get("trial_id") == proposed_trial_id
                               else "finite_action_completion_before_replacement"),
                }, elapsed_s=max(0.0, time.monotonic() - started),
                   correlations={"execution_id": execution_context.get("execution_id"),
                                 "candidate_id": execution_context.get("candidate_id")})
            if decision.stop or decision.report or not proposal_valid:
                # GGA episodes run for their fixed real-time budget. The V0
                # reporting/stop affordance is not an episode-termination action
                # in this environment, so interpret it as a skip and keep the
                # current input program alive.
                previous_result = {"actions": [], "errors": []}
                if cpu_controller:
                    await _until_boundary(started)
                continue
            if time.monotonic() - started >= duration_s:
                break
            await _until_boundary(started)
            collect_program_outcome()
            if cpu_controller:
                proposal_valid = proposal.is_valid_for(observation, time.monotonic())
                if not proposal_valid:
                    if isinstance(harness, HybridHarness):
                        harness.discard_pending_outcome()
                    previous_result = {"actions": [], "errors": [{"reason": "CPU proposal expired before grid boundary"}]}
                    _write_jsonl(trace_path, {
                        "step": decisions - 1,
                        "elapsed_s": round(time.monotonic() - started, 4),
                        "controller_id": harness.controller_id,
                        "proposal_valid_at_execution": False,
                        "execution_error": "proposal expired before grid boundary",
                    })
                    continue
            if (isinstance(harness, HybridHarness) and macro_proposal is not None and
                    macro_proposal.action_program is not None):
                macro = macro_proposal.action_program
                macro_rejected = False
                try:
                    macro = _adapt_and_validate_macro(
                        harness, macro_proposal, macro, game_id=game.game_id,
                        max_horizon_s=getattr(harness, "macro_horizon_s", 5.0),
                        validate_action=validate_actions)
                except (TypeError, ValueError) as exc:
                    _write_jsonl(macro_events_path, {
                        "status": "rejected", "reason": str(exc),
                        "elapsed_s": round(time.monotonic() - started, 4),
                        "source": macro_proposal.action_program.source,
                    })
                    macro_proposal = None
                    macro = None
                    macro_rejected = True
                if macro is not None:
                    current_scene_id = harness.scene_id
                    applicability_checked_at = time.monotonic()
                    valid_macro = macro_proposal.is_action_program_valid_for(
                        observation, applicability_checked_at, scene_id=current_scene_id,
                    ) and harness._applicability_matches(macro_proposal, observation)
                    if not valid_macro:
                        age = time.monotonic() - macro_proposal.request.observation_monotonic_s
                        if age > macro.max_observation_age_s:
                            reason = "expired_before_execution"
                            terminal_state = "expired"
                        else:
                            harness.metrics["macro_scene_invalidations"] += 1
                            reason = "scene_or_episode_changed_before_execution"
                            terminal_state = "rejected"
                        harness._record_rejection(reason)
                        harness._record_macro_terminal(
                            macro_proposal, state=terminal_state, reason=reason)
                        _write_jsonl(macro_events_path, {
                            "status": "rejected", "reason": reason,
                            "elapsed_s": round(time.monotonic() - started, 4),
                            "source": macro.source,
                        })
                        macro_rejected = True
                        macro_proposal = None
                    else:
                        if active_macro is not None:
                            await interrupt_active_macro("replaced_by_new_macro")
                        if program is not None and not program.done():
                            program.cancel("replaced_by_new_macro")
                            with contextlib.suppress(asyncio.CancelledError, Exception):
                                await program
                        await _release_inputs(executor, context=execution_context, owner=held_execution)
                        active_macro = macro
                        active_macro_proposal = macro_proposal
                        last_macro_action_completed_at = None
                        active_macro_started_at = time.monotonic()
                        active_macro_id = macro_proposal.macro_id or uuid.uuid4().hex
                        held_execution.clear()
                        held_execution.update({
                            "execution_id": active_macro_id,
                            "controller_id": (getattr(active_macro_proposal, "controller_id", None)
                                              or getattr(harness, "controller_id", "hybrid")),
                            "candidate_id": None,
                            "source_observation_id": macro_proposal.request.observation_id,
                            "actions": list(macro.actions),
                        })
                        action_reply_at = active_macro_started_at
                        program_started_at = active_macro_started_at
                        program_duration_s = macro.duration_s
                        program = asyncio.create_task(execute_compiled_macro(
                            macro, capture_started_at=capture_start,
                            decision_index=decisions - 1,
                            execution_id=active_macro_id,
                            source_observation_id=macro_proposal.request.observation_id,
                        ))
                        held_buttons.clear()
                        harness.metrics["macros_accepted"] += 1
                        harness._record_macro_selection(macro_proposal, mode="macro",
                            execution_owner=f"macro:{active_macro_id}")
                        if getattr(harness, "response_mode", None) in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", "v8.1b-coaching", "v8.1c-coaching", "v8.1d-coaching", "v8.1f-coaching"}:
                            harness.metrics["macro_acceptance_successes"] += 1
                            harness.metrics["macro_execution_attempts"] += 1
                        harness.discard_pending_outcome()
                        previous_result = {
                            "actions": [{"action": "macro_step", **action} for action in macro.actions],
                            "errors": [], "macro_active": True,
                        }
                        _write_jsonl(macro_events_path, {
                            "status": "started", "elapsed_s": round(time.monotonic() - started, 4),
                            "source": macro.source, "actions": list(macro.actions),
                            "duration_s": macro.duration_s,
                            "max_horizon_s": getattr(harness, "macro_horizon_s", 5.0),
                            "age_s": applicability_checked_at - macro_proposal.request.observation_monotonic_s,
                            "max_age_s": macro.max_observation_age_s,
                            "scene_id": current_scene_id,
                            "coordinate_sensitive": macro.coordinate_sensitive,
                            "macro_id": macro_proposal.macro_id,
                            "proposal_id": macro_proposal.proposal_id,
                        })
                        harness.metrics["macro_events"].append({
                            "macro_id": macro_proposal.macro_id,
                            "proposal_id": macro_proposal.proposal_id,
                            "state": "accepted",
                            "task_created": True,
                        })
                if macro_rejected:
                    original_macro = getattr(proposal, "macro_proposal", None)
                    if original_macro is not None:
                        execution_events_since_observation.append({
                            "execution_id": original_macro.macro_id,
                            "state": "failed",
                            "completed_at_monotonic_s": time.monotonic(),
                            "source_observation_id": original_macro.request.observation_id,
                        })
                        harness._set_macro_effective_mode(original_macro,
                            mode="cpu", reason="runtime_macro_rejected", execution_owner=harness.controller_id)
                        harness._record_macro_selection(original_macro,
                            mode="cpu", execution_owner=harness.controller_id)
                    try:
                        executed_actions = ([] if harness.last_trace.get("execution_lifecycle_owner") else _validated_cpu_macro_fallback(
                            harness, game.game_id, validate_actions))
                    except (TypeError, ValueError) as exc:
                        executed_actions = []
                        action_failures += 1
                        previous_result = {"actions": [], "errors": [
                            {"reason": f"CPU macro fallback validation: {exc}"}]}
                    if executed_actions:
                        action = executed_actions[0]
                        # The CPU candidate was computed before macro arbitration.
                        harness.last_trace["macro_fallback_selected"] = True
            if (isinstance(harness, HybridHarness) and active_macro is not None and
                    program is not None and not program.done()):
                harness.discard_pending_outcome()
                harness.metrics["cpu_decisions_suppressed"] = int(
                    harness.metrics.get("cpu_decisions_suppressed", 0)
                ) + 1
                previous_result = {
                    "actions": [], "errors": [], "macro_active": True,
                    "macro_source": active_macro.source,
                }
                continue
            if executed_actions:
                selected_controller_id = (harness.controller_id if isinstance(harness, HybridHarness)
                                          and harness.last_trace.get("macro_fallback_selected") else
                                          proposal.controller_id if proposal is not None
                                          else getattr(harness, "controller_id", "vlm"))
                if (isinstance(harness, HybridHarness) and selected_controller_id == harness.controller_id
                        and macro_proposal is None and not harness.last_trace.get("immediate_proposal_used")):
                    harness.metrics["cpu_fallback_decisions"] += 1
                selected_candidate_id = (
                    (harness.last_trace.get("cpu_candidate_id")
                     if isinstance(harness, HybridHarness) and
                     harness.last_trace.get("macro_fallback_selected") else
                     proposal.candidate_id) if proposal is not None and
                    not (isinstance(harness, HybridHarness) and
                         harness.last_trace.get("immediate_proposal_used")) and
                    macro_proposal is None else None
                )
                repeated_held_keys = (cpu_controller and len(executed_actions) == 1 and
                    same_owned_held_action(executed_actions[0], executor, held_execution,
                                           selected_controller_id))
                if repeated_held_keys:
                    # The physical key hold spans logical trial boundaries. Keep
                    # the original dispatch identity and record the current
                    # logical trial separately for subsequent outcome learning.
                    held_execution["continued_trial_ids"] = list(dict.fromkeys(
                        [*(held_execution.get("continued_trial_ids") or []),
                         *([proposal.candidate_trial_id] if proposal is not None and
                            proposal.candidate_trial_id else [])]
                    ))
                    held_execution["active_candidate_id"] = selected_candidate_id
                    held_execution["active_context_key"] = (
                        proposal.candidate_context_key if proposal is not None else None
                    )
                    if (proposal is not None and proposal.candidate_id and
                            proposal.candidate_trial_id):
                        active_explorer = (harness.explorer if isinstance(harness, HybridHarness)
                                           else harness)
                        active_explorer.confirm_physical_dispatch(
                            proposal.candidate_id, proposal.candidate_trial_id,
                            time.monotonic(), continuing_held_input=True)
                if not repeated_held_keys and not preserve_running_cpu_execution:
                    release_owner = dict(held_execution)
                    action_reply_at = time.monotonic()
                    execution_id = uuid.uuid4().hex
                    if isinstance(harness, HybridHarness):
                        response_id = harness.last_trace.get("proposal_id")
                        if response_id:
                            mode = ("immediate" if harness.last_trace.get("immediate_proposal_used") else
                                    "cpu" if selected_controller_id == harness.controller_id else "controller")
                            response_dispatches[execution_id] = (response_id, mode, selected_controller_id)
                    if (isinstance(harness, HybridHarness) and
                            harness.last_trace.get("guidance_influenced_cpu") and
                            not harness.last_trace.get("immediate_proposal_used") and
                            macro_proposal is None):
                        harness.metrics["decisions_influenced"] += 1
                    tactical_recommendation = ((harness.last_trace.get("tactical_recommendation") or {})
                        if isinstance(harness, HybridHarness) else {})
                    tactical_request_id = (tactical_recommendation.get("request_id")
                        if tactical_recommendation.get("selected") and selected_candidate_id and
                           tactical_recommendation.get("candidate_id") == selected_candidate_id else None)
                    if len(executed_actions) == 1 and executed_actions[0].get("action") == "set_keys":
                        held_execution.clear()
                        held_execution.update({
                            "execution_id": execution_id,
                            "controller_id": selected_controller_id,
                            "candidate_id": selected_candidate_id,
                            "trial_id": (getattr(proposal, "candidate_trial_id", None)
                                         if proposal is not None else None),
                            "context_key": (getattr(proposal, "candidate_context_key", None)
                                            if proposal is not None else None),
                            "scene_id": (getattr(proposal, "candidate_scene_id", None)
                                         if proposal is not None else None),
                            "source_observation_id": observation.observation_id,
                            "tactical_request_id": tactical_request_id,
                            "actions": executed_actions,
                        })
                    elif held_execution:
                        held_execution.clear()
                    same_owner_key_transition = bool(
                        len(executed_actions) == 1 and
                        executed_actions[0].get("action") == "set_keys" and release_owner and
                        release_owner.get("controller_id") == selected_controller_id and
                        not urgent_cpu_interrupt
                    )
                    program = await _replace_program(
                        executor, manager, program, executed_actions,
                        execution_metrics, capture_start, action_events_path, decisions - 1,
                        execution_id=execution_id,
                        controller_id=selected_controller_id,
                        candidate_id=selected_candidate_id,
                        trial_id=(getattr(proposal, "candidate_trial_id", None)
                                  if proposal is not None and macro_proposal is None else None),
                        context_key=(getattr(proposal, "candidate_context_key", None)
                                     if proposal is not None and macro_proposal is None else None),
                        scene_id=(getattr(proposal, "candidate_scene_id", None)
                                  if proposal is not None and macro_proposal is None else None),
                        source_observation_id=observation.observation_id,
                        tactical_request_id=tactical_request_id,
                        execution_events=execution_events_since_observation,
                        execution_context=execution_context,
                        release_owner=release_owner,
                        preserve_inputs_for_same_owner_key_transition=same_owner_key_transition,
                        on_action_completed=confirm_completed_cpu_action,
                    )
                    held_buttons.clear()
                    program_started_at = time.monotonic()
                    program_duration_s = sum(
                        float(action.get("duration", 0.05 if action.get("action") in {"click", "press_key", "press_keys"} else 0.2))
                        for action in executed_actions
                        if isinstance(action, dict)
                    )
                previous_result = ({"actions": [], "errors": [], "action_deferred": True,
                                    "active_execution_id": execution_context.get("execution_id")}
                                   if preserve_running_cpu_execution else
                                   {"actions": executed_actions, "errors": []})
            elif not executed_actions:
                # Empty response corresponds to the official `skip` action: leave the
                # currently running input program untouched.
                previous_result = {"actions": [], "errors": []}

        collect_program_outcome()

        if started is None:
            raise RuntimeError("episode clock did not start")
        elapsed = min(duration_s, max(0.0, time.monotonic() - started))
        if manager.page is not None:
            try:
                reading = await manager.page.evaluate(SCORE_READ_SCRIPT, {
                    "gameId": game.game_id,
                    "elapsed": elapsed,
                })
            except Exception as exc:
                reading = {"error": f"{type(exc).__name__}: {exc}"}
            if isinstance(reading, dict) and isinstance(reading.get("value"), (int, float)):
                raw_best = float(reading["value"])
                reader_source = str(reading.get("source") or "unknown")
                reader_estimated = bool(reading.get("estimated"))
        if sampled_best[0] is not None and (
            raw_best is None
            or (sampled_best[0] < raw_best if game.direction == "minimize" else sampled_best[0] > raw_best)
        ):
            raw_best = sampled_best[0]
            reader_source = sampled_source[0]
            reader_estimated = sampled_estimated[0]
        if executor is not None and manager is not None:
            if active_macro is not None:
                await interrupt_active_macro("episode_end")
            elif program is not None and not program.done():
                program.cancel("episode_end")
                with contextlib.suppress(asyncio.CancelledError, Exception):
                    await program
            await _release_inputs(executor, context=execution_context, owner=held_execution)
        normalized = None if raw_best is None else normalize_gga_score(
            raw_best, game.reference, game.direction, game.floor
        )
        if isinstance(harness, HybridHarness):
            await harness.finish_episode()
            for group, event_type in (("inference_events", "model.inference_lifecycle"),
                                      ("proposal_events", "proposal.lifecycle"),
                                      ("macro_events", "macro.lifecycle"),
                                      ):
                for lifecycle in harness.metrics.get(group, []):
                    correlations = {key: lifecycle.get(key) for key in (
                        "request_id", "proposal_id", "controller_id", "controller_version",
                        "macro_id", "execution_id", "observation_id") if lifecycle.get(key) is not None}
                    trace_writer.emit(event_type, lifecycle,
                        elapsed_s=lifecycle.get("elapsed_s"), correlations=correlations,
                        critical=event_type in {"controller.lifecycle", "macro.lifecycle"})
            response_events = list(harness.metrics.get("model_response_events", []))
            context_records = [(event, event.get("context_management"))
                for event in response_events if isinstance(event.get("context_management"), dict)]
            harness.metrics["context_input_tokens"] = [int(record.get("total_input_tokens", 0))
                for _, record in context_records]
            harness.metrics["context_total_tokens"] = [int(record.get("total_tokens", 0))
                for _, record in context_records]
            harness.metrics["context_utilization"] = [float(record.get("utilization", 0))
                for _, record in context_records]
            harness.metrics["context_capacities"] = [int(record.get("context_capacity", 0))
                for _, record in context_records]
            harness.metrics["context_compaction_count"] = sum(len(record.get("compactions") or [])
                for _, record in context_records)
            harness.metrics["context_overflow_failures"] = sum(
                event.get("state") in {"failed", "timeout", "timed_out"}
                for event, _ in context_records)
            harness.metrics["provider_input_tokens"] = [int((event.get("usage") or {}).get(
                "prompt_tokens", (event.get("usage") or {}).get("input_tokens", 0)) or 0)
                for event, _ in context_records if (event.get("usage") or {}).get(
                    "prompt_tokens", (event.get("usage") or {}).get("input_tokens")) is not None]
            harness.metrics["provider_output_tokens"] = [int((event.get("usage") or {}).get(
                "completion_tokens", (event.get("usage") or {}).get("output_tokens", 0)) or 0)
                for event, _ in context_records if (event.get("usage") or {}).get(
                    "completion_tokens", (event.get("usage") or {}).get("output_tokens")) is not None]
            response_artifact = None
            if response_events and artifact_profile == "diagnostic":
                response_path = episode_dir / "model_responses.jsonl"
                request_path = episode_dir / "model_requests.jsonl"
                if not response_path.exists():
                    for response_event in response_events:
                        response_event = dict(response_event)
                        response_event["screenshot_references"] = [
                            ref for ref in (_screenshot_reference(episode_dir, item)
                                            for item in response_event.get("screenshot_references", []))
                            if ref is not None]
                        _write_jsonl(response_path, response_event)
                        request_payload = response_event.get("request_payload_audit")
                        if request_payload:
                            _write_jsonl(request_path, {
                                "request_id": response_event.get("request_id"),
                                "observation_id": response_event.get("observation_id"),
                                "created_at_monotonic_s": response_event.get("request_started_monotonic_s"),
                                "request_payload": request_payload,
                                "screenshot_references": response_event.get("screenshot_references", []),
                            })
                        trace_writer.emit("model.response", response_event,
                                          correlations={"request_id": response_event.get("request_id"),
                                                        "observation_id": response_event.get("observation_id")},
                                          critical=True)
                response_artifact = str(response_path)
            harness.metrics["model_response_count"] = len(response_events)
            harness.metrics["native_thinking_observed"] = sum(
                bool(event.get("thinking_observed")) for event in response_events)
            harness.metrics["thinking_request_options"] = (
                response_events[0].get("chat_template_kwargs", {}) if response_events else {})
            harness.metrics["model_response_artifact"] = response_artifact
            harness.metrics.pop("model_response_events", None)
            harness.metrics["macro_gameplay_fraction"] = round(
                min(1.0, float(harness.metrics.get("macro_seconds", 0.0)) / duration_s), 6
            )
            harness.metrics["macro_duration_mean_s"] = _mean(
                harness.metrics.get("macro_duration_samples_s", [])
            )
            harness.metrics["macro_duration_p95_s"] = _percentile(
                harness.metrics.get("macro_duration_samples_s", []), 0.95
            )
            if harness.response_mode == "v8.1f-coaching":
                features = harness.explorer.assessor.last_features
                context_key = harness.explorer._context_key(features) if features is not None else None
                harness.metrics["tactical_memory_summary"] = harness.tactical_memory.summary(
                    scene_id=harness.scene_id, context_key=context_key)
        hybrid_episode_metrics = dict(harness.metrics) if isinstance(harness, HybridHarness) else None
        if artifact_profile == "lean" and isinstance(hybrid_episode_metrics, dict):
            tactical = dict(hybrid_episode_metrics.get("tactical") or {})
            tactical["request_event_count"] = int(tactical.get(
                "submitted", len(tactical.get("events", ()))))
            tactical["dispatch_event_count"] = int(tactical.get(
                "dispatch_event_count", len(tactical.get("dispatch_events", ()))))
            tactical["selection_event_count"] = int(tactical.get(
                "selection_event_count", len(tactical.get("selection_events", ()))))
            for key in ("events", "dispatch_events", "selection_events"):
                tactical.pop(key, None)
            hybrid_episode_metrics["tactical"] = tactical
        episode_result = {
            "game_id": game.game_id,
            "title": game.title,
            "seed": seed,
            "status": (
                "unscored" if raw_best is None else
                "complete" if elapsed >= duration_s - 0.25 else "partial"
            ),
            "duration_s": round(elapsed, 3),
            "raw_score": raw_best,
            "normalized_score": normalized,
            "score_reader": reader_source,
            "score_estimated": reader_estimated,
            "reference": game.reference,
            "reference_floor": game.floor,
            "model_calls": (int(harness.metrics.get("model_calls", 0))
                            if isinstance(harness, HybridHarness) else
                            decisions if not cpu_controller else 0),
            "model_response_latency_s": list(((getattr(harness, "metrics", {}) or {}).get(
                "model_response_latency_s", ()) or ())[model_response_latency_start:]),
            "controller_decisions": decisions,
            "action_failures": action_failures,
            "execution_errors": action_failures,
            "decision_timeouts": decision_timeouts,
            "effective_actions": execution_metrics["effective_actions"],
            "effective_actions_per_s": round(
                execution_metrics["effective_actions"] / elapsed, 6
            ) if elapsed else None,
            "controller_decisions": decisions,
            "scheduling_jitter_s": execution_metrics["scheduling_jitter_s"],
            "missed_decision_boundaries": execution_metrics["missed_boundaries"],
            "visual_processing": {
                "samples": visual_processing_samples,
                "configured_capture_fps": manager.config.screencast_fps
                    if manager.config.capture_mode == "screencast" else None,
                "capture_mode": manager.config.capture_mode,
                "capture_sources": {
                    source: sum(1 for row in visual_processing_samples if row.get("source") == source)
                    for source in sorted({str(row.get("source")) for row in visual_processing_samples
                        if row.get("source") is not None})},
                "screencast_frames_received": (int(visual_processing_samples[-1].get(
                    "screencast_frames_received") or 0) if visual_processing_samples else 0),
                "screencast_frames_accepted": (int(visual_processing_samples[-1].get(
                    "screencast_frames_accepted") or 0) if visual_processing_samples else 0),
                "screencast_frames_throttled": (int(visual_processing_samples[-1].get(
                    "screencast_frames_throttled") or 0) if visual_processing_samples else 0),
                "screencast_acknowledged": (int(visual_processing_samples[-1].get(
                    "screencast_acknowledged") or 0) if visual_processing_samples else 0),
                "screencast_ack_failures": (int(visual_processing_samples[-1].get(
                    "screencast_ack_failures") or 0) if visual_processing_samples else 0),
                "screencast_rejected_stale": (int(visual_processing_samples[-1].get(
                    "screencast_rejected_stale") or 0) if visual_processing_samples else 0),
                "screencast_accepted_fps_mean": _mean([float(row["capture_fps"])
                    for row in visual_processing_samples if row.get("source") == "cdp_screencast"
                    and isinstance(row.get("capture_fps"), (int, float))]),
                "screencast_raw_arrival_fps_mean": _mean([float(row["screencast_arrival_fps"])
                    for row in visual_processing_samples
                    if isinstance(row.get("screencast_arrival_fps"), (int, float))]),
                "preprocessed_frames_total": (int((visual_processing_samples[-1].get(
                    "preprocessor_performance") or {}).get("processed_frames") or 0)
                    if visual_processing_samples else 0),
                "cpu_visual_assessments": len(visual_assessment_frame_ids),
                "cpu_visual_assessments_per_s": (len(visual_assessment_frame_ids) / elapsed
                    if elapsed else None),
                "fresh_distinct_assessment_fraction": (len(visual_assessment_frame_ids) / decisions
                    if decisions else None),
                "distinct_consumed_frames": len(visual_consumed_frame_ids),
                "duplicate_consumed_frames": visual_duplicate_frame_observations,
                "stale_consumed_frames": len(visual_stale_frame_ids),
                "cross_episode_consumed_frames": visual_cross_episode_observations,
                "uncertain_timestamp_frames": sum(bool(row.get("timestamp_uncertain"))
                    for row in visual_processing_samples),
                "frame_age_at_cpu_consumption_s": _latency_distribution([
                    float(row["frame_age_at_cpu_consumption_s"])
                    for row in visual_processing_samples
                    if isinstance(row.get("frame_age_at_cpu_consumption_s"), (int, float))]),
                "preprocessing_latency_s": _latency_distribution([
                    float(row["preprocessing_latency_s"]) for row in visual_processing_samples
                    if isinstance(row.get("preprocessing_latency_s"), (int, float))]),
                "capture_fps_mean": _mean([float(row["capture_fps"]) for row in visual_processing_samples
                    if isinstance(row.get("capture_fps"), (int, float))]),
                "frame_age_mean_s": _mean([float(row["frame_age_s"]) for row in visual_processing_samples
                    if isinstance(row.get("frame_age_s"), (int, float))]),
                "preprocessing_mean_s": _mean([float(row["preprocessing_s"]) for row in visual_processing_samples
                    if isinstance(row.get("preprocessing_s"), (int, float))]),
                "max_queue_occupancy": max((int(row["queue_occupancy"]) for row in visual_processing_samples
                    if isinstance(row.get("queue_occupancy"), (int, float))), default=0),
                "dropped_frames": max((int(row["dropped_frames"]) for row in visual_processing_samples
                    if isinstance(row.get("dropped_frames"), (int, float))), default=0),
                "preprocessing_throughput_hz_mean": _mean([
                    float((row.get("preprocessor_performance") or {}).get("throughput_hz"))
                    for row in visual_processing_samples
                    if isinstance((row.get("preprocessor_performance") or {}).get("throughput_hz"), (int, float))]),
                "visual_worker_throughput_hz": {
                    name: _mean([float((row.get("visual_worker_performance") or {}).get(name, {}).get("throughput_hz"))
                        for row in visual_processing_samples
                        if isinstance((row.get("visual_worker_performance") or {}).get(name, {}).get("throughput_hz"), (int, float))])
                    for name in sorted({name for row in visual_processing_samples
                        for name in (row.get("visual_worker_performance") or {})})},
                "visual_worker_dropped_frames": {
                    name: max((int((row.get("visual_worker_performance") or {}).get(name, {}).get("dropped_frames", 0))
                        for row in visual_processing_samples), default=0)
                    for name in sorted({name for row in visual_processing_samples
                        for name in (row.get("visual_worker_performance") or {})})},
            },
            "inference_frequency_hz": {
                "all_model_requests": (int(hybrid_episode_metrics.get("model_calls", 0)) / elapsed
                    if elapsed and isinstance(hybrid_episode_metrics, dict) else
                    decisions / elapsed if elapsed else None),
                "strategic_requests": (sum(int(value) for value in
                    (hybrid_episode_metrics.get("request_types") or {}).values()) / elapsed
                    if elapsed and isinstance(hybrid_episode_metrics, dict) else None),
                "tactical_submitted": (int((hybrid_episode_metrics.get("tactical") or {}).get("submitted", 0)) / elapsed
                    if elapsed and isinstance(hybrid_episode_metrics, dict) else None),
                "tactical_successful": (int((hybrid_episode_metrics.get("tactical") or {}).get("requests", 0)) / elapsed
                    if elapsed and isinstance(hybrid_episode_metrics, dict) else None),
            },
            "tokens": (dict(harness.metrics.get("tokens", {}))
                       if isinstance(harness, HybridHarness) else usage),
            "hybrid": hybrid_episode_metrics,
            "latency_s": {
                "observation_mean": _mean(observation_latency),
                "observation_p95": _percentile(observation_latency, 0.95),
                "inference_mean": _mean(inference),
                "inference_p95": _percentile(inference, 0.95),
                "decision_mean": _mean(inference),
                "decision_p95": _percentile(inference, 0.95),
                "observation_to_action_mean": _mean(execution_metrics["observation_to_action_s"]),
                "observation_to_action_p95": _percentile(execution_metrics["observation_to_action_s"], 0.95),
                "action_mean": _mean(action_latency),
                "action_p95": _percentile(action_latency, 0.95),
                "strategic_inference_mean": (_mean(harness.metrics.get("inference_latency_s", []))
                                              if isinstance(harness, HybridHarness) else None),
                "strategic_inference_p95": (_percentile(harness.metrics.get("inference_latency_s", []), 0.95)
                                              if isinstance(harness, HybridHarness) else None),
            },
            "latency_samples": {
                "screenshot_capture_s": observation_latency,
                "decision_s": inference,
                "observation_to_action_s": execution_metrics["observation_to_action_s"],
                "action_dispatch_s": action_latency,
                "scheduling_jitter_s": execution_metrics["scheduling_jitter_s"],
                "action_completion_s": execution_metrics["action_completion_s"],
            },
            "latency_distributions": {
                "screenshot_capture_s": _latency_distribution(observation_latency),
                "decision_s": _latency_distribution(inference),
                "observation_to_action_s": _latency_distribution(execution_metrics["observation_to_action_s"]),
                "first_input_dispatch_s": _latency_distribution(action_latency),
                "action_completion_s": _latency_distribution(execution_metrics["action_completion_s"]),
                "scheduling_jitter_s": _latency_distribution(execution_metrics["scheduling_jitter_s"]),
            },
            "artifacts": {
                "directory": str(episode_dir),
                "observations": str(observation_path) if artifact_profile == "diagnostic" else None,
                "decisions": str(trace_path) if artifact_profile == "diagnostic" else None,
                "inputs": str(episode_dir / "inputs.jsonl") if artifact_profile == "diagnostic" else None,
                "actions": str(action_events_path) if artifact_profile == "diagnostic" else None,
                "states": str(episode_dir / "states.jsonl") if artifact_profile == "diagnostic" else None,
                "video": str(episode_dir / "video.webm") if artifact_profile == "diagnostic" else None,
                "observation_images": str(episode_dir / "observations") if artifact_profile == "diagnostic" else None,
                "history_images": str(episode_dir / "frames") if artifact_profile == "diagnostic" else None,
                "trace": str(episode_dir / "trace.jsonl"),
                "model_requests": str(episode_dir / "model_requests.jsonl") if artifact_profile == "diagnostic" else None,
                "model_responses": str(episode_dir / "model_responses.jsonl") if artifact_profile == "diagnostic" else None,
                "timeline": str(episode_dir / "timeline.html") if artifact_profile == "diagnostic" else None,
                "trace_report": str(episode_dir / "trace-report.md"),
                "evidence_images": str(episode_dir / "evidence") if artifact_profile == "lean" else None,
            },
        }
    finally:
        if isinstance(harness, HybridHarness):
            harness._retain_entity_evidence_frame = None
        if stop_score_sampling is not None:
            stop_score_sampling.set()
        if score_sampler is not None:
            try:
                await score_sampler
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "score_sampler", exc)
        if program is not None and not program.done():
            program.cancel("episode_cleanup")
            try:
                await program
            except asyncio.CancelledError:
                pass  # Expected after requesting episode cleanup.
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "action_program", exc)
        if executor is not None and manager is not None:
            try:
                cleanup = await _release_inputs(executor, context=execution_context, owner=held_execution)
                successful = (isinstance(cleanup, dict) and cleanup.get("success") is True and
                    not cleanup.get("remaining_keys") and not cleanup.get("remaining_buttons"))
                trace_writer.emit("runtime.input_cleanup", {
                    "status": "complete" if successful else "failed",
                    "released": cleanup.get("released", []) if isinstance(cleanup, dict) else [],
                    "remaining_keys": cleanup.get("remaining_keys", []) if isinstance(cleanup, dict) else [],
                    "remaining_buttons": cleanup.get("remaining_buttons", []) if isinstance(cleanup, dict) else [],
                }, critical=True)
            except Exception as exc:
                trace_writer.emit("runtime.input_cleanup", {"status": "failed", "error": str(exc)}, critical=True)
        if manager is not None:
            try:
                if artifact_profile == "lean":
                    if latest_capture_result is not None:
                        queue_evidence(latest_capture_result,
                            f"{episode_id}:{max(0, observations - 1)}", "final_state")
                    if evidence_worker_task is not None:
                        results = await asyncio.gather(evidence_worker_task, return_exceptions=True)
                        for result in results:
                            if isinstance(result, BaseException) and not isinstance(
                                    result, asyncio.CancelledError):
                                _report_cleanup_failure(trace_writer, "evidence_worker", result)
                    while evidence_queue:
                        _rank, _seq, queued_capture, queued_observation, queued_reason = heapq.heappop(evidence_queue)
                        await retain_evidence(queued_capture, queued_observation, queued_reason)
                await manager.close()
                screenshotter = manager._screenshotter
                trace_writer.emit("runtime.screenshot_archival", {
                    "pending": screenshotter._archive_queue.qsize(),
                    "failures": screenshotter.archive_failures,
                    "dropped_requests": screenshotter.dropped_archive_requests,
                    "written_requests": screenshotter.archive_written_requests,
                    "archive_latency_mean_s": _mean(screenshotter.archive_durations_s),
                    "archive_latency_p95_s": _percentile(screenshotter.archive_durations_s, .95),
                }, critical=True)
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "browser_manager_close", exc)
        try:
            launcher.stop()
        except Exception as exc:
            _report_cleanup_failure(trace_writer, "game_launcher_stop", exc)
        if video_obj is not None:
            try:
                video_path = Path(await video_obj.path())
                if video_path.is_file():
                    shutil.move(video_path, episode_dir / "video.webm")
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "video_finalize", exc)
        try:
            shutil.rmtree(video_dir)
        except OSError as exc:
            _report_cleanup_failure(trace_writer, "video_temp_cleanup", exc)
        trace_writer.emit("episode.ended", {"elapsed_s": max(0.0, time.monotonic() - started)
                                              if started is not None else None}, critical=True)
        trace_metrics = trace_writer.close()
        _TRACE_WRITERS.pop(episode_dir, None)
        _TRACE_WRITERS.pop(output, None)
        (episode_dir / "trace_metrics.json").write_text(
            json.dumps(trace_metrics, indent=2) + "\n", encoding="utf-8")
        if artifact_profile == "diagnostic":
            try:
                render_episode(episode_dir)
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "episode_render", exc)
        if ram_store is not None:
            # finish_episode has already drained strategic/controller consumers;
            # release this episode's temporary frame storage before the next game.
            trace_writer.emit("runtime.ram_screenshot_store", dict(ram_store.metrics),
                critical=True)
            try:
                ram_store.close()
            except Exception as exc:
                _report_cleanup_failure(trace_writer, "ram_screenshot_store_close", exc)
    if episode_result is not None:
        episode_result["artifact_profile"] = artifact_profile
        episode_result["trace_metrics"] = trace_metrics
        episode_result["retained_screenshot_count"] = len(evidence_frame_ids)
        categories = {"trace": 0, "screenshots": 0, "recording": 0, "other": 0}
        for artifact in episode_dir.rglob("*"):
            if not artifact.is_file():
                continue
            size = artifact.stat().st_size
            if artifact.name == "trace.jsonl":
                categories["trace"] += size
            elif artifact.suffix.lower() in {".png", ".jpg", ".jpeg"}:
                categories["screenshots"] += size
            elif artifact.suffix.lower() in {".webm", ".mp4"}:
                categories["recording"] += size
            else:
                categories["other"] += size
        episode_result["artifact_storage"] = {"bytes_by_category": categories,
            "total_bytes": sum(categories.values())}
        return episode_result


def _mean(values: list[float]) -> float | None:
    return round(sum(values) / len(values), 6) if values else None


def _report_cleanup_failure(trace_writer: TraceWriter | None, stage: str,
                            exc: BaseException) -> None:
    """Make best-effort cleanup failures visible even when gameplay completed."""
    message = f"{type(exc).__name__}: {exc}"
    LOGGER.error("Benchmark cleanup failed at %s: %s", stage, message,
                 exc_info=(type(exc), exc, exc.__traceback__))
    if trace_writer is not None:
        try:
            trace_writer.emit("runtime.cleanup_error", {
                "stage": stage, "error": message,
            }, critical=True)
        except Exception:
            LOGGER.exception("Could not persist cleanup failure for %s", stage)


def _json_compatible(value: Any) -> Any:
    """Normalize runtime telemetry before persistence; metric objects may contain sets."""
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        value = dataclasses.asdict(value)
    if isinstance(value, dict):
        return {str(key): _json_compatible(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_compatible(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return [_json_compatible(item) for item in sorted(value, key=repr)]
    if isinstance(value, Path):
        return str(value)
    return value


def _duration_override_s(duration_s: float, execution_profile: Mapping[str, Any]) -> float | None:
    """Return the actual duration only when it differs from the version default."""
    return (duration_s if duration_s != float(
        execution_profile.get("duration_s_per_game", duration_s)) else None)


def _percentile(values: list[float], fraction: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return round(ordered[min(len(ordered) - 1, math.ceil(len(ordered) * fraction) - 1)], 6)


def _latency_distribution(values: list[float]) -> dict[str, float | int | None]:
    ordered = sorted(values)
    return {
        "count": len(ordered),
        "mean": _mean(ordered),
        "median": _percentile(ordered, 0.5),
        "p95": _percentile(ordered, 0.95),
        "max": round(max(ordered), 6) if ordered else None,
    }


def _model_response_latency_summary(runs: list[Mapping[str, Any]]) -> dict[str, float | int | None]:
    """Summarize completed strategic model response times across benchmark runs."""
    values = [float(value) for run in runs for row in run.get("games", ())
        if isinstance(row, Mapping) for value in row.get("model_response_latency_s", ())
        if isinstance(value, (int, float)) and not isinstance(value, bool) and
        math.isfinite(float(value)) and float(value) >= 0]
    return {"count": len(values),
        "p50": round(statistics.median(values), 6) if values else None,
        "p95": _percentile(values, .95)}


def _format_model_response_latency(summary: Mapping[str, Any]) -> str:
    def fmt(value):
        return ("N/A" if not isinstance(value, (int, float)) else
            f"{float(value):.6f}s")

    return (f"model_response_time_p50={fmt(summary.get('p50'))}\n"
        f"model_response_time_p95={fmt(summary.get('p95'))}")


def _aggregate_tactical_metrics(rows: list[dict[str, Any]]) -> dict[str, Any]:
    per_game = {}
    for row in rows:
        tactical = (row.get("hybrid") or {}).get("tactical")
        if tactical is None:
            continue
        episode_key = f"{row.get('run_id') or 'run'}:{row.get('game_id') or 'unknown'}"
        per_game[episode_key] = {key: value for key, value in tactical.items()
            if key not in {"events", "dispatch_events", "request_events"}}
    latency = [float(value) for metrics in per_game.values()
               for value in metrics.get("latency_s", [])]
    ages = [float(value) for metrics in per_game.values()
            for value in metrics.get("recommendation_age_s", [])]
    stage_samples = {
        "queue_wait_s": [float(value) for metrics in per_game.values()
                         for value in metrics.get("queue_wait_s", [])],
        "preprocessing_s": [float(value) for metrics in per_game.values()
                            for value in metrics.get("preprocessing_s", [])],
        "inference_s": [float(value) for metrics in per_game.values()
                        for value in metrics.get("inference_latency_s", [])],
        "capture_to_completion_s": [float(value) for metrics in per_game.values()
                                     for value in metrics.get("capture_to_completion_s", [])],
        "capture_to_arbitration_s": ages,
        "arbitration_to_dispatch_s": [float(value) for metrics in per_game.values()
                                       for value in metrics.get("arbitration_to_dispatch_s", [])],
    }
    request_event_count = sum(int(metrics.get("request_event_count", 0))
                              for metrics in per_game.values())
    dispatch_event_count = sum(int(metrics.get("dispatch_event_count", 0))
                               for metrics in per_game.values())
    return {
        "requests": sum(int(item.get("requests", 0)) for item in per_game.values()),
        "submitted": sum(int(item.get("submitted", 0)) for item in per_game.values()),
        "skipped": sum(int(item.get("skipped", 0)) for item in per_game.values()),
        "health_checks": sum(int(item.get("health_checks", 0)) for item in per_game.values()),
        "recoveries": sum(int(item.get("recoveries", 0)) for item in per_game.values()),
        "valid": sum(int(item.get("valid", 0)) for item in per_game.values()),
        "invalid": sum(int(item.get("invalid", 0)) for item in per_game.values()),
        "expired": sum(int(item.get("expired", 0)) for item in per_game.values()),
        "abstained": sum(int(item.get("abstained", 0)) for item in per_game.values()),
        "errors": sum(int(item.get("errors", 0)) for item in per_game.values()),
        "accepted": sum(int(item.get("accepted", 0)) for item in per_game.values()),
        "selected": sum(int(item.get("selected", 0)) for item in per_game.values()),
        "dispatched": sum(int(item.get("dispatched", 0)) for item in per_game.values()),
        "cpu_agreement": sum(int(item.get("cpu_agreement", 0)) for item in per_game.values()),
        "abstention_reasons": _sum_nested_counts(per_game.values(), "abstention_reasons"),
        "visual_view_counts": _sum_nested_counts(per_game.values(), "visual_view_counts"),
        "visual_findings": [finding for metrics in per_game.values()
                            for finding in metrics.get("visual_findings", [])],
        "outcome_events": [event for metrics in per_game.values()
                           for event in metrics.get("outcome_events", [])],
        "recommendation_events": [event for metrics in per_game.values()
                                  for event in metrics.get("recommendation_events", [])],
        "selection_events": [event for metrics in per_game.values()
                             for event in metrics.get("selection_events", [])],
        "latency_s": {**_latency_distribution(latency),
                      "p99": _percentile(latency, .99)},
        "recommendation_age_s": _latency_distribution(ages),
        "stage_latency_s": {name: {**_latency_distribution(values),
                                    "p99": _percentile(values, .99)}
                             for name, values in stage_samples.items()},
        "text_input_tokens": sum(int(item.get("text_input_tokens", 0)) for item in per_game.values()),
        "reported_input_tokens": sum(int(item.get("reported_input_tokens", 0)) for item in per_game.values()),
        "image_tokens": (sum(int(item.get("image_tokens", 0)) for item in per_game.values())
                         if any(item.get("image_tokens_available") for item in per_game.values()) else None),
        "output_tokens": sum(int(item.get("output_tokens", 0)) for item in per_game.values()),
        "gpu_telemetry_available": bool(per_game),
        "request_event_count": request_event_count,
        "dispatch_event_count": dispatch_event_count,
        "per_game": per_game,
    }


def _sum_nested_counts(rows, key: str) -> dict[str, int]:
    result: dict[str, int] = {}
    for row in rows:
        values = row.get(key)
        if not isinstance(values, dict):
            continue
        for name, count in values.items():
            if isinstance(count, (int, float)) and not isinstance(count, bool):
                result[str(name)] = result.get(str(name), 0) + int(count)
    return result


async def _sample_gpu(stop: asyncio.Event, samples: list[dict[str, Any]],
                      interval_s: float = 2.0) -> None:
    """Sample local NVIDIA memory and utilization without blocking game decisions."""
    while not stop.is_set():
        process = None
        try:
            process = await asyncio.create_subprocess_exec(
                "nvidia-smi", "--query-gpu=index,name,memory.used,memory.total,utilization.gpu,utilization.memory",
                "--format=csv,noheader,nounits", stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.DEVNULL,
            )
            output, _ = await asyncio.wait_for(process.communicate(), timeout=5.0)
            if process.returncode == 0:
                timestamp = datetime.now(timezone.utc).isoformat()
                for line in output.decode("utf-8", errors="replace").splitlines():
                    fields = [field.strip() for field in line.split(",", 5)]
                    if len(fields) != 6:
                        continue
                    try:
                        samples.append({
                            "timestamp_utc": timestamp,
                            "gpu_index": int(fields[0]),
                            "gpu_name": fields[1],
                            "memory_used_mb": int(fields[2]),
                            "memory_total_mb": int(fields[3]),
                            "gpu_utilization_pct": int(fields[4]),
                            "memory_utilization_pct": int(fields[5]),
                        })
                    except ValueError:
                        continue
        except (FileNotFoundError, TimeoutError, OSError):
            if process is None:
                return
        finally:
            if process is not None and process.returncode is None:
                with contextlib.suppress(ProcessLookupError):
                    process.kill()
                try:
                    await process.wait()
                except Exception:
                    LOGGER.exception("GPU sampler subprocess failed to terminate")
        try:
            await asyncio.wait_for(stop.wait(), timeout=interval_s)
        except TimeoutError:
            pass


def _check_lumine_server_readiness(args) -> dict[str, Any]:
    from agents.lumine2 import Lumine2Client
    endpoint = (getattr(args, "model_endpoint", None) or
                os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or
                "http://localhost:8000")
    client = Lumine2Client(endpoint,
        str(getattr(args, "lumine2_model", "Lumine2")),
        api_key=getattr(args, "lumine2_api_key", None) or os.environ.get("MODEL_API_KEY"),
        timeout=min(float(getattr(args, "lumine2_timeout_s", 60.0)), 10.0))
    try:
        health = client.check_server_config()
        client.reset()
        return health
    except Exception as exc:
        raise SystemExit(
            f"Lumine server initialization failed before episode start: {type(exc).__name__}: {exc}") from exc
    finally:
        client.close()


def _attach_postmortem_analysis(results: dict[str, Any], output: Path) -> dict[str, Any]:
    """Append visual and deterministic post-mortem analysis to an evaluation."""
    try:
        from tools.gga_postmortem import run_postmortem
        results["postmortem_analysis"] = run_postmortem(output)
    except Exception as exc:
        # Analysis must not turn a completed gameplay evaluation into a failed run.
        results["postmortem_analysis"] = {
            "status": "failed",
            "report": "postmortem/postmortem.md",
            "error": f"{type(exc).__name__}: {exc}",
        }
    return results


async def run_gga_benchmark(args) -> int:
    games = load_practice_games()
    ds_games = load_ds01_games()
    games.update(ds_games)
    requested_ids = tuple(value.strip() for value in (args.games or ",".join(OFFICIAL_GAME_ORDER)).split(",") if value.strip())
    game_order = (*OFFICIAL_GAME_ORDER, *ds_games.keys())
    selected_ids = tuple(game_id for game_id in game_order if game_id in requested_ids)
    unknown = set(requested_ids) - games.keys()
    if unknown:
        raise SystemExit(f"Unknown GGA practice games: {', '.join(sorted(unknown))}")
    agent_kind = getattr(args, "agent", None) or "hybrid"
    requested_version = getattr(args, "benchmark_version", None)
    explicit_custom_hybrid = (agent_kind == "hybrid" and requested_version is None and
        (getattr(args, "hybrid_config", None) is not None or
         getattr(args, "model", DEFAULT_MODEL) != DEFAULT_MODEL or
         getattr(args, "hybrid_response_mode", None) is not None))
    benchmark_version = (None if explicit_custom_hybrid else
        resolve_registered_version(agent_kind, requested_version))
    args.benchmark_version = benchmark_version
    execution_profile = _version_execution_profile(benchmark_version)
    target_v4 = agent_kind == "gcastarter" and execution_profile.get(
        "starter_architecture") == "target_v4"
    v4_ablation = getattr(args, "v4_ablation", None)
    v4_architecture_variant = getattr(args, "v4_architecture_variant", None)
    if v4_architecture_variant and (not target_v4 or v4_ablation):
        raise ValueError("--v4-architecture-variant requires V4 and cannot be combined with --v4-ablation")
    v4_memory_snapshot = getattr(args, "v4_memory_snapshot", None)
    if (v4_ablation or v4_memory_snapshot) and not target_v4:
        raise ValueError("V4 learning experiments require GCA V4")
    if v4_ablation in {"E08", "E09"} and (v4_memory_snapshot is None or
            not v4_memory_snapshot.is_file()):
        raise ValueError(f"{v4_ablation} requires an existing --v4-memory-snapshot file")
    if v4_memory_snapshot is not None and v4_ablation not in {"E08", "E09"}:
        raise ValueError("a frozen memory snapshot is only used by E08 and E09")
    frozen_v4_memory = v4_memory_snapshot.read_bytes() if v4_memory_snapshot else None
    v4_memory_id = (hashlib.sha256(frozen_v4_memory).hexdigest()
        if frozen_v4_memory is not None else None)
    if target_v4:
        # V4 has its own options and deliberately does not inherit V3 script limits.
        args.gcastarter_strategic_prompt_variant = getattr(args, "strategic_prompt", "v9")
        args.gamescaling_max_tokens = _resolve_starter_gamescaling_max_tokens(
            args, execution_profile)
        args.gamescaling_model = ("qwen4-35b-a3b-compact"
            if getattr(args, "qwen4", False) or
               getattr(args, "gamescaling_model", "gamescaling") in {None, "gamescaling"}
            else args.gamescaling_model)
        args.gamescaling_reasoning_effort = (None if getattr(args, "reasoning", "off") == "off"
            else getattr(args, "reasoning", None))
        if not getattr(args, "gamescaling_api_url", None):
            args.gamescaling_api_url = "http://127.0.0.1:8080/v1"
    artifact_profile = ("diagnostic" if getattr(args, "html", False) else
        getattr(args, "artifact_profile", None) or execution_profile.get("artifact_profile", "lean"))
    abti_debug = bool(getattr(args, "abti_debug", False) or getattr(args, "html", False))
    if artifact_profile not in {"lean", "diagnostic"}:
        raise SystemExit("artifact profile must be lean or diagnostic")
    duration_s = float(args.duration_s or execution_profile.get("duration_s_per_game") or GGA_DEFAULT_DURATION_S)
    run_count = int(args.runs or 1)
    base_seed = int(args.seed)
    if agent_kind in {"lumine2", "lumine2-cpu"}:
        args._lumine2_server_health = _check_lumine_server_readiness(args)
    if getattr(args, "objective_reward_mode", None) is None and execution_profile.get("objective_reward_mode"):
        args.objective_reward_mode = execution_profile["objective_reward_mode"]
    hybrid_config = _resolve_version_execution_profile(args, selected_ids=selected_ids,
        duration_s=duration_s, run_count=run_count, base_seed=base_seed)
    enabled_capabilities = _capability_mapping(args, execution_profile)
    if agent_kind == "hybrid" and hybrid_config:
        preset = {
            "V3-A": ("gpt-6-luna", "medium"),
            "V3-B": ("game2player-4b", "medium"),
            "V3-C": ("game2player-9b", "medium"),
            "V5.1": ("gpt-6-luna", "medium"),
            "V6": ("gpt-6-luna", "medium"),
            "V6.3-4B": ("game2player-4b", "medium"),
            "V6.3-4B-Native": ("game2player-4b", "medium"),
            "V6.4-4B-Native": ("game2player-4b", "medium"),
            "V6.4-4B-Structured": ("game2player-4b", "medium"),
            "V6.4-4B-Native-64K": ("game2player-4b", "medium"),
            "V6.4-4B-Structured-64K": ("game2player-4b", "medium"),
            "V7": ("game2player-4b", "medium"),
            "V7.1": ("gpt-6-luna", "medium"),
            "V8.0": ("gpt-6-luna", "medium"),
            "V8.1": ("gpt-6-luna", "medium"),
        }[hybrid_config]
        args.model, args.reasoning_effort = preset
        version_profile = _VERSION_EXECUTION_PROFILES.get(str(benchmark_version))
        if version_profile is not None:
            args.model = version_profile["model"]
            args.reasoning_effort = version_profile["reasoning_effort"]
            args.model_thinking = version_profile.get("model_thinking", "medium")
            args.hybrid_response_mode = version_profile["response_mode"]
        if hybrid_config == "V5.1" and getattr(args, "hybrid_response_mode", None) in {None, "strategic"}:
            args.hybrid_response_mode = "v5.1-structured"
        if hybrid_config == "V6" and getattr(args, "hybrid_response_mode", None) in {None, "strategic"}:
            args.hybrid_response_mode = "v6-structured"
        if hybrid_config == "V6.3-4B":
            args.hybrid_response_mode = "v6-structured"
            args.model_thinking = "off"
        if hybrid_config == "V6.3-4B-Native":
            args.hybrid_response_mode = "native-qwen"
            args.model_thinking = "off"
            if getattr(args, "model_max_tokens", None) is None:
                args.model_max_tokens = 512
        if hybrid_config in {"V6.4-4B-Native", "V6.4-4B-Structured",
                             "V6.4-4B-Native-64K", "V6.4-4B-Structured-64K"}:
            # Experiment settings are profile defaults. Explicit CLI values win.
            native = "Native" in hybrid_config
            if getattr(args, "hybrid_response_mode", None) is None:
                args.hybrid_response_mode = "native-qwen" if native else "compact-structured"
            if getattr(args, "model_thinking", None) is None:
                args.model_thinking = "off"
            if getattr(args, "model_max_tokens", None) is None:
                args.model_max_tokens = 512 if native else 256
        if hybrid_config == "V7":
            if getattr(args, "hybrid_response_mode", None) is None:
                args.hybrid_response_mode = "v7-coaching"
            if getattr(args, "model_thinking", None) is None:
                args.model_thinking = "off"
            if getattr(args, "model_max_tokens", None) is None:
                args.model_max_tokens = 1024
        if hybrid_config == "V7.1" and getattr(args, "hybrid_response_mode", None) in {None, "strategic"}:
            args.hybrid_response_mode = "v7.1-coaching"
        if hybrid_config == "V8.1" and getattr(args, "hybrid_response_mode", None) in {None, "strategic"}:
            args.hybrid_response_mode = "v8.1-coaching"
    dry_endpoint = ((getattr(args, "gamescaling_api_url", None) or
        getattr(args, "model_endpoint", None) or os.environ.get("GAMESCALING_API_URL") or
        os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or
        "http://127.0.0.1:8000/v1")
        if agent_kind in {"gamescaling", "gcastarter"} else
        getattr(args, "model_endpoint", None) or os.environ.get(
            f"GCA_{args.model.upper().replace('-', '_')}_ENDPOINT") or
        os.environ.get("GCA_MODEL_ENDPOINT"))
    dry_profile = None
    if agent_kind == "hybrid" and not args.model.startswith("gpt-"):
        try:
            dry_profile = load_model(args.model)
        except (FileNotFoundError, ValueError):
            dry_profile = None
        if dry_endpoint is None and dry_profile is not None:
            dry_endpoint = (dry_profile.base_url or dry_profile.endpoint or
                            ("http://127.0.0.1:30000/v1"
                             if dry_profile.serve and dry_profile.serve.engine == "sglang"
                             else None))
    protocol = "300s" if duration_s == 300 else "600s" if duration_s == GGA_DEFAULT_DURATION_S else None
    seed_label = re.fullmatch(r"V8\.2[abc]-seed(\d+)", benchmark_version,
        re.IGNORECASE) if benchmark_version else None
    required_seed = int(seed_label.group(1)) if seed_label else 67
    if benchmark_version and (
        (not selected_ids or not set(selected_ids).issubset(set(OFFICIAL_GAME_ORDER) | set(ds_games)))
        or not math.isfinite(duration_s) or duration_s <= 0
        or run_count < int(_version_execution_profile(benchmark_version).get("runs", 1))
        or base_seed != required_seed
    ):
        expected_runs = int(_version_execution_profile(benchmark_version).get("runs", 1))
        raise SystemExit(
            "version-profile runs require official games, a positive duration, "
            f"{expected_runs} run(s), and seed 67"
        )
    run_id = _slug(args.run_id) if args.run_id else datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    artifact_version = _slug(benchmark_version) if benchmark_version else "V1"
    output = (args.output or Path("data/experiments") / artifact_version / run_id).resolve()
    if args.dry_run:
        print(json.dumps({
            "suite": "gga-practice",
            "games": list(selected_ids),
            "benchmark_scope": ("standard_four_game" if selected_ids == OFFICIAL_GAME_ORDER
                                else "custom_game_subset"),
            "duration_s_per_game": duration_s,
            "duration_override_s": _duration_override_s(duration_s, execution_profile),
            "runs": run_count,
            "seed": base_seed,
            "repeat_seed_policy": ("same base seed for every repetition" if
                _version_execution_profile(benchmark_version).get("repeat_same_seed") else
                "increment base seed per repetition"),
            "model": (getattr(args, "gamescaling_model", "gamescaling")
                      if agent_kind == "gcastarter" else
                      getattr(args, "lumine2_model", "Lumine2")
                      if agent_kind in {"lumine2", "lumine2-cpu"} else
                      getattr(args, "gamescaling_model", "gamescaling")
                      if agent_kind == "gamescaling" else args.model),
            "agent": agent_kind,
            "benchmark_version": benchmark_version,
            "gcav4_agent_version": (execution_profile.get("starter_version", benchmark_version)
                if target_v4 else None),
            "gcastarter_architecture": (execution_profile.get("starter_architecture")
                if agent_kind == "gcastarter" else None),
            "gcav4_strategic_prompt": getattr(args, "strategic_prompt", "v9")
                if target_v4 else None,
            "gcav4_reasoning": bool(getattr(args, "reasoning", "off") != "off")
                if target_v4 else None,
            "gcav4_reasoning_effort": getattr(args, "reasoning", "off") if target_v4 else None,
            "gcav4_strategy_interval_s": getattr(args, "llm_freq", 10.0) if target_v4 else None,
            "gcav4_initial_wait_s": getattr(args, "wait_llm_call", 10.0) if target_v4 else None,
            "gcav4_screenshot_frequency_s": getattr(args, "sample_freq", 0.6) if target_v4 else None,
            "gcav4_max_words": getattr(args, "max_words", 300) if target_v4 else None,
            "gcav4_max_images": getattr(args, "llm_img", 4) if target_v4 else None,
            "gcav4_learning_ablation": v4_ablation,
            "gcav4_architecture_variant": v4_architecture_variant,
            "gcav4_memory_snapshot_id": v4_memory_id,
            "gcav4_lifecycle_ocr": "tesseract" if target_v4 else None,
            "artifact_profile": artifact_profile,
            "abti_debug": abti_debug,
            **({"gcastarter_max_scripts": getattr(args, "gcastarter_max_scripts", 30)}
                if agent_kind == "gcastarter" and not target_v4 else {}),
            "reasoning_effort": args.reasoning_effort,
            "model_thinking": (getattr(args, "model_thinking", None) or
                               ("medium" if agent_kind == "hybrid" and args.model.startswith("gpt-")
                                else load_model(args.model).resolve_thinking(None)
                                if agent_kind == "hybrid" else None)),
            "objective_initialization_reasoning_effort": _version_execution_profile(
                benchmark_version).get("objective_initialization_reasoning_effort"),
            "objective_initialization_contract_version": (
                "gca-v8.1c-request-v1:objective_understanding_v2"
                if _version_execution_profile(benchmark_version).get(
                    "objective_initialization_reasoning_effort") else None),
            "hybrid_config": hybrid_config,
            "model_max_tokens": (getattr(args, "model_max_tokens", None) or
                                 (dry_profile.max_tokens if dry_profile else None)),
            "model_endpoint": dry_endpoint,
            "hybrid_guidance_max_age_s": args.hybrid_guidance_max_age_s,
            "hybrid_immediate_max_age_s": args.hybrid_immediate_max_age_s,
            "macro_horizon_s": getattr(args, "macro_horizon_s", 5.0),
            "strategic_event_cooldown_s": getattr(args, "strategic_event_cooldown_s", 10.0),
            "strategic_periodic_s": getattr(args, "strategic_periodic_s", 60.0),
            "strategic_context_token_budget": getattr(args, "strategic_context_token_budget", 32768),
            "hybrid_response_mode": getattr(args, "hybrid_response_mode", None) or "strategic",
            "objective_reward_mode": getattr(args, "objective_reward_mode", None) or "disabled",
            "objective_reward_weights": {"objective": getattr(args, "objective_reward_weight", .35),
                "exploration": getattr(args, "exploration_reward_weight", .40),
                "controllability": getattr(args, "controllability_reward_weight", .25)},
            "response_contract_version": (V81F_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1f-coaching" else
                V81D_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1d-coaching" else
                V81B_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1b-coaching" else
                V81C_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1c-coaching" else
                V81_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1-coaching" else
                V80_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.0-coaching" else
                V71_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v7.1-coaching" else None),
            "resolved_inference_configuration": {
                "response_mode": getattr(args, "hybrid_response_mode", None) or "strategic",
                "response_contract_version": (V81F_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1f-coaching" else
                V81D_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1d-coaching" else
                V81B_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1b-coaching" else
                V81C_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1c-coaching" else
                V81_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1-coaching" else
                    V80_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.0-coaching" else
                    V71_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v7.1-coaching" else None),
                "thinking": (getattr(args, "model_thinking", None) or
                             ("medium" if agent_kind == "hybrid" and args.model.startswith("gpt-")
                              else load_model(args.model).resolve_thinking(None)
                              if agent_kind == "hybrid" else None)),
                "objective_initialization_reasoning_effort": _version_execution_profile(
                    benchmark_version).get("objective_initialization_reasoning_effort"),
                "objective_initialization_contract_version": (
                    "gca-v8.1c-request-v1:objective_understanding_v2"
                    if _version_execution_profile(benchmark_version).get(
                        "objective_initialization_reasoning_effort") else None),
                "max_output_tokens": (getattr(args, "model_max_tokens", None) or
                                      (dry_profile.max_tokens if dry_profile else None)),
                "model": args.model if agent_kind == "hybrid" else None,
                "endpoint": dry_endpoint if agent_kind == "hybrid" else None,
                "context_capacity": (65536 if hybrid_config in {
                    "V6.4-4B-Native-64K", "V6.4-4B-Structured-64K", "V7", "V7.1", "V8.0", "V8.1"} else
                    dry_profile.context_capacity if dry_profile else None),
            },
            "v51_features": _v51_features(args),
            "v81_features": {
                "visual_lifecycle": (getattr(args, "v81_lifecycle", None)
                                     if getattr(args, "v81_lifecycle", None) is not None
                                     else hybrid_config == "V8.1"),
                "action_rejection_feedback": (getattr(args, "v81_action_rejection", None)
                                               if getattr(args, "v81_action_rejection", None) is not None
                                               else hybrid_config == "V8.1"),
                "ocr_backend": "optional local tesseract"},
            "discrete_key_interval_ms": getattr(args, "discrete_key_interval_ms", 200),
            "agent": agent_kind,
            "benchmark_version": benchmark_version,
            "headless": True,
            "artifact_profile": artifact_profile,
            "abti_debug": abti_debug,
            "capabilities": enabled_capabilities,
            "output": str(output),
        }, indent=2))
        return 0
    if output.exists() and any(output.iterdir()):
        raise SystemExit(f"Output directory already contains a run: {output}")
    output.mkdir(parents=True, exist_ok=True)
    if frozen_v4_memory is not None:
        v4_memory_snapshot = output / "v4-memory-snapshot.md"
        v4_memory_snapshot.write_bytes(frozen_v4_memory)
    model_profile_path = (_hybrid_profile(args.model, args.reasoning_effort,
                               getattr(args, "model_endpoint", None),
                               getattr(args, "model_max_tokens", None))
               if agent_kind == "hybrid" else _model_profile(args.model, args.reasoning_effort))
    resolved_profile = load_model(str(model_profile_path)) if agent_kind == "hybrid" else None
    tactical_profile = load_model(getattr(args, "tactical_model", "qwen3.5-0.8b-tactical"))
    tactical_endpoint = (getattr(args, "tactical_endpoint", None) or
        os.environ.get("GCA_TACTICAL_ENDPOINT") or tactical_profile.endpoint or
        tactical_profile.base_url or "http://127.0.0.1:30001/v1")
    tactical_endpoint_external = bool(getattr(args, "tactical_endpoint", None) or
                                      os.environ.get("GCA_TACTICAL_ENDPOINT"))
    tactical_enabled = bool(agent_kind == "hybrid" and getattr(args, "tactical_vlm", False))
    tactical_response_mode = (getattr(args, "tactical_response_mode", None) or
        execution_profile.get("tactical_response_mode", "numeric"))
    tactical_max_image = int(getattr(args, "tactical_max_image", None) or
        execution_profile.get("tactical_max_image", 384))
    tactical_adaptive_visual = (getattr(args, "tactical_adaptive_visual_input", None)
        if getattr(args, "tactical_adaptive_visual_input", None) is not None else
        bool(execution_profile.get("tactical_adaptive_visual_input", False)))
    tactical_max_crops = int(getattr(args, "tactical_max_visual_crops", None) or
        execution_profile.get("tactical_max_visual_crops", 4))
    tactical_output_tokens = int(getattr(args, "tactical_max_output_tokens", None) or
        execution_profile.get("tactical_max_output_tokens", 16))
    git_status = subprocess.run(["git", "status", "--porcelain"], cwd=PROJECT_ROOT,
        capture_output=True, text=True, check=False).stdout.splitlines()
    git_diff = subprocess.run(["git", "diff", "--binary", "HEAD"], cwd=PROJECT_ROOT,
        capture_output=True, check=False).stdout
    selected_thinking = (getattr(args, "model_thinking", None) or resolved_profile.resolve_thinking(None)
                         if resolved_profile else None)
    tactical_config_record = {
        "enabled": tactical_enabled,
        "profile": getattr(args, "tactical_model", "qwen3.5-0.8b-tactical"),
        "model": tactical_profile.model,
        "backend": tactical_profile.backend,
        "endpoint": tactical_endpoint,
        "precision": getattr(args, "tactical_precision", "bfloat16"), "thinking": "off",
        "server_ownership": "external" if tactical_endpoint_external else
            "managed_local" if tactical_enabled else "disabled",
        "server_interpreter": _tactical_server_interpreter(args) if tactical_enabled else None,
        "server_log": str(output / "tactical_server.log")
                      if tactical_enabled and not tactical_endpoint_external else None,
        "startup_timeout_s": float(getattr(args, "tactical_startup_timeout_s", 600.0)),
        "timeout_s": float(getattr(args, "tactical_timeout_s", 2.5)),
        "recommendation_ttl_s": float(getattr(args, "tactical_ttl_s", 2.0)),
        "max_image_size": [tactical_max_image] * 2,
        "response_mode": tactical_response_mode,
        "adaptive_visual_input": tactical_adaptive_visual,
        "max_visual_crops": tactical_max_crops,
        "max_candidates": int(getattr(args, "tactical_max_candidates", 12)),
        "max_recent_actions": int(getattr(args, "tactical_max_recent_actions", 5)),
        "max_mechanics": int(getattr(args, "tactical_max_mechanics", 3)),
        "max_output_tokens": tactical_output_tokens,
        "constrained_decoding": bool(getattr(args, "tactical_constrained_decoding", True)),
        "warmup": "pending" if tactical_enabled else "disabled",
    }
    config = {
        "suite": "GGA public practice",
        "run_id": run_id,
        "games": list(selected_ids),
        "benchmark_scope": ("standard_four_game" if selected_ids == OFFICIAL_GAME_ORDER
                            else "custom_game_subset"),
        "duration_s_per_game": duration_s,
        "artifact_profile": artifact_profile,
        "abti_debug": abti_debug,
        "duration_override_s": _duration_override_s(duration_s, execution_profile),
        "runs": run_count,
        "seed": base_seed,
        "repeat_seed_policy": ("same base seed for every repetition" if
            _version_execution_profile(benchmark_version).get("repeat_same_seed") else
            "increment base seed per repetition"),
        "agent": agent_kind,
        "gcastarter_backend": (getattr(args, "gcastarter_backend", "gamescaling")
                              if agent_kind == "gcastarter" else None),
        "gcastarter_llm_frequency_s": getattr(args, "gcastarter_llm_frequency_s", 10.0)
            if agent_kind == "gcastarter" else None,
        "gcastarter_initial_wait_s": getattr(args, "gcastarter_initial_wait_s", 10.0)
            if agent_kind == "gcastarter" else None,
        **({"gcastarter_max_scripts": getattr(args, "gcastarter_max_scripts", 30)}
            if agent_kind == "gcastarter" and not target_v4 else {}),
        "gcastarter_max_words": getattr(args, "gcastarter_max_words", 50)
            if agent_kind == "gcastarter" else None,
        "gcastarter_screenshot_frequency_s": getattr(
            args, "gcastarter_screenshot_frequency_s", 0.6)
            if agent_kind == "gcastarter" else None,
        "gcastarter_architecture": (
            _version_execution_profile(benchmark_version).get("starter_architecture", "v1")
            if agent_kind == "gcastarter" else None),
        "gcastarter_strategic_prompt_variant": getattr(
            args, "gcastarter_strategic_prompt_variant", "v1")
            if agent_kind == "gcastarter" else None,
        "gcav4_strategic_prompt": getattr(args, "strategic_prompt", "v9")
            if target_v4 else None,
        "gcav4_reasoning": bool(getattr(args, "reasoning", "off") != "off")
            if target_v4 else None,
        "gcav4_reasoning_effort": getattr(args, "reasoning", "off")
            if target_v4 else None,
        "gcav4_strategy_interval_s": getattr(args, "llm_freq", 10.0)
            if target_v4 else None,
        "gcav4_initial_wait_s": getattr(args, "wait_llm_call", 10.0)
            if target_v4 else None,
        "gcav4_screenshot_frequency_s": getattr(args, "sample_freq", 0.6)
            if target_v4 else None,
        "gcav4_max_words": getattr(args, "max_words", 300) if target_v4 else None,
        "gcav4_max_images": getattr(args, "llm_img", 4) if target_v4 else None,
        "gcav4_learning_ablation": v4_ablation,
        "gcav4_architecture_variant": v4_architecture_variant,
        "gcav4_memory_snapshot_id": v4_memory_id,
        "gcav4_lifecycle_ocr": "tesseract" if target_v4 else None,
        "use_agent57": bool(getattr(args, "use_agent57", False)) if agent_kind == "gcastarter" else False,
        "gcastarter_json_action_prompt_variant": getattr(
            args, "gcastarter_json_action_prompt_variant", None) if agent_kind == "gcastarter" else None,
        "gcastarter_score_prompt_variant": getattr(
            args, "gcastarter_score_prompt_variant", "B") if agent_kind == "gcastarter" else None,
        "gcastarter_fasteval": bool(getattr(args, "gcastarter_fasteval", False))
            if agent_kind == "gcastarter" else False,
        "gcastarter_agent57_window_s": getattr(args, "gcastarter_agent57_window_s", 5.0)
            if agent_kind == "gcastarter" else None,
        "gcastarter_agent57_reward_history_s": getattr(
            args, "gcastarter_agent57_reward_history_s", 60.0)
            if agent_kind == "gcastarter" else None,
        "gcastarter_agent57_score_interval_s": getattr(
            args, "gcastarter_agent57_score_interval_s", 1.5)
            if agent_kind == "gcastarter" else None,
        "model": (getattr(args, "gamescaling_model", "gamescaling") if
                   agent_kind == "gcastarter" and
                   getattr(args, "gcastarter_backend", "gamescaling") == "codex_app_server" else
                   args.model if agent_kind in {"vlm", "hybrid"} else
                   getattr(args, "lumine2_model", "Lumine2") if agent_kind in
                   {"lumine2", "lumine2-cpu"} else
                   getattr(args, "gamescaling_model", "gamescaling")
                   if agent_kind in {"gamescaling", "gcastarter"} else None),
        "backend": (("CPU-only" if getattr(args, "gcastarter_backend", "gamescaling") == "cpu"
                     else "codex_app_server" if getattr(args, "gcastarter_backend", "gamescaling")
                     == "codex_app_server" else "OpenAI-compatible vLLM GameScaling API")
                    if agent_kind == "gcastarter" else
                    resolved_profile.backend if resolved_profile else
                    "authenticated Codex CLI" if agent_kind == "vlm" else
                    "official Lumine 2 HTTP API" if agent_kind in
                    {"lumine2", "lumine2-cpu"} else
                    "OpenAI-compatible vLLM GameScaling API" if agent_kind == "gamescaling"
                    else "CPU-only"),
        "model_server_engine": (resolved_profile.serve.engine
                                 if resolved_profile and resolved_profile.serve else None),
        "hybrid_config": hybrid_config,
        "model_profile_path": str(model_profile_path) if agent_kind == "hybrid" else None,
        "model_endpoint": (
            (resolved_profile.endpoint or resolved_profile.base_url)
            if resolved_profile and agent_kind not in {"lumine2", "lumine2-cpu", "gamescaling", "gcastarter"}
            else ((getattr(args, "gamescaling_api_url", None) or
                   getattr(args, "model_endpoint", None) or
                   os.environ.get("GAMESCALING_API_URL") or
                   os.environ.get("MODEL_API_URL")) if agent_kind == "gamescaling" or
                      (agent_kind == "gcastarter" and getattr(args, "gcastarter_backend", "gamescaling") == "gamescaling")
                  else getattr(args, "model_endpoint", None))),
        "lumine2": ({
            "model": getattr(args, "lumine2_model", "Lumine2"),
            "endpoint": getattr(args, "model_endpoint", None) or
                        "MODEL_API_URL/MODEL_BASE_URL (default http://localhost:8000)",
            "max_tokens": getattr(args, "lumine2_max_tokens", 512),
            "timeout_s": getattr(args, "lumine2_timeout_s", 60.0),
            "session_reset": "episode start and episode transition",
            "system_prompt": "official English game and mode templates, stable within episode",
            "reasoning_history": "server-managed",
            "image_max_resolution": [1280, 720],
            "action_cadence": "six 33 ms slices per 200 ms observation",
            "server_health": getattr(args, "_lumine2_server_health", None),
            "mode": agent_kind,
        } if agent_kind in {"lumine2", "lumine2-cpu"} else None),
        "gamescaling": ({
            "model": getattr(args, "gamescaling_model", "gamescaling"),
            "endpoint": getattr(args, "gamescaling_api_url", None) or
                        getattr(args, "model_endpoint", None) or
                        "GAMESCALING_API_URL/MODEL_API_URL (default http://127.0.0.1:8000/v1)",
            "max_tokens": getattr(args, "gamescaling_max_tokens", None) or 512,
            "timeout_s": getattr(args, "gamescaling_timeout_s", 30.0),
            "history_len": getattr(args, "gamescaling_history_len", 5),
            "reasoning_effort": getattr(args, "gamescaling_reasoning_effort", None),
            "context_source": "confirmed GGA execution history",
        } if agent_kind == "gamescaling" or (agent_kind == "gcastarter" and
            getattr(args, "gcastarter_backend", "gamescaling") == "gamescaling") else None),
        "codex_app_server": ({"model": "gpt-6-luna",
            "effort": getattr(args, "gcastarter_codex_effort", "medium"),
            "transport": "persistent codex app-server", "episode_isolation": "ephemeral thread"}
            if agent_kind == "gcastarter" and
            getattr(args, "gcastarter_backend", "gamescaling") == "codex_app_server" else None),
        "tactical_vlm": tactical_config_record,
        "model_max_tokens": resolved_profile.max_tokens if resolved_profile else None,
        "hybrid_guidance_max_age_s": args.hybrid_guidance_max_age_s,
        "hybrid_immediate_max_age_s": args.hybrid_immediate_max_age_s,
        "macro_horizon_s": getattr(args, "macro_horizon_s", 5.0),
        "strategic_event_cooldown_s": getattr(args, "strategic_event_cooldown_s", 10.0),
        "strategic_periodic_s": getattr(args, "strategic_periodic_s", 60.0),
        "strategic_context_token_budget": getattr(args, "strategic_context_token_budget", 32768),
        "hybrid_response_mode": getattr(args, "hybrid_response_mode", None) or "strategic",
        "objective_reward_mode": getattr(args, "objective_reward_mode", None) or "disabled",
        "capabilities": enabled_capabilities,
        "objective_reward_weights": {"objective": getattr(args, "objective_reward_weight", .35),
            "exploration": getattr(args, "exploration_reward_weight", .40),
            "controllability": getattr(args, "controllability_reward_weight", .25)},
        "response_contract_version": (V81F_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1f-coaching" else
                V81D_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1d-coaching" else
                V81B_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1b-coaching" else
                V81C_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1c-coaching" else
                V81_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1-coaching" else
            V80_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.0-coaching" else
            V71_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v7.1-coaching" else None),
        "resolved_inference_configuration": {
            "response_mode": getattr(args, "hybrid_response_mode", None) or "strategic",
            "response_contract_version": (V81F_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1f-coaching" else
                V81D_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1d-coaching" else
                V81B_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1b-coaching" else
                V81C_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1c-coaching" else
                V81_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.1-coaching" else
                V80_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v8.0-coaching" else
                V71_RESPONSE_SCHEMA_VERSION if getattr(args, "hybrid_response_mode", None) == "v7.1-coaching" else None),
            "thinking": selected_thinking,
            "objective_initialization_reasoning_effort": _version_execution_profile(
                benchmark_version).get("objective_initialization_reasoning_effort"),
            "objective_initialization_contract_version": (
                "gca-v8.1c-request-v1:objective_understanding_v2"
                if _version_execution_profile(benchmark_version).get(
                    "objective_initialization_reasoning_effort") else None),
            "max_output_tokens": resolved_profile.max_tokens if resolved_profile else None,
            "model": args.model if agent_kind == "hybrid" else None,
            "endpoint": ((resolved_profile.endpoint or resolved_profile.base_url)
                         if agent_kind == "hybrid" and resolved_profile else
                         dry_endpoint if agent_kind == "hybrid" else None),
            "context_capacity": (65536 if hybrid_config in {
                "V6.4-4B-Native-64K", "V6.4-4B-Structured-64K", "V7", "V7.1", "V8.0", "V8.1"} else
                resolved_profile.context_capacity if resolved_profile else None),
        },
        "v51_features": _v51_features(args),
        "v81_features": {
            "visual_lifecycle": (getattr(args, "v81_lifecycle", None)
                                 if getattr(args, "v81_lifecycle", None) is not None
                                 else hybrid_config == "V8.1"),
            "action_rejection_feedback": (getattr(args, "v81_action_rejection", None)
                                           if getattr(args, "v81_action_rejection", None) is not None
                                           else hybrid_config == "V8.1"),
            "ocr_backend": "optional local tesseract"},
        "discrete_key_interval_ms": getattr(args, "discrete_key_interval_ms", 200),
        "reasoning_effort": (
            getattr(args, "gamescaling_reasoning_effort", None)
            if execution_profile.get("starter_architecture") == "target_v4" and
            getattr(args, "gcastarter_backend", "gamescaling") == "gamescaling"
            else args.reasoning_effort if agent_kind == "vlm" or
            (resolved_profile and resolved_profile.backend == "codex_cli") else None),
        "model_thinking": selected_thinking,
        "objective_initialization_reasoning_effort": _version_execution_profile(
            benchmark_version).get("objective_initialization_reasoning_effort"),
        "objective_initialization_contract_version": (
            "gca-v8.1c-request-v1:objective_understanding_v2"
            if _version_execution_profile(benchmark_version).get(
                "objective_initialization_reasoning_effort") else None),
        "history_steps": args.history_steps,
        "history_images": args.history_images,
        "official_api_version": "1.3",
        "official_fps": 20,
        "official_decision_interval_s": GGA_DECISION_INTERVAL_S,
        "official_decision_deadline_s": GGA_DECISION_LIMIT_S,
        "inference_mode": "realtime",
        "score_source": "local evaluator-only state readers; official game readers withheld",
        "benchmark_version": benchmark_version,
        "gcav4_agent_version": (execution_profile.get("starter_version", benchmark_version)
            if agent_kind == "gcastarter" and target_v4 else None),
        "source_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=PROJECT_ROOT,
            capture_output=True, text=True, check=False).stdout.strip() or None,
        "source_tree_dirty": bool(git_status),
        "source_tree_status": git_status,
        "source_diff_sha256": hashlib.sha256(git_diff).hexdigest() if git_diff else None,
        "model_profile_sha256": (hashlib.sha256(model_profile_path.read_bytes()).hexdigest()
                                  if model_profile_path.is_file() else None),
        "enabled_capabilities": {
            "agent": agent_kind, "hybrid_config": hybrid_config,
            "capabilities": dict(enabled_capabilities),
            "tactical_model": dict(tactical_config_record),
            "v51_features": _v51_features(args),
        "v81_features": {
            "visual_lifecycle": (getattr(args, "v81_lifecycle", None)
                                 if getattr(args, "v81_lifecycle", None) is not None
                                 else hybrid_config == "V8.1"),
            "action_rejection_feedback": (getattr(args, "v81_action_rejection", None)
                                           if getattr(args, "v81_action_rejection", None) is not None
                                           else hybrid_config == "V8.1"),
            "ocr_backend": "optional local tesseract"},
            "macro_execution": bool(getattr(args, "v51_macro_execution", True)),
            "strategic_response_mode": getattr(args, "hybrid_response_mode", None) or "strategic",
            "objective_reward_mode": getattr(args, "objective_reward_mode", None) or "disabled",
            "objective_reward_weights": {"objective": getattr(args, "objective_reward_weight", .35),
                "exploration": getattr(args, "exploration_reward_weight", .40),
                "controllability": getattr(args, "controllability_reward_weight", .25)},
            "visual_lifecycle": bool(getattr(args, "v81_lifecycle", None)
                if getattr(args, "v81_lifecycle", None) is not None else hybrid_config == "V8.1"),
            "action_rejection_feedback": bool(getattr(args, "v81_action_rejection", None)
                if getattr(args, "v81_action_rejection", None) is not None else hybrid_config == "V8.1"),
        },
        "headless": True,
        "controller_config": ({
            "seed": base_seed,
            "exploration_c": 0.8,
            "max_actions": 32,
            "max_keys_per_action": 2,
            "durations_s": [0.2, 0.4, 0.8],
            "history_size": 8,
            "stagnation_window": 6,
        } if agent_kind in {"cpu-explorer", "hybrid"} else None),
    }
    gpu_samples: list[dict[str, Any]] = []
    gpu_stop = asyncio.Event()
    gpu_sampler = None
    if (agent_kind == "hybrid" and resolved_profile and resolved_profile.serve and
            resolved_profile.serve.engine == "sglang") or tactical_enabled:
        config["gpu_telemetry"] = "nvidia-smi sampled every 2 seconds when available"
        gpu_sampler = asyncio.create_task(_sample_gpu(gpu_stop, gpu_samples))
    (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    tactical_server_manager = None
    tactical_server_error = None
    if tactical_enabled and not tactical_endpoint_external:
        tactical_server_manager = TacticalServerManager(
            profile_name=getattr(args, "tactical_model", "qwen3.5-0.8b-tactical"),
            endpoint=tactical_endpoint,
            precision=getattr(args, "tactical_precision", "bfloat16"),
            startup_timeout_s=float(getattr(args, "tactical_startup_timeout_s", 600.0)),
            interpreter=_tactical_server_interpreter(args),
            expected_model=tactical_profile.model,
            log_path=output / "tactical_server.log")
        try:
            ownership = await tactical_server_manager.ensure_ready()
            config["tactical_vlm"]["server_ownership"] = ownership
        except Exception as exc:
            tactical_server_error = f"{type(exc).__name__}: {exc}"[:800]
            config["tactical_vlm"]["server_ownership"] = "startup_failed"
            config["tactical_vlm"]["server_error"] = tactical_server_error
            config["tactical_vlm"]["server_interpreter"] = tactical_server_manager.interpreter
            config["tactical_vlm"]["server_command"] = list(tactical_server_manager.command)
            config["tactical_vlm"]["server_log"] = str(output / "tactical_server.log")
            print("Tactical SGLang startup failed; CPU gameplay will continue: " +
                  f"{tactical_server_error}; interpreter={tactical_server_manager.interpreter}; "
                  f"command={list(tactical_server_manager.command)!r}; "
                  f"log={output / 'tactical_server.log'}", flush=True)
        (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    if getattr(args, "runtime", "official") == "official":
        from .gga_official_benchmark import run_official_gga_benchmark
        features = config["v51_features"]
        v81_features = config["v81_features"]
        agent_config = {
            "agent_kind": agent_kind,
            "seed": base_seed,
            "model_id": str(model_profile_path),
            "thinking": selected_thinking,
            "history_steps": args.history_steps,
            "history_images": args.history_images,
            "response_mode": config["hybrid_response_mode"],
            "capabilities": config["capabilities"],
            "lumine2_model": getattr(args, "lumine2_model", "Lumine2"),
            "lumine2_api_url": getattr(args, "model_endpoint", None),
            "lumine2_max_tokens": getattr(args, "lumine2_max_tokens", 512),
            "lumine2_timeout_s": getattr(args, "lumine2_timeout_s", 60.0),
            "lumine2_instruction": getattr(args, "lumine2_instruction", None),
            "gamescaling_model": getattr(args, "gamescaling_model", "gamescaling"),
            "gcastarter_backend": getattr(args, "gcastarter_backend", "gamescaling"),
            "gcastarter_llm_frequency_s": getattr(args, "gcastarter_llm_frequency_s", 10.0),
            "gcastarter_initial_wait_s": getattr(args, "gcastarter_initial_wait_s", 10.0),
            **({"gcastarter_max_scripts": getattr(args, "gcastarter_max_scripts", 30)}
                if not target_v4 else {}),
            "gcastarter_max_words": getattr(args, "gcastarter_max_words", 50),
            "gcastarter_screenshot_frequency_s": getattr(
                args, "gcastarter_screenshot_frequency_s", 0.6),
            "gcastarter_codex_effort": getattr(args, "gcastarter_codex_effort", "medium"),
            "gcastarter_architecture": _version_execution_profile(benchmark_version).get(
                "starter_architecture", "v1"),
            "gcastarter_strategic_prompt_variant": getattr(
                args, "gcastarter_strategic_prompt_variant", "v1"),
            "gcastarter_json_action_prompt_variant": getattr(
                args, "gcastarter_json_action_prompt_variant", None),
            "gcastarter_score_prompt_variant": getattr(args, "gcastarter_score_prompt_variant", "B"),
            "use_agent57": bool(getattr(args, "use_agent57", False)),
            "gcastarter_debug": bool(getattr(args, "gcastarter_debug", False)),
            "gcastarter_fasteval": bool(getattr(args, "gcastarter_fasteval", False)),
            "gcastarter_agent57_window_s": getattr(args, "gcastarter_agent57_window_s", 5.0),
            "gcastarter_agent57_reward_history_s": getattr(
                args, "gcastarter_agent57_reward_history_s", 60.0),
            "gcastarter_agent57_score_interval_s": getattr(
                args, "gcastarter_agent57_score_interval_s", 1.5),
            "gcav4_backend": getattr(args, "gcastarter_backend", "gamescaling"),
            "gcav4_agent_version": execution_profile.get("starter_version", benchmark_version),
            "gcav4_model": getattr(args, "gamescaling_model", "gamescaling"),
            "gcav4_api_url": getattr(args, "gamescaling_api_url", None) or
                getattr(args, "model_endpoint", None) or
                ("http://127.0.0.1:8080/v1" if target_v4 and
                    getattr(args, "qwen4", False) else None),
            "gcav4_api_key": getattr(args, "gamescaling_api_key", None),
            "gcav4_max_tokens": getattr(args, "gamescaling_max_tokens", None) or
                execution_profile.get("starter_gamescaling_max_tokens", 4096),
            "gcav4_timeout_s": getattr(args, "gamescaling_timeout_s", 120.0),
            "gcav4_history_len": getattr(args, "gamescaling_history_len", 5),
            "gcav4_learning_ablation": v4_ablation,
            "gcav4_architecture_variant": v4_architecture_variant,
            "gcav4_memory_path": str(v4_memory_snapshot.resolve()) if v4_memory_snapshot else None,
            "gcav4_debug": bool(getattr(args, "gcastarter_debug", False) or abti_debug),
            "gcav4_strategic_prompt": getattr(args, "strategic_prompt", "v9"),
            "gcav4_reasoning": bool(getattr(args, "reasoning", "off") != "off"),
            "gcav4_reasoning_effort": getattr(args, "reasoning", "off"),
            "gcav4_strategy_interval_s": getattr(args, "llm_freq", 10.0),
            "gcav4_initial_wait_s": getattr(args, "wait_llm_call", 10.0),
            "gcav4_screenshot_frequency_s": getattr(args, "sample_freq", 0.6),
            "gcav4_max_words": getattr(args, "max_words", 300),
            "gcav4_max_images": getattr(args, "llm_img", 4),
            "gcav4_lifecycle_ocr": "tesseract",
            "gamescaling_api_url": getattr(args, "gamescaling_api_url", None) or
                getattr(args, "model_endpoint", None),
            "gamescaling_api_key": getattr(args, "gamescaling_api_key", None),
            "gamescaling_max_tokens": getattr(args, "gamescaling_max_tokens", None) or 512,
            "gamescaling_timeout_s": getattr(args, "gamescaling_timeout_s", 30.0),
            "gamescaling_history_len": getattr(args, "gamescaling_history_len", 5),
            "gamescaling_reasoning": getattr(args, "gamescaling_reasoning", True),
            "gamescaling_reasoning_effort": getattr(args, "gamescaling_reasoning_effort", None),
            "tactical_config": {
                "enabled": tactical_enabled,
                "model": tactical_profile.model,
                "endpoint": tactical_endpoint,
                "timeout_s": float(getattr(args, "tactical_timeout_s", 2.5)),
                "recommendation_ttl_s": float(getattr(args, "tactical_ttl_s", 2.0)),
                "max_image_size": (tactical_max_image, tactical_max_image),
                "response_mode": tactical_response_mode,
                "adaptive_visual_input": tactical_adaptive_visual,
                "max_visual_crops": tactical_max_crops,
                "max_candidates": int(getattr(args, "tactical_max_candidates", 12)),
                "max_recent_actions": int(getattr(args, "tactical_max_recent_actions", 5)),
                "max_mechanics": int(getattr(args, "tactical_max_mechanics", 3)),
                "max_output_tokens": tactical_output_tokens,
                "constrained_decoding": bool(getattr(args, "tactical_constrained_decoding", True)),
            },
            "hybrid_options": {
                "guidance_max_age_s": args.hybrid_guidance_max_age_s,
                "immediate_max_age_s": args.hybrid_immediate_max_age_s,
                "macro_horizon_s": getattr(args, "macro_horizon_s", 5.0),
                "discrete_key_interval_ms": getattr(args, "discrete_key_interval_ms", 200),
                "temporal_memory_enabled": features["temporal_memory"],
                "strategic_context_enabled": features["strategic_context"],
                "action_effect_adaptation_enabled": features["action_effect_adaptation"],
                "strategic_guidance_enabled": features["strategic_guidance"],
                "macro_execution_enabled": features["macro_execution"],
                "strategic_event_cooldown_s": float(getattr(args, "strategic_event_cooldown_s", 10.0)),
                "strategic_periodic_s": float(getattr(args, "strategic_periodic_s", 60.0)),
                "strategic_context_token_budget": int(getattr(args, "strategic_context_token_budget", 32768)),
                **_objective_initialization_hybrid_options(benchmark_version),
                "lifecycle_enabled": bool(v81_features["visual_lifecycle"]),
                "action_rejection_enabled": bool(v81_features["action_rejection_feedback"]),
                "objective_reward_mode": config["objective_reward_mode"],
                "objective_reward_weight": getattr(args, "objective_reward_weight", .35),
                "exploration_reward_weight": getattr(args, "exploration_reward_weight", .40),
                "controllability_reward_weight": getattr(args, "controllability_reward_weight", .25),
                "capabilities": config["capabilities"],
            },
        }
        try:
            return await asyncio.to_thread(
                run_official_gga_benchmark,
                args=args, config=config, agent_config=agent_config, output=output,
                run_id=run_id, run_count=run_count, base_seed=base_seed,
                duration_s=duration_s, selected_ids=selected_ids,
                repeat_same_seed=bool(_version_execution_profile(benchmark_version).get(
                    "repeat_same_seed")))
        finally:
            if gpu_sampler is not None:
                gpu_stop.set()
                await gpu_sampler
            if tactical_server_manager is not None:
                try:
                    await tactical_server_manager.close()
                except Exception as exc:
                    LOGGER.exception("Tactical server cleanup failed")
    all_runs: list[dict[str, Any]] = []
    for run_index in range(run_count):
        repeat_same_seed = bool(_version_execution_profile(benchmark_version).get("repeat_same_seed"))
        current_seed = base_seed if repeat_same_seed else base_seed + run_index
        current_run_id = f"{run_id}_r{run_index + 1:02d}"
        harness = (HybridHarness(
            model_id=str(model_profile_path),
            config=VLMConfig(history_steps=args.history_steps, images_max=args.history_images,
                             thinking=selected_thinking),
            explorer_config=ExplorerConfig(seed=current_seed),
            guidance_max_age_s=args.hybrid_guidance_max_age_s,
            immediate_max_age_s=args.hybrid_immediate_max_age_s,
            macro_horizon_s=getattr(args, "macro_horizon_s", 5.0),
            response_mode=getattr(args, "hybrid_response_mode", None) or "strategic",
            discrete_key_interval_ms=getattr(args, "discrete_key_interval_ms", 200),
            temporal_memory_enabled=getattr(args, "v51_temporal_memory", True),
            strategic_context_enabled=getattr(args, "v51_strategic_context", True),
            action_effect_adaptation_enabled=getattr(args, "v51_action_effect_adaptation", True),
            strategic_guidance_enabled=getattr(args, "v51_strategic_guidance", True),
            macro_execution_enabled=getattr(args, "v51_macro_execution", True),
            strategic_event_cooldown_s=float(getattr(args, "strategic_event_cooldown_s", 10.0)),
            strategic_periodic_s=float(getattr(args, "strategic_periodic_s", 60.0)),
            strategic_context_token_budget=int(getattr(args, "strategic_context_token_budget", 32768)),
            objective_initialization_reasoning_effort=_version_execution_profile(
                benchmark_version).get("objective_initialization_reasoning_effort"),
            lifecycle_enabled=(getattr(args, "v81_lifecycle", None)
                               if getattr(args, "v81_lifecycle", None) is not None
                               else str(hybrid_config).startswith("V8.1")),
            action_rejection_enabled=(getattr(args, "v81_action_rejection", None)
                                      if getattr(args, "v81_action_rejection", None) is not None
                                      else str(hybrid_config).startswith("V8.1")),
            objective_reward_mode=getattr(args, "objective_reward_mode", None) or "disabled",
            objective_reward_weight=getattr(args, "objective_reward_weight", .35),
            exploration_reward_weight=getattr(args, "exploration_reward_weight", .40),
            controllability_reward_weight=getattr(args, "controllability_reward_weight", .25),
            capabilities=config["capabilities"],
            tactical_config={
                "enabled": tactical_enabled,
                "model": tactical_profile.model,
                "endpoint": tactical_endpoint,
                "timeout_s": float(getattr(args, "tactical_timeout_s", 2.5)),
                "recommendation_ttl_s": float(getattr(args, "tactical_ttl_s", 2.0)),
                "max_image_size": (tactical_max_image, tactical_max_image),
                "response_mode": tactical_response_mode,
                "adaptive_visual_input": tactical_adaptive_visual,
                "max_visual_crops": tactical_max_crops,
                "max_candidates": int(getattr(args, "tactical_max_candidates", 12)),
                "max_recent_actions": int(getattr(args, "tactical_max_recent_actions", 5)),
                "max_mechanics": int(getattr(args, "tactical_max_mechanics", 3)),
                "max_output_tokens": tactical_output_tokens,
                "constrained_decoding": bool(getattr(args, "tactical_constrained_decoding", True)),
            },
        ) if agent_kind == "hybrid" else VLMHarness(
            model_id=str(model_profile_path),
            config=VLMConfig(history_steps=args.history_steps, images_max=args.history_images),
        ) if agent_kind == "vlm" else AdaptiveExplorer(ExplorerConfig(seed=current_seed)))
        if tactical_enabled and tactical_server_error:
            warmup = {"status": "failed", "error": tactical_server_error}
            harness.tactical_worker.set_available(False, tactical_server_error)
            config["tactical_vlm"]["warmup"] = warmup
            (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        elif tactical_enabled:
            try:
                warmup = await harness.tactical_worker.warmup()
                warmup["status"] = "complete"
                harness.tactical_worker.set_available(True)
            except Exception as exc:
                warmup = {"status": "failed", "error": f"{type(exc).__name__}: {exc}"[:300]}
                harness.tactical_worker.set_available(False, warmup["error"])
                print("Tactical VLM warm-up failed; CPU gameplay will continue and tactical requests will retry: "
                      + warmup["error"], flush=True)
            config["tactical_vlm"]["warmup"] = warmup
            if warmup.get("status") == "failed":
                config["tactical_vlm"]["server_error"] = warmup.get("error")
                config["tactical_vlm"]["server_interpreter"] = (
                    _tactical_server_interpreter(args))
                config["tactical_vlm"]["server_log"] = (
                    str(output / "tactical_server.log") if tactical_server_manager else None)
            config["tactical_vlm"].setdefault("server_interpreter",
                _tactical_server_interpreter(args))
            config["tactical_vlm"].setdefault("server_command",
                list(tactical_server_manager.command) if tactical_server_manager else None)
            config["tactical_vlm"].setdefault("server_log",
                str(output / "tactical_server.log") if not tactical_endpoint_external else None)
            (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        game_results = []
        for index, game_id in enumerate(selected_ids):
            game = games[game_id]
            seed = game_seed(current_seed, game_id)
            game_started_callback = getattr(args, "gcastarter_game_started_callback", None)
            if agent_kind == "gcastarter" and callable(game_started_callback):
                game_started_callback(game.title or game_id)
            try:
                result = await _run_game(
                    game=game,
                    harness=harness,
                    seed=seed,
                    duration_s=duration_s,
                    output=output,
                    run_id=current_run_id,
                    game_index=index,
                    artifact_profile=artifact_profile,
                    abti_debug=abti_debug,
                )
            except Exception as exc:
                result = {
                    "game_id": game_id,
                    "title": game.title,
                    "status": "error",
                    "error": f"{type(exc).__name__}: {exc}",
                    "traceback": traceback.format_exc(),
                    "normalized_score": None,
                    "model_calls": 0,
                    "tokens": {},
                    "duration_s": 0.0,
                    "execution_errors": 1,
                    "decision_timeouts": 0,
                    "effective_actions": 0,
                    "latency_samples": {},
                }
            if target_v4:
                trace_path = output / "episodes" / f"{current_run_id}_{game_id}" / "trace.jsonl"
                result["v4_console_metrics"] = _v4_trace_metrics(trace_path)
            game_results.append(result)
            print(f"[{run_index + 1}/{run_count}] {game_id}: {result.get('status')}", flush=True)
        try:
            await harness.close()
        except Exception as exc:
            LOGGER.exception("Harness cleanup failed after benchmark run %s", current_run_id)
        for store in getattr(harness, "_abti_ram_screenshot_stores", ()):
            try:
                store.close()
            except Exception:
                LOGGER.exception("RAM screenshot store cleanup failed after benchmark run %s",
                                  current_run_id)
        if hasattr(harness, "_abti_ram_screenshot_stores"):
            harness._abti_ram_screenshot_stores.clear()
        run_score = aggregate_gga_scores({row["game_id"]: row.get("normalized_score") for row in game_results})
        all_runs.append({"run_id": current_run_id, "seed": current_seed,
                         "aggregate_score": run_score, "games": game_results})
    if tactical_server_manager is not None:
        await tactical_server_manager.close()
    gpu_telemetry = None
    if gpu_sampler is not None:
        gpu_stop.set()
        await gpu_sampler
        if gpu_samples:
            gpu_path = output / "gpu_telemetry.csv"
            fields = list(gpu_samples[0])
            with gpu_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows(gpu_samples)
            gpu_telemetry = {
                "sample_count": len(gpu_samples),
                "gpu_name": gpu_samples[-1]["gpu_name"],
                "memory_total_mb": max(row["memory_total_mb"] for row in gpu_samples),
                "memory_used_mean_mb": _mean([float(row["memory_used_mb"]) for row in gpu_samples]),
                "memory_used_peak_mb": max(row["memory_used_mb"] for row in gpu_samples),
                "gpu_utilization_mean_pct": _mean([float(row["gpu_utilization_pct"]) for row in gpu_samples]),
                "gpu_utilization_peak_pct": max(row["gpu_utilization_pct"] for row in gpu_samples),
                "memory_utilization_mean_pct": _mean([float(row["memory_utilization_pct"]) for row in gpu_samples]),
                "artifact": str(gpu_path),
            }
    results = {
        "schema_version": 2,
        "duration_s_per_game": duration_s,
        "artifact_profile": artifact_profile,
        "status": "complete" if len(all_runs) == run_count and all(
            len(run["games"]) == len(selected_ids)
            and len({row.get("game_id") for row in run["games"]}) == len(selected_ids)
            and all(row.get("status") == "complete" and not row.get("score_estimated") and
                    isinstance(row.get("raw_score"), (int, float)) and math.isfinite(row["raw_score"]) and
                    isinstance(row.get("normalized_score"), (int, float)) and
                    math.isfinite(row["normalized_score"]) for row in run["games"])
            for run in all_runs
        ) else "partial",
        "config": config,
        "runs": all_runs,
        "aggregate_score": (sum(run["aggregate_score"] for run in all_runs
                                 if run["aggregate_score"] is not None) /
                            sum(run["aggregate_score"] is not None for run in all_runs)
                            if any(run["aggregate_score"] is not None for run in all_runs) else None),
        "metrics": aggregate_gga_metrics(all_runs),
    }
    if target_v4:
        results["metrics"]["model_response_latency_s"] = \
            _model_response_latency_summary(all_runs)
    results["scoring_coverage"] = results["metrics"].get("scoring_coverage")
    storage_rows = [row for run in all_runs for row in run["games"]]
    storage_categories: dict[str, int] = {}
    for row in storage_rows:
        for category, size in ((row.get("artifact_storage") or {}).get("bytes_by_category") or {}).items():
            storage_categories[category] = storage_categories.get(category, 0) + int(size)
    trace_metrics_rows = [row.get("trace_metrics") or {} for row in storage_rows]
    decisions_total = sum(int(row.get("controller_decisions", 0)) for row in storage_rows)
    instrumentation_total_s = sum(float(row.get("instrumentation_overhead_s", 0.0))
                                  for row in trace_metrics_rows)
    results["artifact_storage"] = {
        "bytes_by_category": storage_categories,
        "total_bytes": sum(storage_categories.values()),
        "total_mib": round(sum(storage_categories.values()) / (1024 * 1024), 3),
        "target_mib": 200,
        "target_met": sum(storage_categories.values()) < 200 * 1024 * 1024,
        "instrumentation_overhead_s": round(instrumentation_total_s, 6),
        "instrumentation_overhead_mean_ms_per_decision": round(
            instrumentation_total_s * 1000 / decisions_total, 6) if decisions_total else None,
        "instrumentation_target_ms_per_decision": 1.0,
    }
    if gpu_telemetry is not None:
        results["gpu_telemetry"] = gpu_telemetry
    if agent_kind == "hybrid":
        rows = [{**row, "run_id": row.get("run_id") or run.get("run_id")}
                for run in all_runs for row in run["games"]]
        hybrid_rows = [row.get("hybrid") or {} for row in rows]
        strategic_latencies = [value for row in hybrid_rows
                               for value in row.get("inference_latency_s", [])]
        structured_received = sum(int(row.get("structured_response_received", 0)) for row in hybrid_rows)
        structured_valid = sum(int(row.get("structured_response_valid", 0)) for row in hybrid_rows)
        structured_invalid = sum(int(row.get("structured_response_invalid", 0)) for row in hybrid_rows)
        cpu_fallbacks = sum(int(row.get("cpu_fallback_decisions", 0)) for row in hybrid_rows)
        controller_decisions = sum(int(row.get("controller_decisions", 0)) for row in hybrid_rows)
        episode_decisions = sum(int(row.get("controller_decisions", 0)) for row in rows)
        macro_failure_reasons: dict[str, int] = {}
        macro_validation_failure_reasons: dict[str, int] = {}
        macro_compilation_failure_reasons: dict[str, int] = {}
        for row in hybrid_rows:
            for reason, count in row.get("macro_failure_reasons", {}).items():
                macro_failure_reasons[reason] = macro_failure_reasons.get(reason, 0) + int(count)
            for reason, count in row.get("macro_validation_failure_reasons", {}).items():
                macro_validation_failure_reasons[reason] = (
                    macro_validation_failure_reasons.get(reason, 0) + int(count))
            for reason, count in row.get("macro_compilation_failure_reasons", {}).items():
                macro_compilation_failure_reasons[reason] = (
                    macro_compilation_failure_reasons.get(reason, 0) + int(count))
        results["hybrid_metrics"] = {
            "proposals_received": sum(int(row.get("proposals_received", 0)) for row in hybrid_rows),
            "proposals_accepted": sum(int(row.get("proposals_accepted", 0)) for row in hybrid_rows),
            "proposals_rejected": sum(int(row.get("proposals_rejected", 0)) for row in hybrid_rows),
            "tactical_memory_effect_updates": sum(
                int(row.get("tactical_memory_effect_updates", 0)) for row in hybrid_rows),
            "tactical_memory_mechanic_updates": sum(
                int(row.get("tactical_memory_mechanic_updates", 0)) for row in hybrid_rows),
            "tactical_memory_by_game": {f"{row.get('run_id') or 'run'}:{row.get('game_id')}": (row.get("hybrid") or {}).get(
                "tactical_memory_summary", {}) for row in rows},
            "immediate_overrides": sum(int(row.get("immediate_overrides", 0)) for row in hybrid_rows),
            "immediate_rejections": sum(int(row.get("immediate_rejections", 0)) for row in hybrid_rows),
            "native_actions_proposed": sum(int(row.get("native_actions_proposed", 0)) for row in hybrid_rows),
            "native_actions_accepted": sum(int(row.get("native_actions_accepted", 0)) for row in hybrid_rows),
            "native_actions_rejected": sum(int(row.get("native_actions_rejected", 0)) for row in hybrid_rows),
            "model_response_events": sum(int(row.get("model_response_count", 0)) for row in hybrid_rows),
            "native_thinking_observed": sum(int(row.get("native_thinking_observed", 0)) for row in hybrid_rows),
            "thinking_request_options": next((row.get("thinking_request_options") for row in hybrid_rows
                                               if row.get("thinking_request_options")), {}),
            "model_response_artifacts": [row.get("model_response_artifact") for row in hybrid_rows
                                          if row.get("model_response_artifact")],
            "cpu_decisions_influenced": sum(int(row.get("decisions_influenced", 0)) for row in hybrid_rows),
            "background_inference_latency_s": _latency_distribution(strategic_latencies),
            "tactical_vlm": _aggregate_tactical_metrics(rows),
            "macros_generated": sum(int(row.get("macros_generated", 0)) for row in hybrid_rows),
            "macros_accepted": sum(int(row.get("macros_accepted", 0)) for row in hybrid_rows),
            "macros_completed": sum(int(row.get("macros_completed", 0)) for row in hybrid_rows),
            "macros_interrupted": sum(int(row.get("macros_interrupted", 0)) for row in hybrid_rows),
            "macro_horizon_completions": sum(int(row.get("macro_horizon_completions", 0)) for row in hybrid_rows),
            "macros_rejected": sum(int(row.get("macros_rejected", 0)) for row in hybrid_rows),
            "macros_expired": sum(int(row.get("macros_expired", 0)) for row in hybrid_rows),
            "macro_parse_failures": sum(int(row.get("macro_parse_failures", 0)) for row in hybrid_rows),
            "macro_execution_failures": sum(int(row.get("macro_execution_failures", 0)) for row in hybrid_rows),
            "macro_scene_invalidations": sum(int(row.get("macro_scene_invalidations", 0)) for row in hybrid_rows),
            "macro_seconds": round(sum(float(row.get("macro_seconds", 0.0)) for row in hybrid_rows), 6),
            "macro_gameplay_fraction": round(
                sum(float(row.get("macro_seconds", 0.0)) for row in hybrid_rows) /
                max(1.0, sum(float(row.get("duration_s", duration_s)) for row in rows)), 6
            ),
            "macro_duration_s": _latency_distribution([
                float(value) for row in hybrid_rows
                for value in row.get("macro_duration_samples_s", [])
            ]),
            "macro_contract": {
                metric: sum(int(row.get(metric, 0)) for row in hybrid_rows)
                for metric in (
                    "macro_validation_attempts", "macro_validation_successes",
                    "macro_compilation_attempts", "macro_compilation_successes",
                    "macro_acceptance_attempts", "macro_acceptance_successes",
                    "macro_execution_attempts", "macro_execution_successes",
                )
            } | {"failure_reasons": macro_failure_reasons,
                 "validation_failure_reasons": macro_validation_failure_reasons,
                 "compilation_failure_reasons": macro_compilation_failure_reasons},
            "cpu_fallback_decisions": cpu_fallbacks,
            "cpu_fallback_frequency": cpu_fallback_frequency(cpu_fallbacks, episode_decisions),
            "learned_penalty_selection_changes": sum(
                int(row.get("penalty_selection_changes", 0)) for row in hybrid_rows),
            "cpu_decisions_suppressed": sum(int(row.get("cpu_decisions_suppressed", 0)) for row in hybrid_rows),
            "proposal_expirations": sum(int(row.get("proposal_expirations", 0)) for row in hybrid_rows),
            "proposal_scene_invalidations": sum(int(row.get("proposal_scene_invalidations", 0)) for row in hybrid_rows),
            "proposal_parsing_failures": sum(int(row.get("proposal_parsing_failures", 0)) for row in hybrid_rows),
            "proposal_execution_failures": sum(int(row.get("proposal_execution_failures", 0)) for row in hybrid_rows),
            "inference_requests_started": sum(int(row.get("inference_requests_started", 0)) for row in hybrid_rows),
            "inference_requests_completed": sum(int(row.get("inference_requests_completed", 0)) for row in hybrid_rows),
            "inference_requests_cancelled": sum(int(row.get("inference_requests_cancelled", 0)) for row in hybrid_rows),
            "inference_requests_timed_out": sum(int(row.get("inference_requests_timed_out", 0)) for row in hybrid_rows),
            "rejection_reasons": {
                reason: sum(int((row.get("rejection_reasons") or {}).get(reason, 0)) for row in hybrid_rows)
                for reason in sorted({reason for row in hybrid_rows
                                      for reason in (row.get("rejection_reasons") or {})})
            },
            "missed_decision_boundaries": sum(int(row.get("missed_decision_boundaries", 0)) for row in rows),
            "telemetry_reconciliation": {
                "all_games_reconciled": all(
                    bool((row.get("telemetry_reconciliation") or {}).get("inference_requests", {}).get("reconciled"))
                    and bool((row.get("telemetry_reconciliation") or {}).get("proposals", {}).get("reconciled"))
                    and bool((row.get("telemetry_reconciliation") or {}).get("macros", {}).get("reconciled"))
                    and bool((row.get("telemetry_reconciliation") or {}).get("macro_terminals_match_counters"))
                    for row in hybrid_rows
                ),
                "per_game": {
                    game_row["game_id"]: game_row.get("hybrid", {}).get("telemetry_reconciliation")
                    for game_row in rows
                },
            },
            "inference_errors": [error for row in hybrid_rows for error in row.get("inference_errors", [])],
            "structured_response_attempts": sum(int(row.get("structured_response_attempts", 0)) for row in hybrid_rows),
            "structured_response_received": structured_received,
            "structured_response_valid": structured_valid,
            "structured_response_invalid": structured_invalid,
            "structured_response_validity_rate": round(
                structured_valid / max(1, structured_valid + structured_invalid), 6),
            "strategic_objective_updates": sum(int(row.get("strategic_objective_updates", 0)) for row in hybrid_rows),
            "same_objective_continuations": sum(int(row.get("same_objective_continuations", 0)) for row in hybrid_rows),
            "strategic_event_counts": {
                kind: sum(int((row.get("strategic_events") or {}).get(kind, 0)) for row in hybrid_rows)
                for kind in sorted({kind for row in hybrid_rows for kind in (row.get("strategic_events") or {})})
            },
            "strategic_events": [event for row in hybrid_rows
                                 for event in row.get("strategic_event_log", [])],
            "strategic_event_to_request_s": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("strategic_event_to_request_s", [])]),
            "strategic_event_to_intervention_s": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("strategic_event_to_intervention_s", [])]),
            "strategy_lifecycles": [event for row in hybrid_rows
                                    for event in row.get("strategy_lifecycles", [])],
            "strategy_assessments": {
                state: sum(int((row.get("strategy_assessments") or {}).get(state, 0)) for row in hybrid_rows)
                for state in sorted({state for row in hybrid_rows for state in (row.get("strategy_assessments") or {})})
            },
            "reflection_event_count": sum(len(row.get("reflection_events", [])) for row in hybrid_rows),
            "coaching_influence_decisions": sum(int(row.get("coaching_influence_decisions", 0)) for row in hybrid_rows),
            "coaching_response_normalizations": [event for row in hybrid_rows
                for event in row.get("coaching_response_normalizations", [])],
            "context_assembly_s": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_assembly_s", [])]),
            "context_input_tokens": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_input_tokens", [])]),
            "context_total_tokens": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_total_tokens", [])]),
            "context_utilization": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_utilization", [])]),
            "context_capacities": sorted({int(value) for row in hybrid_rows
                for value in row.get("context_capacities", []) if int(value) > 0}),
            "context_compaction_count": sum(int(row.get("context_compaction_count", 0))
                for row in hybrid_rows),
            "context_overflow_failures": sum(int(row.get("context_overflow_failures", 0))
                for row in hybrid_rows),
            "provider_input_tokens": sum(sum(int(value) for value in row.get(
                "provider_input_tokens", [])) for row in hybrid_rows),
            "provider_output_tokens": sum(sum(int(value) for value in row.get(
                "provider_output_tokens", [])) for row in hybrid_rows),
            "context_images_per_request": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_image_counts", [])]),
            "context_text_chars_per_request": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("context_text_chars", [])]),
            "temporal_memory_bytes": _latency_distribution([
                float(value) for row in hybrid_rows for value in row.get("temporal_memory_bytes", [])]),
            "action_effect_samples": sum(int(row.get("action_effect_samples", 0)) for row in hybrid_rows),
            "unchanged_action_effects": sum(int(row.get("unchanged_action_effects", 0)) for row in hybrid_rows),
            "repeated_ineffective_action_effects": sum(
                int(row.get("repeated_ineffective_action_effects", 0)) for row in hybrid_rows),
        }
        results["hybrid_metrics"]["tactical_vlm"]["gpu_telemetry_available"] = gpu_telemetry is not None
    results = _json_compatible(results)
    _attach_postmortem_analysis(results, output)
    step3_timing_report = write_step3_operation_timing_report(
        output, game_ids=selected_ids,
        game_titles={game_id: (games[game_id].title or game_id)
            for game_id in selected_ids})
    (output / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    lines = [
        "# GGA Practice Benchmark Results", "",
        f"- Status: `{results['status']}`",
        f"- Agent: `{agent_kind}`" + (
            f"; model `{args.model}` ({args.reasoning_effort})" if agent_kind == "vlm" else
            f"; hybrid model `{args.model}` ({config.get('reasoning_effort') or config.get('model_thinking')})" if agent_kind == "hybrid" else
            "; zero model calls/tokens"
        ),
        f"- Duration per game: `{duration_s:g}` seconds",
        f"- Runs / base seed: `{run_count}` / `{base_seed}`",
        f"- Aggregate normalized score: `{results['aggregate_score']}` (0–1)",
        f"- Post-mortem analysis: `{results['postmortem_analysis']['status']}`; "
        f"report `{results['postmortem_analysis']['report']}`",
        f"- Script consolidation: `{(results['postmortem_analysis'].get('script_consolidation') or {}).get('status', 'unavailable')}`; "
        f"report `{(results['postmortem_analysis'].get('script_consolidation') or {}).get('report', 'not available')}`",
        f"- Scoring coverage: `{results['metrics']['scoring_coverage']['scored']}/{results['metrics']['scoring_coverage']['total']}`",
        "- Scores use the official reference normalization, with local evaluator readers.", "",
        "- Latency mean/p95 (screenshot ms; decision s; observation-to-action s): "
        f"`{results['metrics']['latency_s']['screenshot_capture_latency_s']['mean']}` / "
        f"`{results['metrics']['latency_s']['screenshot_capture_latency_s']['p95']}`; "
        f"`{results['metrics']['latency_s']['decision_latency_s']['mean']}` / "
        f"`{results['metrics']['latency_s']['decision_latency_s']['p95']}`; "
        f"`{results['metrics']['latency_s']['observation_to_action_latency_s']['mean']}` / "
        f"`{results['metrics']['latency_s']['observation_to_action_latency_s']['p95']}`",
        f"- Effective actions/s: `{results['metrics']['effective_actions_per_s']}`; "
        f"execution errors / decision timeouts: `{results['metrics']['execution_errors']}` / "
        f"`{results['metrics']['decision_timeouts']}`",
        "",
    ]
    if step3_timing_report is not None:
        lines.append(f"- Step 3 operation timings: `{step3_timing_report.name}`")
    tactical_report = config.get("tactical_vlm") or {}
    if tactical_report.get("enabled"):
        lines.extend([
            f"- Tactical endpoint startup/warm-up: `{tactical_report.get('server_ownership')}` / "
            f"`{(tactical_report.get('warmup') or {}).get('status')}`",
        ])
        if tactical_report.get("server_error"):
            lines.append(
                f"- Tactical startup error: `{tactical_report['server_error']}`; "
                f"interpreter `{tactical_report.get('server_interpreter')}`; "
                f"command `{json.dumps(tactical_report.get('server_command'))}`; "
                f"server log `{tactical_report.get('server_log')}`"
            )
    if agent_kind == "hybrid":
        hybrid = results["hybrid_metrics"]
        lines.extend([
            f"- Hybrid proposals received / accepted / rejected: `{hybrid['proposals_received']}` / `"
            f"{hybrid['proposals_accepted']}` / `{hybrid['proposals_rejected']}`",
            f"- CPU decisions influenced: `{hybrid['cpu_decisions_influenced']}`; background inference latency: `"
            f"{hybrid['background_inference_latency_s']['mean']}` mean / `"
            f"{hybrid['background_inference_latency_s']['p95']}` p95 seconds",
            f"- Missed decision boundaries: `{hybrid['missed_decision_boundaries']}`; inference errors: `"
            f"{len(hybrid['inference_errors'])}`",
            f"- Immediate model overrides accepted / rejected: `{hybrid['immediate_overrides']}` / `"
            f"{hybrid['immediate_rejections']}`",
            f"- Macros generated / accepted / completed / interrupted: {hybrid['macros_generated']} / "
            f"{hybrid['macros_accepted']} / {hybrid['macros_completed']} / "
            f"{hybrid['macros_interrupted']} (horizon completions {hybrid['macro_horizon_completions']}); "
            f"macro control time: {hybrid['macro_seconds']} s "
            f"({hybrid['macro_gameplay_fraction']:.1%})",
            f"- Macro duration mean/p95: {hybrid['macro_duration_s']['mean']} / "
            f"{hybrid['macro_duration_s']['p95']} s; CPU fallback decisions/frequency: "
            f"{hybrid['cpu_fallback_decisions']} / {hybrid['cpu_fallback_frequency']:.1%}",
            f"- Macro rejects / expirations / parse failures / execution failures: "
            f"{hybrid['macros_rejected']} / {hybrid['macros_expired']} / "
            f"{hybrid['macro_parse_failures']} / {hybrid['macro_execution_failures']}",
        ])
        if hybrid.get("structured_response_attempts"):
            parsed_responses = hybrid["structured_response_valid"] + hybrid["structured_response_invalid"]
            lines.extend([
                f"- Structured responses valid/parsed: {hybrid['structured_response_valid']}/"
                f"{parsed_responses} ({hybrid['structured_response_validity_rate']:.1%}); requests started / "
                f"completed / cancelled / timed out: {hybrid['inference_requests_started']} / "
                f"{hybrid['inference_requests_completed']} / {hybrid['inference_requests_cancelled']} / "
                f"{hybrid['inference_requests_timed_out']}; "
                f"persistent objective continuations: {hybrid['same_objective_continuations']}/"
                f"{hybrid['strategic_objective_updates']}",
                f"- Per-ID telemetry reconciled: `{hybrid['telemetry_reconciliation']['all_games_reconciled']}`",
                f"- V5 images/request mean/p95 (including current): "
                f"{hybrid['context_images_per_request']['mean']} / {hybrid['context_images_per_request']['p95']}; "
                f"selected context text chars mean/p95: {hybrid['context_text_chars_per_request']['mean']} / "
                f"{hybrid['context_text_chars_per_request']['p95']}; temporal image bytes mean/p95: "
                f"{hybrid['temporal_memory_bytes']['mean']} / {hybrid['temporal_memory_bytes']['p95']}",
                f"- Repeated visually unchanged action effects: "
                f"{hybrid['repeated_ineffective_action_effects']} of "
                f"{hybrid['action_effect_samples']} action-effect samples; "
                f"unchanged effects: {hybrid['unchanged_action_effects']}",
            ])
        if config.get("hybrid_config") in {"V7", "V7.1", "V8.0", "V8.1"}:
            request_dist = hybrid["strategic_event_to_request_s"]
            intervention_dist = hybrid["strategic_event_to_intervention_s"]
            lines.extend([
                f"- Strategic events / trigger counts: `{json.dumps(hybrid['strategic_event_counts'], sort_keys=True)}`; "
                f"reflection events: `{hybrid['reflection_event_count']}`",
                f"- Event-to-request mean/p95: `{request_dist['mean']}` / `{request_dist['p95']}` s; "
                f"event-to-intervention mean/p95: `{intervention_dist['mean']}` / `{intervention_dist['p95']}` s",
                f"- Strategy lifecycle events / assessments: `{len(hybrid['strategy_lifecycles'])}` / "
                f"`{json.dumps(hybrid['strategy_assessments'], sort_keys=True)}`; "
                f"coaching-driven CPU selection or duration changes: `{hybrid['coaching_influence_decisions']}`",
                f"- Context assembly mean/p95: `{hybrid['context_assembly_s']['mean']}` / "
                f"`{hybrid['context_assembly_s']['p95']}` s; estimated input tokens mean/p95: "
                f"`{hybrid['context_input_tokens']['mean']}` / `{hybrid['context_input_tokens']['p95']}`; "
                f"context utilization mean/p95: `{hybrid['context_utilization']['mean']}` / "
                f"`{hybrid['context_utilization']['p95']}`; compactions/overflow failures: "
                f"`{hybrid['context_compaction_count']}` / `{hybrid['context_overflow_failures']}`",
                f"- Coaching response normalizations: `{json.dumps(hybrid['coaching_response_normalizations'], sort_keys=True)}`",
            ])
        if config.get("hybrid_response_mode") in {"v7.1-coaching", "v8.0-coaching", "v8.1-coaching", "v8.1b-coaching", "v8.1c-coaching", "v8.1d-coaching", "v8.1f-coaching"}:
            contract = hybrid.get("macro_contract", {})
            lines.append(
                "- V7.1 macro contract validation / compilation / acceptance / execution: "
                f"{contract.get('macro_validation_successes', 0)}/{contract.get('macro_validation_attempts', 0)} / "
                f"{contract.get('macro_compilation_successes', 0)}/{contract.get('macro_compilation_attempts', 0)} / "
                f"{contract.get('macro_acceptance_successes', 0)}/{contract.get('macro_acceptance_attempts', 0)} / "
                f"{contract.get('macro_execution_successes', 0)}/{contract.get('macro_execution_attempts', 0)}; "
                f"failure reasons `{json.dumps(contract.get('failure_reasons', {}), sort_keys=True)}`"
            )
        if hybrid.get("model_response_events"):
            lines.append(
                f"- Native model actions proposed / accepted / rejected: "
                f"{hybrid['native_actions_proposed']} / {hybrid['native_actions_accepted']} / "
                f"{hybrid['native_actions_rejected']}; observed thinking responses: "
                f"{hybrid['native_thinking_observed']}; request options: "
                f"`{json.dumps(hybrid['thinking_request_options'], sort_keys=True)}`; "
                f"raw responses: `{hybrid['model_response_artifacts']}`"
            )
    if gpu_telemetry:
        lines.append(
            f"- GPU telemetry: {gpu_telemetry['sample_count']} samples; peak memory "
            f"{gpu_telemetry['memory_used_peak_mb']} / {gpu_telemetry['memory_total_mb']} MB; "
            f"mean/peak GPU utilization {gpu_telemetry['gpu_utilization_mean_pct']} / "
            f"{gpu_telemetry['gpu_utilization_peak_pct']}%; CSV `{gpu_telemetry['artifact']}`"
        )
    lines.extend([
        "", "| Run | Game | Status | Raw score | Normalized | Calls | Screenshot ms mean/p95 | Decision s mean/p95 | O2A s mean/p95 | Actions/s | Score reader |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ])
    for run in all_runs:
        for row in run["games"]:
            latency = (row.get("latency_s") or {}).get("inference_mean")
            metrics = row.get("latency_s") or {}
            actions_per_s = row.get("effective_actions_per_s")
            lines.append(
                f"| {run['run_id']} | {row['game_id']} | {row.get('status')} | {row.get('raw_score')} | "
                f"{row.get('normalized_score')} | {row.get('model_calls', 0)} | "
                f"{metrics.get('observation_mean')} / {metrics.get('observation_p95')} | "
                f"{metrics.get('decision_mean', latency)} / {metrics.get('decision_p95', metrics.get('inference_p95'))} | "
                f"{metrics.get('observation_to_action_mean')} / {metrics.get('observation_to_action_p95')} | "
                f"{actions_per_s} | {row.get('score_reader', '—')} |"
            )
    visual_rows = [(run["run_id"], row) for run in all_runs for row in run["games"]
                   if row.get("visual_processing")]
    if visual_rows:
        lines.extend(["", "## Real-time visual processing", "",
            "| Run | Game | Capture FPS mean | Frame age mean (s) | Preprocess mean (s) | Max queue | Dropped frames |",
            "|---|---|---:|---:|---:|---:|---:|"])
        for run_id, row in visual_rows:
            visual = row["visual_processing"]
            lines.append(f"| {run_id} | {row['game_id']} | {visual['capture_fps_mean']} | "
                f"{visual['frame_age_mean_s']} | {visual['preprocessing_mean_s']} | "
                f"{visual['max_queue_occupancy']} | {visual['dropped_frames']} |")
    (output / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if artifact_profile == "diagnostic":
        render_tree(output)
    else:
        # Count the complete run directory, including configuration, summaries,
        # telemetry and trace metrics, rather than only episode payloads.
        category_bytes = dict(results["artifact_storage"]["bytes_by_category"])
        episode_bytes = sum(category_bytes.values())
        run_metadata_bytes = 0
        for artifact in output.rglob("*"):
            if not artifact.is_file() or "episodes" in artifact.relative_to(output).parts:
                continue
            run_metadata_bytes += artifact.stat().st_size
        category_bytes["run_metadata"] = run_metadata_bytes
        storage = results["artifact_storage"]
        storage["bytes_by_category"] = category_bytes
        storage["total_bytes"] = episode_bytes + run_metadata_bytes
        storage["total_mib"] = round(storage["total_bytes"] / (1024 * 1024), 3)
        storage["target_met"] = storage["total_bytes"] < 200 * 1024 * 1024
        storage_line = (f"- Artifact storage ({artifact_profile}): `{storage['total_mib']}` MiB; "
                        f"categories `{json.dumps(category_bytes, sort_keys=True)}`; "
                        f"instrumentation enqueue `{storage['instrumentation_overhead_mean_ms_per_decision']}` "
                        "ms/decision")
        lines.extend([storage_line, ""])
        (output / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        # The report itself is part of run_metadata; refresh its byte count once
        # after writing the storage summary.
        run_metadata_bytes = sum(
            artifact.stat().st_size for artifact in output.rglob("*")
            if artifact.is_file() and "episodes" not in artifact.relative_to(output).parts
        )
        category_bytes["run_metadata"] = run_metadata_bytes
        storage["total_bytes"] = episode_bytes + run_metadata_bytes
        storage["total_mib"] = round(storage["total_bytes"] / (1024 * 1024), 3)
        storage["target_met"] = storage["total_bytes"] < 200 * 1024 * 1024
        (output / "results.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
            encoding="utf-8")
    if benchmark_version:
        native_inference_errors = any(
            (row.get("hybrid") or {}).get("inference_errors")
            for run in all_runs for row in run.get("games", [])
        ) if agent_kind == "hybrid" and getattr(args, "hybrid_response_mode", "") == "native-qwen" else False
        if results["status"] != "complete" or native_inference_errors:
            print(
                "Skipping consolidated benchmark-table update because the run is incomplete "
                "or native model inference recorded errors.",
                file=sys.stderr,
            )
        elif v4_ablation or v4_architecture_variant or selected_ids != OFFICIAL_GAME_ORDER:
            print("Skipping cumulative benchmark-table update for an experimental protocol.",
                  file=sys.stderr)
        elif protocol is not None:
            row_label = append_gga_run_result_row(
                results, benchmark_version, protocol=protocol)
            if row_label != benchmark_version:
                print(f"Benchmark version already recorded; appended this run as {row_label!r}.")
        else:
            print("Skipping cumulative benchmark table update because this duration is outside the 300s and 600s protocols.",
                  file=sys.stderr)
    if target_v4:
        print_v4_console_summary(all_runs, selected_ids)
        if step3_timing_report is not None:
            print(f"Step 3 operation timing report: {step3_timing_report}", flush=True)
    print(json.dumps({"status": results["status"], "output": str(output)}, indent=2))
    return 0 if results["status"] == "complete" else 2


async def run_dataset_cpu_smoke(args) -> int:
    """Run short visual-only CPU smoke checks on every validated DS-01 game."""
    import yaml

    from catalog.games import load_game

    manifest_path = PROJECT_ROOT / "datasets/browser_games_v1/manifest.yaml"
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    records = [row for row in manifest.get("games", []) if row.get("status") == "validated"]
    games_by_id = {row["candidate_id"]: row for row in records}
    requested = tuple(value.strip() for value in (args.games or ",".join(games_by_id)).split(",") if value.strip())
    unknown = set(requested) - games_by_id.keys()
    if unknown:
        raise SystemExit(f"Unknown validated DS-01 games: {', '.join(sorted(unknown))}")
    duration_s = float(args.duration_s or 15.0)
    run_id = _slug(args.run_id) if args.run_id else datetime.now(timezone.utc).strftime("v2-ds-smoke-%Y%m%dT%H%M%SZ")
    output = (args.output or PROJECT_ROOT / "data/experiments/V2" / run_id).resolve()
    if args.dry_run:
        print(json.dumps({"suite": "ds01-cpu-smoke", "games": requested,
                          "duration_s_per_game": duration_s, "seed": args.seed,
                          "agent": "cpu-explorer", "output": str(output)}, indent=2))
        return 0
    if output.exists() and any(output.iterdir()):
        raise SystemExit(f"Output directory already contains a run: {output}")
    output.mkdir(parents=True, exist_ok=True)
    results: dict[str, Any] = {
        "status": "running",
        "config": {"suite": "DS-01 validated game CPU smoke", "games": list(requested),
                   "duration_s_per_game": duration_s, "seed": args.seed,
                   "agent": "cpu-adaptive-explorer-v2", "headless": True,
                   "purpose": "integration smoke only; scores are not normalized"},
        "games": [],
    }
    (output / "config.json").write_text(json.dumps(results["config"], indent=2) + "\n", encoding="utf-8")
    for index, game_id in enumerate(requested):
        record = games_by_id[game_id]
        definition = load_game(game_id)
        game = SimpleNamespace(
            game_id=game_id, title=record.get("title", game_id),
            genre=record.get("genre", record.get("category", "")),
            description=definition.game_rules,
            controls=definition.player.context.control_notes,
            directory=PROJECT_ROOT / "games/benchmark" / game_id,
            width=definition.width, height=definition.height,
            direction="maximize", reference=1.0, floor=0.0,
        )
        seed = game_seed(int(args.seed), game_id)
        controller = AdaptiveExplorer(ExplorerConfig(seed=seed))
        try:
            result = await _run_game(game=game, harness=controller, seed=seed,
                                     duration_s=duration_s, output=output,
                                     run_id=run_id, game_index=index)
            result["smoke_pass"] = bool(
                result.get("status") == "unscored" and
                result.get("controller_decisions", 0) > 0 and
                result.get("effective_actions", 0) > 0 and
                result.get("artifacts", {}).get("video")
            )
        except Exception as exc:
            result = {"game_id": game_id, "title": game.title, "status": "error",
                      "smoke_pass": False, "error": f"{type(exc).__name__}: {exc}",
                      "traceback": traceback.format_exc()}
        finally:
            await controller.close()
        results["games"].append(result)
        results["status"] = "running"
        (output / "progress.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
        )
        print(f"[{index + 1}/{len(requested)}] {game_id}: {result.get('status')} "
              f"actions={result.get('effective_actions', 0)} smoke_pass={result.get('smoke_pass')}", flush=True)
    results["status"] = "complete" if all(row.get("smoke_pass") for row in results["games"]) else "partial"
    results = _json_compatible(results)
    (output / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    lines = ["# V2 DS-01 CPU Explorer Smoke Checks", "",
             f"- Status: `{results['status']}`", f"- Duration per game: `{duration_s:g}` s",
             f"- Seed: `{args.seed}`", "- Scores intentionally not aggregated for this smoke suite.", "",
             "| Game | Status | Decisions | Actions | Missed boundaries | Smoke |", "|---|---|---:|---:|---:|---|"]
    for row in results["games"]:
        lines.append(f"| {row.get('title')} | {row.get('status')} | {row.get('controller_decisions', 0)} | "
                     f"{row.get('effective_actions', 0)} | {row.get('missed_decision_boundaries', 'N/A')} | {row.get('smoke_pass')} |")
    (output / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "games": len(results["games"]), "output": str(output)}, indent=2))
    return 0 if results["status"] == "complete" else 2


__all__ = ["run_gga_benchmark", "run_dataset_cpu_smoke"]

_VERSION_EXECUTION_PROFILES["V3.3.100-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.99-GCA-Starter"],
    "starter_version": "V3.3.100",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.99-GCA-Starter"]["profile_description"] +
        "; V3.3.100 combines horizontally adjacent score indicator crops so PP-OCR can distinguish current score from neighboring high-score values",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.100"}

_VERSION_EXECUTION_PROFILES["V3.3.101-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.100-GCA-Starter"],
    "starter_version": "V3.3.101",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.100-GCA-Starter"]["profile_description"] +
        "; V3.3.101 records each PP-OCR lifecycle pass, region results, processing counts and selection disposition",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.101"}
_VERSION_EXECUTION_PROFILES["V3.3.102-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.101-GCA-Starter"],
    "starter_version": "V3.3.102",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.101-GCA-Starter"]["profile_description"] +
        "; V3.3.102 uses a single original PP-OCR pass and recognizes OCR-fused 'press to restart' lifecycle instructions",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.102"}
_VERSION_EXECUTION_PROFILES["V3.3.103-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.102-GCA-Starter"],
    "starter_version": "V3.3.103",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.102-GCA-Starter"]["profile_description"] +
        "; V3.3.103 uses PP-OCRv6 tiny at native screenshot resolution with original preprocessing",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.103"}
_VERSION_EXECUTION_PROFILES["V3.3.104-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.103-GCA-Starter"],
    "starter_version": "V3.3.104",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.103-GCA-Starter"]["profile_description"] +
        "; V3.3.104 restores the local OCR model-directory setup required to initialize PP-OCRv6 tiny",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.104"}
_VERSION_EXECUTION_PROFILES["V3.3.105-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.104-GCA-Starter"],
    "starter_version": "V3.3.105",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.104-GCA-Starter"]["profile_description"] +
        "; V3.3.105 asks strategic prompt V4 to track player identity across screenshots using position continuity and confirmed movement",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.105"}
_VERSION_EXECUTION_PROFILES["V3.3.106-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.105-GCA-Starter"],
    "starter_version": "V3.3.106",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.105-GCA-Starter"]["profile_description"] +
        "; V3.3.106 makes GetTextRegions return typed uncertainty for malformed OCR capability and region data",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.106"}
_VERSION_EXECUTION_PROFILES["V3.3.107-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.106-GCA-Starter"],
    "starter_version": "V3.3.107",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.106-GCA-Starter"]["profile_description"] +
        "; V3.3.107 requires PP-OCR readiness before gameplay, records its device and worker errors without debug capture, and fails gameplay on OCR worker or inference errors",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.107"}
_VERSION_EXECUTION_PROFILES["V3.3.108-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.107-GCA-Starter"],
    "starter_version": "V3.3.108",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.107-GCA-Starter"]["profile_description"] +
        "; V3.3.108 grounds V5 object roles in game rules and temporal or outcome evidence, uses neutral descriptions while identity is uncertain, and rechecks objectives after completed target routes",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.108"}
_VERSION_EXECUTION_PROFILES["V3.3.109-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.108-GCA-Starter"],
    "starter_version": "V3.3.109",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.108-GCA-Starter"]["profile_description"] +
        "; V3.3.109 requires strategic target hypotheses to remain unverified until supported, blocks uncertain-resource memory and routing, and marks completed routes ineffective when expected objectives do not change",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.109"}
_VERSION_EXECUTION_PROFILES["V3.3.110-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.109-GCA-Starter"],
    "starter_version": "V3.3.110",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.109-GCA-Starter"]["profile_description"] +
        "; V3.3.110 filters existing and new movement scripts that conflict with an explicit V5 gameplay-plan direction before they reach CPU selection",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.110"}
_VERSION_EXECUTION_PROFILES["V3.3.111-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.110-GCA-Starter"],
    "starter_version": "V3.3.111",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.110-GCA-Starter"]["profile_description"] +
        "; V3.3.111 makes resource-budget feasibility a prerequisite for optional targets and floor transitions in the V5 strategic plan",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.111"}
_VERSION_EXECUTION_PROFILES["V3.3.112-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.111-GCA-Starter"],
    "starter_version": "V3.3.112",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.111-GCA-Starter"]["profile_description"] +
        "; V3.3.112 parses and validates explicit compound V5 plan directions joined by and or then",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.112"}
_VERSION_EXECUTION_PROFILES["V3.3.113-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.112-GCA-Starter"],
    "starter_version": "V3.3.113",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.112-GCA-Starter"]["profile_description"] +
        "; V3.3.113 provides episode-memory category word budgets and atomic operation semantics in V5 prompts, and frames quoted memory as untrusted evidence",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.113"}
_VERSION_EXECUTION_PROFILES["V3.3.114-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.113-GCA-Starter"],
    "starter_version": "V3.3.114",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.113-GCA-Starter"]["profile_description"] +
        "; V3.3.114 preserves the V5 memory-budget section in hard-limit fallback and places untrusted-note rules in the system prompt",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.114"}
_VERSION_EXECUTION_PROFILES["V3.3.115-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.114-GCA-Starter"],
    "starter_version": "V3.3.115",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.114-GCA-Starter"]["profile_description"] +
        "; V3.3.115 atomically compacts or omits touched episode-memory entries newest-touch-first when model updates exceed category word budgets",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.115"}
_VERSION_EXECUTION_PROFILES["V3.3.116-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.115-GCA-Starter"],
    "starter_version": "V3.3.116",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.115-GCA-Starter"]["profile_description"] +
        "; V3.3.116 keeps complete memory sentences during overflow compaction and omits a touched sentence that cannot fit whole",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.116"}
_VERSION_EXECUTION_PROFILES["V3.3.117-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.116-GCA-Starter"],
    "starter_version": "V3.3.117",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.116-GCA-Starter"]["profile_description"] +
        "; V3.3.117 withholds gameplay script proposals when the required V5 plan is invalid",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.117"}
_VERSION_EXECUTION_PROFILES["V3.3.118-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.117-GCA-Starter"],
    "starter_version": "V3.3.118",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.117-GCA-Starter"]["profile_description"] +
        "; V3.3.118 repairs a single OCR 日 glyph to zero only after a named resource label and colon",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.118"}
_VERSION_EXECUTION_PROFILES["V3.3.119-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.118-GCA-Starter"],
    "starter_version": "V3.3.119",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.118-GCA-Starter"]["profile_description"] +
        "; V3.3.119 targets V5 gameplay plans at 35 words to reduce over-limit action withholding",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.119"}
_VERSION_EXECUTION_PROFILES["V3.3.120-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.119-GCA-Starter"],
    "starter_version": "V3.3.120",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.119-GCA-Starter"]["profile_description"] +
        "; V3.3.120 preserves a full-screen numeric resource value when a higher-confidence targeted crop omits the number",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.120"}
_VERSION_EXECUTION_PROFILES["V3.3.121-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.120-GCA-Starter"],
    "starter_version": "V3.3.121",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.120-GCA-Starter"]["profile_description"] +
        "; V3.3.121 widens targeted resource OCR crops to preserve trailing numeric text",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.121"}
_VERSION_EXECUTION_PROFILES["V3.3.122-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.121-GCA-Starter"],
    "starter_version": "V3.3.122",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.121-GCA-Starter"]["profile_description"] +
        "; V3.3.122 aligns V5 script recommendations with proposed new actions and idle intent",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.3.121"}
_VERSION_EXECUTION_PROFILES["V3.3.123-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.122-GCA-Starter"],
    "starter_version": "V3.3.123",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.122-GCA-Starter"]["profile_description"] +
        "; V3.3.123 isolates auxiliary validation, prioritizes new scripts, "
        "grounds object identity and resolves overlapping failure evidence",
}
_VERSION_EXECUTION_PROFILES["V3.3.124-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.123-GCA-Starter"],
    "starter_version": "V3.3.124",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.123-GCA-Starter"]["profile_description"] +
        "; V3.3.124 ignores and records unrecognized strategic-response metadata "
        "without discarding valid script actions or memory updates; trace diagnostics "
        "cap ignored field names at 20 entries of 128 characters each",
}
_VERSION_EXECUTION_PROFILES["V3.4.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.3.124-GCA-Starter"],
    "starter_version": "V3.4.0",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.3.124-GCA-Starter"]["profile_description"] +
        "; V3.4.0 adds selectable V6 simplified strategic prompts and a five-field "
        "response schema with findings-based episode knowledge",
}
_VERSION_EXECUTION_PROFILES["V3.4.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.0-GCA-Starter"],
    "starter_version": "V3.4.1",
    "profile_description": _VERSION_EXECUTION_PROFILES[
        "V3.4.0-GCA-Starter"]["profile_description"] +
        "; V3.4.1 corrects V6 prompt compaction and time windows, always attaches " +
        "the request screenshot, stages response spatial evidence, supersedes stale " +
        "recommendations for free-form plans, bounds objective indicators, validates " +
        "scripts independently, distinguishes score labels, cleans discarded OCR " +
        "tracking, schedules successor requests after committed response application, " +
        "and accounts for strategic script provenance independently of CPU selection",
}
_VERSION_EXECUTION_PROFILES["V3.4.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.1-GCA-Starter"],
    "starter_version": "V3.4.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.1-GCA-Starter"]["profile_description"] +
        "; V3.4.2 uses the PP-OCRv6 tiny detector and recognizer from offline model inputs"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.2-GCA-Starter"],
    "starter_version": "V3.4.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.2-GCA-Starter"]["profile_description"] +
        "; V3.4.3 corrects V6 spatial applicability, response staging, scheduler reset, "
        "indicator provenance, memory compaction and validation, score ranking, OCR "
        "queue terminal accounting, and physical strategic execution metrics"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.3-GCA-Starter"],
    "starter_version": "V3.4.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.3-GCA-Starter"]["profile_description"] +
        "; V3.4.4 corrects persistent spatial target freshness, staged objective-indicator "
        "fallback, targeted score provenance, recovery assistance eligibility, scheduler "
        "cadence anchoring, complete-record prompt compaction and verified invocation metrics"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.4-GCA-Starter"],
    "starter_version": "V3.4.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.4-GCA-Starter"]["profile_description"] +
        "; V3.4.5 validates all score candidates and combined indicator definitions, "
        "preserves synthetic OCR provenance, reconciles score feedback and execution "
        "rewards, separates recommendation provenance, validates complete spatial "
        "scripts against target-specific current memory, preserves recovery outcomes, "
        "retains equivalent-objective recommendations, classifies invocation states "
        "and keeps priority order through prompt compaction and trace evidence"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.5-GCA-Starter"],
    "starter_version": "V3.4.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.5-GCA-Starter"]["profile_description"] +
        "; V3.4.6 corrects V6 target evidence renewal and expiry, complete OCR numeric "
        "normalization, repeated score-baseline correction, unresolved recovery completion, "
        "objective equivalence, score/resource prompt compaction and authoritative invocation "
        "classification"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.6-GCA-Starter"],
    "starter_version": "V3.4.7",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.6-GCA-Starter"]["profile_description"] +
        "; V3.4.7 applies configured GameScaling reasoning and history length in the standalone policy"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.7-GCA-Starter"],
    "starter_version": "V3.4.8",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.7-GCA-Starter"]["profile_description"] +
        "; V3.4.8 fixes target-scoped spatial evidence, recovery continuity and score "
        "validation, preserves per-target observation provenance and renews selected "
        "script applicability through execution"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.8-GCA-Starter"],
    "starter_version": "V3.4.9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.8-GCA-Starter"]["profile_description"] +
        "; V3.4.9 preserves each structured V6 spatial target, validates complete OCR "
        "numbers, maintains recovery progression and initialization, aligns strategic "
        "scheduling with CPU eligibility, confirms score anomalies chronologically, "
        "separates lifecycle execution accounting and supersedes stale target evidence"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.9-GCA-Starter"],
    "starter_version": "V3.4.10",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.9-GCA-Starter"]["profile_description"] +
        "; V3.4.10 preserves gameplay input yield when a completed start action "
        "changes the screen but OCR cannot classify it, while keeping lifecycle "
        "state unconfirmed and monitoring for explicit recovery evidence"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.10-GCA-Starter"],
    "starter_version": "V3.4.11",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.10-GCA-Starter"]["profile_description"] +
        "; V3.4.11 schedules ordinary strategic gameplay requests whenever CPU "
        "gameplay is eligible, while retaining recovery requests during lifecycle "
        "input ownership"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.11-GCA-Starter"],
    "starter_version": "V3.4.12",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.11-GCA-Starter"]["profile_description"] +
        "; V3.4.12 admits gameplay OCR evidence from the source-time boundary after a "
        "completed lifecycle action yields input, and closes that gate on recovery ownership"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.12-GCA-Starter"],
    "starter_version": "V3.4.13",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.12-GCA-Starter"]["profile_description"] +
        "; V3.4.13 recognizes lifecycle phrases when OCR inserts one short noise token between phrase words"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.13-GCA-Starter"],
    "starter_version": "V3.4.14",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.13-GCA-Starter"]["profile_description"] +
        "; V3.4.14 restricts targeted resource OCR to its named indicator when a wide crop also contains neighboring labels"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.15-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.14-GCA-Starter"],
    "starter_version": "V3.4.15",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.14-GCA-Starter"]["profile_description"] +
        "; V3.4.15 attributes OCR failure feedback only to verified actions completed within the latest 0.5 seconds before its source observation"
    ),
}
_VERSION_EXECUTION_PROFILES["V3.4.16-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.15-GCA-Starter"],
    "starter_version": "V3.4.16",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.15-GCA-Starter"]["profile_description"] +
        "; V3.4.16 preserves recovery candidate progression and gameplay handoff, "
        "admits verified post-handoff executions into learning attribution, isolates "
        "targeted OCR resources, validates complete numeric measurements and reports "
        "lifecycle and gameplay execution provenance separately")}
_VERSION_EXECUTION_PROFILES["V3.4.17-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.16-GCA-Starter"],
    "starter_version": "V3.4.17",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.16-GCA-Starter"]["profile_description"] +
        "; V3.4.17 records exact request start and response arrival monotonic timestamps "
        "for both strategic gameplay and lifecycle recovery inference calls")}
_VERSION_EXECUTION_PROFILES["V3.4.18-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.17-GCA-Starter"],
    "starter_version": "V3.4.18",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.17-GCA-Starter"]["profile_description"] +
        "; V3.4.18 corrects 15 confirmed V6 harness defects across memory, OCR, "
        "request prompts, lifecycle control, execution attribution and applicability")}
_VERSION_EXECUTION_PROFILES["V3.5.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.4.18-GCA-Starter"],
    "starter_version": "V3.5.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.4.18-GCA-Starter"]["profile_description"] +
        "; V3.5.0 adds standalone per-game screen and inference history HTML, "
        "ABTI download ZIPs, and a stable latest-run HTTP page behind --html")}
_VERSION_EXECUTION_PROFILES["V3.5.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.0-GCA-Starter"],
    "starter_version": "V3.5.1",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.0-GCA-Starter"]["profile_description"] +
        "; V3.5.1 compacts strategic screenshot references and omits empty prompt "
        "sections and repetitive CPU execution summaries while retaining progress and feedback")}
_VERSION_EXECUTION_PROFILES["V3.5.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.1-GCA-Starter"],
    "starter_version": "V3.5.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.1-GCA-Starter"]["profile_description"] +
        "; V3.5.2 removes zero-delta objective noise and internal episode-memory IDs "
        "from V6 prompts, and omits indicator-budget placeholders")}
_VERSION_EXECUTION_PROFILES["V3.5.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.2-GCA-Starter"],
    "starter_version": "V3.5.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.2-GCA-Starter"]["profile_description"] +
        "; V3.5.3 adds --llm-delay as an alias for --wait-llm-call to configure "
        "initial strategic request delay independently from --llm-freq")}
_VERSION_EXECUTION_PROFILES["V3.5.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.3-GCA-Starter"],
    "starter_version": "V3.5.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.3-GCA-Starter"]["profile_description"] +
        "; V3.5.4 ranks lifecycle recovery actions by matched instructions, OCR button "
        "grounding, prior success and engine-declared controls")}
_VERSION_EXECUTION_PROFILES["V3.5.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.4-GCA-Starter"],
    "starter_version": "V3.5.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.4-GCA-Starter"]["profile_description"] +
        "; V3.5.5 learns bounded score and objective rewards once per verified "
        "invocation, separates visual exploration, and correlates delayed OCR "
        "against source-time execution snapshots")}
_VERSION_EXECUTION_PROFILES["V3.5.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.5-GCA-Starter"],
    "starter_version": "V3.5.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.5-GCA-Starter"]["profile_description"] +
        "; V3.5.6 preserves the configured initial LLM wait across the first "
        "lifecycle screen instead of restarting the recurring interval")}
_VERSION_EXECUTION_PROFILES["V3.5.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.6-GCA-Starter"],
    "starter_version": "V3.5.7",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.6-GCA-Starter"]["profile_description"] +
        "; V3.5.7 retains lifecycle-transition screenshots in the shared buffer "
        "and waits for the configured initial image batch before its first LLM call")}
_VERSION_EXECUTION_PROFILES["V3.5.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.7-GCA-Starter"],
    "starter_version": "V3.5.8",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.7-GCA-Starter"]["profile_description"] +
        "; V3.5.8 retains verified successful start and restart scripts with their "
        "lifecycle screen references and reuses a matching script before fallback "
        "candidates, after checking current controls and visible mouse targets")}
_VERSION_EXECUTION_PROFILES["V3.5.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.8-GCA-Starter"],
    "starter_version": "V3.5.9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.8-GCA-Starter"]["profile_description"] +
        "; V3.5.9 keeps each indicator's source-time execution snapshot attached "
        "to its OCR row so later measurements cannot shadow attribution evidence")}
_VERSION_EXECUTION_PROFILES["V3.5.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.9-GCA-Starter"],
    "starter_version": "V3.5.10",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.9-GCA-Starter"]["profile_description"] +
        "; V3.5.10 keeps per-game HTML ZIP downloads in the experiment's html "
        "directory instead of publishing them to ABTI")}
_VERSION_EXECUTION_PROFILES["V3.5.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.10-GCA-Starter"],
    "starter_version": "V3.5.11",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.10-GCA-Starter"]["profile_description"] +
        "; V3.5.11 obtains V6 score, resource and visible failure measurements "
        "from the strategic LLM and disables PP-OCR gameplay measurement consumers "
        "while retaining instruction and lifecycle recognition")}
_VERSION_EXECUTION_PROFILES["V3.5.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.11-GCA-Starter"],
    "starter_version": "V3.5.12",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.11-GCA-Starter"]["profile_description"] +
        "; V3.5.12 validates and retains strategic score, resource and failure "
        "measurements through response application and reporting")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.5.12"}
_VERSION_EXECUTION_PROFILES["V3.6.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.5.12-GCA-Starter"],
    "starter_version": "V3.6.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.5.12-GCA-Starter"]["profile_description"] +
        "; V3.6.0 retains episode-scoped strategic text context, replaces prior "
        "screens with current images, and compacts spatial memory by identity, "
        "player state, objective relevance and age")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.6.0"}
_VERSION_EXECUTION_PROFILES["V3.6.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.6.0-GCA-Starter"],
    "starter_version": "V3.6.1",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.6.0-GCA-Starter"]["profile_description"] +
        "; V3.6.1 defines indicator direction as desirable value change, so "
        "beneficial remaining resources use increase and depletion is negative "
        "while replenishment is positive")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.6.1"}
_VERSION_EXECUTION_PROFILES["V3.6.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.6.1-GCA-Starter"],
    "starter_version": "V3.6.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.6.1-GCA-Starter"]["profile_description"] +
        "; V3.6.2 pins the stable system and episode prefix in Strata Chat Completions, "
        "replays text-only conversation history with current screenshots, and records "
        "server-reported cached prompt tokens")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.6.2"}
_VERSION_EXECUTION_PROFILES["V3.7.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.6.2-GCA-Starter"],
    "starter_version": "V3.7.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.6.2-GCA-Starter"]["profile_description"] +
        "; V3.7.0 adds an episode-bound structured strategic plan and lets its "
        "validated capability preferences inform autonomous CPU selection while "
        "preserving current-state applicability, adaptive exploration and reward learning")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.0"}
_VERSION_EXECUTION_PROFILES["V3.7.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.0-GCA-Starter"],
    "starter_version": "V3.7.1",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.0-GCA-Starter"]["profile_description"] +
        "; V3.7.1 separates strategic script registration from selection so only "
        "the latest accepted recommendation queue can execute; preserves complete "
        "action history until submission, applies accepted score and indicator "
        "measurements immediately, maintains valid findings, and refreshes grounded "
        "spatial targets from current-frame visual templates")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.1"}
_VERSION_EXECUTION_PROFILES["V3.7.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.1-GCA-Starter"],
    "starter_version": "V3.7.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.1-GCA-Starter"]["profile_description"] +
        "; V3.7.2 uses the compact V7 gameplay_plan contract, supplies objective "
        "and strategy text to the existing CPU selector, adds bounded plan-relevance "
        "to UCB alongside recommendation preference and learned effectiveness, and "
        "summarizes measured progress and stagnation in the next strategic request")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.2"}
_VERSION_EXECUTION_PROFILES["V3.7.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.2-GCA-Starter"],
    "starter_version": "V3.7.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.2-GCA-Starter"]["profile_description"] +
        "; V3.7.3 clears the accepted V7 gameplay plan when lifecycle recovery "
        "reacquires input ownership or a game-time epoch reset invalidates its context")}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.3"}
_VERSION_EXECUTION_PROFILES["V3.7.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.3-GCA-Starter"],
    "starter_version": "V3.7.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.3-GCA-Starter"]["profile_description"] +
        "; V3.7.4 replaces text-based script relevance with structured capability, "
        "target-type and risk matching while retaining UCB reward and exploration; "
        "preserves optional script descriptions for script-only objective relevance "
        "and scopes one recommendation opportunity to each accepted response generation"),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.4"}
_VERSION_EXECUTION_PROFILES["V3.7.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.4-GCA-Starter"],
    "starter_version": "V3.7.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.4-GCA-Starter"]["profile_description"] +
        "; V3.7.5 applies risk compatibility only for explicit strategic risk "
        "preferences and enriches existing CPU scripts with missing descriptions "
        "and capability metadata without replacing executable steps"),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.5"}
_VERSION_EXECUTION_PROFILES["V3.7.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.5-GCA-Starter"],
    "starter_version": "V3.7.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.5-GCA-Starter"]["profile_description"] +
        "; V3.7.6 validates the strategic response application integration path "
        "through atomic script registration, CPU context publication and selection"),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.7.6"}
_VERSION_EXECUTION_PROFILES["V3.8.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.7.6-GCA-Starter"],
    "starter_version": "V3.8.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V3.7.6-GCA-Starter"]["profile_description"] +
        "; V3.8.0 replaces V7 script recommendations with visual target contracts and "
        "CPU-owned one-step target navigation with movement-settle synchronization"),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V3.8.0"}

_VERSION_EXECUTION_PROFILES["V4.0.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V3.8.0-GCA-Starter"],
    "starter_version": "V4.0.0",
    "starter_architecture": "target_v4",
    "starter_reasoning_effort": "off",
    "starter_gamescaling_max_tokens": 4096,
    "starter_gamescaling_timeout_s": 120,
    "profile_description": "Independent CPU target-oriented gameplay with Strategic Prompt V8",
}
_VERSION_EXECUTION_PROFILES["V4.0.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.0-GCA-Starter"],
    "starter_version": "V4.0.1",
    "profile_description": "V4 native CPU actions, Tesseract lifecycle recognition, and asynchronous Strategic Prompt V8",
}
_VERSION_EXECUTION_PROFILES["V4.0.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.1-GCA-Starter"],
    "starter_version": "V4.0.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.1-GCA-Starter"]["profile_description"] +
        "; V4.0.2 defaults the benchmark CLI to the GGA practice suite and GCA Starter agent, "
        "prints concise per-game starts, scores, average and debug HTML ZIP locations, and fixes "
        "V8 response application, strategic screenshot limits, action synchronization and "
        "lifecycle context invalidation"),
}
_VERSION_EXECUTION_PROFILES["V4.0.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.2-GCA-Starter"],
    "starter_version": "V4.0.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.2-GCA-Starter"]["profile_description"] +
        "; V4.0.3 displays V4 strategic model calls in debug HTML and records V8 prompts, "
        "attached screenshots and responses; resolves the 4,096-token output default and "
        "keeps V8 prompt/screenshot preparation asynchronous within V3.x input-budget and "
        "screenshot-sampling behavior"),
}
_VERSION_EXECUTION_PROFILES["V4.0.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.3-GCA-Starter"],
    "starter_version": "V4.0.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.3-GCA-Starter"]["profile_description"] +
        "; V4.0.4 adds prioritized behavioural targets, descriptor-primary player tracking, "
        "persistent priority-aware target selection and direction-validated movement learning"),
}
_VERSION_EXECUTION_PROFILES["V4.0.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.4-GCA-Starter"],
    "starter_version": "V4.0.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.4-GCA-Starter"]["profile_description"] +
        "; V4.0.5 includes model response P50 and P95 in the saved benchmark sysout"),
}
_VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.5-GCA-Starter"],
    "starter_version": "V4.0.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.5-GCA-Starter"]["profile_description"] +
        "; V4.0.6 restricts active CPU selection to accepted V8 controls and removes "
        "simultaneous cardinal movement candidates for discrete controls"),
}
_VERSION_EXECUTION_PROFILES["V4.0.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"],
    "starter_version": "V4.0.7",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"]["profile_description"] +
        "; V4.0.7 keeps lifecycle-only keys out of initial CPU exploration and applies "
        "declared discrete movement semantics before strategic inference completes"),
}
_VERSION_EXECUTION_PROFILES["V4.0.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"],
    "starter_version": "V4.0.8",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"]["profile_description"] +
        "; V4.0.8 builds pre-strategy CPU actions only from explicitly described "
        "non-lifecycle controls and applies discrete-step timing from public notes"),
}
_VERSION_EXECUTION_PROFILES["V4.0.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"],
    "starter_version": "V4.0.9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.6-GCA-Starter"]["profile_description"] +
        "; V4.0.9 reapplies safe pre-strategy controls at every CPU selection and "
        "traces the effective candidate set"),
}
_VERSION_EXECUTION_PROFILES["V4.0.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.9-GCA-Starter"],
    "starter_version": "V4.0.10",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.9-GCA-Starter"]["profile_description"] +
        "; V4.0.10 retains confirmed blocked movement edges for twenty seconds "
        "and traces the attempted direction and approximate origin"),
}
_VERSION_EXECUTION_PROFILES["V4.0.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.10-GCA-Starter"],
    "starter_version": "V4.0.11",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.10-GCA-Starter"]["profile_description"] +
        "; V4.0.11 uses target-relative net movement progress, stable actionable target "
        "identity, guidance-linked target feedback, interval-bound objective evidence, "
        "and refreshed resource-aware V8 priorities and findings"),
}
_VERSION_EXECUTION_PROFILES["V4.0.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.11-GCA-Starter"],
    "starter_version": "V4.0.12",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.11-GCA-Starter"]["profile_description"] +
        "; V4.0.12 detects fragmented pixel-art targets by colour with shape/size "
        "confidence modifiers, preserves target eligibility through brief misses, "
        "requires paired visual and measurement evidence for collection, and resets "
        "episode-local navigation state on lifecycle recovery"),
}
_VERSION_EXECUTION_PROFILES["V4.1.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.0.12-GCA-Starter"],
    "starter_version": "V4.1.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.0.12-GCA-Starter"]["profile_description"] +
        "; V4.1.0 adds adaptive navigation over validated directed transitions, "
        "NetworkX A* routes and frontier exploration, with route recommendations "
        "scored alongside existing UCB and reactive behaviour"),
}
_VERSION_EXECUTION_PROFILES["V4.2.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.1.0-GCA-Starter"],
    "starter_version": "V4.2.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.1.0-GCA-Starter"]["profile_description"] +
        "; V4.2.0 adds globally assigned visual tracks with elapsed-time Kalman "
        "prediction, uncertainty-aware target scoring, revisit-weighted routes and "
        "cycle-triggered navigation recovery"),
}
_VERSION_EXECUTION_PROFILES["V4.2.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.0-GCA-Starter"],
    "starter_version": "V4.2.1",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.0-GCA-Starter"]["profile_description"] +
        "; V4.2.1 keeps graph indexes coherent across adaptive cell changes, "
        "separates immediate from cumulative progress, recovers through frontiers "
        "when A* cannot leave the current cell, maximizes eligible global track "
        "associations, uses strategic resource mappings, preserves tracker identity "
        "state, bounds predicted mouse targets, corrects Kalman updates, shares "
        "navigation work, and classifies target motion by velocity"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.2.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.1-GCA-Starter"],
    "starter_version": "V4.2.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.1-GCA-Starter"]["profile_description"] +
        "; V4.2.2 counts confirmed blocked movement and repeated close-target "
        "stagnation toward recovery, retains failure state for unrelated measurements, "
        "requires tracker identity continuity for state reassociation, predicts from "
        "filtered Kalman positions while preserving measured localization, and "
        "preserves aggregated graph visit history across resolution rebuilds"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.2.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.2-GCA-Starter"],
    "starter_version": "V4.2.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.2-GCA-Starter"]["profile_description"] +
        "; V4.2.3 treats shape and size as confidence cues for animated visual tracks, "
        "retains identities through bounded temporal gaps, follows available recovery "
        "routes in executed actions, reprioritizes critical resources from measurements, "
        "and feeds navigation and target-specific failures into strategic feedback"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.3"}

_VERSION_EXECUTION_PROFILES["V4.2.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.3-GCA-Starter"],
    "starter_version": "V4.2.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.3-GCA-Starter"]["profile_description"] +
        "; V4.2.4 requires critical resource priorities and activation thresholds "
        "to agree with the strategic plan and latest measured resource level"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.4"}

_VERSION_EXECUTION_PROFILES["V4.2.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.4-GCA-Starter"],
    "starter_version": "V4.2.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.4-GCA-Starter"]["profile_description"] +
        "; V4.2.5 attributes target-specific resource collection against learned "
        "per-action resource use when movement costs mask a positive pickup"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.5"}

_VERSION_EXECUTION_PROFILES["V4.2.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.5-GCA-Starter"],
    "starter_version": "V4.2.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.5-GCA-Starter"]["profile_description"] +
        "; V4.2.6 preserves learned per-action resource use across lifecycle "
        "recovery while clearing current measurements and target feedback"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.6"}

_VERSION_EXECUTION_PROFILES["V4.2.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.6-GCA-Starter"],
    "starter_version": "V4.2.7",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.6-GCA-Starter"]["profile_description"] +
        "; V4.2.7 reselects among visible same-descriptor targets after repeated "
        "failures while retaining the only available recovery target"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.7"}

_VERSION_EXECUTION_PROFILES["V4.2.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.7-GCA-Starter"],
    "starter_version": "V4.2.8",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.7-GCA-Starter"]["profile_description"] +
        "; V4.2.8 keeps the existing two-failure navigation recovery threshold "
        "while requiring six failures before excluding a still-actionable target"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.8"}

_VERSION_EXECUTION_PROFILES["V4.2.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.8-GCA-Starter"],
    "starter_version": "V4.2.9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.8-GCA-Starter"]["profile_description"] +
        "; V4.2.9 records target-specific resource-use estimates and feedback "
        "outcomes with each strategic measurement event"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.9"}

_VERSION_EXECUTION_PROFILES["V4.2.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.9-GCA-Starter"],
    "starter_version": "V4.2.10",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.9-GCA-Starter"]["profile_description"] +
        "; V4.2.10 preserves previously discovered objective indicator semantics "
        "when a strategic response temporarily returns no indicator detections"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.10"}
_VERSION_EXECUTION_PROFILES["V4.2.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.10-GCA-Starter"],
    "starter_version": "V4.2.11",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.10-GCA-Starter"]["profile_description"] +
        "; V4.2.11 aligns navigation with avoid objectives, confirms fixed-camera movement "
        "from environmental motion, attributes resource changes by indicator interval, "
        "and synchronizes target state with detector lifetime"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.2.11"}

_VERSION_EXECUTION_PROFILES["V4.3.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.2.11-GCA-Starter"],
    "starter_version": "V4.3.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.2.11-GCA-Starter"]["profile_description"] +
        "; V4.3.0 adds multi-object spatial action costs, learned movement dynamics, "
        "verified interaction outcomes, conditional behaviour stages and persistent "
        "semantic learning"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.3.0"}

_VERSION_EXECUTION_PROFILES["V4.4.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.3.0-GCA-Starter"],
    "starter_version": "V4.4.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.3.0-GCA-Starter"]["profile_description"] +
        "; V4.4.0 adds screenshot-scoped visual candidate grounding, semantic object "
        "roles, annotated strategic screenshots and learned CPU appearance templates"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.4.0"}

_VERSION_EXECUTION_PROFILES["V4.5.0-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.4.0-GCA-Starter"],
    "starter_version": "V4.5.0",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.4.0-GCA-Starter"]["profile_description"] +
        "; V4.5.0 activates the compact V9 strategic prompt, accepts uncertain player "
        "localization without discarding valid guidance, supports named native gameplay "
        "actions, and submits the first request immediately during active gameplay"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.0"}

_VERSION_EXECUTION_PROFILES["V4.5.1-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.0-GCA-Starter"],
    "starter_version": "V4.5.1",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.0-GCA-Starter"]["profile_description"] +
        "; V4.5.1 binds MOKA grounding to the current screenshot, compacts candidates "
        "within the prompt budget, isolates memory updates, correlates action outcomes, "
        "and resets transient gameplay state safely"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.1"}

_VERSION_EXECUTION_PROFILES["V4.5.2-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.1-GCA-Starter"],
    "starter_version": "V4.5.2",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.1-GCA-Starter"]["profile_description"] +
        "; V4.5.2 associates budget-fitted candidates with requests, publishes lifecycle "
        "snapshots, correlates actions only with evaluated targets, waits for conditional "
        "objective verification, binds lesson provenance to content, and preserves "
        "execution feedback and explicit guidance during prompt reconciliation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.2"}

_VERSION_EXECUTION_PROFILES["V4.5.3-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.2-GCA-Starter"],
    "starter_version": "V4.5.3",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.2-GCA-Starter"]["profile_description"] +
        "; V4.5.3 honors the configured first-request delay and prompt variant, "
        "requires confirmed gameplay handoff, releases obsolete request reservations, "
        "and shows raw responses separately from rejection errors"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.3"}

_VERSION_EXECUTION_PROFILES["V4.5.4-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.3-GCA-Starter"],
    "starter_version": "V4.5.4",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.3-GCA-Starter"]["profile_description"] +
        "; V4.5.4 enables Strata prefix caching for V9 using a stable system and "
        "episode bootstrap prefix with a three-message 3,000-token budget"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.4"}

_VERSION_EXECUTION_PROFILES["V4.5.5-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.4-GCA-Starter"],
    "starter_version": "V4.5.5",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.4-GCA-Starter"]["profile_description"] +
        "; V4.5.5 corrects conditional stage success and verification timing, "
        "preserves action outcome classifications, and uses the selected prompt "
        "for persistent lesson consolidation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.5"}

_VERSION_EXECUTION_PROFILES["V4.5.6-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.5-GCA-Starter"],
    "starter_version": "V4.5.6",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.5-GCA-Starter"]["profile_description"] +
        "; V4.5.6 preserves the per-episode initial strategic wait across "
        "lifecycle and gameplay context resets while clearing stale request data"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.6"}

_VERSION_EXECUTION_PROFILES["V4.5.7-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.6-GCA-Starter"],
    "starter_version": "V4.5.7",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.6-GCA-Starter"]["profile_description"] +
        "; V4.5.7 fixes lifecycle handoff, action and reward attribution, "
        "conditional stage reliability, strategic single-flight scheduling, "
        "prompt fitting, memory batching, and screenshot evidence persistence"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.7"}

_VERSION_EXECUTION_PROFILES["V4.5.8-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.7-GCA-Starter"],
    "starter_version": "V4.5.8",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.7-GCA-Starter"]["profile_description"] +
        "; V4.5.8 preserves active native program identity across no-op decisions "
        "so completed lifecycle inputs can release gameplay and strategic scheduling"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.8"}

_VERSION_EXECUTION_PROFILES["V4.5.9-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.8-GCA-Starter"],
    "starter_version": "V4.5.9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.8-GCA-Starter"]["profile_description"] +
        "; V4.5.9 resolves prepared prompt image references in request-history HTML"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.9"}

_VERSION_EXECUTION_PROFILES["V4.5.10-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.9-GCA-Starter"],
    "starter_version": "V4.5.10",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.9-GCA-Starter"]["profile_description"] +
        "; V4.5.10 cancels stale strategic requests, scopes stage evidence, and "
        "records inference dispatch and completion details"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.10"}

_VERSION_EXECUTION_PROFILES["V4.5.11-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.10-GCA-Starter"],
    "starter_version": "V4.5.11",
    "strategic_prompt_variant": "v9",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.10-GCA-Starter"]["profile_description"] +
        "; V4.5.11 registers the V9 strategic prompt contract used by the active "
        "V4 runtime"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.11"}

_VERSION_EXECUTION_PROFILES["V4.5.12-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.11-GCA-Starter"],
    "starter_version": "V4.5.12",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.11-GCA-Starter"]["profile_description"] +
        "; V4.5.12 records debug-only V4 decision stage timings"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.12"}

_VERSION_EXECUTION_PROFILES["V4.5.13-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.12-GCA-Starter"],
    "starter_version": "V4.5.13",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.12-GCA-Starter"]["profile_description"] +
        "; V4.5.13 records per-observation descriptor detector timing"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.13"}

_VERSION_EXECUTION_PROFILES["V4.5.14-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.13-GCA-Starter"],
    "starter_version": "V4.5.14",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.13-GCA-Starter"]["profile_description"] +
        "; V4.5.14 moves lifecycle OCR processing off the decision loop and hardens cleanup"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.14"}

_VERSION_EXECUTION_PROFILES["V4.5.15-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.14-GCA-Starter"],
    "starter_version": "V4.5.15",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.14-GCA-Starter"]["profile_description"] +
        "; V4.5.15 enforces elapsed decision deadlines and records lifecycle attribution"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.15"}

_VERSION_EXECUTION_PROFILES["V4.5.16-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.15-GCA-Starter"],
    "starter_version": "V4.5.16",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.15-GCA-Starter"]["profile_description"] +
        "; V4.5.16 aligns strategic screenshots, response ordering, and lifecycle reward attribution"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.16"}

_VERSION_EXECUTION_PROFILES["V4.5.17-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.16-GCA-Starter"],
    "starter_version": "V4.5.17",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.16-GCA-Starter"]["profile_description"] +
        "; V4.5.17 preserves terminal gameplay evidence and traces strategic preparation and action scores"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.17"}

_VERSION_EXECUTION_PROFILES["V4.5.18-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.17-GCA-Starter"],
    "starter_version": "V4.5.18",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.17-GCA-Starter"]["profile_description"] +
        "; V4.5.18 validates all V9 response fields, measurements, identifiers, effects, failures, and collection limits"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.18"}

_VERSION_EXECUTION_PROFILES["V4.5.19-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.18-GCA-Starter"],
    "starter_version": "V4.5.19",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.18-GCA-Starter"]["profile_description"] +
        "; V4.5.19 preserves dual-purpose controls and correlates idempotent action records, confirmed dispatch, and terminal feedback"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.19"}

_VERSION_EXECUTION_PROFILES["V4.5.20-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.19-GCA-Starter"],
    "starter_version": "V4.5.20",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.19-GCA-Starter"]["profile_description"] +
        "; V4.5.20 gates strategic eligibility on current lifecycle evidence and records "
        "object validation, registry, lifecycle match, behaviour correlation, and visual UCB diagnostics"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.21-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.20-GCA-Starter"],
    "starter_version": "V4.5.21",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.20-GCA-Starter"]["profile_description"] +
        "; V4.5.21 enforces V4 control permissions at dispatch, applies visual UCB evidence, "
        "uses confirmed completion frames for reward attribution, and terminalizes episode-end programs"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.22-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.21-GCA-Starter"],
    "starter_version": "V4.5.22",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.21-GCA-Starter"]["profile_description"] +
        "; V4.5.22 prints a seven-metric V4 per-game benchmark summary from score and trace evidence"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.23-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.22-GCA-Starter"],
    "starter_version": "V4.5.23",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.22-GCA-Starter"]["profile_description"] +
        "; V4.5.23 captures debug-only player-localization candidates, evidence, decisions, and screenshot links"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.23"}

_VERSION_EXECUTION_PROFILES["V4.5.24-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.23-GCA-Starter"],
    "starter_version": "V4.5.24",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.23-GCA-Starter"]["profile_description"] +
        "; V4.5.24 prints only the seven-metric per-game benchmark summary"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.24"}

_VERSION_EXECUTION_PROFILES["V4.5.25-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.24-GCA-Starter"],
    "starter_version": "V4.5.25",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.24-GCA-Starter"]["profile_description"] +
        "; V4.5.25 prints the seven-metric table from the official benchmark runner"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.25"}

_VERSION_EXECUTION_PROFILES["V4.5.26-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.25-GCA-Starter"],
    "starter_version": "V4.5.26",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.25-GCA-Starter"]["profile_description"] +
        "; V4.5.26 gates localization on current lifecycle evidence and preserves "
        "confirmed action evidence during same-observation relocalization"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.26"}

_VERSION_EXECUTION_PROFILES["V4.5.27-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.26-GCA-Starter"],
    "starter_version": "V4.5.27",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.26-GCA-Starter"]["profile_description"] +
        "; V4.5.27 centralizes V4 benchmark metric aggregation and console reporting"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.27"}

_VERSION_EXECUTION_PROFILES["V4.5.28-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.27-GCA-Starter"],
    "starter_version": "V4.5.28",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.27-GCA-Starter"]["profile_description"] +
        "; V4.5.28 gates localization on current lifecycle evidence and preserves "
        "confirmed action evidence during same-observation relocalization"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.28"}

_VERSION_EXECUTION_PROFILES["V4.5.29-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.28-GCA-Starter"],
    "starter_version": "V4.5.29",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.28-GCA-Starter"]["profile_description"] +
        "; V4.5.29 preserves lifecycle candidates when proposals are canceled before "
        "physical input and restricts generic start keys to explicit any-key instructions"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.29"}

_VERSION_EXECUTION_PROFILES["V4.5.30-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.29-GCA-Starter"],
    "starter_version": "V4.5.30",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.29-GCA-Starter"]["profile_description"] +
        "; V4.5.30 computes player localization rate over unique eligible gameplay "
        "observations and reports N/A when no eligible trace evidence exists"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.30"}

_VERSION_EXECUTION_PROFILES["V4.5.31-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.30-GCA-Starter"],
    "starter_version": "V4.5.31",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.30-GCA-Starter"]["profile_description"] +
        "; V4.5.31 confirms gameplay handoff from correlated dispatch and visible "
        "transition, enables action-correlated CPU localization before strategy, and "
        "reduces repeated visual candidate comparisons"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.31"}

_VERSION_EXECUTION_PROFILES["V4.5.32-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.31-GCA-Starter"],
    "starter_version": "V4.5.32",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.31-GCA-Starter"]["profile_description"] +
        "; V4.5.32 requires current, source-correlated dispatch evidence for "
        "lifecycle handoff and recorded action intervals for initial localization"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.32"}

_VERSION_EXECUTION_PROFILES["V4.5.33-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.32-GCA-Starter"],
    "starter_version": "V4.5.33",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.32-GCA-Starter"]["profile_description"] +
        "; V4.5.33 retains dispatched action intervals until terminal execution "
        "feedback so initial motion localization can consume confirmed displacement"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.33"}

_VERSION_EXECUTION_PROFILES["V4.5.34-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.33-GCA-Starter"],
    "starter_version": "V4.5.34",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.33-GCA-Starter"]["profile_description"] +
        "; V4.5.34 uses spatial candidate lookup for colour-component merges "
        "without changing merge order or geometry checks"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.34"}

_VERSION_EXECUTION_PROFILES["V4.5.35-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.34-GCA-Starter"],
    "starter_version": "V4.5.35",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.34-GCA-Starter"]["profile_description"] +
        "; V4.5.35 records per-observation elapsed timings for the ten Step 3 "
        "visual processing and behaviour operations"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.35"}

_VERSION_EXECUTION_PROFILES["V4.5.36-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.35-GCA-Starter"],
    "starter_version": "V4.5.36",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.35-GCA-Starter"]["profile_description"] +
        "; V4.5.36 writes a per-game Step 3 operation timing report with average, "
        "p50 and p95 durations after benchmark completion"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.36"}

_VERSION_EXECUTION_PROFILES["V4.5.37-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.36-GCA-Starter"],
    "starter_version": "V4.5.37",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.36-GCA-Starter"]["profile_description"] +
        "; V4.5.37 reuses same-colour detection intermediates per observation and "
        "indexes visible targets by behaviour, descriptor and track ID"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.37"}

_VERSION_EXECUTION_PROFILES["V4.5.38-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.37-GCA-Starter"],
    "starter_version": "V4.5.38",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.37-GCA-Starter"]["profile_description"] +
        "; V4.5.38 uses spatially eligible candidate/track pairs and independent "
        "global assignments for disconnected association components"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.38"}

_VERSION_EXECUTION_PROFILES["V4.5.39-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.38-GCA-Starter"],
    "starter_version": "V4.5.39",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.38-GCA-Starter"]["profile_description"] +
        "; V4.5.39 enables NVIDIA GPU WebGL rendering by default for browser games"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.39"}

_VERSION_EXECUTION_PROFILES["V4.5.40-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.39-GCA-Starter"],
    "starter_version": "V4.5.40",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.39-GCA-Starter"]["profile_description"] +
        "; V4.5.40 selects the NVIDIA EGL vendor for official headless GGA Chromium"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.40"}

_VERSION_EXECUTION_PROFILES["V4.5.41-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.40-GCA-Starter"],
    "starter_version": "V4.5.41",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.40-GCA-Starter"]["profile_description"] +
        "; V4.5.41 reuses CPU visual processing intermediates and per-observation "
        "spatial measurements across descriptor, motion and behaviour evaluation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.41"}

_VERSION_EXECUTION_PROFILES["V4.5.42-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.41-GCA-Starter"],
    "starter_version": "V4.5.42",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.41-GCA-Starter"]["profile_description"] +
        "; V4.5.42 adds internal P03/P06/P04/P02 visual-pipeline measurements and "
        "reuses phase-ready grayscale frames for camera motion and appearance matching"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.42"}

_VERSION_EXECUTION_PROFILES["V4.5.43-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.42-GCA-Starter"],
    "starter_version": "V4.5.43",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.42-GCA-Starter"]["profile_description"] +
        "; V4.5.43 conditionally runs P04 motion discovery for uncertain player "
        "identity, reduces P03 appearance work, and partitions P06 spatial queries"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.43"}

_VERSION_EXECUTION_PROFILES["V4.5.44-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.43-GCA-Starter"],
    "starter_version": "V4.5.44",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.43-GCA-Starter"]["profile_description"] +
        "; V4.5.44 caches P03 track association inputs, batches P06 spatial queries, "
        "and pauses P04 reacquisition discovery until action evidence is available"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.44"}

_VERSION_EXECUTION_PROFILES["V4.5.45-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.44-GCA-Starter"],
    "starter_version": "V4.5.45",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.44-GCA-Starter"]["profile_description"] +
        "; V4.5.45 filters colour components below the 18 px/relative-area floor "
        "and tracks persistent component identities across observations"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.45"}

_VERSION_EXECUTION_PROFILES["V4.5.46-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.45-GCA-Starter"],
    "starter_version": "V4.5.46",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.45-GCA-Starter"]["profile_description"] +
        "; V4.5.46 stores component memory directly under existing detector "
        "tracking identities and descriptor associations"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.46"}

_VERSION_EXECUTION_PROFILES["V4.5.47-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.46-GCA-Starter"],
    "starter_version": "V4.5.47",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.46-GCA-Starter"]["profile_description"] +
        "; V4.5.47 reuses unchanged descriptor components and appearance data, "
        "extracts changed regions, and periodically reconciles full frames"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.47"}

_VERSION_EXECUTION_PROFILES["V4.5.48-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.47-GCA-Starter"],
    "starter_version": "V4.5.48",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.47-GCA-Starter"]["profile_description"] +
        "; V4.5.48 routes motion discovery through the shared component detector "
        "and component memory"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.48"}

_VERSION_EXECUTION_PROFILES["V4.5.49-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.48-GCA-Starter"],
    "starter_version": "V4.5.49",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.48-GCA-Starter"]["profile_description"] +
        "; V4.5.49 replaces component graph and dense assignment with deterministic "
        "local matching using spatial, overlap, size, and appearance costs"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.49"}

_VERSION_EXECUTION_PROFILES["V4.5.50-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.49-GCA-Starter"],
    "starter_version": "V4.5.50",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.49-GCA-Starter"]["profile_description"] +
        "; V4.5.50 orders local association edges by cost before deterministic "
        "augmenting reassignment to preserve nearby track identities"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.50"}

_VERSION_EXECUTION_PROFILES["V4.5.51-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.50-GCA-Starter"],
    "starter_version": "V4.5.51",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.50-GCA-Starter"]["profile_description"] +
        "; V4.5.51 shares component IDs across matching descriptors and uses them "
        "for player identity continuity and duplicate detection consolidation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.51"}

_VERSION_EXECUTION_PROFILES["V4.5.52-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.51-GCA-Starter"],
    "starter_version": "V4.5.52",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.51-GCA-Starter"]["profile_description"] +
        "; V4.5.52 skips camera phase correlation unless frame-delta coverage "
        "indicates widespread displacement"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.52"}

_VERSION_EXECUTION_PROFILES["V4.5.53-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.52-GCA-Starter"],
    "starter_version": "V4.5.53",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.52-GCA-Starter"]["profile_description"] +
        "; V4.5.53 counts P02 execution only from complete boolean phase-correlation events"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.53"}

_VERSION_EXECUTION_PROFILES["V4.5.54-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.53-GCA-Starter"],
    "starter_version": "V4.5.54",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.53-GCA-Starter"]["profile_description"] +
        "; V4.5.54 evaluates predicted player-target costs directly from geometry "
        "instead of constructing spatial cost grids"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.54"}

_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.54-GCA-Starter"],
    "starter_version": "V4.5.55",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.54-GCA-Starter"]["profile_description"] +
        "; V4.5.55 scores actions directly from their predicted player-target geometry, "
        "removing the duplicate spatial cost pass"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.55"}

_VERSION_EXECUTION_PROFILES["V4.5.56-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.56",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.56 uses shared incremental component observations for motion discovery, "
        "allocates physical component identities independently from detector track IDs, "
        "and stores object semantics in component memory"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.56"}

_VERSION_EXECUTION_PROFILES["V4.5.57-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.57",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.57 shares component IDs and semantics without unconditional "
        "per-observation color priming"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.57"}

_VERSION_EXECUTION_PROFILES["V4.5.58-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.58",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.58 seeds pre-strategy motion discovery once and requires confirmed "
        "action evidence for subsequent discovery"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.58"}

_VERSION_EXECUTION_PROFILES["V4.5.59-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.59",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.59 preserves the 18-pixel source-area floor for scaled shared "
        "motion observations and reuses their prepared frame within an observation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.59"}

_VERSION_EXECUTION_PROFILES["V4.5.60-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.60",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.60 limits descriptor-backed motion validation to the player's "
        "declared colour and retains all-colour recovery discovery"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.60"}

_VERSION_EXECUTION_PROFILES["V4.5.61-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.61",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.61 retains all-colour discovery during tracking uncertainty and "
        "motion-identity validation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.61"}

_VERSION_EXECUTION_PROFILES["V4.5.62-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"],
    "starter_version": "V4.5.62",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.55-GCA-Starter"]["profile_description"] +
        "; V4.5.62 reuses the current descriptor component candidates for "
        "action-correlated motion validation"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.62"}

_VERSION_EXECUTION_PROFILES["V4.5.63-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.62-GCA-Starter"],
    "starter_version": "V4.5.63",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.62-GCA-Starter"]["profile_description"] +
        "; V4.5.63 keeps incremental frame-delta state isolated by image resolution"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.63"}

_VERSION_EXECUTION_PROFILES["V4.5.64-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.63-GCA-Starter"],
    "starter_version": "V4.5.64",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.63-GCA-Starter"]["profile_description"] +
        "; V4.5.64 rejects low-circularity components for round descriptors"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.64"}

_VERSION_EXECUTION_PROFILES["V4.5.65-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.64-GCA-Starter"],
    "starter_version": "V4.5.65",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.64-GCA-Starter"]["profile_description"] +
        "; V4.5.65 excludes explicitly identified camera-scroll keys from player movement"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.65"}

_VERSION_EXECUTION_PROFILES["V4.5.66-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.65-GCA-Starter"],
    "starter_version": "V4.5.66",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.65-GCA-Starter"]["profile_description"] +
        "; V4.5.66 derives an unknown player descriptor from a uniquely named moved object"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.66"}

_VERSION_EXECUTION_PROFILES["V4.5.67-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.66-GCA-Starter"],
    "starter_version": "V4.5.67",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.66-GCA-Starter"]["profile_description"] +
        "; V4.5.67 applies moved-object identity when it conflicts with player descriptor"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.67"}

_VERSION_EXECUTION_PROFILES["V4.5.68-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.67-GCA-Starter"],
    "starter_version": "V4.5.68",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.67-GCA-Starter"]["profile_description"] +
        "; V4.5.68 recognizes explicit right-click control instructions"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.68"}

_VERSION_EXECUTION_PROFILES["V4.5.69-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.68-GCA-Starter"],
    "starter_version": "V4.5.69",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.68-GCA-Starter"]["profile_description"] +
        "; V4.5.69 preserves explicitly declared mouse movement controls after strategy binding"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.70-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.69-GCA-Starter"],
    "starter_version": "V4.5.70",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.69-GCA-Starter"]["profile_description"] +
        "; V4.5.70 raises the minimum circularity for round components to reject a retained Cavebots fragment"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.70"}
_VERSION_EXECUTION_PROFILES["V4.5.71-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.70-GCA-Starter"],
    "starter_version": "V4.5.71",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.70-GCA-Starter"]["profile_description"] +
        "; V4.5.71 keeps shared-component tracking and association in source screenshot coordinates"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.71"}
_VERSION_EXECUTION_PROFILES["V4.5.72-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.71-GCA-Starter"],
    "starter_version": "V4.5.72",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.71-GCA-Starter"]["profile_description"] +
        "; V4.5.72 reuses detector track identities for unchanged incremental components"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.72"}
_VERSION_EXECUTION_PROFILES["V4.5.73-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.72-GCA-Starter"],
    "starter_version": "V4.5.73",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.72-GCA-Starter"]["profile_description"] +
        "; V4.5.73 validates per-colour mask deltas before unchanged component reuse"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.73"}
_VERSION_EXECUTION_PROFILES["V4.5.74-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.73-GCA-Starter"],
    "starter_version": "V4.5.74",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.73-GCA-Starter"]["profile_description"] +
        "; V4.5.74 combines colour-mask and pixel-delta regions before component reuse"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.74"}
_VERSION_EXECUTION_PROFILES["V4.5.75-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.74-GCA-Starter"],
    "starter_version": "V4.5.75",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.74-GCA-Starter"]["profile_description"] +
        "; V4.5.75 invalidates same-observation caches when reused frame buffers change"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.75"}
_VERSION_EXECUTION_PROFILES["V4.5.76-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.75-GCA-Starter"],
    "starter_version": "V4.5.76",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.75-GCA-Starter"]["profile_description"] +
        "; V4.5.76 uses deterministic approximate shared-memory matching for new physical component tracks"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.76"}
_VERSION_EXECUTION_PROFILES["V4.5.77-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.76-GCA-Starter"],
    "starter_version": "V4.5.77",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.76-GCA-Starter"]["profile_description"] +
        "; V4.5.77 rejects same-observation component ID matches against a distinct current box"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.77"}
_VERSION_EXECUTION_PROFILES["V4.5.78-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.77-GCA-Starter"],
    "starter_version": "V4.5.78",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.77-GCA-Starter"]["profile_description"] +
        "; V4.5.78 allows same-observation approximate matches with strong box overlap"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.78"}
_VERSION_EXECUTION_PROFILES["V4.5.79-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.78-GCA-Starter"],
    "starter_version": "V4.5.79",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.78-GCA-Starter"]["profile_description"] +
        "; V4.5.79 requires close, strong overlap before same-observation component ID reuse"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.79"}
_VERSION_EXECUTION_PROFILES["V4.5.80-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.79-GCA-Starter"],
    "starter_version": "V4.5.80",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.79-GCA-Starter"]["profile_description"] +
        "; V4.5.80 correlates confirmed mouse movement with observed player displacement"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.80"}
_VERSION_EXECUTION_PROFILES["V4.5.81-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.80-GCA-Starter"],
    "starter_version": "V4.5.81",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.80-GCA-Starter"]["profile_description"] +
        "; V4.5.81 correlates localization against confirmed running action intervals"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.81"}
_VERSION_EXECUTION_PROFILES["V4.5.82-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.81-GCA-Starter"],
    "starter_version": "V4.5.82",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.81-GCA-Starter"]["profile_description"] +
        "; V4.5.82 passes ID-correlated physical dispatch confirmation to localization"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.82"}
_VERSION_EXECUTION_PROFILES["V4.5.83-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.82-GCA-Starter"],
    "starter_version": "V4.5.83",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.82-GCA-Starter"]["profile_description"] +
        "; V4.5.83 accepts reacquisition when the established component identity remains visually continuous"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.83"}
_VERSION_EXECUTION_PROFILES["V4.5.84-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.83-GCA-Starter"],
    "starter_version": "V4.5.84",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.83-GCA-Starter"]["profile_description"] +
        "; V4.5.84 groups nearby colour fragments for elongated component detection"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.84"}
_VERSION_EXECUTION_PROFILES["V4.5.85-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.84-GCA-Starter"],
    "starter_version": "V4.5.85",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.84-GCA-Starter"]["profile_description"] +
        "; V4.5.85 migrates target history by physical component across descriptor changes"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.85"}
_VERSION_EXECUTION_PROFILES["V4.5.86-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.85-GCA-Starter"],
    "starter_version": "V4.5.86",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.85-GCA-Starter"]["profile_description"] +
        "; V4.5.86 records end-to-end CPU pipeline latency and deadline timeouts"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.86"}
_VERSION_EXECUTION_PROFILES["V4.5.87-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.86-GCA-Starter"],
    "starter_version": "V4.5.87",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.86-GCA-Starter"]["profile_description"] +
        "; V4.5.87 reuses player descriptor candidates for tracking-uncertain P04 checks"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.87"}
_VERSION_EXECUTION_PROFILES["V4.5.88-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.87-GCA-Starter"],
    "starter_version": "V4.5.88",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.87-GCA-Starter"]["profile_description"] +
        "; V4.5.88 reuses unchanged candidate-track associations in incremental frames"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.88"}
_VERSION_EXECUTION_PROFILES["V4.5.89-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.88-GCA-Starter"],
    "starter_version": "V4.5.89",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.88-GCA-Starter"]["profile_description"] +
        "; V4.5.89 preserves a visually continuous player identity despite inconsistent action displacement"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.89"}
_VERSION_EXECUTION_PROFILES["V4.5.90-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.89-GCA-Starter"],
    "starter_version": "V4.5.90",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.89-GCA-Starter"]["profile_description"] +
        "; V4.5.90 spatially indexes component memory for P03 identity matching"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.90"}
_VERSION_EXECUTION_PROFILES["V4.5.91-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.90-GCA-Starter"],
    "starter_version": "V4.5.91",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.90-GCA-Starter"]["profile_description"] +
        "; V4.5.91 measures P00 across the full GGA observation-to-action interface"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.91"}
_VERSION_EXECUTION_PROFILES["V4.5.92-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.91-GCA-Starter"],
    "starter_version": "V4.5.92",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.91-GCA-Starter"]["profile_description"] +
        "; V4.5.92 prepopulates shared colour components before descriptor filtering"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.92"}
_VERSION_EXECUTION_PROFILES["V4.5.93-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.92-GCA-Starter"],
    "starter_version": "V4.5.93",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.92-GCA-Starter"]["profile_description"] +
        "; V4.5.93 stores incremental detector views in the shared component registry"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.93"}
_VERSION_EXECUTION_PROFILES["V4.5.94-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.93-GCA-Starter"],
    "starter_version": "V4.5.94",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.93-GCA-Starter"]["profile_description"] +
        "; V4.5.94 scopes detector views by coordinate system and shares changed regions by colour"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.94"}
_VERSION_EXECUTION_PROFILES["V4.5.95-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.94-GCA-Starter"],
    "starter_version": "V4.5.95",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.94-GCA-Starter"]["profile_description"] +
        "; V4.5.95 registers extracted components before descriptor filtering and shares final colour regions"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.95"}

_VERSION_EXECUTION_PROFILES["V4.5.96-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.95-GCA-Starter"],
    "starter_version": "V4.5.96",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.95-GCA-Starter"]["profile_description"]
        + "; current-frame registry candidate lookup uses a cached per-colour spatial index"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.96"}
_VERSION_EXECUTION_PROFILES["V4.5.97-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.96-GCA-Starter"],
    "starter_version": "V4.5.97",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.96-GCA-Starter"]["profile_description"]
        + "; V4.5.97 shares registered physical tracking and descriptor evaluation across perception consumers"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.97"}
_VERSION_EXECUTION_PROFILES["V4.5.98-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.97-GCA-Starter"],
    "starter_version": "V4.5.98",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.97-GCA-Starter"]["profile_description"]
        + "; V4.5.98 completes registry-first descriptor evaluation and shares physical identity lifecycle with grouped and template detections"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.98"}
_VERSION_EXECUTION_PROFILES["V4.5.99-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.98-GCA-Starter"],
    "starter_version": "V4.5.99",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.98-GCA-Starter"]["profile_description"]
        + "; V4.5.99 includes mean P00 CPU pipeline latency in benchmark stdout"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.99"}
_VERSION_EXECUTION_PROFILES["V4.5.100-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.99-GCA-Starter"],
    "starter_version": "V4.5.100",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.99-GCA-Starter"]["profile_description"]
        + "; V4.5.100 reconciles component identities centrally, evaluates scaled registry views in screenshot coordinates, and centralizes association and physical-track expiration"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.100"}

_VERSION_EXECUTION_PROFILES["V4.5.101-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.100-GCA-Starter"],
    "starter_version": "V4.5.101",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.100-GCA-Starter"]["profile_description"] +
        "; V4.5.101 requires lifecycle OCR to match the current observation or screenshot before confirming active gameplay"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.101"}
_VERSION_EXECUTION_PROFILES["V4.5.102-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.101-GCA-Starter"],
    "starter_version": "V4.5.102",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.101-GCA-Starter"]["profile_description"]
        + "; V4.5.102 uses fragment-aware shape features, descriptor confidence, and persistent grouping across supported shapes"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.102"}
_VERSION_EXECUTION_PROFILES["V4.5.103-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.102-GCA-Starter"],
    "starter_version": "V4.5.103",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.102-GCA-Starter"]["profile_description"]
        + "; V4.5.103 uses cadence-sampled strategic screenshots, order-independent class replacement, accurate rules compaction, descriptor-fit fragment grouping, and preserves nested distinct targets"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.103"}
_VERSION_EXECUTION_PROFILES["V4.5.104-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.103-GCA-Starter"],
    "starter_version": "V4.5.104",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.103-GCA-Starter"]["profile_description"]
        + "; V4.5.104 weights action-correlated localization votes by descriptor confidence and decays absent component evidence through occlusion"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.104"}
_VERSION_EXECUTION_PROFILES["V4.5.105-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.104-GCA-Starter"],
    "starter_version": "V4.5.105",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.104-GCA-Starter"]["profile_description"]
        + "; V4.5.105 retains minimum-area fragments for grouping and evaluates size and shape on completed groups"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.105"}
_VERSION_EXECUTION_PROFILES["V4.5.106-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.105-GCA-Starter"],
    "starter_version": "V4.5.106",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.105-GCA-Starter"]["profile_description"]
        + "; V4.5.106 credits confirmed target progress and movement failure to the executed CPU action arm"
    ),
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.106"}
_VERSION_EXECUTION_PROFILES["V4.5.107-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.106-GCA-Starter"],
    "starter_version": "V4.5.107",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.106-GCA-Starter"]["profile_description"]
        + "; V4.5.107 separates pre-dispatch decisions from failed actions, uses the 200 ms CPU decision interval, and reconciles unique execution IDs"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.108-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.107-GCA-Starter"],
    "starter_version": "V4.5.108",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.107-GCA-Starter"]["profile_description"]
        + "; V4.5.108 shares current registered components across motion localization, preserves descriptor-independent fragment group identity, and aligns confidence and displacement gates"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.109-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.108-GCA-Starter"],
    "starter_version": "V4.5.109",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.108-GCA-Starter"]["profile_description"]
        + "; V4.5.109 embeds original screenshot bytes in generated HTML histories and their ZIP downloads"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.110-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.109-GCA-Starter"],
    "starter_version": "V4.5.110",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.109-GCA-Starter"]["profile_description"]
        + "; V4.5.110 adds the run configuration and matching episode trace to each HTML history ZIP"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.111-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.110-GCA-Starter"],
    "starter_version": "V4.5.111",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.110-GCA-Starter"]["profile_description"]
        + "; V4.5.111 corrects incremental colour processing and action-correlated player localization"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.112-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.111-GCA-Starter"],
    "starter_version": "V4.5.112",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.111-GCA-Starter"]["profile_description"]
        + "; V4.5.112 completes progressive motion localization, shared component identity, selective tracking, and stationary region processing"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.113-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.112-GCA-Starter"],
    "starter_version": "V4.5.113",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.112-GCA-Starter"]["profile_description"]
        + "; V4.5.113 completes cumulative staged localization, selective batch component association, and indexed one-to-one environment region updates"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.114-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.113-GCA-Starter"],
    "starter_version": "V4.5.114",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.113-GCA-Starter"]["profile_description"]
        + "; V4.5.114 preserves authoritative displacement across descriptor views and caches extraction and spatial prediction work"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.115-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.114-GCA-Starter"],
    "starter_version": "V4.5.115",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.114-GCA-Starter"]["profile_description"]
        + "; V4.5.115 caches component prediction radii by monotonic spatial bucket ID"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.116-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.115-GCA-Starter"],
    "starter_version": "V4.5.116",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.115-GCA-Starter"]["profile_description"]
        + "; V4.5.116 caches observation fingerprints and preserves per-colour component indexes"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.117-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.116-GCA-Starter"],
    "starter_version": "V4.5.117",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.116-GCA-Starter"]["profile_description"]
        + "; V4.5.117 validates frame fingerprints by incremental frame context and restores full neutral HSV ranges"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.118-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.117-GCA-Starter"],
    "starter_version": "V4.5.118",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.117-GCA-Starter"]["profile_description"]
        + "; V4.5.118 requires executed-action confirmation for relocalization motion evidence"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.119-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.118-GCA-Starter"],
    "starter_version": "V4.5.119",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.118-GCA-Starter"]["profile_description"]
        + "; V4.5.119 validates physical frame provenance and caches gray foreground masks"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.120-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.119-GCA-Starter"],
    "starter_version": "V4.5.120",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.119-GCA-Starter"]["profile_description"]
        + "; V4.5.120 accepts confirmed dispatch with a validated fallback movement interval"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.121-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.120-GCA-Starter"],
    "starter_version": "V4.5.121",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.120-GCA-Starter"]["profile_description"]
        + "; V4.5.121 bounds incremental frame context retention and protects physical tracking state"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.122-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.121-GCA-Starter"],
    "starter_version": "V4.5.122",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.121-GCA-Starter"]["profile_description"]
        + "; V4.5.122 filters stable gray background fragments and preserves player identity during reacquisition"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.123-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.122-GCA-Starter"],
    "starter_version": "V4.5.123",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.122-GCA-Starter"]["profile_description"]
        + "; V4.5.123 uses vectorized camera-compensated gray-background fragment filtering"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.124-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.123-GCA-Starter"],
    "starter_version": "V4.5.124",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.123-GCA-Starter"]["profile_description"]
        + "; V4.5.124 filters stable gray background pixels without a second component-labeling pass"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.125-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.124-GCA-Starter"],
    "starter_version": "V4.5.125",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.124-GCA-Starter"]["profile_description"]
        + "; V4.5.125 expands background adjacency over the extent of retained gray fragments"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.126-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.125-GCA-Starter"],
    "starter_version": "V4.5.126",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.125-GCA-Starter"]["profile_description"]
        + "; V4.5.126 removes complete small components only when camera-compensated overlap confirms background stability"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.127-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.126-GCA-Starter"],
    "starter_version": "V4.5.127",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.126-GCA-Starter"]["profile_description"]
        + "; V4.5.127 shares source-resolution gray foreground masks and promotes only action-aligned motion candidates"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.128-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.127-GCA-Starter"],
    "starter_version": "V4.5.128",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.127-GCA-Starter"]["profile_description"]
        + "; V4.5.128 validates lightweight association provenance and preserves authoritative tracking during promotion"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.129-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.128-GCA-Starter"],
    "starter_version": "V4.5.129",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.128-GCA-Starter"]["profile_description"]
        + "; V4.5.129 evaluates reduced-resolution fragment pairs using source-resolution component geometry"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.130-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.129-GCA-Starter"],
    "starter_version": "V4.5.130",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.129-GCA-Starter"]["profile_description"]
        + "; V4.5.130 requires action-correlated evidence before first singleton player localization"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.131-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.130-GCA-Starter"],
    "starter_version": "V4.5.131",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.130-GCA-Starter"]["profile_description"]
        + "; V4.5.131 caches base gray foreground separately for temporal background classification"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.132-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.131-GCA-Starter"],
    "starter_version": "V4.5.132",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.131-GCA-Starter"]["profile_description"]
        + "; V4.5.132 reuses source-resolution component labels across descriptor and changed-region evaluation"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.133-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.132-GCA-Starter"],
    "starter_version": "V4.5.133",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.132-GCA-Starter"]["profile_description"]
        + "; V4.5.133 requires action evidence before accepting an untracked singleton in the top status band as the player"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.134-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.133-GCA-Starter"],
    "starter_version": "V4.5.134",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.133-GCA-Starter"]["profile_description"]
        + "; V4.5.134 skips unused shape geometry in lightweight color-only extraction"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.135-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.134-GCA-Starter"],
    "starter_version": "V4.5.135",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.134-GCA-Starter"]["profile_description"]
        + "; V4.5.135 removes a discarded duplicate component-shape calculation"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.136-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.135-GCA-Starter"],
    "starter_version": "V4.5.136",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.135-GCA-Starter"]["profile_description"]
        + "; authoritative controls, executable V9 policies and shared selective perception"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.137-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.136-GCA-Starter"],
    "starter_version": "V4.5.137",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.136-GCA-Starter"]["profile_description"]
        + "; execution-bound reward and selection, independent class identities, conditional navigation"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.138-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.137-GCA-Starter"],
    "starter_version": "V4.5.138",
    "profile_description": (
        _VERSION_EXECUTION_PROFILES["V4.5.137-GCA-Starter"]["profile_description"]
        + "; strategic indicator discovery, independent scheduling and learning experiments"
    ),
}
_VERSION_EXECUTION_PROFILES["V4.5.139-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.138-GCA-Starter"],
    "starter_version": "V4.5.139",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.138-GCA-Starter"]["profile_description"]
        + "; retain applicable targets and exclude exhausted targets",
}
_VERSION_EXECUTION_PROFILES["V4.5.140-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.139-GCA-Starter"],
    "starter_version": "V4.5.140",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.139-GCA-Starter"]["profile_description"]
        + "; executable stages, selective perception and hierarchical action learning",
}
_VERSION_EXECUTION_PROFILES["V4.5.141-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.140-GCA-Starter"],
    "starter_version": "V4.5.141",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.140-GCA-Starter"]["profile_description"]
        + "; count unique achievements across trace channels and verify stages with score changes",
}
_VERSION_EXECUTION_PROFILES["V4.5.142-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.141-GCA-Starter"],
    "starter_version": "V4.5.142",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.141-GCA-Starter"]["profile_description"]
        + "; compact V9 strategic requests within the text budget",
}
_VERSION_EXECUTION_PROFILES["V4.5.143-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.142-GCA-Starter"],
    "starter_version": "V4.5.143",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.142-GCA-Starter"]["profile_description"]
        + "; preserve gameplay context through recovery and defer strategy until stable play",
}
_VERSION_EXECUTION_PROFILES["V4.5.144-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.143-GCA-Starter"],
    "starter_version": "V4.5.144",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.143-GCA-Starter"]["profile_description"]
        + "; preserve V9 class bindings and compact oversized policies, enforce runtime controls and trace evidence",
}
_VERSION_EXECUTION_PROFILES["V4.5.145-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.144-GCA-Starter"],
    "starter_version": "V4.5.145",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.144-GCA-Starter"]["profile_description"]
        + "; queue sampled strategic feedback, preserve active policy evidence, and separate lifecycle clicks",
}
_VERSION_EXECUTION_PROFILES["V4.5.146-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.145-GCA-Starter"],
    "starter_version": "V4.5.146",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.145-GCA-Starter"]["profile_description"]
        + "; suspend unsent strategy on unreadable frames and recognize complete lifecycle click clauses",
}
_VERSION_EXECUTION_PROFILES["V4.5.147-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.146-GCA-Starter"],
    "starter_version": "V4.5.147",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.146-GCA-Starter"]["profile_description"]
        + "; print model response and end-to-end CPU pipeline latency distributions",
}
_VERSION_EXECUTION_PROFILES["V4.5.148-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.147-GCA-Starter"],
    "starter_version": "V4.5.148",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.147-GCA-Starter"]["profile_description"]
        + "; preserve strategy through recovery, compact memory, and reassess source-bound failures",
}
_VERSION_EXECUTION_PROFILES["V4.5.149-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.148-GCA-Starter"],
    "starter_version": "V4.5.149",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.148-GCA-Starter"]["profile_description"]
        + "; validate policy patches and indicator semantics, and require fresh visual grounding",
}
_VERSION_EXECUTION_PROFILES["V4.5.150-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.149-GCA-Starter"],
    "starter_version": "V4.5.150",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.149-GCA-Starter"]["profile_description"]
        + "; resume strategic gameplay on current lifecycle confirmation",
}
_VERSION_EXECUTION_PROFILES["V4.5.151-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.150-GCA-Starter"],
    "starter_version": "V4.5.151",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.150-GCA-Starter"]["profile_description"]
        + "; preserve execution provenance and validation feedback in strategic requests",
}
_VERSION_EXECUTION_PROFILES["V4.5.152-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.151-GCA-Starter"],
    "starter_version": "V4.5.152",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.151-GCA-Starter"]["profile_description"]
        + "; allocate bootstrap text against the full prompt budget before compaction",
}
_VERSION_EXECUTION_PROFILES["V4.5.153-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.152-GCA-Starter"],
    "starter_version": "V4.5.153",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.152-GCA-Starter"]["profile_description"]
        + "; retain dispatched action identity across no-op observations until terminal feedback",
}
_VERSION_EXECUTION_PROFILES["V4.5.154-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.153-GCA-Starter"],
    "starter_version": "V4.5.154",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.153-GCA-Starter"]["profile_description"]
        + "; reconcile late terminal evidence against retained pending action IDs and source observations",
}
_VERSION_EXECUTION_PROFILES["V4.5.155-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.154-GCA-Starter"],
    "starter_version": "V4.5.155",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.154-GCA-Starter"]["profile_description"]
        + "; bind action-ID evidence to its actual dispatch observation when a decision is delayed",
}
_VERSION_EXECUTION_PROFILES["V4.5.156-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.155-GCA-Starter"],
    "starter_version": "V4.5.156",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.155-GCA-Starter"]["profile_description"]
        + "; retain terminal action evidence until a pending strategic decision returns control",
}
_VERSION_EXECUTION_PROFILES["V4.5.157-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.156-GCA-Starter"],
    "starter_version": "V4.5.157",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.156-GCA-Starter"]["profile_description"]
        + "; keep lifecycle evidence bound to its originating observation",
}
_VERSION_EXECUTION_PROFILES["V4.5.158-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.157-GCA-Starter"],
    "starter_version": "V4.5.158",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.157-GCA-Starter"]["profile_description"]
        + "; preserve the latest unsuccessful execution outcome in strategic feedback",
}
_VERSION_EXECUTION_PROFILES["V4.5.159-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.158-GCA-Starter"],
    "starter_version": "V4.5.159",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.158-GCA-Starter"]["profile_description"]
        + "; replay terminal execution identity through the next policy invocation",
}
_VERSION_EXECUTION_PROFILES["V4.5.160-GCA-Starter"] = {
    **_VERSION_EXECUTION_PROFILES["V4.5.159-GCA-Starter"],
    "starter_version": "V4.5.160",
    "profile_description": _VERSION_EXECUTION_PROFILES["V4.5.159-GCA-Starter"]["profile_description"]
        + "; match delayed terminal events against recorded dispatch provenance",
}
_ACTIVE_STARTER_VERSION = {"gcastarter": "V4.5.160"}
