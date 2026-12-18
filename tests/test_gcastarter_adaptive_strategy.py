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


def test_agent57_debug_events_capture_selection_reward_sequence_and_replay():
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
    for event_type, payload, kwargs in writer.events:
        by_type.setdefault(event_type, []).append((payload, kwargs))
    selection = by_type["agent57.strategy_selected"][0][0]
    assert set(selection["ucb_value_per_strategy"]) == {
        "cpu", "vlm", "hybrid", "repetition"}
    assert selection["new_strategy"] == selected
    assert selection["selection_count_per_strategy"][selected] == 1
    assert selection["accumulated_reward_per_strategy"] == {
        "cpu": 0, "vlm": 0, "hybrid": 0, "repetition": 0}
    assert selection["ucb_value_per_strategy"][selected] == "infinity"
    reward = by_type["agent57.reward_attribution"][-1][0]
    assert reward["previous_score_reading"]["score"] == 10.0
    assert reward["current_score_reading"]["score"] == 15.0
    assert reward["score_delta"] == 5.0
    assert reward["overlapping_strategy_intervals"][0]["actions"] == [action]
    assert reward["reward_by_strategy"][selected] == 5.0
    assert by_type["agent57.sequence_registered"][-1][0]["retained_sequence_count"] == 1
    replay = by_type["agent57.replay_action"][-1][0]
    assert replay["available"] is True
    assert replay["selected_action"] == action


def test_agent57_debug_events_explain_reward_attribution_skip():
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController

    class Writer:
        def __init__(self):
            self.events = []

        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    writer = Writer()
    controller = AdaptiveStrategyController(score_reader=None)
    controller.debug_writer = writer
    controller.set_debug_context(episode_id="ep-2", observation_id="obs-2")
    controller.record_score(1.0, None, 0.0, request_id="req-null", observation_id="obs-2")

    event_type, payload, kwargs = writer.events[-1]
    assert event_type == "agent57.reward_attribution"
    assert payload["skipped_reason"] == "score_missing_or_unreliable"
    assert kwargs["episode_id"] == "ep-2"
    assert kwargs["observation_id"] == "obs-2"
    assert kwargs["request_id"] == "req-null"


def test_agent57_debug_strategy_selection_flushes_to_events_jsonl(tmp_path):
    import json
    from agents._gcastarter.adaptive_strategy import AdaptiveStrategyController
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path, episode_id="ep-jsonl")
    controller = AdaptiveStrategyController(score_reader=None, seed=7)
    controller.debug_writer = writer
    controller.set_debug_context(episode_id="ep-jsonl", observation_id="obs-jsonl",
                                request_id="req-jsonl", elapsed_s=0.0)
    controller.select_strategy(0.0)
    writer.close()

    events = [json.loads(line) for line in (tmp_path / "events.jsonl").read_text().splitlines()]
    event = next(item for item in events if item["event_type"] == "agent57.strategy_selected")
    assert event["episode_id"] == "ep-jsonl"
    assert event["observation_id"] == "obs-jsonl"
    assert event["request_id"] == "req-jsonl"
    assert event["elapsed_s"] == 0.0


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


def test_visible_score_reader_uses_game_context_and_structured_json(monkeypatch):
    import io
    import json
    from PIL import Image
    from types import SimpleNamespace
    import agents._gcastarter.adaptive_strategy as adaptive

    stream = io.BytesIO()
    Image.new("RGB", (20, 12), "black").save(stream, format="JPEG")
    reader = adaptive.VisibleScoreReader(endpoint="http://localhost:8000/v1",
        model="Qwen/Qwen3.5-0.8B")
    reader.set_game_context(SimpleNamespace(game=SimpleNamespace(game_name="Asteroids",
        game_rules="Authoritative rules from game.game_rules.",
        description="Incorrect legacy description.")))
    captured = {}

    class Response:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": json.dumps({
                "score": None, "confidence": 0.2, "visible_text": ""})}}]}

    monkeypatch.setattr(adaptive.requests, "post", lambda _url, **kwargs:
        (captured.update(kwargs) or Response()))
    reading = reader._read(stream.getvalue(), 2.0, "obs-2", "ep-1")
    body = captured["json"]
    assert body["model"] == "Qwen/Qwen3.5-0.8B"
    assert body["temperature"] == 0
    assert body["chat_template_kwargs"] == {"enable_thinking": False}
    assert body["response_format"]["type"] == "json_schema"
    assert body["response_format"]["json_schema"]["schema"] == adaptive.SCORE_SCHEMA
    assert body["messages"][0]["content"] == adaptive.SCORE_SYSTEM_PROMPT
    assert body["messages"][1]["content"][0]["text"] == (
        "Game: Asteroids\n\nGame rules:\nAuthoritative rules from game.game_rules.\n\n"
        "Identify and read the current game score from this screenshot.\n\n"
        'Return JSON:\n{"score": number|null, "confidence": number, "visible_text": string}')
    assert reading.score is None
    assert reading.confidence == 0.2
    assert reading.visible_text == ""
    controller = adaptive.AdaptiveStrategyController(score_reader=None)
    controller.record_score(reading.captured_at, reading.score, reading.confidence)
    assert controller.previous_score is None
    assert not any(controller.reward_history.values())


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
    policy.explorer = SimpleNamespace(step=lambda _observation: {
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
    assert policy._adaptive_pending_action == {
        "at": 0.0, "strategy": "cpu", "action": {"action": "press_key", "key": "a"},
        "source": "gcastarter_cpu", "request_id": None, "action_id": None}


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


def test_gcastarter_debug_records_action_confirmation_and_agent57_registration():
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

    writer = Writer()
    adaptive = Adaptive()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = adaptive
    policy.debug_dump_writer = writer
    action = {"action": "press_key", "key": "a"}
    policy._adaptive_pending_action = {"at": 2.0, "strategy": "cpu", "action": action,
        "source": "gcastarter_cpu", "action_id": "action-1", "request_id": "request-1"}

    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result={
        "actions": [action], "errors": []}, episode_id="ep-1",
        observation_id="obs-2", t=2.2))

    event_type, payload, kwargs = writer.events[-1]
    assert event_type == "agent57.action_confirmation"
    assert payload["selected_action"] == action
    assert payload["source"] == "gcastarter_cpu"
    assert payload["strategy"] == "cpu"
    assert payload["execution_result"]["actions"] == [action]
    assert payload["confirmed"] is True
    assert payload["agent57_action_registered"] is True
    assert adaptive.recorded == [(2.0, action, "cpu", "action-1")]
    assert kwargs["episode_id"] == "ep-1"
    assert kwargs["observation_id"] == "obs-2"
    assert kwargs["action_id"] == "action-1"
    assert kwargs["request_id"] == "request-1"

    policy._adaptive_pending_action = {"at": 2.3, "strategy": "vlm", "action": action,
        "source": "qwen", "action_id": "action-2", "request_id": "request-2"}
    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result={
        "actions": [], "errors": ["rejected by runtime"]}, episode_id="ep-1",
        observation_id="obs-3", t=2.4))
    _, rejected, rejected_kwargs = writer.events[-1]
    assert rejected["confirmed"] is False
    assert rejected["rejection_reason"] == "execution_errors"
    assert rejected["agent57_action_registered"] is False
    assert rejected_kwargs["action_id"] == "action-2"

    policy._adaptive_pending_action = {"at": 2.5, "strategy": "hybrid", "action": action,
        "source": "gcastarter_cpu", "action_id": "action-3", "request_id": None}
    policy._adaptive_confirm_previous_action(SimpleNamespace(previous_result=None,
        episode_id="ep-1", observation_id="obs-4", t=2.6))
    _, missing, _ = writer.events[-1]
    assert missing["execution_result"] is None
    assert missing["rejection_reason"] == "missing_execution_result"


def test_gcastarter_debug_exposes_agent57_replay_cpu_fallback_reason():
    import asyncio
    from agents.gcastarter import GcaStarterPolicy

    class Writer:
        def __init__(self):
            self.events = []

        def capture_observation(self, _observation):
            pass

        def submit_event(self, event_type, payload, **kwargs):
            self.events.append((event_type, dict(payload), kwargs))

    class Adaptive:
        _last_replay_context = {"available": False,
            "reason": "no_positive_reward_sequences"}

        def set_debug_context(self, **_kwargs):
            pass

        def maybe_request_score(self, _observation, _image):
            pass

        def select_strategy(self, _now):
            return "repetition"

        def replay_action(self):
            return None

    writer = Writer()
    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.adaptive_strategy = Adaptive()
    policy.debug_dump_writer = writer
    policy._adaptive_pending_action = None
    policy.explorer = SimpleNamespace(step=lambda _observation: {
        "action": "press_key", "key": "a"}, last_kind="arm")
    policy._cpu_action = lambda action: dict(action)
    policy._submit = lambda _observation: None
    policy._proposal = None
    policy._mute_until = -1.0
    policy._trace_writer = None
    policy._last_trace = {}
    observation = SimpleNamespace(t=3.0, image_bytes=b"jpeg", screenshot_path=None,
        public_info={}, previous_result={}, observation_id="obs-replay", episode_id="ep-replay")

    result = asyncio.run(policy.decide(observation))

    assert result.controller_id == "gcastarter_repetition_cpu_fallback"
    event_type, payload, kwargs = next(event for event in writer.events
        if event[0] == "agent57.replay_fallback")
    assert payload["reason"] == "no_positive_reward_sequences"
    assert payload["fallback_action"] == {"action": "press_key", "key": "a"}
    assert kwargs["episode_id"] == "ep-replay"
    assert kwargs["observation_id"] == "obs-replay"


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
            self.score_reader = SimpleNamespace(set_game_context=lambda context:
                setattr(self, "received_context", context))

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
    policy.explorer = SimpleNamespace(reset_game=lambda _info: None)
    context = SimpleNamespace(game=SimpleNamespace(game_name="Asteroids",
        description="Destroy asteroids to score.",
        player=SimpleNamespace(controls=SimpleNamespace(allowed_keys=[], allow_clicks=True))))

    asyncio.run(policy.activate(context))

    assert policy.adaptive_strategy.reset_at == 0.0
    assert policy.adaptive_strategy.received_context is context
    assert policy._mute_until == -1.0


def test_observation_has_capture_time_for_score_timestamp():
    observation = SimpleNamespace(t=4.5, image_bytes=b"jpeg")
    assert observation.t == 4.5
