# GCA Starter V3.5.9 — preserve per-observation indicator attribution

Buffered indicator OCR rows now retain their own source-time execution
snapshots through sorting and reward-change calculation. A later missing or
unrelated OCR result cannot replace the execution evidence associated with an
earlier valid resource change. Regression coverage includes a valid increase
followed by a missing reading in the same collection batch.

The score-debug test now checks the normalized reward actually applied to the
learner (`5 / 100 = 0.05`) rather than the raw score delta. Lifecycle API and
recovery-cycle regressions pass in focused reruns. No gameplay benchmark was
run; gameplay score impact remains unvalidated.
