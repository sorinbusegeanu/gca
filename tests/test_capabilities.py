import pytest

from harnesses.capabilities import CapabilityConfig


@pytest.mark.parametrize("name", [
    "entity_discovery", "entity_tracking", "dynamic_cpu_candidates",
    "semantic_learning", "reusable_behaviors", "productive_persistence",
    "mechanics_experiments", "continuous_capture",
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
    assert default.entity_discovery and default.entity_tracking
    assert default.dynamic_cpu_candidates and default.semantic_learning
    assert default.reusable_behaviors and default.productive_persistence
    assert default.mechanics_experiments and default.continuous_capture
    ablated = parser().parse_args(["--suite", "gga-practice", "--no-continuous-capture"])
    assert not ablated.continuous_capture


def test_v883_profile_enables_tactical_vlm_and_lean_artifacts_by_default():
    from gca.benchmark import parser
    from gca.gga_benchmark import DEFAULT_CURRENT_VERSION, _version_execution_profile
    assert DEFAULT_CURRENT_VERSION == "V8.8.8"
    profile = _version_execution_profile("V8.8.4")
    assert profile["model"] == "gpt-6-luna"
    assert profile["reasoning_effort"] == "medium"
    assert profile["response_mode"] == "v8.1b-coaching"
    assert profile["objective_reward_mode"] == "coach"
    assert profile["artifact_profile"] == "lean"
    assert all(profile["capabilities"].values())
    assert parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V8.7"]).tactical_vlm is None
    assert parser().parse_args(["--suite", "gga-practice", "--no-tactical-vlm"]).tactical_vlm is False
