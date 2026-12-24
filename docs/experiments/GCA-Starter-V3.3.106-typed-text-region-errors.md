# GCA Starter V3.3.106 — typed text-region errors

## Hypothesis

Malformed shared OCR output should produce a typed uncertain result rather than interrupting the harness's observation processing.

## Evidence and change

A direct reproduction with `capabilities={"GetTextRegions": None}` raised `AttributeError: 'NoneType' object has no attribute 'get'`. The sibling OCR capability adapter already reports unavailable non-mapping values as uncertain. `GetTextRegions` now applies that behavior and preserves source evidence and any valid region mappings. Malformed region collections or entries produce uncertainty while retaining valid entries.

## Validation

The focused tool suite passes (13 tests), and version registration plus adjacent harness regressions pass (575 tests across nine suites). The active CLI and benchmark profile are registered as V3.3.106. No gameplay benchmark was run; gameplay impact is unvalidated.
