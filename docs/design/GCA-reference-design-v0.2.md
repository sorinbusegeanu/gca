# GCA Reference Design v0.2

## Status and source

No separately authored “GCA Reference Design v0.2” was present in this repository or
the adjacent `Game2Player` checkout when V1.1 was reviewed. This document records the
project reference design derived from the V1.1 initiative and the existing GCA / GGA
contracts. It is a traceable working reference, not a claim that an unavailable
external document was reviewed. Replace or reconcile it if the owner supplies the
authoritative source.

The implementation base is the locally maintained Game2Player implementation. The
adjacent upstream checkout at `../Game2Player` supplies the comparison for `AgentHarness`,
`HarnessObservation`, `Decision`, `ActionPlan`, `BrowserGameManager`, and
`ActionExecutor`; GCA adds the GGA real-time adapter, public-observation boundary,
evaluation artifacts and timing.

## Objective

Build a model-independent generalist gaming agent that learns an unfamiliar game from
its public objective and rendered observations, then acts under a real-time budget.
Cloud GPT/Codex and local VLMs are interchangeable development backends. Competition
execution must support offline inference. Evaluator-only game state is kept outside
agent observations and used only for scoring and diagnosis.

## Nine functional building blocks

| Function | Responsibility | GCA starting point |
|---|---|---|
| F1 Objective understanding | Parse task/game brief, constraints and success condition | Catalog game/task definitions, `PublicTaskInstructions`, VLM prompt |
| F2 Visual perception | Extract entities, UI, motion and events from pixels | Screenshot `HarnessObservation`; no reusable visual parser yet |
| F3 World modelling | Maintain an agent-side state/history with uncertainty | Bounded `VLMHistory`, recent frames, optional `GameKnowledge` |
| F4 Mechanics discovery | Test controls and infer effects/physics from outcomes | `ActionOutcome`, VLM notes/history; no systematic hypothesis runner |
| F5 Strategic planning | Select goals and action proposals at multiple time scales | `VLMHarness.step`; currently one synchronous model reply per decision |
| F6 Controller development | Build and select policies, macros and visual controllers | `ScriptedPolicyHarness`, `ActionPlan`; no runtime-generated controller |
| F7 Real-time execution | Observe, arbitrate, execute and recover under deadlines | Session and GGA loops, `ActionExecutor`, game clock, input release |
| F8 Performance assessment | Track task progress, score, latency and stagnation | Task evaluators, GGA score readers, trajectory and benchmark reports |
| F9 Learning and adaptation | Improve controllers/knowledge across attempts and games | Recorded data and DS-01 acquisition; no online controller learning |

## Execution and data boundaries

The episode orchestrator owns the clock, observation schedule, controller lifecycle and
action arbitration. Controllers and reasoners return proposals. A single
`ActionExecutor` instance owns all keyboard and mouse mutations. Replacing or cancelling
a program first interrupts its controller and releases held inputs. The V0/V1
synchronous `AgentHarness.step(observation)` remains supported through an adapter. A
future CPU controller may run on every observation while a slower reasoner works in the
background; the orchestrator validates a strategic proposal's episode, source
observation and deadline before arbitration.

An agent observation carries public instructions, pixels, both game and host timestamps,
recent frames, prior action outcomes and agent-authored structured knowledge. VLMs may
consume lower-frequency image history; CPU controllers may inspect compact observations
at a higher rate. Evaluator state, reference scores, private runtime paths and labels
remain outside the agent observation path.

## Incremental capability plan

V1.1 establishes compatible observation, controller, model-request and action-authority
contracts. V2 adds a CPU adaptive explorer; V3 adds asynchronous VLM proposals and
arbitration. Subsequent stages add action macros, temporal memory, generated closed-loop
controllers, coaching, reusable perception/world models, mechanics discovery, reward
extraction and cross-game optimization. Local VLM benchmarking and dataset acquisition
remain separate workstreams. Model training is outside this roadmap.
