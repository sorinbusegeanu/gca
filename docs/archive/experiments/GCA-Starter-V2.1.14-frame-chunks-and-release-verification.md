# GCA Starter V2.1.14 — Frame-count script chunks and release verification

## Scope

This patch fixes cumulative script duration rounding and explicit key or mouse-button release verification. The script library and strategic response schema are unchanged.

## Changes

- Quantize each canonical step duration once using the official GGA ties-to-even runtime rule and retain its total and remaining duration in frames.
- Select bounded native chunks whose millisecond representation quantizes to the exact intended chunk frame count. Subtract only verified frame counts, including across continuations, and keep the step's FPS consistent through execution and verification.
- Include requested, actual and held frame counts in the authoritative execution record. Compare canonical and measured frame counts rather than accumulating rounded millisecond values.
- For release steps, check the last native chunk's terminal held-key and held-button snapshot. Earlier chunks may retain the prior held state; the final terminal state must agree with the requested release.

## Regression coverage

- A 260 ms step at 25 FPS quantizes to six frames and dispatches chunks totalling six frames.
- A 300 ms step at 15 FPS quantizes to four frames and dispatches chunks totalling four frames.
- A held key reported by an intermediate native chunk is allowed when the final chunk releases it; a key still held in the final terminal feedback is a mismatch.

## Validation

`tests/test_gcastarter_v2_scripts.py`, `tests/test_gcastarter_execution_verification.py` and `tests/test_gga_adapter.py`: **222 passed**. No gameplay benchmark was run; gameplay score impact is unvalidated.
