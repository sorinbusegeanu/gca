# GCA Starter V3.0.0 — dynamic behaviour and training memory

## Hypothesis

Starting each game with engine-provided controls and an empty executable script
catalogue lets GCA discover useful behaviour from the current game, while
training-only consolidation transfers strategic lessons between games without
letting competition gameplay mutate shared memory.

## Implementation

- The active default profile is `V3.0.0-GCA-Starter`. Each episode starts with
  an empty script catalogue and CPU exploration seeded from engine controls.
  Discovered scripts remain available through in-game restarts.
- Start_Restart owns lifecycle recognition, control choice, recovery and
  transition verification. Lifecycle recommendations are absent from the
  strategic model interface.
- Game-specific findings are capped at 300 words, reviewed on every strategic
  call, reset when a new game begins and retained across in-game restarts.
- The gameplay agent reads `agents/_gcastarter/memory.md` on every strategic
  request. The source archive includes this file with the `agents` tree.
- `tools/gcastarter.py --train` plays games using the same GCA Starter policy
  and invokes `tools.gcastarter_memory_training` after each game. That separate
  process reviews the trace findings and observed script outcomes before
  updating transferable advice. Competition gameplay does not write the file.

## Validation and limits

Focused tests cover dynamic memory consolidation, skipped games without
findings, the 300-word default, active-version registration, and capability
evidence (213 passed). The full repository suite passed (2,117 passed, 14
skipped). No gameplay benchmark was run; score impact is unvalidated. Training
consolidation requires a strategic model and at least one nonempty strategic
findings record in the episode trace.
