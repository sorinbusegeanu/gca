# GCA Starter V3.4.2 — Offline PP-OCRv6 Kaggle runtime

## Scope

Use PP-OCRv6 tiny for both detection and recognition, package its Paddle GPU runtime and weights as offline Kaggle inputs, and enable PPOCR in the Qwen4 GGA submission notebook. Keep the four official Starter specialists and the existing multimodal Qwen4 server unchanged.

## Implementation

- The worker now loads `PP-OCRv6_tiny_det` and `PP-OCRv6_tiny_rec` from `models/ocr/`. The recognizer weights come from PaddlePaddle's official `PP-OCRv6_tiny_rec` repository; detector and recognizer are Apache-2.0.
- `GCA_PPOCR_DEVICE=auto` retains CUDA-first selection. `cpu` supports diagnostics; explicit `gpu` fails with a clear error when Paddle CUDA is unavailable.
- The notebook is `docs/gga-starter-qwen4-gcastarter-v3.4.2.ipynb`. It attaches separate GCA source, PP-OCR model and Paddle runtime datasets. It checks their manifests and checksums, extracts the Python 3.12 runtime without network access, enables PPOCR, and executes a synthetic GPU OCR request before loading Qwen4.
- The Paddle runtime package contains site-packages from Python 3.12.3 with PaddlePaddle GPU 3.4.0, PaddleOCR 3.8.0 and PaddleX 3.8.0. It is 4,140,002,018 bytes compressed.

## Validation

- The recognizer path test was changed first and failed against the old PP-OCRv5 selection; it passes after switching the worker and model package to PP-OCRv6 tiny.
- CPU model initialization passed through the Python 3.12 interpreter with the packaged site-packages path. CPU inference failed in Paddle's oneDNN backend with an unsupported PIR array attribute.
- GPU model initialization on the local RTX 5070 Ti failed because 15,740 / 16,303 MiB was already in use by existing processes. Those processes were left running.
- The new Kaggle notebook includes a fail-fast RTX PRO 6000 GPU model-load and inference smoke. The Kaggle CLI token works. The source and model datasets are uploaded and report `ready`; the 4.14 GB runtime upload completed, but Kaggle returns HTTP 403 for runtime dataset status and metadata, so the kernel cannot yet attach it. The kernel run is pending runtime dataset visibility. No competition submission was made.
- Focused PP-OCR, notebook and version tests pass: 68 passed. The test also validates source/model/runtime package checksums and the multimodal Qwen4 notebook path. No gameplay benchmark was run; score effects are unvalidated.

## Package identities

- GCA source: `zodrak/gcastarter-v3-4-2-source`; source-tree hash is recorded in the generated source manifest.
- PP-OCRv6 weights: `zodrak/gcastarter-ppocr-models`.
- Paddle runtime: `zodrak/gcastarter-ppocr-runtime`.

## Generated package manifest

- Source tree SHA-256: `ad2427a27f6fb2ec1e967ef9fbb76938159cd79fb0f5229c0e08b1e199de8c95` (base commit `3239d99b76f1898c6de0cc002e76ac4806da0c59`, dirty working tree).
- Source archive SHA-256: `142875c9140b58db9bf168721e1d53e774ee9a15f2ef4134847dd5ce14aab507`.
- Model archive SHA-256: `64543af655dba038ac842d2a0b91b0162551acef21bb4a9355a530946aac3676`.
- Runtime archive SHA-256: `5e4c8f6ed09866c81fabd771f8ec2d6ec05e884a1a9d0ead667361d02714c28d`.
