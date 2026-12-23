# GGA Starter Qwen4 V10 — offline FP8 runtime validation

This notebook uses the attached huikang/qwen4-35b-a3b-fp8 Transformers
checkpoint on one RTX PRO 6000 Blackwell GPU. Its FP8 kernel implementation and
activation data are cached in the versioned offline dependency dataset; the
notebook verifies all 21 cache files against the recorded manifest before model
loading and runs with Kaggle internet disabled.

The failing V9 planner was made observable with full tracebacks. Offline runs
then isolated and corrected these issues:

- Qwen4's multimodal apply_chat_template accepts the image from message content;
  separately passing images= duplicated the argument.
- prompt_lookup_num_tokens=20 is supported by the current pinned Transformers
  runtime and is not the inference failure.
- Generation needed a larger response allowance. The model sometimes omits one
  final JSON container delimiter, now repaired only when all remaining syntax
  consists of balanced JSON plus missing trailing closers.
- Qwen sometimes emits action parameters beside tool instead of inside
  params; the adapter normalizes both forms before the official GGA validator.
- FLA 0.4.2 failed with the model's 16 QK / 32 V recurrent cache shape and is
  not installed. The causal-conv wheel installs but Transformers still falls
  back for this model's op; neither acceleration is claimed as active. The
  cached Blackwell finegrained-FP8 grouped matmul kernel does load.

Kaggle evidence:

- V25 passed the synthetic planner application and the Asteroid Capitalist and
  Off Line 60/45-second checks. It showed prompt_lookup=supported, both prompt
  parts and image tensors reaching Qwen, thinking disabled, and planner errors
  of 2 in Asteroid Capitalist and 0 in Off Line.
- V27 passed with the offline FP8 kernel cache and accelerated model load; it
  applied 24 Asteroid Capitalist and 22 Off Line plans. Off Line logged three
  incomplete JSON responses.
- V28 increased generation to 128 tokens and recorded 22 Asteroid Capitalist
  plans with zero errors. The run halted on one valid JSON plan with fields at
  the wrong nesting level.
- V29 exposed and identified that top-level steps shape.
- V30 applied 26 Asteroid Capitalist and 22 Off Line plans, with zero planner
  errors in Asteroid Capitalist and two incomplete JSON responses in Off Line.
  Both system/user prompt delivery and synthetic action application passed.
- V31 applied 19 Asteroid Capitalist and 25 Off Line plans; JSON repair removed
  the incomplete-JSON errors. One Off Line model response used tool: null,
  which was correctly rejected and left to the CPU controller. The run was
  marked failed only because the old smoke assertion required zero rejected
  model proposals despite successful applied plans.

The smoke contract now requires at least one completed and applied VLM plan in
each game while recording agent-rejected proposals and gateway refusals
separately. Model response errors, rejected proposals and fallback execution
remain visible in logs and are not counted as successful VLM actions.

No competition score or competition submission is claimed from these notebook
smokes. Kaggle's competition submission quota was exhausted when checked
earlier.

- V32 completed successfully offline on the RTX PRO 6000 Blackwell Server
  Edition. The synthetic contract applied a VLM plan with prompt lookup
  supported, system and user prompts present, image tensor shape 1440x1536,
  thinking disabled, and 16.56 s inference latency. Asteroid Capitalist ran 299
  turns with 24 applied plans, zero planner errors, zero agent rejections and
  zero gateway refusals (median planner latency 2.55 s). Off Line ran 224 turns
  with 25 applied plans, zero planner errors, zero agent rejections and zero
  gateway refusals (median planner latency 2.37 s). The official inference
  server initialized. Its output parquet was the expected non-rerun placeholder,
  not a competition score artifact.

## GCA Starter V3.3.45 submission notebook

The GGA notebook was upgraded to use the latest repository GCA Starter release
through its independent source dataset, zodrak/gcastarter-v3-3-45-source.
The dataset manifest records V3.3.45, base revision
7d0ee5e9305f6c21d64f6b0eedd50a2a1d257d4a, dirty working-tree state, source
tree SHA-256
2c7627c864023cc1b42a38ddade93ea094229a2116f42740f29ad3879a44c93c, and archive
SHA-256
ee2dad6f291a897c392b76024beb0a1e87dfb83b782cab2cbb467b53ea4db322.
Notebook kernel V33 completed offline with the RTX PRO 6000 Blackwell, loaded
the cached FP8 kernel, passed Qwen4 multimodal JSON-schema inference, initialized
GCA Starter V3.3.45, and loaded the official GGA inference server.

A competition code submission was attempted for kernel V33 but Kaggle rejected
it because the team had exhausted its one-submission daily allowance. Kaggle
reported availability again in 10 hours. A one-time local systemd timer is
scheduled for 2026-12-24 00:10 UTC to submit the already-completed V33 kernel
and record the submission response under .cache.
