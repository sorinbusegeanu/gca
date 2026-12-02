# ABTI issue register

The initial evidence comes from V8.1 benchmark `20261201_2155`. “Implemented”
records a code change with offline validation. “Validated” requires benchmark
evidence supporting the acceptance criteria. ABTI proposes updates in its
structured analysis. Integrate updates here after review.

| Issue | Category / severity | Functions | First / latest observed | Games | Milestone / target | Status | Blocks progression |
|---|---|---|---|---|---|---|---|
| V81-01 · Coaching duration omission | DEFECT / high | F5, F9 | 20261201_2155 / 20261201_2155 | Asteroid Capitalist, Blarglike, Off Line | V8.1 / V8.1 | implemented | No |
| V81-02 · Decision boundary overruns (includes V81-04) | INVESTIGATION / medium | F7 | 20261201_2155 / 20261201_2155 | Cavebots, Asteroid Capitalist | V8.1 / V8.1 | investigating | No |
| V81-03 · Score regressions | INVESTIGATION / medium | F5, F8 | 20261201_2155 / 20261201_2155 | Asteroid Capitalist, Cavebots | V8.1 / V8.1 | investigating | No |
| V81-05 · Missing positive lifecycle confirmation and exhausted recovery | CAPABILITY_GAP / high | F2, F7 | 20261201_2155 / 20261201_2155 | All four games, especially Off Line | V8.1 / V8.1 | investigating | Yes |
| V81-06 · Recognized rejection cues do not yield penalties | DEFECT / high | F2, F4, F8, F9 | 20261201_2155 / 20261201_2155 | Cavebots | V8.1 / V8.1 | investigating | Yes |

## V81-01 · Coaching duration omission

Seven responses lacked `trial_duration_s`. The current V8.1 contract defaults
omission to null and uses the explorer's configured action trial duration.
Acceptance requires all seven saved payloads to retain coaching and malformed
values to fail with field diagnostics. A separate Off Line request timed out.

## V81-02 · Decision boundary overruns

The Cavebots event `22ce91f4f6b24054804ac1df53825c72` records five missed
boundaries after the initial 1.099712 s capture. Cavebots missed 64 boundaries
and Asteroid Capitalist missed one. V81-04 is an alias for the startup evidence.
Acceptance requires a timing record or an explicit unresolved attribution for
each skipped boundary and a demonstrated reduction before claiming a speedup.

## V81-03 · Score regressions

Against V8.0-corrected, Asteroid Capitalist fell from 640 to 300 and Cavebots
from 223 to 165. Acceptance requires matched trace intervals that explain the
behavioral differences and a regression test for any confirmed defect.

## V81-05 · Lifecycle confirmation and exhaustion

Run 2155 recorded zero confirmed active gameplay time. Off Line spent 97.46%
of sampled time in recovery exhaustion despite learned title signatures.
Asteroid Capitalist learned no signatures. Eight active findings across Asteroid
Capitalist and Cavebots used an active-gameplay alias and omitted the action.
The parser now accepts these patterns. Acceptance requires positive
active evidence to yield active state, visible applicable recovery instructions
to yield bounded recovery, and uncertainty to allow ordinary CPU decisions.

## V81-06 · Rejection attribution

Cavebots learned three invalid-dig signatures (including event
`2fb153f41f2f4f55b5e818dff2ede419`), and 538 decision-level rejection matches
were logged. No penalties were recorded. Recorded action hints used `click`
while the runtime adapts Cavebots clicks to `click_hold`. Those actions
now share an identity for attribution and penalties. Acceptance requires
replay of a fresh cue onset with a uniquely supported dispatch and suppression
of that target without penalizing unrelated actions. The historical absence of
penalties has additional possible causes and remains under investigation.

## Roadmap boundaries

F2/F3 reusable perception and structured world modelling (V8.2), F4/F6 comprehensive
mechanics discovery and reusable controllers (V9), and F8 objective-aligned
reward extraction (V10) belong to their roadmap milestones. The run does not
establish a distinct defect for each planned capability.
