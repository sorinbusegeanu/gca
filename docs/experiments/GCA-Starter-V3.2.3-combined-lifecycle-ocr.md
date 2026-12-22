# GCA Starter V3.2.3 — Combined lifecycle OCR

## Change

The independent asynchronous PP-OCR worker now sends only its `StartRestart` capability result to the existing Start_Restart controller. Each result retains its source observation ID, source screenshot and timestamp. Evidence for the current observation is accepted directly; a result from an earlier observation is accepted only when the controller's existing visual similarity and local-change checks confirm that the screenshot is still fresh.

Start/restart evidence from either Tesseract or PP-OCR takes priority over generic active-game evidence. When both engines identify the same recovery state but disagree about the key, the controller includes both recognized keys in its existing supported-control filtering. Start_Restart remains the sole lifecycle decision-maker. The independent recovery evaluator continues to receive Tesseract-only recognition. PP-OCR score, health, text-region and instruction behavior is unchanged.

PP-OCR continues to run asynchronously and independently of Tesseract. Its result is harvested by the main agent loop; no waiting is added to the gameplay decision path.

## Validation

- `.venv/bin/python -m pytest tests/test_gcastarter_start_restart.py tests/test_gcastarter_ppocr_shadow.py -q`: **87 passed**.
- `.venv/bin/python -m pytest tests/test_gcastarter_tools.py tests/test_gcastarter_v2_scripts.py tests/test_gcastarter_ppocr_shadow.py tests/test_gcastarter_start_restart.py tests/test_version_registry.py -q`: **210 passed**.
- `git diff --check`: passed.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.
