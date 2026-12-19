# GCA Starter V1.2.12 — Source-gated explorer reward

## Change

`NotebookExplorer.step()` compares consecutive screenshots and uses visual
change, novelty and static-screen detection to update CPU arm statistics. The
Starter called it on every decision before arbitration, so screenshots changed
by GameScaling/Qwen could be credited to the explorer's stale CPU arm.

V1.2.12 supplies an eligibility flag based on the preceding selected action
source and `previous_result`. Positive visual rewards and static-screen
penalties update arm statistics only when that result contains an action with
no reported errors and the preceding source was the CPU explorer, its opener,
or its CPU fallback under repetition. Screenshot comparison, novelty tracking,
arm selection and action generation continue on every decision; only reward
credit is gated. The eligibility state resets at episode activation.

The official runtime returns successful input execution as a native tool result
(`tool="sequence", ok=true`) rather than an `actions` list. Agent57 confirmation
now accepts that success shape while still rejecting skips and failed execution.
The debug importer also matches episode directories whose names append the
human-readable game title, so raw action execution and feedback events are added
to the correct per-game timeline.

## Validation

- Regression reproduces a large visual change following a model action and
  verifies that CPU arm statistics remain unchanged.
- Regression verifies that reward eligibility requires a preceding CPU-source
  action and a clean action result.
- Regression verifies that native sequence success registers an Agent57 action,
  while skip and failed results do not.
- Regression verifies that execution and feedback events import when the debug
  directory includes the display title.
- Existing tests continue to verify CPU visual reward updates and the static
  screen penalty when the CPU explorer owns the preceding action.
- Focused test command: `.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gcastarter_adaptive_strategy.py tests/test_gcastarter_debug.py tests/test_version_registry.py -q`.
- No gameplay benchmark was run. Gameplay score impact remains unvalidated.

## Identity

- Starter version: `V1.2.12`
- Benchmark profile: `V1.2.12-GCA-Starter`
- Prior profile: `V1.2.11-GCA-Starter`
