# GCA V9 Kaggle submission notebook

The notebook `gca-v9-kaggle-submission.ipynb` adapts the Qwen GGA reference
notebook while loading the repository-owned implementation from a source
bundle. It runs `agents.gga_adapter.Agent` through the official GGA inference
server in `submission` routing mode: the four retained starter specialists serve
Asteroid Capitalist, Blarglike, Cavebots and Off Line; unfamiliar games use the
GCA hybrid agent.

The current private bundle is
[`zodrak/gca-v9-offline-source-bundle`](https://www.kaggle.com/datasets/zodrak/gca-v9-offline-source-bundle).
The Kaggle notebook is
[`zodrak/gca-v9-gga-submission-20261206`](https://www.kaggle.com/code/zodrak/gca-v9-gga-submission-20261206).

## Build the offline source and dependency bundle

From the repository root, run:

```bash
.venv/bin/python -m tools.kaggle_bundle build --output .cache/gca-v9-kaggle-bundle
```

The command creates a deterministic `gca-source.zip`, a CPython 3.13 Linux
wheelhouse for the pinned GCA runtime dependencies, a requirements file and an
outer SHA-256 manifest. The source archive records the revision and checksums of
every packaged source/resource file. The bundle is built from the current
working tree, so the manifest marks whether it contained uncommitted changes.
It includes SciPy for the two retained starter specialists that use it. The
official GGA input's Playwright wheel is intentionally preserved so it continues
to match the browser binaries shipped with that runtime.

Upload the output directory as a Kaggle Dataset and attach it to the notebook.
The notebook verifies both manifests and installs dependencies using `pip
--no-index`; it does not fetch source or Python packages at runtime. Kaggle may
expand ZIP inputs into directories, so the loader verifies the expanded source
files against the embedded manifest as well as supporting the original archive
layout. Keep the
dataset version paired with the source revision recorded in the bundle
manifest.

The bundle intentionally excludes benchmark/evaluator code, ABTI tooling, data,
caches, tests, the local official runner checkout and experiment artifacts. The
official GGA competition input supplies its runtime protocol package.

## Model server and role configuration

The reference notebook's model, offline server deployment and separate Python
3.12 SGLang environment are retained. The generated GCA strategic profile and
tactical configuration both use the SGLang endpoint and served model alias, so
only one Qwen3.8-Flash-Next model instance is loaded. Notebook variables and
environment overrides configure strategic thinking and sampling independently
from tactical sampling, response format, visual size, timeout and output budget.

Before starting `GGAInferenceServer`, the notebook waits for SGLang warm-up,
checks `/v1/models` for the configured model identity, and sends an image-based
tactical warm-up request using GCA's configured response mode. Agent source is imported from the unpacked bundle;
the notebook does not copy or redefine the `Agent` implementation.

## Python compatibility

The repository now declares Python 3.13 as its minimum. All 125 Python source
files parse under Python 3.12 and 3.14, and the CPython 3.13-targeted dependency
resolver successfully obtained wheels for the runtime dependencies. Runtime
execution in Kaggle remains to be verified with the attached dataset, official
competition input, GPU model and Kaggle's Python 3.13 kernel. If subsequent
runtime evidence reveals broad Python 3.13 incompatibility, pause and review the
separate Python 3.15 runtime option before making that architectural change.

## Local validation

Focused tests cover source bundle checksums and tampering, model profile
construction, independent strategic parameters, official adapter loading,
specialist route identities and notebook wiring. Mocked inference is used
locally; live Qwen loading and Kaggle competition execution are performed only
inside the submitted notebook runtime.

## Gemma 4 submission variant

The private notebook [`zodrak/gca-v9-gga-submission-gemma4`](https://www.kaggle.com/code/zodrak/gca-v9-gga-submission-gemma4) is a separate V9 variant. It pins Gemma model instance 897258 (`gemma-4-31b-it-qat-w4a16-ct`) and preserves the GCA V9 source revision `3b92a91479df26700916b6002a52ca20a9406653`, submission routing, four specialist routes and capability configuration. The Gemma model is loaded from the Kaggle model input using the starter notebook's 16-thread preloading, BF16 dequantization and CUDA mapping. A local OpenAI-compatible adapter preserves the existing multimodal GCA request and structured response contract. Strategic output remains capped at 2048 tokens; tactical output remains capped at 128 tokens.

The notebook includes in-runtime checks for model identity, multimodal structured inference, tactical response parsing and submission-agent initialization. Its notebook source is mirrored at [`gca-v9-kaggle-submission-gemma4.ipynb`](gca-v9-kaggle-submission-gemma4.ipynb).

The original Gemma notebook run failed before inference because its broad GCA
requirements install replaced Kaggle's preloaded NumPy 2.1.3 and SciPy 1.16.3
with NumPy 2.5.5 and SciPy 1.18.1. Transformers then failed while importing
SciPy (`ImportError: cannot import name '_slice' from numpy._core.umath`). The
revised notebook preserves Kaggle's model/numerical stack, installs only
Playwright, `compressed-tensors` and its required `loguru` logger without
dependency upgrades, installs missing pure-Python GCA helpers only, and imports
the complete model stack before reading the Gemma weights. The first revised
Kaggle run exposed the omitted `loguru` dependency; the next notebook revision
adds it explicitly. Local notebook tests pass; Kaggle execution and competition
scoring remain pending.
