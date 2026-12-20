#!/usr/bin/env bash
set -euo pipefail

cd "$HOME/gca"

codex exec --sandbox workspace-write \
  'Use $gca-score-optimization in autonomous self-optimization mode.
   First establish the V2.0.44 FastEval5 baseline with exactly:
   .venv/bin/python -m tools.gcastarter --fasteval5 --debug --qwen4 --reasoning off
   --strategic-prompt v2 --wait-llm-call 10 --llm-freq 6 --sample-freq 0.6
   --max-scripts 10 --max-words 50
   Do not make gameplay corrections or script-library changes until this baseline
   completes successfully for all five repetitions of both games. Keep these exact
   evaluation parameters for comparable iterations.
   Continue until the stopping conditions defined in the skill are met.'
