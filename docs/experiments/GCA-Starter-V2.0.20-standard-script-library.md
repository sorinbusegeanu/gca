# GCA Starter V2.0.20 — Standard script library integration

The runtime loads compatible standard scripts from
`agents/_gcastarter/script_library.json` during episode activation. The library
includes start/restart key presses for Space, Enter, R, Escape and directions,
500ms Space holds, release-then-Space sequences and common button positions.
Compatible start scripts execute independently of strategic inference. Standard
restart candidates precede LLM recovery recommendations, and the most recently
successful restart script is prioritized during later restart recovery in the
same game.

Production-path startup, any-key fallback, restart recovery and restart reuse tests
pass. No gameplay benchmark was run.
