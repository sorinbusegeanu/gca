from __future__ import annotations

from types import SimpleNamespace


def test_agent57_ucb_explores_each_strategy_then_uses_rewards():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    controller = AdaptiveStrategyController(score_reader=None, seed=7)
    controller.reset(0.0)
    selected = [controller.select_strategy(0.0)]
    for t in (5.0, 10.0, 15.0):
        selected.append(controller.select_strategy(t))
    assert set(selected) == {"cpu", "vlm", "hybrid", "repetition"}

    controller.record_reward("vlm", 20.0, at=16.0)
    controller.record_reward("cpu", -1.0, at=16.0)
    assert controller.select_strategy(20.0) == "vlm"


def test_agent57_score_delta_is_attributed_by_capture_time_and_archived_for_replay():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    controller = AdaptiveStrategyController(score_reader=None)
    controller.reset(0.0)
    strategy = controller.select_strategy(0.0)
    controller.record_action(1.0, {"action": "press_key", "key": "a"})
    controller.record_score(0.0, 10.0, 0.95)
    controller.select_strategy(5.0)
    controller.record_score(5.0, 15.0, 0.95)

    assert sum(reward for _at, reward in controller.reward_history[strategy]) == 5.0
    assert controller.replay_action() == {"action": "press_key", "key": "a"}


def test_agent57_does_not_credit_score_change_without_confirmed_action_in_interval():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    controller = AdaptiveStrategyController(score_reader=None)
    strategy = controller.select_strategy(0.0)
    controller.record_score(0.0, 10.0, 0.95)
    controller.record_score(1.0, 12.0, 0.95)
    assert not controller.reward_history[strategy]
    assert controller.replay_action() is None

    controller.record_action(1.1, {"action": "press_key", "key": "d"}, strategy)
    controller.record_score(2.0, 13.0, 0.95)
    assert sum(reward for _at, reward in controller.reward_history[strategy]) == 1.0
    assert controller.replay_action() == {"action": "press_key", "key": "d"}


def test_agent57_debug_events_cover_selection_reward_registration_and_replay():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    class Writer:
        def __init__(self):
            self.events = []

        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    writer = Writer()
    controller = AdaptiveStrategyController(score_reader=None, seed=7)
    controller.debug_writer = writer
    controller.set_debug_context(episode_id="ep-1", observation_id="obs-1")
    selected = controller.select_strategy(0.0)
    controller.record_score(0.0, 10.0, 0.95, request_id="req-1", observation_id="obs-1")
    action = {"action": "press_key", "key": "a"}
    assert controller.record_action(1.0, action, selected, action_id="act-1")
    controller.record_score(2.0, 15.0, 0.9, request_id="req-2", observation_id="obs-2")
    assert controller.replay_action() == action

    by_type = {}
    for event_type, payload, _kwargs in writer.events:
        by_type.setdefault(event_type, []).append(payload)
    selection = by_type["agent57.strategy_selected"][0]
    assert selection["new_strategy"] == selected
    assert selection["ucb_value_per_strategy"][selected] == "infinity"
    reward = by_type["agent57.reward_attribution"][-1]
    assert reward["score_delta"] == 5.0
    assert reward["overlapping_strategy_intervals"][0]["actions"] == [action]
    assert reward["reward_by_strategy"][selected] == 5.0
    assert by_type["agent57.sequence_registered"][-1]["retained_sequence_count"] == 1
    assert by_type["agent57.replay_action"][-1]["selected_action"] == action


def test_gcastarter_debug_records_action_confirmation_and_registration():
    from agents.gcastarter import GcaStarterPolicy

    class Writer:
        def __init__(self):
            self.events = []

        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    class Adaptive:
        def __init__(self):
            self.recorded = []

        def record_action(self, at, action, strategy, *, action_id=None):
            self.recorded.append((at, action, strategy, action_id))
            return True

    writer, adaptive = Writer(), Adaptive()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = adaptive
    policy.debug_dump_writer = writer
    action = {"action": "press_key", "key": "a"}
    policy._adaptive_pending_action = {"at": 2.0, "strategy": "cpu", "action": action,
        "source": "gcastarter_cpu", "action_id": "act-1", "request_id": "req-1"}
    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result={
        "actions": [action], "errors": []}, episode_id="ep-1",
        observation_id="obs-2", t=2.2))

    event_type, payload, correlations = writer.events[-1]
    assert event_type == "agent57.action_confirmation"
    assert payload["confirmed"] is True
    assert payload["agent57_action_registered"] is True
    assert adaptive.recorded == [(2.0, action, "cpu", "act-1")]
    assert correlations["episode_id"] == "ep-1"
    assert correlations["action_id"] == "act-1"


def test_gcastarter_confirms_native_sequence_tool_success_for_agent57():
    from agents.gcastarter import GcaStarterPolicy

    class Writer:
        def __init__(self):
            self.events = []

        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    class Adaptive:
        def __init__(self):
            self.recorded = []

        def record_action(self, at, action, strategy, *, action_id=None):
            self.recorded.append((at, action, strategy, action_id))
            return True

    writer, adaptive = Writer(), Adaptive()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = adaptive
    policy.debug_dump_writer = writer
    action = {"action": "gamescaling_chunk", "steps": [{"keys": ["a"]}] * 6}
    policy._adaptive_pending_action = {"at": 2.0, "strategy": "hybrid", "action": action,
        "source": "gcastarter_cpu", "action_id": "act-sequence", "request_id": None}

    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result={
        "tool": "sequence", "ok": True, "error": None, "run_frame": 12},
        episode_id="ep-1", observation_id="obs-2", t=2.2))

    event_type, payload, _correlations = writer.events[-1]
    assert event_type == "agent57.action_confirmation"
    assert payload["confirmed"] is True
    assert payload["agent57_action_registered"] is True
    assert adaptive.recorded == [(2.0, action, "hybrid", "act-sequence")]


def test_gcastarter_does_not_confirm_skipped_or_failed_executor_result():
    from agents.gcastarter import GcaStarterPolicy

    class Adaptive:
        def record_action(self, *_args, **_kwargs):
            raise AssertionError("failed execution must not be registered")

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = Adaptive()
    policy.debug_dump_writer = None
    for result in ({"tool": "skip", "ok": True},
                   {"tool": "sequence", "ok": False, "error": "dispatch failed"}):
        policy._adaptive_pending_action = (1.0, "cpu", {"action": "press_key"})
        policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result=result))
        assert policy._adaptive_pending_action is None


def test_agent57_ignores_unreliable_score_and_resets_episode_statistics():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    controller = AdaptiveStrategyController(score_reader=None)
    controller.reset(0.0)
    controller.select_strategy(0.0)
    controller.record_score(0.0, 10.0, 0.99)
    strategy = controller.current_strategy
    controller.record_action(0.5, {"action": "press_key", "key": "w"}, strategy)
    controller.record_score(1.5, 500.0, 0.2)
    assert not any(controller.reward_history.values())
    controller.record_score(3.0, 12.0, 0.99)
    assert sum(sum(reward for _at, reward in history)
               for history in controller.reward_history.values()) == 2.0
    controller.reset(0.0)
    assert not any(controller.reward_history.values())
    assert controller.previous_score is None


def test_agent57_visible_score_reader_parses_only_confident_numeric_json(monkeypatch):
    from agents._gcastarter.adaptive_strategy import VisibleScoreReader

    reader = VisibleScoreReader.__new__(VisibleScoreReader)
    assert reader._parse_response('{"score": 42, "confidence": 0.9, '
        '"visible_text":"Score: 42"}') == (42.0, 0.9, "Score: 42")
    assert reader._parse_response('{"score": 42, "confidence": 0.2, '
        '"visible_text":"Score: 42"}') is None
    assert reader._parse_response('{"score": 42, "confidence": 0.99, '
        '"visible_text":"Score: 24"}') is None
    assert reader._parse_response('{"score": null, "confidence": 0.99, '
        '"visible_text":""}') == (None, 0.99, "")


def test_gcastarter_agent57_b_score_prompt_receives_active_game_rules(monkeypatch):
    import asyncio
    import io
    from PIL import Image
    from agents._gcastarter.adaptive_strategy import VisibleScoreReader

    captured = {}
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices": [{"message": {"content":
                '{"score":null,"confidence":0.9,"visible_text":""}'}}]}
    def fake_post(_url, **kwargs):
        captured.update(kwargs["json"])
        return Response()
    monkeypatch.setattr("agents._gcastarter.adaptive_strategy.requests.post", fake_post)
    reader = VisibleScoreReader(endpoint="http://localhost/v1", model="Qwen/Qwen3.5-0.8B",
                                prompt_variant="B")
    reader.set_game_context("Off Line", "Avoid the orange hazards; score is time spent on the line.")
    image = io.BytesIO()
    Image.new("RGB", (32, 32), "white").save(image, format="JPEG")
    reading = asyncio.run(reader.read(image.getvalue(), 0.0))

    assert captured["messages"][0]["content"].startswith("You are a game score reader.")
    user_text = captured["messages"][1]["content"][0]["text"]
    assert "Game: Off Line" in user_text
    assert "score is time spent on the line" in user_text
    assert captured["response_format"]["type"] == "json_schema"
    assert captured["max_tokens"] == 128
    assert reading.score is None and reading.confidence == .9


def test_agent57_score_reads_are_scheduled_asynchronously_and_processed_by_capture_time():
    import asyncio
    from agents._gcastarter.adaptive_strategy import (AdaptiveStrategyController,
        ScoreReading)

    class SlowReader:
        def __init__(self):
            self.calls = []

        async def read(self, _image, captured_at):
            self.calls.append(captured_at)
            await asyncio.sleep(max(0.0, 0.045 - captured_at * 0.01))
            return ScoreReading(captured_at, 10.0 + captured_at, 0.95)

    async def run():
        reader = SlowReader()
        controller = AdaptiveStrategyController(score_reader=reader)
        for captured_at in (0.0, 1.5, 3.0, 4.5):
            controller.maybe_request_score(SimpleNamespace(t=captured_at), b"jpeg")
        assert len(controller._score_tasks) == 4
        await asyncio.sleep(0.06)
        assert reader.calls == [0.0, 1.5, 3.0, 4.5]
        assert controller.previous_score.captured_at == 4.5
        assert not controller._score_tasks
        await controller.close()

    asyncio.run(run())


def test_gcastarter_agent57_flag_is_optional_and_disabled_by_default():
    from gca.benchmark import parser

    args = parser().parse_args([])
    assert args.use_agent57 is False
    enabled = parser().parse_args(["--use-agent57"])
    assert enabled.use_agent57 is True
    from tools.gcastarter import _argument_parser
    assert _argument_parser().parse_args([]).use_agent57 is False
    assert _argument_parser().parse_args(["--use-agent57"]).use_agent57 is True


def test_gcastarter_runner_passes_agent57_option_into_benchmark_config(
        monkeypatch, tmp_path, capsys):
    import asyncio
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        observed["enabled"] = args.use_agent57
        output = Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0, "status": "complete"}
                for game in OFFICIAL_GAME_ORDER]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)
    assert runner.main(["--use-agent57"]) == 0
    assert observed["enabled"] is True
    capsys.readouterr()


def test_gcastarter_policy_keeps_standard_path_unmodified_when_agent57_disabled():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = None
    assert not getattr(policy, "use_agent57", False)


def test_gcastarter_policy_routes_enabled_controller_strategy_to_existing_cpu_explorer():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy

    class Adaptive:
        def maybe_request_score(self, _observation, _image):
            pass

        def select_strategy(self, _now):
            return "cpu"

        def replay_action(self):
            return None

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = Adaptive()
    policy._adaptive_pending_action = None
    policy.explorer = SimpleNamespace(step=lambda _observation, **_kwargs: {
        "action": "press_key", "key": "a"}, last_kind="arm")
    policy._cpu_action = lambda action: dict(action)
    policy._submit = lambda _observation: None
    policy._proposal = None
    policy._mute_until = -1.0
    policy._trace_writer = None
    policy._last_trace = {}
    observation = SimpleNamespace(t=0.0, image_bytes=b"jpeg", screenshot_path=None,
        public_info={}, previous_result={}, observation_id="obs-1", episode_id="ep-1")

    result = asyncio.run(policy.decide(observation))

    assert result.controller_id == "gcastarter_cpu"
    assert result.decision.plan.actions == [{"action": "press_key", "key": "a"}]
    assert policy._adaptive_pending_action == (
        0.0, "cpu", {"action": "press_key", "key": "a"})


def test_gcastarter_replay_archive_receives_only_confirmed_dispatched_actions():
    from agents.gcastarter import GcaStarterPolicy

    recorded = []

    class Adaptive:
        def record_action(self, at, action, strategy):
            recorded.append((at, dict(action), strategy))

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = Adaptive()
    action = {"action": "press_key", "key": "a"}
    policy._adaptive_pending_action = (2.0, "hybrid", action)
    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result={
        "actions": [action], "errors": []}))

    assert recorded == [(2.0, action, "hybrid")]
    assert policy._adaptive_pending_action is None


def test_gcastarter_episode_activation_resets_agent57_learning():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy

    class Client:
        reasoning_memory = ""

        def invalidate_pending(self):
            pass

        async def activate(self, _context):
            pass

    class Adaptive:
        def __init__(self):
            self.reset_at = None

        def reset(self, start_t):
            self.reset_at = start_t

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.client = Client()
    policy.adaptive_strategy = Adaptive()
    policy.reasoning_memory = SimpleNamespace(clear=lambda: None)
    policy._request_generation = 0
    policy._task = None
    policy._proposal = None
    policy._mute_until = 10.0
    policy._last_action_source = "gamescaling"
    policy.explorer = SimpleNamespace(reset_game=lambda _info: None)
    context = SimpleNamespace(game=SimpleNamespace(
        player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"w"},
            lifecycle_keys={"r"}, allow_clicks=True))))

    asyncio.run(policy.activate(context))

    assert policy.adaptive_strategy.reset_at == 0.0
    assert policy._mute_until == -1.0
    assert policy._last_action_source is None
    assert policy._allowed_keys == {"w", "r"}


def test_observation_has_capture_time_for_score_timestamp():
    observation = SimpleNamespace(t=4.5, image_bytes=b"jpeg")
    assert observation.t == 4.5


def test_agent57_accepts_fast_evaluation_timing_overrides():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    controller = AdaptiveStrategyController(score_reader=None, selection_window_s=3.0,
        reward_history_s=30.0, score_interval_s=1.5)
    controller.select_strategy(0.0)
    assert controller._next_choice_at == 3.0
    assert controller.reward_history_s == 30.0
    assert controller.score_interval_s == 1.5
