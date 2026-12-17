from __future__ import annotations

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "docs" / "gca-v9-kaggle-submission-gemma4-gamescaling.ipynb"
MODEL_META = ROOT / ".cache" / "kaggle-kernel" / "gca-v9-submission-gemma4-gamescaling" / "kernel-metadata.json"


def _notebook():
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))


def test_gamescaling_notebook_is_separate_and_preserves_v25_inputs():
    notebook = _notebook()
    metadata = notebook["metadata"]["kaggle"]
    assert notebook["metadata"]["gca"]["source_script_version_id"] == "380014309"
    assert notebook["metadata"]["gca"]["baseline_score"] == 0.219
    assert {row["sourceId"] for row in metadata["dataSources"]
            if row["sourceType"] == "modelInstanceVersion"} == {897258, 801539}
    assert {row["sourceId"] for row in metadata["dataSources"]
            if row["sourceType"] != "modelInstanceVersion"} == {165501, 20607874}
    text = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    assert "THUSI-Lab/GameScaling-0.8B-S3" in text
    assert "gca-v9-gemma4-v25-source-bundle" in text
    assert "QWEN_MODEL" not in text
    assert "QWEN_TACTICAL_ENDPOINT" not in text


def test_gamescaling_notebook_keeps_native_adapter_and_tactical_bridge():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                      if cell["cell_type"] == "code")
    for required in (
        "GameScalingProposalClient", "build_system_prompt", "gamescaling_action_to_gca",
        "continue_final_message=True",
        "GameScalingTacticalClient", "ACTION_END", "parse_tactical_response",
        "AutoModelForMultimodalLM", "chat_template.jinja", "StoppingCriteriaList",
        "dtype=torch.bfloat16",
        "GGAInferenceServer().run()",
    ):
        assert required in code
    assert "deployment_agent_config(" in code
    assert "GCA_MODEL_ALIAS = 'gemma4'" in code
    assert "GCA_STRATEGIC = {" in code
    assert "Expected one NVIDIA RTX PRO 6000 GPU" in code
    assert "gamescaling_dtype" not in code


def test_gamescaling_notebook_cells_compile_and_bundle_adapter_matches_repository():
    notebook = _notebook()
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] == "code":
            ast.parse("".join(cell.get("source", [])), filename=f"notebook-cell-{index}")
    bundle_cell = "".join(notebook["cells"][5]["source"])
    module = ast.parse(bundle_cell)
    assignment = next(node for node in module.body if isinstance(node, ast.Assign) and
                      any(isinstance(target, ast.Name) and target.id == "GCA_GAMESCALING_SOURCE"
                          for target in node.targets))
    namespace = {}
    exec(compile(ast.Module(body=[assignment], type_ignores=[]), "adapter-overlay", "exec"), namespace)
    hashes = notebook["metadata"]["gca"]["gamescaling_adapter_sha256"]
    assert set(hashes) == set(namespace["GCA_GAMESCALING_SOURCE"])
    import hashlib
    for relative, embedded in namespace["GCA_GAMESCALING_SOURCE"].items():
        assert hashes[relative] == hashlib.sha256(embedded.encode()).hexdigest()
        if relative.endswith("__init__.py"):
            assert embedded == ""
        else:
            assert embedded.strip()


def test_gamescaling_kernel_metadata_uses_offline_rtx_pro_model_inputs():
    metadata = json.loads(MODEL_META.read_text(encoding="utf-8"))
    assert metadata["id"] == "zodrak/gca-v9-gga-submission-gemma4-gamescaling"
    assert metadata["enable_internet"] == "false"
    assert metadata["machine_shape"] == "NvidiaRtxPro6000"
    assert "zodrak/gca-v9-gemma4-v25-source-bundle" in metadata["dataset_sources"]
    assert "google/gemma-4/other/gemma-4-31b-it-qat-w4a16-ct/2" in metadata["model_sources"]
    assert "zodrak/gca-gamescaling-0-8b-s3/PyTorch/default/1" in metadata["model_sources"]
