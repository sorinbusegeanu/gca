# Improvements

**Counts by category**

CAPABILITY_GAP (5), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

critical (1), high (6), medium (2)

**Counts by target version**

V8.1 (1), V8.8.3 (1), V8.8.5 (1), V8.8.6 (2), V8.8.7 (2), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

blarglike, asteroid_capitalist, cavebots, off_line

**Evidence**

Lifecycle was uncertain for 97.98% of Blarglike; active gameplay accounted for 0 seconds. Asteroid Capitalist was uncertain 28.96%; Cavebots 4.71%. The persisted component window also records dispatch and visual change while lifecycle confidence remains 0.2 in gameplay. This issue was previously observed and remains unresolved.

**Source**

Read-only inspection of `harnesses/lifecycle.py` around lifecycle activity streaks, startup transition confirmation, positive gameplay evidence arbitration and active-state freshness checks; `docs/roadmap.md` V8.1 acceptance and V8.8.9 scope; supplied V10.2 episode traces and the screenshot paths listed above. No gameplay or file changes.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The lifecycle implementation needs fresh, source-grounded positive gameplay evidence to confirm activity; generic screen change alone is insufficient after a title state unless it is distinct, certain, post-dispatch evidence. In Blarglike, the inspected initial screenshot visibly says “Press Any Key to Begin!” (`...r01_02_blarglike_blarglike/screenshots/frame-000000008.jpg`). At observation `gga-1:blarglike:8`, lifecycle correctly classified title and dispatched ArrowUp (events `c31b7130e6b5454bb37d4bc0fc1beaf4`, `4882092396954f31b4964c3de45034e4`, `1d9378253a1c41e9b2738f7b89863b97`). Later verification observations `:12`, `:16`, `:24` had visual assessment unavailable and uncertain official frame timestamps; bounded verification skipped ordinary actions (events `8e51a787bb4f474aad907d474805bed0`, `aafff60ca6bc49f8bc17e1e904bc6ae1`, `a40814257c134f8dab6283e93bb1448f`). At `gga-1:blarglike:28`, assessment reported non-static screen change, but current capture was uncertain; lifecycle remained title/confidence .2 and skipped (`8d52948af85f4421b20fd09996ace2e9`, `ac41796230094cf795f4735d4e75663e`). This is consistent with freshness/ordering gates withholding confirmation, but does not by itself establish which gate rejected the evidence. At `gga-1:blarglike:164`, lifecycle was still uncertain/confidence .2 while an ArrowUp dispatch was recorded (`b5adf06ddf914a51b87e46b86cc8afce`, `98ac46e6f77341638d2ba1a4f27fc7c4`); the referenced screenshot was unavailable in the episode artifact listing, so visual state at that point could not be checked. In the other games, Asteroid Capitalist’s inspected initial screenshot shows its title screen and Play button (`...r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000008.jpg`); summary metrics say it later reached active, but the transition evidence was not inspected. Cavebots observation `gga-1:cavebots:456` is active only by continuity from previously confirmed gameplay, confidence .2 (`17bd81c897694d3194e83dabee43e1c4`), with associated physical input `96825d46b26f433b8a915df47f5172a1`; its screenshot is unavailable. Off Line’s inspected `frame-000000208.jpg` shows a live playfield and numeric counter, consistent with its trace’s fresh ordered post-dispatch numeric HUD evidence; a full lifecycle transition assessment was not completed. Therefore, correct active confirmation is supported for Off Line’s numeric-HUD path, but not established across all other games.

**Cause assessment**

Most likely, Blarglike remains uncertain because the available post-startup visual activity is not considered valid confirmation when timestamps are uncertain or visual assessment is unavailable, and the implementation requires two qualifying activity frames or another positive gameplay signal. The evidence does not isolate the precise failing gate for the episode or rule out a timestamp/visual-evidence production issue. Confidence: medium for the gating explanation, low for the exact failing mechanism.

**Confidence**

Medium for the evidence-gating explanation; low for the exact Blarglike failure mechanism. The cross-game question remains partially unresolved.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "Evidence confirms a persistent Blarglike lifecycle confirmation gap and only partial confirmation of active evidence in the comparison games. V8.1 acceptance explicitly requires lifecycle distinction and verified transitions. The authoritative roadmap identifies V8.8.9 as relevant corrective work but says gameplay validation is pending; it does not establish that this issue is associated with or resolved by that milestone. Keep the issue open and roadmap association unresolved.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

Confirmation remains unavailable for the precise Blarglike gate failure and for the transition evidence in Asteroid Capitalist and Cavebots. The Blarglike observation-164 screenshot was not present in the inspected screenshot listing; Cavebots observation-456 also had no screenshot. No claims are made about their unseen visual contents. The supplied component windows and summary metrics do not replace inspection of those missing intervals. No persistent register update was made.

**Proposed change**

Add trace-visible rejection reasons for each failed lifecycle confirmation gate, including capture timestamp certainty/order, source freshness, actual-dispatch ordering, qualifying-frame streak count, explicit title/signature conflict and protected-state arbitration. For Blarglike, preserve the rule that title-screen animation alone cannot establish gameplay; confirm only after a source-grounded, certain post-dispatch transition or repeated qualifying gameplay evidence. Ensure the official frame delivery path supplies usable capture certainty or explicitly record why it cannot. Avoid inferring active solely from continuous input.

**Regression test**

Read-only investigation only; no tests were run, as requested.

**Acceptance criteria**

On a successful four-game benchmark, Blarglike must transition from title to active based on at least one trace-auditable qualifying post-dispatch confirmation path, with no prolonged title/uncertain state when fresh positive evidence is available. Every rejected candidate confirmation must record its rejecting gate. Asteroid Capitalist and Cavebots must each show positive active evidence and an exact lifecycle transition trace; Off Line’s numeric-HUD path must remain current, ordered, post-dispatch and source-grounded. Under genuinely uncertain evidence, lifecycle remains uncertain while CPU decisions are permitted. Retain the episode screenshots and trace intervals needed to verify these criteria; report per-game confirmation coverage and false-active/false-title counts.

### V886-02 — Rejection cues do not yet produce verified selection effects

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

all four games

**Evidence**

E-03 observed two cues, but none were attributed; one was explicitly unattributed. There is therefore no evidence that a rejection penalty changed a later eligible CPU choice.

**Source**

E-03; V82-06 lacks learning updates; issue register V886-02 and V81-06

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

No uniquely attributable rejection-to-dispatch evidence chain was captured in this run.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V886-03 — Action effects lack confirmed causal evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Evidence**

Sampled action effects have uncertain causal status, attribution confidence 0, and no tracked entities. Cavebots shows near-zero frame difference after a dispatched click; Off Line shows a small change after ArrowRight but no attributed objective progress. Other selected windows lack retained screenshots or execution outcomes.

**Source**

Sampled component decision windows; S-02 notes identity accuracy requires annotated fixtures; issue register V886-03

**Roadmap milestone**

V8.8.6

**Candidate future roadmap associations**

V10

**Target version**

V8.8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Visual changes and input dispatches are available but do not provide confirmed action-to-entity or action-to-objective relationships.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-03 — Strategic guidance has no attributable progress evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

all four games

**Evidence**

E-06 reports 191 applicable guidance events and zero followed by attributable progress. It identifies only temporal associations and explicitly makes no causal claim. The score comparisons are outcome differences only and do not establish guidance causality.

**Source**

E-06 and its interpretation; V82-05 through V82-07 insufficient evidence; issue register V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied trace has no objective-progress events attributed to guidance-following actions, so gameplay influence on progress is unverified.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-04 — Strategic objective and actionable guidance initialize slowly

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Evidence**

Objective initialization took 13.8s, 31.1s, 23.8s, and 30.8s respectively; actionable guidance had nearly the same delays. Three of four exceed the roadmap-referenced 20-second guidance target, and Blarglike exceeds the 15-second objective target.

**Source**

E-04, E-05 episode timing records; issue register V887-04

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The actionable strategic objective/guidance is validated too late; the supplied evidence does not isolate why requests are delayed or take time to validate.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V889-01 — CPU action starvation during prolonged Blarglike gap

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

blarglike

**Evidence**

R-09 records a 15.6-second gap from 8.6s to 24.2s, with 308 observations between first and last references and no lifecycle ownership. This is a current runtime failure even though aggregate effective-action counts are high.

**Source**

Trace: `episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/trace.jsonl`; key event `ce2276ce443e4d09a4a313d19de3bc6d`, observation `gga-1:blarglike:172`, and terminal gap decision `b1fa23b7dcde46149013443addf26cb9`, observation `gga-1:blarglike:476`. Screenshot inspected: `.../screenshots/frame-000000412.jpg`. Implementation inspected: `harnesses/hybrid.py`, decision arbitration and plan-clearing branches around lines 5000–5075.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the supplied trace, agent decisions repeatedly return `wait` from 8.6s through 23.8s despite `cpu_action` being ArrowUp and `execution_lifecycle_owner=null`, `cpu_suppressed_by_lifecycle=false`, and lifecycle `uncertain`. For example, event `ce2276ce443e4d09a4a313d19de3bc6d` at observation `gga-1:blarglike:172` records that state. At `gga-1:blarglike:476`, event `b1fa23b7dcde46149013443addf26cb9` still returns `wait`; `gga-1:blarglike:480` then receives a press-key decision at 24.0s. The screenshot I inspected, `data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes/episodes/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes_r01_02_blarglike_blarglike/screenshots/frame-000000412.jpg`, shows active dungeon gameplay, HUD battery 17/50, and a wall-collision message. The game is not visibly at a title screen in that captured frame.

**Cause assessment**

The CPU selected an action, but the final plan was empty before dispatch. Lifecycle ownership and explicit lifecycle suppression are absent in the decision records, so lifecycle arbitration is not evidenced as the blocker. The inspected implementation has separate gates that can clear selected_plan: lifecycle ownership, an unknown-lifecycle idle baseline, and pending discrete-control objective initialization (`harnesses/hybrid.py`, around lines 5000–5075). The evidence examined does not establish which gate cleared the plan during this gap. No relevant tactical or strategic response in the supplied interval is shown to have caused the repeated waits.

**Confidence**

High that arbitration/final-plan selection prevented CPU actions from reaching dispatch; low on the precise gate responsible.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The trace demonstrates a runtime action-delivery defect during the reported interval. The precise gate is unconfirmed, and no authoritative roadmap association was established from the inspected evidence; the candidate V12 association is therefore not adopted.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied component decision windows do not include this interval’s relevant screenshot references, and the `screenshots` list is empty. I inspected the retained frame at 20.6s, but did not inspect screenshots at both gap boundaries or every intervening selected frame. The supplied excerpts do not expose a definitive plan-clearing event for the repeated waits, so the exact arbitration/dispatch state remains unconfirmed.

**Proposed change**

Trace the exact plan-clearing/arbitration reason on each decision, including whether lifecycle baseline or pending objective initialization is active, and preserve CPU action ownership when no lifecycle or controller owns the slot. Add a recovery path that resumes CPU dispatch as soon as those gates no longer apply. The supplied evidence is insufficient to select one of these gates as the confirmed fix.

**Regression test**

No gameplay or tests were run, per instruction. A later validation should confirm from trace that every CPU-selected executable action either dispatches or records a specific suppressing owner/reason, and that an active-gameplay interval does not silently produce repeated empty plans.

**Acceptance criteria**

On a controlled replay of the same interval, no gap between valid CPU action selection and physical dispatch may exceed 1.0s unless the trace identifies a valid lifecycle/controller owner and its bounded action. Each selected action must have a matching dispatch or explicit suppression reason; the suppression must clear and dispatch resume within one decision after its condition ends.

### V889-03 — Objective indicators and reward learning remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

all four games

**Evidence**

V82-02–07 and V82-09–10 have no qualifying measurements, reward events, attribution, learning updates, or alignment pairs. V82-01 records one objective-linked indicator discovery but not a successful measurement. The current ABTI checks do not establish end-to-end objective reward learning.

**Source**

Inspected the four episode trace.jsonl files in data/experiments/V10.2/v102_tactical_on_qwen35_08b_fourgame_60_action_outcomes; screenshot frame-000000912.jpg; harnesses/rewards.py and harnesses/hybrid.py; docs/roadmap.md V8.2 acceptance and docs/experiments/V8.8.9.md.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The failure is upstream of objective reward attribution and CPU learning. In asteroid_capitalist, indicator discovery succeeded: event a7c0fba448af42fbbe1121db4c9c5bcf at observation gga-1:asteroid_capitalist:872 accepted two definitions, and ee104797190d4db6b9e604c9eacdd1f6 registered them. At observation gga-1:asteroid_capitalist:1188, events e5e89c5e02ce49378d8fc01a41203ea3 and 7b393a5f155b477589e1d93b83a5be14 skipped both measurements with reason required_visual_anchor_missing. The inspected screenshot frame-000000912.jpg visibly contains the score HUD and five life icons, but it is not the skipped-measurement observation. In blarglike, cavebots and off_line, objective responses were adapted with zero indicator definitions proposed: e5b556bd98624c03867f89b679ae781b at gga-1:blarglike:164, 3ff4efa2962a4abda6835a77c96ddd30 at gga-1:cavebots:8, and c09961bf83ee4dfcb0126c8502e288ef at gga-1:off_line:208. The supplied issue evidence reports no qualifying measurements, objective rewards, attributed dispatches, or CPU learning updates.

**Cause assessment**

There are two evidenced stopping points. For three games, objective understanding did not yield machine-readable indicator definitions; the trace does not establish why indicator discovery was not subsequently completed. For asteroid_capitalist, discovery and registration worked, then measurement applicability rejected both indicators because required visual anchors were missing. The reward engine requires matching visible-anchor tokens for required_anchors (harnesses/rewards.py:1333-1343, 1345-1382), and hybrid.py emits a skipped-measurement event from that result (lines 3728-3742). With no measurements, the downstream reward, dispatch-attribution and CPU-learning stages have no demonstrated input. The exact reason the visible HUD anchors were absent from the measurement observation’s anchor set is unconfirmed.

**Confidence**

High that the first observed break is before reward generation: missing definitions in three episodes and anchor-gated measurement skips in asteroid_capitalist. Medium on the specific underlying cause of anchor loss or absent discovery scheduling.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F1", "F2", "F8", "F9"], "justification": "The authoritative roadmap assigns objective-aligned visual reward extraction, physical-dispatch attribution, and CPU estimate influence to V8.2. V8.8.9 is the corrective target indicated by the inspected experiment note, which still lists indicator measurement and attributed reward validation as pending. This is a proposed classification only; the persistent register was not changed.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The supplied traces establish missing indicator proposals in blarglike, cavebots and off_line, but do not establish why discovery did not complete. The skipped asteroid measurements reference observation gga-1:asteroid_capitalist:1188, whose screenshot was unavailable for inspection; the inspected frame-000000912.jpg is earlier and only confirms that the HUD indicators can be visually present in the episode. Therefore the specific anchor-collection or matching failure and any subsequent reward-attribution/learning implementation defect remain unconfirmed. No component decision window had both a directly inspected matching screenshot and trace evidence sufficient for a semantic action judgment.

**Proposed change**

Instrument the indicator pipeline at each boundary with bounded per-observation evidence: discovery eligibility/request outcome, proposed and registered definitions, current lifecycle and scene, visible-anchor set and failed anchor tokens, measurement result, resulting reward eligibility, matched physical dispatch/trial, and learning update outcome. Then correct the first failing gate: ensure objective-derived indicators reach discovery or schedule discovery when definitions are absent; for asteroid_capitalist, make anchor matching use the same visible HUD evidence represented by the indicator definitions while retaining the fresh-screenshot and applicability safeguards. Do not infer reward attribution or learning from score changes.

**Regression test**

No tests or gameplay were run, as requested. The correction should be accepted with offline trace-backed fixtures covering: objective response without definitions leading to a recorded discovery attempt; a registered indicator with a visible anchor producing a fresh measurement; a missing anchor producing an explicit skip reason; and any resulting reward being attributed once to a recorded physical dispatch before CPU learning updates.

**Acceptance criteria**

For each of the four games, retained traces show the pipeline outcome at every stage. Where a valid indicator anchor is visible in a fresh observation, at least one valid measurement is emitted; a classified objective reward is linked to that measurement and to a recorded physical dispatch/trial; and an eligible CPU learning update is recorded exactly once. Where any stage cannot proceed, its explicit reason is traced. Offline fixtures verify anchor matching and no evaluator-state leakage. Gameplay benefit remains unclaimed until matched benchmark evidence exists.

## Optimization opportunities

No issues recorded.

## Required investigations

### V883-04 — Cavebots decision processing cost remains unmeasured by stage

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

cavebots

**Evidence**

The current run reports decision latency p95 0.02398s in one check and no missed decision boundaries, but the roadmap register preserves a prior Cavebots stage-attribution investigation. This run's evidence does not provide the required per-stage spans to resolve that prior finding.

**Source**

R-02, R-04; issue register V883-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V12

**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The supplied evidence does not isolate CPU selection, recognition, or other phase costs for the previously observed missed-boundary issue.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-02 — Routine coaching share and strategic request fairness remain unresolved

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

all four games

**Evidence**

The register's prior observation reports 87 requests, with only 4 routine-coaching requests; this run's late objectives/guidance and zero progress attribution show unresolved strategic effectiveness, but the supplied run does not provide request-category share counts to confirm persistent domination.

**Source**

Issue register V887-02; E-05 and E-06

**Roadmap milestone**

V8.8.5

**Candidate future roadmap associations**

V12

**Target version**

V8.8.5

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Earlier evidence showed request categories competing with routine coaching; current supplied evidence does not establish whether that distribution persists.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
