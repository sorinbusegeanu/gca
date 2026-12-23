# GCA Starter V3.3.16 — Reassess after dynamic gameplay actions

## Evidence and change

V3.3.14–15 postmortems show strategic actions that used old source frames for
long periods, plus a long fixed hold ending unverified near episode expiry.
V3.3.16's V3 system prompt now prefers short action horizons in changing scenes,
requests a fresh observation after target/availability/risk changes, and reserves
long holds for states supported as stable by evidence. This is guidance only; the
script schema and duration limits remain unchanged.

## Validation

- Focused prompt test: passed (1 test); version registry tests: passed (11 tests).
- Four-game 100-second run: `v3316-20261223_021303-gcastarter` completed. Scores were Asteroid Capitalist 660/5760 (0.114583), Blarglike 2/1802 (0.001110), Cavebots 99/600 (0.165000), and Off Line 38/781 (0.048656); aggregate normalized score 0.082337.
- Strategic response latency: P50 7.320 s, P95 9.010 s. One of 12 Asteroid requests was unanswered; the final response recognized the Play/results screen too late to confirm a restart.
- Compared with V3.3.15's 0.076993, this single run is higher by 0.005344. It is below V3.3.14's single-run 0.103219. This does not establish that the prompt change caused an improvement.
- The Asteroid trace shows the visible results screen by 81.8 s and CPU gameplay ownership through the end. Direct Tesseract recognition of the retained screenshot classifies it as `restart`; runtime lifecycle recognition evidence was not recorded, so the precise runtime miss remains unresolved. Gameplay impact of the prompt change is unproven.
