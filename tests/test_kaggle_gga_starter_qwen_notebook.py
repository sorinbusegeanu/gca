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
    assert "os.environ['USE_HUB_KERNELS'] = 'NO'" in code
    assert "use_kernels=False" in code
    assert "qwen4-35b-a3b-fp8" in code.lower()
    assert "RTX PRO 6000" in code
    assert "AutoModelForMultimodalLM.from_pretrained" in code
    assert "GGAInferenceServer().run()" in code
    assert "KAGGLE_IS_COMPETITION_RERUN" in code
