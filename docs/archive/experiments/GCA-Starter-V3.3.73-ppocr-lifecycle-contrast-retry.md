# GCA Starter V3.3.73 — PP-OCR lifecycle contrast retry

## Confirmed cause

The V3.3.72 Blarglike screenshot at `data/experiments/v3372-20261224_080359-gcastarter/episodes/v3372-20261224_080359-gcastarter_r01_01_blarglike_blarglike/screenshots/frame-000001528.jpg` visibly contains a mission-success banner and an `R` restart instruction. Replaying it through the production PP-OCR worker returned HUD labels and a punctuation-only `==` region, so the lifecycle classifier stayed active. On the same image, a contrast-normalized pass returned `MISSIONSUCCESS`; the existing lifecycle matcher then classified it as restart.

## Correction

When lifecycle OCR is still inconclusive and the ordinary pass found a punctuation-only OCR region, the worker retries the same screenshot after grayscale autocontrast. It uses the retry only when the result positively classifies a start or restart screen. The retry is asynchronous with the existing PP-OCR worker and does not change CPU decision policy or strategic prompts.

## Validation

- Deterministic worker tests cover recovery from a punctuation-only initial OCR result and no retry on clean active text.
- Production PP-OCR replay of the retained screenshot returned `MISSIONSUCCESS`, lifecycle state `restart`, and total latency about 0.94 seconds.
- Focused PP-OCR, lifecycle and version tests: 149 passed; `git diff --check` passed.
- Production PP-OCR replay of the retained screenshot returned `MISSIONSUCCESS`, lifecycle state `restart`, and total latency about 0.94 seconds.
- Exact-command matched runs: V3.3.73 raw scores 2 and 2, normalized mean 0.0011098779 (n=2). Compared with V3.3.70 baseline n=3 mean 0.0003699593, difference +0.0007399186. The postmortem Welch check is one-sided for deterioration; p=0.908248, so it finds no significant deterioration. This does not establish a statistically significant improvement.
- In the second repetition, a later recovery started at 150.6 seconds and active gameplay was confirmed at 159.4 seconds. The first repetition did not show a later recovery. The run-level score did not exceed the best of the baseline repetitions.
- Decision: retain V3.3.73 under the postmortem `retain` result; keep V3.3.70 as best validated. Further matched validation was not started after the user asked not to start another benchmark.
