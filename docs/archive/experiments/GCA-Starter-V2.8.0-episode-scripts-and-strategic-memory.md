# GCA Starter V2.8.0 — Episode-local scripts and transferable strategic memory

## Objective

Separate executable behaviours learned for one game from strategic advice that
can transfer across games.

## Changes

- Deleted `agents/_gcastarter/script_library.json` and removed the runtime loader.
- A new episode creates an empty `ScriptLibrary`. Initial CPU exploration is
  limited to engine-declared keys and mouse capability. CPU-discovered and
  validated LLM scripts enter the episode library and remain available through
  in-game restarts; a new episode starts fresh.
- Start_Restart remains the sole lifecycle owner. Lifecycle actions are not
  exposed as strategic recommendations.
- Strategic findings default to 300 words. Every prompt requests review,
  correction, retention and extension of prior findings. In-game restarts keep
  durable findings and remove position-specific details.
- Added `agents/_gcastarter/memory.md` with transferable advice. Strategic
  prompts include it. At episode completion, the strategic model reviews current
  findings and recent observed outcomes and returns a full updated memory,
  constrained to general advice without game-specific controls, coordinates,
  script IDs or executable steps. Writes are atomic and exact duplicate lines
  are removed.
- Disabled cross-game postmortem script recommendations because executable
  scripts are game-specific.

## Validation and limits

Focused regression tests cover controls-only exploration, removal of the static
library, restart script retention, 300-word findings, strategic prompt
memory inclusion, duplicate-free persistence and episode-completion
consolidation. No gameplay benchmark was run; score impact is unvalidated.
Synthetic capability-health traces report PASS only after a traced memory
update. A retained V2.7.4 benchmark trace reports NOT_EXERCISED for this newly
registered capability, as expected for an older version.

Runtime memory consolidation requires a strategic model and nonempty gameplay
findings. If the model request or file write fails, the episode continues and a
trace failure event is emitted when tracing is enabled; the previous memory file
is retained by atomic replacement semantics.
