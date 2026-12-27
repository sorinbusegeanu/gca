# GCA Starter V1.2.7 — Model response P95

## Change

The run summary reports `model_response_time_p95` instead of P99. Its sample is the elapsed time from immediately before the inference request begins until the complete successful HTTP response body is available to the client. It includes server queueing, model generation and network transfer. Local response JSON decoding, action parsing, grounding and execution are outside this measurement.

Only successful HTTP 2xx model responses enter the distribution. Valid empty responses and 2xx bodies whose content later fails action parsing are included, since both are model responses. Transport failures, timeouts and non-2xx HTTP responses are excluded from the latency statistic and remain visible as failures. Codex app-server calls use the corresponding request-start to completed-turn boundary.

The offline evaluator uses request start through full body receipt as well, and now reports P95. The metric is run-wide across gameplay requests; it is not a per-action execution duration or an end-to-end observation-to-action measure.

## Diagnosis of the V1.2.6 discrepancy

The `0.017403 s` P99 in `gcastarter-20261219_061847` came from 5,992 failed requests to `http://127.0.0.1:8000/v1/chat/completions`, all returning HTTP 404. The previous instrumentation added failure-return latency and therefore presented fast error responses as model responses. It did not measure Qwen inference. The subsequent successful Qwen run had response times around 0.5–0.8 seconds; its historical P99 was 0.730220 s.

The old run artifacts remain unchanged. They cannot be reinterpreted as successful model timing because no model responses were received. The later run's older response samples were captured after parsing, so its timing boundary is approximate relative to the corrected request-to-body definition.

## Validation

Targeted regressions cover success, transport failure, response parsing failure after HTTP 2xx, trace filtering and P95 summary formatting. No inference or gameplay benchmark was run for this instrumentation change; gameplay performance is unvalidated.
