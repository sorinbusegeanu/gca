# GCA Starter V3.3.61 — Complete active scripts before strategic priorities

## Finding

V3.3.60 Cavebots evidence shows a three-step generated script,
`dig_stone_wall-02a26847e5`, with three 150 ms left-click steps. Its trace
records only one confirmed step before a later strategic batch caused the
active script to be yielded. The postmortem lists one invocation, zero
completed, one incomplete, and three requested steps versus one confirmed.
This is inconsistent with the V2/V3 execution contract: the CPU should finish
its current script, and the latest strategic response should replace only the
pending priority queue.

## Correction

When the latest strategic response has replaced pending priorities, the agent
now preserves any in-progress gameplay script, including its current step,
execution ID, source attribution and explorer arm. The existing arbitration
uses the replaced queue after the current script completes. Pending native
execution continuity and lifecycle ownership are unchanged.

## Verification

- Added `test_new_strategic_batch_preserves_in_progress_script_until_completion`.
- Focused gameplay-script and version-registry suites: 192 passed.
- StartRestart and version-registry suites: 111 passed.
- `git diff --check`: passed.
- Exact supplied FastEval3 completed 3/3 Cavebots repetitions. Raw scores were
  156, 170 and 200; normalized scores were 0.260000, 0.283333 and 0.333333,
  mean 0.292222, SD 0.037466. Model response P50/P95 were 6.172790/8.156711 s.
- The V3.3.60 matched reference pool (two FastEval3 runs, n=6) has mean
  0.332778 and SD 0.078561. V3.3.61 differs by -0.040556; one-sided Welch
  p=0.164719 for candidate below reference. The deterministic postmortem
  decision is `retain`, because deterioration is not statistically
  established. V3.3.60 remains best-performing; this change has no demonstrated
  score gain.
- Artifact and postmortem: `data/experiments/v3361-20261223_235450-gcastarter/`
  and `abti/v3361-20261223_235450-gcastarter/`.
- In R02, a response arrived at game time 273.7 s while `scroll_right_view`
  was active. The trace's `gcastarter.script_continues_after_strategic_batch`
  event records step index 0 and two remaining steps while retaining the new
  queue. This confirms the corrected continuation path was exercised. Two
  incomplete scripts remain elsewhere in the run and require separate
  evidence-driven review.

Evidence: `data/experiments/v3360-20261223_232625-gcastarter/`, especially the
R01 Cavebots strategic prompt/response and postmortem script table.
