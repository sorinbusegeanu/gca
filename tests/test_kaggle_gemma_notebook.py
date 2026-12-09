from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "docs" / "gca-v9-kaggle-submission-gemma4.ipynb"


def _notebook():
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))


def test_gemma_notebook_preserves_submission_inputs_and_pins_both_model_instances():
    notebook = _notebook()
    sources = notebook["metadata"]["kaggle"]["dataSources"]
    assert {source["sourceId"] for source in sources
            if source["sourceType"] == "modelInstanceVersion"} == {897258, 772127}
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


def test_gemma_stays_strategic_and_qwen_08b_is_the_only_tactical_model():
    notebook = _notebook()
    cells = ["".join(cell.get("source", [])) for cell in notebook["cells"]]
    source_bundle = cells[5]
    tactical = cells[11]
    serving = cells[9]
    smoke = cells[13]

    assert "EXPECTED_GCA_SOURCE_REVISION = '0ef993d858b4e0b37843ac0c4559aa1bc38242f7'" in source_bundle
    assert "'model': GCA_MODEL_ALIAS" in cells[9]
    assert "'model': QWEN_MODEL_ALIAS" in tactical
    assert "'endpoint': QWEN_TACTICAL_ENDPOINT" in tactical
    assert "GCA_SHARED_ENDPOINT" in tactical
    assert "AutoModelForMultimodalLM.from_pretrained" in cells[7]
    assert "QWEN_MODEL.generate" in serving
    assert "enable_thinking=False" in serving
    assert "tactical_client.health_check()" in smoke
    assert "Qwen3.5-0.8B tactical parser" in smoke


def test_qwen_empty_greedy_completion_has_bounded_recovery_and_diagnostic():
    notebook = _notebook()
    serving = "".join(notebook["cells"][9]["source"])
    assert "if schema and not _is_qwen_json_object(output):" in serving
    assert "do_sample=True" in serving
    assert "temperature=0.7" in serving
    assert "top_p=0.8" in serving
    assert "top_k=20" in serving
    assert "Qwen tactical generation produced no text" in serving
    assert "_clean_qwen_text" in serving


def test_qwen_response_cleanup_removes_invisible_format_controls():
    import ast
    import unicodedata

    notebook = _notebook()
    serving = "".join(notebook["cells"][9]["source"])
    module = ast.parse(serving)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "_clean_qwen_text")
    namespace = {"unicodedata": unicodedata}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "qwen-notebook-cell", "exec"), namespace)
    clean = namespace["_clean_qwen_text"]
    assert clean("\u200b\ufeff") == ""
    assert clean("\ufeff{\"kind\":\"abstain\"}\u200b") == '{"kind":"abstain"}'


def test_qwen_structured_retry_accepts_only_json_objects():
    import ast

    notebook = _notebook()
    serving = "".join(notebook["cells"][9]["source"])
    module = ast.parse(serving)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "_is_qwen_json_object")
    namespace = {"json": json}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "qwen-notebook-cell", "exec"), namespace)
    is_json_object = namespace["_is_qwen_json_object"]
    assert is_json_object('{"kind":"abstain"}')
    assert not is_json_object("")
    assert not is_json_object("the answer is abstain")
    assert not is_json_object("[]")


def test_gemma_kaggle_kernel_metadata_keeps_prior_sources_and_adds_pinned_qwen_version():
    import json
    from pathlib import Path

    metadata = json.loads((ROOT / ".cache/kaggle-kernel/gca-v9-submission-gemma4/kernel-metadata.json")
        .read_text(encoding="utf-8"))
    assert metadata["id"] == "zodrak/gca-v9-gga-submission-gemma4"
    assert "google/gemma-4/other/gemma-4-31b-it-qat-w4a16-ct/2" in metadata["model_sources"]
    assert "barnobarno/qwen3.5-0.8b/transformers/unsloth/1" in metadata["model_sources"]
    assert metadata["dataset_sources"] == ["zodrak/gca-v9-offline-source-bundle"]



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


def test_qwen_preflight_surfaces_http_error_body_for_runtime_diagnosis():
    import ast

    notebook = _notebook()
    smoke = "".join(notebook["cells"][13]["source"])
    assert "def raise_endpoint_preflight_error" in smoke
    module = ast.parse(smoke)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "raise_endpoint_preflight_error")
    namespace = {"json": json}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "notebook-smoke", "exec"), namespace)

    class ErrorWithResponse(Exception):
        response = type("Response", (), {"text": '{"detail":"CUDA out of memory"}'})()

    try:
        namespace["raise_endpoint_preflight_error"]("Qwen tactical", ErrorWithResponse())
    except RuntimeError as exc:
        assert "CUDA out of memory" in str(exc)
    else:
        raise AssertionError("the endpoint error detail should be included")


def test_qwen_endpoint_projects_model_json_onto_requested_schema():
    import ast

    notebook = _notebook()
    serving = "".join(notebook["cells"][9]["source"])
    module = ast.parse(serving)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "_conform_qwen_json_to_schema")
    namespace = {"json": json}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "qwen-notebook-cell", "exec"), namespace)
    schema = {"oneOf": [
        {"type": "object", "properties": {
            "kind": {"const": "candidate"}, "id": {"type": "string"},
            "behavior": {"type": "string"}, "expected_effect": {"type": "string"}},
         "additionalProperties": False},
        {"type": "object", "properties": {"kind": {"const": "abstain"},
                                               "reason": {"type": "string"}},
         "additionalProperties": False},
    ]}
    raw = ('{"kind":"candidate","id":"1","behavior":"wait",'
           '"expected_effect":"remain safe","confidence":0.87}')
    normalized = namespace["_conform_qwen_json_to_schema"](raw, schema)
    assert json.loads(normalized) == {
        "kind": "candidate", "id": "1", "behavior": "wait",
        "expected_effect": "remain safe"}


def test_qwen_prompt_summarizes_schema_instead_of_inserting_raw_oneof_json():
    import ast

    notebook = _notebook()
    serving = "".join(notebook["cells"][9]["source"])
    module = ast.parse(serving)
    function = next(node for node in module.body if isinstance(node, ast.FunctionDef)
                    and node.name == "_qwen_schema_instruction")
    namespace = {"json": json}
    exec(compile(ast.Module(body=[function], type_ignores=[]), "qwen-notebook-cell", "exec"), namespace)
    instruction = namespace["_qwen_schema_instruction"]({"schema": {"oneOf": [
        {"properties": {"kind": {"const": "candidate"}, "id": {"enum": ["1", "2"]},
                        "behavior": {"type": "string"}, "expected_effect": {"type": "string"}},
         "required": ["kind", "id", "behavior", "expected_effect"]},
        {"properties": {"kind": {"const": "abstain"},
                        "reason": {"enum": ["model_uncertain", "no_suitable_action"]}},
         "required": ["kind", "reason"]},
    ]}})
    assert 'top-level "kind" field' in instruction
    assert 'exactly one' in instruction
    assert 'id must be one of ["1","2"]' in instruction
    assert '"kind":"candidate"' in instruction
    assert "oneOf" not in instruction


def test_qwen_preflight_reports_raw_response_when_gca_parser_rejects_it():
    notebook = _notebook()
    smoke = "".join(notebook["cells"][13]["source"])
    assert "try:\n        parsed_tactical = parse_tactical_response(" in smoke
    assert "Qwen tactical parser rejected response" in smoke
    assert "tactical_text[:1000]" in smoke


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
    load = next(cell for cell in code_cells if "os.open(GEMMA_MODEL_FILE" in cell)
    setup = code_cells[2] + "\n" + load
    for required in (
        "import numpy as np", "import scipy", "import torch",
        "import loguru",
        "AutoModelForImageTextToText, AutoModelForMultimodalLM, AutoProcessor",
        "from compressed_tensors.offload import remove_dispatch",
    ):
        assert required in setup
    assert code_cells.index(code_cells[2]) < code_cells.index(load)


def test_submission_smoke_initializes_only_the_gca_hybrid_agent():
    notebook = _notebook()
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"]
                     if cell["cell_type"] == "code")
    assert "from agents.gga_adapter import Agent" in code
    assert "from harnesses.hybrid import HybridHarness" in code
    assert "isinstance(agent_probe.adapter.harness, HybridHarness)" in code
    assert "gga_starter_specialists" not in code


def test_v14_comparison_notebook_changes_only_the_gca_source_revision_gate():
    path = ROOT / "docs" / "gca-v9-kaggle-submission-gemma4-v14-latest-gca.ipynb"
    notebook = json.loads(path.read_text(encoding="utf-8"))
    inputs = notebook["metadata"]["kaggle"]["dataSources"]
    assert {row["sourceId"] for row in inputs if row["sourceType"] == "modelInstanceVersion"} == {897258}
    code = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    assert "EXPECTED_GCA_SOURCE_REVISION = '0ef993d858b4e0b37843ac0c4559aa1bc38242f7'" in code
    assert "QWEN_MODEL" not in code and "Qwen3.5" not in code
    assert "GCA V9 generalist agent initialized with Gemma strategic inference" in code
