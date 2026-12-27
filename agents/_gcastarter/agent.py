"""Standalone GCA Starter gameplay policy implementation."""
from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import Any, Mapping

from agents._gcastarter.cpu import NotebookExplorer
from agents._gcastarter.gameplay import GcaStarterGameplayMixin
from agents._gcastarter.target_navigation import TargetNavigator
from harnesses.cpu.semantic_observer import AsyncVisualSemanticObserver
from harnesses.cpu.tracking import AutonomousObjectTracker


class GcaStarterGameplayPolicy(GcaStarterGameplayMixin):
    """CPU script selection with optional asynchronous strategic proposals."""

    def __init__(self, config: Mapping[str, Any] | None = None):
        config = dict(config or {})
        self.strategic_scripts_enabled = True
        self.cpu_only = bool(config.get("gcastarter_cpu_only", False))
        self.eval_start_restart = bool(config.get("gcastarter_eval_start_restart", False))
        self._ppocr_enabled = bool(config.get("gcastarter_ppocr_enabled", True))
        self._start_restart_eval_limit = int(config.get(
            "gcastarter_eval_start_restart_limit", 5))
        self.backend = "cpu" if self.cpu_only else str(
            config.get("gcastarter_strategic_backend", "codex_app_server"))
        if not self.cpu_only and self.backend not in {"codex_app_server", "gamescaling"}:
            raise ValueError("GCA Starter strategic backend must be codex_app_server or gamescaling")
        self.strategic_prompt_variant = str(
            config.get("gcastarter_strategic_prompt_variant", "v1")).lower()
        if self.strategic_prompt_variant not in {"v1", "v2", "v3", "v4", "v5", "v6", "v7"}:
            raise ValueError("GCA Starter strategic prompt variant must be v1, v2, v3, v4, v5, v6 or v7")
        self._initialize_configuration(config)
        self.strategic_model_id = ("cpu-only" if self.cpu_only else str(
            config.get("gamescaling_model") or
            ("gpt-6-luna" if self.backend == "codex_app_server" else "gamescaling")))
        if self.cpu_only:
            self.client = None
        elif self.backend == "codex_app_server":
            from agents.codex_app_server import CodexAppServerClient
            self.client = CodexAppServerClient(model="gpt-6-luna",
                effort=str(config.get("gcastarter_codex_effort", "medium")),
                timeout_s=float(config.get("gcastarter_codex_timeout_s", 120.0)))
        else:
            from agents.gamescaling import GameScalingProposalClient
            endpoint = (config.get("gamescaling_api_url") or
                os.environ.get("GAMESCALING_API_URL") or os.environ.get("MODEL_API_URL") or
                os.environ.get("MODEL_BASE_URL") or "http://127.0.0.1:8000/v1")
            self.client = GameScalingProposalClient(base_url=str(endpoint),
                model=str(config.get("gamescaling_model") or "gamescaling"),
                api_key=config.get("gamescaling_api_key") or
                    os.environ.get("GAMESCALING_API_KEY") or os.environ.get("MODEL_API_KEY"),
                max_tokens=int(config.get("gamescaling_max_tokens", 512)),
                timeout_s=float(config.get("gamescaling_timeout_s", 30.0)),
                history_len=int(config.get("gamescaling_history_len", 5)),
                reasoning=bool(config.get("gamescaling_reasoning", True)),
                reasoning_effort=config.get("gamescaling_reasoning_effort"),
                strata_prefix_cache=bool(config.get("gcastarter_strata_prefix_cache", False)))
        self.controller_id = self.backend
        self.explorer = NotebookExplorer(seed=int(config.get("gcastarter_explorer_seed", 7)))
        self.target_navigator = TargetNavigator(movement_timeout_s=float(
            config.get("gcastarter_target_movement_timeout_s", 1.5)))
        self._target_visual_tracker = AutonomousObjectTracker(max_objects=24)
        self._target_semantic_observer = AsyncVisualSemanticObserver(interval_s=1.0,
            max_label_age_s=4.0)
        self._target_semantic_labels: dict[str, dict[str, Any]] = {}
        self._context = None
        self._allowed_keys: set[str] = set()
        self._allow_mouse = True
        self._viewport = (1280, 720)
        self._last_trace: dict[str, Any] = {}
        self._metrics: dict[str, Any] = {}
        self._trace_writer = None
        self.debug_dump_enabled = bool(config.get("gcastarter_debug", False))
        self.debug_dump_writer = None
        self._ppocr_service = None
        self._last_action_source = None
        self._reset_episode_state()

    @property
    def trace_writer(self):
        return self._trace_writer

    @trace_writer.setter
    def trace_writer(self, writer):
        self._trace_writer = writer
        if self.client is not None:
            self.client.trace_writer = writer

    @property
    def metrics(self):
        result = dict(self.client.metrics) if self.client is not None else {"model_calls": 0}
        result.update(self._metrics)
        return result

    @property
    def last_trace(self):
        client_trace = dict(self.client.last_trace or {}) if self.client is not None else {}
        return {**client_trace, **self._last_trace}

    def _invalidate_episode_requests(self):
        if self.client is not None:
            self.client.invalidate_pending()
        if getattr(self, "strategic_scripts_enabled", False):
            self._terminalize_strategic_requests("episode ended")
        task, self._strategic_task = self._strategic_task, None
        if task is not None and not task.done():
            task.cancel()
        self._strategic_completed = None
        self._strategic_submission = None
        return task

    def _debug_selected_action(self, observation, action, source: str, reason: str, *,
                               request_id: str | None = None,
                               strategy: str | None = None) -> str | None:
        writer = self.debug_dump_writer
        if writer is None:
            return None
        import uuid
        action_id = uuid.uuid4().hex if action is not None else None
        writer.submit_event("action.proposed", {"source": source, "strategy": strategy,
            "action": action, "accepted": action is not None,
            "rejection_reason": None if action is not None else reason,
            "reason": reason}, elapsed_s=observation.t,
            episode_id=getattr(observation, "episode_id", None),
            observation_id=getattr(observation, "observation_id", None),
            request_id=request_id, action_id=action_id)
        return action_id

    async def activate(self, context) -> None:
        if self._ppocr_service is not None:
            await asyncio.to_thread(self._ppocr_service.flush)
        pending = self._invalidate_episode_requests()
        if pending is not None and self.debug_dump_writer is not None:
            await asyncio.gather(pending, return_exceptions=True)
        self._context = context
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        player_context = getattr(player, "context", None)
        controls = getattr(player, "controls", None)
        self._allowed_keys = {str(key) for key in (
            *(getattr(controls, "allowed_keys", ()) or ()),
            *(getattr(controls, "lifecycle_keys", ()) or ()),
            *(getattr(controls, "start_keys", ()) or ()),
            *(getattr(controls, "restart_keys", ()) or ()),)}
        self.target_navigator.set_allowed_keys(self._allowed_keys)
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        explorer_info = {"controls": str(getattr(player_context, "control_notes", "") or ""),
            "description": str(getattr(game, "game_rules", None) or
                                getattr(game, "description", "") or ""),
            "width": int(getattr(game, "width", 1280) or 1280),
            "height": int(getattr(game, "height", 720) or 720)}
        self.explorer.reset_game(explorer_info)
        if self.debug_dump_enabled:
            from agents._gcastarter.debug_dump import AsyncDebugDumpWriter
            root = Path(os.environ.get("GCA_GGA_TRACE_ROOT", "."))
            run_id = os.environ.get("GCA_GGA_RUN_ID", "episode")
            game_id = str(getattr(game, "game_id", None) or getattr(game, "game_name", None) or "game")
            episode_id = str(getattr(context, "episode_id", None) or f"{run_id}:{game_id}")
            if self.debug_dump_writer is not None:
                self.debug_dump_writer.close()
            self.debug_dump_writer = AsyncDebugDumpWriter(
                root / "gcastarter_debug" / f"{run_id}_{game_id}", episode_id=episode_id)
            if self.client is not None:
                self.client.debug_writer = self.debug_dump_writer
                if self.backend == "codex_app_server":
                    self.client.backend.debug_writer = self.debug_dump_writer
        # PP-OCR remains active for instructions and lifecycle recovery. V6
        # obtains gameplay score, resource and failure measurements itself.
        if self._ppocr_enabled and self._ppocr_service is None:
            from agents._gcastarter.ppocr_service import PPOCRService
            self._ppocr_service = PPOCRService(
                self.debug_dump_writer, root=Path(__file__).resolve().parents[2],
                trace_writer=self._trace_writer,
                score_callback=None,
                lifecycle_callback=self._receive_lifecycle_result,
                indicator_callback=None,
                text_callback=None,
                enable_gameplay_measurements=False)
            try:
                device = await asyncio.to_thread(
                    self._ppocr_service.wait_until_ready)
            except Exception:
                failed_worker, self._ppocr_service = self._ppocr_service, None
                await asyncio.to_thread(failed_worker.close)
                raise
            if device == "unknown":
                from agents._gcastarter.ppocr_service import _LOGGER
                _LOGGER.warning("PP-OCR worker is ready but did not report its inference device")
        elif self._ppocr_enabled:
            await asyncio.to_thread(self._ppocr_service.update_sinks,
                self.debug_dump_writer,
                self._trace_writer)
            await asyncio.to_thread(self._ppocr_service.wait_until_ready)
        elif self._ppocr_service is not None:
            await asyncio.to_thread(self._ppocr_service.close)
            self._ppocr_service = None
        if self.client is not None:
            await self.client.activate(context, system_prompt=self._strategic_system_prompt())
        self._activate_episode(context, game, player_context)

    async def finish_episode(self) -> None:
        await self._stop_strategic_background_work()
        recovery = getattr(self, "_lifecycle_recovery", None)
        if isinstance(recovery, dict) and self._trace_writer is not None:
            self._trace_writer.emit("gcastarter.start_restart", {
                "phase": "recovery_unconfirmed", "kind": recovery.get("kind"),
                "recovery_id": recovery.get("recovery_id"),
                "reason": "episode ended before active gameplay was confirmed"},
                elapsed_s=float(getattr(self, "_lifecycle_last_elapsed_s", 0.0)))
            self._lifecycle_recovery = None
        evaluator = getattr(self, "_start_restart_eval", None)
        if evaluator is not None:
            record = evaluator.finish(elapsed_s=getattr(
                self, "_start_restart_eval_last_elapsed", 0.0))
            if record is not None and self._trace_writer is not None:
                self._trace_writer.emit("gcastarter.start_restart_eval", {
                    "phase": "opportunity_evaluated", **record},
                    elapsed_s=float(self._start_restart_eval_last_elapsed))
        self._invalidate_episode_requests()
        if self._ppocr_service is not None:
            await asyncio.to_thread(self._ppocr_service.flush)
        temporary = getattr(self, "_strategic_temp", None)
        if temporary is not None:
            temporary.cleanup()
            self._strategic_temp = None
        if self.debug_dump_writer is not None:
            writer, self.debug_dump_writer = self.debug_dump_writer, None
            await asyncio.to_thread(writer.close)
            if self.client is not None:
                self.client.debug_writer = None

    async def close(self) -> None:
        await self.finish_episode()
        ocr_worker, self._ppocr_service = self._ppocr_service, None
        if ocr_worker is not None:
            await asyncio.to_thread(ocr_worker.close)
        if self.client is not None:
            await self.client.close()

    async def decide(self, observation, **_kwargs):
        if self._ppocr_service is not None:
            self._ppocr_service.raise_if_failed()
        return await self._decide_script(observation)
