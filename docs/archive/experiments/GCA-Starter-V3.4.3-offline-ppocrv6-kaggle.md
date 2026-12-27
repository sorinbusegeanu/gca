# GCA Starter V3.4.3 — Qwen4 and offline PP-OCRv6 Kaggle dry run

## Scope

Package the active GCA Starter V3.4.3 source, enable PP-OCRv6 tiny detection and recognition, attach an offline Python 3.13 Paddle GPU runtime, and execute the GGA Starter notebook on Kaggle's RTX PRO 6000 Blackwell. Keep the four original GGA specialist routes and Qwen4 generalist path.

## Runtime packages

- Notebook: `docs/gga-starter-qwen4-gcastarter-v3.4.3.ipynb`.
- GCA source dataset: `zodrak/gcastarter-v3-4-3-source`.
- PP-OCR model dataset: `zodrak/gcastarter-ppocr-models`, PP-OCRv6 tiny detection and recognition.
- Paddle runtime dataset: `zodrak/gcastarter-ppocr-runtime-v342`, updated with the Python 3.13 build. It contains Python 3.13.18 site-packages, PaddlePaddle GPU 3.4.0 (CUDA 13.0), PaddleOCR 3.8.0 and PaddleX 3.8.0. The notebook reconstructs the split archive in `/kaggle/temp` and verifies part and archive hashes before extraction.
- Qwen4 wheel dataset: `zodrak/qwen4-transformers-deps`, with `setuptools==80.9.0`, `causal-conv1d==1.7.0+cu.12.8.torch.2.11`, `flash-linear-attention==0.6.2`, `fla-core==0.6.2`, and `triton==3.9.0`. The notebook installs pinned offline wheels with `--no-deps` and puts the Paddle runtime site-packages first on the notebook process import path.
- GPU: NVIDIA RTX PRO 6000 Blackwell Server Edition; internet disabled.

## Kaggle dry run

Kernel version 44 completed on Kaggle. The log confirms:

- PP-OCRv6 GPU smoke passed and found 2 text regions.
- Paddle reports `3.4.0 3.8.0 3.8.0 True` for Paddle, PaddleOCR, PaddleX and CUDA build.
- GCA source loaded as V3.4.3 with the expected source tree hash.
- Qwen4-35B-A3B-FP8 loaded on the RTX PRO 6000 and multimodal inference passed on `cuda:0`.
- GGA server initialization and notebook preflight completed.

Version 44 wrote the notebook's placeholder `submission.parquet`; the competition gateway writes scored rows during an official rerun. No competition submission was made. Version 44's PyTorch fallback messages were the trigger for the follow-up work below.

## Accelerated-kernel follow-up

Kaggle kernel version 55 completed on the RTX PRO 6000 Blackwell with internet disabled. It installed the offline causal-conv1d wheel, FLA 0.6.2, fla-core 0.6.2 and Triton 3.9.0, loaded the FP8 Qwen4 model with the cached finegrained-fp8 v4 kernel, and passed the multimodal schema smoke with `{"ready": true}`. The notebook sent a second identical request and validated its JSON response as well.

The FLA 0.4.2 path emitted 32 exclamation marks and failed the schema check. FLA 0.6.2 documents grouped-value-head support and produced valid output. The earlier Triton 3.6.0 runtime also produced valid output with FLA 0.6.2, but warned that Blackwell requires Triton >=3.7.1; version 55 pins Triton 3.9.0. The guarded cache compatibility shim only resizes recurrent state when its head axis is exactly doubled (16 to 32); version 55 passed without reporting a resize.

The first multimodal inference in version 55 took 52,049 ms, including first-use kernel compilation. The second request passed but its latency was not emitted, so no steady-state speedup claim is recorded. A causal-conv1d fallback warning remains for an unsupported call shape; the Qwen4 PLE convolution uses dilation while causal-conv1d 1.7.0 does not expose dilation in its fused API. No FLA fallback warning appeared in version 55. PyTorch's reference implementation remains active for that dilated convolution.

## Local validation

- `tests/test_kaggle_gca_v3_4_3_qwen4_notebook.py`, `tests/test_gcastarter_ppocr_service.py` and the active version registry test: 71 passed.
- Follow-up Qwen4 notebook contract test after kernel changes: 6 passed.
- Python 3.13 local package import confirmed PaddlePaddle GPU 3.4.0, PaddleOCR 3.8.0, PaddleX 3.8.0, CUDA build available, and one local GPU. Local model inference was not attempted because the RTX 5070 Ti had only 563 MiB free at the time.

## Package identities

- GCA source-tree SHA-256: `5e6ed56afc61c6909c143aa3002b8d5fe9eba0314c1a4931b4ba92c81f641a1b`.
- GCA source archive SHA-256: `fab06559d98926336bc2f785d7995308343e6e7c9ba0d97debcd78e91230ef65`.
- GCA source base commit: `fa98ce08a2d7682ba8d6e5ee04c5fd6041cb1600`; working tree dirty at packaging.
- PP-OCRv6 model archive SHA-256: `64543af655dba038ac842d2a0b91b0162551acef21bb4a9355a530946aac3676`.
- Python 3.13 Paddle runtime archive SHA-256: `db092bf9bd0f28d49d02a73902951834e316ebb0d4935059e2f94641e7c5d2ec`.

## Remaining limits

This validates notebook initialization, model loading, PP-OCR GPU inference and Qwen multimodal warm-up. It does not evaluate competition scores or gameplay episodes. The notebook output parquet is a placeholder for this non-rerun execution.
