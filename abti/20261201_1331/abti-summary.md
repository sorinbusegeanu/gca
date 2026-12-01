# ABTI Summary

- Benchmark status: `complete`
- Configuration: **configuration_invalid**; version-comparison eligible: `False`
- Aggregate normalized score (preserved recorded result): `0.118993`
- Checklist coverage: `18/100` checks evaluated; `95` applicable; statuses `{'INSUFFICIENT_EVIDENCE': 77, 'NOT_APPLICABLE': 5, 'PASS': 15, 'WARNING': 2, 'FAIL': 1}`
- Deterministic findings: `3`
- Investigation: `complete`

## Performance summary

- Episodes: `4`; duration: `1200.0 s`
- Model calls/tokens: `98` / `6370268`
- Execution errors / decision timeouts: `0` / `0`

## Critical findings

- **B-01 FAIL** — hybrid_config: actual=None; expected='V7.1'; hybrid_response_mode: actual='strategic'; expected='v7.1-coaching'; response_contract_version: actual=None; expected='gca-v7.1-coaching-v1'; enabled_capabilities.hybrid_config: actual=None; expected='V7.1'; enabled_capabilities.strategic_response_mode: actual='strategic'; expected='v7.1-coaching'; resolved_inference_configuration.response_mode: actual='strategic'; expected='v7.1-coaching'; resolved_inference_configuration.response_contract_version: actual=None; expected='gca-v7.1-coaching-v1'

## F1–F9 capability assessment

- F1: {'INSUFFICIENT_EVIDENCE': 6}
- F2: {'INSUFFICIENT_EVIDENCE': 8}
- F3: {'INSUFFICIENT_EVIDENCE': 7}
- F4: {'INSUFFICIENT_EVIDENCE': 7}
- F5: {'INSUFFICIENT_EVIDENCE': 10}
- F6: {'INSUFFICIENT_EVIDENCE': 5, 'NOT_APPLICABLE': 5}
- F7: {'PASS': 5, 'WARNING': 1, 'INSUFFICIENT_EVIDENCE': 6}
- F8: {'PASS': 1, 'INSUFFICIENT_EVIDENCE': 9}
- F9: {'INSUFFICIENT_EVIDENCE': 8}

## Recommended next activities

- Resolve V7.1 to hybrid_config=V7.1 and response_mode=v7.1-coaching before profile/model creation; validate model, contract version, enabled V7.1 capabilities, four-game 300-second protocol, seed 67, one run and headless execution before creating the output directory.
- Add an explicit lifecycle/deadline guard and retain raw CLI output/exit status so episode-boundary cancellation is distinguishable from malformed model output.
- Investigate: The required evidence was present and within the configured deterministic threshold.; missed decision boundaries=5; missed decision boundaries=1
- Investigate: The required evidence was present and within the configured deterministic threshold.; request 5225d910ae8443c5b0514de1ffa40d12 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0); request 313e0984dda24e89b5d338b6cb7d8584 inference state=parsing_failed; reason=Expecting value: line 1 column 1 (char 0)
- Investigate: Blarglike scored zero after the opening action sequence failed to make progress
- Investigate: Off Line remained at zero despite repeated movement inputs
- Investigate: Cavebots made sustained progress, then began a second battle with a lower current score
- Investigate: Asteroid Capitalist reached its best score early but repeatedly returned to zero current score
- Investigate: Historical source attribution is limited by the unarchived dirty diff
- Investigate: blarglike completed with normalized score 0.0.
- Investigate: off_line completed with normalized score 0.0.

## Evidence limits

Semantic gameplay correctness is not inferred by deterministic checks when required evidence is absent.
