# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.058898847631242; coverage: {'scored': 1, 'total': 1}.

### off_line — gcastarter-v2-0-11-offline-restart-codex-60s_r01_01_off_line_off_line

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 285 behaviour transitions Justification: 285 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/285 behavior-transition observations; 0 paired windows Priority: off_line:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 32.4s (held-input state must be checked); 356 confirmed inputs Justification: 356 physical action(s) were confirmed without recorded execution failures. Priority: off_line:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **off_line:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: ed7f753cf57c430782a8c366e2dda044, f6c21c042b484c35b8db2f64c7747bd2, d49302599f4248d0a84b6638a8260335, 07e465a673d7448aaa4126cab7e79a4d.
- **off_line:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 0b92da4332f74e47813468c3bcbd3698, 13155076ebd9459fb7b88205c8119ec2, 76500dfb90cd4dbb948ff392489b52f2, d57005dc201e49c8abddd3a81bad9a15.

### Confirmed root causes and recommended corrections

- **V889-04 [G4, G5]**: Confirmed ABTI accounting/reporting defect: `episode_runtime` uses every completed feedback event when any feedback exists, counting 149 feedback updates as 149 completed actions. That mixes lifecycle feedback events with action completions and duplicates completed executions. The 7-count difference from `effective_actions` is therefore a reporting mismatch: 149 feedback events versus 142 completed programs. Feedback contains 143 unique completed execution IDs, so the trace also shows a 1-ID difference from completed programs that this compact evidence does not explain. The 134 completed programs without physical dispatch are not by themselves evidence of failed input: a completed program may contain no physical input. The supplied evidence does not establish that the runtime gave incorrect feedback. Correction: Count completed actions by distinct `execution_id`, using terminal completion state once per execution. Keep feedback-event totals and state transitions as separate lifecycle metrics. Compare completed execution IDs with selected and dispatched execution IDs using documented identity/alias rules; do not treat absence of physical dispatch as failure without evidence that the program required physical input. Reconcile the 1-ID feedback/program set difference before assigning it a runtime cause.

## Run and benchmark

- **Run:** `V2.0.11-GCA-Starter` / `gcastarter-v2-0-11-offline-restart-codex-60s`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.058898847631242
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 21 pass, 1 warning, 1 fail, 8 insufficient evidence, 20 not applicable
- **Model calls:** 1

Check-level details and evidence gaps are in `trace-analysis.md`.
