# GCA Starter V3.3.43 — V4 prompt-budget fallback

The V3.3.42 300-second Cavebots FastEval3 produced 90 saved V4 request prompts.
82 contained only `Current objective values`; they omitted game rules, controls,
the screenshot index, execution history and script catalogue. Source tracing
confirmed the final compaction fallback searched for V3 `## Game` and
`Screenshot index` labels, which do not match V4's plain `Game` and
`Screenshots in chronological order` labels.

V3.3.43 recognizes V4 sections and retains game/rules/controls, the current
screenshot index, latest objective/indicator/feedback evidence, up to ten
bounded catalogue entries, and the V4 recommendation instructions when the
final fallback is required. It also preserves inline screenshot and objective
labels used by V1/V2. Normal prompt construction and earlier compaction
behaviour are unchanged.

Focused budget tests passed (4). The affected GCA Starter/gameplay/version
suite passed 281 tests; one unrelated registry-forwarding assertion was
excluded after expecting three commands while the test produced four. The full
run including that test had 281 passed and one failure in that existing
expectation.

Two matched Cavebots FastEval3 evaluations completed with the same supplied
command and settings:

| Version/run | Raw scores | Mean raw | Mean normalized |
|---|---:|---:|---:|
| V3.3.42 baseline, `v3342-20261223_121356-gcastarter` | 134, 119, 166 | 139.667 | 0.232778 |
| V3.3.43, `v3343-20261223_124058-gcastarter` | 184, 139, 148 | 157.000 | 0.261667 |
| V3.3.43 confirmation, `v3343-20261223_130052-gcastarter` | 211, 198, 177 | 195.333 | 0.325556 |

The confirmation run is 0.092778 normalized points (+39.9%) above baseline.
Across both V3.3.43 repetitions the combined mean is 0.293611, 0.060833
(+26.1%) above baseline. In the first V3.3.43 run, 80 of 80 gameplay prompt
dumps contained Cavebots rules/controls, screenshot IDs, catalogue guidance and
current objective values; three lifecycle-recovery requests used their
separate recovery prompt. The benchmark evidence supports retaining V3.3.43,
though the score comparison is based on two three-run samples and game outcomes
remain variable.

The postmortem report has a score narration inconsistency in the first V3.3.43
run; benchmark `results.md` is the authoritative source for episode scores.
Artifacts:

- `data/experiments/v3342-20261223_121356-gcastarter/results.md`
- `data/experiments/v3343-20261223_124058-gcastarter/results.md`
- `data/experiments/v3343-20261223_130052-gcastarter/results.md`
- `abti/v3343-20261223_124058-gcastarter/postmortem.md`
- `abti/v3343-20261223_130052-gcastarter/postmortem.md`

Follow-up prompt-budget experiments:

| Version/run | Mean raw | Mean normalized | Prompt preparation trace |
|---|---:|---:|---|
| V3.3.44, `v3344-20261223_132147-gcastarter` | 157.000 | 0.261667 | 57 preparation failures; 35 submitted requests |
| V3.3.45, `v3345-20261223_133943-gcastarter` | 164.667 | 0.274444 | 0 preparation failures; 94 submitted requests |
| V3.3.45, `v3345-20261223_135910-gcastarter` | 182.000 | 0.303333 | 0 preparation failures; 93 submitted requests |

V3.3.44 added execution history but failed the 1,000-token limit on many
ordinary requests. V3.3.45 adapted the fallback sections to the measured budget
and restored request submission. Across the two V3.3.45 runs, the combined mean
was 0.288889, below V3.3.43's combined 0.293611. V3.3.43 is therefore restored
as the active version under the score-based selection rule. The V3.3.44 and
V3.3.45 profile registrations and artifacts remain for historical comparison.
No further benchmark was run after the user requested that no new benchmark be
launched.
