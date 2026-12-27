"""Standalone GCA Starter gameplay policy implementation."""
from __future__ import annotations

import asyncio
import os
from pathlib import Path
from typing import Any, Mapping

from agents._gcav4.cpu import NotebookExplorer
from agents._gcav4.gameplay import GcaStarterGameplayMixin
from hashlib import blake2s
import json

from .behaviour import BehaviourController, combine_scores
from .prompt_v8 import SYSTEM
from .strategy import Strategy


class GcaV4Policy(GcaStarterGameplayMixin):
    """CPU script selection with optional asynchronous strategic proposals."""

    def __init__(self, config: Mapping[str, Any] | None = None):
        config = dict(config or {})
        self.strategic_scripts_enabled = True
        backend = str(config.get("gcastarter_strategic_backend",
                                 config.get("gcastarter_backend", "gamescaling")))
        self.cpu_only = bool(config.get("gcastarter_cpu_only", False)) or backend == "cpu"
        self.eval_start_restart = bool(config.get("gcastarter_eval_start_restart", False))
        self._ppocr_enabled = bool(config.get("gcastarter_ppocr_enabled", True))
        self._start_restart_eval_limit = int(config.get(
            "gcastarter_eval_start_restart_limit", 5))
        self.backend = "cpu" if self.cpu_only else backend
        if not self.cpu_only and self.backend not in {"codex_app_server", "gamescaling"}:
            raise ValueError("GCA Starter strategic backend must be codex_app_server or gamescaling")
        self.strategic_prompt_variant = "v8"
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
        self.strategy = Strategy()
        self.behaviour = BehaviourController()
        self.explorer.behaviour_choice = self._rank_behaviours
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
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        explorer_info = {"controls": str(getattr(player_context, "control_notes", "") or ""),
            "description": str(getattr(game, "game_rules", None) or
                                getattr(game, "description", "") or ""),
            "width": int(getattr(game, "width", 1280) or 1280),
            "height": int(getattr(game, "height", 720) or 720)}
        self.explorer.reset_game(explorer_info)
        if self.debug_dump_enabled:
            from agents._gcav4.debug_dump import AsyncDebugDumpWriter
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
            from agents._gcav4.ppocr_service import PPOCRService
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
                from agents._gcav4.ppocr_service import _LOGGER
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
        await self.strategy.close(self)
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

    def _reset_episode_state(self):
        super()._reset_episode_state()
        self.strategy = Strategy()
        self.behaviour = BehaviourController()
        self._guided_variant = None

    async def _cancel_strategic_inference_for_context_reset(self):
        await self.strategy.close(self)
        self.strategy = Strategy()
        self.behaviour = BehaviourController()

    def _strategic_system_prompt(self):
        return SYSTEM

    def strategy_controls(self):
        keys = self._allowed_keys - self._lifecycle_keys
        return keys, {"left", "right", "middle"} if self._allow_mouse else set()

    def _harvest_strategic_response(self, observation):
        self.strategy.harvest(self, observation)

    def _publish_strategic_scheduler_snapshot(self, observation, *, active_gameplay):
        self.strategy.submit(self, observation, active=active_gameplay)

    def _update_cpu_strategic_context(self):
        # Prompt V8 guidance is applied only by the blended action scorer.
        pass

    def _observe_behaviour(self, observation, image, previous, physical, active):
        self._guided_variant = None
        self._behaviour_kinds = ()
        self._behaviour_observation = observation
        if not active:
            self.behaviour.pending = None
            return
        step = previous.get("step") if previous else None
        outcome = self.behaviour.observe(image, float(observation.t),
                                         previous_step=step, physical=physical)
        if outcome is not None:
            self._behaviour_event("outcome", **outcome)

    def _behaviour_event(self, state, **details):
        observation = self._behaviour_observation
        self._emit_debug_event("gca_v4.behaviour", {
            "state": state, "source_observation_id": observation.observation_id,
            "source_timestamp_s": float(observation.t),
            "strategy_pending": self.strategy.inflight is not None, **details})

    def _rank_behaviours(self, scores):
        self._guided_variant = None
        self._behaviour_kinds = ()
        controller = self.behaviour
        baseline = max(scores, key=scores.get)
        if controller.strategy is None:
            self._behaviour_event("exploring", action=baseline)
            return baseline
        targets = controller.targets()
        steps = self._script_library.scripts
        candidates = {}
        behaviour_scores = {}
        confidence = 0.0
        for arm in scores:
            script = steps.get(arm[1]) if arm[0] == "script" else None
            step = script["steps"][0] if script and len(script["steps"]) == 1 else None
            if step is None:
                behaviour_scores[arm] = 0.0
                continue
            proposed, score, quality, kinds = controller.evaluate(step, targets)
            candidates[arm] = (step, proposed, kinds)
            behaviour_scores[arm] = score
            confidence = max(confidence, quality)
        if controller.settling:
            return baseline
        weight = 2.4 * confidence
        selected = combine_scores(scores, behaviour_scores, weight)
        if selected not in candidates:
            return selected
        step, variant, kinds = candidates[selected]
        changed = variant != step
        if changed and kinds and behaviour_scores[selected] > 0:
            # Reuse deterministic native action arms across equivalent aim points.
            if variant.get("mouse_position") is not None:
                variant["mouse_position"] = [round(value * 64) / 64
                                             for value in variant["mouse_position"]]
            digest = blake2s(json.dumps(variant, sort_keys=True).encode(), digest_size=8).hexdigest()
            try:
                self._guided_variant = self._script_library.register_cpu_script({
                    "script_id": f"v4-action-{digest}", "steps": [variant]})
            except ValueError:
                selected = baseline
                kinds = ()
        influenced = selected != baseline or self._guided_variant is not None
        self._behaviour_kinds = kinds if influenced else ()
        self._behaviour_event("guided" if influenced else "exploring",
            player_located=controller.player is not None,
            player_position=controller.player.point if controller.player else None,
            target_located=bool(targets), targets=[{"kind": kind, "id": obj.id,
                "point": obj.point} for kind, _, obj in targets],
            action=selected, ucb_action=baseline, guidance_weight=weight,
            behaviours=kinds, behaviour_score=behaviour_scores[selected])
        return selected

    def _guided_dispatch(self, chosen, step):
        if chosen and self.behaviour.strategy is not None and not self.behaviour.pending:
            self.behaviour.dispatched(step, getattr(self, "_behaviour_kinds", ()))
