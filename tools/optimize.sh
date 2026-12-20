#!/usr/bin/env bash
set -euo pipefail

cd "$HOME/gca"

# Give nested shell commands loopback-only network access so GCA can reach local
# Strata without removing the workspace-write filesystem sandbox.
codex exec --sandbox workspace-write \
  -c sandbox_workspace_write.network_access=true \
  -c features.network_proxy.enabled=true \
  -c 'features.network_proxy.domains={ "127.0.0.1" = "allow" }' \
  'Use $gca-score-optimization in autonomous self-optimization mode.
   Start from the current active GCA Starter version and working tree. Do not require
   restoring V2.0.44, a clean checkout, or an isolated snapshot before proceeding.
   Use the latest comparable completed evaluation as the comparison point. If a new
   FastEval3 run fails or cannot reach the model endpoint, keep the evaluation marked
   incomplete, continue independent evidence-based investigation and fixes, and do
   not invent score averages. Use this evaluation command when the endpoint is
   available:
   .venv/bin/python -m tools.gcastarter --fasteval3 --debug --qwen4 --reasoning off
   --strategic-prompt v2 --wait-llm-call 10 --llm-freq 6 --sample-freq 0.6
   --max-scripts 10 --max-words 50
   Preserve these settings for comparable iterations unless the active experiment
   configuration changes.
   Continue until the stopping conditions defined in the skill are met.'
