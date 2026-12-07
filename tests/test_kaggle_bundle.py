from __future__ import annotations

import hashlib
import io
import json
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
from PIL import Image

from tools.kaggle_bundle import (
    build_source_archive,
    deployment_agent_config,
    kaggle_runtime_requirements,
    verify_source_archive,
    verify_bundle_directory,
    validate_served_model,
    write_shared_model_profile,
)


ROOT = Path(__file__).resolve().parents[1]


def _jpeg() -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "black").save(buffer, format="JPEG")
    return buffer.getvalue()


def test_source_archive_contains_runtime_assets_and_verifiable_manifest(tmp_path):
    archive = tmp_path / "gca-source.zip"
    build_source_archive(ROOT, archive, revision="test-revision")

    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert "gca_source/agents/gga_adapter.py" in names
        assert "gca_source/agents/gga_starter_specialists/README.md" in names
        assert "gca_source/catalog/models/_base.py" in names
        assert "gca_source/env/browser_scripts/offline_network.js" in names
        assert "gca_source/docs/qwen-you-have-10-minutes-gga.ipynb" not in names
        assert "gca_source/tools/gga_local_evaluator/" not in names
        assert "gca_source/tools/abti/analysis.py" not in names
        assert "gca_source/gca/gga_benchmark.py" not in names
        assert not any("__pycache__" in name or name.startswith("gca_source/tests/")
                       for name in names)
        manifest = json.loads(bundle.read("gca_source/BUNDLE-MANIFEST.json"))
        assert manifest["revision"] == "test-revision"
        assert "agents/gga_adapter.py" in manifest["files"]

    assert verify_source_archive(archive)


def test_source_archive_verification_rejects_tampered_payload(tmp_path):
    archive = tmp_path / "gca-source.zip"
    build_source_archive(ROOT, archive, revision="test-revision")
    tampered = tmp_path / "tampered.zip"
    with zipfile.ZipFile(archive) as source, zipfile.ZipFile(tampered, "w") as target:
        for item in source.infolist():
            payload = source.read(item.filename)
            if item.filename.endswith("agents/gga_adapter.py"):
                payload += b"# changed\n"
            target.writestr(item, payload)
    with pytest.raises(ValueError, match="checksum"):
        verify_source_archive(tampered)


def test_verified_source_bundle_imports_official_agent_entrypoint(tmp_path):
    archive = build_source_archive(ROOT, tmp_path / "gca-source.zip", revision="test-revision")
    extracted = tmp_path / "extracted"
    extracted.mkdir()
    with zipfile.ZipFile(archive) as bundle:
        bundle.extractall(extracted)
    source_root = extracted / "gca_source"
    result = subprocess.run(
        [sys.executable, "-c",
         "from agents.gga_adapter import Agent; assert Agent.__name__ == 'Agent'; "
         "print(Agent.__module__)"],
        cwd=source_root, capture_output=True, text=True, check=True,
    )
    assert result.stdout.strip() == "agents.gga_adapter"


def test_outer_dataset_manifest_verifies_every_file_and_detects_corruption(tmp_path):
    (tmp_path / "gca-source.zip").write_bytes(b"source")
    (tmp_path / "requirements-py313.lock.txt").write_text("numpy==2.5.5\n")
    (tmp_path / "wheels").mkdir()
    wheel = tmp_path / "wheels" / "sample.whl"
    wheel.write_bytes(b"wheel")
    manifest = {
        "format": 1, "python": "3.13", "source_archive": "gca-source.zip",
        "files": {
            "gca-source.zip": hashlib.sha256(b"source").hexdigest(),
            "requirements-py313.lock.txt": hashlib.sha256(b"numpy==2.5.5\n").hexdigest(),
            "wheels/sample.whl": hashlib.sha256(b"wheel").hexdigest(),
        },
    }
    (tmp_path / "gca-kaggle-bundle.json").write_text(json.dumps(manifest))
    assert verify_bundle_directory(tmp_path)["python"] == "3.13"
    wheel.write_bytes(b"changed")
    with pytest.raises(ValueError, match="checksum"):
        verify_bundle_directory(tmp_path)


def test_model_readiness_requires_expected_served_identity():
    assert validate_served_model({"data": [{"id": "flashnext"}]}, "flashnext") == ("flashnext",)
    with pytest.raises(ValueError, match="does not serve"):
        validate_served_model({"data": [{"id": "other-model"}]}, "flashnext")


def test_kaggle_bundle_keeps_official_runner_playwright_and_adds_specialist_scipy():
    requirements = kaggle_runtime_requirements(ROOT / "pyproject.toml")
    assert "scipy==1.18.1" in requirements
    assert not any(item.lower().startswith("playwright==") for item in requirements)


def test_unity_asset_reader_dependency_is_declared_as_an_installable_extra():
    import tomllib
    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert metadata["project"]["optional-dependencies"]["unity-assets"] == ["UnityPy==1.25.4"]


def test_deployment_config_routes_submission_and_shares_model_endpoint():
    from gca.gga_benchmark import _version_execution_profile

    config = deployment_agent_config(
        strategic_profile="/kaggle/working/gca-qwen.yaml",
        model_alias="qwen38-flashnext",
        endpoint="http://127.0.0.1:8001/v1",
        strategic_sampling={"temperature": 0.2, "max_tokens": 1400},
        tactical_options={"response_mode": "numeric", "temperature": 0.0},
    )

    assert config["routing_mode"] == "submission"
    assert config["model_id"] == "/kaggle/working/gca-qwen.yaml"
    assert config["vlm_sampling"] == {"temperature": 0.2, "max_tokens": 1400}
    assert config["capabilities"]["tactical_vlm"] is True
    assert config["tactical_config"]["model"] == "qwen38-flashnext"
    assert config["tactical_config"]["endpoint"] == "http://127.0.0.1:8001/v1"
    canonical = _version_execution_profile("V9")
    defaults = deployment_agent_config(
        strategic_profile="profile.yaml", model_alias="flashnext",
        endpoint="http://127.0.0.1:8001/v1")
    assert defaults["response_mode"] == canonical["response_mode"]
    assert defaults["objective_reward_mode"] == canonical["objective_reward_mode"]
    assert defaults["capabilities"] == canonical["capabilities"]
    assert defaults["tactical_config"]["response_mode"] == canonical["tactical_response_mode"]
    assert defaults["tactical_config"]["adaptive_visual_input"] == canonical["tactical_adaptive_visual_input"]
    assert defaults["tactical_config"]["max_image_size"][0] == canonical["tactical_max_image"]
    assert defaults["tactical_config"]["max_output_tokens"] == canonical["tactical_max_output_tokens"]
    assert (defaults["tactical_config"]["temperature"],
            defaults["tactical_config"]["top_p"],
            defaults["tactical_config"]["top_k"]) == (0.0, 1.0, 1)


def test_shared_strategic_profile_uses_configured_served_model_and_sampling(tmp_path):
    from catalog.models import load_model

    path = write_shared_model_profile(
        tmp_path / "shared-qwen.yaml", model_alias="flashnext",
        endpoint="http://127.0.0.1:8001/v1", strategic_max_tokens=1536,
        strategic_temperature=0.35, strategic_top_p=0.9, strategic_top_k=11,
    )
    profile = load_model(str(path))
    assert profile.model == "flashnext"
    assert profile.base_url == "http://127.0.0.1:8001/v1"
    assert profile.max_tokens == 1536
    assert profile.request_options == {"temperature": 0.35, "top_p": 0.9, "top_k": 11}
    assert profile.thinking_request("medium")["chat_template_kwargs"]["enable_thinking"] is True
    assert profile.thinking_request("off")["chat_template_kwargs"]["enable_thinking"] is False


def test_agent_factory_passes_independent_strategic_sampling(monkeypatch, tmp_path):
    from agents.gga_adapter import _default_harness_factory

    captured = {}

    class Harness:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    import harnesses.hybrid
    monkeypatch.setattr(harnesses.hybrid, "HybridHarness", Harness)
    config = deployment_agent_config(
        strategic_profile="profile.yaml", model_alias="flashnext",
        endpoint="http://127.0.0.1:8001/v1",
        strategic_sampling={"temperature": 0.4, "top_p": 0.85, "max_tokens": 1200},
    )
    _default_harness_factory(config)
    assert captured["config"].sampling == {
        "temperature": 0.4, "top_p": 0.85, "max_tokens": 1200,
    }


def test_submission_adapter_routes_four_games_to_specialists_and_other_games_to_gca(tmp_path, monkeypatch):
    from agents.gga_adapter import GGAAgentAdapter, _starter_specialist_factories
    from tools.gga_runtime import discover_official_gga_runtime

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "kaggle-route-test")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol
    seen: list[str] = []

    class Specialist:
        def __init__(self, game_id: str):
            self.game_id = game_id

        def step(self, obs, tools):
            seen.append(self.game_id)
            return protocol.Action("skip", {}, {"route": self.game_id})

    class FallbackHarness:
        async def reset(self, context, *, preserve_history=False):
            return None

    game_ids = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")
    assert set(_starter_specialist_factories()) == set(game_ids)
    adapter = GGAAgentAdapter(
        runtime=runtime,
        harness=FallbackHarness(),
        routing_mode="submission",
        specialist_factories={game: lambda game=game: Specialist(game) for game in game_ids},
        decision_timeout_s=0.15,
    )
    try:
        for frame, game_id in enumerate(game_ids):
            obs = protocol.Observation(
                image=_jpeg(), elapsed_s=0.0,
                info={"game_id": game_id, "description": "", "controls": "",
                      "width": 320, "height": 200}, frame=frame)
            result = adapter.step(obs, protocol.tools(320, 200))
            assert result.meta["route"] == game_id
        unknown = protocol.Observation(
            image=_jpeg(), elapsed_s=0.0,
            info={"game_id": "unfamiliar", "description": "Use arrows.",
                  "controls": "Arrow keys", "width": 320, "height": 200}, frame=10)
        result = adapter.step(unknown, protocol.tools(320, 200))
        assert result.tool == "skip"  # GCA harness activation is asynchronous.
        assert adapter._active_specialist is None
        assert adapter.harness.__class__.__name__ == "FallbackHarness"
        assert tuple(seen) == game_ids
    finally:
        adapter.close()


def test_notebook_uses_repository_agent_and_shared_server_without_source_duplication():
    notebook_path = ROOT / "docs/gca-v9-kaggle-submission.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    sources = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])

    assert "agents.gga_adapter import Agent" in sources
    assert "submission" in sources
    assert "GGAInferenceServer" in sources
    assert "GCA_SHARED_ENDPOINT" in sources
    assert "BUNDLE-MANIFEST.json" in sources
    assert "expanded_source_available" in sources
    assert "Expanded GCA source checksum mismatch" in sources
    assert "from agents.gga_adapter import Agent" in sources
    assert "class Agent" not in sources
    assert '"routing_mode": "submission"' in Path(
        ROOT / "tools/kaggle_bundle.py").read_text(encoding="utf-8")

