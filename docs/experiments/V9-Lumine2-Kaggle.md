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

Defaults reproduce the latest retained 300-second SASH configuration: reasoning enabled, forced thinking level 10, five history rounds, action window 60, maximum generation length 32768, and the current enabled Blackwell kernel flags. These are notebook variables. Startup and model-load checks are bounded and report server logs on failure. The submission router selects the four credited official starter solvers for `off_line`, `blarglike`, `asteroid_capitalist`, and `cavebots`. Every other game goes through the current `agents.gga_adapter.Agent` configured as standalone `lumine2`; `agents.lumine2_prompt` builds the prompt from that episode's public game ID, title, description, and controls. A small, checksummed source overlay carries the current GCA source tree separately from the larger offline SASH dependency bundle. The multimodal API smoke uses an unseen game ID, so it confirms the Lumine path and physical action dispatch.

## Validation status

- Published Kaggle inputs: offline runtime bundle version 9, Lumine2-EN model version 1, and the current GCA agent source overlay. The submission kernel is [GCA V9 Lumine2](https://www.kaggle.com/code/zodrak/gca-v9-lumine2-gga-submission-20261215), with internet disabled and the `NvidiaRtxPro6000` machine.
- Kernel version 7 completed its preflight and entered the official `GGAInferenceServer`. It reported `NVIDIA RTX PRO 6000 Blackwell Server Edition`, SM 12.0, and Torch `2.12.0+cu130`. The `/health` response confirmed reasoning enabled, force thinking 10, history rounds 5, action window 60 and max length 32768.
- The SASH environment installed from the attached wheelhouse with `--no-index`. Its checkpoint loaded, and the multimodal unseen-game smoke returned a protocol-valid `sequence` containing a W key press. The official GGA `Agent` accepted it with controller `lumine2`; an episode transition also reached the adapter's session-reset path.
- Packaging regression suite: 20 passed. The full CPython 3.13 SASH lock resolved in a pip offline dry run. Notebook code cells parse. The packager now excludes Kaggle-stripped `dataset-metadata.json`, explicitly pins the CUDA 13.0.88 `nvvm` and `crt` dependencies, and normalizes installed Torch console scripts into valid wheel `.data/scripts` entries. The published bundle's earlier Torch snapshot is repaired by the notebook before pip installation.
- SASH provenance: base commit `5c02a7786ae020e8b7accbd8303d0adf32a446bd`; source-tree SHA-256 `d4ccd5117fad6672db6fea30ba9f1897c1397ea1f86cbeb662bf476e9642c5a9`.
- Kernel version 7 routed every game through standalone Lumine2 and scored 0.038 (submission `59938567`). This submission omitted the four existing starter solvers, which the established Kaggle routing requires.
- Kernel version 8 adds the four specialist routes and the current source overlay; it was queued on Kaggle at the time of this update. The paired competition score is not yet available.
