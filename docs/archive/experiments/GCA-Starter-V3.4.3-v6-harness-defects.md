# GCA Starter V3.4.3 — V6 harness defect corrections

## Hypothesis and scope

Correcting confirmed implementation defects in the existing V6 harness should restore the documented contracts for memory, spatial applicability, asynchronous scheduling, OCR provenance and physical execution accounting without changing the V6 prompt design. The three additional suspected issues were not named or linked to evidence in the supplied request and remain investigation-only.

## Implementation

- Generic CPU mouse exploration remains eligible, while coordinates associated with spatial findings are checked against current evidence and persistent memory.
- Response application uses staged same-response spatial findings and indicators; scene changes clear short-term objective evidence while preserving transferable findings.
- Context reset releases scheduler waiters. Recovery assistance follows StartRestart eligibility after ordinary recovery attempts.
- OCR score deduplication and selection share label priority and confidence ranking. Indicator results carry submission-time definitions; removed or changed definitions invalidate baselines.
- Prompt fallback retains the gameplay plan, current objective values and complete records within the 3,000-token text budget. V6 findings use the existing category consolidation path and configured word limit.
- Strategic counts distinguish selected, dispatched and physically completed executions by valid execution ID. Dropped OCR queue entries receive an explicit terminal `discarded` trace event.

## Validation

- `GCA_PPOCR_DEVICE=cpu .venv/bin/python -m pytest -q tests/test_gcastarter_tools.py tests/test_gcastarter_validation_verification_corrections.py tests/test_labelled_gameplay_measurements.py tests/test_v5_structured.py tests/test_v5_memory.py tests/test_cpu_explorer.py tests/test_gcastarter_execution_verification.py tests/test_gcastarter_gameplay_scripts.py tests/test_gcastarter.py tests/test_gcastarter_start_restart.py tests/test_gcastarter_ppocr_service.py tests/test_gcastarter_ppocr_service_api.py tests/test_gga_postmortem.py tests/test_gcastarter_episode_memory.py tests/test_version_registry.py -k 'not retained_v323 and not ppocr_worker_selects_gpu_only_when_cuda_device_is_available'`: 717 passed, 2 skipped because retained local screenshots are unavailable, 3 deselected.
- `.venv/bin/python -m pytest -q tests/test_gcastarter_ppocr_service.py::test_ppocr_worker_selects_gpu_only_when_cuda_device_is_available`: 1 passed.
- A focused follow-up after final postmortem and plan-identity adjustments passed 23 tests. Python compilation and `git diff --check` pass.
- The constrained host's GPU ran out of memory during an earlier un-overridden OCR integration attempt; the relevant lifecycle tests were rerun with `GCA_PPOCR_DEVICE=cpu`. No gameplay benchmark was run. Score impact is unvalidated.
- Three unspecified suspected issues remain unresolved because the request provided no identifiers or evidence for them.
