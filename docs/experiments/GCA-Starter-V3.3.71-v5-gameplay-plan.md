# GCA Starter V3.3.71 — V5 gameplay plan prompt

V3.3.71 adds an opt-in V5 strategic prompt profile through `--strategic-prompt v5`. The system prompt asks the controller to maintain and revise a gameplay plan represented by OBJECTIVE, PLAN (up to three ordered steps), and PROGRESS (completed steps and the next step). The user prompt supplies the prior plan, asks for progress evaluation, and requests its complete replacement within 80 words.

The strategic response contract now accepts an optional `gameplay_plan` string bounded to 80 words. The runtime stores the latest nonempty plan for the episode, supplies it on later V5 requests, and records it with the strategic response event. Existing V1–V4 prompts and responses remain compatible. This is an opt-in prompt and response capability; it does not change the default prompt variant.

Focused prompt, response validation and version-registration checks were added. No gameplay benchmark was run, so gameplay score impact is unvalidated.
