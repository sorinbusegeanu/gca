# GCA Starter V3.4.1 — V6 harness corrections

## Scope

This patch corrects the fourteen requested harness defects around V6 strategic
context, OCR/tool outputs, response validation, spatial applicability, request
scheduling and execution accounting. The V3.4.0 benchmark profile and historical
results remain unchanged. No benchmark was supplied or run, so gameplay score
effects are unvalidated.

## Changes

- Prompt compaction now targets V6 sections, keeps system instructions and the
  response contract intact, preserves the latest gameplay plan and screenshot
  identifiers in fallback, and enters emergency fallback only when the 3,000
  text-token budget is exceeded.
- Screenshots, objective changes and execution history use the fixed
  `[now - llm_freq, now]` window. Execution records whose explicit start and
  completion overlap that interval remain eligible. Request preparation always
  inserts the current observation before applying the configured image limit.
- Same-response episode memory is staged before recommendation eligibility.
  CPU-discovered mouse actions retain their own observation, context generation
  and target. Persistent interface evidence is scoped to matching coordinates
  or compatible screen location; unrelated spatial memory cannot keep a target
  active.
- V6 free-form plan changes supersede pending recommendations while retaining
  learned scripts. V6 objective indicator responses replace the previous
  definition set; merged legacy sets are capped at 24 with fresh score/resource
  definitions prioritized. A script above four steps is rejected independently.
- Score extraction uses one whitespace-tolerant label path for current, high
  and best score. Conflicting targeted numeric candidates stay excluded, so an
  uncertain reading does not replace the CPU's last valid baseline.
- PP-OCR queue replacement notifies gameplay to remove source-generation
  tracking for the discarded observation.
- The independent scheduler waits for response application at the gameplay
  boundary without shifting an already due monotonic deadline. Strategic
  script provenance follows the creating model response even when ordinary CPU
  exploration selected it; recommendation influence remains a separate metric.

## Validation

Focused regressions cover V6 plan supersession, objective indicator limits,
individual script rejection, CPU and same-response spatial grounding, target
specific persistent applicability, current screenshot inclusion, configured
context windows, current/high/best score extraction, ambiguous numeric scores
and OCR discard notification.

The affected gameplay, PP-OCR service, service API, postmortem and version
tests pass: 347 passed. The main GCA Starter policy suite passes separately:
119 passed. Separating the policy suite avoided a shared-run PP-OCR worker CUDA
out-of-memory error seen during an earlier combined test invocation. The final
test runs completed without failures. Read-only adversarial review found and
closed a provenance/influence metric conflation; the added regression verifies
that a CPU-created script can be directly recommendation-influenced while
remaining CPU-created.

## Open validation

- Run a V3.4.1 benchmark with the registered V6 profile to assess gameplay
  impact. Until then, no score improvement is claimed.
