# GCA Starter V3.4.9 — V6 harness defect corrections

## Scope

Correct IM10, TL14, TL15, CF15, CF16, CF17, CH11, CH12 and EN15 using Section 2 of `docs/gca-architecture.md` as the harness reference. V3.4.9 is a patch correction release from V3.4.8. The V6 strategic prompt and generalist gameplay architecture remain unchanged.

## Implementation

- `legacy_findings_updates()` now stores each valid V6 spatial line as its own stable target-identity entry. Repeated target identities update in place; unrelated entries retain their boundaries. Spatial records carry their complete coordinates, persistence and visible evidence through prompt formatting. The SPATIAL budget keeps or omits complete V6 records.
- OCR validates signed decimal values before treating separators as thousands groups. Ambiguous `1.234` remains uncertain. Targeted score and resource crops validate the entire numeric text, including malformed internal signs such as `12-34` and `12+34`.
- StartRestart tracks whether a recovery opportunity has initialized independently of its screen reference. Candidate state initializes once after any pending native execution. The original recovery screenshot remains separate from the latest assessed recovery screen; same-screen observations keep candidate progression and attempt history, while changed evidence refreshes candidates.
- Scheduler eligibility now follows the same CPU input-permission outcome as gameplay dispatch. Ordinary requests remain eligible after lifecycle input ownership yields; unresolved recovery assistance keeps its recovery request identity and lifecycle input remains owned by StartRestart.
- Score anomaly confirmation requires distinct source observations in chronological order. Direction and change magnitude must remain coherent before replacing the baseline. A confirmed correction sets the baseline without creating reward, including coherent rising trajectories.
- Lifecycle script provenance now follows execution traces into postmortem accounting. Lifecycle recovery completions are reported separately and excluded from CPU or strategic gameplay invocation counts.
- Spatial applicability resolves each historical action target through its latest validated evidence by identity. New coordinates invalidate older target actions before selection or a later script chunk; unchanged persistent targets remain applicable. Request evidence remains retained for execution correlation.

## Validation

- Full repository suite, including focused regressions: 2,547 passed, 14 skipped. Command: `GCA_PPOCR_DEVICE=cpu .venv/bin/python -m pytest -q`. CPU was selected after an unpinned full-suite run encountered PP-OCR GPU allocation failures; the final complete run passed.
- The 14 skips require optional retained screenshots/evidence or the Lumine 2 client.
- No V3.4.9 gameplay benchmark was run. Gameplay-score impact remains unvalidated.

## Architecture and limits

The changes stay within the existing instructions and memory, tools, control flow, checks and enforcement components. Strategic reasoning remains declarative, CPU gameplay retains ordinary input ownership, StartRestart exclusively owns recovery input, and current target evidence governs spatial applicability. V3.4.8's historical profile and benchmark result remain preserved.
