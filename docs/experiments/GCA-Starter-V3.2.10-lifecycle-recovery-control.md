# GCA Starter V3.2.10 — Lifecycle recovery control

## Hypothesis

Keeping recovery ownership until active gameplay is confirmed and refreshing candidates from each current screen will prevent recognized recovery screens from being left to gameplay scripts and will let the controller progress through sequential dialogs and menus.

## Changes

- StartRestart retains input ownership throughout recognized start/restart recovery, including pending transition assessment and exhausted candidates. It returns ownership to gameplay after active gameplay confirmation.
- Candidate pools are refreshed from current OCR evidence. A changed screenshot replaces stale candidates even when the lifecycle class remains the same; newly supported controls are appended when a pool was exhausted.
- Lifecycle classification recognizes and localizes OK, Continue and Play labels. Fresh recovery evidence from Tesseract and PP-OCR retains the actionable keys and button coordinates from both sources, with existing screenshot-freshness validation.
- Sequential lifecycle screens keep a single recovery opportunity ID. Start/restart label changes, temporary ownership returns and retries do not create extra recovery opportunities. A success or unconfirmed terminal result is emitted once.

## Evidence and validation

Regression tests use retained V3.2.3 screenshots and PP-OCR records:

- Asteroid Capitalist Play screen and Off Line start screen, both classified as `start`, verify that current-screen controls replace stale candidates.
- Cavebots Defeat dialog with an OK button followed by its Play menu verifies sequential click localization and execution selection.
- Synthetic tests cover newly available controls after candidate exhaustion, combined OCR controls, recovery ownership, active confirmation and stable recovery IDs across retries.

Focused tests: `tests/test_gcastarter_start_restart.py` and `tests/test_gcastarter_gameplay_scripts.py`.

No gameplay benchmark was run. Gameplay score impact is unvalidated.
