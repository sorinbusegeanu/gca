# GCA Starter V4.0.4: prioritized guidance and validated tracking

## Scope

V4.0.4 corrects strategic guidance priority, player localization, persistent
target selection and movement-effect learning within the existing V4 CPU and V8
response architecture.

## Changes

- V8 guidance rows require a numeric priority from 0 to 1. The prompt asks for
  priorities based on the objective, current resources and gameplay progress.
- CPU target scoring multiplies priority, gain, confidence and learned
  effectiveness. Priority also scales the guidance confidence used by UCB
  arbitration, so normalization does not cancel the priority bonus. Accepted
  strategy updates refresh visible target priorities immediately.
- LLM visual descriptors remain the primary player locator. Confirmed movement
  disambiguates descriptor matches, checks tracked displacement and lowers
  confidence on inconsistent observations. An all-colour, all-size motion pass
  is used when descriptor localization fails; unreliable tracks are reacquired.
- The CPU retains a selected visual target across observations while it remains
  visible. It changes targets when that target is reached, disappears or is lost,
  or when an available target has higher strategic priority. Position is refreshed
  from each current observation.
- Learned movement effects update only after confirmed actions, reliable player
  localization and displacement aligned with the expected direction. Inconsistent
  measurements leave prior effects intact.
- Capability-health evidence recognizes a reached target as successful guided
  execution.

## Acceptance coverage

Regressions cover priority validation and prompt wording, immediate priority
scoring, priority-based target replacement, target identity through changing
distances, descriptor-primary localization, action-correlated disambiguation,
confidence reduction and reacquisition, rejection of inconsistent movement
measurements, preservation and update of validated movement effects, zero-priority
attack/interact suppression, immediate accepted-priority publication, and V4
capability-health evidence.

## Validation

- Focused V4, capability-health, version-registry and benchmark-default tests:
  114 passed.
- Complete test suite: 2,469 passed, 13 skipped.
- No gameplay benchmark was run. V4.0.4 gameplay performance remains unvalidated.
