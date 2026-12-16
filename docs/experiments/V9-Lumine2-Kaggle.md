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

Defaults reproduce the latest retained 300-second SASH configuration: reasoning enabled, forced thinking level 10, five history rounds, action window 60, maximum generation length 32768, and the current enabled Blackwell kernel flags. These are notebook variables. Startup and model-load checks are bounded and report server logs on failure. The four specialist modules are byte-for-byte copies of the corresponding `docs/gga-starter.ipynb` source cells. `SubmissionAgent` preserves starter game routing, `force_general`, episode detection, specialist initialization, direct action return and five-step-exception fallback conditions. It sends the same failed observation to the current GGA adapter configured as `lumine2-cpu`; after five specialist step failures it uses that adapter for the rest of the episode. All other games use the same CPU-enabled adapter. Its prompts come from each episode's public game ID, title, description and controls. The current source overlay includes `agents/gga_adapter.py` and `agents/lumine2_cpu.py`; the offline dependency bundle already pins SciPy 1.18.1 for the starter solvers.

## Validation status

- Published Kaggle inputs: offline runtime bundle version 9, Lumine2-EN model version 1, and the current GCA agent source overlay. The submission kernel is [GCA V9 Lumine2](https://www.kaggle.com/code/zodrak/gca-v9-lumine2-gga-submission-20261215), with internet disabled and the `NvidiaRtxPro6000` machine.
- Kernel version 7 completed its preflight and entered the official `GGAInferenceServer`. It reported `NVIDIA RTX PRO 6000 Blackwell Server Edition`, SM 12.0, and Torch `2.12.0+cu130`. The `/health` response confirmed reasoning enabled, force thinking 10, history rounds 5, action window 60 and max length 32768.
- The SASH environment installed from the attached wheelhouse with `--no-index`. Its checkpoint loaded, and the multimodal unseen-game smoke returned a protocol-valid `sequence` containing a W key press. The official GGA `Agent` accepted it with controller `lumine2`; an episode transition also reached the adapter's session-reset path.
- Packaging regression suite: 20 passed. The full CPython 3.13 SASH lock resolved in a pip offline dry run. Notebook code cells parse. The packager now excludes Kaggle-stripped `dataset-metadata.json`, explicitly pins the CUDA 13.0.88 `nvvm` and `crt` dependencies, and normalizes installed Torch console scripts into valid wheel `.data/scripts` entries. The published bundle's earlier Torch snapshot is repaired by the notebook before pip installation.
- SASH provenance: base commit `5c02a7786ae020e8b7accbd8303d0adf32a446bd`; source-tree SHA-256 `d4ccd5117fad6672db6fea30ba9f1897c1397ea1f86cbeb662bf476e9642c5a9`.
- Kernel version 7 routed every game through standalone Lumine2 and scored 0.038 (submission `59938567`).
- Kernel version 8 restored the four specialist routes but used standalone Lumine2 for the remaining games. It scored 0.142 (submission `59957771`).
- Score baseline requested for this comparison: GGA Starter V2, 0.293. The version 8 result was 0.151 below that baseline.
- The next version uses the exact starter specialist implementations and routing, with `lumine2-cpu` for all other games and the starter's five-failure fallback path. Its gameplay score remains unvalidated until the corresponding competition submission is scored.
