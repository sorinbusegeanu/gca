from __future__ import annotations

import json
from pathlib import Path

NOTEBOOK = Path('docs/gga-starter-qwen4-gcastarter-v3.3.45.ipynb')
CODE_DATASET = 'zodrak/gcastarter-v3-3-45-source'
QWEN_MODEL = 'huikang/qwen4-35b-a3b-fp8/transformers/default/2'


def test_notebook_uses_versioned_gcastarter_source_and_qwen4_runtime():
    notebook = json.loads(NOTEBOOK.read_text())
    cells = notebook['cells']
    code = '\n'.join(''.join(cell.get('source', ())) for cell in cells
                    if cell.get('cell_type') == 'code')

    assert notebook['metadata']['gca']['code_dataset'] == CODE_DATASET
    assert notebook['metadata']['gca']['gcastarter_version'] == 'V3.3.45'
    assert notebook['metadata']['gca']['source_tree_sha256'] == (
        '2c7627c864023cc1b42a38ddade93ea094229a2116f42740f29ad3879a44c93c')
    assert notebook['metadata']['gca']['source_archive_sha256'] == (
        'ee2dad6f291a897c392b76024beb0a1e87dfb83b782cab2cbb467b53ea4db322')
    assert CODE_DATASET in code
    assert 'gcastarter-source-manifest.json' in code
    assert 'expanded_root' in code
    assert 'gcastarter-source.zip' in code
    assert "from tools.gcastarter import" not in code
    assert "ast.parse((GCA_SOURCE_ROOT / 'tools/gcastarter.py')" in code
    assert QWEN_MODEL in json.dumps(notebook['metadata'])
    assert "get('gcastarter_version')" in code
    assert 'transformers==5.26.0' in code
    assert "KERNELS_CACHE=str(kernel_cache)" in code
    assert "USE_HUB_KERNELS='YES'" in code
    assert "wheelhouse / 'finegrained-fp8-cache'" in code
    assert 'finegrained-fp8-cache.zip' in code
    assert "kernel_manifest['files']" in code
    assert 'hashlib.sha256(kernel_file.read_bytes())' in code
    assert 'Loading native Qwen4 FP8' in code
    assert 'trust_remote_code=True, use_kernels=False' in code
    assert "quantization_config['dequantize'] = True" not in code


def test_notebook_routes_four_starter_specialists_and_other_games_to_gcastarter():
    notebook = json.loads(NOTEBOOK.read_text())
    code = '\n'.join(''.join(cell.get('source', ())) for cell in notebook['cells']
                    if cell.get('cell_type') == 'code')

    for specialist in ('off_line', 'blarglike', 'asteroid_capitalist', 'cavebots'):
        assert f"'{specialist}'" in code
    assert 'from agents.gga_adapter import Agent as GCAAgent' in code
    assert "'agent_kind': 'gcastarter'" in code
    assert "'gcastarter_architecture': 'script_v2'" in code
    assert 'GGAInferenceServer().run()' in code
    assert 'class Agent:' in code


def test_four_specialist_implementation_cells_match_the_reference_notebook():
    reference = json.loads(Path('docs/gga-starter-qwen4-35b-a3b.ipynb').read_text())
    notebook = json.loads(NOTEBOOK.read_text())
    def source_text(cell):
        source = cell['source']
        return ''.join(source) if isinstance(source, list) else str(source)

    reference_sources = [source_text(reference['cells'][index]) for index in range(3, 8)]
    packaged_sources = [source_text(notebook['cells'][index]) for index in range(5, 10)]

    assert packaged_sources == reference_sources
