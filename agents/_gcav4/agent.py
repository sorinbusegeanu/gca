"""Independent V4 target oriented policy with asynchronous V8 strategy."""
from __future__ import annotations

import asyncio
import logging
import os
import re
from pathlib import Path
from typing import Any, Mapping

from .behaviour import BehaviourController
from .cpu import V4UCBExplorer
from .gameplay import GcaV4GameplayMixin
from . import prompt_v8, prompt_v9
from .start_restart import StartRestart
from .strategy import Strategy

LOGGER = logging.getLogger(__name__)


class GcaV4Policy(GcaV4GameplayMixin):
    def __init__(self, config: Mapping[str, Any] | None = None):
        self._config = dict(config or {})
        config = self._config
        from .strategic_memory import DEFAULT_MEMORY_PATH
        self._architecture_variant = config.get("gcav4_architecture_variant")
        self._learning_ablation = config.get("gcav4_learning_ablation")
        self._memory_path = Path(config.get("gcav4_memory_path") or DEFAULT_MEMORY_PATH)
        self._persistent_memory = ""
        self._episode_memory = []
        self._confirmed_lesson_provenance = []
        self._memory_consolidated = False
        self.backend = str(config.get("gcav4_backend", "gamescaling"))
        self.cpu_only = self.backend == "cpu"
        if not self.cpu_only and self.backend not in {"codex_app_server", "gamescaling"}:
            raise ValueError("V4 backend must be codex_app_server or gamescaling")
        self.controller_id = self.backend
        self._explorer_seed = int(config.get("gcav4_explorer_seed", config.get("seed", 7)))
        self.debug_dump_enabled = bool(config.get("gcav4_debug", False))
        self.debug_dump_writer = None
        self._writer_cleanup_tasks: set[asyncio.Task] = set()
        self._trace_writer = None
        self._metrics: dict[str, Any] = {}
        self._context = None
        self._initialize_configuration(config)
        self._reset_episode_state()
        if self.cpu_only:
            self.client = None
            self.strategic_model_id = "cpu-only"
        elif self.backend == "codex_app_server":
            from agents.codex_app_server import CodexAppServerClient
            self.client = CodexAppServerClient(model=str(config.get("gcav4_codex_model", "gpt-6-luna")),
                effort=str(config.get("gcav4_codex_effort", "medium")),
                timeout_s=float(config.get("gcav4_codex_timeout_s", 120.0)))
            self.strategic_model_id = str(config.get("gcav4_codex_model", "gpt-6-luna"))
        else:
            from agents.gamescaling import GameScalingProposalClient
            endpoint = (config.get("gcav4_api_url") or config.get("gamescaling_api_url") or
                        os.environ.get("GAMESCALING_API_URL") or
                        os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL"))
            if not endpoint:
                raise ValueError("V4 Gamescaling inference needs gcav4_api_url, "
                    "gamescaling_api_url, or GAMESCALING_API_URL; refusing the implicit "
                    "127.0.0.1:8000 endpoint")
            self.strategic_model_id = str(config.get("gcav4_model") or config.get("gamescaling_model") or "gamescaling")
            self.client = GameScalingProposalClient(base_url=str(endpoint),
                model=self.strategic_model_id,
                api_key=config.get("gcav4_api_key") or config.get("gamescaling_api_key") or
                    os.environ.get("MODEL_API_KEY"),
                max_tokens=int(config.get("gcav4_max_tokens",
                    config.get("gamescaling_max_tokens", 4096))),
                timeout_s=float(config.get("gcav4_timeout_s", config.get("gamescaling_timeout_s", 120))),
                history_len=int(config.get("gcav4_history_len", config.get("gamescaling_history_len", 5))),
                reasoning=bool(config.get("gcav4_reasoning", False)),
                reasoning_effort=config.get("gcav4_reasoning_effort"),
                strata_prefix_cache=bool(config.get("gcav4_prefix_cache", True)))
        self.strategic_prompt_variant = str(config.get(
            "gcav4_strategic_prompt", "v9")).casefold()
        if self.strategic_prompt_variant not in {"v8", "v9"}:
            raise ValueError(f"unsupported V4 strategic prompt: {self.strategic_prompt_variant}")
        self.strategy = Strategy(max_images=int(config.get("gcav4_max_images", 4)),
            prompt_variant=self.strategic_prompt_variant)
        self.explorer = V4UCBExplorer(seed=self._explorer_seed,
            learn_actions=self._architecture_variant != "E03")
        self.behaviour = BehaviourController(
            advanced_prediction=self._architecture_variant not in {"E02", "E03"},
            graph_recovery_enabled=self._architecture_variant not in {"E02", "E03"})
        self.behaviour.bootstrap_movement_bindings = {
            row["key"]: row["direction"] for row in self.explorer.brief["movement_bindings"]}
        self._v9_objects = {}
        self._v9_object_aliases = {}
        self._v9_rejections = []
        self._configure_behaviour_stage_timing()
        self._start_restart = None

    @property
    def trace_writer(self):
        return self._trace_writer

    @trace_writer.setter
    def trace_writer(self, value):
        self._trace_writer = value
        if self.client is not None:
            self.client.trace_writer = value

    def _configure_behaviour_stage_timing(self):
        timeout_s = getattr(self.client, "timeout_s",
            self._strategic_inference_timeout_s)
        self.behaviour.configure_stage_verification_timing(
            self._strategic_interval_s, timeout_s)

    @property
    def metrics(self):
        result = dict(self.client.metrics) if self.client is not None else {"model_calls": 0}
        result.update(self._metrics)
        return result

    @property
    def last_trace(self):
        return {**(dict(self.client.last_trace or {}) if self.client is not None else {}),
                "gcav4_lifecycle_state": getattr(self, "_lifecycle_state", "unknown")}

    async def activate(self, context) -> None:
        if self._context is not None:
            try:
                await self.finish_episode()
            except Exception:
                LOGGER.exception("Previous GCA V4 episode finalization failed; activating after cleanup")
        self._reset_episode_state()
        self._context = context
        from .strategic_memory import game_memory_scope, load_memory
        self._game_memory_scope = game_memory_scope(context)
        self._persistent_memory = ("" if self._learning_ablation == "E07" else
            await asyncio.to_thread(load_memory, self._memory_path,
                game_scope=self._game_memory_scope))
        self._episode_memory = []
        self._confirmed_lesson_provenance = []
        self._memory_consolidated = False
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        player_context = getattr(player, "context", None)
        self._start_keys = tuple(getattr(getattr(player, "controls", None), "start_keys", ()) or ())
        self._restart_keys = tuple(getattr(getattr(player, "controls", None), "restart_keys", ()) or ())
        controls = getattr(player, "controls", None)
        self._lifecycle_keys = tuple(getattr(controls, "lifecycle_keys", ()) or ())
        info = {"controls": str(getattr(player_context, "control_notes", "") or ""),
            "description": str(getattr(game, "game_rules", None) or getattr(game, "description", "") or ""),
            "width": int(getattr(game, "width", 1280) or 1280),
            "height": int(getattr(game, "height", 720) or 720)}
        self._game_info = info
        declared_keys = {str(key) for key in
            (getattr(controls, "allowed_keys", ()) or ())}
        lifecycle_keys = set(self._lifecycle_keys) | set(self._start_keys) | set(self._restart_keys)
        # Runtime allowed_keys already describes controls permitted for ordinary
        # gameplay. A key present in both sets serves both purposes; only
        # lifecycle keys absent from allowed_keys are recovery-only.
        gameplay_keys = declared_keys
        self._lifecycle_only_keys = lifecycle_keys - declared_keys
        control_notes = str(getattr(player_context, "control_notes", "") or "")
        self._allowed_keys = declared_keys | lifecycle_keys
        self._gameplay_keys = gameplay_keys
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        semantics = getattr(controls, "input_semantics", {}) or {}
        mouse_buttons = getattr(controls, "mouse_buttons", ("left", "middle", "right"))
        self._gameplay_mouse_buttons = ({"left", "middle", "right"} & set(mouse_buttons or ())
            if self._allow_mouse else set())
        lifecycle_clicks = getattr(controls, "allow_lifecycle_clicks", None)
        self._allow_lifecycle_clicks = ("left" in self._gameplay_mouse_buttons
            if lifecycle_clicks is None else bool(lifecycle_clicks))
        discrete_movement = bool(re.search(
            r"\b(?:one|a\s+single|single)\s+(?:grid\s+)?step\s+per\s+press\b|"
            r"\bpresses?\s+(?:made\s+)?while\s+.{1,80}\b(?:ignored|dropped)\b",
            control_notes + " " + info["description"], re.I))
        self.explorer.reset_game(info, allowed_keys=gameplay_keys,
            allow_mouse=self._allow_mouse, discrete_movement=discrete_movement,
            mouse_buttons=self._gameplay_mouse_buttons, input_semantics=semantics,
            episode_id=getattr(context, "episode_id", None))
        self._initial_discrete_movement = self.explorer._discrete_movement
        self.behaviour = BehaviourController(
            advanced_prediction=self._architecture_variant not in {"E02", "E03"},
            graph_recovery_enabled=self._architecture_variant not in {"E02", "E03"})
        self._v9_objects = {}
        self._v9_object_aliases = {}
        self._v9_rejections = []
        self._configure_behaviour_stage_timing()
        self._start_restart = StartRestart(asynchronous_ocr=True)
        self.strategy = Strategy(max_images=self._strategic_max_images,
            prompt_variant=self.strategic_prompt_variant)
        if self.debug_dump_enabled:
            from .debug_dump import AsyncDebugDumpWriter
            root = Path(os.environ.get("GCA_GGA_TRACE_ROOT", "."))
            run_id = os.environ.get("GCA_GGA_RUN_ID", "episode")
            game_id = str(getattr(game, "game_id", None) or getattr(game, "game_name", None) or "game")
            episode_id = str(getattr(context, "episode_id", None) or f"{run_id}:{game_id}")
            self.debug_dump_writer = AsyncDebugDumpWriter(
                root / "gcav4_debug" / f"{run_id}_{game_id}", episode_id=episode_id)
            if self.client is not None:
                self.client.debug_writer = self.debug_dump_writer
        if self.client is not None:
            prompt_module = prompt_v8 if self.strategic_prompt_variant == "v8" else prompt_v9
            try:
                await self.client.activate(context,
                    system_prompt=prompt_module.SYSTEM.format(max_words=self._strategic_max_words))
            except BaseException:
                try:
                    await self.finish_episode()
                except BaseException:
                    pass
                try:
                    await self.client.close()
                except BaseException:
                    pass
                raise

    async def finish_episode(self) -> None:
        try:
            try:
                await self.strategy.close(self)
                await self._consolidate_episode_memory()
            finally:
                await self._cancel_strategy_inflight()
        finally:
            try:
                await self._cancel_lifecycle_ocr()
            finally:
                writer, self.debug_dump_writer = self.debug_dump_writer, None
                if self.client is not None:
                    self.client.debug_writer = None
                if writer is not None:
                    self._schedule_debug_writer_close(writer)
                try:
                    await self._await_debug_writer_cleanup()
                finally:
                    self._context = None

    async def _cancel_strategy_inflight(self) -> None:
        task = getattr(self.strategy, "inflight", None)
        if task is not None:
            if not task.done():
                task.cancel()
            await asyncio.gather(task, return_exceptions=True)
        self.strategy.inflight = None
        self.strategy.source = None
        self.strategy.source_frame = None

    def _schedule_debug_writer_close(self, writer) -> None:
        close = getattr(writer, "close", None)
        if not callable(close):
            return
        task = asyncio.create_task(asyncio.to_thread(close),
            name="gcav4-debug-writer-cleanup")
        self._writer_cleanup_tasks.add(task)

        def completed(cleanup_task):
            self._writer_cleanup_tasks.discard(cleanup_task)
            if cleanup_task.cancelled():
                return
            error = cleanup_task.exception()
            if error is not None:
                LOGGER.warning("GCA V4 debug writer cleanup failed: %s", error)

        task.add_done_callback(completed)

    async def _await_debug_writer_cleanup(self) -> None:
        while self._writer_cleanup_tasks:
            tasks = tuple(self._writer_cleanup_tasks)
            await asyncio.gather(*tasks, return_exceptions=True)

    async def _consolidate_episode_memory(self) -> None:
        if (self._learning_ablation or self._config.get("gcastarter_training_memory") is not True or
                self._memory_consolidated):
            return
        # Persist only mechanics/tactics backed by a confirmed in-episode outcome.
        # LLM hypotheses remain episode-scoped until visual/objective evidence
        # validates them.
        from .episode_memory import confirmed_lesson_entry_ids
        eligible_ids = confirmed_lesson_entry_ids(self._episode_memory,
            self._confirmed_lesson_provenance)
        lessons = [f"{row['category']}: {row['content']}" for row in
            self._episode_memory if row.get("category") == "TECHNIQUES" and
            row.get("id") in eligible_ids and
            next((proof.get("verified_content") for proof in
                self._confirmed_lesson_provenance if proof.get("entry_id") == row.get("id")),
                None) == row.get("content")]
        scope = getattr(self, "_game_memory_scope", "")
        if scope:
            lessons.extend(f"[game:{scope}] FAILURES: {row['content']}" for row in self._episode_memory
                if row["category"] == "FAILURES" and row["content"] ==
                self._verified_failure_lessons.get(row["id"]))
        if not lessons:
            return
        from .strategic_memory import add_transferable_lessons, load_memory
        prompt_module = prompt_v8 if self.strategic_prompt_variant == "v8" else prompt_v9
        system_prompt = prompt_module.SYSTEM.format(max_words=self._strategic_max_words)
        self._emit_debug_event("gcastarter.strategic_memory",
            {"status": "review_started", "eligible_lessons": len(lessons)})
        try:
            result = await asyncio.to_thread(add_transferable_lessons, self._memory_path,
                lessons, system_prompts=(system_prompt,))
        except Exception as exc:
            self._emit_debug_event("gcastarter.strategic_memory",
                {"status": "failed", "error_type": type(exc).__name__})
            raise
        self._memory_consolidated = True
        self._persistent_memory = await asyncio.to_thread(load_memory, self._memory_path,
            game_scope=scope)
        added = len(result.get("added_lessons", ()))
        self._emit_debug_event("gcastarter.strategic_memory",
            {"status": "updated" if added else "no_new_knowledge",
             "new_lessons_count": added, "word_count": len(self._persistent_memory.split())})

    async def close(self) -> None:
        try:
            await self.finish_episode()
        finally:
            if self.client is not None:
                await self.client.close()

    def _capture_debug_observation(self, observation, *, image_bytes=None) -> None:
        writer = self.debug_dump_writer
        if writer is None:
            return
        try:
            if image_bytes is None:
                writer.capture_observation(observation)
            else:
                writer.capture_observation(observation, image_bytes=image_bytes)
        except Exception:
            writer, self.debug_dump_writer = self.debug_dump_writer, None
            if self.client is not None:
                self.client.debug_writer = None
            self._schedule_debug_writer_close(writer)

    async def decide(self, observation, **_kwargs):
        self._last_observation_time = float(observation.t)
        if self.debug_dump_writer is not None:
            self._capture_debug_observation(observation)
        return await self._decide_native(observation)

    def strategy_controls(self):
        return set(self._gameplay_keys), set(self._gameplay_mouse_buttons)

    def _harvest_strategic_response(self, observation):
        self.strategy.harvest(self, observation)

    def _publish_strategic_scheduler_snapshot(self, observation, *, active_gameplay):
        recovery = (self._strategic_recovery_evidence
            if self.strategic_prompt_variant == "v9" else None)
        if recovery is None:
            self.strategy.publish(self, observation, active=active_gameplay)
        else:
            self.strategy.publish(self, observation, active=active_gameplay, recovery=recovery)
