# GCA Starter V3.3.78 — CPU reward attribution

## Change

CPU reward components keep their fixed 50% score, 35% objective and 15% visual
weights. Valid unchanged score readings remain measured zero progress and are
distinguished from missing and unreliable OCR values. Reward components within
one observation are combined before the arm statistic is updated. UCB exploration
uses unique script execution attempts rather than the number of reward updates.

Objective outcomes are calculated independently for each script. Maintenance
signals use their desired resource range when supplied. Resource consumption is
productive only when companion objective progress shares the script execution
and has an overlapping measurement interval. Fresh script recommendations retain
their one opportunity per recommendation batch and learned arm statistics persist.

Start/restart instructions containing "any key" now consider only declared
controls; the phrase is not treated as a literal key.

## Validation

Focused CPU, gameplay-script, lifecycle and version-registry tests pass. The
source-correlated PP-OCR lifecycle callback regression passes; broader PP-OCR
extraction regressions were corrected and validated in V3.3.79. No gameplay
benchmark was run. Gameplay score impact is unvalidated.
