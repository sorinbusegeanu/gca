from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest

from tools.gga_local_evaluator.readers import READERS, ASSET_ROOT, READER_ROOT
from tools.gga_local_evaluator.bootstrap import should_register_gateway, install_gateway_readers
from gca.gga_official_benchmark import append_evaluator_score_events


EXPECTED_PINS = {
    "asteroid_capitalist": ("Action/asteroid-capitalist/web_build/dist/app.js",
        "9e2953a511d63e12c5d0171b58750d8dce6f6f8660d184d558fbcfb80057fefb"),
    "blarglike": ("Adventure/blarglike/web_build/html5game/Blarglike.js",
        "99b7a2a6ed3fca7d63fd2b5b0fc235f1ffc8fa9362e118f80bc230706bd15a17"),
    "cavebots": ("Strategy/cavebots/web_build/main.wasm",
        "f4b41f48dbe8b2b278db62e3baf2ef9cf39cf01282b35d2fddf9c1037243d21c"),
    "off_line": ("Racing/off-line/web_build/src/js/script.js",
        "9a5bdb2ef5087c8f4d6561299d996147952642ac4634053018e41733282cce30"),
}


@pytest.mark.parametrize("game_id", sorted(EXPECTED_PINS))
def test_local_reader_is_pinned_to_official_game_asset(game_id):
    path, expected = EXPECTED_PINS[game_id]
    reader = READERS[game_id]
    assert any(hook.path == path and hook.sha256 == expected for hook in reader.hooks)
    assert hashlib.sha256((ASSET_ROOT / path).read_bytes()).hexdigest() == expected


def test_cavebots_reader_replaces_only_pinned_wasm_and_matching_loader():
    reader = READERS["cavebots"]
    assert len(reader.hooks) == 2
    wasm, loader = reader.hooks
    assert wasm.transform is not None and loader.transform is not None
    assert hashlib.sha256((READER_ROOT / "main.wasm").read_bytes()).hexdigest() == \
        "7751b639d2dc3a2d51da372b498065a781f293aa5fc7965ea9232416bf1772dd"
    assert hashlib.sha256((READER_ROOT / "wasm_exec.js").read_bytes()).hexdigest() == \
        "da4261f1bf0918d28f2bffa2ec93435d3507e2f1053b61eaa5f8d4d1de5f1daa"


def test_gateway_bootstrap_registers_before_game_import_and_is_gateway_only(monkeypatch):
    assert should_register_gateway(command_line=b"python\0-m\0gga.gateway\0--game\0off_line\0")
    assert not should_register_gateway(command_line=b"python\0-m\0gga.runner\0")
    assert not should_register_gateway(command_line=b"python\0-m\0gga.agent_worker\0")
    fake_readers = type("Readers", (), {"READERS": {}})()
    modules = {}
    install_gateway_readers(fake_readers, modules)
    assert fake_readers.READERS == READERS
    pause = modules["gga.readers.pause"]
    assert pause.without_pause(READERS["off_line"]) is READERS["off_line"]
    assert pause.pause_input_script("off_line") == ""


def test_agent_process_does_not_load_local_evaluator_bootstrap():
    assert not should_register_gateway(command_line=b"python\0-m\0gga.agent_worker\0")
    assert not should_register_gateway(command_line=b"python\0agent.py\0")


def test_score_event_reconstruction_uses_periodic_and_final_evaluator_readings(tmp_path):
    steps = tmp_path / "steps.jsonl"
    steps.write_text("\n".join(json.dumps(row) for row in [
        {"elapsed_gameplay_s": 1.0, "frame": 20, "score": 0.0, "value": 0, "state": "playing"},
        {"elapsed_gameplay_s": 2.0, "frame": 40, "score": 0.2, "value": 1, "state": "playing"},
    ]) + "\n")
    trace = tmp_path / "trace.jsonl"
    trace.write_text(json.dumps({"sequence": 4, "event_id": "prior"}) + "\n")
    count = append_evaluator_score_events(
        steps_path=steps, trace_path=trace, game_id="blarglike", episode_id="ep1",
        run_id="run1", duration_s=3.0,
        final_reading={"score": 0.4, "raw_best": 2, "elapsed_s": 3.0,
                       "reading": {"state": "terminal", "value": 2, "best_value": 2}},
    )
    events = [json.loads(line) for line in trace.read_text().splitlines()]
    assert count == 3
    assert [event["sequence"] for event in events] == [4, 5, 6, 7]
    assert all(event["event_type"] == "evaluator.score" for event in events[1:])
    assert [event["payload"]["reading"]["value"] for event in events[1:]] == [0, 1, 2]
    assert [event["payload"]["score_delta"] for event in events[1:]] == [None, 1, 1]
    assert [event["payload"]["normalized_score_delta"] for event in events[1:]] == [None, .2, .2]
    assert [event["payload"]["reading"]["current_value"] for event in events[1:]] == [0, 1, 2]
    assert all(event["payload"]["evaluation_source"] == "local_gga_reader"
               for event in events[1:])
    assert append_evaluator_score_events(
        steps_path=steps, trace_path=trace, game_id="blarglike", episode_id="ep1",
        run_id="run1", duration_s=3.0,
        final_reading={"score": 0.4, "raw_best": 2, "elapsed_s": 3.0,
                       "reading": {"state": "terminal", "value": 2, "best_value": 2}},
    ) == 0


def test_local_evaluator_is_not_in_agent_observation_contract():
    from official_kaggle_gga.gga.protocol import Observation
    from official_kaggle_gga.gga.game import Game
    from types import SimpleNamespace
    fields = set(getattr(Observation, "__dataclass_fields__", {}))
    assert not any("score" in name.lower() or "evaluator" in name.lower() for name in fields)
    public_info = Game._info(SimpleNamespace(spec=SimpleNamespace(
        viewport=(640, 640), controls="public controls", published=True,
        id="off_line", title="Off Line", genre="Racing", description="public objective")), 60.0)
    assert not any("score" in key.lower() or "evaluator" in key.lower() for key in public_info)


@pytest.mark.parametrize("game_id", sorted(EXPECTED_PINS))
def test_official_reader_instrumentation_applies_pinned_hooks(game_id):
    from official_kaggle_gga.gga.state import instrument
    patched = instrument(READERS[game_id], ASSET_ROOT)
    assert patched
    if game_id == "cavebots":
        assert hashlib.sha256(patched["Strategy/cavebots/web_build/main.wasm"]).hexdigest() == \
            "7751b639d2dc3a2d51da372b498065a781f293aa5fc7965ea9232416bf1772dd"
        assert b"__ggaGroundTruthRead" in patched["Strategy/cavebots/web_build/wasm_exec.js"]
    else:
        assert b"__ggaGroundTruthRead" in next(iter(patched.values()))
