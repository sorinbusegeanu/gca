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
    build_gcastarter_source_dataset,
    build_lumine2_server_archive,
    build_source_archive,
    deployment_agent_config,
    kaggle_runtime_requirements,
    pinned_lumine2_runtime_requirements,
    prepare_lumine2_model_input,
    verify_source_archive,
    verify_lumine2_server_archive,
    verify_bundle_directory,
    validate_served_model,
    write_shared_model_profile,
)


ROOT = Path(__file__).resolve().parents[1]


def _jpeg() -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "black").save(buffer, format="JPEG")
    return buffer.getvalue()


def test_bundle_payload_excludes_kaggle_stripped_dataset_metadata(tmp_path):
    from tools.kaggle_bundle import _bundle_payload_paths

    (tmp_path / "dataset-metadata.json").write_text("{}")
    (tmp_path / "requirements.lock").write_text("package==1.0\n")

    assert [path.name for path in _bundle_payload_paths(tmp_path)] == ["requirements.lock"]


def test_source_archive_contains_runtime_assets_and_verifiable_manifest(tmp_path):
    archive = tmp_path / "gca-source.zip"
    build_source_archive(ROOT, archive, revision="test-revision")

    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert "gca_source/agents/gga_adapter.py" in names
        assert "gca_source/agents/gga_starter_specialists/off_line.py" in names
        assert "gca_source/agents/gga_starter_specialists/blarglike.py" in names
        assert "gca_source/agents/gga_starter_specialists/asteroid_capitalist.py" in names
        assert "gca_source/agents/gga_starter_specialists/cavebots.py" in names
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


def test_gcastarter_code_dataset_records_release_and_exact_source_tree(tmp_path):
    source = tmp_path / "source"
    (source / "tools").mkdir(parents=True)
    (source / "agents").mkdir()
    (source / "tools/gcastarter.py").write_text(
        'VERSION = "V3.3.29"\nBENCHMARK_VERSION = "V3.3.29-GCA-Starter"\n')
    (source / "agents/gcastarter.py").write_text("# packaged agent\n")
    output = tmp_path / "dataset"

    manifest = build_gcastarter_source_dataset(
        source, output, dataset_id="zodrak/gcastarter-v3-3-29-source")

    assert manifest["gcastarter_version"] == "V3.3.29"
    assert manifest["benchmark_version"] == "V3.3.29-GCA-Starter"
    assert manifest["source_tree_sha256"]
    assert manifest["source_archive_sha256"] == hashlib.sha256(
        (output / "gcastarter-source.zip").read_bytes()).hexdigest()
    assert manifest["source_file_count"] == 2
    assert json.loads((output / "datasets-metadata.json").read_text())["id"] == (
        "zodrak/gcastarter-v3-3-29-source")
    assert json.loads((output / "dataset-metadata.json").read_text())["id"] == (
        "zodrak/gcastarter-v3-3-29-source")


def test_lumine2_archive_preserves_current_server_tree_and_provenance(tmp_path):
    source = tmp_path / "lumine-server"
    (source / "sash/assets").mkdir(parents=True)
    (source / "sash/server.py").write_text("# current server source\n")
    (source / "sash/assets/default_prompt.txt").write_text("prompt\n")
    (source / "tests").mkdir()
    (source / "tests/test_server.py").write_text("test\n")
    (source / ".venv/lib/python3.13").mkdir(parents=True)
    (source / ".venv/lib/python3.13/site.py").write_text("environment\n")
    (source / "pyproject.toml").write_text("[project]\nname='sash'\n")
    (source / "LICENSE").write_text("license\n")

    archive = build_lumine2_server_archive(source, tmp_path / "lumine2-server.zip",
                                            base_revision="base-commit")

    with zipfile.ZipFile(archive) as bundle:
        manifest = json.loads(bundle.read("lumine2_server/BUNDLE-MANIFEST.json"))
        names = set(bundle.namelist())
        assert manifest["base_revision"] == "base-commit"
        assert manifest["source_tree_sha256"]
        assert "lumine2_server/sash/server.py" in names
        assert "lumine2_server/sash/assets/default_prompt.txt" in names
        assert "lumine2_server/pyproject.toml" in names
        assert "lumine2_server/LICENSE" in names
        assert not any("tests/" in name or ".venv/" in name for name in names)
    assert verify_lumine2_server_archive(archive)["source_tree_sha256"] == manifest["source_tree_sha256"]


def test_lumine2_runtime_lock_keeps_cuda_pins_and_excludes_local_editables():
    requirements = pinned_lumine2_runtime_requirements("""
torch==2.12.0+cu130
torchvision==0.27.0+cu130
triton==3.7.0
-e git+https://example.invalid/Lumine2.git@abc#egg=sash
gca==0.1.0
""")

    assert "torch==2.12.0+cu130" in requirements
    assert "torchvision==0.27.0+cu130" in requirements
    assert "triton==3.7.0" in requirements
    assert "nvidia-cuda-nvcc==13.0.88" in requirements
    assert "nvidia-cuda-crt==13.0.88" in requirements
    assert "nvidia-nvvm==13.0.88" in requirements
    assert "nvidia-cuda-cccl==13.0.85" in requirements
    assert not any(item.startswith("-e ") or item.lower().startswith("gca==")
                   for item in requirements)


def test_snapshotted_wheel_filename_uses_valid_tag_separators():
    from packaging.utils import parse_wheel_filename

    from tools.kaggle_bundle import _snapshot_wheel_filename, _validate_wheel_filename

    filename = _snapshot_wheel_filename(
        "causal-conv1d", "1.6.2.post1", ["cp313-cp313-linux_x86_64"])

    assert filename == "causal_conv1d-1.6.2.post1-cp313-cp313-linux_x86_64.whl"
    assert parse_wheel_filename(filename)[0] == "causal-conv1d"
    with pytest.raises(ValueError, match="Invalid wheel filename"):
        _validate_wheel_filename("causal_conv1d-1.6.2.post1-cp313_cp313_linux_x86_64.whl")


def test_snapshotted_wheel_script_is_mapped_without_path_traversal():
    from tools.kaggle_bundle import _snapshot_wheel_member

    assert _snapshot_wheel_member(
        "torch", "2.12.0+cu130", Path("../../../bin/torchfrtrace")
    ).as_posix() == "torch-2.12.0+cu130.data/scripts/torchfrtrace"
    with pytest.raises(ValueError, match="Unsupported traversal"):
        _snapshot_wheel_member("torch", "2.12.0+cu130", Path("../../escape"))


def test_lumine2_runtime_lock_rejects_cpu_torch():
    with pytest.raises(ValueError, match="CUDA 13.0"):
        pinned_lumine2_runtime_requirements("torch==2.12.0\n")


def test_lumine2_model_input_stages_weights_with_kaggle_model_metadata(tmp_path):
    checkpoint = tmp_path / "checkpoint"
    checkpoint.mkdir()
    (checkpoint / "config.json").write_text('{"model_type":"qwen3_5"}')
    (checkpoint / "model.safetensors.index.json").write_text("{}")
    (checkpoint / "model-00001-of-00001.safetensors").write_bytes(b"weights")

    staged = prepare_lumine2_model_input(checkpoint, tmp_path / "model-input")

    assert (staged / "config.json").read_text() == '{"model_type":"qwen3_5"}'
    assert (staged / "model-00001-of-00001.safetensors").read_bytes() == b"weights"
    model = json.loads((staged / "model-metadata.json").read_text())
    instance = json.loads((staged / "model-instance-metadata.json").read_text())
    manifest = json.loads((staged / "LUMINE2-INPUT-MANIFEST.json").read_text())
    assert model["slug"] == "lumine2-en"
    assert model["isPrivate"] is True
    assert instance["framework"] == "transformers"
    assert instance["instanceSlug"] == "default"
    assert manifest["source"] == "LumineResearch/Lumine2-EN"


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


def test_kaggle_bundle_keeps_official_runner_playwright():
    requirements = kaggle_runtime_requirements(ROOT / "pyproject.toml")
    assert "scipy==1.18.1" in requirements
    assert not any(item.lower().startswith("playwright==") for item in requirements)


def test_unity_asset_reader_dependency_is_declared_as_an_installable_extra():
    import tomllib
    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert metadata["project"]["optional-dependencies"]["unity-assets"] == ["UnityPy==1.25.4"]


def test_deployment_config_uses_gca_and_shares_model_endpoint():
    from gca.gga_benchmark import _version_execution_profile

    config = deployment_agent_config(
        strategic_profile="/kaggle/working/gca-qwen.yaml",
        model_alias="qwen38-flashnext",
        endpoint="http://127.0.0.1:8001/v1",
        strategic_sampling={"temperature": 0.2, "max_tokens": 1400},
        tactical_options={"response_mode": "numeric", "temperature": 0.0},
    )

    assert "routing_mode" not in config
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


def test_agent_configuration_does_not_select_game_specific_controllers():
    config = deployment_agent_config(
        strategic_profile="profile.yaml", model_alias="flashnext",
        endpoint="http://127.0.0.1:8001/v1")
    assert config["agent_kind"] == "hybrid"
    assert "routing_mode" not in config
    assert "specialist_factories" not in config


def test_notebook_uses_repository_agent_and_shared_server_without_source_duplication():
    notebook_path = ROOT / "docs/gca-v9-kaggle-submission.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    sources = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])

    assert "agents.gga_adapter import Agent" in sources
    assert "GCA_GGA_ROUTING" not in sources
    assert "GGAInferenceServer" in sources
    assert "GCA_SHARED_ENDPOINT" in sources
    assert "BUNDLE-MANIFEST.json" in sources
    assert "expanded_source_available" in sources
    assert "Expanded GCA source checksum mismatch" in sources
    assert "from agents.gga_adapter import Agent" in sources
    assert "class Agent" not in sources
    assert '"routing_mode"' not in Path(
        ROOT / "tools/kaggle_bundle.py").read_text(encoding="utf-8")


def test_lumine2_notebook_uses_official_gga_agent_and_offline_sash_inputs():
    notebook_path = ROOT / "docs/gca-v9-kaggle-submission-lumine2.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    sources = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])

    assert "GGAInferenceServer" in sources
    assert "'agent_kind': LUMINE2_MODE" in sources
    assert 'LUMINE2_MODE = "lumine2-cpu"' in sources
    assert "LUMINE2_MODE = 'lumine2'" not in sources
    assert "starter specialist failed" not in sources
    assert "failures < 5" in (ROOT / "agents/gga_submission_router.py").read_text()
    assert "Lumine2-EN" in sources
    assert "nvidia-cuda-nvcc" in sources or "nvcc" in sources
    assert "--no-index" in sources
    assert "agents.gga_submission_router import SubmissionAgent as Agent" in sources
    assert "the original starter solvers" in sources
    assert "lumine2-cpu" in sources
    assert "five specialist step exceptions" in sources
    assert "AGENT_SOURCE_MANIFEST" in sources and "source_archive" in sources
    assert "EXPECTED_GCA_SOURCE_SHA256" in sources
    assert "force-thinking-steps" in sources or "FORCE_THINKING_STEPS" in sources
    assert "python_runtime_sha256" in sources
    assert "python313" in sources
    assert "LUMINE_BASE_PYTHON" in sources

