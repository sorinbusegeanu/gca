# GCA Starter V3.3.87 — Feedback attribution and delivery

## Correction

Gameplay OCR failure text is now maintained as event records. The ledger tracks appearance, persistence, disappearance and recurrence while retaining the source observation ID and timestamp. Each event is evaluated independently against completed execution evidence. Unique supported associations can provide CPU failure feedback; ambiguous associations remain uncertain and can be reconsidered when more evidence arrives.

Strategic prompts include failure event IDs and revisions, original source evidence, associated script and execution IDs, target coordinates and attribution certainty. Delivery is tracked only after a request containing the event revision is scheduled, so delayed OCR results and later attribution updates can reach the next applicable request outside the original observation interval.

## Validation

The focused failure and feedback regressions pass (18). The affected GCA Starter gameplay, tools, OCR, episode-memory and lifecycle test files pass (402). The tests cover persistence and recurrence, independent message attribution, ambiguity, delayed attribution resolution, prompt evidence completeness and delivery after submission.

No gameplay benchmark was run. Score impact is unvalidated.
