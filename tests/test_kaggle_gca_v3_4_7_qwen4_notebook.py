from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
import zipfile


NOTEBOOK = Path("docs/gga-starter-qwen4-gcastarter-v3.4.7.ipynb")
SOURCE_INPUT = Path(".cache/kaggle-dataset/gcastarter-v3-4-7-source")


def test_v347_notebook_uses_requested_local_strategic_settings():
    notebook = json.loads(NOTEBOOK.read_text())
    metadata = notebook["metadata"]["gca"]
    config_cells = [cell for cell in notebook["cells"]
        if cell.get("cell_type") == "code" and "AGENT_CONFIG = {" in "".join(cell.get("source", ()))]
    assignments = [node for cell in config_cells
        for node in ast.walk(ast.parse("".join(cell.get("source", ()))))
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "AGENT_CONFIG"
            for target in node.targets)]
    assignment = assignments[0]
    config = {ast.literal_eval(key): ast.literal_eval(value)
        for key, value in zip(assignment.value.keys, assignment.value.values)
        if isinstance(key, ast.Constant) and isinstance(value, ast.Constant)}

    assert metadata["gcastarter_version"] == "V3.4.7"
    assert metadata["code_dataset"] == "zodrak/gcastarter-v3-4-7-source"
    assert config["gcastarter_strategic_prompt_variant"] == "v6"
    assert config["gamescaling_reasoning"] is False
    assert config["gamescaling_reasoning_effort"] == "off"
    assert config["gcastarter_max_scripts"] == 10
    assert config["gcastarter_max_words"] == 100
    assert config["gcastarter_llm_frequency_s"] == 12.0
    assert config["gcastarter_screenshot_frequency_s"] == 0.6
    assert config["gcastarter_max_images"] == 10


def test_v347_notebook_source_input_matches_packaged_manifest():
    notebook = json.loads(NOTEBOOK.read_text())
    metadata = notebook["metadata"]["gca"]
    manifest = json.loads((SOURCE_INPUT / "gcastarter-source-manifest.json").read_text())
    archive_path = SOURCE_INPUT / manifest["source_archive"]

    assert manifest["gcastarter_version"] == "V3.4.7"
    assert manifest["dataset_id"] == metadata["code_dataset"]
    assert manifest["source_revision"] == metadata["source_revision"]
    assert manifest["source_tree_sha256"] == metadata["source_tree_sha256"]
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == metadata["source_archive_sha256"]
    with zipfile.ZipFile(archive_path) as archive:
        embedded = json.loads(archive.read("gca_source/BUNDLE-MANIFEST.json"))
    assert embedded["revision"] == metadata["source_revision"]

