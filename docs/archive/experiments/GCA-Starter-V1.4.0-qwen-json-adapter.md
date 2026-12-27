# GCA Starter V1.4.0: Qwen JSON adapter

## Change

GCA Starter now uses Qwen3.5-0.8B exclusively through the existing OpenAI-compatible
inference endpoint. `agents/_gcastarter/qwen_adapter.py` builds the Starter prompt,
requests vLLM JSON-schema constrained output with thinking disabled, validates
returned controls, and converts valid non-empty actions into six identical 33 ms
native execution steps. The runner no longer exposes model/backend selection.

The system prompt preserves the requested objective, public game rules and controls.
The request includes up to five confirmed screenshot/action pairs. History actions
are serialized in the Qwen JSON schema. CPU exploration, asynchronous proposals,
arbitration, Agent57, visible-score extraction, reasoning-memory handling, debug
capture and unzipped ABTI debug publishing remain enabled as before.

GameScaling and Codex implementations remain available to their other agents; their
backend implementations and selection branches were removed from GCA Starter.

## Validation

Focused tests cover schema/control validation, the exact prompt, thinking disablement,
JSON-schema request options, six identical 33 ms steps, runner default model and
version registration. Starter, debug, adaptive-strategy and capability-health tests
are run for this change. No live inference or gameplay benchmark was run; V1.4.0
score impact is unvalidated.

## Profile

- Benchmark identifier: `V1.4.0-GCA-Starter`
- Default model: `Qwen/Qwen3.5-0.8B`
- Endpoint: existing OpenAI-compatible `GAMESCALING_API_URL` / `MODEL_API_URL`
- Output: strict JSON action schema, model thinking disabled
- Action cadence: six 33 ms steps per action
- Historical context: five confirmed screenshot/action pairs
