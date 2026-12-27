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


def test_gcastarter_v3_2_2_profile_remains_registered_as_predecessor():
    from gca.gga_benchmark import latest_registered_version, _version_execution_profile
    from tools.gcastarter import BENCHMARK_VERSION, VERSION

    profile = _version_execution_profile("V3.2.2-GCA-Starter")
    assert profile["starter_version"] == "V3.2.2"
    assert "records source-correlated score calculations" in profile["profile_description"]


def test_gcastarter_v3_2_5_profile_remains_registered_as_predecessor():
    from gca.gga_benchmark import _version_execution_profile

    profile = _version_execution_profile("V3.2.5-GCA-Starter")
    assert profile["starter_version"] == "V3.2.5"
    assert "renames the current gameplay coordinator module" in profile["profile_description"]


def test_gcastarter_v3_2_9_profile_remains_registered_as_predecessor():
    from gca.gga_benchmark import _version_execution_profile

    profile = _version_execution_profile("V3.2.9-GCA-Starter")
    assert profile["starter_version"] == "V3.2.9"
    assert "tracks valid named PP-OCR objective indicator values and maxima" in profile["profile_description"]


def test_gcastarter_v3_2_11_profile_remains_registered_as_predecessor():
    from gca.gga_benchmark import _version_execution_profile

    profile = _version_execution_profile("V3.2.11-GCA-Starter")
    assert profile["starter_version"] == "V3.2.11"
    assert "tracks valid named PP-OCR objective indicator values and maxima" in profile["profile_description"]


def test_gcastarter_v3_2_13_profile_remains_registered_as_predecessor():
    from gca.gga_benchmark import _version_execution_profile

    profile = _version_execution_profile("V3.2.13-GCA-Starter")
    assert profile["starter_version"] == "V3.2.13"
    assert "adds debug-only PP-OCR gameplay text capture" in profile["profile_description"]


def test_gcastarter_v38_cli_profile_remains_registered():
    from gca.gga_benchmark import _version_execution_profile
    from tools.gcastarter import BENCHMARK_VERSION, VERSION

    assert VERSION == "V3.8.0"
    assert BENCHMARK_VERSION == "V3.8.0-GCA-Starter"
    profile = _version_execution_profile(BENCHMARK_VERSION)
    assert profile["starter_version"] == VERSION
    assert profile["starter_architecture"] == "strategic_scripts"
    assert "V3.7.0 adds an episode-bound structured strategic plan" in profile["profile_description"]
    assert "V3.7.1 separates strategic script registration from selection" in profile["profile_description"]
    assert "V3.7.2 uses the compact V7 gameplay_plan contract" in profile["profile_description"]
    assert "V3.7.3 clears the accepted V7 gameplay plan" in profile["profile_description"]
    assert "V3.7.4 replaces text-based script relevance" in profile["profile_description"]
    assert "scopes one recommendation opportunity to each accepted response generation" in profile["profile_description"]
    assert "V3.7.5 applies risk compatibility only for explicit strategic risk preferences" in profile["profile_description"]
    assert "V3.7.6 validates the strategic response application integration path" in profile["profile_description"]
    assert "V3.8.0 replaces V7 script recommendations with visual target contracts" in profile["profile_description"]
    assert "selectable V5 strategic gameplay plans with objective, ordered steps and progress" in profile["profile_description"]
    assert "V3.3.72 lifecycle recovery recognizes fused mission-success and completion text from OCR" in profile["profile_description"]
    assert "V3.3.73 retries inconclusive punctuation-only lifecycle OCR with contrast normalization" in profile["profile_description"]
    assert "V3.3.74 adds atomic structured episode memory updates and limits gameplay plans to 50 words" in profile["profile_description"]
    assert "V3.3.75 empties packaged shared memory and disables automatic training accumulation while retaining the explicit consolidator infrastructure" in profile["profile_description"]
    assert "V3.3.76 aggregates interval execution outcomes by script and verifies the exact history text submitted after prompt compaction" in profile["profile_description"]
    assert "V3.3.77 exposes one asynchronous PP-OCRv5 service" in profile["profile_description"]
    assert "V3.3.78 keeps score, objective and visual reward weights fixed at 0.50, 0.35 and 0.15" in profile["profile_description"]
    assert "V3.3.79 validates PP-OCR score and resource confidence" in profile["profile_description"]


    assert "V3.3.80 applies strategic script, recommendation, objective, memory and plan changes as one staged transaction" in profile["profile_description"]
    assert "V3.3.81 checks spatial applicability per script target" in profile["profile_description"]
    assert "V3.3.82 omits the redundant Evidence references chapter" in profile["profile_description"]
    assert "V3.3.83 interrupts failed active scripts at native boundaries" in profile["profile_description"]
    assert "V3.3.84 renames active GCA Starter implementation components by functional responsibility" in profile["profile_description"]
    assert "V3.3.85 treats a visually changed, unclassified screen after a completed lifecycle action as active gameplay by default" in profile["profile_description"]
    assert "V3.3.86 final prompt fallback continues from the already compacted text instead of rebuilding oversized history and episode memory" in profile["profile_description"]
    assert "V3.3.88 iteratively refits the complete strategic fallback prompt" in profile["profile_description"]
    assert "V3.3.89 raises the strategic text-only input limit from 2,000 to 3,000 tokens" in profile["profile_description"]
    assert "V3.3.90 validates V5 memory and plan fields consistently" in profile["profile_description"]
    assert "V3.3.91 invalidates spatial scripts and prepared strategic requests" in profile["profile_description"]
    assert "V3.3.92 recognizes fused lifecycle phrases with a single trailing OCR character error" in profile["profile_description"]
    assert "V3.3.93 preserves valid gameplay recommendations when optional indicator records or an episode-memory batch violate their own validation constraints" in profile["profile_description"]
    assert "V3.3.94 recognizes a standalone PP-OCR restart label with one trailing glyph error as lifecycle recovery evidence" in profile["profile_description"]
    assert "V3.3.95 asks the V5 strategic controller to distinguish the player from targets and track spatial identity across screenshots and executed movement" in profile["profile_description"]
    assert "V3.3.96 preserves valid gameplay recommendations and the prior plan when a proposed optional plan exceeds its contract limits" in profile["profile_description"]
    assert "V3.3.97 rechecks late PP-OCR recovery results before score attribution and gameplay selection" in profile["profile_description"]
    assert "V3.3.98 rejects adjacent labeled values when extracting an unlabeled targeted score crop" in profile["profile_description"]
    assert "V3.3.99 requests complete, non-overlapping objective indicator boxes including each current value" in profile["profile_description"]
    assert "V3.3.100 combines horizontally adjacent score indicator crops" in profile["profile_description"]
    assert "V3.3.102 uses a single original PP-OCR pass" in profile["profile_description"]
    assert "V3.3.103 uses PP-OCRv6 tiny at native screenshot resolution with original preprocessing" in profile["profile_description"]
    assert "V3.3.104 restores the local OCR model-directory setup required to initialize PP-OCRv6 tiny" in profile["profile_description"]
    assert "V3.3.105 asks strategic prompt V4 to track player identity across screenshots using position continuity and confirmed movement" in profile["profile_description"]
    assert "V3.3.106 makes GetTextRegions return typed uncertainty for malformed OCR capability and region data" in profile["profile_description"]
    assert "V3.3.107 requires PP-OCR readiness before gameplay" in profile["profile_description"]
    assert "V3.3.109 requires strategic target hypotheses to remain unverified until supported" in profile["profile_description"]
    assert "V3.3.110 filters existing and new movement scripts that conflict with an explicit V5 gameplay-plan direction" in profile["profile_description"]
    assert "V3.3.111 makes resource-budget feasibility a prerequisite for optional targets and floor transitions" in profile["profile_description"]
    assert "V3.3.112 parses and validates explicit compound V5 plan directions joined by and or then" in profile["profile_description"]
    assert "V3.3.113 provides episode-memory category word budgets and atomic operation semantics in V5 prompts" in profile["profile_description"]
    assert "V3.3.114 preserves the V5 memory-budget section in hard-limit fallback" in profile["profile_description"]
    assert "V3.3.115 atomically compacts or omits touched episode-memory entries newest-touch-first" in profile["profile_description"]
    assert "V3.3.116 keeps complete memory sentences during overflow compaction" in profile["profile_description"]
    assert "V3.3.117 withholds gameplay script proposals when the required V5 plan is invalid" in profile["profile_description"]
    assert "V3.3.118 repairs a single OCR 日 glyph to zero only after a named resource label and colon" in profile["profile_description"]
    assert "V3.3.119 targets V5 gameplay plans at 35 words to reduce over-limit action withholding" in profile["profile_description"]
    assert "V3.3.120 preserves a full-screen numeric resource value when a higher-confidence targeted crop omits the number" in profile["profile_description"]
    assert "V3.3.121 widens targeted resource OCR crops to preserve trailing numeric text" in profile["profile_description"]
    assert "V3.3.123 isolates auxiliary validation, prioritizes new scripts, grounds object identity and resolves overlapping failure evidence" in profile["profile_description"]
    assert "V3.3.124 ignores and records unrecognized strategic-response metadata without discarding valid script actions or memory updates; trace diagnostics cap ignored field names at 20 entries of 128 characters each" in profile["profile_description"]
    assert "V3.4.0 adds selectable V6 simplified strategic prompts and a five-field response schema with findings-based episode knowledge" in profile["profile_description"]
    assert "V3.4.1 corrects V6 prompt compaction and time windows" in profile["profile_description"]
    assert "V3.4.2 uses the PP-OCRv6 tiny detector and recognizer from offline model inputs" in profile["profile_description"]
    assert "V3.4.3 corrects V6 spatial applicability" in profile["profile_description"]
    assert "V3.4.4 corrects persistent spatial target freshness" in profile["profile_description"]
    assert "V3.4.5 validates all score candidates and combined indicator definitions" in profile["profile_description"]
    assert "V3.4.7 applies configured GameScaling reasoning and history length in the standalone policy" in profile["profile_description"]
    assert "V3.4.8 fixes target-scoped spatial evidence, recovery continuity and score validation" in profile["profile_description"]
    assert "V3.4.9 preserves each structured V6 spatial target" in profile["profile_description"]
    assert "V3.4.10 preserves gameplay input yield when a completed start action changes the screen but OCR cannot classify it" in profile["profile_description"]
    assert "V3.4.11 schedules ordinary strategic gameplay requests whenever CPU gameplay is eligible" in profile["profile_description"]
    assert "V3.4.12 admits gameplay OCR evidence from the source-time boundary after a completed lifecycle action yields input" in profile["profile_description"]
    assert "V3.4.13 recognizes lifecycle phrases when OCR inserts one short noise token between phrase words" in profile["profile_description"]
    assert "V3.4.14 restricts targeted resource OCR to its named indicator when a wide crop also contains neighboring labels" in profile["profile_description"]
    assert "V3.4.15 attributes OCR failure feedback only to verified actions completed within the latest 0.5 seconds before its source observation" in profile["profile_description"]
    assert "V3.4.16 preserves recovery candidate progression and gameplay handoff" in profile["profile_description"]
    assert "V3.4.17 records exact request start and response arrival monotonic timestamps" in profile["profile_description"]
    assert "V3.4.18 corrects 15 confirmed V6 harness defects" in profile["profile_description"]
    assert "V3.5.11 obtains V6 score, resource and visible failure measurements from the strategic LLM" in profile["profile_description"]
    assert "V3.5.12 validates and retains strategic score, resource and failure measurements through response application and reporting" in profile["profile_description"]
    assert "V3.6.0 retains episode-scoped strategic text context, replaces prior screens with current images, and compacts spatial memory by identity, player state, objective relevance and age" in profile["profile_description"]
    assert "V3.6.1 defines indicator direction as desirable value change, so beneficial remaining resources use increase and depletion is negative while replenishment is positive" in profile["profile_description"]
    assert "V3.6.2 pins the stable system and episode prefix in Strata Chat Completions, replays text-only conversation history with current screenshots, and records server-reported cached prompt tokens" in profile["profile_description"]
    assert "V3.5.0 adds standalone per-game screen and inference history HTML" in profile["profile_description"]
    assert "V3.5.1 compacts strategic screenshot references and omits empty prompt sections" in profile["profile_description"]
    assert "V3.5.2 removes zero-delta objective noise and internal episode-memory IDs from V6 prompts" in profile["profile_description"]
    assert "V3.5.3 adds --llm-delay as an alias for --wait-llm-call" in profile["profile_description"]
    assert "V3.5.4 ranks lifecycle recovery actions by matched instructions" in profile["profile_description"]
    assert "V3.5.5 learns bounded score and objective rewards once per verified invocation" in profile["profile_description"]
    assert "V3.5.6 preserves the configured initial LLM wait across the first lifecycle screen" in profile["profile_description"]
    assert "V3.5.7 retains lifecycle-transition screenshots in the shared buffer" in profile["profile_description"]
    assert "V3.5.8 retains verified successful start and restart scripts with their lifecycle screen references" in profile["profile_description"]
    assert "V3.5.9 keeps each indicator's source-time execution snapshot attached" in profile["profile_description"]
    assert "V3.5.10 keeps per-game HTML ZIP downloads in the experiment's html directory" in profile["profile_description"]
    assert "V3.4.8" in profile["profile_description"]
    assert "V3.3.108 grounds V5 object roles in game rules and temporal or outcome evidence" in profile["profile_description"]
    assert "prevents a positive active-game classification from being overridden by similarity to the initial screen" in profile["profile_description"]
    assert "requires lifecycle OCR evidence before visual similarity can trigger recovery from confirmed active gameplay" in profile["profile_description"]
    assert "lets an in-progress gameplay script finish before using a newly returned strategic priority batch" in profile["profile_description"]
    assert "unchanged-resource maintenance reward does not clear an explicit action failure" in profile["profile_description"]
    assert "reuses existing script IDs for exact duplicate executable steps" in profile["profile_description"]
    assert "deduplicates scripts with reordered simultaneous keys or mouse buttons" in profile["profile_description"]
    assert "FastEval3 defaults to all four official practice games, with --game selecting one" in profile["profile_description"]
    assert "treats OCR-recognized unreachable-target messages as explicit gameplay failure feedback" in profile["profile_description"]
    assert "prevents coordinate-only retries after reachability, range, blockage or path failures" in profile["profile_description"]
    assert "explicitly limits duplicate coordinate/duration variants in strategic responses" in profile["profile_description"]
    assert "only credits objective indicator progress when execution attribution is action-associated" in profile["profile_description"]
    assert "excludes candidate scripts containing a directly failed physical input step" in profile["profile_description"]
    assert "uses the configured evaluation seed for each training game" in profile[
        "profile_description"]
    assert "prevents health-like indicator labels from entering score extraction" in profile[
        "profile_description"]
    assert "compares normalized benchmark repetitions to current and best references using one-sided Welch tests" in profile[
        "profile_description"]
    assert "corrects deterministic script invocation status, registration, repeated-action and episode evidence metrics" in profile[
        "profile_description"]
    assert "adds --llm-img to configure the maximum screenshots attached to each strategic request" in profile[
        "profile_description"]
    assert "preserves V4 game, control, screenshot and catalogue context in the final prompt-budget fallback" in profile[
        "profile_description"]
    assert "clarifies the V4 script catalogue as script IDs and descriptions" in profile[
        "profile_description"]
    assert "renders measurement coverage using the reconstructed execution population" in profile[
        "profile_description"]
    assert "computes strategic submission intervals across recovery and gameplay" in profile[
        "profile_description"]
    assert "reports runtime score-reward events independently of formal A03 assessments" in profile[
        "profile_description"]
    assert "removes pixel-change-only learning" in profile["profile_description"]
    assert "records the exact image-path count passed with each strategic request" in profile[
        "profile_description"]
    assert "accepts delayed PP-OCR lifecycle evidence" in profile["profile_description"]
    assert "excludes spatial LLM scripts at selection time" in profile["profile_description"]
    assert "content-derived IDs" in profile["profile_description"]
    assert "while the failure message persists, once per execution" in profile[
        "profile_description"]
    assert "generates deterministic trace-based postmortems without embedded LLM assessments" in profile[
        "profile_description"]
    assert "forces CPU arm reselection immediately after direct failure feedback" in profile[
        "profile_description"]
    assert "excludes a directly penalized arm for the next selection" in profile[
        "profile_description"]
    assert "expires stale spatial scripts at each native chunk boundary" in profile[
        "profile_description"]
    assert "does not reward idle scripts" in profile["profile_description"]
    assert "requires generated scripts to match described controls and semantics" in profile[
        "profile_description"]
    assert "restores exact-signature failure exclusion" in profile[
        "profile_description"]
    assert "refreshes Start_Restart candidates when lifecycle classification changes during a pending native execution" in profile[
        "profile_description"]
    assert "validates aggregate postmortem request sizes" in profile[
        "profile_description"]
    assert "releases gameplay input when Start_Restart candidates are exhausted" in profile[
        "profile_description"]
    assert "strategic inference starvation" in profile["profile_description"]
    assert "OCR-labeled target region" in profile["profile_description"]
    assert "compact recovery-only structured schema" in profile["profile_description"]
    assert "compacts indicator, gameplay-feedback and objective-reading sections" in profile[
        "profile_description"]
    assert "final prompt compaction path retaining game rules" in profile["profile_description"]
    assert "existing catalogue IDs only as recommendations" in profile["profile_description"]
    assert "supports selecting one official practice game with --game" in profile[
        "profile_description"]
    assert _version_execution_profile("V3.3.1-GCA-Starter")["starter_version"] == "V3.3.1"
    assert _version_execution_profile("V3.3.0-GCA-Starter")["starter_version"] == "V3.3.0"
    assert _version_execution_profile("V3.2.41-GCA-Starter")["starter_version"] == "V3.2.41"
    assert _version_execution_profile("V3.2.30-GCA-Starter")["starter_version"] == "V3.2.30"
    assert "fixes B38-B45" in _version_execution_profile(
        "V3.2.23-GCA-Starter")["profile_description"]


def test_gcastarter_v404_is_the_active_default_benchmark_profile():
    from gca.gga_benchmark import (_version_execution_profile,
        latest_registered_version, resolve_registered_version)

    assert latest_registered_version("gcastarter") == "V4.0.4-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.2") == "V4.0.2-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.3") == "V4.0.3-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.4") == "V4.0.4-GCA-Starter"
    profile = _version_execution_profile("V4.0.4-GCA-Starter")
    assert profile["starter_version"] == "V4.0.4"
    assert profile["starter_architecture"] == "target_v4"
    assert "defaults the benchmark CLI to the GGA practice suite" in profile[
        "profile_description"]
    assert "priority-aware target selection" in profile["profile_description"]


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
