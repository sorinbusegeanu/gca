import pytest


def test_latest_registered_version_sorts_numeric_parts_and_suffixes_by_agent():
    from gca.gga_benchmark import latest_registered_version

    profiles = {
        "V10.2.9-release": {"agent": "hybrid"},
        "V10.2.10-experiment2": {"agent": "hybrid"},
        "V10.2.10-experiment11": {"agent": "hybrid"},
        "V10.2.99-lumine2": {"agent": "lumine2"},
        "V10.2.100-lumine2-cpu": {"agent": "lumine2-cpu"},
    }

    assert latest_registered_version("hybrid", profiles) == "V10.2.10-experiment11"
    assert latest_registered_version("lumine2", profiles) == "V10.2.99-lumine2"
    assert latest_registered_version("lumine2-cpu", profiles) == "V10.2.100-lumine2-cpu"
    with pytest.raises(ValueError, match="No registered benchmark version"):
        latest_registered_version("unknown-agent", profiles)


def test_registered_version_resolution_preserves_explicit_version():
    from gca.gga_benchmark import resolve_registered_version

    assert resolve_registered_version("lumine2", "V8.8.5") == "V8.8.5"














def test_gcastarter_latest_profile_is_the_active_default_benchmark_profile():
    from gca.gga_benchmark import (_version_execution_profile,
        latest_registered_version, resolve_registered_version)

    assert latest_registered_version("gcastarter") == "V4.5.121-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.2") == "V4.0.2-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.3") == "V4.0.3-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.4") == "V4.0.4-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.5") == "V4.0.5-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.6") == "V4.0.6-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.7") == "V4.0.7-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.8") == "V4.0.8-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.9") == "V4.0.9-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.10") == "V4.0.10-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.11") == "V4.0.11-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.12") == "V4.0.12-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.1.0") == "V4.1.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.0") == "V4.2.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.1") == "V4.2.1-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.2") == "V4.2.2-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.3") == "V4.2.3-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.4") == "V4.2.4-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.5") == "V4.2.5-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.6") == "V4.2.6-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.7") == "V4.2.7-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.8") == "V4.2.8-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.9") == "V4.2.9-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.10") == "V4.2.10-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.11") == "V4.2.11-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.3.0") == "V4.3.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.4.0") == "V4.4.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.0") == "V4.5.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.1") == "V4.5.1-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.2") == "V4.5.2-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.3") == "V4.5.3-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.4") == "V4.5.4-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.5") == "V4.5.5-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.5.6") == "V4.5.6-GCA-Starter"
    current = _version_execution_profile("V4.2.10-GCA-Starter")
    assert current["starter_version"] == "V4.2.10"
    assert "six failures" in current["profile_description"]
    assert "resource-use estimates" in current["profile_description"]
    assert "preserves previously discovered objective indicator semantics" in current[
        "profile_description"]
    updated = _version_execution_profile("V4.2.11-GCA-Starter")
    assert updated["starter_version"] == "V4.2.11"
    assert "environmental motion" in updated["profile_description"]
    active_profile = _version_execution_profile("V4.3.0-GCA-Starter")
    assert active_profile["starter_version"] == "V4.3.0"
    for capability in ("multi-object spatial action costs", "learned movement dynamics",
                       "verified interaction outcomes", "conditional behaviour stages",
                       "persistent semantic learning"):
        assert capability in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.4.0-GCA-Starter")
    assert active_profile["starter_version"] == "V4.4.0"
    for capability in ("visual candidate grounding", "semantic object roles",
            "annotated strategic screenshots", "learned CPU appearance templates"):
        assert capability in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.0-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.0"
    assert "compact V9 strategic prompt" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.1-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.1"
    for capability in ("current screenshot", "prompt budget", "correlates action outcomes"):
        assert capability in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.2-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.2"
    for capability in ("budget-fitted candidates", "lifecycle snapshots",
            "objective verification", "lesson provenance to content"):
        assert capability in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.3-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.3"
    assert "confirmed gameplay handoff" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.4-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.4"
    assert "stable system and" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.5-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.5"
    assert "conditional stage success" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.6-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.6"
    assert "per-episode initial strategic wait" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.7-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.7"
    assert "single-flight scheduling" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.10-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.10"
    assert "active native program identity" in active_profile["profile_description"]
    active_profile = _version_execution_profile("V4.5.11-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.11"
    assert active_profile["strategic_prompt_variant"] == "v9"
    active_profile = _version_execution_profile("V4.5.14-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.14"
    active_profile = _version_execution_profile("V4.5.13-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.13"
    active_profile = _version_execution_profile("V4.5.12-GCA-Starter")
    assert active_profile["starter_version"] == "V4.5.12"
    assert active_profile["strategic_prompt_variant"] == "v9"
    active = _version_execution_profile("V4.2.7-GCA-Starter")
    assert active["starter_version"] == "V4.2.7"
    assert "bounded temporal gaps" in active["profile_description"]
    assert "critical resources" in active["profile_description"]
    assert "strategic resource mappings" in active["profile_description"]
    assert "filtered Kalman positions" in active["profile_description"]
    assert "activation thresholds" in active["profile_description"]
    assert "per-action resource use" in active["profile_description"]
    assert "across lifecycle recovery" in active["profile_description"]
    assert "same-descriptor targets" in active["profile_description"]
    active = _version_execution_profile("V4.2.0-GCA-Starter")
    assert active["starter_version"] == "V4.2.0"
    assert "elapsed-time Kalman prediction" in active["profile_description"]
    assert "cycle-triggered navigation recovery" in active["profile_description"]
    profile = _version_execution_profile("V4.1.0-GCA-Starter")
    assert profile["starter_version"] == "V4.1.0"
    assert "NetworkX A* routes" in profile["profile_description"]
    assert "frontier exploration" in profile["profile_description"]

    profile = _version_execution_profile("V4.0.12-GCA-Starter")
    profile = _version_execution_profile("V4.0.12-GCA-Starter")
    assert profile["starter_version"] == "V4.0.12"
    assert profile["starter_architecture"] == "target_v4"
    assert "defaults the benchmark CLI to the GGA practice suite" in profile[
        "profile_description"]
    assert "priority-aware target selection" in profile["profile_description"]
    assert "saved benchmark sysout" in profile["profile_description"]
    assert "accepted V8 controls" in profile["profile_description"]
    assert "effective candidate set" in profile["profile_description"]
    assert "target-relative net movement progress" in profile["profile_description"]
    assert "fragmented pixel-art targets" in profile["profile_description"]


def test_v403_resolves_profile_output_tokens_and_preserves_explicit_override():
    from gca.benchmark import parser
    from gca.gga_benchmark import (_resolve_starter_gamescaling_max_tokens,
        _version_execution_profile)

    args = parser().parse_args([])
    profile = _version_execution_profile("V4.0.3-GCA-Starter")
    assert args.gamescaling_max_tokens is None
    assert _resolve_starter_gamescaling_max_tokens(args, profile) == 4096

    override = parser().parse_args(["--gamescaling-max-tokens", "8192"])
    assert _resolve_starter_gamescaling_max_tokens(override, profile) == 8192


def test_explicit_version_still_enforces_registered_agent_compatibility():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import (_resolve_version_execution_profile,
                                   latest_registered_version)

    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "lumine2",
        "--benchmark-version", latest_registered_version("hybrid"),
    ])
    with pytest.raises(SystemExit, match="requires agent=hybrid"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67)


def test_abti_and_benchmark_use_agent_compatible_registry_defaults():
    from gca.benchmark import parser as benchmark_parser
    from gca.gga_benchmark import latest_registered_version, resolve_registered_version
    from tools.abti.cli import _parser as abti_parser

    for agent in ("hybrid", "lumine2", "lumine2-cpu", "gamescaling"):
        expected = latest_registered_version(agent)
        abti_args = abti_parser().parse_args(["benchmark", "--agent", agent])
        assert abti_args.version is None
        assert resolve_registered_version(agent, abti_args.version) == expected

        benchmark_args = benchmark_parser().parse_args([
            "--suite", "gga-practice", "--agent", agent,
        ])
        assert benchmark_args.benchmark_version is None
        assert resolve_registered_version(agent, benchmark_args.benchmark_version) == expected

    explicit = abti_parser().parse_args(["benchmark", "--agent", "hybrid",
                                         "--version", "V8.8.5"])
    assert resolve_registered_version("hybrid", explicit.version) == "V8.8.5"


def test_abti_forwards_latest_registered_version_for_each_agent(tmp_path, monkeypatch):
    import tools.abti.cli as cli
    from gca.gga_benchmark import latest_registered_version

    monkeypatch.setattr(cli, "ROOT", tmp_path)
    commands = []

    class FailedProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())

        def wait(self):
            return 1

    monkeypatch.setattr(cli.subprocess, "Popen", FailedProcess)
    for agent in ("hybrid", "lumine2", "lumine2-cpu"):
        assert cli.main(["benchmark", "--agent", agent, "--run-id", agent]) == 1

    assert len(commands) == 3
    for agent, command in zip(("hybrid", "lumine2", "lumine2-cpu"), commands):
        assert command[command.index("--agent") + 1] == agent
        assert command[command.index("--benchmark-version") + 1] == latest_registered_version(agent)
