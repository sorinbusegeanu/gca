# GCA Starter V1.3.0 — Correlated debug evidence and offline analysis

## Change

Extended the opt-in `--debug` writer with a per-episode asynchronous event stream.
It stores screenshot bytes once and references them from complete gameplay and
score-extraction prompts. Records correlate episode-relative time, observation,
request and action IDs. Evidence includes raw responses, parse/validation outcomes,
score readings and visible text, proposals and arbitration, Agent57 strategy
selections, plus confirmed action execution and evaluator score events imported
from the authoritative benchmark trace after gameplay.

Added `python -m tools.gcastarter_analysis <debug-directory-or-zip>`, which writes
JSON and Markdown assessments for screenshot/evaluator score comparisons, model
response quality and execution status, strategy intervals, and score gains. OCR
comparison is reported only when local `pytesseract` and Tesseract are available;
otherwise screenshot text comparison remains unavailable. Reward attribution is
post-run and explicitly separates ambiguous intervals.

Analyze a published run with:

```bash
.venv/bin/python -m tools.gcastarter_analysis abti/<run-id>--V1.3.0-GCA-Starter/gcastarter_debug.zip
```

Gameplay-time capture is debug-only and queued to the existing writer thread. The
offline importer and analyzer run after the episode/run. No gameplay benchmark was
run, so performance and score impact remain unvalidated.

## Validation

Targeted tests cover async flush, screenshot deduplication and prompt references,
correlated events, response classification, ambiguous reward attribution, archive
publishing, CLI configuration, and benchmark profile registration.
