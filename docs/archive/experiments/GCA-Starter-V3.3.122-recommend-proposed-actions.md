# GCA Starter V3.3.122 — recommend proposed actions

## Evidence and hypothesis

V3.3.121 answer 21 registered `dig-green-left` and described digging as the current plan step, but recommended only `cpu-idle-a77f8b3e4821`. Runtime validation registered the new script, then replaced the execution queue with the recommended idle script. Across the run, idle had 51 invocations. Answers 16 and 17 also proposed dig actions but failed whole-response application because memory updates attempted duplicate `spatial-current` ADDs; that is a separate unresolved defect.

Hypothesis: explicitly distinguish script registration from execution in the V5 prompt, ask the model to recommend a newly proposed script when it implements the next plan step, and reserve idle for intentional waiting when no grounded action should run. This should reduce actionable new scripts being left unqueued.

## Change

The V5 prompt now states that a new script is registered but not executed unless its ID is included in `recommended_script_ids`; it asks the model to recommend a matching new script for the next plan step and not to recommend idle alongside useful action. Version/profile identity advances to V3.3.122.

## Validation and review

- Prompt regression failed before the prompt change and passed afterward.
- GCA prompt, gameplay-script and version registry tests: 365 passed.
- Independent review found no blocker. The runtime validator registers new scripts before resolving recommendations, so a proposed new script ID is valid in the recommendation list.

## Benchmark and retention

Matched benchmark artifact: `data/experiments/v33122-20261224_235905-gcastarter`, raw 139 / normalized 0.231667, coverage 1/1. Comparison with current V3.3.121 (0.326667) is inconclusive, difference -0.095, n=1 each. Comparison with best reference V3.3.112 (0.185) is inconclusive, difference +0.046667, n=1 each; SD and p-values are unavailable.

The integrated assessment is in the run artifact. It verifies that the prompt correction did not change runtime behavior: 14 new scripts were registered, none was recommended in its creating response, and idle had 109 invocations. Several other responses failed on duplicate/missing memory IDs, a separate unresolved issue. The prompt change did not satisfy the exercise requirement and is reverted. Current working returns to V3.3.121; V3.3.112 remains best-performing. Highest observed remains V3.3.121 raw 196 / normalized 0.326667, not statistically validated. The V3.3.122 profile record and benchmark artifact remain preserved for history.
