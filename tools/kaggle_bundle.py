"""Build and verify the offline GCA source package used by the Kaggle notebook."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tomllib
import zipfile
from typing import Any, Mapping


_SOURCE_ROOTS = ("agents", "catalog", "env", "gca", "harnesses", "tools")
_ROOT_FILES = ("LICENSE", "README.md", "pyproject.toml", "play.py", "logging_setup.py")
_EXCLUDED_PARTS = {
    ".git", ".cache", ".pytest_cache", "__pycache__", "build", "dist",
    "node_modules", "tests", "data", "results", "official_kaggle_gga",
    "abti", "gga_local_evaluator",
}
_EXCLUDED_FILES = {
    "gca/benchmark.py", "gca/gga_benchmark.py", "gca/gga_official_benchmark.py",
}


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _source_paths(root: Path) -> list[Path]:
    paths: list[Path] = []
    for name in _ROOT_FILES:
        path = root / name
        if path.is_file():
            paths.append(path)
    for name in _SOURCE_ROOTS:
        directory = root / name
        if not directory.is_dir():
            continue
        for path in directory.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(root)
            if any(part in _EXCLUDED_PARTS for part in relative.parts):
                continue
            if relative.as_posix() in _EXCLUDED_FILES:
                continue
            if path.suffix in {".pyc", ".pyo"}:
                continue
            paths.append(path)
    return sorted(set(paths), key=lambda path: path.relative_to(root).as_posix())


def _git_revision(root: Path) -> str:
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def _git_dirty(root: Path) -> bool | None:
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"], cwd=root, check=True,
            capture_output=True, text=True,
        )
        return bool(result.stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        return None


def kaggle_runtime_requirements(pyproject: Path) -> list[str]:
    """Resolve direct GCA requirements plus Kaggle specialists, excluding runner Playwright."""
    project = tomllib.loads(Path(pyproject).read_text(encoding="utf-8"))["project"]
    # The official GGA input supplies its runner-matched Playwright wheel and
    # browser bundle. Reinstalling the project's newer local-browser pin here
    # would make their Chromium versions disagree.
    requirements = [item for item in project["dependencies"]
                    if not item.lower().startswith("playwright==")]
    requirements.extend(project.get("optional-dependencies", {}).get("kaggle", ()))
    return requirements


def build_source_archive(root: Path, destination: Path, *, revision: str | None = None) -> Path:
    """Create a deterministic zip containing runtime source and an internal checksum manifest."""
    root, destination = Path(root).resolve(), Path(destination).resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    records: dict[str, str] = {}
    payloads: dict[str, bytes] = {}
    for source in _source_paths(root):
        name = source.relative_to(root).as_posix()
        data = source.read_bytes()
        records[name] = _sha256(data)
        payloads[f"gca_source/{name}"] = data
    if not records:
        raise ValueError(f"No GCA source files found under {root}")
    manifest = {
        "format": 1,
        "revision": revision or _git_revision(root),
        "working_tree_dirty": _git_dirty(root),
        "files": records,
    }
    payloads["gca_source/BUNDLE-MANIFEST.json"] = (
        json.dumps(manifest, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, data in sorted(payloads.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    temporary.replace(destination)
    return destination


def verify_source_archive(path: Path) -> bool:
    """Validate every file in a source archive against its embedded manifest."""
    with zipfile.ZipFile(path) as archive:
        try:
            manifest = json.loads(archive.read("gca_source/BUNDLE-MANIFEST.json"))
        except (KeyError, json.JSONDecodeError) as exc:
            raise ValueError("source bundle has no valid manifest") from exc
        if manifest.get("format") != 1 or not isinstance(manifest.get("files"), dict):
            raise ValueError("unsupported source bundle manifest")
        expected_members = {f"gca_source/{name}" for name in manifest["files"]}
        expected_members.add("gca_source/BUNDLE-MANIFEST.json")
        if set(archive.namelist()) != expected_members:
            raise ValueError("source bundle has missing or unmanifested members")
        for relative, digest in manifest["files"].items():
            member = PurePosixPath("gca_source") / PurePosixPath(relative)
            if member.is_absolute() or ".." in member.parts:
                raise ValueError(f"unsafe path in source bundle manifest: {relative}")
            try:
                data = archive.read(member.as_posix())
            except KeyError as exc:
                raise ValueError(f"source bundle is missing {relative}") from exc
            if _sha256(data) != digest:
                raise ValueError(f"source bundle checksum mismatch for {relative}")
    return True


def verify_bundle_directory(root: Path) -> dict[str, Any]:
    """Verify all files in a Kaggle Dataset directory and return its manifest."""
    root = Path(root).resolve()
    try:
        manifest = json.loads((root / "gca-kaggle-bundle.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError("Kaggle bundle manifest is missing or invalid") from exc
    if manifest.get("format") != 1 or manifest.get("python") != "3.13":
        raise ValueError("unsupported Kaggle bundle format or Python target")
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("Kaggle bundle manifest has no file checksums")
    for relative, expected in files.items():
        member = PurePosixPath(relative)
        if member.is_absolute() or ".." in member.parts:
            raise ValueError(f"unsafe path in Kaggle bundle manifest: {relative}")
        path = root.joinpath(*member.parts)
        if not path.is_file():
            raise ValueError(f"Kaggle bundle file is missing: {relative}")
        if _sha256(path.read_bytes()) != expected:
            raise ValueError(f"Kaggle bundle checksum mismatch for {relative}")
    source_archive = PurePosixPath(str(manifest.get("source_archive", "")))
    if (source_archive.is_absolute() or ".." in source_archive.parts
            or source_archive.as_posix() not in files):
        raise ValueError("Kaggle bundle does not checksum its source archive")
    return manifest


def validate_served_model(payload: Mapping[str, Any], expected_model: str) -> tuple[str, ...]:
    """Check an OpenAI-compatible `/v1/models` response for the requested alias."""
    rows = payload.get("data", [])
    if not isinstance(rows, list):
        raise ValueError("served model response has invalid data")
    identities = tuple(sorted({
        row.get("id") for row in rows if isinstance(row, Mapping) and isinstance(row.get("id"), str)
    }))
    if expected_model not in identities:
        raise ValueError(f"inference endpoint does not serve {expected_model!r}; models={identities}")
    return identities


def deployment_agent_config(
    *, strategic_profile: str,
    model_alias: str,
    endpoint: str,
    strategic_sampling: Mapping[str, Any] | None = None,
    strategic_thinking: str = "medium",
    tactical_options: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Return V9 submission routing with independently configured shared-model roles."""
    tactical = dict(tactical_options or {})
    return {
        "agent_kind": "hybrid",
        "routing_mode": "submission",
        "model_id": str(strategic_profile),
        "thinking": strategic_thinking,
        "vlm_sampling": dict(strategic_sampling or {}),
        "response_mode": "v8.1b-coaching",
        "objective_reward_mode": "coach",
        "capabilities": {
            "entity_discovery": True,
            "entity_tracking": True,
            "dynamic_cpu_candidates": True,
            "semantic_learning": True,
            "reusable_behaviors": True,
            "productive_persistence": True,
            "mechanics_experiments": True,
            "continuous_capture": True,
            "slow_llm": True,
            "tactical_vlm": True,
        },
        "tactical_config": {
            "enabled": True,
            "model": str(model_alias),
            "endpoint": str(endpoint),
            "timeout_s": 2.5,
            "recommendation_ttl_s": 2.0,
            "max_image_size": [768, 768],
            "response_mode": "structured",
            "adaptive_visual_input": True,
            "max_visual_crops": 4,
            "max_output_tokens": 128,
            "max_candidates": 12,
            "max_recent_actions": 5,
            "max_mechanics": 3,
            "temperature": 0.0,
            "top_p": 1.0,
            "top_k": 1,
            "constrained_decoding": True,
            **tactical,
        },
    }


def write_shared_model_profile(
    path: Path, *, model_alias: str, endpoint: str,
    strategic_max_tokens: int = 2048, strategic_temperature: float = 0.2,
    strategic_top_p: float = 0.95, strategic_top_k: int = 20,
) -> Path:
    """Write the OpenAI-compatible Qwen profile shared by GCA strategic inference."""
    import yaml

    profile = {
        "model_name": "kaggle-qwen38-flashnext",
        "backend": "http_chat",
        "codec": "qwen",
        "model": model_alias,
        "base_url": endpoint.rstrip("/"),
        "max_tokens": int(strategic_max_tokens),
        "context_capacity": 65536,
        "request_timeout": 180.0,
        "image_detail": "auto",
        "request_options": {
            "temperature": float(strategic_temperature),
            "top_p": float(strategic_top_p),
            "top_k": int(strategic_top_k),
        },
        "thinking": {
            "medium": {"chat_template_kwargs": {"enable_thinking": True}},
            "off": {"chat_template_kwargs": {"enable_thinking": False}},
        },
    }
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(profile, sort_keys=False), encoding="utf-8")
    return path


def _build(args: argparse.Namespace) -> None:
    root, output = Path(args.root).resolve(), Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    archive = build_source_archive(root, output / "gca-source.zip")
    verify_source_archive(archive)
    requirements = kaggle_runtime_requirements(root / "pyproject.toml")
    requirement_file = output / "requirements-py313.lock.txt"
    requirement_file.write_text("\n".join(requirements) + "\n", encoding="utf-8")
    wheels = output / "wheels"
    wheels.mkdir(exist_ok=True)
    for stale_wheel in wheels.glob("*.whl"):
        stale_wheel.unlink()
    command = [
        sys.executable, "-m", "pip", "download", "--only-binary=:all:",
        "--dest", str(wheels), "--python-version", "3.13", "--implementation", "cp",
        "--abi", "cp313", "--abi", "abi3", "--abi", "none",
        "--platform", "manylinux_2_28_x86_64", "--platform", "manylinux_2_27_x86_64",
        "--platform", "manylinux_2_17_x86_64", "--platform", "manylinux2014_x86_64",
        "--platform", "any",
        "-r", str(requirement_file),
    ]
    subprocess.run(command, check=True)
    manifest: dict[str, Any] = {
        "format": 1,
        "python": "3.13",
        "source_revision": _git_revision(root),
        "source_working_tree_dirty": _git_dirty(root),
        "source_archive": archive.name,
        "files": {},
    }
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "gca-kaggle-bundle.json":
            relative = path.relative_to(output).as_posix()
            manifest["files"][relative] = _sha256(path.read_bytes())
    (output / "gca-kaggle-bundle.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    build = sub.add_parser("build", help="build an offline CPython 3.13 Kaggle Dataset folder")
    build.add_argument("--root", default=".")
    build.add_argument("--output", default=".cache/gca-kaggle-bundle")
    build.set_defaults(function=_build)
    args = parser.parse_args(argv)
    args.function(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

