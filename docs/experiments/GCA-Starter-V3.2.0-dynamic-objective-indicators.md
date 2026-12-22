# GCA Starter V3.2.0 Dynamic Objective Indicators

## Change

The strategic response schema includes `objective_indicators`, with a name,
kind (`score` or `resource`) and normalized `[x0, y0, x1, y1]` bounding box.
Validated regions merge into the current episode's existing strategic state by
name. Rediscovering a moved indicator updates its box while other known regions
remain available in later prompts. Shared transferable `memory.md` stays
read-only during gameplay.

The PP-OCR worker continues full-screen detection and recognition for discovery
and existing tools. It also recognizes retained indicator crops directly and
enlarges short crops before recognition. Named crop text feeds the existing score
and health extractors, and tool outputs retain the source observation from the
screenshot submitted to the asynchronous worker.

## Validation

Focused tests validate schema constraints and region updates, expose known boxes
to strategic prompts and worker requests, and run the direct crop path against
retained Blarglike and Cavebots screenshots with deterministic recognizer doubles.
The Blarglike missed score crop feeds
`GetScore`; Cavebots Energy, Iron and Stone crops feed `GetHealth`. Relevant unit
tests passed. The live Paddle recognizer's crop accuracy and gameplay score impact
remain unvalidated; no gameplay benchmark was run.
