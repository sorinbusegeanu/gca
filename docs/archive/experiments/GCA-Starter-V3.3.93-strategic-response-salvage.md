# GCA Starter V3.3.93 — Strategic response salvage

## Finding

In the supplied Blarglike V3.3.92 run, eight of nine strategic responses were marked invalid. Four exceeded the configured 30-word SPATIAL memory budget; four included an invalid objective-indicator reward semantic. These are optional information fields. Their validation failure prevented the same response's usable script and gameplay plan from reaching CPU arbitration.

## Correction

Validate objective-indicator entries independently and retain valid entries. Reject malformed entries with a trace diagnostic. If a structurally valid episode-memory update batch exceeds a category budget, preserve existing memory and reject that batch while continuing to apply the validated gameplay response. Other response validation and transaction failures remain errors.

## Validation

- Regression proves a valid new script/recommendation and plan are applied while an invalid indicator and over-budget spatial memory batch are individually rejected; valid indicator entries are retained.
- Existing regression for non-budget memory transaction errors still requires full rollback.
- Focused tests and the matched 60-second Blarglike benchmark: pending.
- Gameplay score impact: unvalidated until the supplied benchmark completes.
