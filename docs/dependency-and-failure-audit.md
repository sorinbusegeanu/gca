# Dependency and failure-path audit

## Runtime dependency findings

The local package manifest and `uv.lock` are the source of truth for normal GCA
installs. The Windows Python 3.15 requirements lock includes the project and
explicit runtime pins. The V9 Kaggle bundle builds a Python 3.13 offline wheel
set from the same project dependencies; the official GGA checkout and generated
controller Docker image remain separately pinned runtime environments.

SciPy was previously declared only in the `kaggle` optional extra. That was
insufficient for the submission notebook: its offline install step installed
only `filelock` and `colorlog`, while the four starter specialist factories are
lazy imports. The preflight checked the routing table without importing those
factories. Consequently an image missing SciPy passed setup and failed only
when Asteroid Capitalist or Cavebots instantiated its specialist (`scipy.ndimage`).
SciPy is now a pinned base dependency, included in the Kaggle wheel bundle and
installed offline by the notebook when absent. Notebook preflight imports every
specialist factory before model loading. A compatibility `kaggle` extra remains.

Other dependency findings:

- NumPy and headless OpenCV are required runtime dependencies and are pinned in
  `pyproject.toml`, `uv.lock`, and the Windows environment lock.
- UnityPy is used only by Unity asset inspection and is now declared under the
  `unity-assets` extra with an actionable optional-feature boundary.
- Generated controllers run in a separate Docker image with its own pinned
  Pillow, NumPy and OpenCV set; this environment is not satisfied by host
  dependencies.
- The official GGA runtime/playwright environment is provisioned and pinned by
  `gca/gga_official_benchmark.py`, separately from the host package lock.

## Failure paths corrected

- Episode activation, specialist import/execution, action fallback, candidate
  attribution and adapter shutdown failures now emit logs and critical trace
  events, including when CPU fallback lets the episode continue.
- Pending async loop, spatial worker, tactical request and recorder task failures
  are harvested and reported. Late tactical transport errors are retained when
  a request has already timed out.
- Macro action exceptions now terminate as `execution_failed`; previously the
  finalizer could label a failed action sequence as completed. Input cleanup is
  still attempted and failures are logged.
- Trace persistence, optional OCR, entity detection, visual difference/capture,
  episode rendering and benchmark cleanup failures now have explicit diagnostics.
- A full-suite regression exposed objective validation feedback placed after an
  early return. It is now attached before returning the initialization request.

Expected cancellation, already-absent files/processes, and best-effort cleanup
remain non-fatal. Those cases are distinguished from operational failures; a
cleanup error is logged or stored in trace/runtime metrics rather than silently
changing gameplay behavior.

## Validation

The dependency manifest test, Kaggle bundle/notebook tests, adapter, macro,
spatial, tactical and V8.1 request-context regression tests cover the corrected
paths. The project lock is checked with `uv lock --check`; installed package
consistency is checked with `pip check`. No Kaggle kernel execution or submission
was performed as part of this audit.
