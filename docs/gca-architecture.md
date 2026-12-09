# GCA architecture

GCA plays unfamiliar browser games from screenshots and public instructions. Its job is to improve gameplay score, not to maximize model calls, action counts, or enabled capabilities.

## 1. Runtime boundary

The official GGA runtime owns the browser, game clock, observations, and input execution. [GGAAgentAdapter](../agents/gga_adapter.py) converts public observations and prior action feedback into harness inputs, then translates the selected plan into an official action or sequence. The agent never receives evaluator-only state. Local score readers and [ABTI](trace-analysis/ABTI.md) assess gameplay independently; evaluator scores are not in-game rewards.

Local development runs GCA alone. The competition submission retains the four existing specialists for their designated games and uses GCA for other games. Scores from the specialist route are not evidence for the generalist. See [project boundaries](../AGENTS.md).

## 2. Decision loop

```mermaid
flowchart LR
    O[Public observation and prior input feedback] --> P[Current visual evidence and validated worker results]
    P --> C[CPU proposal or continuing trial]
    C --> A[Final ownership and action arbitration]
    A --> X[Official runtime executes or declines input]
    X --> O
    O --> R[Measure progress and attribute it to confirmed inputs]
    R --> C
    P -. submit background work .-> W[Tactical VLM and strategic LLM]
    W -. applicable result on a later decision .-> P
```

1. **Observe.** The adapter supplies the screen, frame and episode identity, timing provenance, and available execution feedback. Perception combines screen changes, OCR, semantic tracks and spatial estimates. A provisional track is not necessarily a usable player or target.
2. **Propose.** The [CPU explorer](../harnesses/cpu/adaptive_explorer.py) builds candidates from public controls and eligible semantic or spatial state. It can continue an existing trial rather than pick the highest-scoring candidate on every frame. [Tactical advice](../harnesses/tactical.py) can influence selection or trial interruption; it does not dispatch input itself.
3. **Arbitrate and dispatch.** The [hybrid harness](../harnesses/hybrid.py) resolves ownership. The adapter validates the final plan against the official action interface. A proposal, a selected action, and a confirmed dispatch are different events.
4. **Observe the effect.** Subsequent observations carry game-visible effects and available input feedback. [Reward processing](../harnesses/rewards.py) may build a learning update from that evidence. Inference and perception run in the background; the normal decision path does not wait for fresh answers from every worker.

The strategic worker handles objective initialization, entity and indicator discovery, lifecycle recovery and coaching. Results can update knowledge, bias the CPU policy or propose a direct action, typed macro or declarative behavior plan. Behavior plans are validated against the native behavior contract and executed by the CPU selector; the model cannot register executable code. Requests share a worker, so discovery and recovery can delay coaching. Results can arrive after the scene or objective changes. Check source frame, episode, scene, objective and applicable freshness limits as required by the result type; an invalid result does not acquire control.

## 3. Ownership and fallback

| Path | What it can do | When it stops or yields |
|---|---|---|
| CPU explorer | Ordinary gameplay; propose a new action or continue an eligible trial | A trial can end on completion, rejection, regression, invalidation or interruption. A higher-authority path can suppress dispatch. |
| Tactical VLM | Advise the CPU selector with a fresh, applicable candidate | Abstention, expiry or inapplicability leaves CPU control. Scoring a candidate does not guarantee selection. |
| Strategic guidance | Change the objective, knowledge, or CPU candidate preferences | Stale or inapplicable guidance should not affect the current decision. Guidance alone does not own execution. |
| Strategic action, macro or behavior plan | A direct action or typed macro may own execution; declarative behavior plans enter the existing CPU candidate selector | Direct actions end after dispatch; macros can finish, expire or be interrupted. Native behavior steps are re-evaluated against each current observation. Plans support priority selection and resumable sequences with evidence-based completion/failure and fresh spatial predicates. |
| Lifecycle | Override ordinary play for startup or recovery, including a validated recovery program | Verify return to gameplay using fresh post-dispatch evidence. Actionless ownership must be bounded; a terminal label alone does not prove recovery. |

This table describes authority, not a fixed priority ranking. In the current code, a selected macro clears the ordinary action plan so it cannot execute alongside a CPU action; applicable lifecycle recovery can take over afterward. Startup and verification gates can also defer otherwise valid actions. See [lifecycle](../harnesses/lifecycle.py) and [hybrid arbitration](../harnesses/hybrid.py).

**Trace example:** In the V10.2.39 Blarglike diagnostic, observations `gga-1:blarglike:920` through `:1196` still had action proposals, but lifecycle owned execution and no input was dispatched for 13.8 seconds. The break was between the CPU proposal and dispatch: the final owner suppressed ordinary gameplay. ABTI did not have the exact screenshot needed to independently verify the terminal classification at the onset. See [R-09/R-10 and the investigation](../abti/20261209_0008/improvements.md).

## 4. Progress and learning

The agent's feedback path is:

`public objective → visible indicator → valid measurement → confirmed input/outcome attribution → learning update → changed future decision`

An indicator definition is not a reading. A reading can change for reasons unrelated to the action. A confirmed input is not proof of progress, and an attributed outcome is not proof that the policy improved. Keep visual change and controllability separate from objective progress. When a link is missing, report the missing evidence rather than substituting evaluator truth.

The CPU adapts from trial outcomes and penalties; tactical outcome tracking and strategic reassessment use available evidence on their own timescales. V10.2.59 adds explicit failure-domain corrections and a bounded per-game store at [learning.py](../harnesses/learning.py). Episode-local trials, active lifecycle state, pending rewards and scene identifiers still reset; sufficiently supported entity definitions, confirmed mechanics, contextual action outcomes, productive behavior/strategy records and correction outcomes can persist. Loaded records are marked provisional, enter strategic context as hypotheses, and only receive direct runtime influence after current screenshot/action evidence revalidates them. Evaluator-only scores and state are refused by the store. Offline trace review and development experiments remain separate from online adaptation. In the [V10.2.39 diagnostic](experiments/V10.2.39.md), reusable behaviors reached dispatch, but no valid objective measurements were recorded. That demonstrates execution, not a functioning score-learning loop.

**Simplification to test, not current behavior:** Keep lifecycle as a bounded override and use one selector for ordinary gameplay proposals. Put strategic takeovers behind explicit experiment switches. Before adding new control paths or critique passes, verify one complete chain from behavior selection to visible progress to a changed future decision. Keep additions only if matched gameplay tests justify them.

## 5. Evidence and diagnostics

ABTI's G1–G6 groups locate where the control loop failed. They are not additional engines.

| Group | What to establish |
|---|---|
| **G1 · Objective understanding** (F1) | What objective was in force, and why did it change? |
| **G2 · Game-state understanding** (F2–F3) | Did the agent correctly identify the lifecycle, player, target and relevant spatial state? How fresh was the evidence? |
| **G3 · Behavior selection** (F4–F6) | What did each policy propose, which action won, why, and was it appropriate? |
| **G4 · Action execution** (F7) | What actually reached the game, under whose ownership, and for how long? |
| **G5 · Objective progress** (F8) | What changed on screen, and is there enough evidence to attribute it to the executed behavior? |
| **G6 · Learning and adaptation** (F9) | Did that outcome change a later decision? |

Start with the failed outcome and trace backward. Join the source observation, request, candidate, trial and execution IDs rather than comparing aggregate counters in isolation. Keep **implemented**, **exercised**, and **demonstrated to help score** separate. `--debug` retains targeted visual and functional evidence; missing screenshots or uncertain attribution remain explicit gaps.

The [standard development benchmark](benchmark-results.md) uses four practice games, 300 seconds each, seed 67, one headless run. A short single-game diagnostic is not a standard score comparison. Keep runtime, routing, scoring coverage, model/profile and other protocol conditions explicit when comparing runs.

See [ABTI methodology](trace-analysis/ABTI.md) for evidence collection, the [score-optimization skill](../.agents/skills/gca-score-optimization/SKILL.md) for investigation and validation, and the [roadmap](roadmap.md) for planned work. Historical F1–F9 implementation details and design rationale are preserved in the [previous architecture reference](https://github.com/sorinbusegeanu/gca/blob/0ef993d858b4e0b37843ac0c4559aa1bc38242f7/docs/gca-architecture.md).
