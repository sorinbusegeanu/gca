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
    assert "GCA_GGA_ROUTING" not in text
    assert "gga_starter_specialists" not in text


def test_gemma_notebook_uses_starter_loading_and_deterministic_multimodal_generation():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    for required in (
        "ThreadPoolExecutor(16)", "AutoModelForImageTextToText", "AutoProcessor",
        "config.quantization_config['dequantize'] = False", "torch.float16",
        "device_map='auto'", "remove_dispatch(model)", "do_sample=False",
        "prompt_lookup_num_tokens=20", "images=images", "max_new_tokens=max_tokens",
    ):
        assert required in code


def test_gemma_notebook_targets_rtx_pro_6000_and_checks_single_gpu_placement():
    notebook = _notebook()
    text = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    metadata = notebook["metadata"]["kaggle"]
    assert metadata["accelerator"] == "nvidiaRtxPro6000"
    assert "NVIDIA RTX PRO 6000" in text
    assert "torch.cuda.device_count() < 1" in text
    assert "Gemma has no parameters resident on a CUDA GPU after loading" in text
    assert "model_cuda_device_ids(MODEL)" in text
    assert "for parameter in model.parameters()" in text
    assert "if len(gpu_ids) != 1" in text
    assert "MODEL.hf_device_map" not in text


def test_gemma_gpu_placement_check_supports_model_without_hf_device_map():
    import ast
    from types import SimpleNamespace

    notebook = _notebook()
    cell = next("".join(cell.get("source", [])) for cell in notebook["cells"]
                if cell["cell_type"] == "code" and "def model_cuda_device_ids" in
                "".join(cell.get("source", [])))
    module = ast.parse(cell)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "model_cuda_device_ids")
    namespace = {"torch": SimpleNamespace(cuda=SimpleNamespace(current_device=lambda: 0))}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "notebook-cell", "exec"), namespace)

    class GemmaWrapperWithoutDeviceMap:
        def parameters(self):
            return [SimpleNamespace(device=SimpleNamespace(type="cuda", index=0)),
                    SimpleNamespace(device=SimpleNamespace(type="meta", index=None))]

    assert namespace["model_cuda_device_ids"](GemmaWrapperWithoutDeviceMap()) == {0}


def test_gemma_notebook_has_offline_gca_and_submission_smoke_checks():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    for required in (
        "GCA_SHARED_ENDPOINT", "TACTICAL_STRUCTURED_SYSTEM_PROMPT",
        "parse_tactical_response", "response_format", "GGAInferenceServer().run()",
        "agent_probe = Agent()", "isinstance(agent_probe.adapter.harness, HybridHarness)",
    ):
        assert required in code
    assert "routing_mode" not in code
    assert "specialist" not in code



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


def test_numpy_is_imported_after_bundle_verification_without_global_reinstall():
    notebook = _notebook()
    code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
                  if cell["cell_type"] == "code"]
    setup = code_cells[1]
    bundle = code_cells[2]
    assert "import numpy" not in setup
    assert "'-r', str(requirements)" not in bundle
    assert bundle.index("import numpy as np") > bundle.index("EXPECTED_GCA_SOURCE_REVISION")


def test_gemma_preserves_kaggle_numerical_stack_during_dependency_setup():
    notebook = _notebook()
    code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
                  if cell["cell_type"] == "code"]
    setup = code_cells[1]
    bundle = code_cells[2]
    assert "--no-deps" in setup
    assert "pip install -q" not in setup
    assert "'loguru'" in setup
    assert "'-r', str(requirements)" not in bundle
    assert "importlib.util.find_spec(module) is None" in bundle
    assert "missing_runtime_wheels" in bundle
    assert "'--no-deps'" in bundle
    assert "numpy==2.5.5" not in bundle
    assert "('scipy', 'scipy==1.18.1')" in bundle


def test_gemma_installs_offline_scipy_when_the_runtime_image_lacks_it():
    notebook = _notebook()
    code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
                  if cell["cell_type"] == "code"]
    bundle = code_cells[2]
    assert "('scipy', 'scipy==1.18.1')" in bundle
    assert "if importlib.util.find_spec(module) is None" in bundle
    assert "'--find-links', str(wheels), *missing_runtime_wheels" in bundle
    assert "import scipy" in code_cells[2]


def test_gemma_imports_model_and_numeric_stack_before_reading_weights():
    notebook = _notebook()
    code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]
                  if cell["cell_type"] == "code"]
    bundle = code_cells[2]
    load = next(cell for cell in code_cells if "os.open(GEMMA_MODEL_FILE" in cell)
    for required_import in (
        "import numpy as np", "import scipy", "import torch",
        "import loguru",
        "from transformers import AutoConfig, AutoModelForImageTextToText, AutoProcessor",
        "from compressed_tensors.offload import remove_dispatch",
    ):
        assert required_import in bundle
    assert code_cells.index(bundle) < code_cells.index(load)


def test_submission_smoke_initializes_only_the_gca_hybrid_agent():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    assert "from agents.gga_adapter import Agent" in code
    assert "from harnesses.hybrid import HybridHarness" in code
    assert "isinstance(agent_probe.adapter.harness, HybridHarness)" in code
    assert "gga_starter_specialists" not in code
