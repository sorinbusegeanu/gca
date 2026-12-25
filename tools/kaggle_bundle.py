"""Build and verify the offline GCA source package used by the Kaggle notebook."""
from __future__ import annotations

import ast
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import os
import shutil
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
_LUMINE_EXCLUDED_PARTS = {
    ".git", ".venv", ".venv-windows", ".install-cache", "__pycache__",
    ".pytest_cache", "build", "dist", "tests",
}
_LUMINE_REQUIRED_CUDA_PACKAGES = (
    "nvidia-cuda-nvcc==13.0.88",
    "nvidia-cuda-cccl==13.0.85",
    # nvcc declares this dependency without a version. Pin and bundle it so
    # Kaggle's --no-index install never attempts an online resolver fallback.
    "nvidia-cuda-crt==13.0.88",
    "nvidia-nvvm==13.0.88",
)
_LUMINE_PYTHON_ARCHIVE = "cpython-3.13.14+20260610-x86_64-unknown-linux-gnu-install_only.tar.gz.bin"
_LUMINE_PYTHON_URL = (
    "https://github.com/astral-sh/python-build-standalone/releases/download/20260610/"
    "cpython-3.13.14%2B20260610-x86_64-unknown-linux-gnu-install_only.tar.gz"
)
_LUMINE_PYTHON_SHA256 = "31ebbb024fecb446d7f25a5b59ca1d4955597ca3f5b4b76f55b30a8987eb61c9"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _canonical_package_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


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


def _bundle_payload_paths(output: Path) -> list[Path]:
    """List payload files, excluding metadata Kaggle strips from dataset inputs."""
    ignored_names = {"gca-kaggle-bundle.json", "dataset-metadata.json"}
    return sorted(path for path in Path(output).rglob("*")
                  if path.is_file() and path.name not in ignored_names)


def kaggle_runtime_requirements(pyproject: Path) -> list[str]:
    """Resolve direct GCA requirements, excluding runner-provided Playwright."""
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


def build_gcastarter_source_dataset(root: Path, destination: Path, *,
                                    dataset_id: str) -> dict[str, Any]:
    """Build a Kaggle-uploadable source-only dataset for the active GCA Starter.

    Keeping this separate from the model/dependency wheelhouse lets a notebook
    remain pinned to one dataset slug while its code input advances by dataset
    version. The manifest identifies both the Starter release and exact source
    tree included in the archive.
    """
    root, destination = Path(root).resolve(), Path(destination).resolve()
    if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_-]+", dataset_id):
        raise ValueError(f"invalid Kaggle dataset ID: {dataset_id!r}")
    version_source = root / "tools" / "gcastarter.py"
    if not version_source.is_file():
        raise ValueError(f"GCA Starter version source is missing: {version_source}")
    tree = ast.parse(version_source.read_text(encoding="utf-8"), filename=str(version_source))
    version_values: dict[str, str] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {"VERSION", "BENCHMARK_VERSION"}:
                    value = ast.literal_eval(node.value)
                    if isinstance(value, str):
                        version_values[target.id] = value
    starter_version = version_values.get("VERSION")
    benchmark_version = version_values.get("BENCHMARK_VERSION")
    if not starter_version or not benchmark_version:
        raise ValueError("tools/gcastarter.py does not declare both release version constants")

    destination.mkdir(parents=True, exist_ok=True)
    archive_path = destination / "gcastarter-source.zip"
    build_source_archive(root, archive_path)
    verify_source_archive(archive_path)
    with zipfile.ZipFile(archive_path) as archive:
        embedded = json.loads(archive.read("gca_source/BUNDLE-MANIFEST.json"))
    records = embedded["files"]
    tree_payload = "".join(f"{name}\0{digest}\n" for name, digest in sorted(records.items()))
    manifest = {
        "format": 1,
        "dataset_id": dataset_id,
        "gcastarter_version": starter_version,
        "benchmark_version": benchmark_version,
        "source_revision": embedded["revision"],
        "source_working_tree_dirty": embedded.get("working_tree_dirty"),
        "source_tree_sha256": _sha256(tree_payload.encode("utf-8")),
        "source_archive": archive_path.name,
        "source_archive_sha256": _sha256_file(archive_path),
        "source_file_count": len(records),
    }
    (destination / "gcastarter-source-manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    title = f"GCA Starter {starter_version} Source"
    dataset_slug = dataset_id.split("/", 1)[1]
    metadata = {"title": title, "id": dataset_id, "licenses": [{"name": "apache-2.0"}]}
    metadata_text = json.dumps(metadata, indent=2) + "\n"
    # `datasets create` expects the singular filename while `datasets version`
    # currently reads the plural spelling. Keep both identical for repeatable updates.
    for metadata_name in ("dataset-metadata.json", "datasets-metadata.json"):
        (destination / metadata_name).write_text(metadata_text, encoding="utf-8")
    (destination / "README.md").write_text(
        f"# {title}\n\n"
        f"This source-only Kaggle dataset packages `{benchmark_version}` from the GCA working tree.\n"
        "The archive carries an internal file checksum manifest; the adjacent dataset manifest\n"
        "records the release, base Git revision, dirty-tree state, complete source-tree hash,\n"
        "and archive checksum. Qwen4 weights and Python/CUDA dependencies, PP-OCR model\n"
        "weights, and the Paddle runtime remain in separately versioned Kaggle inputs.\n\n"
        "To update code without editing the notebook, rebuild this folder with\n"
        f"`build_gcastarter_source_dataset(Path('.'), output, dataset_id='{dataset_id}')`\n"
        "and publish it as a new version of this same Kaggle dataset. The notebook resolves\n"
        f"the attached `{dataset_slug}` input and validates its manifest at startup.\n",
        encoding="utf-8")
    return manifest


def _lumine_server_paths(root: Path) -> list[Path]:
    root = Path(root).resolve()
    paths = []
    for top in ("LICENSE", "pyproject.toml", "README.md", "start.sh"):
        path = root / top
        if path.is_file():
            paths.append(path)
    source = root / "sash"
    if source.is_dir():
        for path in source.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(root)
            if any(part in _LUMINE_EXCLUDED_PARTS for part in relative.parts):
                continue
            if path.suffix in {".pyc", ".pyo"}:
                continue
            paths.append(path)
    return sorted(set(paths), key=lambda path: path.relative_to(root).as_posix())


def _lumine_tree_hash(files: Mapping[str, str]) -> str:
    payload = "".join(f"{name}\0{digest}\n" for name, digest in sorted(files.items()))
    return _sha256(payload.encode("utf-8"))


def build_lumine2_server_archive(
    root: Path, destination: Path, *, base_revision: str | None = None,
) -> Path:
    """Snapshot the current SASH server source and attest its exact included tree."""
    root, destination = Path(root).resolve(), Path(destination).resolve()
    payloads: dict[str, bytes] = {}
    files: dict[str, str] = {}
    for source in _lumine_server_paths(root):
        relative = source.relative_to(root).as_posix()
        data = source.read_bytes()
        files[relative] = _sha256(data)
        payloads[f"lumine2_server/{relative}"] = data
    if "pyproject.toml" not in files or not any(name.startswith("sash/") for name in files):
        raise ValueError(f"{root} is not a SASH server source tree")
    manifest = {
        "format": 1,
        "base_revision": base_revision or _git_revision(root),
        "source_tree_sha256": _lumine_tree_hash(files),
        "files": files,
    }
    payloads["lumine2_server/BUNDLE-MANIFEST.json"] = (
        json.dumps(manifest, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, data in sorted(payloads.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    temporary.replace(destination)
    return destination


def verify_lumine2_server_archive(path: Path) -> dict[str, Any]:
    """Validate the SASH snapshot paths, contents, and deterministic tree hash."""
    with zipfile.ZipFile(path) as archive:
        try:
            manifest = json.loads(archive.read("lumine2_server/BUNDLE-MANIFEST.json"))
        except (KeyError, json.JSONDecodeError) as exc:
            raise ValueError("Lumine2 server archive has no valid manifest") from exc
        if manifest.get("format") != 1 or not isinstance(manifest.get("files"), dict):
            raise ValueError("unsupported Lumine2 server archive manifest")
        expected = {f"lumine2_server/{name}" for name in manifest["files"]}
        expected.add("lumine2_server/BUNDLE-MANIFEST.json")
        if set(archive.namelist()) != expected:
            raise ValueError("Lumine2 server archive has missing or unmanifested members")
        for relative, digest in manifest["files"].items():
            member = PurePosixPath(relative)
            if member.is_absolute() or ".." in member.parts:
                raise ValueError(f"unsafe path in Lumine2 server manifest: {relative}")
            try:
                data = archive.read((PurePosixPath("lumine2_server") / member).as_posix())
            except KeyError as exc:
                raise ValueError(f"Lumine2 server archive is missing {relative}") from exc
            if _sha256(data) != digest:
                raise ValueError(f"Lumine2 server checksum mismatch for {relative}")
        if _lumine_tree_hash(manifest["files"]) != manifest.get("source_tree_sha256"):
            raise ValueError("Lumine2 server source tree hash mismatch")
        return manifest


def pinned_lumine2_runtime_requirements(freeze_output: str) -> list[str]:
    """Normalize the tested server venv freeze into an offline Python 3.13 lock."""
    requirements: dict[str, str] = {}
    for raw in freeze_output.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "-e ", "--")) or " @ " in line:
            continue
        match = re.match(r"^([A-Za-z0-9_.-]+)==([^=]+)$", line)
        if not match:
            raise ValueError(f"Lumine2 runtime dependency is not pinned: {line}")
        name = re.sub(r"[-_.]+", "-", match.group(1)).lower()
        if name in {"gca", "sash"}:
            continue
        requirements[name] = line
    torch = requirements.get("torch", "")
    torchvision = requirements.get("torchvision", "")
    if "+cu130" not in torch or "+cu130" not in torchvision:
        raise ValueError("Lumine2 offline runtime requires the tested CUDA 13.0 PyTorch wheels")
    if requirements.get("triton") != "triton==3.7.0":
        raise ValueError("Lumine2 offline runtime requires the tested Triton 3.7.0 pin")
    for requirement in _LUMINE_REQUIRED_CUDA_PACKAGES:
        name = requirement.split("==", 1)[0]
        requirements[re.sub(r"[-_.]+", "-", name).lower()] = requirement
    return [requirements[name] for name in sorted(requirements)]


def prepare_lumine2_model_input(
    checkpoint: Path, destination: Path, *, owner_slug: str = "zodrak",
    model_slug: str = "lumine2-en",
) -> Path:
    """Stage a versioned Kaggle Transformers model input without modifying weights."""
    checkpoint, destination = Path(checkpoint).resolve(), Path(destination).resolve()
    if not (checkpoint / "config.json").is_file() or not list(checkpoint.glob("*.safetensors")):
        raise ValueError(f"Lumine2 checkpoint is incomplete: {checkpoint}")
    if destination.exists() and any(destination.iterdir()):
        raise FileExistsError(f"Kaggle model staging directory is not empty: {destination}")
    destination.mkdir(parents=True, exist_ok=True)
    records: dict[str, dict[str, Any]] = {}
    for source in sorted(path for path in checkpoint.rglob("*") if path.is_file()):
        relative = source.relative_to(checkpoint).as_posix()
        if any(part in {".git", ".cache", "__pycache__"} for part in PurePosixPath(relative).parts):
            continue
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(source, target)
        except OSError:
            shutil.copy2(source, target)
        digest = hashlib.sha256()
        with target.open("rb") as stream:
            for chunk in iter(lambda: stream.read(8 * 1024 * 1024), b""):
                digest.update(chunk)
        records[relative] = {"size_bytes": target.stat().st_size, "sha256": digest.hexdigest()}
    if "model.safetensors.index.json" not in records:
        raise ValueError("Lumine2 checkpoint has no model.safetensors.index.json")
    model_metadata = {
        "ownerSlug": owner_slug,
        "title": "Lumine2-EN",
        "slug": model_slug,
        "subtitle": "English Lumine2 checkpoint for offline SASH inference",
        "isPrivate": True,
        "licenseName": "Apache 2.0",
        "description": (
            "LumineResearch/Lumine2-EN checkpoint staged as a separate Kaggle Model input. "
            "The GCA submission notebook runs all inference offline with the SASH server."
        ),
        "provenanceSources": "https://huggingface.co/LumineResearch/Lumine2-EN",
    }
    instance_metadata = {
        "ownerSlug": owner_slug,
        "modelSlug": model_slug,
        "instanceSlug": "default",
        "framework": "transformers",
        "overview": "Original Lumine2-EN Transformers checkpoint, staged without weight conversion.",
        "usage": "Load the mounted directory with the bundled Lumine2 SASH server.",
        "licenseName": "Apache 2.0",
        "fineTunable": False,
        "trainingData": ["https://huggingface.co/LumineResearch/Lumine2-EN"],
        "modelInstanceType": "ExternalVariant",
        "baseModelInstance": "",
        "externalBaseModelUrl": "https://huggingface.co/LumineResearch/Lumine2-EN",
    }
    (destination / "model-metadata.json").write_text(
        json.dumps(model_metadata, indent=2) + "\n", encoding="utf-8")
    (destination / "model-instance-metadata.json").write_text(
        json.dumps(instance_metadata, indent=2) + "\n", encoding="utf-8")
    (destination / "LUMINE2-INPUT-MANIFEST.json").write_text(
        json.dumps({"format": 1, "source": "LumineResearch/Lumine2-EN",
                    "model": f"{owner_slug}/{model_slug}",
                    "files": records}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return destination


def _snapshot_wheel_filename(name: str, version: str, tags: list[str]) -> str:
    """Build a wheel filename from its three correctly separated tag components."""
    parsed_tags = [tag.split("-") for tag in tags]
    if not parsed_tags or any(len(tag) != 3 or any(not part for part in tag)
                              for tag in parsed_tags):
        raise ValueError(f"Invalid wheel compatibility tags: {tags!r}")
    python_tags = sorted({tag[0] for tag in parsed_tags})
    abi_tags = sorted({tag[1] for tag in parsed_tags})
    platform_tags = sorted({tag[2] for tag in parsed_tags})
    distribution = re.sub(r"[-_.]+", "_", name)
    safe_version = version.replace("-", "_")
    compressed_tags = "-".join((".".join(python_tags), ".".join(abi_tags),
                                 ".".join(platform_tags)))
    return f"{distribution}-{safe_version}-{compressed_tags}.whl"


def _validate_wheel_filename(filename: str) -> None:
    """Reject wheel names whose distribution/version/tag fields are malformed."""
    if not filename.endswith(".whl") or len(filename[:-4].split("-")) not in (5, 6):
        raise ValueError(f"Invalid wheel filename: {filename}")


def _snapshot_wheel_member(distribution: str, version: str, member: PurePosixPath) -> PurePosixPath:
    """Map installed console scripts into a wheel's .data/scripts area safely."""
    member = PurePosixPath(member)
    if member.is_absolute():
        raise ValueError(f"Absolute path in installed wheel snapshot: {member}")
    if ".." not in member.parts:
        return member
    if (len(member.parts) == 5 and member.parts[:4] == ("..", "..", "..", "bin")
            and member.parts[4] not in {"", ".", ".."}):
        safe_distribution = re.sub(r"[-_.]+", "_", distribution)
        safe_version = version.replace("-", "_")
        return PurePosixPath(
            f"{safe_distribution}-{safe_version}.data/scripts/{member.parts[4]}"
        )
    raise ValueError(f"Unsupported traversal in installed wheel snapshot: {member}")


def _snapshot_installed_wheel(python: Path, package: str, wheelhouse: Path) -> Path:
    """Repackage an installed, tested binary distribution when its wheel was delisted upstream."""
    script = r'''
import importlib.metadata as metadata
import base64
import csv
import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath
from tools.kaggle_bundle import _snapshot_wheel_filename, _snapshot_wheel_member

name, output = sys.argv[1], Path(sys.argv[2])
dist = metadata.distribution(name)
wheel_text = dist.read_text("WHEEL")
tags = re.findall(r"^Tag: (.+)$", wheel_text, re.MULTILINE)
if not tags:
    raise SystemExit(f"No wheel compatibility tags recorded for {name}")
filename = _snapshot_wheel_filename(dist.metadata["Name"], dist.version, tags)
destination = output / filename
files = sorted((item for item in (dist.files or ()) if not any(
    part == "__pycache__" or part.endswith(".pyc") for part in item.parts)), key=str)
payload = {}
record_path = None
for item in files:
    source = Path(dist.locate_file(item))
    if not source.is_file():
        continue
    member = _snapshot_wheel_member(dist.metadata["Name"], dist.version,
                                    PurePosixPath(item.as_posix()))
    if member.name == "RECORD" and member.parent.name.endswith(".dist-info"):
        record_path = member
        continue
    payload[member.as_posix()] = source.read_bytes()
if record_path is None:
    raise SystemExit(f"No RECORD found while snapshotting {name}")
record = io.StringIO(newline="")
writer = csv.writer(record, lineterminator="\n")
for member, data in sorted(payload.items()):
    digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
    writer.writerow((member, "sha256=" + digest, len(data)))
writer.writerow((record_path.as_posix(), "", ""))
payload[record_path.as_posix()] = record.getvalue().encode()
with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_STORED) as archive:
    for member, data in sorted(payload.items()):
        info = zipfile.ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED
        info.external_attr = 0o100644 << 16
        archive.writestr(info, data)
with zipfile.ZipFile(destination) as archive:
    bad = archive.testzip()
    if bad:
        raise SystemExit(f"Invalid packaged wheel member: {bad}")
print(destination)
'''
    result = subprocess.run(
        [str(python), "-c", script, package, str(wheelhouse)],
        check=True, capture_output=True, text=True,
        env={**os.environ, "PYTHONPATH": os.pathsep.join(filter(None, (
            str(Path(__file__).resolve().parents[1]), os.environ.get("PYTHONPATH", ""),
        )))},
    )
    return Path(result.stdout.strip())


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
        if _sha256_file(path) != expected:
            raise ValueError(f"Kaggle bundle checksum mismatch for {relative}")
    source_archive = PurePosixPath(str(manifest.get("source_archive", "")))
    if (source_archive.is_absolute() or ".." in source_archive.parts
            or source_archive.as_posix() not in files):
        raise ValueError("Kaggle bundle does not checksum its source archive")
    lumine = manifest.get("lumine2")
    if lumine is not None:
        if not isinstance(lumine, dict) or lumine.get("python") != "3.13":
            raise ValueError("unsupported Lumine2 bundle metadata")
        for key in ("source_archive", "requirements", "python_runtime"):
            member = PurePosixPath(str(lumine.get(key, "")))
            if member.is_absolute() or ".." in member.parts or member.as_posix() not in files:
                raise ValueError(f"Lumine2 bundle does not checksum its {key}")
        wheelhouse = PurePosixPath(str(lumine.get("wheelhouse", "")))
        if (wheelhouse.is_absolute() or ".." in wheelhouse.parts
                or not any(name.startswith(wheelhouse.as_posix().rstrip("/") + "/") for name in files)):
            raise ValueError("Lumine2 bundle does not checksum its wheelhouse")
        if not lumine.get("wheel_files"):
            raise ValueError("Lumine2 bundle has no offline dependency wheels")
        for wheel in lumine["wheel_files"]:
            if wheel not in files or not wheel.startswith(str(lumine["wheelhouse"]).rstrip("/") + "/"):
                raise ValueError(f"Lumine2 dependency wheel is absent from bundle: {wheel}")
            _validate_wheel_filename(PurePosixPath(wheel).name)
        if files.get(lumine["python_runtime"]) != lumine.get("python_runtime_sha256"):
            raise ValueError("Lumine2 standalone Python checksum does not match its bundle manifest")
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
    """Return the GCA agent configuration with independently set shared-model roles."""
    tactical = dict(tactical_options or {})
    return {
        "agent_kind": "hybrid",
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


def _build_lumine2_bundle(output: Path, *, server_root: Path,
                          server_python: Path) -> dict[str, Any]:
    server_root, server_python = Path(server_root).resolve(), Path(server_python).absolute()
    if not server_python.is_file():
        raise FileNotFoundError(f"Lumine2 tested Python environment not found: {server_python}")
    py_version = subprocess.run(
        [str(server_python), "-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    if py_version != "3.13":
        raise ValueError(f"Lumine2 Kaggle bundle targets Python 3.13; source environment is {py_version}")
    base_revision = _git_revision(server_root)
    source_archive = output / "lumine2" / "lumine2-server.zip"
    build_lumine2_server_archive(server_root, source_archive, base_revision=base_revision)
    source_manifest = verify_lumine2_server_archive(source_archive)

    python_archive = output / "lumine2" / "python" / _LUMINE_PYTHON_ARCHIVE
    python_archive.parent.mkdir(parents=True, exist_ok=True)
    if not python_archive.is_file():
        from urllib.request import urlretrieve
        urlretrieve(_LUMINE_PYTHON_URL, python_archive)
    if _sha256_file(python_archive) != _LUMINE_PYTHON_SHA256:
        raise ValueError("Pinned standalone CPython 3.13 archive checksum mismatch")

    freeze = subprocess.run(
        [str(server_python), "-m", "pip", "freeze", "--all"],
        check=True, capture_output=True, text=True,
    ).stdout
    requirements = pinned_lumine2_runtime_requirements(freeze)
    requirement_path = output / "lumine2" / "requirements-py313.lock.txt"
    requirement_path.write_text("\n".join(requirements) + "\n", encoding="utf-8")

    wheelhouse = output / "lumine2" / "wheels"
    wheelhouse.mkdir(parents=True, exist_ok=True)
    for old in wheelhouse.iterdir():
        if old.is_file():
            old.unlink()
    wheel_platforms = [
        "manylinux_2_28_x86_64", "manylinux_2_27_x86_64", "manylinux_2_17_x86_64",
        "manylinux2014_x86_64", "any",
    ]
    local_binary_packages = {"torch", "torchvision", "flash-attn", "causal-conv1d"}
    download_requirements = [line for line in requirements
                             if _canonical_package_name(line.split("==", 1)[0])
                             not in local_binary_packages]
    download_lock = output / "lumine2" / "requirements-wheel-download.txt"
    command = [
        str(server_python), "-m", "pip", "download", "--no-deps",
        "--dest", str(wheelhouse), "--python-version", "3.13",
        "--implementation", "cp", "--abi", "cp313", "--abi", "abi3", "--abi", "none",
        "--only-binary=:all:",
    ]
    for platform in wheel_platforms:
        command.extend(("--platform", platform))
    command.extend((
        "--index-url", "https://download.pytorch.org/whl/cu130",
        "--extra-index-url", "https://pypi.org/simple",
    ))
    # Some CUDA wheels are delisted or provided only by vendor indexes. If the
    # tested venv has one installed but no public wheel resolves, snapshot that
    # exact binary from the venv rather than relaxing the version pin.
    snapshot_packages = set(local_binary_packages)
    remaining = list(download_requirements)
    for _ in range(len(download_requirements) + 1):
        download_lock.write_text("\n".join(remaining) + "\n", encoding="utf-8")
        result = subprocess.run([*command, "-r", str(download_lock)],
                                capture_output=True, text=True)
        if result.returncode == 0:
            break
        missing = re.search(r"No matching distribution found for ([A-Za-z0-9_.-]+)==([^\s]+)",
                            result.stderr)
        if missing is None:
            raise subprocess.CalledProcessError(result.returncode, result.args,
                                                output=result.stdout, stderr=result.stderr)
        package, version = missing.groups()
        matching = next((line for line in remaining
                         if _canonical_package_name(line.split("==", 1)[0]) ==
                         _canonical_package_name(package)), None)
        if matching is None or matching.split("==", 1)[1] != version:
            raise ValueError(f"Pinned Lumine2 dependency cannot be resolved: {package}=={version}")
        _snapshot_installed_wheel(server_python, package, wheelhouse)
        snapshot_packages.add(package)
        remaining.remove(matching)
    else:
        raise RuntimeError("Unable to complete Lumine2 offline dependency wheelhouse")
    # Preserve the binaries that were tested together on SM120. Torch 2.12
    # wheels have since disappeared from the public cu130 index.
    for package in sorted(local_binary_packages):
        _snapshot_installed_wheel(server_python, package, wheelhouse)
        snapshot_packages.add(package)
    download_lock.unlink()
    wheel_files = sorted(path.relative_to(output).as_posix()
                         for path in wheelhouse.iterdir() if path.is_file())
    if not wheel_files:
        raise ValueError("Lumine2 offline wheelhouse is empty")
    return {
        "python": "3.13",
        "source_archive": source_archive.relative_to(output).as_posix(),
        "python_runtime": python_archive.relative_to(output).as_posix(),
        "python_runtime_sha256": _LUMINE_PYTHON_SHA256,
        "requirements": requirement_path.relative_to(output).as_posix(),
        "wheelhouse": wheelhouse.relative_to(output).as_posix(),
        "wheel_files": wheel_files,
        "base_revision": base_revision,
        "source_tree_sha256": source_manifest["source_tree_sha256"],
        "dependency_lock_sha256": _sha256(requirement_path.read_bytes()),
        "torch": next(item for item in requirements if item.startswith("torch==")),
        "cuda_compiler": "nvidia-cuda-nvcc==13.0.88",
        "tested_environment_wheel_snapshots": sorted(snapshot_packages),
    }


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
    for path in _bundle_payload_paths(output):
        relative = path.relative_to(output).as_posix()
        manifest["files"][relative] = _sha256_file(path)
    server_root = Path(args.lumine2_root).resolve() if args.lumine2_root else root.parent / "Lumine2" / "server"
    if server_root.is_dir():
        server_python = (Path(args.lumine2_python).absolute() if args.lumine2_python else
                         server_root / ".venv" / "bin" / "python")
        manifest["lumine2"] = _build_lumine2_bundle(
            output, server_root=server_root, server_python=server_python)
        # Include SASH payloads in the outer checksum manifest.
        for path in sorted((output / "lumine2").rglob("*")):
            if path.is_file():
                relative = path.relative_to(output).as_posix()
                manifest["files"][relative] = _sha256_file(path)
    (output / "gca-kaggle-bundle.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _verify(args: argparse.Namespace) -> None:
    manifest = verify_bundle_directory(Path(args.bundle))
    print(json.dumps({
        "bundle": str(Path(args.bundle).resolve()),
        "file_count": len(manifest["files"]),
        "lumine2": manifest.get("lumine2"),
    }, indent=2, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    build = sub.add_parser("build", help="build an offline CPython 3.13 Kaggle Dataset folder")
    build.add_argument("--root", default=".")
    build.add_argument("--output", default=".cache/gca-kaggle-bundle")
    build.add_argument("--lumine2-root", default=None,
                       help="SASH server source directory (default: sibling Lumine2/server when present)")
    build.add_argument("--lumine2-python", default=None,
                       help="tested SASH Python executable (default: <lumine2-root>/.venv/bin/python)")
    build.set_defaults(function=_build)
    verify = sub.add_parser("verify", help="verify every file in a built offline bundle")
    verify.add_argument("--bundle", default=".cache/gca-kaggle-bundle")
    verify.set_defaults(function=_verify)
    stage = sub.add_parser("stage-lumine2-model",
                           help="prepare a local Kaggle Model input from Lumine2-EN weights")
    stage.add_argument("--checkpoint", default="/home/zodrak/models/Lumine2-EN")
    stage.add_argument("--output", default=".cache/kaggle-kernel/gca-v9-lumine2/model-input")
    stage.add_argument("--owner", default="zodrak")
    stage.add_argument("--slug", default="lumine2-en")
    stage.set_defaults(function=lambda args: prepare_lumine2_model_input(
        Path(args.checkpoint), Path(args.output), owner_slug=args.owner, model_slug=args.slug))
    args = parser.parse_args(argv)
    args.function(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

