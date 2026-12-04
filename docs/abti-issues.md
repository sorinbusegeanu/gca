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
| V886-01 · Objective regression masked by visual novelty/control | DEFECT / high | F8, F9 | 20261204 / 20261204_0754 | All games | V8.8.6 / V8.8.6 | implemented; unit-tested; live reward influence unverified (no objective reward events) | Yes |
| V886-02 · Candidate scoring bypasses rejection eligibility | DEFECT / high | F4, F7, F9 | 20261204 / 20261204_0754 | All games | V8.8.6 / V8.8.6 | implemented; unit-tested; live rejection effect unverified (cue unattributed) | Yes |
| V886-03 · Visual difference used as action-effect evidence | CAPABILITY_GAP / high | F3, F4, F8, F9 | 20261204 / 20261204_0754 | All games | V8.8.6 / V8.8.6 | implemented; unit-tested; no confirmed action/entity relationships in live trace | Yes |
| V887-01 · Objective indicator discovery does not reach healthy measurement and reward learning | CAPABILITY_GAP / high | F1, F2, F8, F9 | 20261204 / 20261204_0917 | All games | V8.8.5 / V8.8.7 | 10 definitions registered and 328 records emitted, but zero valid measurements, attributed rewards or CPU updates; current-image alias and partial-objective validation corrected after this run; live verification pending | Yes |
| V887-02 · Focused strategic requests dominate routine coaching | DEFECT / high | F5, F7 | 20261204 / 20261204_0917 | All games | V8.8.5 / V8.8.7 | 87 requests: 39 strategy reassessment, 17 indicator, 15 lifecycle, 10 objective, 4 routine coaching, 2 mechanics; fairness slots exist but routine coaching remains low; refine from fresh evidence | Yes |
| V887-03 · Diagnostic responses replace or expire persistent gameplay guidance | DEFECT / high | F5, F7, F9 | 20261204 / 20261204_0917 | All games | V8.8.5 / V8.8.7 | state isolation passes tests; 2,942 candidate-score changes and 1,753 selection changes were recorded; objective-progress effectiveness unverified because no attributable rewards | Yes |
| V887-04 · Strategic objective and guidance initialization is too slow | PERFORMANCE / high | F1, F5 | 20261204 / 20261204_0917 | All games | V8.8.5 / V8.8.7 | provisional objective preceded all first decisions; validated objective in 3/4 episodes at 25.2–94.8s, guidance in 17.4–36.2s; E-05 targets not consistently met | Yes |

| V889-01 · Stagnation ends every CPU action trial and repeatedly cancels execution | DEFECT / critical | F7, F9 | 20261204_1215 / 20261204_1331 | All four games | V8.8.9 / V8.8.9 | corrected in code; 5,984 stagnation-driven trial ends and 5,955/5,971 cancellations in A are historical; live confirmation pending | Yes |
| V889-02 · Lifecycle remains uncertain despite interactive gameplay | CAPABILITY_GAP / critical | F2, F7 | 20261204_1215 / 20261204_1331 | All four games | V8.8.9 / V8.8.9 | added generic post-input visual-activity confirmation with explicit-state precedence; unit-tested; live validation pending | Yes |
| V889-03 · Discovered objective indicators receive no measurements or rewards | DEFECT / high | F1, F2, F8, F9 | 20261204_1215 / 20261204_1331 | All four games | V8.8.9 / V8.8.9 | uncertain-state extraction now requires and records indicator-specific fresh visual anchors; unit-tested; end-to-end reward attribution remains live-unverified | Yes |
| V889-04 · ABTI opportunity, tactical influence and action cancellation accounting is incomplete | DEFECT / high | F7, F8 | 20261204_1215 / 20261204_1331 | All four games | V8.8.9 / ABTI | full-trace action opportunity and tactical influence sources corrected; R-13 added; unit-tested; historical Cavebots result-side errors remain unreconciled | Yes |
| V889-05 · Tactical recommendations lack initial outcome evidence | CAPABILITY_GAP / high | F5, F7, F8, F9 | 20261204_1309 / 20261204_1331 | All four games | V8.8.9 / V8.8.9 | periodic bounded exploration opportunities added for fresh recommendations; no attributed outcomes in historical traces; live effectiveness pending | Yes |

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

## V8.8.5 run 20261203_2048 follow-up

This run completed all four 300-second episodes with 4/4 scoring coverage and
aggregate normalized score `0.0638227595`. Against the compatible V8.8.4 run
`20261203_2006` (`0.0709691546`), the aggregate decreased by `0.0071463950`
(10.07%). Per-game normalized changes were Asteroid Capitalist `+0.0086806`,
Blarglike `+0.0011099`, Cavebots `-0.0716667`, and Off Line `+0.0332907`.
This is a single-run comparison and does not establish significance or cause.
The principal score regression is Cavebots; Off Line's score improved while
its lifecycle state remained unconfirmed.

Confirmed ABTI/runtime corrections from this review:

- Lean evidence retention emits a `screenshot_retained` event for each candidate
  and a later `screenshot_evicted` event when capacity replaces it. F2-01 now
  reconciles those events and validates only screenshots still retained at
  episode completion. The 2048 trace retains 100 images per episode (400 total);
  the 5,552 evictions are expected and are not missing evidence.
- E-01 now reports the affected game's uncertainty duration and threshold branch
  instead of reusing the E-02 recovery-exhaustion explanation.
- `release_all_inputs()` returns per-input outcomes, but the benchmark discarded
  that result and wrote `runtime.input_cleanup: complete` even when an individual
  release could have failed. The producer now records the outcomes and reports
  complete only when all inputs were released. ABTI treats old completion events
  without those outcomes as unverified, not as proof of a stuck key or proof of
  successful cleanup.
- The trace contains phase timings for the missed boundaries. In this run R-04
  attributed 79 misses to CPU selection, visual recognition, or both; the ABTI
  investigation's claim that timing attribution was unavailable was incorrect.
  Visual signature comparison now uses Pillow's native image difference and
  chroma operations in place of Python per-pixel loops. This is a targeted
  implementation optimization; benchmark-level latency improvement remains
  unverified.
- Indicator discovery ran 21 times and registered no indicators. The artifact
  does not retain enough output detail to determine whether responses were
  empty or rejected. Indicator prompts now describe normalized regions and
  supported extraction/value combinations, and each future discovery records
  proposed/accepted/rejected counts and bounded rejection reasons. This improves
  diagnosis but does not resolve the 2048 run's failure retrospectively.
- R-06 records ten parsing failures after the 300-second duration (eight
  Cavebots, one Asteroid Capitalist, one Blarglike). Their correlated transport
  responses completed, and the Off Line episode-end cancellation is expected.
  ABTI now distinguishes post-duration parsing failures from errors that could
  affect in-episode decisions, while retaining the parsing details.

Lifecycle confirmation and objective indicator registration remain open
progression blockers. The 2048 run reports no active confirmation for Blarglike,
Cavebots, or Off Line; Off Line was recovery-exhausted for 98.6% of the episode.
Run 2048 provides no proof that the current uncommitted lifecycle changes fix
this behavior. The exact cause of rejected/empty indicator proposals also
remains unknown. Rejection cues with uncertain capture timestamps and multiple
eligible actions remain correctly unattributed; do not apply penalties without
stronger causal evidence. The Cavebots score drop requires trace-level behavior
analysis and a later matched validation run before attributing it to the runtime
latency or a specific action pattern.

Follow-up source inspection of run `20261203_2048` resolved the indicator
pipeline uncertainty: `adapt_v81_minimal_response()` copied objective, lifecycle,
mechanics, and entity fields into its normalized response but omitted
`progress_indicators`. Thus every focused indicator response was discarded before
`HybridHarness.propose()` could validate or stage it. The saved model responses
contain 52 proposals across the four games; offline replay of the indicator
validator accepts 33 and rejects the remainder for specific contract issues
(including out-of-bounds regions, incompatible extraction/value types, and
unrecognized primary-objective aliases). The historical trace cannot prove that
the 33 would have produced measured rewards because the adapter bug prevented
the production path from reaching registration. The pass-through field is now
preserved, and regression tests exercise both real `ProgressIndicator` parsing
and the production proposal-to-registry path. V883-01 remains open pending a
benchmark that confirms registration, extraction, attribution, and learning.

The same run's Cavebots trace attributes 79 missed boundaries to recognition
(46), CPU assessment/selection (31), and two overlaps. Inspection of the first
late-episode rejection recognition spike found a defeat-screen signature with no
associated action still entering the relocated-rejection search budget, plus
repeated reconstruction of identical Pillow templates. Recognition now skips
spatial search for signatures without an actionable hint and caches immutable
template images. The full-resolution matching grid is preserved because a
coarser prototype failed the saved Cavebots replay. This narrows one avoidable
recognition cost, but does not explain the CPU-phase spikes or establish a
runtime reduction; keep V81-02/V883-04 open pending new timing evidence.

The Off Line trace also records a final retained frame showing an active playfield
and score 39, while lifecycle evidence remains `recovery_exhausted` after three
Space dispatches. Source inspection found periodic lifecycle inspection keyed to
`recovery_context_state` (`title`) instead of the manager's actual
`recovery_exhausted` state. The scheduler now allocates periodic inspection slots
from the actual state and reissues bounded inspection when an exhausted recovery
remains unresolved. A fake-clock test covers the exhausted-title case. The final
frame proves the game entered active play at some point but cannot identify the
transition time or prove the new scheduler's live behavior; keep V81-05 open.

A subsequent V8.8.5 ABTI investigation identified missing lifecycle capture-time
provenance: event-driven observations can have `captured_at_monotonic_s=None`
while their immutable `visual_frame` has the authoritative capture timestamp.
Lifecycle dispatch verification and recovery-program accounting were reading the
legacy observation field, so a real post-input frame could not confirm the
transition. Lifecycle evidence now consistently uses the visual-frame capture
time and frame identity, including its timestamp uncertainty flag; uncertain
frame boundaries neither confirm nor reject a pending physical dispatch. Focused
regressions verify successful Space dispatch followed by active evidence and
conservative handling of uncertain timestamps. This is code-level validation;
V81-05 remains open until a live benchmark demonstrates active confirmation and
bounded recovery in the affected games.

ABTI report-quality correction from the ten-pass review of V8.8.5 run
`20261203_2048`: the executive summary had included `INSUFFICIENT_EVIDENCE`
checks in its numbered “Prioritized next activities,” which made evidence gaps
look like implementation defects (for example R-09/R-10 with no qualifying
failure events). The summary now prioritizes only FAIL/WARNING outcomes and lists
insufficient-evidence checks separately under “Evidence gaps for future
validation.” A focused regression verifies the distinction.

## V8.8.6 CPU learning corrections

The CPU selector previously gave untried actions infinite UCB scores, allowed
mechanics preferences to inject million-point scores, and had separate survival,
behavior, mechanics and stagnation paths with inconsistent rejection filtering.
Objective reward was consulted only when a CPU visual trial count was already
nonzero. Generic visual change or stagnation could also enter ineffective-action
assessment despite not establishing objective benefit or failure.

V8.8.6 centralizes finite candidate scores and rejection eligibility, ranks
objective progress independently of CPU visual trials, records unavailable
measurement state as unknown, and bounds exploration and controllability. The
entity-effect learner compares tracked state changes with idle environmental
motion and requires repeated, uniquely dispatched trial evidence before a
relationship affects later selection. V886-01–03 remain open until benchmark
evidence establishes objective pipeline availability, rejection impact and
causal attribution behavior in gameplay.

### Run `20261204_0754` evidence update

The four 300-second episodes completed with 4/4 score coverage and aggregate
`0.06581506081946223`. This run did not provide an equivalent operational
comparison with V8.8.5: tactical SGLang failed to start, resulting in zero tactical
requests and 5,996 skips. Objective and indicator discovery requests ran in all
games. Seven distinct indicators have authoritative registration events across
Asteroid Capitalist (2), Cavebots (3) and Off Line (2); Blarglike recorded 25
accepted proposals without a registration event. There were zero objective reward
events and no objective-attributed learning updates. Three games had no confirmed
active gameplay, and Off Line was recovery-exhausted for 98.6% of its episode.

The result summary reports 6,226 action-effect samples and 1,157
learned-penalty selection changes. Embedded decision traces contain 6,230 action
effect records, no entity changes, and no confirmed causal action/entity
relationships. The one Cavebots cue described the defeat outcome rather than
rejection of an action; it had no eligible dispatch and was correctly left
unattributed. Per-candidate score components were not retained in the lean trace,
so live influence is not directly auditable. These are limitations of this
validation run, not evidence that the deterministic fixes failed. Keep all three
issues open and require an operationally matched run with objective measurements,
attributed effects, rejection opportunities and persisted score-component evidence.

## V8.8.8 tactical evaluation

V8.8.8 adds deterministic ABTI checks T-04 and T-05. T-04 records the complete
tactical processing stages and compares p95 capture-to-arbitration age with the
initial 200ms target. T-05 distinguishes CPU agreement from changed selections,
physical dispatches and attributed positive/negative/neutral/unknown outcomes;
it also summarizes abstention reasons and adaptive visual coverage. The matched
A/B/C benchmark runs will establish whether each enabled server was operational.
An enabled-but-failed tactical server is retained as a degraded run and excluded
from operational tactical comparisons. The 512px and 768px crops are bundled in
profile C, so this experiment does not attribute a score difference to one crop
resolution independently. A (`20261204_1215`), B (`20261204_1309`) and C (`20261204_1331`) completed all four 300-second episodes. B scored 0.052586 and C 0.034339 versus A's 0.053836. Earlier attempts (`20261204_1242`, `20261204_1301`) remain partial after a tuple-region prompt crash; completed reruns exercised the correction. Full-trace tactical selection influence was 728 changed CPU choices in B and 3 in C, but only 6 and 5 dispatches were reconciled and neither produced attributed outcome events. C's warmup validation failed before later endpoint recovery; its Cavebots results report 46 action failures without matching trace error events. These runs do not establish tactical benefit. Raw evidence is mirrored compressed for the completed runs. See `docs/experiments/V8.8.8.md` for findings and limitations.

## V8.8.9 corrective evidence

The V8.8.8 A/B/C traces establish a severe physical-execution collapse. A records
5,984 `sustained_stagnation` trial-end events and 5,955 canceled executions out
of 5,971 terminal action executions. The CPU previously ended a trial in the
assessment stage before arbitration could apply its duration horizon. V8.8.9
moves interruption into arbitration and gives continuous directional input a
minimum 0.8-second observation horizon. This is regression-tested only; V889-01
remains open pending gameplay evidence for completed actions and effective
control time.

Lifecycle activity now requires current changing visual evidence after physical
input and does not override explicit title, overlay, loading or terminal cues.
Objective indicators can be measured during `uncertain` lifecycle only when a
fresh, indicator-specific anchor is observed. Measurement skips carry explicit
reasons. These changes address the V8.8.8 zero-active-time and zero-measurement
symptoms, but lifecycle duration, reward attribution and learning influence have
not been verified in a new run; V889-02 and V889-03 remain open.

ABTI now counts action proposals from the actual top-level decision fields and
uses authoritative tactical trace events instead of bounded metric tails. New
R-13 flags high cancellation rates, and per-game analysis includes held-input
time and cancellation counts. Historical Cavebots errors that exist only in
results.json cannot be reconstructed; the existing run remains an
instrumentation gap. V889-04 remains open pending end-to-end reconciliation in
new traces. Periodic tactical outcome exploration is implemented and unit-tested,
but no tactical benefit is claimed; V889-05 remains open.
