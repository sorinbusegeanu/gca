"""Resolve and load the pinned official Kaggle GGA runtime checkout.

The competition runtime is distributed as a Kaggle input rather than a PyPI
package.  Local benchmarks use the same runtime source tree; no protocol shim or
replacement Game implementation is provided here.
"""

from __future__ import annotations

import importlib
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType


PINNED_HARNESS_COMMIT = "5069720c6bd5b522081fedc2257be4952b14ae92"
PINNED_PROTOCOL_API_VERSION = "1.3"
PINNED_HARNESS_DESCRIBE = "v0.1.3-266-g5069720"
DEFAULT_RUNTIME_DIRECTORY = "official_kaggle_gga"


@dataclass(frozen=True, slots=True)
class OfficialGGARuntime:
    root: Path
    harness_commit: str
    harness_describe: str
    protocol_api_version: str
    protocol_module: Path
    game_module: Path
    runner_module: Path
    scoring_module: Path
    protocol: ModuleType | None = None

    @property
    def identity(self) -> dict[str, str]:
        return {
            "name": "official-kaggle-gga",
            "harness_commit": self.harness_commit,
            "harness_describe": self.harness_describe,
            "protocol_api_version": self.protocol_api_version,
        }

    def activate(self) -> "OfficialGGARuntime":
        """Make the official checkout importable and return its protocol module."""
        root = str(self.root)
        if root not in sys.path:
            sys.path.insert(0, root)
        module = sys.modules.get("gga.protocol")
        if module is not None:
            loaded_from = Path(getattr(module, "__file__", "")).resolve()
            if loaded_from != self.protocol_module.resolve():
                raise RuntimeError(
                    f"another GGA protocol is already imported from {loaded_from}; "
                    f"expected {self.protocol_module}"
                )
        else:
            module = importlib.import_module("gga.protocol")
        actual_api = str(getattr(module, "API_VERSION", ""))
        if actual_api != self.protocol_api_version:
            raise RuntimeError(
                f"loaded official GGA protocol API {actual_api!r}; "
                f"expected {self.protocol_api_version!r}"
            )
        object.__setattr__(self, "protocol", module)
        return self

    def import_module(self, dotted_name: str) -> ModuleType:
        self.activate()
        return importlib.import_module(dotted_name)


def _candidate_roots(project_root: Path) -> list[Path]:
    candidates: list[Path] = []
    configured = os.environ.get("GCA_GGA_RUNTIME_PATH")
    if configured:
        candidates.append(Path(configured).expanduser())
    candidates.append(project_root / DEFAULT_RUNTIME_DIRECTORY)
    # Kaggle competition inputs can mount the same checkout at either a named
    # competition directory or directly under /kaggle/input.
    for parent in (Path("/kaggle/input/competitions/generalist-gaming-agent"),
                   Path("/kaggle/input/generalist-gaming-agent")):
        candidates.append(parent)
        candidates.append(parent / DEFAULT_RUNTIME_DIRECTORY)
    return list(dict.fromkeys(path.resolve() for path in candidates))


def discover_official_gga_runtime(*, project_root: Path | None = None) -> OfficialGGARuntime:
    """Find the official runtime and fail closed on API/revision drift."""
    project_root = (project_root or Path(__file__).resolve().parents[1]).resolve()
    manifest_path = project_root / "catalog" / "gga_runtime.json"
    manifest = (json.loads(manifest_path.read_text(encoding="utf-8"))
                if manifest_path.is_file() else {})
    expected_commit = str(manifest.get("harness_commit") or PINNED_HARNESS_COMMIT)
    expected_api = str(manifest.get("protocol_api_version") or PINNED_PROTOCOL_API_VERSION)
    candidates = _candidate_roots(project_root)
    root = next((path for path in candidates
                 if (path / "gga" / "protocol.py").is_file()
                 and (path / "gga" / "game.py").is_file()), None)
    if root is None:
        places = ", ".join(str(path) for path in candidates)
        raise FileNotFoundError(
            "Official GGA runtime not found. Set GCA_GGA_RUNTIME_PATH to the "
            f"competition runtime checkout. Checked: {places}"
        )

    provenance_path = root / "dataset_provenance.json"
    if not provenance_path.is_file():
        raise FileNotFoundError(f"Official GGA provenance file is missing: {provenance_path}")
    provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
    actual_commit = str(provenance.get("harness_commit") or "")
    if actual_commit != expected_commit or provenance.get("harness_dirty") is not False:
        raise ValueError(
            "Official GGA runtime revision mismatch: expected clean commit "
            f"{expected_commit}, found {actual_commit or 'unknown'} "
            f"(dirty={provenance.get('harness_dirty')!r})"
        )

    protocol_path = root / "gga" / "protocol.py"
    # Read API_VERSION without importing before the runtime root is activated.
    source = protocol_path.read_text(encoding="utf-8")
    marker = 'API_VERSION = "'
    offset = source.find(marker)
    if offset < 0:
        raise ValueError(f"Official GGA protocol has no API_VERSION declaration: {protocol_path}")
    start = offset + len(marker)
    end = source.find('"', start)
    actual_api = source[start:end] if end >= 0 else ""
    if actual_api != expected_api:
        raise ValueError(
            f"Official GGA protocol API mismatch: expected {expected_api}, "
            f"found {actual_api or 'unknown'}"
        )

    return OfficialGGARuntime(
        root=root,
        harness_commit=actual_commit,
        harness_describe=str(provenance.get("harness_describe") or ""),
        protocol_api_version=actual_api,
        protocol_module=protocol_path,
        game_module=root / "gga" / "game.py",
        runner_module=root / "gga" / "runner.py",
        scoring_module=root / "gga" / "scoring.py",
    )


__all__ = [
    "OfficialGGARuntime",
    "PINNED_HARNESS_COMMIT",
    "PINNED_HARNESS_DESCRIBE",
    "PINNED_PROTOCOL_API_VERSION",
    "discover_official_gga_runtime",
]
