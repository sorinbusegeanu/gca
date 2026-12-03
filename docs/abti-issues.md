# ABTI issue register

The initial evidence comes from V8.1 benchmark `20261201_2155`. “Implemented”
records a code change with offline validation. “Validated” requires benchmark
evidence supporting the acceptance criteria. ABTI proposes updates in its
structured analysis. Integrate updates here after review.

| Issue | Category / severity | Functions | First / latest observed | Games | Milestone / target | Status | Blocks progression |
|---|---|---|---|---|---|---|---|
| V81-01 · Coaching duration omission | DEFECT / high | F5, F9 | 20261201_2155 / 20261201_2155 | Asteroid Capitalist, Blarglike, Off Line | V8.1 / V8.1 | implemented | No |
| V81-02 · Decision boundary overruns (includes V81-04) | INVESTIGATION / medium | F7 | 20261201_2155 / 20261201_2155 | Cavebots, Asteroid Capitalist | V8.1 / V8.1 | investigating | No |
| V81-03 · Score regressions | INVESTIGATION / medium | F5, F8 | 20261201_2155 / 20261201_2155 | Asteroid Capitalist, Cavebots | V8.1 / V8.1 | investigating | No |
| V81-05 · Missing positive lifecycle confirmation and exhausted recovery | CAPABILITY_GAP / high | F2, F7 | 20261201_2155 / 20261203_0704 | All four games, especially Off Line | V8.1 / V8.1 | investigating | Yes |
| V81-06 · Recognized rejection cues do not yield penalties | DEFECT / high | F2, F4, F8, F9 | 20261201_2155 / 20261203_0704 | Cavebots | V8.1 / V8.1 | investigating | Yes |
| V883-01 · Objective and indicator discovery starvation/validation | DEFECT / high | F1, F8, F9 | 20261203_1738 / 20261203_1738 | All four games | V8.8.3 / V8.8.3 | implemented; benchmark verification pending | Yes |
| V883-02 · Stale lifecycle OCR accepted across episodes | DEFECT / high | F2, F7 | 20261203_1738 / 20261203_1738 | Off Line; cross-game runtime | V8.8.3 / V8.8.3 | implemented; benchmark verification pending | Yes |
| V883-03 · Managed Qwen server warm-up cannot find ninja | DEFECT / high | F7 | 20261203_1738 / 20261203_1738 | All four games | V8.8.3 / V8.8.3 | fixed; local backend smoke passed | No |
| V883-04 · Cavebots missed-boundary cause unmeasured | INVESTIGATION / high | F7 | 20261203_1738 / 20261203_1738 | Cavebots | V8.8.3 / V8.8.3 | investigating | Yes |
| V883-05 · Persistent rejection cues can be re-credited | DEFECT / medium | F4, F9 | 20261203_1738 / 20261203_1738 | Cavebots | V8.8.3 / V8.8.3 | implemented; benchmark verification pending | No |

## V81-01 · Coaching duration omission

Seven responses lacked `trial_duration_s`. The current V8.1 contract defaults
omission to null and uses the explorer's configured action trial duration.
Acceptance requires all seven saved payloads to retain coaching and malformed
values to fail with field diagnostics. A separate Off Line request timed out.

## V81-02 · Decision boundary overruns

The Cavebots event `22ce91f4f6b24054804ac1df53825c72` records five missed
boundaries after the initial 1.099712 s capture. Cavebots missed 64 boundaries
and Asteroid Capitalist missed one. V81-04 is an alias for the startup evidence.
Acceptance requires a timing record or an explicit unresolved attribution for
each skipped boundary and a demonstrated reduction before claiming a speedup.

## V81-03 · Score regressions

Against V8.0-corrected, Asteroid Capitalist fell from 640 to 300 and Cavebots
from 223 to 165. Acceptance requires matched trace intervals that explain the
behavioral differences and a regression test for any confirmed defect.

## V81-05 · Lifecycle confirmation and exhaustion

Run 2155 recorded zero confirmed active gameplay time. Off Line spent 97.46%
of sampled time in recovery exhaustion despite learned title signatures.
Asteroid Capitalist learned no signatures. Eight active findings across Asteroid
Capitalist and Cavebots used an active-gameplay alias and omitted the action.
The parser now accepts these patterns. Acceptance requires positive
active evidence to yield active state, visible applicable recovery instructions
to yield bounded recovery, and uncertainty to allow ordinary CPU decisions.


Implementation and regression coverage were added in `harnesses/hybrid.py` and
`harnesses/lifecycle.py`; focused tests cover saved Off Line startup/restart
screenshots, the Asteroid Capitalist active response, canonical lifecycle labels,
recovery arbitration and post-dispatch verification. The complete suite passed
(439 passed, 1 existing Starlette deprecation warning). The authorized V8.1b run
`20261203_0704` is not valid acceptance evidence: each episode stopped after
0.631–1.932 seconds with an execution error and zero active-gameplay seconds.
The common `TypeError` was reproduced from saved decision inputs, traced to the
new rejection-attribution dictionary being initialized as a list, corrected,
and replayed offline successfully. No gameplay rerun was made. ABTI's artifact
analysis was limited (about 284 seconds of investigation); exact usage is
recorded in the run's staged-investigation artifacts. This issue remains open
until a successful benchmark demonstrates positive active evidence, bounded
recovery, and CPU fallback under uncertainty.

## V81-06 · Rejection attribution

Cavebots learned three invalid-dig signatures (including event
`2fb153f41f2f4f55b5e818dff2ede419`), and 538 decision-level rejection matches
were logged. No penalties were recorded. Recorded action hints used `click`
while the runtime adapts Cavebots clicks to `click_hold`. Those actions
now share an identity for attribution and penalties. Acceptance requires
replay of a fresh cue onset with a uniquely supported dispatch and suppression
of that target without penalizing unrelated actions. The historical absence of
penalties has additional possible causes and remains under investigation.


The implementation now collects all eligible preceding physical dispatches
across applicable hints and only attributes a cue when their union is unique.
Trace records carry cue observation, physical dispatch, execution, action/target
and penalty references. Focused regressions cover Cavebots observations
1035–1037 and the competing-hints case (one ambiguous hint plus one singleton
hint must remain unattributed); the full suite passed as recorded under V81-05.
In the partial V8.1b run `20261203_0704`, no rejection onset occurred, so the
normal runtime chain from cue through penalty to the next CPU selection was not
observed. The historical replay is offline evidence only. V81-06 remains open
until a fresh runtime onset confirms one target-specific 0.8 penalty, no penalty
for unrelated candidates, no duplicate on a persistent cue, and changed next
eligible CPU selection.

## Roadmap boundaries

The roadmap revision 2.0 assigns objective-aligned reward extraction to V8.2,
context-specific ineffective-action learning to V8.3, sustained objective
programs to V8.4, and independent objective evaluation to V8.5. Active mechanics
experimentation is V8.6, adaptive strategic planning V8.7, controller selection
V8.8, reusable visual/world modelling V9, and reusable mechanics/controllers
V10. Preserve existing issue IDs and target current-version defects to their
correction milestone; broader capability work remains associated with its
roadmap milestone.

## V8.2 implementation status

The objective reward pipeline and three ablation profiles are implemented with
focused fixture coverage. ABTI now has V82-01–V82-10 checks, including an
evaluator-only offline directional alignment diagnostic. There is not yet a
V8.2 gameplay benchmark, labelled per-game extraction set, or evidence of score
improvement. This is a capability validation status, not a new confirmed issue;
do not mark V8.2 experimentally validated until the planned matched benchmark
cohort and ABTI runs complete. Existing V81-05 and V81-06 remain open as
recorded above.

## V8.8.3 corrections and open validation

The V8.8.1 run `20261203_1738` showed objective responses with screenshot-backed
claims that omitted observation provenance; strict validation discarded the whole
objective model, preventing indicator registration and downstream reward events.
V883-01 records the implementation: bind omitted screenshot provenance to the
request's current observation, retain rejection of explicit stale references, route
objective initialization and indicator discovery ahead of non-urgent investigations,
and feed bounded validation/extraction errors into retries. Correlated route and
validation events now expose each request and failure stage. This is offline
implementation evidence only; keep the issue open pending a complete benchmark
showing valid objective commit, tracked indicators, reward attribution and learning.

The retained Off Line active screenshot showed `SCORE 2` on an active playfield,
although lifecycle state remained title/recovery-exhausted. Fresh numeric HUD OCR
can now confirm active play; OCR source records include the episode and are rejected
when stale or from a previous episode. Regression images from the V8.8.1 four-game
run are stored under `tests/fixtures/lifecycle/v8_8_1_20261203_1738/`. V883-02 and
V81-05 remain open until live runs verify lifecycle transitions and CPU fallback.

The managed SGLang environment loaded Qwen3.5-0.8B but FlashInfer warm-up failed
because the isolated interpreter's `bin/` directory was absent from the server
child `PATH`, leaving `ninja` undiscoverable. The server launcher now prepends that
directory. A local BF16 multimodal request using the actual tactical prompt and
regex-constrained action ID succeeded; the server was left running at the project
owner's request. This validates backend readiness, not gameplay effectiveness.

Cavebots' 73 missed decision boundaries in `20261203_1738` are not attributable to
a phase from the saved trace: its decision events contain no phase spans. Current
hybrid decision trace records now include CPU selection, signature recognition,
action-effect, lifecycle/rejection, arbitration and controller timings. V883-04
remains an investigation until a benchmark records those spans and identifies the
dominant cause. V883-05 deduplicates one cue/physical-dispatch pair; V81-06 remains
open until a newly observed cue confirms the expected target penalty and changed
next CPU choice.

## Offline correction batch (2026-12-03)

The implementation batch added lifecycle signature evidence-chain tracing,
bounded shared lifecycle/rejection request routing, separate coaching influence
states, explicit inference failure classes, per-input release outcomes, and
screenshot capture stage timings. V8.1d-run2 was re-audited: all 68 macro
proposals were rejected as stale/wrong-context before compilation, so the
historical `0 compiled` field was an admission metric and not proof of compiler
failure. Raw benchmark scores and traces were retained. Reusable CPU color,
tracking, path-step, screenshot-cache, and optional screencast primitives were
added. The full offline unit suite passed (477 tests after the shared cache and
screencast changes). No live gameplay validation was started. V81-05 and V81-06
remain open pending authorized benchmark evidence; V8.2 gameplay effectiveness
and labelled per-game extraction accuracy remain unestablished.
