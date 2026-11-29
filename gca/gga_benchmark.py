"""Run the GGA public practice games through the shared V0 VLM player."""

from __future__ import annotations

import asyncio
import contextlib
import json
import math
import shutil
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from env.action_executor import ActionExecutor
from env.browser_manager import BrowserConfig, BrowserGameManager
from env.game_launcher import GameLauncher
from harnesses.base import (
    ActionOutcome,
    HarnessContext,
    HarnessObservation,
    ObservationFrame,
    PublicTaskInstructions,
)
from harnesses.vlm import VLMConfig, VLMHarness

from .benchmark import _model_profile, _slug
from .gga import (
    GGA_DECISION_INTERVAL_S,
    GGA_DECISION_LIMIT_S,
    GGA_DEFAULT_DURATION_S,
    OFFICIAL_GAME_ORDER,
    aggregate_gga_scores,
    game_seed,
    load_practice_games,
    next_decision_boundary,
    normalize_gga_score,
)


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
    // The public Go/WASM build exposes neither the battle clock nor a score
    // reader. Episode elapsed time is not a valid proxy: PLAY can be delayed and
    // a battle can end before the episode. Leave it unscored rather than invent
    // an evaluator value.
    return null;
  }
  return null;
}"""


def _write_jsonl(path: Path, event: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, allow_nan=False) + "\n")


def _prepare_game_directory(game_id: str, source: Path) -> Path:
    """Serve a patched copy only where a public bundle exposes a useful closure."""
    if game_id != "asteroid_capitalist":
        return source
    target = Path(__file__).resolve().parents[1] / ".cache" / "gga_runtime" / game_id
    target.parent.mkdir(parents=True, exist_ok=True)
    app = source / "app.js"
    original = app.read_text(encoding="utf-8")
    anchor = "x.game=Et,x.app=Ct"
    if original.count(anchor) != 1:
        raise RuntimeError("Asteroid Capitalist score hook no longer matches the pinned app.js build")
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
    patched = original.replace(anchor, anchor + ",globalThis.__gcaAsteroidState=x", 1)
    (target / "app.js").write_text(patched, encoding="utf-8")
    return target


def _game_context(game, seed: int, action_contract) -> HarnessContext:
    controls = RoleControls(
        allowed_keys={
            "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "w", "a", "s", "d",
            "Space", "Enter", "Escape", "r", "q", "e", "f",
        },
        hold_duration=0.2,
        allow_clicks=True,
    )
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


async def _sample_frames(
    manager: BrowserGameManager,
    *,
    started: float,
    output: Path,
    counter: list[int],
    result: deque[tuple[float, Path]],
    stop: asyncio.Event,
) -> None:
    while not stop.is_set():
        # Preserve a compact frame strip across long model calls. At one frame per
        # second the eight-frame cap spans typical GPT response latency without
        # accumulating thousands of duplicate intermediate screenshots.
        await asyncio.sleep(1.0)
        if stop.is_set() or manager.page is None:
            break
        try:
            path = await manager.capture_screenshot(f"gga_frame_{counter[0]:08d}.png")
            target = output / "frames" / f"frame_{counter[0]:08d}.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            result.append((time.monotonic() - started, target))
            counter[0] += 1
        except Exception:
            # A missed history sample does not end gameplay; the next current image
            # remains the authoritative observation.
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
            if best[0] is None or (current < best[0] if game.direction == "minimize" else current > best[0]):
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


async def _release_inputs(executor: ActionExecutor) -> None:
    await executor.release_all_inputs()


async def _execute_program(executor: ActionExecutor, actions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    for action in actions:
        try:
            await executor.execute(action)
        except Exception as exc:
            return [{"action": action, "reason": f"{type(exc).__name__}: {exc}"}]
    return []


async def _replace_program(
    executor: ActionExecutor,
    manager: BrowserGameManager,
    running: asyncio.Task | None,
    actions: list[dict[str, Any]],
) -> asyncio.Task | None:
    if not actions:
        return running
    if running is not None and not running.done():
        running.cancel()
        with contextlib.suppress(asyncio.CancelledError, Exception):
            await running
    await _release_inputs(executor)
    return asyncio.create_task(_execute_program(executor, actions))


async def _run_game(
    *,
    game,
    harness: VLMHarness,
    seed: int,
    duration_s: float,
    output: Path,
    run_id: str,
    game_index: int,
) -> dict[str, Any]:
    episode_id = f"{run_id}_{game.game_id}"
    episode_dir = output / "episodes" / episode_id
    episode_dir.mkdir(parents=True, exist_ok=True)
    (episode_dir / "inputs.jsonl").touch()
    video_dir = episode_dir / "video_tmp"
    video_dir.mkdir()
    served_dir = _prepare_game_directory(game.game_id, game.directory)
    launcher = GameLauncher(
        game_name=served_dir.name,
        base_dir=served_dir.parent,
    )
    manager: BrowserGameManager | None = None
    executor: ActionExecutor | None = None
    program: asyncio.Task | None = None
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
    action_failures = 0
    action_reply_at: float | None = None
    last_decision_at: float | None = None
    program_started_at: float | None = None
    program_duration_s = 0.0
    held_buttons: set[str] = set()
    pointer: list[float] | None = None
    previous_result: dict[str, Any] | None = None
    frames: deque[tuple[float, Path]] = deque(maxlen=8)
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
            record_video_dir=video_dir,
            record_video_size=(game.width, game.height),
        ))
        await manager.start(wait_actionable=False)
        if manager.page is None:
            raise RuntimeError("browser page did not start")
        video_obj = manager.page.video
        await manager.page.evaluate("() => { try { window.focus(); document.body.focus(); } catch (_) {} }")
        started = time.monotonic()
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
        context = _game_context(game, seed, harness.action_contract)
        await harness.reset(context, preserve_history=game_index > 0)
        def record_input(event: dict[str, Any]) -> None:
            nonlocal action_reply_at, pointer
            _write_jsonl(episode_dir / "inputs.jsonl", {
                "t": round(time.monotonic() - started, 6), **event,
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
                action_latency.append(round(max(0.0, time.monotonic() - action_reply_at), 6))
                action_reply_at = None

        executor = ActionExecutor(
            manager.page, RoleControls(allow_clicks=True), on_input=record_input
        )
        trace_path = episode_dir / "decisions.jsonl"
        observation_path = episode_dir / "observations.jsonl"

        while time.monotonic() - started < duration_s:
            await _until_boundary(started)
            if program is not None and program.done() and not program.cancelled():
                try:
                    completed_errors = program.result()
                except Exception as exc:
                    completed_errors = [{"reason": f"{type(exc).__name__}: {exc}"}]
                if completed_errors:
                    action_failures += len(completed_errors)
                    previous_result = {
                        **(previous_result or {}),
                        "errors": completed_errors,
                    }
            remaining = max(0.0, duration_s - (time.monotonic() - started))
            capture_start = time.monotonic()
            shot = await manager.capture_screenshot(f"gga_obs_{observations:06d}.png")
            saved_shot = episode_dir / "observations" / f"observation_{observations:06d}.png"
            saved_shot.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(shot, saved_shot)
            # VLMHarness owns and deletes its screenshot history as it trims the
            # context. Give it a separate working copy so persisted observations
            # remain complete and reviewable after a long sequential run.
            agent_shot = episode_dir / "agent_observations" / saved_shot.name
            agent_shot.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(saved_shot, agent_shot)
            obs_t = time.monotonic() - started
            observation_latency.append(time.monotonic() - capture_start)
            observation = HarnessObservation(
                step_index=decisions,
                t=obs_t,
                screenshot_path=agent_shot,
                previous_result=previous_result,
                remaining_s=remaining,
                episode_id=episode_id,
                observation_id=f"{episode_id}:{observations}",
                captured_at_monotonic_s=time.monotonic(),
                action_outcome=ActionOutcome.from_result(previous_result),
                frame_history=tuple((t, path) for t, path in frames if path != saved_shot),
                recent_observations=tuple(
                    ObservationFrame(t=frame_t, screenshot_path=path)
                    for frame_t, path in frames if path != saved_shot
                ),
                public_info={
                    "fps": 20,
                    "grid_frames": 4,
                    "watchdog_frames": 2,
                    "max_keys": 8,
                    "max_steps": 200,
                    "width": game.width,
                    "height": game.height,
                },
                held_state={
                    "keys": sorted(executor._pressed_keys),
                    "buttons": sorted(held_buttons),
                    "pointer": pointer,
                },
                program_left_s=(
                    max(0.0, program_duration_s - (time.monotonic() - program_started_at))
                    if program_started_at is not None and program is not None and not program.done()
                    else 0.0
                ),
                last_action=previous_result or {},
                frame_number=round(obs_t * 20),
            )
            observations += 1
            _write_jsonl(observation_path, {
                "step": observations - 1,
                "elapsed_s": round(obs_t, 4),
                "remaining_s": round(remaining, 4),
                "screenshot": str(saved_shot.relative_to(episode_dir)),
                "history_frames": len(observation.frame_history),
            })

            stop_sampling = asyncio.Event()
            sampler = asyncio.create_task(_sample_frames(
                manager, started=started, output=episode_dir,
                counter=frame_counter, result=frames, stop=stop_sampling,
            ))
            call_started = time.monotonic()
            try:
                decision = await asyncio.wait_for(
                    harness.step(observation), timeout=GGA_DECISION_LIMIT_S
                )
            except asyncio.TimeoutError:
                stop_sampling.set()
                await sampler
                previous_result = {"errors": [{"reason": "official 90 second decision deadline exceeded"}]}
                decisions += 1
                _write_jsonl(trace_path, {
                    "step": decisions - 1,
                    "elapsed_s": round(obs_t, 4),
                    "inference_latency_s": time.monotonic() - call_started,
                    "timeout": True,
                    "action": None,
                })
                break
            finally:
                stop_sampling.set()
                await sampler
            inference_s = time.monotonic() - call_started
            inference.append(inference_s)
            decisions += 1
            if decision.usage:
                for key, value in decision.usage.items():
                    if isinstance(value, (int, float)) and not isinstance(value, bool):
                        usage[key] = usage.get(key, 0) + int(value)
            action = decision.plan.actions[0] if decision.plan.actions else None
            _write_jsonl(trace_path, {
                "step": decisions - 1,
                "elapsed_s": round(obs_t, 4),
                "inference_latency_s": round(inference_s, 6),
                "action": action,
                "usage": decision.usage,
                "previous_action_result": previous_result,
                "finish_reason": decision.finish_reason,
                "thinking": decision.thinking,
            })
            if decision.stop or decision.report:
                # GGA episodes run for their fixed real-time budget. The V0
                # reporting/stop affordance is not an episode-termination action
                # in this environment, so interpret it as a skip and keep the
                # current input program alive.
                previous_result = {"actions": [], "errors": []}
                continue
            if time.monotonic() - started >= duration_s:
                break
            await _until_boundary(started)
            if decision.plan.actions:
                action_reply_at = time.monotonic()
                program = await _replace_program(executor, manager, program, decision.plan.actions)
                held_buttons.clear()
                program_started_at = time.monotonic()
                program_duration_s = sum(
                    float(action.get("duration", 0.05 if action.get("action") in {"click", "press_key", "press_keys"} else 0.2))
                    for action in decision.plan.actions
                    if isinstance(action, dict)
                )
                previous_result = {"actions": decision.plan.actions, "errors": []}
            elif not decision.plan.actions:
                # Empty response corresponds to the official `skip` action: leave the
                # currently running input program untouched.
                previous_result = {"actions": [], "errors": []}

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
            if program is not None and not program.done():
                program.cancel()
                with contextlib.suppress(asyncio.CancelledError, Exception):
                    await program
            await _release_inputs(executor)
        normalized = None if raw_best is None else normalize_gga_score(
            raw_best, game.reference, game.direction, game.floor
        )
        return {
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
            "model_calls": decisions,
            "action_failures": action_failures,
            "tokens": usage,
            "latency_s": {
                "observation_mean": _mean(observation_latency),
                "inference_mean": _mean(inference),
                "inference_p95": _percentile(inference, 0.95),
                "action_mean": _mean(action_latency),
            },
            "artifacts": {
                "directory": str(episode_dir),
                "observations": str(observation_path),
                "decisions": str(trace_path),
                "inputs": str(episode_dir / "inputs.jsonl"),
                "states": str(episode_dir / "states.jsonl"),
                "video": str(episode_dir / "video.webm"),
                "observation_images": str(episode_dir / "observations"),
                "history_images": str(episode_dir / "frames"),
            },
        }
    finally:
        if stop_score_sampling is not None:
            stop_score_sampling.set()
        if score_sampler is not None:
            with contextlib.suppress(Exception):
                await score_sampler
        if program is not None and not program.done():
            program.cancel()
            with contextlib.suppress(asyncio.CancelledError, Exception):
                await program
        if executor is not None and manager is not None:
            with contextlib.suppress(Exception):
                await _release_inputs(executor)
        if manager is not None:
            await manager.close()
        launcher.stop()
        if video_obj is not None:
            with contextlib.suppress(Exception):
                video_path = Path(await video_obj.path())
                if video_path.is_file():
                    shutil.move(video_path, episode_dir / "video.webm")
        with contextlib.suppress(OSError):
            shutil.rmtree(video_dir)


def _mean(values: list[float]) -> float | None:
    return round(sum(values) / len(values), 6) if values else None


def _percentile(values: list[float], fraction: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return round(ordered[min(len(ordered) - 1, math.ceil(len(ordered) * fraction) - 1)], 6)


async def run_gga_benchmark(args) -> int:
    games = load_practice_games()
    selected_ids = tuple(value.strip() for value in (args.games or ",".join(OFFICIAL_GAME_ORDER)).split(",") if value.strip())
    unknown = set(selected_ids) - games.keys()
    if unknown:
        raise SystemExit(f"Unknown GGA practice games: {', '.join(sorted(unknown))}")
    selected_ids = tuple(game_id for game_id in OFFICIAL_GAME_ORDER if game_id in selected_ids)
    duration_s = float(args.duration_s or GGA_DEFAULT_DURATION_S)
    run_count = int(args.runs or 1)
    base_seed = int(args.seed)
    run_id = _slug(args.run_id) if args.run_id else datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output = (args.output or Path("data/experiments/V1") / run_id).resolve()
    if args.dry_run:
        print(json.dumps({
            "suite": "gga-practice",
            "games": list(selected_ids),
            "duration_s_per_game": duration_s,
            "runs": run_count,
            "seed": base_seed,
            "model": args.model,
            "reasoning_effort": args.reasoning_effort,
            "output": str(output),
        }, indent=2))
        return 0
    if output.exists() and any(output.iterdir()):
        raise SystemExit(f"Output directory already contains a run: {output}")
    output.mkdir(parents=True, exist_ok=True)
    profile = _model_profile(args.model, args.reasoning_effort)
    config = {
        "suite": "GGA public practice",
        "run_id": run_id,
        "games": list(selected_ids),
        "duration_s_per_game": duration_s,
        "runs": run_count,
        "seed": base_seed,
        "model": args.model,
        "backend": "authenticated Codex CLI",
        "reasoning_effort": args.reasoning_effort,
        "history_steps": args.history_steps,
        "history_images": args.history_images,
        "official_api_version": "1.3",
        "official_fps": 20,
        "official_decision_interval_s": GGA_DECISION_INTERVAL_S,
        "official_decision_deadline_s": GGA_DECISION_LIMIT_S,
        "inference_mode": "realtime",
        "score_source": "local evaluator-only state readers; official game readers withheld",
    }
    (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    all_runs: list[dict[str, Any]] = []
    for run_index in range(run_count):
        current_seed = base_seed + run_index
        current_run_id = f"{run_id}_r{run_index + 1:02d}"
        harness = VLMHarness(
            model_id=str(profile),
            config=VLMConfig(history_steps=args.history_steps, images_max=args.history_images),
        )
        game_results = []
        for index, game_id in enumerate(selected_ids):
            game = games[game_id]
            seed = game_seed(current_seed, game_id)
            try:
                result = await _run_game(
                    game=game,
                    harness=harness,
                    seed=seed,
                    duration_s=duration_s,
                    output=output,
                    run_id=current_run_id,
                    game_index=index,
                )
            except Exception as exc:
                result = {
                    "game_id": game_id,
                    "title": game.title,
                    "status": "error",
                    "error": f"{type(exc).__name__}: {exc}",
                    "normalized_score": None,
                    "model_calls": 0,
                    "tokens": {},
                }
            game_results.append(result)
            print(f"[{run_index + 1}/{run_count}] {game_id}: {result.get('status')} score={result.get('normalized_score')}", flush=True)
        with contextlib.suppress(Exception):
            await harness.close()
        run_score = aggregate_gga_scores({row["game_id"]: row.get("normalized_score") for row in game_results})
        all_runs.append({"run_id": current_run_id, "seed": current_seed, "aggregate_score": run_score, "games": game_results})
    results = {
        "schema_version": 1,
        "status": "complete" if all(
            len(run["games"]) == len(selected_ids)
            and all(row.get("status") == "complete" and not row.get("score_estimated") for row in run["games"])
            for run in all_runs
        ) else "partial",
        "config": config,
        "runs": all_runs,
        "aggregate_score": _mean([run["aggregate_score"] for run in all_runs if run["aggregate_score"] is not None]),
    }
    (output / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    lines = [
        "# GGA Practice Benchmark Results", "",
        f"- Status: `{results['status']}`",
        f"- Model: `{args.model}` via authenticated Codex CLI ({args.reasoning_effort})",
        f"- Duration per game: `{duration_s:g}` seconds",
        f"- Runs / base seed: `{run_count}` / `{base_seed}`",
        f"- Aggregate normalized score: `{results['aggregate_score']}` (0–1)",
        "- Scores use the official reference normalization, with local evaluator readers.", "",
        "| Run | Game | Status | Raw score | Normalized | Calls | Inference mean (s) | Score reader |",
        "|---|---|---|---:|---:|---:|---:|---|",
    ]
    for run in all_runs:
        for row in run["games"]:
            latency = (row.get("latency_s") or {}).get("inference_mean")
            lines.append(
                f"| {run['run_id']} | {row['game_id']} | {row.get('status')} | {row.get('raw_score')} | "
                f"{row.get('normalized_score')} | {row.get('model_calls', 0)} | {latency} | {row.get('score_reader', '—')} |"
            )
    (output / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "aggregate_score": results["aggregate_score"], "output": str(output)}, indent=2))
    return 0 if results["status"] == "complete" else 2


__all__ = ["run_gga_benchmark"]
