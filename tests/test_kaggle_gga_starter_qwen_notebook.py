import json
from pathlib import Path


NOTEBOOK = Path("docs/gga-starter-qwen4-35b-a3b.ipynb")


def test_qwen4_starter_notebook_has_offline_model_and_hardware_contract():
    notebook = json.loads(NOTEBOOK.read_text())
    code = "\n".join("".join(cell.get("source", ())) for cell in notebook["cells"]
                    if cell.get("cell_type") == "code")

    assert "xgrammar.__version__" not in code
    assert "importlib.metadata.version('xgrammar')" in code
    assert "transformers-5.26.0-*.whl" in code
    assert "'transformers': sorted(wheelhouse.glob('transformers-5.26.0-*.whl'))" in code
    assert "transformers==5.26.0" in code
    assert "--no-index" in code
    assert "--find-links" in code
    assert "os.environ['USE_HUB_KERNELS'] = 'YES'" in code
    assert "os.environ['HF_HUB_OFFLINE'] = '1'" in code
    assert "load_finegrained_fp8_kernel()" in code
    setup = "".join(json.loads(NOTEBOOK.read_text())["cells"][1]["source"])
    assert setup.index("HF_HUB_OFFLINE") < setup.index("import torch")
    assert "model.generate(**inputs, **generation, prompt_lookup_num_tokens=20)" in code
    assert "Verified offline finegrained-FP8 grouped matmul kernel" in code
    assert "causal_conv1d-1.7.0*cu.12.8.torch.2.11-cp313-cp313-*.whl" in code
    assert "causal_source.name.replace('causal_conv1d-1.7.0cu.', 'causal_conv1d-1.7.0+cu.')" in code
    assert "--find-links', str(runtime_wheelhouse)" in code
    assert "causal-conv1d==1.7.0+cu.12.8.torch.2.11" not in code
    assert "--no-deps" in code and "str(causal_runtime_wheel)" in code
    assert "causal-conv1d==1.7.0+cu.12.8.torch.2.11" not in code
    assert "import causal_conv1d" in code
    assert "FLA 0.4.2 is incompatible" in code
    assert "os.environ['KERNELS_CACHE'] = str(kernel_cache)" in code
    assert "finegrained-fp8-cache-manifest.json" in code
    assert "kernels==0.19.3" in code
    assert "GGA Starter Qwen4 V10" in "".join(json.loads(NOTEBOOK.read_text())["cells"][0]["source"])
    assert "use_kernels=False" in code
    assert "qwen4-35b-a3b-fp8" in code.lower()
    assert "RTX PRO 6000" in code
    assert "AutoModelForMultimodalLM.from_pretrained" in code
    assert "GGAInferenceServer().run()" in code
    assert "KAGGLE_IS_COMPETITION_RERUN" in code


def test_qwen4_planner_exposes_failures_and_requires_a_valid_applied_vlm_plan():
    notebook = json.loads(NOTEBOOK.read_text())
    code = "\n".join("".join(cell.get("source", ())) for cell in notebook["cells"]
                    if cell.get("cell_type") == "code")

    assert "traceback.format_exc()" in code
    assert "self.last_error" in code
    assert "Qwen4 plan applied via Agent.step" in code
    assert "act.meta.get('src') != 'vlm'" in code
    assert "if a.applied < 1 or act.meta.get('src') != 'vlm' or a.refused_plans != 0" in code
    assert "a.refused_plans != 0" in code
    assert "for GAME, SECS in (('asteroid_capitalist', 60), ('off_line', 45))" in code
    assert "ag.planner.completed < 1 or ag.applied < 1" in code
    assert "or ag.refused_plans" not in code
    assert "agent rejected {ag.refused_plans}" in code
    assert "prompt_lookup_num_tokens=20" in code  # one-shot compatibility probe with standard fallback
    assert "PROMPT_LOOKUP_RESULT = f\"unsupported:" in code
    assert "reply = model.generate(**inputs, **generation)" in code
    assert "generation = dict(max_new_tokens=128, do_sample=False)" in code
    assert "decoded={text[:500]!r}" in code
    assert "action validation failure" in code
    assert "action={choice!r}" in code
    assert "top_level_params = {key: value for key, value in choice.items()" in code
    assert "choice['params'] = {**top_level_params, **supplied_params}" in code
    assert "def _close_trailing_json_containers(fragment):" in code
    assert "repaired = _close_trailing_json_containers(fragment)" in code
    assert "enable_thinking=False" in code
    assert "tokenize=True" in code and "return_dict=True" in code
    assert "pixel_values" in code
    assert "system_prompt_reached" in code and "user_prompt_reached" in code
