# GCA Starter V3.1.4 Currency Score Identifiers

## Change

The PP-OCR score extractor now treats `$`, `£` and `€` directly before a
numeric value as score identifiers, alongside existing `Score:` and `High
Score:` labels. This covers currency-denominated HUD scores such as Asteroid
Capitalist's dollar display without changing the model or detector.

## Validation

Focused PP-OCR, typed tool and version registry tests passed (21 tests). No
gameplay benchmark was run; end-to-end score recovery and gameplay score impact
remain unvalidated.
