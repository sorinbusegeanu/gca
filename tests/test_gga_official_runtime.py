from __future__ import annotations

import sys
from pathlib import Path

import pytest

from tools.gga_runtime import OfficialGGARuntime, discover_official_gga_runtime


ROOT = Path(__file__).resolve().parents[1]


def test_discovery_uses_pinned_official_checkout_and_real_protocol():
    runtime = discover_official_gga_runtime(project_root=ROOT)

    assert runtime.root == ROOT / "official_kaggle_gga"
    assert runtime.harness_commit == "5069720c6bd5b522081fedc2257be4952b14ae92"
    assert runtime.protocol_api_version == "1.3"
    assert runtime.game_module.is_file()
    assert runtime.runner_module.is_file()


def test_runtime_imports_official_observation_and_validates_action_schema():
    runtime = discover_official_gga_runtime(project_root=ROOT)
    runtime.activate()
    protocol = runtime.protocol

    observation = protocol.Observation(
        image=b"jpeg-frame",
        elapsed_s=0.2,
        info={"game_id": "unfamiliar", "width": 1600, "height": 1000},
        frame=4,
    )
    action = protocol.Action("press_key", {"key": "Space"})

    assert isinstance(observation, protocol.Observation)
    assert protocol.validate(action.tool, action.params, 1600, 1000)
    assert [item.name for item in protocol.tools(1600, 1000) if item.name == "sequence"] == ["sequence"]


def test_runtime_rejects_mismatched_source_revision(tmp_path):
    root = tmp_path / "official_kaggle_gga"
    (root / "gga").mkdir(parents=True)
    (root / "gga" / "protocol.py").write_text('API_VERSION = "1.3"\n')
    (root / "gga" / "game.py").write_text("")
    (root / "gga" / "runner.py").write_text("")
    (root / "dataset_provenance.json").write_text(
        '{"harness_commit":"unexpected","harness_dirty":false}'
    )

    with pytest.raises(ValueError, match="revision mismatch"):
        discover_official_gga_runtime(project_root=tmp_path)
