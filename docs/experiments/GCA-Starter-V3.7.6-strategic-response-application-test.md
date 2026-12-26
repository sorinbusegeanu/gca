# GCA Starter V3.7.6 — Strategic response application integration test

## Change

The strategic response integration regression now feeds a V7 response through the production `_harvest_strategic_response()` application path. It verifies response validation, committed script registration and recommendation queue, gameplay plan and capability publication, registered script metadata publication to the CPU selector, and CPU selection of the script matching the required capability and target type.

The V3.7.5 implementation remains unchanged. V3.7.6 is registered as the active GCA Starter profile.

## Validation

- Focused strategic-plan, gameplay-script, and version suites: **346 passed**.
- No gameplay benchmark was run.
