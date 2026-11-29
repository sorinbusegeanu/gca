# Dataset pipeline architecture

## Ownership

`tools/dataset/pipeline.py` owns the GCA campaign record, deterministic IDs, category
mapping, qualification gates, validation, split assignment and reports. It launches
Game2Player from the configured local checkout as an isolated subprocess so its
`tools` package cannot shadow GCA's. Scout/Builder state, logs, thread IDs and usage
records stay in GCA's `.cache/environment-factory/`. Game2Player output is written
into GCA's existing `games/benchmark/` and `catalog/` layout; there is no second
browser server or action abstraction.

## Stages and data flow

1. **Discover:** Scout returns game pages. The pipeline deduplicates by source URL
   and saves unverified records. The Open Source tag is a search signal, not evidence
   of source rights.
2. **Qualify:** Scout inspects browser execution, controls, objective, engine,
   mechanics and rights. A candidate needs an explicit recognized license and a
   category mapping; every failed candidate records a reason.
3. **Acquire and prepare:** Builder runs source inspection, environment construction,
   task/evaluator design and its repair gate. It must retain original attribution and
   generate a local offline build plus evaluator API.
4. **Validate:** GCA starts the registered game with `GameLauncher`, opens it with
   headless `BrowserGameManager`, blocks external network access, captures before and
   after screenshots, checks evaluator state, times and executes a permitted probe
   action, checks evaluator output, then reloads to verify reset.
5. **Register/report:** Only validated records enter the dataset manifest. Split
   assignment hashes author groups (or source domains) with the fixed seed, so related
   games stay together. Reports include rejection reasons, category/engine counts,
   processing times and storage.
6. **Baselines:** `validate --no-action-s 600` runs the configured real-time no-action
   episode. `reference` calls the existing V0 benchmark path with the same screenshot-
   only agent configuration, applies the configured 200 ms minimum interval between
   action plans, and stores model usage, wall-clock latency and policy scores. Browser-
   dataset runs use real-time inference, so gameplay continues while the model reasons;
   legacy V0 runs keep their paused-inference default. Scores are normalized only when
   the policy reference exceeds the no-action score.

## Agent/evaluator separation

Builder-generated task instructions and screenshots are player-facing. Game API
state, evaluator JSON, normalization metadata, source files and task thresholds stay
on the evaluator side. Gameplay uses the existing visual-only `HarnessObservation`.

## Reproducibility and limits

Campaign IDs, candidate IDs, seeds, upstream revision, config, logs, per-game
validation JSON and game/task files are persisted. Builder acquisition defaults to
the configured ten workers, with a per-game process lock preventing two attempts
from writing one artifact directory. Retries use a fresh Builder thread when their
brief changes. The checked-in profile pins GPT-6-Luna and low reasoning effort.
Builder uses Game2Player's full-access mode because this host rejects the sandbox's
loopback namespace setup; game validation still runs in headless Chromium with
external network requests blocked. Short smoke validation demonstrates lifecycle
mechanics; separate 600-second no-action and policy runs establish full-duration
baselines. Candidate updates use a file lock and merge by stable ID; `reconcile`
reconstructs missing ledger rows from Scout's persistent reports after a stale process snapshot. Local Chromium runs in
real time and can have host scheduling jitter; it is not the official competition's
lockstep host. The GCA Reference Design v0.2 file was not available in either checked
out repository when this work began.

If a Builder parent reaches its wall-clock cap after producing artifacts,
`prepare --recover-builder-artifacts` requires a local entry point, evaluator API,
game/task catalog, explicit source license evidence, license/credit files and valid
catalog metadata before promoting it to `prepared`. The override is recorded and
the same GCA runtime validation remains mandatory.

Registration also honors qualification-level dataset eligibility. A successful
local build and gameplay test cannot override an unresolved asset-license or
short-task blocker; those candidates remain recorded with an exclusion reason and
are omitted from versioned split manifests.
