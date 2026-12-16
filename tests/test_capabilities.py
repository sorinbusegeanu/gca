import pytest

from harnesses.capabilities import CapabilityConfig


@pytest.mark.parametrize("name", [
    "entity_discovery", "entity_tracking", "dynamic_cpu_candidates",
    "semantic_learning", "reusable_behaviors", "productive_persistence",
    "mechanics_experiments", "continuous_capture", "slow_llm",
])
def test_all_capabilities_are_enabled_by_default_and_individually_overridable(name):
    assert getattr(CapabilityConfig(), name) is True
    assert getattr(CapabilityConfig.from_mapping({name: False}), name) is False


def test_unknown_and_non_boolean_capabilities_are_rejected():
    with pytest.raises(ValueError, match="known"):
        CapabilityConfig.from_mapping({"mystery": True})
    with pytest.raises(ValueError, match="booleans"):
        CapabilityConfig.from_mapping({"entity_tracking": 1})


def test_benchmark_cli_enables_capabilities_by_default_and_accepts_ablation():
    from gca.benchmark import parser
    default = parser().parse_args(["--suite", "gga-practice"])
    assert default.entity_discovery is None and default.entity_tracking is None
    assert default.dynamic_cpu_candidates is None and default.semantic_learning is None
    assert default.reusable_behaviors is None and default.productive_persistence is None
    assert default.mechanics_experiments is None and default.continuous_capture is None
    assert default.slow_llm is None
    ablated = parser().parse_args(["--suite", "gga-practice", "--no-continuous-capture"])
    assert not ablated.continuous_capture


def test_v883_profile_enables_tactical_vlm_and_lean_artifacts_by_default():
    from gca.benchmark import parser
    from gca.gga_benchmark import latest_registered_version, _version_execution_profile
    assert _version_execution_profile(latest_registered_version("hybrid"))["agent"] == "hybrid"
    profile = _version_execution_profile("V8.8.4")
    assert profile["model"] == "gpt-6-luna"
    assert profile["reasoning_effort"] == "medium"
    assert profile["response_mode"] == "v8.1b-coaching"
    assert profile["objective_reward_mode"] == "coach"
    assert profile["artifact_profile"] == "lean"
    assert all(profile["capabilities"].values())
    assert parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V8.7"]).tactical_vlm is None
    assert parser().parse_args(["--suite", "gga-practice", "--no-tactical-vlm"]).tactical_vlm is False


def test_registered_hybrid_profile_and_player_reacquisition_capabilities():
    from dataclasses import fields
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import (_resolve_version_execution_profile,
        _version_execution_profile, latest_registered_version)
    from tools.abti.cli import _parser as abti_parser

    assert _version_execution_profile(latest_registered_version("hybrid"))["agent"] == "hybrid"
    assert abti_parser().parse_args(["benchmark"]).version is None
    assert _version_execution_profile("V10.2.60")["capabilities"] == \
        _version_execution_profile("V10.2.59")["capabilities"]
    assert _version_execution_profile("V10.2.60")["profile_description"]
    assert _version_execution_profile("V10.2.57")["capabilities"] == _version_execution_profile("V10.2.56")["capabilities"]
    assert _version_execution_profile("V10.2.45")["capabilities"] == _version_execution_profile("V10.2.43")["capabilities"]
    assert _version_execution_profile("V10.2.43")["capabilities"] == _version_execution_profile("V10.2.42")["capabilities"]
    assert _version_execution_profile("V10.2.42")["capabilities"] == _version_execution_profile("V10.2.41")["capabilities"]
    assert _version_execution_profile("V10.2.41")["capabilities"] == _version_execution_profile("V10.2.39")["capabilities"]
    assert _version_execution_profile("V10.2.39")["capabilities"] == _version_execution_profile("V10.2.38")["capabilities"]
    assert _version_execution_profile("V10.2.31")["objective_initialization_reasoning_effort"] == "low"
    assert _version_execution_profile("V10.2.30")["capabilities"] == _version_execution_profile("V10.2.29")["capabilities"]
    assert _version_execution_profile("V10.2.29")["capabilities"] == _version_execution_profile("V10.2.28")["capabilities"]
    assert _version_execution_profile("V10.2.29")["objective_initialization_reasoning_effort"] == "low"
    assert _version_execution_profile("V10.2.28")["objective_initialization_reasoning_effort"] == "low"
    assert "objective_initialization_reasoning_effort" not in _version_execution_profile("V10.2.27")
    assert _version_execution_profile("V10.2.26")["capabilities"] == _version_execution_profile("V10.2.25")["capabilities"]
    assert _version_execution_profile("V10.2.25")["capabilities"] == _version_execution_profile("V10.2.24")["capabilities"]
    assert _version_execution_profile("V10.2.24")["capabilities"] == _version_execution_profile("V10.2.23")["capabilities"]
    from gca.gga_benchmark import _objective_initialization_hybrid_options
    assert _objective_initialization_hybrid_options("V10.2.29") == {
        "objective_initialization_reasoning_effort": "low"}
    assert _objective_initialization_hybrid_options("V10.2.27") == {}
    baseline = _version_execution_profile("V10.2.0")
    profile = _version_execution_profile("V10.2.8")
    prior = _version_execution_profile("V10.2.1")
    assert prior["capabilities"] == profile["capabilities"]
    assert prior["hybrid_config"] == profile["hybrid_config"]
    assert baseline["response_mode"] == profile["response_mode"]
    expected = {
        "spatial_world_model", "autonomous_object_discovery",
        "robust_spatial_correlation", "visual_navigation_reconstruction",
        "spatial_control_primitives", "controller_replay_validation",
        "controller_effectiveness_monitoring",
    }
    assert expected <= set(profile["capabilities"])
    assert all(profile["capabilities"][name] is True for name in expected)

    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V10.2.8"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == profile["hybrid_config"]
    retired = {"controller_replay_validation", "controller_effectiveness_monitoring"}
    assert set(profile["capabilities"]) - retired == {item.name for item in fields(CapabilityConfig)}
    assert all(getattr(args, name) is value for name, value in profile["capabilities"].items()
               if name not in retired)
    assert not hasattr(args, "controller_replay_validation")
    assert not hasattr(args, "controller_effectiveness_monitoring")
    active = _version_execution_profile("V10.2.60")
    assert "controller_replay_validation" not in active["capabilities"]
    assert "controller_effectiveness_monitoring" not in active["capabilities"]


def test_removed_executable_controller_capabilities_are_not_configurable():
    from dataclasses import fields
    from gca.benchmark import parser
    from gca.gga_benchmark import _version_execution_profile

    names = {item.name for item in fields(CapabilityConfig)}
    active = _version_execution_profile("V10.2.60")
    assert set(active["capabilities"]) == names
    parsed = parser().parse_args(["--suite", "gga-practice"])
    assert "controller_replay_validation" not in vars(parsed)
    assert "controller_effectiveness_monitoring" not in vars(parsed)
    with pytest.raises(SystemExit):
        parser().parse_args(["--suite", "gga-practice", "--no-controller-effectiveness-monitoring"])


def test_v889_cumulative_profiles_resolve_capabilities_and_protocol():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile, _version_execution_profile

    expected_onsets = {
        "continuous_capture": 2, "slow_llm": 3, "entity_discovery": 4,
        "entity_tracking": 5, "dynamic_cpu_candidates": 6,
        "semantic_learning": 8, "reusable_behaviors": 9,
        "productive_persistence": 10, "mechanics_experiments": 11,
        "tactical_vlm": 12,
    }
    for index in range(1, 15):
        version = f"V8.8.9-E{index:02d}"
        profile = _version_execution_profile(version)
        assert profile["strict_protocol"] is True
        assert profile["duration_s_per_game"] == 300 and profile["runs"] == 1
        for name, onset in expected_onsets.items():
            assert profile["capabilities"][name] is (index >= onset)
        assert profile["objective_reward_mode"] == ("coach" if index >= 7 else "disabled")
        args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
            "--benchmark-version", version])
        assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67) == "V8.1"
        assert args.model == "gpt-6-luna" and args.reasoning_effort == "medium"
    e12, e13, e14 = (_version_execution_profile(f"V8.8.9-E{i:02d}") for i in (12, 13, 14))
    assert (e12["tactical_response_mode"], e12["tactical_max_image"],
            e12["tactical_adaptive_visual_input"]) == ("numeric", 384, False)
    assert (e13["tactical_response_mode"], e13["tactical_max_image"],
            e13["tactical_adaptive_visual_input"]) == ("structured", 384, False)
    assert (e14["tactical_response_mode"], e14["tactical_max_image"],
            e14["tactical_adaptive_visual_input"]) == ("structured", 768, True)


def test_v889_profiles_reject_non_cumulative_capability_and_protocol_overrides():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile

    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.8.9-E01", "--continuous-capture"])
    with pytest.raises(SystemExit, match="continuous_capture=False"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67)
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.8.9-E14"])
    with pytest.raises(SystemExit, match="300 seconds"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=600, run_count=1, base_seed=67)


def test_slow_llm_switch_suppresses_every_strategic_request_path():
    from harnesses.base import HarnessObservation
    harness = __import__("harnesses.hybrid", fromlist=["HybridHarness"]).HybridHarness(
        model_id="catalog/models/game2player-4b.yaml", response_mode="v8.1b-coaching",
        capabilities={"slow_llm": False})
    observation = HarnessObservation(0, 0, episode_id="ep", observation_id="obs")
    harness._schedule(observation)
    harness._schedule_minimal(observation, (), "objective_understanding")
    assert harness._task is None
    assert harness.metrics["strategic_requests_suppressed"] == 2
    assert harness._last_capability_route_reason == "slow_llm_disabled_by_experiment_profile"


def test_abti_cli_exposes_all_capability_overrides():
    from tools.abti.cli import _parser
    args = _parser().parse_args(["benchmark", "--version", "V8.8.9-E01",
        "--no-slow-llm", "--no-entity-tracking", "--objective-reward-mode", "disabled"])
    assert args.slow_llm is False and args.entity_tracking is False
    assert args.objective_reward_mode == "disabled"
