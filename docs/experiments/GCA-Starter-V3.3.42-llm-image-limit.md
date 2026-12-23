# GCA Starter V3.3.42 — configurable strategic image limit

Adds `--llm-img COUNT` to the standalone GCA Starter CLI. It defaults to 10 and
sets the maximum recent screenshots selected for each strategic request. The
limit is recorded in benchmark configuration and passed to the gameplay policy.
Screenshot sampling cadence remains controlled by `--sample-freq`.

Focused CLI, benchmark configuration and strategic screenshot-selection tests
pass. No gameplay benchmark was run, so score and latency impact are unvalidated.
