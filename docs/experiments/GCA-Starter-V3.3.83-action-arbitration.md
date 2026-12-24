# GCA Starter V3.3.83 — Action arbitration

## Change

Confirmed OCR gameplay failures mark the matching active invocation for interruption. The script stops only when native execution is no longer pending, then arbitration selects another eligible arm. New strategic batches preserve an active script with positive learned reward, but yield a script with established nonpositive reward or direct failure evidence.

Applicable unevaluated recommendations carry across responses until selected or until the response changes the current gameplay objective. CPU selection removes a recommendation after its opportunity. Failed script references, unsupported actions and registration failures are excluded from that selection attempt so another candidate can be tried. Generated scripts retain their originating strategic request even when UCB selects them outside the recommendation queue.

Arbitration evidence records the CPU selection mechanism and strategic recommendation influence as separate fields.

## Validation

Focused GCA Starter, gameplay-script and version-registry tests pass. No gameplay benchmark was run; score impact is unvalidated.
