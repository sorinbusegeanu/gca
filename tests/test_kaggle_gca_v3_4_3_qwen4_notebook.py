from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tarfile
import zipfile


NOTEBOOK = Path("docs/gga-starter-qwen4-gcastarter-v3.4.3.ipynb")
SOURCE_INPUT = Path(".cache/kaggle-dataset/gcastarter-v3-4-3-source")
PPOCR_INPUT = Path(".cache/kaggle-dataset/gcastarter-ppocr-models")
RUNTIME_INPUT = Path(".cache/kaggle-dataset/gcastarter-ppocr-runtime-v342-py313")
RUNTIME_ARCHIVE = RUNTIME_INPUT / "ppocr-site-packages.tar.gz"


def _sources(notebook):
    return ["".join(cell.get("source", ())) for cell in notebook["cells"]]


def test_v342_notebook_enables_and_smokes_offline_ppocrv6():
    notebook = json.loads(NOTEBOOK.read_text())
    code = "\n".join(_sources(notebook))
    metadata = notebook["metadata"]["gca"]

    assert metadata["gcastarter_version"] == "V3.4.3"
    assert metadata["code_dataset"] == "zodrak/gcastarter-v3-4-3-source"
    assert metadata["ppocr_model_dataset"] == "zodrak/gcastarter-ppocr-models"
    assert metadata["ppocr_runtime_dataset"] == "zodrak/gcastarter-ppocr-runtime-v342"
    assert metadata["ppocr_runtime_enabled"] is True
    assert "'gcastarter_ppocr_enabled': True" in code
    assert "PP-OCRv6 GPU smoke passed" in code
    assert "ppocr_smoke_worker.inference_device != 'gpu:0'" in code
    assert "PPOCR_RUNTIME_ARCHIVE" in code
    assert "tarfile.open(PPOCR_RUNTIME_ARCHIVE, 'r|gz')" in code
    assert "archive.extract(item, PPOCR_RUNTIME_ROOT, filter='data')" in code


def test_v342_source_archive_and_manifest_match_notebook():
    notebook = json.loads(NOTEBOOK.read_text())
    metadata = notebook["metadata"]["gca"]
    manifest = json.loads((SOURCE_INPUT / "gcastarter-source-manifest.json").read_text())
    archive_path = SOURCE_INPUT / manifest["source_archive"]

    assert manifest["gcastarter_version"] == "V3.4.3"
    assert manifest["source_tree_sha256"] == metadata["source_tree_sha256"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == metadata["source_archive_sha256"]
    with zipfile.ZipFile(archive_path) as archive:
        embedded = json.loads(archive.read("gca_source/BUNDLE-MANIFEST.json"))
    assert embedded["revision"] == metadata["source_revision"]


def test_ppocr_model_input_contains_v6_detector_and_recognizer():
    manifest = json.loads((PPOCR_INPUT / "ppocr-models-manifest.json").read_text())
    archive_path = PPOCR_INPUT / manifest["archive"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == manifest["archive_sha256"]
    assert any(name.endswith("PP-OCRv6_tiny_det/inference.pdiparams") for name in manifest["files"])
    assert any(name.endswith("PP-OCRv6_tiny_rec/inference.pdiparams") for name in manifest["files"])
    assert not any("PP-OCRv5" in name for name in manifest["files"])

    with zipfile.ZipFile(archive_path) as archive:
        assert set(archive.namelist()) == {f"models/ocr/{name}" for name in manifest["files"]}
        for name, digest in manifest["files"].items():
            assert hashlib.sha256(archive.read(f"models/ocr/{name}")).hexdigest() == digest


def test_ppocr_runtime_archive_is_pinned_and_matches_notebook():
    notebook = json.loads(NOTEBOOK.read_text())
    metadata = notebook["metadata"]["gca"]
    manifest = json.loads((RUNTIME_INPUT / "ppocr-runtime-manifest.json").read_text())
    archive_path = RUNTIME_ARCHIVE
    assert manifest["python_version"] == "3.13.18"
    part_digest = hashlib.sha256()
    for part in manifest["parts"]:
        part_path = RUNTIME_INPUT / part["name"]
        assert part_path.stat().st_size == part["size_bytes"]
        assert hashlib.sha256(part_path.read_bytes()).hexdigest() == part["sha256"]
        with part_path.open("rb") as source:
            while block := source.read(8 * 1024 * 1024):
                part_digest.update(block)
    assert part_digest.hexdigest() == manifest["archive_sha256"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == manifest["archive_sha256"]
    assert manifest["archive_sha256"] == metadata["ppocr_runtime_archive_sha256"]
    with tarfile.open(archive_path, "r:gz") as archive:
        assert archive.getmember("site-packages/paddle/__init__.py").isfile()
        assert archive.getmember("site-packages/paddleocr/__init__.py").isfile()
        assert archive.getmember("site-packages/paddlex/__init__.py").isfile()


def test_qwen4_multimodal_path_and_specialist_implementations_are_preserved():
    reference = json.loads(Path("docs/gga-starter-qwen4-35b-a3b.ipynb").read_text())
    notebook = json.loads(NOTEBOOK.read_text())
    code = _sources(notebook)

    assert "images.append(image.convert('RGB').copy())" in code[11]
    assert "processor(text=prompt, images=images or None, return_tensors='pt')" in code[11]
    assert "'setuptools': sorted(wheelhouse.glob('setuptools-80.9.0-*.whl'))" in '\n'.join(code)
    assert "'setuptools==80.9.0'" in '\n'.join(code)
    assert "'--no-deps'" in '\n'.join(code)
    assert "sys.path.insert(0, str(PPOCR_SITE_PACKAGES))" in '\n'.join(code)
    assert "--no-deps --find-links {kit}/wheels playwright compressed-tensors" in '\n'.join(code)
    assert [code[index] for index in range(5, 10)] == [
        "".join(reference["cells"][index].get("source", ())) for index in range(3, 8)
    ]


def test_qwen4_accelerated_kernels_are_installed_and_exercised_in_smoke():
    notebook = json.loads(NOTEBOOK.read_text())
    code = "\n".join(_sources(notebook))

    assert "causal_conv1d-1.7.0*cu.12.8.torch.2.11-*.whl" in code
    assert "flash_linear_attention-0.6.2-*.whl" in code
    assert "fla_core-0.6.2-*.whl" in code
    assert "triton-3.9.0-cp312-abi3-*.whl" in code
    assert "flash-linear-attention==0.6.2" in code
    assert "fla-core==0.6.2" in code
    assert "triton==3.9.0" in code
    assert "from fla.ops.gated_delta_rule import chunk_gated_delta_rule, fused_recurrent_gated_delta_rule" in code
    assert "triton={triton.__version__}" in code
    assert "causal_conv_source.name.replace('1.7.0cu.', '1.7.0+cu.')" in code
    assert "str(causal_conv_wheel)" in code
    wheelhouse = Path(".cache/qwen4-transformers-deps")
    wheel_manifest = {
        line.split("  ", 1)[1]: line.split("  ", 1)[0]
        for line in (wheelhouse / "wheel-sha256.txt").read_text().splitlines()
    }
    wheel = next(wheelhouse.glob("causal_conv1d-1.7.0+cu.12.8.torch.2.11-*.whl"))
    assert hashlib.sha256(wheel.read_bytes()).hexdigest() == wheel_manifest[wheel.name]
    for pattern in (
        "flash_linear_attention-0.6.2-*.whl",
        "fla_core-0.6.2-*.whl",
        "triton-3.9.0-cp312-abi3-*.whl",
    ):
        wheel = next(wheelhouse.glob(pattern))
        assert hashlib.sha256(wheel.read_bytes()).hexdigest() == wheel_manifest[wheel.name]
    assert "import causal_conv1d_cuda" in code
    assert "multimodal_warmup_ms" in code
    assert "multimodal_steady_state_ms" in code
    assert "traceback.print_exc()" in code
    assert "generated = model.generate(**inputs, max_new_tokens=max_tokens, do_sample=False)" in code
    assert "prompt_lookup_num_tokens=20" not in code
    assert "LinearAttentionLayer.update_recurrent_state = _qwen4_update_recurrent_state" in code
    assert "last_state.shape[1] == 2 * cached.shape[1]" in code
    assert "Qwen4 recurrent cache resized for grouped value heads" in code
    assert "Qwen4 non-JSON decoded output" in code
    assert "Qwen4 schema warm-up returned non-JSON content" in code
