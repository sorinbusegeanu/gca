#!/usr/bin/env bash
set -euo pipefail

cd "$HOME/gca"

codex exec --sandbox workspace-write \
  'Use $gca-score-optimization in autonomous self-optimization mode.
   Follow the continuous optimization cycle using --fasteval5 --debug.
   Keep the evaluation configuration matched to the baseline.
   Continue until the stopping conditions defined in the skill are met.'
