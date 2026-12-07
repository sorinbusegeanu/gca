from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "docs" / "gca-v9-kaggle-submission-gemma4.ipynb"


def _notebook():
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))


def test_gemma_notebook_preserves_submission_inputs_and_pins_gemma_instance():
    notebook = _notebook()
    sources = notebook["metadata"]["kaggle"]["dataSources"]
    assert {source["sourceId"] for source in sources
            if source["sourceType"] == "modelInstanceVersion"} == {897258}
    assert any(source["sourceType"] == "competition" and source["sourceId"] == 165501
               for source in sources)
    assert any(source["sourceType"] == "datasetVersion" and source["sourceId"] == 20607874
               for source in sources)
    text = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    assert "GCA_GGA_ROUTING'] = 'submission'" in text
    assert all(game in text for game in ("asteroid_capitalist", "blarglike", "cavebots", "off_line"))


def test_gemma_notebook_uses_starter_loading_and_deterministic_multimodal_generation():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    for required in (
        "ThreadPoolExecutor(16)", "AutoModelForImageTextToText", "AutoProcessor",
        "config.quantization_config['dequantize'] = True", "torch.bfloat16",
        "device_map='cuda'", "remove_dispatch(model)", "do_sample=False",
        "prompt_lookup_num_tokens=20", "images=images", "max_new_tokens=max_tokens",
    ):
        assert required in code


def test_gemma_notebook_has_offline_gca_and_submission_smoke_checks():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    for required in (
        "GCA_SHARED_ENDPOINT", "TACTICAL_STRUCTURED_SYSTEM_PROMPT",
        "parse_tactical_response", "response_format", "GGAInferenceServer().run()",
        "routing_mode", "specialist_factories",
    ):
        assert required in code



def test_gemma_notebook_has_valid_code_cell_schema():
    notebook = _notebook()
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code":
            assert "outputs" in cell
            assert "execution_count" in cell


def test_gemma_starts_official_server_after_runtime_preflight():
    notebook = _notebook()
    cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
             if cell["cell_type"] == "code"]
    final_cell = cells[-1]
    assert "smoke_tactical_config = replace(tactical_config, timeout_s=180.0)" in final_cell
    assert final_cell.rstrip().endswith("GGAInferenceServer().run()")


def test_numpy_is_imported_only_after_offline_dependency_installation():
    notebook = _notebook()
    code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
                  if cell["cell_type"] == "code"]
    setup = code_cells[1]
    bundle = code_cells[2]
    assert "import numpy" not in setup
    assert bundle.index("subprocess.run([") < bundle.index("import numpy as np")
