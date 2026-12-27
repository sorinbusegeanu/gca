# GCA Starter V3.5.0 — standalone screen and inference history

## Scope

Add an opt-in `--html` mode that captures debug evidence, builds a self-contained screen timeline and full LLM request/response history, keeps one page per game, publishes one HTML-only ZIP under each game's ABTI folder, and serves the latest page at `http://192.168.0.51:8089/screen_prompt_history.html`.

## Implementation

- `--html` enables the existing debug writer so screenshots, OCR events and prompt/response records are available after the run.
- The HTML embeds every retained screenshot as a data URI. Each request shows system and user prompts, attached screenshots at full width, raw and parsed responses, validation data, and start/end/duration fields in `HH:MM:SS.mmm` trace-relative format.
- The most recent episode for each game is rendered at `data/experiments/<run-id>/html/<game>/screen_prompt_history.html`. The selected latest-game page is also copied to the run root.
- ABTI receives `abti/<run-id>/<game>/screen_prompt_history.zip`; its archive contains only the standalone HTML page.
- The CLI atomically updates `.cache/gcastarter-html/screen_prompt_history.html`, gracefully restarts the project-owned port 8089 server after each HTML run, and verifies the page served at the stable URL. It identifies project-owned servers by exact Python `http.server` command and document root. A process outside the GCA project is preserved and reported as a conflict.

## Validation

Focused tests cover embedded screenshots, full prompt/response rendering, exact timing display, a single-file ZIP, CLI-triggered debug capture, per-game ABTI output and HTTP publication status. No V3.5.0 gameplay benchmark has run; score impact is unvalidated.
