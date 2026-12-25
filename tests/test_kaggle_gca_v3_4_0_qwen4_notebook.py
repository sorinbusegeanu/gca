from __future__ import annotations

import hashlib
import json
from pathlib import Path
import zipfile


NOTEBOOK = Path("docs/gga-starter-qwen4-gcastarter-v3.4.0.ipynb")
SOURCE_INPUT = Path(".cache/kaggle-dataset/gcastarter-v3-4-0-source")
PPOCR_INPUT = Path(".cache/kaggle-dataset/gcastarter-ppocr-models")


def _sources(notebook):
    return ["".join(cell.get("source", ())) for cell in notebook["cells"]]


def test_v340_notebook_pins_current_gca_source_and_separate_ppocr_models():
    notebook = json.loads(NOTEBOOK.read_text())
    code = "\n".join(_sources(notebook))
    metadata = notebook["metadata"]["gca"]

    assert metadata["gcastarter_version"] == "V3.4.0"
    assert metadata["code_dataset"] == "zodrak/gcastarter-v3-4-0-source"
    assert metadata["ppocr_model_dataset"] == "zodrak/gcastarter-ppocr-models"
    assert metadata["ppocr_runtime_enabled"] is False
    assert "gcastarter-v3-4-0-source" in code
    assert "gcastarter-ppocr-models" in code
    assert "PPOCR_MODEL_MANIFEST['files']" in code
    assert "PPOCR model checksum mismatch" in code
    assert "gcastarter_ppocr_enabled': False" in code


def test_v340_source_archive_matches_notebook_manifest():
    notebook = json.loads(NOTEBOOK.read_text())
    metadata = notebook["metadata"]["gca"]
    manifest = json.loads((SOURCE_INPUT / "gcastarter-source-manifest.json").read_text())
    archive_path = SOURCE_INPUT / manifest["source_archive"]

    assert manifest["gcastarter_version"] == "V3.4.0"
    assert manifest["source_tree_sha256"] == metadata["source_tree_sha256"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == metadata["source_archive_sha256"]
    with zipfile.ZipFile(archive_path) as archive:
        embedded = json.loads(archive.read("gca_source/BUNDLE-MANIFEST.json"))
    assert embedded["revision"] == metadata["source_revision"]


def test_ppocr_dataset_has_only_model_files_and_verified_hashes():
    manifest = json.loads((PPOCR_INPUT / "ppocr-models-manifest.json").read_text())
    archive_path = PPOCR_INPUT / manifest["archive"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == manifest["archive_sha256"]

    with zipfile.ZipFile(archive_path) as archive:
        assert set(archive.namelist()) == {
            f"models/ocr/{name}" for name in manifest["files"]
        }
        for relative, digest in manifest["files"].items():
            assert hashlib.sha256(archive.read(f"models/ocr/{relative}")).hexdigest() == digest
    assert any(name.endswith("PP-OCRv6_tiny_det/inference.pdiparams") for name in manifest["files"])
    assert any(name.endswith("PP-OCRv5_mobile_rec/inference.pdiparams") for name in manifest["files"])


def test_qwen4_notebook_uses_multimodal_processor_and_keeps_specialists_unchanged():
    reference = json.loads(Path("docs/gga-starter-qwen4-35b-a3b.ipynb").read_text())
    notebook = json.loads(NOTEBOOK.read_text())
    code = _sources(notebook)

    assert "images.append(image.convert('RGB').copy())" in code[11]
    assert "processor(text=prompt, images=images or None, return_tensors='pt')" in code[11]
    assert "enable_thinking=bool(template_options.get('enable_thinking', False))" in code[11]
    assert [code[index] for index in range(5, 10)] == [
        "".join(reference["cells"][index].get("source", ())) for index in range(3, 8)
    ]
