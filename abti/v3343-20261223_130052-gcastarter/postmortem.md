# Gameplay post-mortem analysis

LLM assessment requests: 2/5 (including failed requests).
Execution, lifecycle, score, resource and scheduling metrics below are calculated deterministically from traces; GPT assessments are representative, not per-execution.

## Per-game assessments

### cavebots

**Status:** complete

#### Gameplay

Across three 300-second episodes, final evaluator scores were 80 (normalized 0.3517), 94 (0.33), and 177 (0.295). These differ from observed peaks (211, 198, and 177); no separate benchmark best is supplied. Core survival remains short: the sampled battle in episode 2 shows Defeat at 00:03:18. Persistent problems were repeated excavation at unreachable or indestructible blocks, poor Core/camera localization, and little conversion of mined resources into defenses. In episode 2 Stone reached 11, then 5 at the end; Iron remained 0. In episode 3 Energy reached 28 but Iron stayed 0 and Stone ended at 3. The screenshots are consistent with repeated views of rock/terrain and little visible development, but pixel changes alone do not establish action outcomes.
Evidence: gga-1:cavebots:4072, gga-1:cavebots:5992, gga-1:cavebots:5988

#### Recovery

Each episode recorded one confirmed restart, taking 3.95s, 4.19s, and 3.19s respectively; no starts were recorded. Recovery therefore executed, but one restart per run did not prevent low survival scores. Episode 2 has direct defeat evidence; the score resets around the 200s in episodes 1 and 2 are consistent with a new battle beginning at zero, though the exact trigger is not fully established by these samples.
Evidence: b8611d87aa84492699feadef0295f80e, ebcb5941829e4b34915dcedc628e8c9e, 0d5f43d1a9454bd2a1c0ec7634cfb9e8, gga-1:cavebots:4072

#### Execution

Physical execution was generally reliable: the three episodes report 240, 231, and 249 completed verified steps, with zero validation/execution failures in episodes 1–2; episode 3 had one validation failure and one failed LLM request. However, repeated fixed-coordinate left-click batches (14–15 clicks early per episode) and long repeated key/click patterns were common, often without an observed resource gain. Better-supported useful patterns are targeted digs that coincide with resource growth: episode 2 Stone rose to 11 during excavation, and episode 3 late digging coincided with Energy-rate increase to +1.6/s and Stone reaching 5. Attribution for individual actions remains uncertain where metrics label progress uncertain or no direct outcome was assessed. Q presses were repeated in episode 3 despite zero Iron, while the displayed Generator cost was 1 Iron/6 Stone.
Evidence: dig-near-core, 969a085e48ec46289fd576a3b32fc471, 17ba32f70d9a49f595c7478346edfa53, gga-1:cavebots:5992, gga-1:cavebots:5316, 484fbcb357b044ae9ac72666863dea49

#### Strategic LLM

All episodes had roughly 30 strategic requests and ~4.7–5.3s mean latency; 28–29 delayed requests per run slightly exceeded the expected 10-second interval. Recommendation-to-execution delay medians were about 2.1–3.3s, but spatial grounding was often uncertain or stale. Advice correctly recognized the need to dig, gather Iron/Stone, and build generators/defenses, and eventually noticed indestructible blocks. Contribution was weak: recommendations repeatedly proposed digging around guessed Core coordinates, contradicted earlier location claims, and often continued after unreachable-block evidence. Episode 1’s late generated scripts included digging and moving without a reliable tested route; episode 2 correctly noted the 1 Iron/6 Stone Generator requirement but ended without Iron; episode 3 similarly proposed building while Iron stayed 0. Scores and trace do not establish that strategic actions caused either survival or failure.
Evidence: 4b5e08fee68e43fba145b8f6c4c83556, db9918fc59b144c0ba91bd6554dbf0a8, 9649f889df4d472ea2785ed9a483ee95, d2429501576c475d9db583173e7af9f6, 84ada025772f4526b667b51ec45da75b, 04bfee3ec68d4c6a96e20b65f5daa94b, e81d423746ff4e26bdbc263e6fbfd15a

#### OCR

OCR repeatedly surfaced actionable cues, including “Unreachable block,” “Error: can't dig here,” “Outer block (indestructible),” Generator cost (1 Iron/6 Stone), and episode 2’s Defeat/timer. Yet all 4,327, 4,316, and 4,099 recognized OCR regions per episode were awaiting strategic assessment; zero were strategically classified. This is a postmortem classification gap, not proof that the runtime controller ignored every OCR message. No detected failure-message count was recorded in current-state metrics despite recognized failure text.
Evidence: gga-1:cavebots:1856, gga-1:cavebots:2996, gga-1:cavebots:5992, gga-1:cavebots:4072

#### Memory

Strategic memory was available and retained useful facts such as the controls, resource costs, obstacle labels, and the need to dig adjacent to open ground. But it was not reliably updated into a stable map/state: findings repeatedly misplaced the Core, treated uncertain coordinates as facts, and revisited already disproven dig locations. Retention is therefore present, while useful consolidation and correction are uncertain/weak. Zero formal A03 execution assessments means no classifications were recorded; it does not show runtime reward attribution or CPU learning was absent.
Evidence: 4b5e08fee68e43fba145b8f6c4c83556, db9918fc59b144c0ba91bd6554dbf0a8, 1319a615f95c42aa946d61b3c4b97a4c, gameplay_outcome_metrics

#### Prioritized recommendations

1. Make every dig/build action contingent on a fresh, localized state check: identify Core, camera offset, reachable adjacent tile, terrain type, and current resources; stop retrying coordinates after “Unreachable” or indestructible feedback. Prefer single-step action, verify, then update the map. (evidence: gga-1:cavebots:1856, gga-1:cavebots:2996, gga-1:cavebots:4072, f330516e8f4e46808050db70f8938b13)
2. Use an explicit resource-to-defense plan: mine until requirements are met, prioritize Iron acquisition, build a Generator only with 1 Iron and 6 Stone, then spend on defenses/bot production rather than continuing low-value excavation. Confirm each build by resource/state change before repeating. (evidence: gga-1:cavebots:3112, gga-1:cavebots:5992, gga-1:cavebots:5316)
3. Replace long fixed-coordinate/repeated-input batches and idle loops with short, outcome-gated steps; shorten strategic loop latency and refresh spatial evidence before executing delayed recommendations. This should reduce stale actions and leave more time for setup before attacks. (evidence: dig-near-core, 1c80deeb62fe4de0984d1c414b977eb0, e81d423746ff4e26bdbc263e6fbfd15a)
4. Classify OCR instructions and failures into durable state, and explicitly record verified per-action outcomes/resources. Use those records to retire failed scripts and preserve successful routes across episodes; current zero formal outcome assessments leave effectiveness largely unmeasured. (evidence: gga-1:cavebots:1856, gga-1:cavebots:4072, gameplay_outcome_metrics, strategic_memory)

## Cross-game assessment

**Status:** complete

### Common harness defects

- Score telemetry has no score-value observations despite dense evaluator sampling; per-action reward attribution is therefore unavailable. Do not treat this as proof the runtime controller lacked score feedback.
- OCR produced 4,099–4,327 regions per episode, but none received formal strategic classification, leaving important cues such as “Unreachable block,” “can't dig here,” and build costs without recorded postmortem disposition. This does not show runtime ignored all OCR.
- Recommendations commonly executed 6–10 seconds after their source observation; some spatial advice was stale. This favors short, freshly grounded action cycles over delayed coordinate plans.
- Recovery was confirmed once in each episode, but repeated restarts did not ensure score preservation or sustained survival. Treat restart execution as reliable, recovery policy as ineffective for score.

### Game-specific problems

- CaveBots scores were weak and inconsistent: final evaluator raw/normalized scores were 80/0.3517, 94/0.33, and 177/0.295; observed peaks were 211, 198, and 177 respectively. No separate benchmark-best score was supplied. The score resets in the first two traces align with restart periods, but exact causality is not established.
- Repeated digging at unreachable or indestructible blocks and uncertain Core/camera localization wasted effort. Resource accumulation did not reliably become defenses: Iron ended at zero in episodes 2 and 3, while the Generator required 1 Iron and 6 Stone.
- The controller registered many near-duplicate fixed-coordinate dig/move scripts (84, 93, and 71 registered per episode), with several selected zero times. This creates a script-selection and maintenance burden without evidence of improved outcomes.
- Execution plumbing was mostly sound: verified steps were overwhelmingly completed with no execution failures, but episode 3 had one invalid strategic response and one HTTP 502 failure.

### Transferable gameplay knowledge

- In CaveBots, treat OCR feedback as state: “Unreachable block,” “Outer block (indestructible),” and “Error: can't dig here” should invalidate the target/route rather than trigger another nearby blind retry.
- Use adjacent, reachable excavation and verify resource deltas before extending a route. Stone increased substantially in one run, so mining can yield resources, but individual action causality remains unverified.
- Convert resources into survival capacity with explicit prerequisites: obtain Iron as well as Stone before attempting the Generator; confirm construction and resulting state before repeating. Repeated Q presses while Iron was zero were not a productive plan.
- Maintain Core location and camera offset as uncertain until re-localized after scrolling or movement; stale coordinates should not be carried forward as facts.

### Script consolidation decisions

- Consolidate coordinate variants into a small parameterized set: localized adjacent dig, verified move-core, resource/build action, and camera re-localization. Keep coordinates runtime-derived, not hard-coded per episode.
- Retain only scripts with demonstrated selection and verified state/resource outcomes; quarantine zero-selected and repeated-coordinate variants until evaluated. Execution completion alone is not evidence of gameplay success.
- Separate generic harness recovery/start/idle primitives from CaveBots-specific mining, resource acquisition, and defense plans; avoid encoding unverified strategic hypotheses as reusable scripts.

### Prioritized recommendations

- P1 — Add a fresh state gate before every dig or build: localize Core and camera, classify target reachability/terrain, and check resources. Abort a target after unreachable/indestructible feedback; this directly addresses repeated low-value excavation.
- P2 — Replace open-ended mining with a resource-to-defense policy: pursue Iron, meet the 1 Iron/6 Stone Generator requirement, then build and verify defenses or production. Use resource changes as the progress criterion rather than number of completed inputs.
- P3 — Shorten the observe-decide-act-verify loop. Refresh spatial evidence before executing delayed advice, cap repeated actions, and avoid idle/repeated batches unless a verified plan requires them.
- P4 — Improve postmortem instrumentation and memory: classify actionable OCR, associate executions with before/after resource and score observations, and persist verified route outcomes. This will distinguish useful scripts from merely completed inputs and support score-led iteration.
- P5 — Keep recovery but trigger it from explicit defeat/stagnation evidence and resume with a revised plan; do not treat a confirmed restart as recovery success.

## Deterministic evidence and metrics

## cavebots — v3343-20261223_130052-gcastarter_r01_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 80.0; highest observed evaluator sample: 211.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 32 change(s) across Energy, Stone: 30 increased and 2 decreased; maximum values changed in 0 reading(s); 30 change(s) overlap verified script executions. Progress attribution: 6 passive, 13 action-associated, and 13 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4327; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4327.
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).


### Visual summary

See the representative per-game assessment above; this report does not request separate per-screenshot LLM reviews.

### Strategic LLM Memory

- Average findings length: 76.3 words across 29 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3343-20261223_130052-gcastarter_r02_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 94.0; highest observed evaluator sample: 198.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 48 change(s) across Energy, Stone: 37 increased and 11 decreased; maximum values changed in 0 reading(s); 48 change(s) overlap verified script executions. Progress attribution: 2 passive, 26 action-associated, and 20 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4316; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4316.
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).


### Visual summary

See the representative per-game assessment above; this report does not request separate per-screenshot LLM reviews.

### Strategic LLM Memory

- Average findings length: 81.0 words across 29 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## cavebots — v3343-20261223_130052-gcastarter_r03_01_cavebots

Duration: 300.00s; representative visual assessment: `complete`.

### Post-mortem analysis checklist

### Score terminology

Final evaluator raw score for this run: 177.0; highest observed evaluator sample: 177.0; benchmark best score: not separately supplied.

### Resource indicator changes

OCR logged 31 change(s) across Energy, stone: 27 increased and 4 decreased; maximum values changed in 0 reading(s); 31 change(s) overlap verified script executions. Progress attribution: 2 passive, 14 action-associated, and 15 uncertain. Positive and negative describe numeric direction only; resource-specific gameplay benefit is not inferred.

### Gameplay failure messages

Trace-recorded failure-message OCR regions: 4099; explicit failures identified by GPT Luna: 0; OCR messages awaiting assessment: 4099.
- **By message:** none recorded.
- **By script:** none recorded.
- **Repeated executions on the same message:** none recorded.

- **Time stuck on start screen:** unavailable (visual review did not complete).
- **Time stuck on death or restart screen:** unavailable (visual review did not complete).
- **Time stuck in menus:** unavailable (visual review did not complete).
- **Time repeating actions without visible results:** unavailable (visual review did not complete).
- **Time without input during active gameplay:** unavailable (visual review did not complete).


### Visual summary

See the representative per-game assessment above; this report does not request separate per-screenshot LLM reviews.

### Strategic LLM Memory

- Average findings length: 72.3 words across 27 response(s).
- Memory quality and retained knowledge are assessed once in the representative per-game assessment above.

## Start_Restart timing

Average time from recognized lifecycle recovery to visually confirmed active gameplay.

| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |
|---|---:|---:|---:|---:|---:|
| cavebots | N/A | 3.78s | 3.78s | 3 | 0 |

## Current game state evidence

| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |
|---|---:|---:|---:|---:|---:|
| cavebots | 1491 | 0 | 2921 | 0 | 0 |

## Gameplay outcome assessments (recorded A03) and measurement effectiveness

Per-execution counts below use assessments already present in the runtime trace, if any; they are not new per-execution postmortem requests. GPT Luna's execution discussion is representative at game level. Zero recorded A03 assessments means no formal A03 classifications were stored; it does not establish that runtime score-reward attribution or CPU learning was absent.

| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| cavebots | 0/659 (0.0%) | 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |

### Runtime score-reward calculations

These deterministic trace events are separate from formal A03 outcome assessments.

| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |
|---|---:|---:|---:|---:|
| cavebots | 0 | 0 | 0 | 0.000 |

### Measurement coverage

| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |
|---|---:|---:|---:|---:|---:|---:|
| cavebots | 666/678 (98.2%) | 659/678 (97.2%) | 0/678 (0.0%) | 629/678 (92.8%) | 524/678 (77.3%) | 261/678 (38.5%) |

Measurement coverage is computed over all eligible execution IDs and is independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the closest available performance signal when attribution is specific; health/resource changes show tradeoffs; pixel change only shows visual activity; paired screenshots provide context. Outcome classifications are model assessments, not causal validation. Coverage shows whether a measurement was available, not whether it predicts success or whether one script caused an overlapping score/resource change.


### Evidence reference status

Each eligible invocation is counted once. Status columns are mutually exclusive and reconcile to the eligible execution population; invalid references are retained as their own status.

| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |
|---|---:|---:|---:|---:|---:|---:|---:|
| cavebots | 659 | 0 | 0 | 0 | 0 | 0 | 0/659 |

## Strategic recommendation freshness

Trace-time delays include evidence/inference, CPU selection and total recommendation age. Rows require matching request, response, script and physical execution; outcome classification is independent.

| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |
|---|---:|---:|---:|---:|---|
| cavebots | 269 | 6.17s / 7.72s | 2.83s / 9.79s | 9.17s / 15.40s | N/A |

Spatial recommendation checks

| Game | Applicable at source frame | Stale at execution | Uncertain applicability |
|---|---:|---:|---:|
| cavebots | 0 | 25 | 150 |

## Repeated ineffective executions

Patterns require an R02 relevant failure message and at least two distinct executions classified ineffective by A03.

| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |
|---|---|---|---|---:|---|
| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |

## Strategic and debug performance

Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.

| Game | Metric | Median | P95 | Maximum | Samples |
|---|---|---:|---:|---:|---:|
| cavebots | Strategic screenshot preparation (P01) | 0.2228 | 0.2577 | 0.2686 | 91 |
| cavebots | Strategic prompt construction (P02) | 0.0043 | 0.0093 | 0.0120 | 91 |
| cavebots | Scheduled to inference submission (P03) | 0.2301 | 0.6735 | 0.8398 | 91 |
| cavebots | OCR result processing in gameplay callback (P04) | 0.0004 | 0.0019 | 0.0066 | 1491 |
| cavebots | Debug evidence preparation and enqueue (P05) | 0.0000 | 0.0001 | 0.0002 | 89 |
| cavebots | Gameplay callback duration (P06) | 0.2146 | 0.6750 | 1.0067 | 1491 |
| cavebots | Event loop scheduling delay (P07) | 0.0457 | 0.5664 | 0.9654 | 91 |
| cavebots | Debug writer queue backlog (P08) | 2.0000 | 3.0000 | 4.0000 | 1491 |
| cavebots | Debug writer processing duration (P08_processing_duration) | 0.0007 | 0.0018 | 0.0086 | 1491 |
| cavebots | Strategic request interval (P09) | 10.3561 | 10.8182 | 11.1932 | 88 |
| cavebots | Strategic inference duration (P10) | 5.0444 | 6.8904 | 10.9661 | 90 |
| cavebots | Total strategic request duration (P11) | 5.2942 | 7.2763 | 11.1739 | 90 |
| cavebots | Agent/OCR worker CPU utilization (P12) | 152.2875 | 192.6111 | 294.4090 | 2917 |
| cavebots | Agent process CPU utilization (P12_agent_process) | 104.4265 | 195.6987 | 294.4090 | 1491 |
| cavebots | PP-OCR worker process CPU utilization (P12_ppocr_worker_process) | 164.5710 | 191.5800 | 230.0402 | 1426 |
| cavebots | Delayed strategic requests | N/A | N/A | 85 | 85 |
| cavebots | Delayed `d2429501576c475d9db583173e7af9f6`: 10.700s vs 10.000s | N/A | N/A | P01=0.2052, P02=0.0035, P03=0.2092, P04=0.0002, P05=0.0000, P06=0.6268, P07=0.4904, P08=2.0000, P08_processing_duration=0.0005, P09=10.7003, P10=4.7539, P11=4.9630, P12=147.7751, P12_agent_process=117.1170, P12_ppocr_worker_process=147.7751 | 1 |
| cavebots | Delayed `e81d423746ff4e26bdbc263e6fbfd15a`: 10.689s vs 10.000s | N/A | N/A | P01=0.1978, P02=0.0034, P03=0.6868, P04=0.0019, P05=0.0000, P06=0.5634, P07=0.0015, P08=1.0000, P08_processing_duration=0.0036, P09=10.6889, P10=4.5931, P11=5.2799, P12=185.6484, P12_agent_process=103.1733, P12_ppocr_worker_process=185.6484 | 1 |
| cavebots | Delayed `1f6ccadec9f640f9923d1e7fa45b2385`: 10.675s vs 10.000s | N/A | N/A | P01=0.1955, P02=0.0091, P03=0.6735, P04=0.0005, P05=0.0000, P06=0.5235, P07=0.0011, P08=3.0000, P08_processing_duration=0.0001, P09=10.6751, P10=4.6240, P11=5.2974, P12=151.2122, P12_agent_process=168.7883, P12_ppocr_worker_process=151.2122 | 1 |
| cavebots | Delayed `6771db3f585d4d69847c22321385f694`: 10.670s vs 10.000s | N/A | N/A | P01=0.2356, P02=0.0027, P03=0.6688, P04=0.0003, P05=0.0001, P06=0.5732, P07=0.0008, P08=1.0000, P08_processing_duration=0.0008, P09=10.6701, P10=6.8660, P11=7.5349, P12=162.9222, P12_agent_process=103.5953, P12_ppocr_worker_process=162.9222 | 1 |
| cavebots | Delayed `9e0d42c2ac8c40ba81658812e24c7178`: 10.606s vs 10.000s | N/A | N/A | P01=0.2226, P02=0.0027, P03=0.2256, P04=0.0003, P05=0.0001, P06=0.6191, P07=0.3799, P08=1.0000, P08_processing_duration=0.0005, P09=10.6060, P10=7.7061, P11=7.9317, P12=148.3437, P12_agent_process=118.8665, P12_ppocr_worker_process=148.3437 | 1 |
| cavebots | Delayed `450fc9e051da4845a2da4a4856bfbdb3`: 10.600s vs 10.000s | N/A | N/A | P01=0.1921, P02=0.0093, P03=0.2023, P04=0.0003, P05=0.0000, P06=0.5920, P07=0.3968, P08=3.0000, P08_processing_duration=0.0009, P09=10.5999, P10=4.6617, P11=4.8641, P12=182.8917, P12_agent_process=174.6962, P12_ppocr_worker_process=182.8917 | 1 |
| cavebots | Delayed `4fbbbf10818f405b827e6a845a4c246d`: 10.505s vs 10.000s | N/A | N/A | P01=0.2233, P02=0.0042, P03=0.2280, P04=0.0004, P05=0.0001, P06=0.5128, P07=0.2769, P08=2.0000, P08_processing_duration=0.0017, P09=10.5054, P10=4.4114, P11=4.6394, P12=162.9071, P12_agent_process=103.0011, P12_ppocr_worker_process=162.9071 | 1 |
| cavebots | Delayed `68dc285df2354ab3bc333ca2e104ec2c`: 10.357s vs 10.000s | N/A | N/A | P01=0.2268, P02=0.0082, P03=0.3547, P04=0.0004, P05=0.0000, P06=0.1140, P07=0.0008, P08=1.0000, P08_processing_duration=0.0009, P09=10.3565, P10=5.2834, P11=5.6381, P12=177.6581, P12_agent_process=102.2610, P12_ppocr_worker_process=177.6581 | 1 |
| cavebots | Delayed `dc040c5f986a4b68a1508e9be817a7e5`: 10.349s vs 10.000s | N/A | N/A | P01=0.2536, P02=0.0063, P03=0.2603, P04=0.0003, P05=0.0000, P06=0.1265, P07=0.0880, P08=2.0000, P08_processing_duration=0.0004, P09=10.3492, P10=5.0598, P11=5.3200, P12=181.4971, P12_agent_process=100.7293, P12_ppocr_worker_process=181.4971 | 1 |
| cavebots | Delayed `79ca0a74e8d048d0af7c505ee3eee471`: 10.338s vs 10.000s | N/A | N/A | P01=0.2127, P02=0.0092, P03=0.3356, P04=0.0014, P05=0.0001, P06=0.1221, P07=0.0018, P08=1.0000, P08_processing_duration=0.0001, P09=10.3380, P10=4.6490, P11=4.9846, P12=149.1516, P12_agent_process=106.6886, P12_ppocr_worker_process=149.1516 | 1 |
| cavebots | Delayed `cabc4e15f37042d7ac64410e7a7b62fe`: 10.314s vs 10.000s | N/A | N/A | P01=0.2498, P02=0.0030, P03=0.2533, P04=0.0003, P05=0.0001, P06=0.1225, P07=0.0598, P08=2.0000, P08_processing_duration=0.0003, P09=10.3139, P10=4.1598, P11=4.4131, P12=152.4184, P12_agent_process=122.8701, P12_ppocr_worker_process=152.4184 | 1 |
| cavebots | Delayed `9fc1342ce4e04a4082d609853f1e492d`: 10.313s vs 10.000s | N/A | N/A | P01=0.2261, P02=0.0030, P03=0.2295, P04=0.0013, P05=0.0000, P06=0.1251, P07=0.0827, P08=2.0000, P08_processing_duration=0.0003, P09=10.3131, P10=4.4422, P11=4.6718, P12=158.4452, P12_agent_process=100.7556, P12_ppocr_worker_process=158.4452 | 1 |
| cavebots | Delayed `970459ba38b74e3ba9d0f7d6ea823a6f`: 10.297s vs 10.000s | N/A | N/A | P01=0.1939, P02=0.0120, P03=0.2064, P04=0.0003, P05=0.0000, P06=0.5507, P07=0.0896, P08=3.0000, P08_processing_duration=0.0008, P09=10.2966, P10=4.9305, P11=5.1369, P12=178.9758, P12_agent_process=102.6249, P12_ppocr_worker_process=178.9758 | 1 |
| cavebots | Delayed `db9918fc59b144c0ba91bd6554dbf0a8`: 10.294s vs 10.000s | N/A | N/A | P01=0.2231, P02=0.0063, P03=0.2301, P04=0.0003, P05=0.0000, P06=0.1148, P07=0.0628, P08=1.0000, P08_processing_duration=0.0004, P09=10.2935, P10=5.3091, P11=5.5393, P12=168.6981, P12_agent_process=122.9924, P12_ppocr_worker_process=168.6981 | 1 |
| cavebots | Delayed `cac3236b2bd24966b423cafa5d63febf`: 10.286s vs 10.000s | N/A | N/A | P01=0.2305, P02=0.0056, P03=0.2842, P04=0.0012, P05=0.0000, P06=0.1198, P07=0.0010, P08=2.0000, P08_processing_duration=0.0010, P09=10.2859, P10=4.4707, P11=4.7548, P12=167.8824, P12_agent_process=100.8142, P12_ppocr_worker_process=167.8824 | 1 |
| cavebots | Delayed `a3258e53fe804a9ca7e6d62fe15e0350`: 10.276s vs 10.000s | N/A | N/A | P01=0.1987, P02=0.0066, P03=0.2730, P04=0.0004, P05=0.0001, P06=0.1046, P07=0.0012, P08=2.0000, P08_processing_duration=0.0007, P09=10.2759, P10=3.3426, P11=3.6156, P12=166.8321, P12_agent_process=103.5718, P12_ppocr_worker_process=166.8321 | 1 |
| cavebots | Delayed `b0cdbaed372842ce86a14e9a1e9641c1`: 10.268s vs 10.000s | N/A | N/A | P01=0.2150, P02=0.0063, P03=0.2218, P04=0.0008, P05=0.0000, P06=0.1592, P07=0.0457, P08=2.0000, P08_processing_duration=0.0008, P09=10.2681, P10=4.2554, P11=4.4772, P12=174.5234, P12_agent_process=148.1430, P12_ppocr_worker_process=174.5234 | 1 |
| cavebots | Delayed `072098fe81a54436af2ca88f8f949374`: 10.268s vs 10.000s | N/A | N/A | P01=0.2644, P02=0.0017, P03=0.2665, P04=0.0003, P05=0.0001, P06=0.4445, P07=0.0007, P08=2.0000, P08_processing_duration=0.0011, P09=10.2677, P10=6.0493, P11=6.3158, P12=158.8235, P12_agent_process=104.6173, P12_ppocr_worker_process=158.8235 | 1 |
| cavebots | Delayed `98e8ecca5a4041a39c97ae6987ce10bb`: 10.256s vs 10.000s | N/A | N/A | P01=0.2469, P02=0.0066, P03=0.2539, P04=0.0003, P05=0.0001, P06=0.1488, P07=0.0016, P08=2.0000, P08_processing_duration=0.0008, P09=10.2560, P10=4.9438, P11=5.1977, P12=196.4546, P12_agent_process=157.1596, P12_ppocr_worker_process=196.4546 | 1 |
| cavebots | Delayed `a1bab0d367314741bbd9b0ebf683cfee`: 10.250s vs 10.000s | N/A | N/A | P01=0.2041, P02=0.0088, P03=0.2135, P04=0.0010, P05=0.0001, P06=0.1153, P07=0.0359, P08=2.0000, P08_processing_duration=0.0031, P09=10.2499, P10=4.5351, P11=4.7486, P12=160.7416, P12_agent_process=103.0313, P12_ppocr_worker_process=160.7416 | 1 |
| cavebots | Delayed `9ebabe70db89429e968b4f85d9504f6e`: 10.249s vs 10.000s | N/A | N/A | P01=0.2175, P02=0.0027, P03=0.2205, P04=0.0015, P05=0.0000, P06=0.1229, P07=0.0274, P08=1.0000, P08_processing_duration=0.0009, P09=10.2486, P10=4.8727, P11=5.0931, P12=177.2513, P12_agent_process=160.5891, P12_ppocr_worker_process=177.2513 | 1 |
| cavebots | Delayed `b849ae9578794d2cb776e7ba3845f7f3`: 10.247s vs 10.000s | N/A | N/A | P01=0.2400, P02=0.0048, P03=0.2459, P04=0.0023, P05=0.0001, P06=0.0909, P07=0.0006, P08=3.0000, P08_processing_duration=0.0003, P09=10.2470, P10=5.0556, P11=5.3016, P12=140.9895, P12_agent_process=100.8798, P12_ppocr_worker_process=140.9895 | 1 |
| cavebots | Delayed `4df2b702620343adaf12426fa2519c00`: 10.244s vs 10.000s | N/A | N/A | P01=0.2276, P02=0.0035, P03=0.2425, P04=0.0002, P05=0.0001, P06=0.1240, P07=0.0005, P08=3.0000, P08_processing_duration=0.0016, P09=10.2439, P10=5.9112, P11=6.1537, P12=178.7053, P12_agent_process=142.4580, P12_ppocr_worker_process=178.7053 | 1 |
| cavebots | Delayed `ef5454bad4cc44f38ca7300d15b65976`: 10.238s vs 10.000s | N/A | N/A | P01=0.2295, P02=0.0070, P03=0.2368, P04=0.0012, P05=0.0000, P06=0.1244, P07=0.0008, P08=2.0000, P08_processing_duration=0.0004, P09=10.2382, P10=4.8992, P11=5.1360, P12=154.2437, P12_agent_process=143.7285, P12_ppocr_worker_process=154.2437 | 1 |
| cavebots | Delayed `42c20692afaa4bf78af04f9a79106111`: 10.231s vs 10.000s | N/A | N/A | P01=0.2236, P02=0.0051, P03=0.2293, P04=0.0003, P05=0.0000, P06=0.1229, P07=0.0015, P08=2.0000, P08_processing_duration=0.0011, P09=10.2312, P10=5.5098, P11=5.7391, P12=187.1018, P12_agent_process=100.6474, P12_ppocr_worker_process=187.1018 | 1 |
| cavebots | Delayed `56b2437f165047259dcc088cbcf3ff5c`: 10.213s vs 10.000s | N/A | N/A | P01=0.2006, P02=0.0091, P03=0.2107, P04=0.0003, P05=0.0000, P06=0.1060, P07=0.0014, P08=2.0000, P08_processing_duration=0.0004, P09=10.2127, P10=4.9175, P11=5.1282, P12=201.1535, P12_agent_process=101.0563, P12_ppocr_worker_process=201.1535 | 1 |
| cavebots | Delayed `9b5b5f59bc664f3f837752fa9f16d0d9`: 10.212s vs 10.000s | N/A | N/A | P01=0.2014, P02=0.0056, P03=0.2074, P04=0.0003, P05=0.0000, P06=0.5373, P07=0.0010, P08=1.0000, P08_processing_duration=0.0014, P09=10.2121, P10=5.0731, P11=5.2805, P12=166.9298, P12_agent_process=103.4065, P12_ppocr_worker_process=166.9298 | 1 |
| cavebots | Delayed `02c4d0b146fd43b5b0816795d187b65c`: 10.111s vs 10.000s | N/A | N/A | P01=0.1451, P02=0.0017, P03=0.1470, P04=0.0002, P05=0.0001, P06=0.5065, P07=0.0006, P08=2.0000, P08_processing_duration=0.0007, P09=10.1113, P10=6.8015, P11=6.9485, P12=159.0196, P12_agent_process=122.8696, P12_ppocr_worker_process=159.0196 | 1 |
| cavebots | Delayed `26c62b18c40c4bbcb5beb5b09f114cde`: 11.193s vs 10.000s | N/A | N/A | P01=0.2228, P02=0.0040, P03=0.2271, P04=0.0004, P05=0.0001, P06=0.5288, P07=0.9654, P08=2.0000, P08_processing_duration=0.0006, P09=11.1932, P10=4.7073, P11=4.9345, P12=134.4818, P12_agent_process=103.9816, P12_ppocr_worker_process=134.4818 | 1 |
| cavebots | Delayed `c774ea263bc448daaae834e1c385d538`: 10.844s vs 10.000s | N/A | N/A | P01=0.1968, P02=0.0110, P03=0.2082, P04=0.0016, P05=0.0001, P06=0.9378, P07=0.6356, P08=1.0000, P08_processing_duration=0.0001, P09=10.8443, P10=6.1373, P11=6.3455, P12=158.5119, P12_agent_process=104.9617, P12_ppocr_worker_process=158.5119 | 1 |
| cavebots | Delayed `e0e1c1268479493a9b12c8cb1f458abc`: 10.745s vs 10.000s | N/A | N/A | P01=0.1922, P02=0.0033, P03=0.1958, P04=0.0013, P05=0.0000, P06=0.6217, P07=0.5470, P08=3.0000, P08_processing_duration=0.0006, P09=10.7452, P10=4.5549, P11=4.7508, P12=175.6143, P12_agent_process=173.2712, P12_ppocr_worker_process=175.6143 | 1 |
| cavebots | Delayed `431d1d5162c844f9b1084ff1b8089d88`: 10.693s vs 10.000s | N/A | N/A | P01=0.2036, P02=0.0038, P03=0.2078, P04=0.0003, P05=0.0001, P06=0.5192, P07=0.4851, P08=3.0000, P08_processing_duration=0.0004, P09=10.6935, P10=10.9661, P11=11.1739, P12=154.3899, P12_agent_process=102.7816, P12_ppocr_worker_process=154.3899 | 1 |
| cavebots | Delayed `17c86d7255334e879553683957694ae2`: 10.679s vs 10.000s | N/A | N/A | P01=0.1950, P02=0.0074, P03=0.2030, P04=0.0016, P05=0.0001, P06=0.5228, P07=0.4750, P08=1.0000, P08_processing_duration=0.0010, P09=10.6786, P10=5.3476, P11=5.5506, P12=181.2125, P12_agent_process=102.9822, P12_ppocr_worker_process=181.2125 | 1 |
| cavebots | Delayed `1319a615f95c42aa946d61b3c4b97a4c`: 10.660s vs 10.000s | N/A | N/A | P01=0.1944, P02=0.0061, P03=0.6579, P04=0.0014, P05=0.0000, P06=0.4715, P07=0.0008, P08=3.0000, P08_processing_duration=0.0005, P09=10.6598, P10=5.9129, P11=6.5707, P12=184.3153, P12_agent_process=174.7386, P12_ppocr_worker_process=184.3153 | 1 |
| cavebots | Delayed `67c3885f6a8547388e49198fcbe85cc9`: 10.649s vs 10.000s | N/A | N/A | P01=0.2228, P02=0.0045, P03=0.2278, P04=0.0003, P05=0.0000, P06=0.4989, P07=0.4208, P08=2.0000, P08_processing_duration=0.0004, P09=10.6495, P10=5.4399, P11=5.6676, P12=162.5350, P12_agent_process=117.1398, P12_ppocr_worker_process=162.5350 | 1 |
| cavebots | Delayed `1c5f622c4db44a6dbcc728f2606d7a0d`: 10.633s vs 10.000s | N/A | N/A | P01=0.1929, P02=0.0029, P03=0.1966, P04=0.0015, P05=0.0000, P06=0.6787, P07=0.4358, P08=3.0000, P08_processing_duration=0.0004, P09=10.6328, P10=4.0275, P11=4.2240, P12=157.2432, P12_agent_process=167.8374, P12_ppocr_worker_process=157.2432 | 1 |
| cavebots | Delayed `6901e0fe53074dbeac063f434aa3449b`: 10.630s vs 10.000s | N/A | N/A | P01=0.2055, P02=0.0031, P03=0.2089, P04=0.0002, P05=0.0000, P06=0.6517, P07=0.4205, P08=1.0000, P08_processing_duration=0.0004, P09=10.6301, P10=3.5503, P11=3.7591, P12=158.6228, P12_agent_process=104.4922, P12_ppocr_worker_process=158.6228 | 1 |
| cavebots | Delayed `7ee7993883d14d10a7294a33ce7cae77`: 10.565s vs 10.000s | N/A | N/A | P01=0.2059, P02=0.0088, P03=0.5638, P04=0.0004, P05=0.0000, P06=0.4869, P07=0.0007, P08=3.0000, P08_processing_duration=0.0003, P09=10.5648, P10=6.0384, P11=6.6022, P12=156.0866, P12_agent_process=128.9886, P12_ppocr_worker_process=156.0866 | 1 |
| cavebots | Delayed `a8cd14ad0a1f41968eec4f7a3004fd8e`: 10.533s vs 10.000s | N/A | N/A | P01=0.2269, P02=0.0054, P03=0.5306, P04=0.0037, P05=0.0001, P06=0.1523, P07=0.0015, P08=2.0000, P08_processing_duration=0.0012, P09=10.5326, P10=4.4315, P11=4.9620, P12=168.8280, P12_agent_process=100.2040, P12_ppocr_worker_process=168.8280 | 1 |
| cavebots | Delayed `52a24b5497b34a8c93ab03be36346de1`: 10.529s vs 10.000s | N/A | N/A | P01=0.2336, P02=0.0066, P03=0.5259, P04=0.0005, P05=0.0000, P06=0.3708, P07=0.0020, P08=1.0000, P08_processing_duration=0.0014, P09=10.5286, P10=5.2297, P11=5.7557, P12=175.4934, P12_agent_process=100.6543, P12_ppocr_worker_process=175.4934 | 1 |
| cavebots | Delayed `dac241d9bb4e4b30b0a11807a32d748f`: 10.436s vs 10.000s | N/A | N/A | P01=0.1960, P02=0.0048, P03=0.2015, P04=0.0004, P05=0.0000, P06=0.5106, P07=0.2341, P08=2.0000, P08_processing_duration=0.0015, P09=10.4365, P10=3.4184, P11=3.6199, P12=161.8560, P12_agent_process=103.0299, P12_ppocr_worker_process=161.8560 | 1 |
| cavebots | Delayed `1a37250b024644c6966a56f25d9a053d`: 10.413s vs 10.000s | N/A | N/A | P01=0.2255, P02=0.0046, P03=0.2304, P04=0.0003, P06=0.5859, P07=0.1818, P08=1.0000, P08_processing_duration=0.0008, P09=10.4128, P12=148.4068, P12_agent_process=102.5862, P12_ppocr_worker_process=148.4068 | 1 |
| cavebots | Delayed `8e9ffed4bb474f359c8be71fa282f034`: 10.399s vs 10.000s | N/A | N/A | P01=0.2232, P02=0.0023, P03=0.2258, P04=0.0003, P05=0.0000, P06=0.6640, P07=0.1720, P08=1.0000, P08_processing_duration=0.0010, P09=10.3988, P10=3.9574, P11=4.1832, P12=150.4798, P12_agent_process=118.3164, P12_ppocr_worker_process=150.4798 | 1 |
| cavebots | Delayed `d73c861d711c4d3b8d20772fbfaeb3ea`: 10.384s vs 10.000s | N/A | N/A | P01=0.2091, P02=0.0079, P03=0.2174, P04=0.0004, P05=0.0001, P06=0.4842, P07=0.1661, P08=1.0000, P08_processing_duration=0.0010, P09=10.3842, P10=6.3768, P11=6.5942, P12=158.7108, P12_agent_process=103.9878, P12_ppocr_worker_process=158.7108 | 1 |
| cavebots | Delayed `a1cf01c5da224bee9e46ac01f0b03669`: 10.358s vs 10.000s | N/A | N/A | P01=0.2214, P02=0.0061, P03=0.2281, P04=0.0013, P05=0.0001, P06=0.4796, P07=0.1295, P08=3.0000, P08_processing_duration=0.0009, P09=10.3584, P10=5.2977, P11=5.5258, P12=160.9547, P12_agent_process=173.9769, P12_ppocr_worker_process=160.9547 | 1 |
| cavebots | Delayed `85c6cc8d36844079930988bb3244c263`: 10.356s vs 10.000s | N/A | N/A | P01=0.2218, P02=0.0067, P03=0.2293, P04=0.0005, P05=0.0000, P06=0.4835, P07=0.1258, P08=2.0000, P08_processing_duration=0.0006, P09=10.3557, P10=5.9413, P11=6.1706, P12=178.7956, P12_agent_process=173.9489, P12_ppocr_worker_process=178.7956 | 1 |
| cavebots | Delayed `9649f889df4d472ea2785ed9a483ee95`: 10.349s vs 10.000s | N/A | N/A | P01=0.2392, P02=0.0046, P03=0.2445, P04=0.0004, P05=0.0000, P06=0.3851, P07=0.1040, P08=2.0000, P08_processing_duration=0.0006, P09=10.3492, P10=5.4422, P11=5.6867, P12=163.6547, P12_agent_process=124.7899, P12_ppocr_worker_process=163.6547 | 1 |
| cavebots | Delayed `4b810f87253d432aba16644a21b99ff4`: 10.340s vs 10.000s | N/A | N/A | P01=0.2068, P02=0.0023, P03=0.2097, P04=0.0003, P05=0.0001, P06=0.5768, P07=0.1288, P08=2.0000, P08_processing_duration=0.0013, P09=10.3400, P10=5.4550, P11=5.6647, P12=175.6527, P12_agent_process=102.8083, P12_ppocr_worker_process=175.6527 | 1 |
| cavebots | Delayed `38296a9e43e44b89bdb4cb40882a5925`: 10.284s vs 10.000s | N/A | N/A | P01=0.2301, P02=0.0038, P03=0.2344, P04=0.0002, P05=0.0001, P06=0.6372, P07=0.0492, P08=3.0000, P08_processing_duration=0.0008, P09=10.2841, P10=5.6812, P11=5.9157, P12=159.8030, P12_agent_process=166.5535, P12_ppocr_worker_process=159.8030 | 1 |
| cavebots | Delayed `60daaa57ff194ab18c836beeacc84fff`: 10.265s vs 10.000s | N/A | N/A | P01=0.2424, P02=0.0043, P03=0.2473, P04=0.0015, P05=0.0001, P06=0.2078, P07=0.0168, P08=2.0000, P08_processing_duration=0.0009, P09=10.2646, P10=5.5570, P11=5.8043, P12=142.9451, P12_agent_process=119.1024, P12_ppocr_worker_process=142.9451 | 1 |
| cavebots | Delayed `22dcbb3e505b46b286d7429139d53b6f`: 10.238s vs 10.000s | N/A | N/A | P01=0.2306, P02=0.0050, P03=0.2362, P04=0.0007, P05=0.0001, P06=0.4773, P07=0.0009, P08=3.0000, P08_processing_duration=0.0011, P09=10.2375, P10=5.0722, P11=5.3084, P12=172.3238, P12_agent_process=109.0977, P12_ppocr_worker_process=172.3238 | 1 |
| cavebots | Delayed `aed5523e2f4042c89e5c43d0cd9d241e`: 10.236s vs 10.000s | N/A | N/A | P01=0.2287, P02=0.0053, P03=0.2343, P04=0.0012, P05=0.0001, P06=0.4720, P07=0.0015, P08=2.0000, P08_processing_duration=0.0004, P09=10.2363, P10=7.7848, P11=8.0192, P12=162.0467, P12_agent_process=179.0547, P12_ppocr_worker_process=162.0467 | 1 |
| cavebots | Delayed `53afc51c7239454e8187d3bdb00996ce`: 10.226s vs 10.000s | N/A | N/A | P01=0.2203, P02=0.0037, P03=0.2243, P04=0.0019, P05=0.0000, P06=0.5209, P07=0.0009, P08=1.0000, P08_processing_duration=0.0005, P09=10.2262, P10=5.9611, P11=6.1854, P12=187.9603, P12_agent_process=122.1730, P12_ppocr_worker_process=187.9603 | 1 |
| cavebots | Delayed `a2657d815bd345da9db3c745f8830fe2`: 10.226s vs 10.000s | N/A | N/A | P01=0.2214, P02=0.0030, P03=0.2249, P04=0.0012, P05=0.0000, P06=0.1295, P07=0.0004, P08=2.0000, P08_processing_duration=0.0004, P09=10.2261, P10=5.9278, P11=6.1527, P12=159.8630, P12_agent_process=167.9464, P12_ppocr_worker_process=159.8630 | 1 |
| cavebots | Delayed `29e0e978efaa40bebabc804e39c57eff`: 10.212s vs 10.000s | N/A | N/A | P01=0.2070, P02=0.0035, P03=0.2107, P04=0.0015, P05=0.0000, P06=0.2102, P07=0.0003, P08=3.0000, P08_processing_duration=0.0004, P09=10.2122, P10=5.6686, P11=5.8793, P12=175.0600, P12_agent_process=188.6079, P12_ppocr_worker_process=175.0600 | 1 |
| cavebots | Delayed `2f924ec8ccb84aad990c269635e19f5a`: 10.206s vs 10.000s | N/A | N/A | P01=0.1962, P02=0.0079, P03=0.2045, P04=0.0005, P05=0.0000, P06=0.1076, P07=0.0009, P08=2.0000, P08_processing_duration=0.0004, P09=10.2058, P10=6.0374, P11=6.2419, P12=158.0304, P12_agent_process=163.0121, P12_ppocr_worker_process=158.0304 | 1 |
| cavebots | Delayed `84ada025772f4526b667b51ec45da75b`: 10.141s vs 10.000s | N/A | N/A | P01=0.1422, P02=0.0029, P03=0.1458, P04=0.0002, P05=0.0000, P06=0.5396, P07=0.0312, P08=0.0000, P08_processing_duration=0.0003, P09=10.1408, P10=6.8904, P11=7.0362, P12=174.6979, P12_agent_process=116.6204, P12_ppocr_worker_process=174.6979 | 1 |
| cavebots | Delayed `ee342fea9fc64089b9f497786da510a4`: 10.859s vs 10.000s | N/A | N/A | P01=0.2309, P02=0.0035, P03=0.2348, P04=0.0003, P05=0.0001, P06=0.6337, P07=0.6239, P08=2.0000, P08_processing_duration=0.0008, P09=10.8593, P10=4.6645, P11=4.8993, P12=175.0117, P12_agent_process=116.5727, P12_ppocr_worker_process=175.0117 | 1 |
| cavebots | Delayed `f330516e8f4e46808050db70f8938b13`: 10.841s vs 10.000s | N/A | N/A | P01=0.2281, P02=0.0034, P03=0.8398, P04=0.0003, P05=0.0001, P06=0.4760, P07=0.0006, P08=2.0000, P08_processing_duration=0.0004, P09=10.8409, P10=4.2822, P11=5.1220, P12=169.0718, P12_agent_process=103.2465, P12_ppocr_worker_process=169.0718 | 1 |
| cavebots | Delayed `66a2ff8e88534733ab5dd0e19c75948f`: 10.818s vs 10.000s | N/A | N/A | P01=0.2299, P02=0.0066, P03=0.2369, P04=0.0003, P05=0.0001, P06=0.6338, P07=0.5806, P08=2.0000, P08_processing_duration=0.0004, P09=10.8182, P10=5.4239, P11=5.6608, P12=162.7323, P12_agent_process=153.3226, P12_ppocr_worker_process=162.7323 | 1 |
| cavebots | Delayed `f8b9484ad0854d7daa983d1ca22dcdb4`: 10.777s vs 10.000s | N/A | N/A | P01=0.2070, P02=0.0027, P03=0.2103, P04=0.0003, P05=0.0001, P06=0.5799, P07=0.5664, P08=3.0000, P08_processing_duration=0.0005, P09=10.7773, P10=3.9504, P11=4.1607, P12=168.8668, P12_agent_process=114.4858, P12_ppocr_worker_process=168.8668 | 1 |
| cavebots | Delayed `9e599cb90be244ceb75001d9c5361cc1`: 10.753s vs 10.000s | N/A | N/A | P01=0.2224, P02=0.0036, P03=0.2263, P04=0.0004, P05=0.0000, P06=0.5680, P07=0.5252, P08=1.0000, P08_processing_duration=0.0006, P09=10.7531, P10=5.4522, P11=5.6785, P12=150.3332, P12_agent_process=173.8043, P12_ppocr_worker_process=150.3332 | 1 |
| cavebots | Delayed `e469ab6cf1f7486ea1ad69b6c16024d8`: 10.747s vs 10.000s | N/A | N/A | P01=0.2195, P02=0.0070, P03=0.2270, P04=0.0004, P05=0.0001, P06=0.6279, P07=0.5195, P08=2.0000, P08_processing_duration=0.0004, P09=10.7471, P10=5.6016, P11=5.8286, P12=172.2036, P12_agent_process=104.3246, P12_ppocr_worker_process=172.2036 | 1 |
| cavebots | Delayed `b3afe058c1f34620b001aaac5b7497eb`: 10.695s vs 10.000s | N/A | N/A | P01=0.2616, P02=0.0075, P03=0.6933, P04=0.0006, P05=0.0001, P06=0.1503, P07=0.0006, P08=2.0000, P08_processing_duration=0.0009, P09=10.6949, P10=3.0346, P11=3.7279, P12=189.3110, P12_agent_process=112.6890, P12_ppocr_worker_process=189.3110 | 1 |
| cavebots | Delayed `1e50fbfb6ff944acb5ba292150946046`: 10.690s vs 10.000s | N/A | N/A | P01=0.2314, P02=0.0043, P03=0.6879, P04=0.0003, P05=0.0000, P06=0.4836, P07=0.0012, P08=2.0000, P08_processing_duration=0.0007, P09=10.6895, P10=4.0277, P11=4.7156, P12=160.4776, P12_agent_process=103.3949, P12_ppocr_worker_process=160.4776 | 1 |
| cavebots | Delayed `67b8580891ec46a88d434c635c6674cc`: 10.662s vs 10.000s | N/A | N/A | P01=0.1973, P02=0.0057, P03=0.6612, P04=0.0003, P05=0.0000, P06=0.5611, P07=0.0003, P08=2.0000, P08_processing_duration=0.0009, P09=10.6624, P10=5.8524, P11=6.5136, P12=167.8591, P12_agent_process=116.7735, P12_ppocr_worker_process=167.8591 | 1 |
| cavebots | Delayed `8b593e1674b34d96bf8e77b5c842bc25`: 10.594s vs 10.000s | N/A | N/A | P01=0.2267, P02=0.0019, P03=0.2294, P04=0.0002, P05=0.0001, P06=0.5889, P07=0.3632, P08=2.0000, P08_processing_duration=0.0007, P09=10.5936, P10=3.9254, P11=4.1548, P12=154.1071, P12_agent_process=114.3223, P12_ppocr_worker_process=154.1071 | 1 |
| cavebots | Delayed `93d036058d4248a29bc960d34cd62ba2`: 10.575s vs 10.000s | N/A | N/A | P01=0.2266, P02=0.0032, P03=0.2300, P04=0.0003, P05=0.0000, P06=0.5795, P07=0.3410, P08=3.0000, P08_processing_duration=0.0007, P09=10.5752, P10=5.0705, P11=5.3005, P12=161.5060, P12_agent_process=103.1037, P12_ppocr_worker_process=161.5060 | 1 |
| cavebots | Delayed `0308b54e40e44e269a9cddc8d01b6b6d`: 10.544s vs 10.000s | N/A | N/A | P01=0.2235, P02=0.0041, P03=0.2283, P04=0.0014, P05=0.0000, P06=0.4236, P07=0.3150, P08=2.0000, P08_processing_duration=0.0003, P09=10.5438, P10=5.7018, P11=5.9301, P12=167.0817, P12_agent_process=110.1530, P12_ppocr_worker_process=167.0817 | 1 |
| cavebots | Delayed `3e0d9ab9e4134b25b13de5f0e0176844`: 10.471s vs 10.000s | N/A | N/A | P01=0.2551, P02=0.0109, P03=0.4003, P04=0.0003, P05=0.0000, P06=0.1365, P07=0.0701, P08=2.0000, P08_processing_duration=0.0007, P09=10.4713, P10=4.8157, P11=5.2160, P12=180.2872, P12_agent_process=100.7466, P12_ppocr_worker_process=180.2872 | 1 |
| cavebots | Delayed `13fac8cd77944462b8657139715fbce1`: 10.471s vs 10.000s | N/A | N/A | P01=0.2407, P02=0.0037, P03=0.2447, P04=0.0003, P05=0.0001, P06=0.6233, P07=0.2226, P08=2.0000, P08_processing_duration=0.0008, P09=10.4709, P10=4.9969, P11=5.2417, P12=209.0026, P12_agent_process=104.7765, P12_ppocr_worker_process=209.0026 | 1 |
| cavebots | Delayed `b4e15777ac524c62987cf7b4dd627289`: 10.451s vs 10.000s | N/A | N/A | P01=0.2589, P02=0.0024, P03=0.2617, P04=0.0003, P05=0.0001, P06=0.2161, P07=0.1887, P08=2.0000, P08_processing_duration=0.0008, P09=10.4511, P10=7.0147, P11=7.2763, P12=173.6809, P12_agent_process=103.2720, P12_ppocr_worker_process=173.6809 | 1 |
| cavebots | Delayed `04bfee3ec68d4c6a96e20b65f5daa94b`: 10.369s vs 10.000s | N/A | N/A | P01=0.2686, P02=0.0064, P03=0.2755, P04=0.0003, P05=0.0001, P06=0.6347, P07=0.0927, P08=3.0000, P08_processing_duration=0.0009, P09=10.3688, P10=4.9985, P11=5.2740, P12=153.5524, P12_agent_process=155.7866, P12_ppocr_worker_process=153.5524 | 1 |
| cavebots | Delayed `fa6272f761234906bb5eb54eed56dbeb`: 10.368s vs 10.000s | N/A | N/A | P01=0.2353, P02=0.0064, P03=0.2421, P04=0.0003, P06=0.6236, P07=0.1255, P08=1.0000, P08_processing_duration=0.0004, P09=10.3681, P10=4.0495, P11=4.2916, P12=168.7248, P12_agent_process=115.8786, P12_ppocr_worker_process=168.7248 | 1 |
| cavebots | Delayed `538119565b8d4094822cc68aa388a9bc`: 10.365s vs 10.000s | N/A | N/A | P01=0.2546, P02=0.0111, P03=0.2662, P04=0.0003, P05=0.0001, P06=0.1369, P07=0.0981, P08=2.0000, P08_processing_duration=0.0004, P09=10.3648, P10=5.8359, P11=6.1021, P12=161.3527, P12_agent_process=110.8114, P12_ppocr_worker_process=161.3527 | 1 |
| cavebots | Delayed `d0d53f7cf6744ee597d7f55cbc4ab2ce`: 10.362s vs 10.000s | N/A | N/A | P01=0.2294, P02=0.0042, P03=0.2339, P04=0.0003, P05=0.0001, P06=0.4392, P07=0.1259, P08=3.0000, P08_processing_duration=0.0008, P09=10.3620, P10=5.5874, P11=5.8213, P12=169.0245, P12_agent_process=103.3537, P12_ppocr_worker_process=169.0245 | 1 |
| cavebots | Delayed `1c80deeb62fe4de0984d1c414b977eb0`: 10.344s vs 10.000s | N/A | N/A | P01=0.1946, P02=0.0032, P03=0.1990, P04=0.0013, P05=0.0001, P06=0.6213, P07=0.1439, P08=1.0000, P08_processing_duration=0.0018, P09=10.3441, P10=4.9235, P11=5.1225, P12=173.5037, P12_agent_process=120.9509, P12_ppocr_worker_process=173.5037 | 1 |
| cavebots | Delayed `bb37702fd8754ed7b75fd1dc9c6b9e8c`: 10.338s vs 10.000s | N/A | N/A | P01=0.2271, P02=0.0049, P03=0.2324, P04=0.0003, P05=0.0000, P06=0.1299, P07=0.1045, P08=2.0000, P08_processing_duration=0.0008, P09=10.3380, P10=5.1039, P11=5.3363, P12=176.6154, P12_agent_process=101.0057, P12_ppocr_worker_process=176.6154 | 1 |
| cavebots | Delayed `35d0537c34e54680b78400bc912e838d`: 10.311s vs 10.000s | N/A | N/A | P01=0.2376, P02=0.0026, P03=0.2407, P04=0.0002, P05=0.0001, P06=0.1782, P07=0.0695, P08=3.0000, P08_processing_duration=0.0007, P09=10.3109, P10=3.8774, P11=4.1180, P12=148.5728, P12_agent_process=100.7288, P12_ppocr_worker_process=148.5728 | 1 |
| cavebots | Delayed `5d10036b1f904471a9b33a1a1d25dc3e`: 10.269s vs 10.000s | N/A | N/A | P01=0.2286, P02=0.0048, P03=0.2669, P04=0.0003, P05=0.0002, P06=0.6255, P07=0.0014, P08=1.0000, P08_processing_duration=0.0004, P09=10.2688, P10=4.0379, P11=4.3048, P12=182.0400, P12_agent_process=103.4353, P12_ppocr_worker_process=182.0400 | 1 |
| cavebots | Delayed `301028a069664cfe844cc14a3ed09d5e`: 10.260s vs 10.000s | N/A | N/A | P01=0.1862, P02=0.0022, P03=0.1891, P04=0.0018, P05=0.0000, P06=0.6318, P07=0.0705, P08=3.0000, P08_processing_duration=0.0004, P09=10.2604, P10=4.9439, P11=5.1330, P12=141.5212, P12_agent_process=119.8332, P12_ppocr_worker_process=141.5212 | 1 |
| cavebots | Delayed `77508f29dc224292896e93457a767b41`: 10.248s vs 10.000s | N/A | N/A | P01=0.2419, P02=0.0043, P03=0.2467, P04=0.0002, P05=0.0000, P06=0.5787, P07=0.0013, P08=3.0000, P08_processing_duration=0.0007, P09=10.2484, P10=3.6675, P11=3.9142, P12=189.6184, P12_agent_process=102.5756, P12_ppocr_worker_process=189.6184 | 1 |
| cavebots | Delayed `fa45ecdf602945e2afe99420cf5d7da5`: 10.234s vs 10.000s | N/A | N/A | P01=0.2093, P02=0.0020, P03=0.2329, P04=0.0003, P05=0.0001, P06=0.1465, P07=0.0010, P08=3.0000, P08_processing_duration=0.0009, P09=10.2344, P10=3.8290, P11=4.0619, P12=146.8425, P12_agent_process=147.7739, P12_ppocr_worker_process=146.8425 | 1 |
| cavebots | Delayed `484fbcb357b044ae9ac72666863dea49`: 10.222s vs 10.000s | N/A | N/A | P01=0.2168, P02=0.0026, P03=0.2196, P04=0.0012, P05=0.0000, P06=0.1094, P07=0.0010, P08=2.0000, P08_processing_duration=0.0005, P09=10.2222, P10=3.9940, P11=4.2136, P12=160.6257, P12_agent_process=101.2620, P12_ppocr_worker_process=160.6257 | 1 |
| cavebots | Delayed `f22f87499c094f688765b42e8fd140b3`: 10.150s vs 10.000s | N/A | N/A | P01=0.1728, P02=0.0017, P03=0.1750, P04=0.0012, P05=0.0001, P06=0.6230, P07=0.0100, P08=2.0000, P08_processing_duration=0.0004, P09=10.1502, P10=5.3391, P11=5.5141, P12=159.4771, P12_agent_process=118.2275, P12_ppocr_worker_process=159.4771 | 1 |

## Gameplay failure feedback by game

These counts cover OCR failure-message evidence recorded for strategic classification. Zero recorded or classified regions does not establish that the runtime controller ignored every OCR message or OCR capability.

| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |
|---|---:|---:|---:|---:|
| cavebots | 12742 | 0 | 12742 | 0 |
