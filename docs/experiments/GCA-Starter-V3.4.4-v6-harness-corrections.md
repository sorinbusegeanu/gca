# GCA Starter V3.4.4 — V6 harness defect corrections

## Scope and hypothesis

The supplied 13 confirmed defects are implementation failures at existing V6 harness boundaries. Correcting them should restore current spatial applicability, strategic response handling, OCR provenance, prompt budget behavior and physical execution accounting without changing the V6 prompt design or adding game-specific behavior.

The three suspected issues remain separate investigation items.

## Implementation

- Spatial applicability now checks each coordinate-bearing mouse action against its own spatial evidence. Same-response checks use staged memory; later checks use current episode memory. Generic CPU exploration remains eligible regardless of stale strategic recommendation metadata.
- Scene invalidation clears scene-bound text, failure feedback and delayed OCR state while retaining durable findings and learned scripts.
- Recovery scheduling requires StartRestart assistance eligibility and a ready recovery snapshot before preparation and again before submission. Gameplay cadence advances from the intended deadline, not the end of request preparation.
- Score callbacks preserve OCR recognition candidates, regions and submission-time indicator definitions. Obsolete targeted candidates are rejected while independent full-screen candidates remain usable. Synthetic score labels retain numeric-only priority.
- V6 indicator omission preserves the catalogue; an explicitly validated empty array clears it. Candidate indicators are individually validated and deduplicated before the 24-entry limit, independently of scripts and findings.
- Prompt compaction prioritizes current score and relevant resources, and drops complete records or lessons at each stage. Physical execution evidence is available in normal traces; postmortem reports completed, partial, interrupted and failed invocation status and reconciles invalidated strategic requests.

## Validation

- `GCA_PPOCR_DEVICE=cpu .venv/bin/python -m pytest -q --tb=short tests/test_gcastarter_gameplay_scripts.py tests/test_gcastarter_tools.py tests/test_gcastarter_ppocr_service.py tests/test_gga_postmortem.py tests/test_version_registry.py tests/test_gcastarter_start_restart.py tests/test_gcastarter_execution_verification.py tests/test_gcastarter_episode_memory.py tests/test_cpu_explorer.py tests/test_gcastarter.py tests/test_gcastarter_ppocr_service_api.py -k 'not retained_v323 and not ppocr_worker_selects_gpu_only_when_cuda_device_is_available'`: 695 passed, 3 deselected. The two retained-trace cases require absent V3.2.3 artifacts; the device-selection test was run separately.
- `.venv/bin/python -m pytest -q tests/test_gcastarter_ppocr_service.py::test_ppocr_worker_selects_gpu_only_when_cuda_device_is_available`: 1 passed.
- Python compilation and `git diff --check` pass.
- No gameplay benchmark was run. Gameplay score impact remains unvalidated.
