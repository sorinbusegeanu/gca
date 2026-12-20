# GCA Starter V2.0.34 — Strategic response limits

## Change

- Both strategic prompt variants now state response caps: five existing gameplay
  recommendations, two new scripts with at most four steps each, two start and
  restart recommendations, and 60 words of findings.
- The strict strategic response schema declares all array and step limits and a
  whitespace-word pattern for findings.
- Runtime validation independently enforces every cap before registering scripts
  or changing queues. Oversized responses fail as invalid responses.
- Zero new scripts is valid when the existing library is sufficient.
- The persistent script and library schemas remain unchanged.

## Validation

The focused GCA Starter tests passed (128 tests). The full suite completed with
1,924 passed and 14 skipped; four unrelated existing failures remain in retained
artifact availability, the Windows dependency lock, and legacy Agent57 CLI tests.
No gameplay benchmark was run; generation-token reduction remains unvalidated.
