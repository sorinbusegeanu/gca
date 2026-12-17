import json
import zipfile


def test_debug_dump_writes_prompt_and_answer_as_raw_json(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    prompt = {"messages": [{"role": "user", "content": "screen"}]}
    answer = {"choices": [{"message": {"content": "move"}}]}
    writer.submit(prompt, answer)
    writer.close()

    assert json.loads((tmp_path / "prompt_000001.json").read_text()) == prompt
    assert json.loads((tmp_path / "answer_000001.json").read_text()) == answer


def test_debug_writer_flushes_queued_calls_on_close(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    for index in range(20):
        writer.submit({"prompt": index}, {"answer": index})
    writer.close()

    assert len(list(tmp_path.glob("prompt_*.json"))) == 20
    assert len(list(tmp_path.glob("answer_*.json"))) == 20


def test_gcastarter_cli_debug_is_opt_in():
    from tools.gcastarter import _argument_parser

    assert not _argument_parser().parse_args([]).debug
    assert _argument_parser().parse_args(["--debug"]).debug


def test_debug_artifacts_include_raw_dumps_and_stdout_in_abti_mirror(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    dump = output / "gcastarter_debug" / "game"
    dump.mkdir(parents=True)
    (dump / "prompt_000001.json").write_text('{"messages":[]}', encoding="utf-8")
    (dump / "answer_000001.json").write_text('{"choices":[]}', encoding="utf-8")
    runner._publish_debug_artifacts(output, "run-id", ["score line", "aggregate"])

    with zipfile.ZipFile(output / "gcastarter_debug.zip") as archive:
        assert set(archive.namelist()) == {
            "game/prompt_000001.json", "game/answer_000001.json"}
    assert (output / "sysout.md").read_text() == "score line\naggregate\n"
    mirror = tmp_path / "abti" / f"run-id--{runner.BENCHMARK_VERSION}"
    assert (mirror / "gcastarter_debug.zip").is_file()
    assert (mirror / "sysout.md").read_text() == "score line\naggregate\n"


def test_debug_cli_enables_policy_capture_and_writes_sysout(tmp_path, monkeypatch):
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        assert args.gcastarter_debug is True
        for game in OFFICIAL_GAME_ORDER:
            args.gcastarter_game_started_callback(game)
        output = __import__("pathlib").Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete",
                "model_response_latency_s": []} for game in OFFICIAL_GAME_ORDER]}]}))
        return 0

    import json
    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)
    assert runner.main(["--debug"]) == 0
    run_dir = next((tmp_path / "data/experiments/GCA-Starter/V1.2.2").iterdir())
    sysout = (run_dir / "sysout.md").read_text()
    assert "starting " in sysout
    assert f"overall normalized score=0.000000" in sysout

