# F07 entity-tracking evidence

F07 remains **FAIL**. The R6 Core detector now passes deterministic replay on frames 589, 993, 2020 and 2244, but repeated live runs have not established sustained player tracking or live reacquisition.

- [R6 evidence publication](F07-20261205-entity-tracking-final-r6/)
- [R10 evidence publication](F07-20261205-entity-tracking-final-r10/)
- [R10 source config](F07-20261205-entity-tracking-final-r10/config.json)
- [R10 results](F07-20261205-entity-tracking-final-r10/results.json)
- [R10 authoritative trace](F07-20261205-entity-tracking-final-r10/episodes/F07-20261205-entity-tracking-final-r10_r01_cavebots/trace.jsonl)
- [R10 trace metrics](F07-20261205-entity-tracking-final-r10/episodes/F07-20261205-entity-tracking-final-r10_r01_cavebots/trace_metrics.json)
- [R10 discovery request/response records](F07-20261205-entity-tracking-final-r10/entity-discovery-request-response-events.jsonl)
- [R10 discovery source screenshots](F07-20261205-entity-tracking-final-r10/entity-discovery-source-screenshots/)
- [R10 publication manifest](F07-20261205-entity-tracking-final-r10/publication-manifest.json)

The R11 discovery-validation repeat is also published with its authoritative trace, benchmark results, trace metrics, four discovery request/response contexts, and all 100 retained screenshots. The four discovery-source frames are placed in `entity-discovery-source-screenshots/`; the remaining retained images are in `retained-screenshots/`, so each source image appears once.

- [R11 published artifacts](F07-20261205-discovery-fix-r1/)
- [R11 configuration](F07-20261205-discovery-fix-r1/config.json)
- [R11 results](F07-20261205-discovery-fix-r1/results.json)
- [R11 authoritative trace](F07-20261205-discovery-fix-r1/episodes/F07-20261205-discovery-fix-r1_r01_cavebots/trace.jsonl)
- [R11 trace metrics](F07-20261205-discovery-fix-r1/episodes/F07-20261205-discovery-fix-r1_r01_cavebots/trace_metrics.json)
- [R11 discovery request/response records](F07-20261205-discovery-fix-r1/entity-discovery-request-response-events.jsonl)
- [R11 discovery screenshot index](F07-20261205-discovery-fix-r1/discovery-source-index.json)
- [R11 publication manifest](F07-20261205-discovery-fix-r1/publication-manifest.json)

The R10 folder includes all seven retained entity-discovery source frames, the raw discovery response events and compact request contexts retained in the trace, and a note with the Codex CLI approval warning and episode-end inference cancellation. Full dynamic request prompts were not retained by the benchmark. See the manifest for SHA-256 checksums, file sizes and sensitive-content scan status.
