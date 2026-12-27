# GCA Starter V3.3.89 — Strategic text budget

## Change

Raised the configured strategic text-only input limit from 2,000 to 3,000
tokens. Image payloads remain outside this limit. The V3.3.88 final fallback
still compacts optional sections against the actual configured cap.

## Validation

Prompt-budget regressions and version-registry tests pass. The one requested
60-second Blarglike run was interrupted by the user before completion; its
artifact is partial and has no usable score. Gameplay impact is unvalidated.
