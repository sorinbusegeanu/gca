# GCA Starter V3.1.0 Functional Tool Interfaces

## Change

Added `agents/_gcastarter/observation_tools.py` as the dedicated module for the
V3 tool group: `GetTextRegions`, `ReadInstructions`, `GetScore`, `GetHealth`,
`StartRestart`, `DetectVisualChange`, `DetectScreenStability` and
`MatchVisualReference`. Inputs and outputs are typed dataclasses. Results expose
status, measurements, source screenshot/observation evidence and uncertainty.

The PP-OCR shadow worker adapts its existing single-pass detections and extracted
capabilities through the four OCR result interfaces and the OCR-derived
StartRestart output. It remains asynchronous and debug-only. The gameplay
lifecycle call uses the StartRestart interface around the existing stateful
controller. CPU visual feedback, lifecycle stability assessment and reference
matching route through the visual interfaces. Existing inference cadence and
input ownership remain unchanged.

## Validation

`tests/test_gcastarter_tools.py` covers structured OCR output, uncertain/missing
results, source evidence, lifecycle delegation, visual-change measurements,
screen stability and visual-reference matching. PP-OCR shadow, lifecycle, CPU and
V2 regressions cover the integrated call sites.

`.venv/bin/python -m pytest tests/test_gcastarter*.py
tests/test_version_registry.py -q` passed (344 tests). CLI help and
`git diff --check` passed.

No gameplay benchmark was run; score impact is unvalidated.
