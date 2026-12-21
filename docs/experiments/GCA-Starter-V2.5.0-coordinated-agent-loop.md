# GCA Starter V2.5.0 — Coordinated agent loop

## Changes

- `_decide_script_v2()` now verifies the prior execution and advances its script before updating visual learning and arbitrating the next input.
- The CPU explorer observes screenshots and updates feedback on every decision call. It advances action selection only when no lifecycle owner, native execution, or active script requires input.
- Strategic inference remains asynchronous and is harvested/submitted each loop. Start_Restart is assessed in the same main-loop turn; input dispatch and mutable state remain on that loop.
- Strategic recommendations are added to the CPU exploration pool. They contribute a decaying selection prior alongside learned effectiveness and exploration; the recommendation queue no longer short-circuits CPU ranking.
- A recognized recovery action interrupts the gameplay script while preserving its already processed execution record, script library, learning, strategic memory, and still-valid recommendation queue. A lifecycle state with no supported recovery candidate returns control to CPU gameplay.
- Start_Restart advances through its existing candidates without wrapping to the first candidate after the pool is exhausted. V2 returns ownership to CPU after the exhausted attempt has been processed.
- ABTI capability health now treats strategic script selection as successful only when arbitration records a selected strategic script, rather than when a response merely populates a queue.
- Pending native execution prevents a second high-level gameplay dispatch, including after a lifecycle interruption.

## Validation

Focused regressions cover explorer selection versus recommendations, active-script continuation, recovery interruption with recommendation retention, and normal CPU ownership when recovery has no supported candidate. The V2 script, Start_Restart and version-registry suites pass. No gameplay evaluation or benchmark was run; gameplay score impact is unvalidated.
