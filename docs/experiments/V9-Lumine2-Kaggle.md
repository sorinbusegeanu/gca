# V9 standalone Lumine2 Kaggle deployment

## Purpose

This opt-in GGA submission packages the current standalone Lumine2 SASH server and its tested offline runtime, attaches Lumine2-EN as a separate Kaggle Model input, and routes every game through the existing `Lumine2Agent` adapter. The V9 notebook keeps the official GGA runtime initialization and episode protocol.

## Offline package

Build and verify the GCA source bundle and SASH wheelhouse with:

```bash
.venv/bin/python -m tools.kaggle_bundle build \
  --output .cache/gca-v9-lumine2-bundle \
  --lumine2-root /home/zodrak/Lumine2/server \
  --lumine2-python /home/zodrak/Lumine2/server/.venv/bin/python
.venv/bin/python -m tools.kaggle_bundle verify \
  --bundle .cache/gca-v9-lumine2-bundle
```

The SASH source archive records its base commit and deterministic source-tree SHA-256 in `gca-kaggle-bundle.json`. The bundle includes a checksum-pinned standalone CPython 3.13.14 runtime because the official GGA support input carries CPython 3.12; SASH creates its isolated environment from the bundled interpreter. Its tarball is named `.tar.gz.bin` so Kaggle does not auto-expand and corrupt the interpreter's symlink entries; the notebook verifies the archive checksum and extracts it in `/kaggle/working`. Runtime dependencies are locked from the tested CPython 3.13 environment. The wheelhouse includes CUDA 13.0 compiler/runtime headers, the tested PyTorch 2.12.0+cu130 and torchvision binaries, Triton, FlashAttention, causal-conv1d, and all resolved server dependencies. When a tested binary is no longer available from its public index, the builder snapshots that exact installed distribution into a wheel. The notebook installs only from attached wheel files with internet disabled.

The staged model directory is built independently:

```bash
.venv/bin/python -m tools.kaggle_bundle stage-lumine2-model \
  --checkpoint /home/zodrak/models/Lumine2-EN \
  --output .cache/kaggle-kernel/gca-v9-lumine2/model-input
```

It contains the full checkpoint, Kaggle model metadata, instance metadata, and a per-file hash manifest. Publish it as `zodrak/lumine2-en/transformers/default`, then replace the versioned `model_sources` handle in `.cache/kaggle-kernel/gca-v9-lumine2/kernel-metadata.json` if Kaggle assigned a different version. The upload is intentionally a separate manual Kaggle operation; no external publication is part of the local build.

## Notebook configuration

`docs/gca-v9-kaggle-submission-lumine2.ipynb` reuses the official GGA runtime initialization, offline GCA source-bundle loader, environment manager, and `GGAInferenceServer`. It initializes SASH from the mounted bundle and checkpoint model input, sets `CUDA_HOME` to the bundled CUDA 13 toolkit, checks the SM120 GPU and CUDA availability, starts the server, validates `/health`, and issues a multimodal chat request against a generated visual test frame before handing control to GGA.

Defaults reproduce the latest retained 300-second SASH configuration: reasoning enabled, forced thinking level 10, five history rounds, action window 60, maximum generation length 32768, and the current enabled Blackwell kernel flags. These are notebook variables. Startup and model-load checks are bounded and report server logs on failure. The adapter is the shared standalone Lumine2 GGA adapter and generates the public-metadata prompt for unseen games. An API smoke verifies the returned action schema and physical key/mouse action before the official protocol session-reset and inference checks.

## Validation status

- SASH source archive and model-stage manifests were generated and checked locally.
- The notebook's Python cells compile, and focused packaging and adapter tests are recorded with the implementation.
- The source tree is identified by the bundle manifest; the baseline commit and digest are copied into the implementation report.
- The RTX PRO 6000 Blackwell runtime, real Lumine2 checkpoint loading, and physical action dispatch through a live official GGA episode require a Kaggle execution. The preflight exercises the shared `Agent` and validates a returned action against the official protocol; a browser game has not physically run until the competition worker executes the submission.
