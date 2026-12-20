"""Deterministic benchmark analysis with staged, resumable Codex investigation."""
from __future__ import annotations

import json
import gzip
import hashlib
import math
import os
import re
import shutil
import statistics
import subprocess
import tempfile
import time
import zlib
from collections import Counter, defaultdict
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from gca.gga import OFFICIAL_GAME_ORDER
from tools.codex_session import CodexSession, logged_usage
from .checks import run_checks, _profile_mismatches
from .priority_checks import original_coverage
from .runtime_evidence import episode_runtime
from .capability_health import build_capability_health, render_capability_health
from .effectiveness import analyze_component_effectiveness
from . import staged

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ANALYSIS_MODEL = "gpt-6-luna"
DEFAULT_ANALYSIS_REASONING = "medium"
FUNCTIONAL_GROUP_DEFINITIONS = {
    "G1": {"name": "Objective understanding", "functions": ["F1"],
        "diagnostic_information": ["initial and validated objective", "timestamped refinements", "revision reasons"]},
    "G2": {"name": "Game-state understanding", "functions": ["F2", "F3"],
        "diagnostic_information": ["lifecycle", "player identity and position", "relevant entities and spatial relationships", "update frequency and freshness"]},
    "G3": {"name": "Behaviour selection", "functions": ["F4", "F5", "F6"],
        "diagnostic_information": ["selected behaviour and intended effect", "selection rationale and source", "strongest alternative", "visual appropriateness"]},
    "G4": {"name": "Action execution", "functions": ["F7"],
        "diagnostic_information": ["executed actions", "persistence", "execution failures", "inactivity periods"]},
    "G5": {"name": "Objective progress", "functions": ["F8"],
        "diagnostic_information": ["objective indicators", "measured progress", "attributed behaviour outcomes"]},
    "G6": {"name": "Learning and adaptation", "functions": ["F9"],
        "diagnostic_information": ["learned mechanics", "reinforced or rejected behaviours", "resulting decision changes"]},
}
FUNCTION_TO_GROUP = {function: group for group, definition in FUNCTIONAL_GROUP_DEFINITIONS.items()
    for function in definition["functions"]}
GITHUB_FILE_LIMIT_BYTES = 100 * 1024 * 1024
PUBLISHED_FILE_CHUNK_BYTES = 90 * 1024 * 1024
COMPRESS_THRESHOLD_BYTES = 1024 * 1024
_SENSITIVE_KEY = re.compile(
    r"(?:api[_-]?key|authorization|password|passwd|client[_-]?secret|"
    r"access[_-]?token|refresh[_-]?token|hf[_-]?token|github[_-]?token|"
    r"private[_-]?key|credential)", re.I)
_SENSITIVE_VALUE = re.compile(
    r"(?i)(?:\bBearer\s+[A-Za-z0-9._~+/-]{12,}|"
    r"\b(?:hf_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|"
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"xox[baprs]-[A-Za-z0-9-]{20,})|"
    r"https?://[^/@\s:]+:[^/@\s]+@|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")
_SENSITIVE_ASSIGNMENT = re.compile(
    r"(?i)\b(?:api[_-]?key|authorization|password|passwd|client[_-]?secret|"
    r"access[_-]?token|refresh[_-]?token|hf[_-]?token|github[_-]?token|"
    r"private[_-]?key|credential)\s*[:=]\s*(?:'([^']*)'|\"([^\"]*)\"|([^\s,;]+))")
_SAFE_SECRET_VALUES = {"", "none", "null", "false", "true", "disabled", "unset",
    "redacted", "<redacted>", "[redacted]", "***", "********", "n/a", "not configured",
    "env", "environment", "from_environment"}
_ENV_REFERENCE = re.compile(r"^(?:\$[A-Za-z_][A-Za-z0-9_]*|\$\{[A-Za-z_][A-Za-z0-9_]*\}|env://[A-Za-z_][A-Za-z0-9_]*)$")


class ArtifactReadError(ValueError):
    """An artifact is absent, corrupt, incomplete, or fails its published hash."""


def _published_entry(path: Path) -> tuple[Path, dict[str, Any]] | None:
    """Return a published manifest row for a logical artifact path, if present."""
    for directory in (path.parent, *path.parents):
        manifest_path = directory / "raw-evidence-manifest.json"
        if not manifest_path.is_file():
            continue
        manifest = _read_json(manifest_path, verify_manifest=False)
        try:
            relative = str(path.relative_to(directory))
        except ValueError:
            continue
        row = next((item for item in manifest.get("files", [])
                    if item.get("source") == relative), None)
        if row is None:
            raise ArtifactReadError(f"{relative}: absent from published evidence manifest")
        return directory, row
    return None


def _artifact_candidates(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    compressed = path.with_name(path.name + ".gz")
    if compressed.is_file():
        return [compressed]
    parts = sorted(path.parent.glob(path.name + ".gz.part[0-9][0-9][0-9][0-9]"))
    return parts


def _read_artifact_bytes(path: Path) -> bytes:
    """Read raw or losslessly gzip-published JSON/JSONL, validating its manifest hash."""
    with _open_artifact(path) as stream:
        blocks = []
        while block := stream.read(1024 * 1024):
            blocks.append(block)
        return b"".join(blocks)


def _artifact_exists(path: Path) -> bool:
    return bool(_artifact_candidates(path))


class _VerifiedArtifactStream:
    def __init__(self, stream, expected_hash: str | None, path: Path):
        self.stream, self.expected_hash, self.path = stream, expected_hash, path
        self.digest = hashlib.sha256()
        self.eof = False

    def _record(self, value: bytes) -> bytes:
        if value:
            self.digest.update(value)
        else:
            self.eof = True
        return value

    def read(self, size=-1):
        return self._record(self.stream.read(size))

    def readline(self, size=-1):
        return self._record(self.stream.readline(size))

    def __iter__(self):
        return self

    def __next__(self):
        line = self.readline()
        if not line:
            raise StopIteration
        return line

    def verify(self):
        if not self.eof:
            raise ArtifactReadError(f"{self.path}: artifact stream was not read to completion")
        if self.expected_hash and self.digest.hexdigest() != self.expected_hash:
            raise ArtifactReadError(f"{self.path}: decompressed SHA-256 does not match published manifest")


@contextmanager
def _open_artifact(path: Path):
    candidates = _artifact_candidates(path)
    if not candidates:
        raise ArtifactReadError(f"missing artifact: {path}")
    published = _published_entry(path)
    expected_hash = None
    if published:
        directory, row = published
        expected = set(row.get("published_files") or [])
        actual = {str(item.relative_to(directory)) for item in candidates}
        if row.get("status") != "published" or not expected or actual != expected:
            raise ArtifactReadError(f"{path}: published artifact set is incomplete")
        expected_hash = row.get("sha256")
    raw = joined = decoded = None
    try:
        compressed = len(candidates) > 1 or candidates[0] != path or path.name.endswith(".gz")
        if len(candidates) > 1:
            joined = tempfile.TemporaryFile()
            for item in candidates:
                with item.open("rb") as part:
                    shutil.copyfileobj(part, joined, length=1024 * 1024)
            joined.seek(0)
            raw = joined
        else:
            raw = candidates[0].open("rb")
        decoded = gzip.GzipFile(fileobj=raw, mode="rb") if compressed else raw
        reader = _VerifiedArtifactStream(decoded, expected_hash, path)
        yield reader
        reader.verify()
    except (OSError, EOFError, gzip.BadGzipFile, zlib.error) as exc:
        raise ArtifactReadError(f"{path}: compressed artifact is corrupt or incomplete ({type(exc).__name__})") from exc
    finally:
        if decoded is not None and decoded is not raw:
            decoded.close()
        if raw is not None and raw is not joined:
            raw.close()
        if joined is not None:
            joined.close()


def _scan_sensitive_value(value: Any, *, location: str = "$") -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []

    def credential_subtree(item: Any, item_location: str) -> None:
        if isinstance(item, dict):
            for nested_key, nested_value in item.items():
                credential_subtree(nested_value, f"{item_location}.{nested_key}")
        elif isinstance(item, list):
            for index, nested_value in enumerate(item):
                credential_subtree(nested_value, f"{item_location}[{index}]")
        elif isinstance(item, str):
            candidate = item.strip()
            if (candidate.casefold() not in _SAFE_SECRET_VALUES and
                    not _ENV_REFERENCE.fullmatch(candidate)):
                findings.append({"location": item_location, "kind": "credential_field_value"})

    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key)
            child_location = f"{location}.{key_text}"
            if _SENSITIVE_KEY.search(key_text):
                credential_subtree(child, child_location)
            findings.extend(_scan_sensitive_value(child, location=child_location))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(_scan_sensitive_value(child, location=f"{location}[{index}]"))
    elif isinstance(value, str):
        if _SENSITIVE_VALUE.search(value):
            findings.append({"location": location, "kind": "credential_pattern"})
        for match in _SENSITIVE_ASSIGNMENT.finditer(value):
            candidate = next((part for part in match.groups() if part is not None), "").strip()
            if (candidate.casefold() not in _SAFE_SECRET_VALUES and
                    not _ENV_REFERENCE.fullmatch(candidate)):
                findings.append({"location": location, "kind": "credential_text_assignment"})
    return findings


def _scan_raw_file(path: Path) -> list[dict[str, Any]]:
    """Scan JSON/JSONL raw evidence without placing secret values in diagnostics."""
    findings: list[dict[str, Any]] = []
    if path.name.endswith(".json"):
        try:
            content = _read_artifact_bytes(path)
            findings.extend({"line": 1, **item} for item in
                _scan_sensitive_value(json.loads(content.decode("utf-8"))))
            return findings
        except (UnicodeDecodeError, json.JSONDecodeError, ArtifactReadError):
            pass
    with _open_artifact(path) as stream:
        for line_number, raw in enumerate(stream, 1):
            text = raw.decode("utf-8", errors="replace")
            try:
                parsed = json.loads(text)
            except json.JSONDecodeError:
                parsed = text
            findings.extend({"line": line_number, **item} for item in _scan_sensitive_value(parsed))
    return findings


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _copy_atomic(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".raw-", delete=False) as out:
        temporary = Path(out.name)
        try:
            with source.open("rb") as incoming:
                shutil.copyfileobj(incoming, out, length=1024 * 1024)
            out.flush()
            os.fsync(out.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    os.replace(temporary, destination)


def _gzip_temp(source: Path, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=directory, prefix=".raw-gz-", delete=False) as out:
        temporary = Path(out.name)
    try:
        with source.open("rb") as incoming, temporary.open("wb") as raw_out:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw_out, mtime=0) as compressed:
                shutil.copyfileobj(incoming, compressed, length=1024 * 1024)
            raw_out.flush()
            os.fsync(raw_out.fileno())
        return temporary
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def _decompressed_sha256(paths: list[Path]) -> str:
    digest = hashlib.sha256()
    with tempfile.NamedTemporaryFile(prefix="abti-raw-gz-", delete=False) as joined:
        combined = Path(joined.name)
        try:
            for path in paths:
                with path.open("rb") as part:
                    shutil.copyfileobj(part, joined, length=1024 * 1024)
            joined.flush()
        finally:
            joined.close()
    try:
        with gzip.open(combined, "rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        return digest.hexdigest()
    finally:
        combined.unlink(missing_ok=True)


def _recover_publications(destination: Path) -> None:
    """Finish committed evidence sets or roll back interrupted replacements."""
    for transaction in sorted(destination.parent.glob(f".{destination.name}.transaction-*")):
        if not transaction.is_dir():
            transaction.unlink(missing_ok=True)
            continue
        journal_path = transaction / "journal.json"
        journal = _read_json(journal_path, verify_manifest=False) if journal_path.is_file() else {}
        if not journal:
            shutil.rmtree(transaction, ignore_errors=True)
            continue
        manifest_path = destination / "raw-evidence-manifest.json"
        expected_manifest_hash = journal.get("new_manifest_sha256")
        committed = bool(manifest_path.is_file() and expected_manifest_hash and
                         _sha256_file(manifest_path) == expected_manifest_hash)
        if not committed:
            existed = set(journal.get("existing_paths", []))
            touched = set(journal.get("touched_paths", []))
            for name in touched:
                target = destination / name
                if name in existed:
                    backup = transaction / "backup" / name
                    if backup.is_file():
                        target.parent.mkdir(parents=True, exist_ok=True)
                        _copy_atomic(backup, target)
                else:
                    target.unlink(missing_ok=True)
        shutil.rmtree(transaction, ignore_errors=True)


def _publish_raw_file(source: Path, destination_root: Path, relative: Path, *,
                      max_file_bytes: int = GITHUB_FILE_LIMIT_BYTES,
                      compress_threshold_bytes: int = COMPRESS_THRESHOLD_BYTES) -> dict[str, Any]:
    scan = _scan_raw_file(source)
    source_hash = _sha256_file(source)
    entry: dict[str, Any] = {"source": str(relative), "size_bytes": source.stat().st_size,
        "sha256": source_hash, "sensitive_scan": "blocked" if scan else "clean",
        "findings": scan, "published_files": [], "status": "blocked_sensitive_content" if scan else "pending"}
    if scan:
        return entry
    target = destination_root / relative
    compress = (source.stat().st_size > compress_threshold_bytes or
                source.stat().st_size > max_file_bytes)
    if not compress:
        if target.exists():
            published_hash = _sha256_file(target)
            if published_hash != source_hash:
                entry["status"] = "published_source_mismatch"
                entry["published_files"] = [str(target.relative_to(destination_root))]
                return entry
        else:
            _copy_atomic(source, target)
        if _sha256_file(target) != source_hash:
            target.unlink(missing_ok=True)
            entry["status"] = "published_source_mismatch"
            return entry
        entry["published_files"] = [str(target.relative_to(destination_root))]
    else:
        compressed_target = target.with_name(target.name + ".gz")
        staged_paths: list[Path] = []
        temporary = _gzip_temp(source, target.parent)
        try:
            if temporary.stat().st_size <= max_file_bytes:
                staged_paths = [temporary]
            else:
                chunk_size = min(PUBLISHED_FILE_CHUNK_BYTES, max_file_bytes)
                with temporary.open("rb") as stream:
                    part = 0
                    while True:
                        block = stream.read(chunk_size)
                        if not block:
                            break
                        part += 1
                        with tempfile.NamedTemporaryFile(dir=target.parent,
                                prefix=".raw-part-", delete=False) as out:
                            staged_part = Path(out.name)
                            out.write(block); out.flush(); os.fsync(out.fileno())
                        staged_paths.append(staged_part)
            if _decompressed_sha256(staged_paths) != source_hash:
                raise ValueError(f"staged compressed artifact failed source checksum: {relative}")
            if any(item.stat().st_size > max_file_bytes for item in staged_paths):
                raise ValueError(f"compressed raw evidence exceeds file-size limit: {relative}")
            if len(staged_paths) == 1:
                if compressed_target.exists():
                    if _decompressed_sha256([compressed_target]) != source_hash:
                        entry["status"] = "published_source_mismatch"
                        entry["published_files"] = [str(compressed_target.relative_to(destination_root))]
                        return entry
                    staged_paths[0].unlink(missing_ok=True)
                    published_paths = [compressed_target]
                else:
                    os.replace(staged_paths[0], compressed_target)
                    published_paths = [compressed_target]
            else:
                published_paths = []
                for part, staged_part in enumerate(staged_paths, 1):
                    published = target.with_name(target.name + f".gz.part{part:04d}")
                    os.replace(staged_part, published)
                    published_paths.append(published)
        finally:
            temporary.unlink(missing_ok=True)
            for item in staged_paths:
                if item != temporary:
                    item.unlink(missing_ok=True)
        published_hash = _decompressed_sha256(published_paths)
        entry["published_files"] = [str(path.relative_to(destination_root)) for path in published_paths]
        if any(path.stat().st_size > max_file_bytes for path in published_paths):
            raise ValueError(f"published raw evidence exceeds file-size limit: {relative}")
        if published_hash != source_hash:
            entry["status"] = "published_source_mismatch"
            return entry
    entry["status"] = "published"
    return entry


def _publish_raw_evidence(root: Path, run_id: str, destination: Path) -> dict[str, Any]:
    destination.parent.mkdir(parents=True, exist_ok=True)
    _recover_publications(destination)
    source_directory = str(root.resolve().relative_to(ROOT.resolve())) if root.resolve().is_relative_to(ROOT.resolve()) else root.name
    config = _read_json(root / "config.json")
    results = _read_results(root)
    if config.get("run_id") not in (None, run_id):
        raise ValueError(f"benchmark run identity mismatch: expected {run_id}, found {config.get('run_id')}")
    prior_manifest_path = destination / "raw-evidence-manifest.json"
    prior_manifest = _read_json(prior_manifest_path, verify_manifest=False) if prior_manifest_path.exists() else {}
    prior_source = prior_manifest.get("source_directory")
    prior_run_id = prior_manifest.get("run_id")
    prior_config = _read_json(destination / "config.json") if (destination / "config.json").is_file() else {}
    if prior_manifest and (prior_run_id != run_id or prior_source not in (None, source_directory)):
        raise ValueError("published evidence belongs to a different benchmark run or source directory")
    if prior_config:
        for field in ("run_id", "benchmark_version", "games", "duration_s_per_game", "runs", "seed", "source_revision"):
            old_value, new_value = prior_config.get(field), config.get(field)
            if old_value is not None and new_value is not None and old_value != new_value:
                raise ValueError(f"published run {field} mismatch: {old_value!r} != {new_value!r}")
        old_episodes = {row.get("source", "").split("/")[1] for row in prior_manifest.get("files", [])
                        if str(row.get("source", "")).startswith("episodes/")}
        current_root = root / "episodes"
        current_episodes = {item.name for item in current_root.iterdir() if item.is_dir()} if current_root.is_dir() else set()
        if old_episodes and not old_episodes.issubset(current_episodes):
            raise ValueError("published episode identities do not match the current benchmark source")
    referenced_old = {name for row in prior_manifest.get("files", [])
                      for name in row.get("published_files", [])}
    if destination.is_dir():
        for temporary in destination.rglob(".raw-*"):
            if temporary.is_file():
                temporary.unlink(missing_ok=True)
        for chunk in destination.rglob("*.gz.part[0-9][0-9][0-9][0-9]"):
            if chunk.is_file() and str(chunk.relative_to(destination)) not in referenced_old:
                chunk.unlink(missing_ok=True)

    expected: list[tuple[Path, Path]] = [(root / "config.json", Path("config.json")),
        (root / "results.json", Path("results.json"))]
    files, missing = [], []
    episode_root = root / "episodes"
    episode_dirs = sorted(path for path in episode_root.iterdir() if path.is_dir()) if episode_root.is_dir() else []
    if not episode_dirs:
        missing.append({"source": "episodes/", "reason": "no episode evidence directories are available"})
    for episode in episode_dirs:
        expected.extend(((episode / "trace.jsonl", Path("episodes") / episode.name / "trace.jsonl"),
                         (episode / "trace_metrics.json", Path("episodes") / episode.name / "trace_metrics.json")))
    # Remove temporary publication attempts left by a crashed prior writer.
    for stale in destination.parent.glob(f".{destination.name}.publish-*"):
        if stale.is_dir():
            shutil.rmtree(stale, ignore_errors=True)
        else:
            stale.unlink(missing_ok=True)
    stage_root = Path(tempfile.mkdtemp(prefix=f".{destination.name}.publish-", dir=destination.parent))
    try:
        staging_errors = []
        for source, relative in expected:
            if not _artifact_exists(source):
                missing.append({"source": str(relative), "reason": "source file is missing"})
                continue
            expanded_source = None
            try:
                if source.is_file():
                    expanded_source = source
                else:
                    with tempfile.NamedTemporaryFile(dir=stage_root, prefix=".source-",
                            suffix=source.suffix, delete=False) as expanded:
                        expanded_source = Path(expanded.name)
                        with _open_artifact(source) as stream:
                            while block := stream.read(1024 * 1024):
                                expanded.write(block)
                        expanded.flush()
                        os.fsync(expanded.fileno())
                files.append(_publish_raw_file(expanded_source, stage_root, relative))
            except (OSError, ValueError, gzip.BadGzipFile) as exc:
                failure = {"source": str(relative), "reason": f"publication failed: {type(exc).__name__}: {exc}"}
                missing.append(failure)
                staging_errors.append(failure)
            finally:
                if expanded_source is not None and expanded_source != source and expanded_source.parent == stage_root:
                    expanded_source.unlink(missing_ok=True)
        if staging_errors:
            return {"schema_version": 1, "run_id": run_id, "source_directory": source_directory,
                "status": "incomplete", "files": files, "missing_evidence": missing,
                "publication_error": "staging failed; previous published set was retained"}
        benchmark_complete = results.get("status") == "complete"
        prior_finalized = bool(prior_manifest.get("status") == "complete" and
            prior_manifest.get("benchmark_completeness", "unknown") in {"complete", "unknown", None})
        replacing_partial = bool(prior_manifest and not prior_finalized)
        new_hashes = {row.get("source"): row.get("sha256") for row in files}
        old_hashes = {row.get("source"): row.get("sha256") for row in prior_manifest.get("files", [])}
        finalized_conflicts = [name for name, old_hash in old_hashes.items()
                               if old_hash and name in new_hashes and new_hashes[name] != old_hash]
        if prior_finalized:
            incomplete_finalized = [name for name in old_hashes
                                    if new_hashes.get(name) != old_hashes[name]]
            if finalized_conflicts or incomplete_finalized or missing:
                discrepancies = sorted(set(finalized_conflicts) | set(incomplete_finalized))
                mismatch = {**prior_manifest, "status": "finalized_source_mismatch",
                    "missing_evidence": prior_manifest.get("missing_evidence", []) + missing + [
                        {"source": name, "reason": "finalized benchmark evidence is immutable"}
                        for name in discrepancies]}
                for row in mismatch.get("files", []):
                    if row.get("source") in discrepancies:
                        row["status"] = "published_source_mismatch"
                        row["current_source_sha256"] = new_hashes.get(row.get("source"))
                staged.atomic_json(prior_manifest_path, mismatch)
                return mismatch
            return prior_manifest
        if prior_manifest and not replacing_partial and not finalized_conflicts:
            # Identical repeat publication is idempotent; do not touch the
            # finalized evidence set or its checksums.
            if all(new_hashes.get(name) == old_hash for name, old_hash in old_hashes.items()):
                return prior_manifest
        new_paths = {name for row in files for name in row.get("published_files", [])}
        old_paths = {name for row in prior_manifest.get("files", [])
                     for name in row.get("published_files", [])}
        manifest = {"schema_version": 1, "run_id": run_id, "source_directory": source_directory,
            "destination_directory": str(destination.resolve().relative_to(ROOT.resolve()))
                if destination.resolve().is_relative_to(ROOT.resolve()) else destination.name,
            "benchmark_status": results.get("status", "unknown"),
            "benchmark_completeness": "complete" if benchmark_complete else results.get("status", "unknown"),
            "episode_ids": [episode.name for episode in episode_dirs],
            "file_limit_bytes": GITHUB_FILE_LIMIT_BYTES,
            "lossless_gzip_threshold_bytes": COMPRESS_THRESHOLD_BYTES,
            "files": files, "missing_evidence": missing,
            "status": "complete" if not missing and all(row["status"] == "published" for row in files) else "incomplete"}
        # Include every prior and replacement encoding in the transaction. A
        # journal plus backups lets the next publication roll back a process
        # interruption before the final manifest commit.
        touched = old_paths | new_paths
        for _source, relative in expected:
            target = destination / relative
            for candidate in (target, target.with_name(target.name + ".gz"),
                              *target.parent.glob(target.name + ".gz.part[0-9][0-9][0-9][0-9]")):
                if candidate.is_file():
                    touched.add(str(candidate.relative_to(destination)))
        touched.add("raw-evidence-manifest.json")
        destination.mkdir(parents=True, exist_ok=True)
        transaction = Path(tempfile.mkdtemp(prefix=f".{destination.name}.transaction-",
                                            dir=destination.parent))
        existing = []
        try:
            for name in sorted(touched):
                current = destination / name
                if current.is_file():
                    existing.append(name)
                    _copy_atomic(current, transaction / "backup" / name)
            new_manifest_data = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            new_manifest_file = transaction / "new-manifest.json"
            new_manifest_file.write_bytes(new_manifest_data)
            with new_manifest_file.open("rb") as stream:
                os.fsync(stream.fileno())
            staged.atomic_json(transaction / "journal.json", {
                "touched_paths": sorted(touched), "existing_paths": existing,
                "new_manifest_sha256": hashlib.sha256(new_manifest_data).hexdigest()})
            for row in files:
                if row.get("status") != "published":
                    continue
                for relative_name in row.get("published_files", []):
                    staged_path = stage_root / relative_name
                    final = destination / relative_name
                    final.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(staged_path, final)
            for old_name in touched - new_paths - {"raw-evidence-manifest.json"}:
                (destination / old_name).unlink(missing_ok=True)
            staged.atomic_json(destination / "raw-evidence-manifest.json", manifest)
        except BaseException:
            _recover_publications(destination)
            raise
        finally:
            if transaction.exists():
                shutil.rmtree(transaction, ignore_errors=True)
        return manifest
    finally:
        shutil.rmtree(stage_root, ignore_errors=True)


def _git_run_directory(run_id: str, root: Path, config: dict[str, Any]) -> Path:
    """Keep same timestamp run IDs from different versions in separate folders."""
    base = ROOT / "abti" / run_id
    source = str(root.resolve())
    try:
        source_relative = str(root.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        source_relative = root.name
    existing_manifest = _read_json(base / "raw-evidence-manifest.json") if base.is_dir() else {}
    existing_analysis = _read_json(base / "analysis.json") if base.is_dir() else {}
    existing_source = (existing_manifest.get("source_directory") or
        existing_analysis.get("artifact_directory"))
    if existing_source is None and (base / "config.json").is_file():
        existing_config = _read_json(base / "config.json")
        if existing_config != config:
            existing_source = "different_published_configuration"
    if not base.exists() or existing_source in {None, source, source_relative}:
        return base
    version = re.sub(r"[^A-Za-z0-9._-]+", "_", str(config.get("benchmark_version") or "unknown"))
    candidate = ROOT / "abti" / f"{run_id}--{version}"
    suffix = 2
    while candidate.exists():
        manifest = _read_json(candidate / "raw-evidence-manifest.json")
        if manifest.get("source_directory") in {source, source_relative}:
            return candidate
        candidate = ROOT / "abti" / f"{run_id}--{version}-{suffix}"
        suffix += 1
    return candidate


def _retain_markdown_only(directory: Path) -> None:
    """Keep the Git report mirror limited to human-readable Markdown files."""
    if not directory.exists():
        return
    for path in sorted(directory.rglob("*"), reverse=True):
        if path.is_file() and path.suffix.casefold() != ".md":
            path.unlink(missing_ok=True)
    for path in sorted(directory.rglob("*"), reverse=True):
        if path.is_dir():
            try:
                path.rmdir()
            except OSError:
                pass


def _read_json(path: Path, *, errors: list[str] | None = None,
               verify_manifest: bool = True) -> dict[str, Any]:
    try:
        content = (_read_artifact_bytes(path) if verify_manifest and
                   path.name != "raw-evidence-manifest.json" else
                   path.read_bytes() if path.is_file() else b"")
        value = json.loads(content.decode("utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ArtifactReadError) as exc:
        if errors is not None:
            errors.append(f"{path}: {type(exc).__name__}: {exc}")
        return {}


def _read_jsonl(path: Path, *, errors: list[str] | None = None) -> tuple[list[dict[str, Any]], list[str]]:
    rows, bad = [], []
    try:
        with _open_artifact(path) as stream:
            for number, line in enumerate(stream, 1):
                try:
                    value = json.loads(line)
                    if isinstance(value, dict): rows.append(value)
                    else: bad.append(f"{path.name}:{number}")
                except json.JSONDecodeError:
                    bad.append(f"{path.name}:{number}")
    except ArtifactReadError as exc:
        bad.append(f"{path.name}: {exc}")
        if errors is not None:
            errors.append(str(exc))
    if path.name == "trace.jsonl" and rows:
        header = next((row for row in rows if row.get("record_type") == "trace.header"), None)
        rows = [row for row in rows if row.get("record_type") != "trace.header"]
        if header is not None:
            for row in rows:
                row.setdefault("schema_version", header.get("schema_version", 1))
                for key in ("run_id", "game_id", "episode_id"):
                    if header.get(key) is not None:
                        row.setdefault(key, header[key])
        for row in rows:
            correlations = row.get("correlations")
            payload = row.get("payload")
            if isinstance(correlations, dict) and isinstance(payload, dict):
                for key in ("observation_id", "request_id", "execution_id", "native_execution_id",
                            "proposal_id", "candidate_id", "script_execution_id", "physical_dispatch_id"):
                    if correlations.get(key) is not None:
                        payload.setdefault(key, correlations[key])
    return rows, bad


def _episodes(root: Path) -> list[Path]:
    if (root / "episodes").is_dir():
        return sorted(p for p in (root / "episodes").iterdir() if p.is_dir())
    if _artifact_exists(root / "trace.jsonl"): return [root]
    return sorted({p.parent for p in root.rglob("*")
                   if p.name == "trace.jsonl" or p.name.startswith("trace.jsonl.gz.part")})


def _load_episode(path: Path, *, errors: list[str] | None = None) -> tuple[list[dict[str, Any]], list[str]]:
    events, malformed = _read_jsonl(path / "trace.jsonl", errors=errors)
    metrics = _read_json(path / "trace_metrics.json", errors=errors)
    recorded_game_id = next((str(event.get("game_id")) for event in reversed(events)
        if event.get("game_id")), None)
    episode_metadata = _read_json(path / "episode.json")
    metadata_game_id = (episode_metadata.get("game_id") or episode_metadata.get("game")
        if isinstance(episode_metadata, dict) else None)
    directory_game_id = next((game for game in sorted(OFFICIAL_GAME_ORDER, key=len, reverse=True)
        if path.name.endswith("_" + game)), None)
    episode_game_id = recorded_game_id or metadata_game_id or directory_game_id or "unknown"
    if not events:
        # Legacy V3–V7 episodes only contain compatibility sidecars.
        for name in ("observations", "decisions", "actions", "inputs", "states", "macros", "model_requests", "model_responses"):
            rows, bad = _read_jsonl(path / f"{name}.jsonl")
            malformed.extend(bad)
            for row in rows:
                events.append({"schema_version": 1, "event_id": f"legacy-{name}-{len(events)+1}",
                    "event_type": f"legacy.{name}", "sequence": len(events)+1,
                    "episode_id": path.name, "game_id": episode_game_id,
                    "elapsed_gameplay_s": row.get("elapsed_s", row.get("t")), "payload": row})
    for line in malformed:
        events.append({"schema_version": 1, "event_id": f"malformed-{len(events)}", "event_type": "trace.malformed_line",
            "sequence": len(events)+1, "episode_id": path.name, "payload": {"line": line}})
    if metrics:
        agent_metrics = metrics.get("agent_metrics") if isinstance(metrics, dict) else None
        inference_rows = agent_metrics.get("inference_events", ()) if isinstance(agent_metrics, dict) else ()
        traced_lumine_observations = {str((event.get("payload") or {}).get("observation_id"))
            for event in events if event.get("event_type") == "lumine.inference_attempt" and
            (event.get("payload") or {}).get("observation_id") is not None}
        for index, row in enumerate(inference_rows):
            if (isinstance(row, dict) and row.get("observation_id") is not None and
                    str(row["observation_id"]) not in traced_lumine_observations):
                events.append({"schema_version": 1,
                    "event_id": f"lumine-inference-{index}-{row.get('observation_id', '')}",
                    "event_type": "lumine.inference_attempt", "sequence": len(events) + 1,
                    "episode_id": path.name, "game_id": episode_game_id,
                    "elapsed_gameplay_s": row.get("elapsed_gameplay_s"), "payload": row})
        events.append({"schema_version": 1, "event_id": "trace-metrics", "event_type": "runtime.trace_metrics",
            "sequence": len(events)+1, "episode_id": path.name,
            "game_id": episode_game_id, "payload": metrics})
    gs_attempts = [event for event in events if event.get("event_type") ==
        "gamescaling.inference_attempt" and isinstance(event.get("payload"), dict)]
    canonical_gs_observations = {str((event.get("payload") or {}).get("observation_id"))
        for event in events if event.get("event_type") in {"model.request.created", "model.response"}
        and (event.get("payload") or {}).get("request_type") == "gamescaling"}
    for index, event in enumerate(gs_attempts):
        payload = event["payload"]
        obs_id = payload.get("observation_id")
        if obs_id is not None and str(obs_id) in canonical_gs_observations:
            continue
        state = str(payload.get("state") or "")
        request_id = str(payload.get("request_id") or f"legacy-gamescaling:{obs_id or index}")
        common = {"request_id": request_id, "observation_id": obs_id,
            "request_type": "gamescaling", "model_id": payload.get("model")}
        if state in {"pending", "submitted", "started"}:
            events.append({**{key: event.get(key) for key in
                ("schema_version", "episode_id", "game_id", "elapsed_gameplay_s")},
                "event_id": f"legacy-gamescaling-request-{request_id}",
                "event_type": "model.request.created", "sequence": len(events) + 1,
                "correlations": {"request_id": request_id,
                    **({"observation_id": obs_id} if obs_id else {})},
                "payload": {**common, "state": "submitted"}})
        elif state:
            normalized_state = ("completed_empty" if state == "completed_empty" else
                "completed" if state == "completed" else "timeout" if state in {"timeout", "timed_out"}
                else "failed" if state in {"failed", "error"} else state)
            latency = payload.get("latency_s", payload.get("http_latency_s"))
            events.append({**{key: event.get(key) for key in
                ("schema_version", "episode_id", "game_id", "elapsed_gameplay_s")},
                "event_id": f"legacy-gamescaling-response-{request_id}",
                "event_type": "model.response", "sequence": len(events) + 1,
                "correlations": {"request_id": request_id,
                    **({"observation_id": obs_id} if obs_id else {})},
                "payload": {**common, "state": normalized_state, "latency_s": latency,
                    "error": payload.get("error"),
                    "usage": {"completion_tokens": payload.get("completion_tokens")}
                        if payload.get("completion_tokens") is not None else {}}})
    return events, malformed


def _read_results(root: Path, *, errors: list[str] | None = None) -> dict[str, Any]:
    result = _read_json(root / "results.json", errors=errors)
    return result or {"status": "missing", "config": _read_json(root / "config.json", errors=errors), "runs": [], "aggregate_score": None}


def _result_games(results: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {str(row.get("game_id")): row for run in results.get("runs", []) if isinstance(run, dict)
            for row in run.get("games", []) if isinstance(row, dict)}


def _result_game_rows(results: dict[str, Any]) -> list[dict[str, Any]]:
    """Return every game episode without collapsing repeated runs by game ID."""
    runs = [run for run in results.get("runs", []) if isinstance(run, dict)]
    if runs:
        return [{**row, "run_id": row.get("run_id") or run.get("run_id"),
                 "run_seed": row.get("run_seed", run.get("seed"))}
                for run in runs for row in run.get("games", []) if isinstance(row, dict)]
    games = results.get("games", {})
    return list(games.values()) if isinstance(games, dict) else [row for row in games if isinstance(row, dict)]


def _results_complete(results: dict[str, Any], config: dict[str, Any]) -> bool:
    runs = [run for run in results.get("runs", []) if isinstance(run, dict)]
    expected_runs = int(config.get("runs", len(runs) or 1))
    expected_games = [str(game) for game in (config.get("games") or OFFICIAL_GAME_ORDER)]
    if results.get("status") != "complete" or len(runs) != expected_runs:
        return False
    for run in runs:
        rows = [row for row in run.get("games", []) if isinstance(row, dict)]
        by_game: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            by_game.setdefault(str(row.get("game_id")), []).append(row)
        if set(by_game) != set(expected_games):
            return False
        for game in expected_games:
            matching = by_game[game]
            if (len(matching) != 1 or matching[0].get("status") != "complete" or
                    matching[0].get("score_estimated") or
                    not isinstance(matching[0].get("raw_score"), (int, float)) or
                    not math.isfinite(matching[0]["raw_score"]) or
                    not isinstance(matching[0].get("normalized_score"), (int, float)) or
                    not math.isfinite(matching[0]["normalized_score"])):
                return False
    total = expected_runs * len(expected_games)
    scored = sum(1 for row in _result_game_rows(results)
        if row.get("status") == "complete" and not row.get("score_estimated") and
        isinstance(row.get("raw_score"), (int, float)) and math.isfinite(row["raw_score"]) and
        isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"]))
    return total > 0 and scored == total


def _metrics(results: dict[str, Any]) -> dict[str, Any]:
    metrics = results.get("metrics")
    if isinstance(metrics, dict) and metrics: return metrics
    rows = _result_game_rows(results)
    return {"model_calls": sum(int(r.get("model_calls", 0) or 0) for r in rows),
        "execution_errors": sum(int(r.get("execution_errors", r.get("action_failures", 0)) or 0) for r in rows),
        "decision_timeouts": sum(int(r.get("decision_timeouts", 0) or 0) for r in rows),
        "episodes": len(rows), "duration_s": sum(float(r.get("duration_s", 0) or 0) for r in rows)}


def _reference_info(results: dict[str, Any], config: dict[str, Any], references: list[Path],
                    *, errors: list[str] | None = None) -> list[dict[str, Any]]:
    current_protocol = (config.get("duration_s_per_game"), tuple(config.get("games") or []), config.get("runs"), config.get("seed"))
    current_invalid = bool(_profile_mismatches(config))
    current_games = _result_games(results)
    current_rows = _result_game_rows(results)
    output = []
    for path in references:
        old = _read_results(path, errors=errors)
        old_config = old.get("config") or _read_json(path / "config.json")
        old_protocol = (old_config.get("duration_s_per_game"), tuple(old_config.get("games") or []), old_config.get("runs"), old_config.get("seed"))
        protocol_same = current_protocol == old_protocol
        old_complete = _results_complete(old, old_config)
        current_complete = _results_complete(results, config)
        old_metrics = old.get("hybrid_metrics") or {}
        current_metrics = results.get("hybrid_metrics") or {}
        def tactical_operational(cfg, hybrid):
            tactical_cfg = cfg.get("tactical_vlm") or {}
            tactical_metrics = hybrid.get("tactical_vlm") or {}
            warmup = tactical_cfg.get("warmup") or {}
            ownership_available = tactical_cfg.get("server_ownership") in {
                "managed_local", "preexisting_endpoint", "external"}
            warmup_available = (isinstance(warmup, dict) and
                warmup.get("status") in {"ready", "complete", "success"})
            successful_gameplay = (int(tactical_metrics.get("submitted", 0) or 0) > 0 and
                int(tactical_metrics.get("requests", 0) or 0) > 0 and
                int(tactical_metrics.get("valid", 0) or 0) > 0)
            return bool(tactical_cfg.get("enabled") and ownership_available and
                warmup_available and successful_gameplay)
        current_version = str(config.get("benchmark_version") or "")
        old_version = str(old_config.get("benchmark_version") or "")
        matched_tactical_versions = {"V8.8.8-A", "V8.8.8-B", "V8.8.8-C"}
        tactical_ablation_pair = (current_version in matched_tactical_versions and
                                  old_version in matched_tactical_versions)
        if tactical_ablation_pair:
            current_caps = dict(config.get("capabilities") or {})
            old_caps = dict(old_config.get("capabilities") or {})
            current_caps.pop("tactical_vlm", None)
            old_caps.pop("tactical_vlm", None)
            current_is_a = current_version == "V8.8.8-A"
            old_is_a = old_version == "V8.8.8-A"
            treatment_ready = (
                (not (config.get("tactical_vlm") or {}).get("enabled") if current_is_a else
                 tactical_operational(config, current_metrics)) and
                (not (old_config.get("tactical_vlm") or {}).get("enabled") if old_is_a else
                 tactical_operational(old_config, old_metrics)))
            capability_compatible = current_caps == old_caps and treatment_ready
        else:
            capability_compatible = (
                (config.get("capabilities") or {}) == (old_config.get("capabilities") or {}) and
                tactical_operational(config, current_metrics) == tactical_operational(old_config, old_metrics))
        expected = (protocol_same and current_complete and old_complete and capability_compatible and
                    not current_invalid and not _profile_mismatches(old_config))
        old_rows = _result_game_rows(old)
        old_by_game: dict[str, list[dict[str, Any]]] = {}
        current_by_game: dict[str, list[dict[str, Any]]] = {}
        for row in old_rows:
            old_by_game.setdefault(str(row.get("game_id")), []).append(row)
        for row in current_rows:
            current_by_game.setdefault(str(row.get("game_id")), []).append(row)
        comparison_games = {}
        for game in (config.get("games") or OFFICIAL_GAME_ORDER):
            current_scores = [row.get("normalized_score") for row in current_by_game.get(str(game), [])
                if isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"])]
            reference_scores = [row.get("normalized_score") for row in old_by_game.get(str(game), [])
                if isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"])]
            comparison_games[str(game)] = {
                "current": statistics.fmean(current_scores) if current_scores else None,
                "reference": statistics.fmean(reference_scores) if reference_scores else None,
                "current_episodes": current_scores, "reference_episodes": reference_scores,
                "episode_count_current": len(current_scores),
                "episode_count_reference": len(reference_scores),
            }
        output.append({"path": str(path), "reference_label": old_config.get("benchmark_version") or path.parent.name,
            "current_duration_s_per_game": config.get("duration_s_per_game"),
            "reference_duration_s_per_game": old_config.get("duration_s_per_game"),
            "compatible": expected, "expected_compatible": expected,
            "reference_status": old.get("status", "unknown"),
            "reference_complete": old_complete, "current_complete": current_complete,
            "capability_compatible": capability_compatible,
            "tactical_ablation_comparison": tactical_ablation_pair,
            "current_tactical_operational": tactical_operational(config, current_metrics),
            "reference_tactical_operational": tactical_operational(old_config, old_metrics),
            "classification": "controlled_comparison" if expected else
                "invalid_current_configuration" if current_invalid else
                "incomplete_reference" if not old_complete else
                "incomplete_current_run" if not current_complete else "historical_context",
            "aggregate_score": old.get("aggregate_score"),
            "aggregate_delta": results.get("aggregate_score") - old["aggregate_score"] if isinstance(results.get("aggregate_score"),(int,float)) and isinstance(old.get("aggregate_score"),(int,float)) else None,
            "games": comparison_games})
    return output


def _summarize_trace(events_by_episode: dict[str, list[dict[str, Any]]], malformed: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    total = 0
    games = {}
    for episode, events in events_by_episode.items():
        total += len(events)
        game = next((str(e.get("game_id")) for e in events if e.get("game_id")), episode.rsplit("_",1)[-1])
        scores, actions, durations, inference = [], {}, [], []
        for event in events:
            p = event.get("payload") if isinstance(event.get("payload"),dict) else {}
            kind = event.get("event_type")
            if kind == "evaluator.score":
                reading = p.get("reading") if isinstance(p.get("reading"),dict) else {}
                value = reading.get("current_value", reading.get("value", p.get("best")))
                best = reading.get("best_value", p.get("best"))
                if isinstance(value,(int,float)):
                    scores.append({"time_s": event.get("elapsed_gameplay_s"), "score": value,
                        "current_score": value, "best_score": best,
                        "normalized_score": p.get("score"),
                        "score_delta": p.get("score_delta"),
                        "normalized_score_delta": p.get("normalized_score_delta"),
                        "event_id": event.get("event_id"),
                        "observation_id": ((event.get("correlations") or {}).get("observation_id")),
                        "visibility":"evaluator_only"})
            elif kind == "action.execution":
                action = p.get("action") if isinstance(p.get("action"),dict) else {}
                key = str(action.get("action",p.get("action_type","unknown")))
                actions[key] = actions.get(key,0)+1
                if isinstance(action.get("duration"),(int,float)): durations.append(float(action["duration"]))
            elif kind == "model.inference_lifecycle":
                inference.append({"state":p.get("state"),"latency_s":p.get("latency_s")})
        request_types = {}
        request_outcomes = {}
        request_rows = {}
        response_rows = {}
        for event in events:
            p = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            if event.get("event_type") in {"model.request", "model.request.created"}:
                request_id = p.get("request_id") or (event.get("correlations") or {}).get("request_id")
                identity = str(request_id) if request_id is not None else str(event.get("event_id"))
                if identity not in request_rows or event.get("event_type") == "model.request":
                    request_rows[identity] = event
            elif event.get("event_type") == "model.response":
                request_id = p.get("request_id") or (event.get("correlations") or {}).get("request_id")
                identity = str(request_id) if request_id is not None else str(event.get("event_id"))
                response_rows[identity] = event
        for event in request_rows.values():
            p = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            key = str(p.get("request_type") or "unknown")
            request_types[key] = request_types.get(key, 0) + 1
        for event in response_rows.values():
            p = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            key = str(p.get("request_type") or "unknown")
            state = str(p.get("state") or "unknown")
            request_outcomes.setdefault(key, {})[state] = request_outcomes.setdefault(key, {}).get(state, 0) + 1
        runtime = episode_runtime(events)
        runtime.pop("starvation_intervals")
        requests = [event.get("payload") or {} for event in request_rows.values()]
        payload_sizes = [len(json.dumps(row["request_payload"], ensure_ascii=False).encode("utf-8"))
                         for row in requests if row.get("request_payload") is not None]
        runtime["request_payload_bytes_median"] = statistics.median(payload_sizes) if payload_sizes else None
        component_sizes = {}
        for request in requests:
            payload = request.get("request_payload")
            if isinstance(payload, dict):
                for key, value in payload.items():
                    component_sizes.setdefault(key, []).append(len(json.dumps(value, ensure_ascii=False).encode("utf-8")))
        runtime["request_component_bytes_median"] = {key: statistics.median(values)
                                                       for key, values in component_sizes.items()}
        games[game] = {"episode_id": episode, "events": len(events), "score_progression": scores,
            "action_distribution": actions, "action_duration_mean_s": statistics.fmean(durations) if durations else None,
            "inference_lifecycle": inference, "strategic_request_types": request_types,
            "strategic_request_outcomes": request_outcomes, **runtime}
    return {"episodes": len(events_by_episode), "events": total, "malformed_lines": malformed}, games


def _score_distributions(results: dict[str, Any], games: list[str] | tuple[str, ...] | None = None
                        ) -> dict[str, dict[str, dict[str, Any]]]:
    runs = [row for row in results.get("runs", []) if isinstance(row, dict)]
    def summarize(values: list[float]) -> dict[str, Any]:
        if not values:
            return {"n": 0, "mean": None, "median": None, "min": None, "max": None, "stdev": None}
        # Preserve machine-readable precision. Markdown formatting may round for
        # display, but comparisons and downstream tooling use the original values.
        return {"n": len(values), "mean": statistics.fmean(values),
            "median": statistics.median(values), "min": min(values),
            "max": max(values),
            "stdev": statistics.stdev(values) if len(values) > 1 else None}
    result: dict[str, dict[str, dict[str, Any]]] = {"Aggregate": {}}
    aggregate_values = [float(run["aggregate_score"]) for run in runs
        if isinstance(run.get("aggregate_score"), (int, float)) and math.isfinite(run["aggregate_score"])]
    result["Aggregate"]["normalized"] = summarize(aggregate_values)
    for game in (games or OFFICIAL_GAME_ORDER):
        game_runs = [item for run in runs for item in run.get("games", [])
                     if isinstance(item, dict) and item.get("game_id") == game]
        result[game] = {}
        for metric in ("raw_score", "normalized_score"):
            values = [float(item[metric]) for item in game_runs
                if isinstance(item.get(metric), (int, float)) and math.isfinite(item[metric])]
            result[game][metric] = summarize(values)
    return result


def _benchmark_report(data: dict[str, Any]) -> str:
    benchmark, config, metrics = data["benchmark"], data["benchmark"]["config"], data["benchmark"]["metrics"]
    lines = ["# Benchmark Report", "", "## Configuration", "", f"- Validity: **{data['configuration_validity']}**",
        f"- Version / run: `{config.get('benchmark_version')}` / `{config.get('run_id')}`",
        f"- Scope: `{config.get('benchmark_scope', 'standard_four_game')}`",
        f"- Games / duration / runs / seed / headless: `{config.get('games')}` / `{config.get('duration_s_per_game')}s` / `{config.get('runs')}` / `{config.get('seed')}` / `{config.get('headless')}`",
        f"- Execution profile: `{config.get('hybrid_config') or config.get('agent')}` / `{config.get('hybrid_response_mode') or 'N/A'}`",
        f"- Artifact profile: `{config.get('artifact_profile', 'diagnostic (legacy)')}`",
        f"- Model: `{config.get('model')}` / `{config.get('reasoning_effort') or config.get('model_thinking')}`; backend `{config.get('backend')}`",
        f"- Source revision: `{config.get('source_revision') or 'N/A'}`", "", "## Scores", "",
        "| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    tactical = config.get("tactical_vlm") or config.get("tactical_model")
    if isinstance(tactical, dict):
        if tactical.get("enabled"):
            warmup = tactical.get("warmup")
            if isinstance(warmup, dict):
                warmup = warmup.get("status", "unknown")
            elif warmup is None:
                warmup = "not recorded"
            details = [
                f"model `{tactical.get('model', 'N/A')}`",
                f"backend `{tactical.get('backend', 'N/A')}`",
                f"precision `{tactical.get('precision', 'N/A')}`",
                f"thinking `{tactical.get('thinking', 'N/A')}`",
                f"timeout={tactical.get('timeout_s', 'N/A')}s",
                f"TTL={tactical.get('recommendation_ttl_s', 'N/A')}s",
                f"response `{tactical.get('response_mode', 'N/A')}`",
                f"warm-up `{warmup}`",
            ]
            lines.insert(lines.index("## Scores") - 1,
                         "- Tactical inference: enabled; " + "; ".join(details))
        else:
            lines.insert(lines.index("## Scores") - 1,
                         "- Tactical inference: disabled")
    for game in (config.get("games") or OFFICIAL_GAME_ORDER):
        row = benchmark["games"].get(game,{})
        lines.append(f"| {game} | {row.get('status','missing')} | {row.get('raw_score','N/A')} | {row.get('normalized_score','N/A')} | {row.get('duration_s','N/A')} | {row.get('model_calls','N/A')} | {row.get('execution_errors',0)} | {row.get('decision_timeouts',0)} |")
    distributions = data.get("score_distributions") or {}
    if distributions:
        lines += ["", "## Repeated-run score distributions", "",
            "Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.", "",
            "| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |", "|---|---|---:|---:|---:|---:|---:|---:|"]
        for scope, metrics_by_name in distributions.items():
            for metric, stats in metrics_by_name.items():
                lines.append(f"| {scope} | {metric} | {stats['n']} | {stats['mean']} | {stats['median']} | {stats['min']} | {stats['max']} | {stats['stdev']} |")
    lines += ["", "## Visual lifecycle and action execution", ""]
    for game, row in data.get("per_game", {}).items():
        lines.append(f"### {game}")
        for key in ("lifecycle_state_seconds", "lifecycle_state_percent", "lifecycle_transitions",
                    "active_gameplay_s", "lifecycle_owned_s", "longest_lifecycle_without_input_s",
                    "cpu_suppressed_by_lifecycle", "recovery", "recognized_signatures", "action_rejections",
                    "time_to_first_active_s", "death_count", "restart_latency_mean_s", "restart_count",
                    "score_reset_count", "score_resets", "score_gained_per_active_second",
                    "objective_rewards_by_execution_type",
                    "physical_inputs", "held_input_control_s", "dispatch_rate_hz", "dispatched_actions",
                    "completed_actions", "cancelled_actions",
                    "request_payload_bytes_median", "request_component_bytes_median"):
            value = row.get(key)
            lines.append(f"- {key}: `{json.dumps(value, sort_keys=True) if value is not None else 'N/A'}`")
        lines.append("")
    aggregate_label = ("Extended 14-game aggregate" if config.get("benchmark_scope") == "extended_14_game" else
        "Selected-game mean (custom subset)" if config.get("benchmark_scope") == "custom_game_subset" else "Official aggregate")
    if config.get("benchmark_scope") == "extended_14_game":
        lines += ["", "## Extended scope coverage", "",
            "| Group | Scored | Attempted | Coverage | Mean normalized score |", "|---|---:|---:|---:|---:|"]
        for group, values in (config.get("benchmark_groups") or {}).items():
            lines.append(f"| {group} | {values.get('scored')} | {values.get('attempted')} | {values.get('coverage')} | {values.get('mean_normalized_score')} |")
    lines += ["", f"{aggregate_label}: **{benchmark.get('aggregate_score','N/A')}**; scoring coverage `{benchmark.get('scoring_coverage','N/A')}`.", "",
        "## Performance and inference", "", "| Metric | Value |", "|---|---|"]
    for key in ("latency_s","effective_actions","effective_actions_per_s","model_calls","tokens","execution_errors","decision_timeouts","episodes","duration_s"):
        if key in metrics: lines.append(f"| {key} | `{json.dumps(metrics[key],sort_keys=True) if isinstance(metrics[key],(dict,list)) else metrics[key]}` |")
    for game, row in data.get("per_game", {}).items():
        if row.get("strategic_request_types") or row.get("strategic_request_outcomes"):
            lines.append(f"| {game} strategic request types | `{json.dumps(row.get('strategic_request_types', {}), sort_keys=True)}` |")
            lines.append(f"| {game} strategic request outcomes | `{json.dumps(row.get('strategic_request_outcomes', {}), sort_keys=True)}` |")
    visual_rows = [(f"{row.get('run_id', 'run')}/{row.get('game_id', 'unknown')}",
                    row.get("visual_processing") or {})
                   for row in benchmark.get("episodes", [])
                   if isinstance(row, dict) and row.get("visual_processing")]
    if visual_rows:
        lines += ["", "## Visual processing throughput", "",
            "| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |",
            "|---|---:|---:|---|---:|---:|---|"]
        for game, visual in visual_rows:
            lines.append(f"| {game} | {visual.get('capture_fps_mean', 'N/A')} | "
                f"{visual.get('preprocessing_throughput_hz_mean', 'N/A')} | "
                f"`{json.dumps(visual.get('visual_worker_throughput_hz', {}), sort_keys=True)}` | "
                f"{visual.get('frame_age_mean_s', 'N/A')} | {visual.get('dropped_frames', 'N/A')} | "
                f"`{json.dumps(visual.get('visual_worker_dropped_frames', {}), sort_keys=True)}` |")
    frequency_rows = [(f"{row.get('run_id', 'run')}/{row.get('game_id', 'unknown')}",
                       row.get("inference_frequency_hz"))
                      for row in benchmark.get("episodes", [])
                      if isinstance(row, dict) and row.get("inference_frequency_hz")]
    if frequency_rows:
        lines += ["", "## Inference frequency", "",
            "| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |",
            "|---|---:|---:|---:|---:|"]
        for game, frequencies in frequency_rows:
            lines.append(f"| {game} | {frequencies.get('all_model_requests', 'N/A')} | "
                f"{frequencies.get('strategic_requests', 'N/A')} | "
                f"{frequencies.get('tactical_submitted', 'N/A')} | "
                f"{frequencies.get('tactical_successful', 'N/A')} |")
    tactical = (benchmark.get("hybrid_metrics") or {}).get("tactical_vlm")
    if tactical:
        tactical_config = config.get("tactical_vlm")
        tactical_config = tactical_config if isinstance(tactical_config, dict) else {}
        warmup = tactical_config.get("warmup", "not recorded")
        warmup_status = warmup.get("status", "not recorded") if isinstance(warmup, dict) else warmup
        recommendation_events = tactical.get("recommendation_events") or []
        selection_events = tactical.get("selection_events") or []
        # Per-episode metrics intentionally retain only a bounded diagnostic
        # history. Prefer the authoritative trace for cumulative decision
        # influence counts, otherwise long episodes can misleadingly report
        # 0/0 when the final bounded window contains no influence events.
        trace_selection_events: list[dict[str, Any]] = []
        artifact_directory = data.get("artifact_directory")
        if artifact_directory:
            artifact_root = Path(str(artifact_directory))
            for episode_path in _episodes(artifact_root):
                trace_events, _ = _read_jsonl(episode_path / "trace.jsonl")
                trace_selection_events.extend(
                    event.get("payload", {}) for event in trace_events
                    if event.get("event_type") == "tactical.recommendation_selection"
                    and isinstance(event.get("payload"), dict))
        if trace_selection_events:
            selection_events = trace_selection_events
        outcome_events = tactical.get("outcome_events") or []
        proposal_kinds: dict[str, int] = {}
        for event in recommendation_events:
            kind = str(event.get("kind") or "unknown")
            proposal_kinds[kind] = proposal_kinds.get(kind, 0) + 1
        changed_decisions = sum(bool(event.get("changed_cpu_decision"))
                                for event in selection_events)
        outcome_classes: dict[str, int] = {}
        for event in outcome_events:
            label = str(event.get("classification") or "unknown")
            outcome_classes[label] = outcome_classes.get(label, 0) + 1
        stages = tactical.get("stage_latency_s") or {}
        lines += ["", "## Tactical VLM", "",
            f"Server `{tactical_config.get('server_ownership', 'unknown')}`; warm-up `{warmup_status}`; model `{tactical_config.get('model', 'N/A')}`; startup error `{tactical_config.get('server_error', 'none')}`.",
            f"Requests `{tactical.get('requests')}`; valid / invalid / expired / abstained `{tactical.get('valid')}` / `{tactical.get('invalid')}` / `{tactical.get('expired')}` / `{tactical.get('abstained')}`; errors `{tactical.get('errors')}`.",
            f"Latency mean / p95 / p99 `{(tactical.get('latency_s') or {}).get('mean')}` / `{(tactical.get('latency_s') or {}).get('p95')}` / `{(tactical.get('latency_s') or {}).get('p99')}` seconds; recommendation age mean / p95 `{(tactical.get('recommendation_age_s') or {}).get('mean')}` / `{(tactical.get('recommendation_age_s') or {}).get('p95')}` seconds.",
            f"CPU agreement `{tactical.get('cpu_agreement')}`; accepted / selected / dispatched `{tactical.get('accepted')}` / `{tactical.get('selected')}` / `{tactical.get('dispatched')}`; text / image / output tokens `{tactical.get('text_input_tokens')}` / `{tactical.get('image_tokens')}` / `{tactical.get('output_tokens')}`.",
            f"Proposal kinds `{json.dumps(proposal_kinds, sort_keys=True)}`; CPU decisions changed by tactical input `{changed_decisions}` / `{len(selection_events)}` (authoritative trace when available); attributed outcomes `{json.dumps(outcome_classes, sort_keys=True)}`.",
            f"Abstention reasons `{json.dumps(tactical.get('abstention_reasons', {}), sort_keys=True)}`; visual views `{json.dumps(tactical.get('visual_view_counts', {}), sort_keys=True)}`; validated visual findings `{len(tactical.get('visual_findings') or [])}`.",
            "Processing latency (mean / p95 / p99 seconds): " + "; ".join(
                f"{name} {stats.get('mean', 'N/A')} / {stats.get('p95', 'N/A')} / {stats.get('p99', 'N/A')}"
                for name, stats in sorted(stages.items())),
            f"GPU telemetry available: `{tactical.get('gpu_telemetry_available')}`."]
    storage = benchmark.get("artifact_storage") or {}
    lines += ["", "## Artifact and instrumentation footprint", "",
        f"- Total: `{storage.get('total_mib', 'N/A')} MiB` ({storage.get('total_bytes', 'N/A')} bytes)",
        f"- Bytes by category: `{json.dumps(storage.get('bytes_by_category', {}), sort_keys=True)}`",
        f"- Instrumentation total / mean per decision: `{storage.get('instrumentation_overhead_s', 'N/A')} s` / `{storage.get('instrumentation_overhead_mean_ms_per_decision', 'N/A')} ms/decision`",
        f"- Essential trace events dropped: `{sum(int((row.get('trace_metrics') or {}).get('dropped_essential', 0)) for row in benchmark.get('games', {}).values()) if isinstance(benchmark.get('games'), dict) else 'see episode metrics'}`"]
    lines += ["", "## Historical comparisons", "", "| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |", "|---|---:|---:|---|---:|---:|---:|"]
    for ref in data["references"]:
        lines.append(f"| {ref['reference_label']} | {ref.get('current_duration_s_per_game','N/A')} | {ref.get('reference_duration_s_per_game','N/A')} | {ref['classification']} | {ref['compatible']} | {ref.get('aggregate_score','N/A')} | {ref.get('aggregate_delta','N/A')} |")
    if not data["references"]: lines.append("| None selected | N/A | N/A | N/A | N/A | N/A | N/A |")
    if data["configuration_validity"] == "invalid": lines += ["", "This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons."]
    report = "\n".join(lines)+"\n"
    capability_health = data.get("capability_health")
    if capability_health:
        report += "\n" + render_capability_health(capability_health)
    return report


def _deterministic_report(checks: list[dict[str, Any]]) -> str:
    lines = ["# Trace Analysis", "", "## Deterministic checks", "",
        "Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.", ""]
    for row in checks:
        lines += [f"### {row['check_id']} — {row['description']}: {row['status']}", f"Expected: {row['expected']}"]
        if row.get("explanation"): lines.append(f"Observed: {row['explanation']}")
        if row.get("observed") is not None: lines.append("Value: `"+json.dumps(staged._compact_metric(row["observed"]),ensure_ascii=False,sort_keys=True)+"`")
        for ev in row.get("evidence",[]): lines.append(f"Evidence: `{ev.get('artifact')}` event `{ev.get('event_id')}` at `{ev.get('elapsed_gameplay_s')}s`.")
        lines.append("")
    return "\n".join(lines)


def _component_effectiveness_report(report: dict[str, Any]) -> str:
    """Render trace-backed component and decision effectiveness statistics."""
    components = ("cpu", "tactical_llm", "strategic_llm")
    labels = {"cpu": "CPU", "tactical_llm": "Tactical LLM", "strategic_llm": "Strategic LLM"}
    lines = ["# Component Contribution and Decision Effectiveness", "",
        "Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.", "",
        "## Aggregate component statistics", "",
        "| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    overall = report.get("overall", {}).get("components", {})
    for name in components:
        row = overall.get(name, {})
        quality = row.get("quality", {})
        percentages = quality.get("percentages", {})
        quality_text = " / ".join(f"{quality.get(key, 0)} ({percentages.get(key, 'N/A')}%)"
            for key in ("effective", "ineffective", "erroneous", "inconclusive"))
        lines.append(f"| {labels[name]} | {row.get('invocation_count', 0)} | {row.get('invocations_per_minute', 'N/A')} | {row.get('mean_latency_s', 'N/A')} / {row.get('p95_latency_s', 'N/A')} | {row.get('valid_outputs', 0)} / {row.get('invalid_outputs', 0)} | {row.get('recommendations_accepted', 0)} / {row.get('recommendations_rejected', 0)} | {row.get('recommendations_independently_assessed', 0)} | {row.get('high_confidence_recommendation_assessments', 0)} | {row.get('decisions_influenced', 0)} / {row.get('decisions_changed', 0)} | {row.get('actions_executed', 0)} | {row.get('execution_duration_mean_s', 'N/A')} / {row.get('execution_duration_p95_s', 'N/A')} | {row.get('objective_progress_events', 0)} | {quality_text} |")
    lines += ["", "Physical execution owners (from confirmed action feedback): " +
        json.dumps(report.get("overall", {}).get("execution_owner_counts", {}), sort_keys=True) + "."]
    for game, game_row in sorted(report.get("per_game", {}).items()):
        lines += ["", f"## {game}", "", "| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for name in components:
            row = game_row.get("components", {}).get(name, {})
            quality = row.get("quality", {})
            percentages = quality.get("percentages", {})
            q_values = [f"{quality.get(key, 0)} ({percentages.get(key, 'N/A')}%)"
                for key in ("effective", "ineffective", "erroneous", "inconclusive")]
            lines.append(f"| {labels[name]} | {row.get('invocation_count', 0)} | {row.get('mean_latency_s', 'N/A')} / {row.get('p95_latency_s', 'N/A')} | {row.get('valid_outputs', 0)} / {row.get('invalid_outputs', 0)} | {row.get('recommendations_accepted', 0)} / {row.get('recommendations_rejected', 0)} | {row.get('decisions_influenced', 0)} / {row.get('decisions_changed', 0)} | {row.get('actions_executed', 0)} | {q_values[0]} | {q_values[1]} | {q_values[2]} | {q_values[3]} |")
        lines += ["", "### Assessment coverage and inconclusive reasons", "",
                  "Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.",
                  "", "| Component | Assessed / total | Coverage | Inconclusive reasons |", "|---|---:|---:|---|"]
        for name in components:
            records = game_row.get("components", {}).get(name, {}).get("decision_records", [])
            total = len(records)
            inconclusive = [row for row in records if row.get("classification") == "inconclusive"]
            assessed = total - len(inconclusive)
            coverage = f"{100 * assessed / total:.1f}%" if total else "N/A"
            reasons = Counter(str(row.get("reason") or "unspecified") for row in inconclusive)
            reason_text = "; ".join(f"{reason} ({count})" for reason, count in reasons.most_common()) or "none"
            lines.append(f"| {labels[name]} | {assessed}/{total} | {coverage} | {reason_text} |")
        lines += ["", "### 30-second timeline", "", "| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |", "|---:|---:|---:|---:|---:|---:|---:|"]
        for row in game_row.get("timeline_30s", []):
            lines.append(f"| {row.get('interval_start_s')}–{row.get('interval_end_s')} | {row.get('decision_count')} | {row.get('model_requests', {}).get('tactical', 0)} / {row.get('model_requests', {}).get('strategic', 0)} | {row.get('physical_input_dispatches')} | {row.get('completed_executions')} | {row.get('evaluator_score_delta', 'N/A')} | {row.get('objective_progress_events')} |")
        lines += ["", "### Evaluator score progression", "", "| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |", "|---:|---:|---:|---:|---:|---|"]
        for row in game_row.get("score_progression", []):
            lines.append(f"| {row.get('time_s', 'N/A')} | {row.get('score')} | {row.get('best_score', 'N/A')} | {row.get('normalized_score', 'N/A')} | {row.get('delta', 'N/A')} | `{row.get('event_id')}` |")
        representative = [row for row in game_row.get("decisions", [])
                          if row.get("classification") in {"erroneous", "ineffective"}]
        lines += ["", "### Representative erroneous and ineffective decisions", ""]
        if not representative:
            lines.append("No trace-linked erroneous or ineffective decision was established.")
        else:
            lines += ["| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |", "|---|---|---:|---|---|---|---|"]
            for row in representative[:12]:
                event_id = (row.get("decision_event") or {}).get("event_id")
                refs = ", ".join(f"{ref.get('event_type')}:{ref.get('event_id')}" for ref in row.get("evidence", []))
                lines.append(f"| {labels.get(row.get('component'), row.get('component'))} | {row.get('classification')} | {row.get('confidence', 'N/A')} | {row.get('reason')} | `{row.get('observation_id')}` / `{event_id}` | `{row.get('candidate_id')}` / `{row.get('trial_id')}` | {refs or 'decision only'} |")
        sequences = game_row.get("action_sequence_assessments", [])
        lines += ["", "### Action-sequence assessment", ""]
        if sequences:
            lines += ["| Outcome | Classification | Confidence | Trials / candidates | Evidence |",
                      "|---|---|---:|---|---|"]
            for row in sequences[:12]:
                refs = ", ".join(str(item.get("event_id")) for item in row.get("evidence", []))
                lines.append(f"| {row.get('sequence_outcome') or 'unknown'} | {row.get('classification')} | {row.get('confidence')} | {', '.join(row.get('trial_ids', []))} / {', '.join(row.get('candidate_ids', []))} | {refs} |")
        else:
            lines.append("No action-sequence lifecycle events were recorded.")
        rejected_recommendations = [row for name in ("tactical_llm", "strategic_llm")
            for row in game_row.get("components", {}).get(name, {}).get("decision_records", [])
            if row.get("recommendation_assessed_independently")]
        lines += ["", "### Rejected LLM recommendations assessed independently", ""]
        if rejected_recommendations:
            lines += ["| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |",
                      "|---|---|---:|---|---|---|"]
            for row in rejected_recommendations[:12]:
                refs = ", ".join(str(item.get("event_id")) for item in row.get("evidence", []))
                lines.append(f"| {labels[row['component']]} | {row.get('classification')} | {row.get('assessment_confidence', 0)} | {row.get('rejection_reason') or row.get('reason')} | `{row.get('request_id')}` / `{row.get('observation_id')}` | {refs} |")
        else:
            lines.append("No rejected LLM recommendation with an explicit selection outcome was recorded.")
        lines += ["", "### Recurring failure patterns", ""]
        patterns = game_row.get("failure_patterns", [])
        if patterns:
            lines += ["| Category | Count | Confidence | Trace references |", "|---|---:|---|---|"]
            for row in patterns:
                refs = ", ".join(str(item.get("event_id")) for item in row.get("evidence", []))
                lines.append(f"| {row.get('category')} | {row.get('count')} | {row.get('confidence')} | {refs} |")
        else:
            lines.append("No explicit recurring failure signal was recorded.")
        lines += ["", "### Component failure categories", ""]
        for name in components:
            categories = game_row.get("components", {}).get(name, {}).get("recurring_failure_categories", {})
            detail = ", ".join(f"{category}={count}" for category, count in categories.items())
            lines.append(f"- **{labels[name]}:** {detail or 'no explicit component failure classification'}")
    lines += ["", "## Evidence and attribution limits", "",
        "Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such."]
    return "\n".join(lines) + "\n"


def _objective_reward_pipeline(events_by_episode: dict[str, list[dict[str, Any]]],
                              config: dict[str, Any] | None = None
                              ) -> dict[str, dict[str, Any]]:
    """Summarize the first objective-reward stage lacking attributable learning."""
    from collections import Counter
    config = config or {}
    reward_mode = str(config.get("objective_reward_mode") or "disabled").lower()
    capabilities = config.get("capabilities") if isinstance(config.get("capabilities"), dict) else {}
    learning_enabled = reward_mode not in {"", "none", "disabled", "off", "observe"} and bool(
        capabilities.get("semantic_learning", False))
    reports: dict[str, dict[str, Any]] = {}
    objective_event_types = {
        "model.request", "strategic.request", "reward.indicator_discovery_eligibility",
        "capability.indicator_discovery", "reward.indicators_discovered", "reward.pipeline",
        "reward.measurement_skipped", "reward.indicator_measurement",
        "reward.measurement_diagnostic", "reward.objective_event",
        "learning.objective_reward",
    }
    for events in events_by_episode.values():
        for event in events:
            game = str(event.get("game_id") or "unknown")
            row = reports.setdefault(game, {
                "discovery_attempts": 0, "definitions_proposed": 0,
                "discovery_terminal_states": Counter(), "_discovery_request_ids": set(),
                "discovery_eligibility_checks": 0,
                "discovery_blockers": Counter(),
                "definitions_accepted": 0, "indicator_definitions_registered": 0,
                "measurements": 0, "valid_measurements": 0,
                "measurement_skips": 0, "stop_reasons": Counter(),
                "objective_rewards": 0, "attributed_rewards": 0,
                "learning_updates": 0, "missing_visual_pairs": 0,
                "evidence_event_ids": [], "objective_pipeline_observed": False,
                "objective_reward_mode": reward_mode,
                "objective_learning_enabled": learning_enabled,
                "_measurement_events": 0, "_valid_measurement_events": 0,
                "_skip_events": 0, "_pipeline_measurements": 0,
                "_pipeline_valid_measurements": 0, "_pipeline_skips": 0,
                "_reward_ids": set(), "measurement_change_observed": 0,
                "unchanged_measurements": 0, "failed_change_confirmations": 0,
                "baseline_initializations": 0, "baseline_resets": 0,
                "_measurement_values": defaultdict(list),
                "_diagnostic_events": 0,
            })
            kind = event.get("event_type")
            payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            if kind in objective_event_types and (
                    kind not in {"model.request", "strategic.request"} or
                    payload.get("request_type") == "indicator_discovery"):
                row["objective_pipeline_observed"] = True
            if kind in {"model.request", "strategic.request", "model.response", "strategic.response"} and payload.get("request_type") == "indicator_discovery":
                request_id = str(payload.get("request_id") or event.get("event_id") or "")
                if request_id:
                    row["_discovery_request_ids"].add(request_id)
                if kind in {"model.response", "strategic.response"}:
                    row["discovery_terminal_states"][str(payload.get("state") or "unknown")] += 1
            elif kind == "reward.indicator_discovery_eligibility":
                row["discovery_eligibility_checks"] += 1
                for reason in payload.get("stop_reasons", ()):
                    row["discovery_blockers"][str(reason)] += 1
            elif kind == "capability.indicator_discovery":
                row["definitions_proposed"] += int(payload.get("proposed_count") or 0)
                row["definitions_accepted"] += int(payload.get("accepted_count") or 0)
            elif kind == "reward.indicators_discovered":
                registration = payload.get("registration") if isinstance(payload.get("registration"), dict) else {}
                ids = payload.get("indicator_ids") or registration.get("indicator_ids") or []
                row["indicator_definitions_registered"] = max(
                    row["indicator_definitions_registered"], len(ids))
            elif kind == "reward.pipeline":
                row["indicator_definitions_registered"] = max(
                    row["indicator_definitions_registered"],
                    int(payload.get("indicator_definitions_registered") or 0))
                row["_pipeline_measurements"] += int(payload.get("measurement_count") or 0)
                row["_pipeline_valid_measurements"] += int(payload.get("valid_measurement_count") or 0)
                skips = payload.get("measurement_skips") or []
                row["_pipeline_skips"] += len(skips)
                for skip in skips:
                    reason = str(skip.get("reason") or "measurement_skipped")
                    row["stop_reasons"][reason] += 1
            elif kind == "reward.indicator_measurement":
                row["_measurement_events"] += 1
                row["_valid_measurement_events"] += int(payload.get("valid") is True)
                if payload.get("valid") is True and "value" in payload:
                    row["_measurement_values"][str(payload.get("indicator_id") or "unknown")].append(
                        (event.get("timestamp_monotonic"), payload.get("value")))
                if payload.get("valid") is not True:
                    row["stop_reasons"][str(payload.get("reason") or "measurement_invalid")] += 1
            elif kind == "reward.measurement_diagnostic":
                row["_diagnostic_events"] += 1
                outcome = str(payload.get("outcome") or "")
                if outcome in {"awaiting_confirmation", "change_confirmed"}:
                    row["measurement_change_observed"] += 1
                elif outcome == "no_change_observed":
                    row["unchanged_measurements"] += 1
                elif outcome in {"change_confirmation_reset", "confirmation_failed"}:
                    row["failed_change_confirmations"] += 1
                elif outcome == "baseline_initialized":
                    row["baseline_initializations"] += 1
                elif outcome == "baseline_reset":
                    row["baseline_resets"] += 1
                if payload.get("reason"):
                    row["stop_reasons"][str(payload["reason"])] += 1
            elif kind == "reward.measurement_skipped":
                row["_skip_events"] += 1
                row["stop_reasons"][str(payload.get("reason") or "measurement_skipped")] += 1
            elif kind in {"reward.objective_event", "learning.objective_reward"}:
                reward_id = str(payload.get("reward_event_id") or event.get("event_id") or "")
                if reward_id and reward_id not in row["_reward_ids"]:
                    row["_reward_ids"].add(reward_id)
                    row["objective_rewards"] += 1
                if payload.get("attributed_execution_ids") or payload.get("attributed_trial_ids"):
                    row["attributed_rewards"] += 1
                if kind == "learning.objective_reward" and payload.get("learning_applied", True):
                    row["learning_updates"] += 1
            if kind in {"capability.indicator_discovery", "reward.indicators_discovered",
                        "reward.indicator_discovery_eligibility", "reward.pipeline",
                        "reward.measurement_skipped", "reward.indicator_measurement",
                        "reward.measurement_diagnostic",
                        "reward.objective_event", "learning.objective_reward"}:
                event_id = event.get("event_id")
                if event_id and len(row["evidence_event_ids"]) < 32:
                    row["evidence_event_ids"].append(event_id)
    for row in reports.values():
        row["discovery_attempts"] = len(row.pop("_discovery_request_ids"))
        if not row["_diagnostic_events"]:
            for values in row["_measurement_values"].values():
                values.sort(key=lambda item: item[0] if isinstance(item[0], (int, float)) else 0.0)
                for (_, previous), (_, current) in zip(values, values[1:]):
                    if previous == current:
                        row["unchanged_measurements"] += 1
                    else:
                        row["measurement_change_observed"] += 1
        row["measurements"] = (row["_measurement_events"] or row["_pipeline_measurements"])
        row["valid_measurements"] = (row["_valid_measurement_events"]
            if row["_measurement_events"] else row["_pipeline_valid_measurements"])
        row["measurement_skips"] = row["_skip_events"] or row["_pipeline_skips"]
        row["measurement_attempts"] = row["measurements"] + row["measurement_skips"]
        row["objective_learning_updates"] = row["learning_updates"]
        row.pop("_measurement_events", None)
        row.pop("_valid_measurement_events", None)
        row.pop("_skip_events", None)
        row.pop("_pipeline_measurements", None)
        row.pop("_pipeline_valid_measurements", None)
        row.pop("_pipeline_skips", None)
        row.pop("_reward_ids", None)
        row.pop("_measurement_values", None)
        row.pop("_diagnostic_events", None)
        row["stop_reasons"] = dict(row["stop_reasons"])
        row["discovery_blockers"] = dict(row["discovery_blockers"])
        row["discovery_terminal_states"] = dict(row["discovery_terminal_states"])
        for counter in ("measurement_change_observed", "unchanged_measurements",
                        "failed_change_confirmations", "baseline_initializations",
                        "baseline_resets"):
            row[counter] = int(row.get(counter, 0))
        if not row["objective_pipeline_observed"]:
            row["stop_stage"] = "not_exercised_or_not_instrumented"
        elif row["indicator_definitions_registered"] == 0:
            row["stop_stage"] = "indicator_discovery_or_registration"
            if row["definitions_proposed"] == 0:
                row["stop_reasons"].setdefault("no_indicator_definition_proposed", 1)
            elif row["definitions_accepted"] == 0:
                row["stop_reasons"].setdefault("indicator_definition_validation_or_registration_rejected", 1)
        elif row["valid_measurements"] == 0:
            row["stop_stage"] = "measurement_applicability_or_extraction"
            if not row["stop_reasons"]:
                row["stop_reasons"]["no_valid_measurement_recorded"] = 1
        elif row["objective_rewards"] == 0:
            if row["measurement_change_observed"]:
                row["stop_stage"] = "objective_change_confirmation"
                row["stop_reasons"].setdefault("measured_change_not_confirmed_as_reward", 1)
            else:
                row["stop_stage"] = "no_objective_change_observed"
                row["stop_reasons"].setdefault("valid_measurements_unchanged", 1)
        elif row["attributed_rewards"] == 0:
            row["stop_stage"] = "action_trial_or_execution_attribution"
            row["stop_reasons"].setdefault("reward_has_no_action_execution_or_trial_link", 1)
        elif row["learning_updates"] == 0:
            row["stop_stage"] = "learning_eligibility_or_application"
            row["stop_reasons"].setdefault("attributed_reward_not_applied_to_learning", 1)
        else:
            row["stop_stage"] = "complete"
    return reports


def _objective_reward_pipeline_report(report: dict[str, dict[str, Any]]) -> str:
    lines = ["## Objective reward pipeline", "",
        "Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.",
        "", "| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |",
        "|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|"]
    for game, row in sorted(report.items()):
        reasons = ", ".join(f"{reason}={count}" for reason, count in row["stop_reasons"].items()) or "none recorded"
        blockers = ", ".join(f"{reason}={count}" for reason, count in row["discovery_blockers"].items()) or "none recorded"
        refs = ", ".join(row["evidence_event_ids"][:8]) or "none"
        lines.append(f"| {game} | {row['discovery_eligibility_checks']} / {row['discovery_attempts']} | {row['definitions_proposed']} | {row['definitions_accepted']} | {row['indicator_definitions_registered']} | {blockers} | {row['valid_measurements']} / {row['measurements']} | {row['unchanged_measurements']} | {row['measurement_change_observed']} / {row['failed_change_confirmations']} | {row['baseline_resets']} | {row['measurement_skips']} | {row['attributed_rewards']} / {row['objective_rewards']} | {row['learning_updates']} | {row['stop_stage']} | {reasons} | {refs} |")
    if not report:
        lines.append("| no runtime reward events | 0 / 0 | 0 | 0 | 0 | no events | 0 / 0 | 0 | 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | no reward pipeline events recorded | none |")
    return "\n".join(lines) + "\n"


def _lifecycle_confirmation_gates(events_by_episode: dict[str, list[dict[str, Any]]]
                                 ) -> dict[str, dict[str, Any]]:
    from collections import Counter
    reports: dict[str, dict[str, Any]] = {}
    for events in events_by_episode.values():
        for event in events:
            game = str(event.get("game_id") or "unknown")
            kind = event.get("event_type")
            payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            row = reports.setdefault(game, {"decision_states": Counter(),
                "rejection_gates": Counter(), "gate_samples": [],
                "gate_diagnostics_recorded": 0, "lifecycle_evidence_events": 0})
            if kind == "agent.decision":
                lifecycle = (payload.get("hybrid") or {}).get("lifecycle") or {}
                if lifecycle.get("state"):
                    row["decision_states"][lifecycle["state"]] += 1
            if kind != "lifecycle.evidence":
                continue
            row["lifecycle_evidence_events"] += 1
            gates = payload.get("confirmation_gates")
            if isinstance(gates, dict):
                row["gate_diagnostics_recorded"] += 1
                for reason in gates.get("rejection_gates", ()):
                    row["rejection_gates"][str(reason)] += 1
            if (payload.get("state") in {"title", "uncertain", "unknown"} and
                    len(row["gate_samples"]) < 8):
                row["gate_samples"].append({
                    "observation_id": payload.get("observation_id"),
                    "source_frame_id": payload.get("source_frame_id"),
                    "state": payload.get("state"),
                    "source_timestamp_uncertain": payload.get("source_timestamp_uncertain"),
                    "confirmation_gates": gates,
                    "evidence": payload.get("evidence", [])[:8],
                })
    for row in reports.values():
        row["decision_states"] = dict(row["decision_states"])
        row["rejection_gates"] = dict(row["rejection_gates"])
        row["diagnostic_status"] = ("available" if row["gate_diagnostics_recorded"] else
            "missing_runtime_gate_diagnostics")
    return reports


def _lifecycle_confirmation_gates_report(report: dict[str, dict[str, Any]]) -> str:
    lines = ["## Lifecycle active-state confirmation gates", "",
        "Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.",
        "", "| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |",
        "|---|---:|---:|---:|---:|---|---|"]
    for game, row in sorted(report.items()):
        states = row["decision_states"]
        gates = ", ".join(f"{name}={count}" for name, count in
            sorted(row["rejection_gates"].items(), key=lambda item: (-item[1], item[0]))[:5])
        samples = "; ".join(
            f"{sample.get('observation_id')} {sample.get('state')}: " +
            (", ".join(sample.get("confirmation_gates", {}).get("rejection_gates", []))
             if isinstance(sample.get("confirmation_gates"), dict) else
             "; ".join(sample.get("evidence", [])))
            for sample in row["gate_samples"][:3]) or "no unresolved transition evidence sampled"
        lines.append(f"| {game} | {states.get('active', 0)} | {states.get('title', 0)} | {states.get('uncertain', 0)} | {row['diagnostic_status']} ({row['gate_diagnostics_recorded']}) | {gates or 'no exact rejection gate recorded'} | {samples} |")
    return "\n".join(lines) + "\n"


def _functional_score_rationale(candidate: dict[str, Any] | None) -> str | None:
    """Describe recorded score terms without inferring undocumented intent."""
    if not isinstance(candidate, dict):
        return None
    components = candidate.get("score_components")
    if not isinstance(components, dict):
        return None
    nonzero = [(str(name), value) for name, value in components.items()
        if isinstance(value, (int, float)) and not isinstance(value, bool) and value != 0]
    nonzero.sort(key=lambda row: (-abs(float(row[1])), row[0]))
    if not nonzero:
        return "no nonzero score components recorded"
    return "recorded score terms: " + ", ".join(
        f"{name}={float(value):.4g}" for name, value in nonzero[:4])


def _functional_effectiveness(group_id: str, group: dict[str, Any],
                              groups: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Classify functional effectiveness from direct evidence, retaining uncertainty."""
    dependencies: list[str] = []
    if group_id == "G1":
        if group.get("objective_status") == "validated":
            classification = "Effective"
            reason = "A validated objective was recorded."
            if (group.get("initialization_latency_s") is not None and
                    group["initialization_latency_s"] >= 15):
                classification, reason = "Degraded", "The objective was validated, but initialization was delayed."
        elif group.get("objective_status") == "provisional":
            classification, reason = "Degraded", "Only a provisional objective was recorded; validation is missing."
        else:
            classification, reason = "Unproven", "No objective evidence was recorded."
    elif group_id == "G2":
        snapshots = int(group.get("spatial_snapshot_count") or 0)
        player = group.get("player_identity") or {}
        lifecycle_uncertain = group.get("uncertain_lifecycle_time_fraction")
        position_coverage = group.get("gameplay_player_position_coverage")
        coverage_scope = "active-gameplay"
        if not isinstance(position_coverage, (int, float)):
            position_coverage = group.get("player_position_coverage")
            coverage_scope = "recorded"
        if not snapshots and not group.get("lifecycle_state_counts") and not group.get("relevant_entities"):
            classification, reason = "Unproven", "No lifecycle, spatial, or entity-state evidence was recorded."
        elif snapshots and not player.get("track_id") and not group.get("relevant_entities"):
            classification, reason = "Ineffective", "Spatial snapshots were recorded without identifying the player or relevant entities."
        elif isinstance(position_coverage, (int, float)) and position_coverage < .75:
            classification = "Ineffective" if position_coverage <= 0 else "Degraded"
            reason = (f"Usable player localization was available in {position_coverage:.0%} of "
                f"{coverage_scope} spatial updates ({group.get('player_position_available_count', 0)}/"
                f"{group.get('player_position_observations', 0)}); a latest position alone does not "
                "establish sustained localization.")
        elif (not player.get("track_id") or player.get("position") is None or
                not group.get("lifecycle_state_counts") or
                (isinstance(lifecycle_uncertain, (int, float)) and lifecycle_uncertain >= .5) or
                not group.get("relevant_entities")):
            classification, reason = "Degraded", "State evidence exists, but player, entity, position, or lifecycle coverage has a material gap."
        else:
            classification, reason = "Effective", "Player position, relevant entities, and lifecycle state were available."
    elif group_id == "G3":
        behaviours = group.get("behaviour_transitions") or []
        visual = [str(row.get("visual_appropriateness") or "unclear").lower() for row in behaviours]
        assessed = [value for value in visual if value not in {"", "unclear", "unknown", "not_assessed"}]
        inappropriate = sum(value in {"inappropriate", "incorrect", "poor"} for value in assessed)
        appropriate = sum(value in {"appropriate", "correct", "good"} for value in assessed)
        if inappropriate and not appropriate:
            classification, reason = "Ineffective", f"All {inappropriate} independently assessed behaviour selection(s) were inappropriate."
        elif inappropriate or (behaviours and not assessed):
            classification = "Degraded" if inappropriate else "Unproven"
            reason = (f"{inappropriate} of {len(assessed)} assessed behaviour selection(s) were inappropriate."
                if inappropriate else f"{len(behaviours)} behaviour selection(s) were recorded without independent visual assessment.")
        elif appropriate:
            if appropriate < len(behaviours):
                classification, reason = "Degraded", f"{appropriate} assessed behaviour selection(s) were appropriate, but {len(behaviours) - appropriate} selection(s) lack independent assessment."
            else:
                classification, reason = "Effective", f"All {appropriate} independently assessed behaviour selection(s) were appropriate."
        else:
            classification, reason = "Unproven", "No selected behaviour with an independent appropriateness assessment was recorded."
    elif group_id == "G4":
        dispatched = int(group.get("confirmed_physical_actions") or 0)
        failures = int(group.get("execution_failure_count") or 0)
        problems = group.get("execution_problems") or []
        if dispatched and not failures and not problems:
            classification, reason = "Effective", f"{dispatched} physical action(s) were confirmed without recorded execution failures."
        elif dispatched and failures:
            classification, reason = "Degraded", f"{dispatched} physical action(s) were confirmed alongside {failures} execution failure(s)."
        elif failures or problems:
            if dispatched:
                classification, reason = "Degraded", f"{dispatched} physical action(s) were confirmed, but {failures} execution failure(s) or runtime interruption(s) were also recorded."
            else:
                classification, reason = "Ineffective", f"Execution failures or runtime interruptions were recorded and no physical action was confirmed ({failures} execution failure(s))."
        elif (groups.get("G3", {}).get("behaviour_transitions") and not dispatched):
            classification, reason = "Ineffective", "Behaviours were selected, but no physical input was confirmed."
            dependencies = ["G3"]
        else:
            classification, reason = "Unproven", "No physical execution outcome was recorded."
    elif group_id == "G5":
        attempts = int(group.get("indicator_measurement_count") or 0)
        pipeline = group.get("objective_reward_pipeline") or {}
        attempts += int(pipeline.get("measurement_skips") or 0)
        valid = int(group.get("valid_measurements") or 0)
        attributed = int(group.get("attributed_objective_rewards") or 0)
        if attributed and valid:
            classification, reason = "Effective", f"{attributed} objective reward(s) were attributed with {valid} valid indicator measurement(s)."
        elif attempts and not valid:
            classification, reason = "Ineffective", f"{attempts} indicator measurement attempt(s) produced no valid measurement."
        elif valid:
            classification, reason = "Degraded", f"{valid} valid indicator measurement(s) were recorded without an attributed objective reward."
        elif pipeline.get("stop_stage") in {"indicator_discovery_or_registration", "measurement_applicability_or_extraction"}:
            classification, reason = "Blocked", (
                "Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence.")
            if not groups.get("G1", {}).get("initial_objective"):
                dependencies.append("G1")
        else:
            if not groups.get("G1", {}).get("initial_objective"):
                dependencies.append("G1")
            g2 = groups.get("G2", {})
            if not g2.get("spatial_snapshot_count") and not g2.get("relevant_entities"):
                dependencies.append("G2")
            if dependencies:
                classification = "Blocked"
                reason = "Objective progress could not be assessed because prerequisite objective or game-state evidence is missing."
            else:
                classification, reason = "Unproven", "No objective progress measurement or attributed reward was recorded."
    else:  # G6
        updates = int(group.get("learning_updates") or 0)
        applied_objective = int(group.get("objective_learning_updates") or 0)
        adaptations = group.get("behavioural_adaptations") or []
        changed = sum(bool(row.get("behaviour_changed")) for row in adaptations)
        objective_learning_enabled = bool(group.get("objective_learning_enabled"))
        g5_status = groups.get("G5", {}).get("effectiveness", {}).get("classification")
        if objective_learning_enabled and not applied_objective:
            if g5_status in {"Ineffective", "Blocked"}:
                classification, reason = "Blocked", (
                    "Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline.")
                dependencies = ["G5"]
            elif group.get("objective_learning_status") == "no_objective_change_observed":
                classification, reason = "Unproven", (
                    "No objective change was observed to produce an objective-driven learning update.")
            else:
                classification, reason = "Unproven", (
                    "Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning.")
        elif applied_objective and changed:
            causally_linked = sum(bool(row.get("behaviour_changed")) and
                row.get("causal_status") in {"causally_attributed", "confirmed_causal", "attributed"}
                for row in adaptations)
            if causally_linked:
                classification, reason = "Effective", (
                    f"Objective learning was applied and followed by {causally_linked} causally linked behaviour change(s).")
            else:
                classification, reason = "Degraded", (
                    f"Objective learning was applied and {changed} later behaviour change(s) were observed, but their causal link is unproven.")
        elif updates or applied_objective:
            classification, reason = "Degraded", f"{updates + applied_objective} learning update(s) were recorded without a subsequent behaviour change."
        elif changed:
            if any(row.get("causal_status") in {"causally_attributed", "confirmed_causal", "attributed"}
                    for row in adaptations if row.get("behaviour_changed")):
                classification, reason = "Effective", f"Learning was followed by {changed} causally linked behaviour change(s)."
            else:
                classification, reason = "Degraded", f"{changed} behaviour change(s) followed learning evidence, but causal influence was not established."
        elif group.get("learning_event_counts"):
            classification, reason = "Degraded", "Learning events were recorded, but no applied update or resulting decision change was established."
        else:
            classification, reason = "Unproven", "No learning update or resulting decision change was recorded."
    return {"classification": classification, "justification": reason,
        "upstream_dependencies": dependencies}


def _functional_diagnostics(events_by_episode: dict[str, list[dict[str, Any]]], *,
                            component_trace_windows: list[dict[str, Any]],
                            objective_reward_pipeline: dict[str, dict[str, Any]],
                            lifecycle_confirmation_gates: dict[str, dict[str, Any]],
                            investigation: dict[str, Any] | None = None,
                            debug: bool = False,
                            _include_episode_summaries: bool = True) -> dict[str, Any]:
    """Build trace-linked G1-G6 summaries and a compact significant-event timeline."""
    import copy
    from collections import Counter, defaultdict

    def payload_of(event):
        return event.get("payload") if isinstance(event.get("payload"), dict) else {}

    def event_ref(event):
        return {key: value for key, value in {
            "event_id": event.get("event_id"), "observation_id":
                (event.get("correlations") or {}).get("observation_id") or
                payload_of(event).get("observation_id"),
            "candidate_id": (event.get("correlations") or {}).get("candidate_id") or
                payload_of(event).get("candidate_id"),
            "trial_id": (event.get("correlations") or {}).get("trial_id") or
                payload_of(event).get("candidate_trial_id") or payload_of(event).get("trial_id"),
            "execution_id": (event.get("correlations") or {}).get("execution_id") or
                payload_of(event).get("execution_id"),
            "request_id": (event.get("correlations") or {}).get("request_id") or
                payload_of(event).get("request_id"),
        }.items() if value is not None}

    def position_of(row: dict[str, Any]) -> list[float] | None:
        point = (row.get("centroid_viewport_px") or row.get("centroid") or
                 row.get("position_viewport_px") or row.get("position"))
        if isinstance(point, (list, tuple)) and len(point) >= 2:
            try:
                return [float(point[0]), float(point[1])]
            except (TypeError, ValueError):
                return None
        box = row.get("bbox")
        if isinstance(box, (list, tuple)) and len(box) >= 4:
            try:
                return [float(box[0]) + float(box[2]) / 2,
                        float(box[1]) + float(box[3]) / 2]
            except (TypeError, ValueError):
                return None
        return None

    assessments: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    investigation = investigation or {}
    observation_episodes: dict[tuple[str, str], set[str]] = defaultdict(set)
    episode_games: dict[str, str] = {}
    for episode_id, episode_events in events_by_episode.items():
        game = str(next((row.get("game_id") for row in episode_events if row.get("game_id")), "unknown"))
        episode_games[episode_id] = game
        for row in episode_events:
            payload = payload_of(row)
            observation_id = str(payload.get("observation_id") or
                (row.get("correlations") or {}).get("observation_id") or "")
            if observation_id:
                observation_episodes[(game, observation_id)].add(episode_id)

    raw_assessments: list[tuple[dict[str, Any], str | None, str | None]] = []
    for issue in investigation.get("issues", []):
        for assessment in issue.get("decision_assessments", []):
            raw_assessments.append((assessment, None, None))
    for assessment in investigation.get("decision_assessments", []):
        raw_assessments.append((assessment, None, None))
    for window in component_trace_windows:
        for assessment in window.get("decision_assessments", []):
            raw_assessments.append((assessment, str(window.get("game_id") or "") or None,
                str(window.get("episode_id") or "") or None))
    ambiguous_assessments = 0
    for assessment, fallback_game, fallback_episode in raw_assessments:
        game = str(assessment.get("game_id") or fallback_game or "unknown")
        observation_id = str(assessment.get("observation_id") or "")
        episode_id = str(assessment.get("episode_id") or fallback_episode or "")
        if not episode_id:
            possible = observation_episodes.get((game, observation_id), set())
            if len(possible) == 1:
                episode_id = next(iter(possible))
            else:
                ambiguous_assessments += 1
                continue
        assessments[(game, episode_id, observation_id)].append(assessment)

    per_game: dict[str, dict[str, Any]] = {}
    timeline: list[dict[str, Any]] = []
    all_events = []
    for episode_id, episode_events in events_by_episode.items():
        if not episode_events:
            continue
        game = str(next((row.get("game_id") for row in episode_events if row.get("game_id")), "unknown"))
        per_game.setdefault(game, {"episodes": [], "groups": {
            group: {"name": definition["name"], "functions": list(definition["functions"]),
                    "event_count": 0, "context_management_events": [],
                    "context_management_failures": [], "context_compaction_count": 0}
            for group, definition in FUNCTIONAL_GROUP_DEFINITIONS.items()},
            "evidence_limitations": []})
        per_game[game]["episodes"].append(episode_id)
        all_events.extend((game, episode_id, event) for event in episode_events)

    all_events.sort(key=lambda item: (float(item[2].get("elapsed_gameplay_s") or 0),
                                      int(item[2].get("sequence") or 0)))
    group_event_counts: dict[str, Counter] = defaultdict(Counter)
    previous_dispatch: dict[str, tuple[str, float | None]] = {}
    previous_feedback_signature: dict[str, tuple[str, str, str]] = {}
    previous_spatial_signature: dict[str, tuple[Any, ...]] = {}
    previous_entity_signature: dict[tuple[str, str], tuple[Any, ...]] = {}
    entity_positions_by_episode: dict[str, dict[str, tuple[str, list[float]]]] = defaultdict(dict)
    for game, episode_id, event in all_events:
        payload = payload_of(event)
        kind = str(event.get("event_type") or "")
        elapsed = event.get("elapsed_gameplay_s")
        try:
            elapsed_s = max(0.0, float(elapsed)) if elapsed is not None else None
        except (TypeError, ValueError):
            elapsed_s = None
        obs = str(payload.get("observation_id") or
                  (event.get("correlations") or {}).get("observation_id") or "")
        refs = [str(event.get("event_id"))] if event.get("event_id") else []
        groups: list[str] = []
        summary = None
        details: dict[str, Any] = {}

        if kind == "abti.functional_transition":
            groups.extend(group for group in payload.get("groups", []) if group in FUNCTIONAL_GROUP_DEFINITIONS)
            summaries = payload.get("summaries") if isinstance(payload.get("summaries"), dict) else {}
            summary = "; ".join(str(summaries.get(group) or f"{group} transition")
                for group in groups) or "Debug functional transition"
            details = {"signatures": payload.get("signatures"), "action": payload.get("action"),
                "snapshots": payload.get("snapshots"),
                "lifecycle_state": payload.get("lifecycle_state"),
                "objective_id": payload.get("objective_id"),
                "selected_execution_mode": payload.get("selected_execution_mode"),
                "controller_result": payload.get("controller_result"),
                "objective_reward_event_count": payload.get("objective_reward_event_count"),
                "learning_update_count": payload.get("learning_update_count")}

        if kind in {"objective.provisional", "objective.initialized", "strategy.objectives",
                    "objective.updated", "objective.revised", "objective.validated"}:
            groups.append("G1")
            if kind == "objective.provisional":
                summary = "Provisional objective: " + str(payload.get("text") or "unavailable")[:180]
                details = {"status": payload.get("status"), "confidence": payload.get("confidence"),
                           "source": payload.get("source")}
            elif kind == "objective.initialized":
                summary = "Objective validated: " + str(payload.get("primary_objective") or
                    payload.get("objective") or "unavailable")[:180]
                details = {"objective_id": payload.get("current_objective_id"),
                           "initialization_latency_s": payload.get("latency_s")}
            else:
                summary = "Objective refined: " + str(payload.get("current") or
                    payload.get("objective") or "unavailable")[:180]
                details = {"previous": payload.get("previous"), "reason": payload.get("reason")}
        if kind in {"lifecycle.evidence", "lifecycle.transition", "spatial.world_state",
                    "visual.entity_track", "observation.available", "cpu.visual_assessment"}:
            groups.append("G2")
            if kind in {"lifecycle.evidence", "lifecycle.transition"}:
                state = payload.get("state")
                transition = payload.get("transition")
                if transition or state not in {"active", "playing"}:
                    summary = f"Lifecycle {transition or state or 'updated'}"
                    details = {"state": state, "transition": transition,
                        "confirmation_gates": payload.get("confirmation_gates"),
                        "source_frame_id": payload.get("source_frame_id"),
                        "timestamp_uncertain": payload.get("source_timestamp_uncertain")}
            elif kind == "spatial.world_state":
                player_position = position_of(payload) or [
                    payload.get("player_x"), payload.get("player_y")]
                if not all(isinstance(value, (int, float)) for value in player_position):
                    player_position = None
                entities = payload.get("relevant_entities") or payload.get("entities") or payload.get("tracks") or []
                if isinstance(entities, dict):
                    entities = list(entities.values())
                entity_signature = []
                for entity in entities if isinstance(entities, list) else []:
                    if not isinstance(entity, dict):
                        continue
                    role = str(entity.get("semantic_role") or entity.get("entity_type") or entity.get("role") or "unknown")
                    location = position_of(entity)
                    entity_signature.append((str(entity.get("track_id") or entity.get("id") or role), role,
                        str(entity.get("state") or "unknown"),
                        tuple(round(value / 8) for value in location) if location else None))
                signature = (payload.get("player_track_id"), payload.get("player_identity_provenance"),
                    round(float(payload.get("player_identity_confidence") or 0), 2),
                    int(payload.get("entity_count") or 0), int(payload.get("provisional_entity_count") or 0),
                    tuple(round(value / 8) for value in player_position) if player_position else None,
                    tuple(sorted(entity_signature)), bool(payload.get("navigation_suggestion_available")),
                    bool(payload.get("scene_changed")),
                    (payload.get("identity_diagnostics") or {}).get("confirmation_reason"),
                    len((payload.get("identity_diagnostics") or {}).get("reassociation", {}).get("accepted", ())),
                    tuple(sorted(((payload.get("identity_diagnostics") or {}).get(
                        "semantic_claims", {}).get("rejected_reasons") or {}).items())))
                if previous_spatial_signature.get(episode_id) != signature:
                    summary = "Spatial snapshot changed: " + (
                        f"player={signature[0] or 'unidentified'}, identity={signature[2]:.2f}, "
                        f"position={player_position or 'unknown'}, entities={signature[3]} (+{signature[4]} provisional)")
                    details = {"player_track_id": signature[0],
                        "player_identity_provenance": signature[1],
                        "player_identity_confidence": signature[2],
                        "entity_count": signature[3], "provisional_entity_count": signature[4],
                        "player_position": player_position, "entities": entity_signature,
                        "navigation_suggestion_available": signature[7], "scene_changed": signature[8],
                        "identity_diagnostics": {
                            "confirmation_reason": signature[9],
                            "reassociation": (payload.get("identity_diagnostics") or {}).get(
                                "reassociation", {}),
                            "semantic_claims": (payload.get("identity_diagnostics") or {}).get(
                                "semantic_claims", {}),
                            "candidate_samples": (payload.get("identity_diagnostics") or {}).get(
                                "candidate_samples", [])[:3]},
                        "source_observation_id": payload.get("source_observation_id")}
                    previous_spatial_signature[episode_id] = signature
            elif kind == "visual.entity_track":
                track_id = str(payload.get("track_id") or payload.get("entity_id") or "unknown")
                role = str(payload.get("semantic_role") or payload.get("entity_type") or "unknown")
                position = position_of(payload)
                state = str(payload.get("state") or "unknown")
                position_bucket = tuple(round(value / 8) for value in position) if position else None
                velocity = payload.get("velocity")
                velocity_bucket = None
                if isinstance(velocity, (list, tuple)) and len(velocity) >= 2:
                    try:
                        velocity_bucket = tuple(round(float(value), 1) for value in velocity[:2])
                    except (TypeError, ValueError):
                        pass
                signature = (role, state, position_bucket, velocity_bucket,
                    payload.get("health"), payload.get("resource_state"), payload.get("threat_level"))
                track_key = (episode_id, track_id)
                previous = previous_entity_signature.get(track_key)
                if previous != signature:
                    changed_fields = []
                    if previous is None or previous[0] != signature[0]:
                        changed_fields.append("role")
                    if previous is None or previous[1] != signature[1]:
                        changed_fields.append("state")
                    if previous is None or previous[2] != signature[2]:
                        changed_fields.append("position")
                    if previous is None or previous[3:] != signature[3:]:
                        changed_fields.append("threat_or_resource_state")
                    previous_entity_signature[track_key] = signature
                    if state in {"lost", "disappeared"}:
                        entity_positions_by_episode[episode_id].pop(track_id, None)
                    elif position:
                        entity_positions_by_episode[episode_id][track_id] = (role, position)
                    player_position = next((point for tracked_role, point in
                        entity_positions_by_episode[episode_id].values()
                        if tracked_role.lower() in {"player", "avatar", "player_character"}), None)
                    relation = ([round(position[index] - player_position[index], 2)
                        for index in range(2)] if position and player_position and role.lower() not in
                        {"player", "avatar", "player_character"} else None)
                    relevant = any(token in role.lower() for token in
                        ("player", "avatar", "enemy", "monster", "threat", "projectile", "resource",
                         "foe", "creep", "npc", "collectible", "pickup", "powerup", "objective", "hazard",
                         "exit", "door", "goal", "target"))
                    if relevant or state in {"appeared", "disappeared", "reacquired", "lost", "moved"}:
                        summary = f"Entity state changed: {role} {state}"
                        details = {"track_id": track_id, "entity_type": payload.get("entity_type"),
                            "role": role, "state": state, "changed_fields": changed_fields,
                            "position": position, "relative_to_player": relation,
                            "confidence": payload.get("confidence"), "velocity": velocity,
                            "health": payload.get("health"), "resource_state": payload.get("resource_state"),
                            "threat_level": payload.get("threat_level"),
                            "source_frame_id": payload.get("source_frame_id") or payload.get("event_frame_id")}
            elif kind == "observation.available":
                summary = None
            elif kind == "cpu.visual_assessment" and payload.get("state") in {"stagnated", "changed", "new_evidence"}:
                summary = f"Visual assessment: {payload.get('state')}"
                details = {key: payload.get(key) for key in ("confidence", "new_evidence", "visual_change", "evidence")}
        if kind in {"cpu.action_selection", "tactical.recommendation_selection", "agent.decision",
                    "strategy.objectives", "strategy.guidance", "strategic.response"}:
            groups.append("G3")
        if kind in {"input.dispatched", "action.execution_feedback", "runtime.action_starvation",
                    "runtime.action_failure", "runtime.input_cleanup"}:
            groups.append("G4")
        if kind.startswith("reward.") or kind in {"objective.progress", "objective.indicator_measurement"}:
            groups.append("G5")
        if kind.startswith("learning.") or kind in {"cpu.learning_update", "mechanics.learned"}:
            groups.append("G6")
        for group in set(groups):
            group_event_counts[f"{game}:{episode_id}"][group] += 1
            per_game[game]["groups"][group]["event_count"] += 1

        if kind == "agent.decision":
            summary = None
        elif kind == "input.dispatched":
            action = payload.get("action") if isinstance(payload.get("action"), dict) else {}
            action_key = str(action.get("key") or action.get("action") or action.get("button") or action.get("event") or "unknown")
            previous = previous_dispatch.get(episode_id)
            dispatch_gap = (elapsed_s - previous[1] if previous and elapsed_s is not None and
                previous[1] is not None else None)
            if previous is None or previous[0] != action_key or (dispatch_gap is not None and dispatch_gap >= 1.0):
                summary = f"Physical input dispatched: {action_key}"
                details = {"action": action, "owner": payload.get("controller_id"),
                    "candidate_id": payload.get("candidate_id"), "trial_id": payload.get("candidate_trial_id") or payload.get("trial_id"),
                    "intended_effect": payload.get("intended_effect"), "inter_dispatch_gap_s": dispatch_gap}
            previous_dispatch[episode_id] = (action_key, elapsed_s)
        elif kind == "action.execution_feedback" and payload.get("state") in {"failed", "cancelled", "rejected"}:
            summary = f"Action execution {payload.get('state')}"
            details = {"reason": payload.get("reason"), "owner": payload.get("owner"),
                       "intended_effect": payload.get("intended_effect")}
        elif kind in {"runtime.action_starvation", "runtime.action_failure", "runtime.input_cleanup"}:
            summary = {"runtime.action_starvation": "Gameplay action starvation",
                "runtime.action_failure": "Gameplay action failed",
                "runtime.input_cleanup": "Inputs released during interruption"}[kind]
            details = {key: payload.get(key) for key in ("reason", "owner", "duration_s",
                "execution_id", "released_keys", "candidate_id") if key in payload}
        elif kind == "action.execution" and (payload.get("errors") or payload.get("error")):
            summary = "Action execution returned an error"
            details = {"errors": payload.get("errors") or payload.get("error"),
                "execution_id": payload.get("execution_id")}
        elif kind == "action.execution_feedback":
            signature = (str(payload.get("state") or "unknown"),
                str(payload.get("owner") or "unknown"), str(payload.get("intended_effect") or ""))
            if signature != previous_feedback_signature.get(episode_id):
                summary = f"Action feedback: {signature[0]} owner={signature[1]}"
                details = {"execution_id": payload.get("execution_id"),
                    "trial_id": payload.get("candidate_trial_id"),
                    "candidate_id": payload.get("candidate_id"),
                    "actual_input": payload.get("actual_input"),
                    "intended_effect": payload.get("intended_effect")}
            previous_feedback_signature[episode_id] = signature
        elif kind in {"reward.indicator_measurement", "reward.measurement_skipped",
                      "reward.objective_event", "learning.objective_reward", "objective.progress",
                      "objective.indicator_measurement", "reward.indicator_discovery_eligibility"}:
            summary = f"{kind}: {payload.get('indicator_id') or payload.get('reason') or payload.get('outcome') or 'recorded'}"
            details = {key: payload.get(key) for key in ("indicator_id", "valid", "value", "reason",
                "reward", "attributed_execution_ids", "attributed_trial_ids", "learning_applied") if key in payload}
        elif (kind.startswith("learning.") and kind != "learning.action_trial") or kind == "mechanics.learned":
            summary = f"Learning update: {kind.removeprefix('learning.')}"
            details = {key: payload.get(key) for key in ("state", "event", "outcome", "hypothesis",
                "candidate_id", "trial_ids", "sequence_updates", "reason") if key in payload}
        elif kind == "learning.action_trial" and payload.get("event") in {"completed", "ended", "interrupted", "rejected"}:
            summary = f"Action trial {payload.get('event')}: {payload.get('outcome') or 'outcome unavailable'}"[:200]
            details = {key: payload.get(key) for key in ("trial_id", "candidate_id", "outcome",
                "observed_effect", "interruption_reason", "expected_effect") if key in payload}

        # Keep one chronological row per actual behaviour transition, and use
        # selection/dispatch/reward identifiers for downstream correlation.
        if kind == "cpu.action_selection":
            selected = payload.get("selected_action") or {}
            scores = [row for row in payload.get("candidate_scores", []) if isinstance(row, dict)]
            chosen_id = payload.get("candidate_id")
            chosen_row = next((row for row in scores if row.get("candidate_id") == chosen_id), None)
            alternatives = [row for row in scores if row.get("candidate_id") != chosen_id]
            alternative = max(alternatives, key=lambda row: float(row.get("score", float("-inf"))),
                              default=None)
            summary = f"CPU selected {selected.get('key') or selected.get('action') or selected.get('button') or 'behaviour'}"
            details = {"candidate_id": chosen_id, "trial_id": payload.get("trial_id"),
                "action": selected, "behavior": payload.get("behavior"),
                "target_id": payload.get("target_id"),
                "expected_effect": payload.get("expected_effect"),
                "intended_effect": payload.get("expected_effect"),
                "target": payload.get("target") or (chosen_row.get("target") if chosen_row else None),
                "selection_rationale": payload.get("selection_rationale") or payload.get("decision_rationale") or
                    _functional_score_rationale(chosen_row),
                "strongest_alternative": ({"candidate_id": alternative.get("candidate_id"),
                    "score": alternative.get("score"), "action": alternative.get("action"),
                    "expected_effect": alternative.get("expected_effect")} if alternative else None),
                "decision_source": "cpu"}
            groups = ["G3"]
        elif kind == "tactical.recommendation_selection":
            if payload.get("selected") or payload.get("changed_cpu_decision"):
                summary = "Tactical recommendation changed the selected behaviour" if payload.get("changed_cpu_decision") else "Tactical recommendation selected"
                details = {key: payload.get(key) for key in ("request_id", "candidate_id",
                    "cpu_candidate_id", "changed_cpu_decision", "final_owner", "behavior",
                    "target_id", "expected_effect")}
        elif kind == "agent.decision":
            action = payload.get("action")
            summary = f"Final behaviour source={payload.get('selected_execution_mode') or 'unknown'}"
            details = {key: payload.get(key) for key in ("selected_execution_mode", "action",
                "candidate_id", "execution_id", "note", "screenshot_ref", "screenshot_available")}
        elif kind == "spatial.world_state":
            pass
        if kind in {"cpu.action_selection", "tactical.recommendation_selection", "agent.decision"}:
            component = "cpu" if kind == "cpu.action_selection" else (
                "tactical_llm" if kind == "tactical.recommendation_selection" else
                str(payload.get("selected_execution_mode") or "unknown"))
            related_assessments = assessments.get((game, episode_id, obs), [])
            if related_assessments:
                assessment = related_assessments[-1]
                details["visual_appropriateness"] = assessment.get("visual_appropriateness", "unclear")
                details["visual_evidence_basis"] = assessment.get("visual_evidence_basis")
                details["visual_assessment_classification"] = assessment.get("classification")
                details["causal_status"] = assessment.get("causal_status")
            else:
                details["visual_appropriateness"] = "unclear"
                details["visual_evidence_basis"] = "no independent screenshot assessment linked to this observation"
            details["component"] = component

        context_record = payload.get("context_management")
        if kind in {"model.response", "tactical.response"} and isinstance(context_record, dict):
            request_type = str(payload.get("request_type") or
                ("tactical" if kind == "tactical.response" else ""))
            group_id = payload.get("functional_group") or {
                "objective_understanding": "G1", "lifecycle_recovery": "G2",
                "entity_discovery": "G2", "rejection_investigation": "G2",
                "strategy_reassessment": "G3", "minimal_coaching": "G3",
                "indicator_discovery": "G5", "mechanics_discovery": "G6",
                "tactical": "G3",
            }.get(request_type, "G3")
            groups = [group_id]
            compactions = context_record.get("compactions") or []
            failed = payload.get("state") in {"failed", "timeout", "timed_out"}
            if failed:
                summary = f"{group_id} inference context failed after {len(compactions)} compaction step(s)"
            elif compactions:
                summary = f"{group_id} inference context compacted {len(compactions)} time(s)"
            else:
                summary = f"{group_id} inference context validated at {context_record.get('utilization', 0):.0%} utilization"
            details = {"context_management": context_record,
                "provider_usage": payload.get("usage"), "request_type": request_type,
                "failed": failed}

        if summary:
            timeline.append({"game_id": game, "episode_id": episode_id,
                "elapsed_s": elapsed_s, "group_ids": sorted(set(groups)),
                "event_type": kind, "summary": summary, "details": details,
                "event_ids": refs, "correlations": event_ref(event),
                "sequence": event.get("sequence")})

    # Construct per-game snapshots and quantitative signal summaries.
    for game, game_row in per_game.items():
        game_events = [(episode_id, event) for episode_id, rows in events_by_episode.items()
            for event in rows if str(event.get("game_id") or "unknown") == game]
        game_events.sort(key=lambda item: (float(item[1].get("elapsed_gameplay_s") or 0),
                                           int(item[1].get("sequence") or 0)))
        payload_events = [(episode_id, event, payload_of(event)) for episode_id, event in game_events]
        groups = game_row["groups"]

        for episode, event, payload in payload_events:
            context_record = payload.get("context_management")
            if not isinstance(context_record, dict):
                continue
            request_type = str(payload.get("request_type") or
                ("tactical" if event.get("event_type") == "tactical.response" else ""))
            group_id = payload.get("functional_group") or {
                "objective_understanding": "G1", "lifecycle_recovery": "G2",
                "entity_discovery": "G2", "rejection_investigation": "G2",
                "strategy_reassessment": "G3", "minimal_coaching": "G3",
                "indicator_discovery": "G5", "mechanics_discovery": "G6",
                "tactical": "G3",
            }.get(request_type, "G3")
            record = {"episode_id": episode, "request_id": payload.get("request_id"),
                "request_type": request_type, "state": payload.get("state"),
                "estimate": context_record,
                "provider_usage": payload.get("usage"),
                "latency_s": payload.get("latency_s"),
                "event_id": event.get("event_id")}
            groups[group_id]["context_management_events"].append(record)
            if payload.get("state") in {"failed", "timeout", "timed_out"}:
                groups[group_id]["context_management_failures"].append(record)
            groups[group_id]["context_compaction_count"] += len(
                context_record.get("compactions") or [])

        objective_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") in {"objective.initialized", "objective.provisional", "strategy.objectives",
                "objective.updated", "objective.revised", "objective.validated"}]
        initial = next(((event, payload) for _, event, payload in objective_rows
            if event.get("event_type") == "objective.initialized"), None)
        provisional = next(((event, payload) for _, event, payload in objective_rows
            if event.get("event_type") == "objective.provisional"), None)
        g1 = groups["G1"]
        g1.update({"initial_objective": (initial[1].get("primary_objective") or initial[1].get("objective")
                if initial else provisional[1].get("text") if provisional else None),
            "objective_status": "validated" if initial else "provisional" if provisional else "not_observed",
            "initialization_event_id": initial[0].get("event_id") if initial else None,
            "initialization_latency_s": initial[1].get("latency_s") if initial else None,
            "refinement_count": sum(event.get("event_type") != "objective.provisional" for _, event, _ in objective_rows) - int(bool(initial)),
            "refinements": [{"elapsed_s": event.get("elapsed_gameplay_s"),
                "previous": payload.get("previous"), "current": payload.get("current") or payload.get("objective"),
                "reason": payload.get("reason"), "event_id": event.get("event_id")}
                for _, event, payload in objective_rows if event.get("event_type") not in {"objective.provisional", "objective.initialized"}]})

        spatial_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") == "spatial.world_state"]
        lifecycle_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") in {"lifecycle.evidence", "lifecycle.transition"}]
        lifecycle_decisions = [(episode, event, payload, (payload.get("hybrid") or {}).get("lifecycle") or {})
            for episode, event, payload in payload_events if event.get("event_type") == "agent.decision" and
                ((payload.get("hybrid") or {}).get("lifecycle") or {}).get("state")]
        entity_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") == "visual.entity_track"]
        state_counts = Counter(str(payload.get("state") or "unknown") for _, _, payload in lifecycle_rows)
        lifecycle_time_samples = lifecycle_decisions or [(episode, event, payload, payload)
            for episode, event, payload in lifecycle_rows]
        state_seconds: Counter = Counter()
        for episode_id in {sample[0] for sample in lifecycle_time_samples}:
            samples = sorted((sample for sample in lifecycle_time_samples if sample[0] == episode_id),
                key=lambda sample: float(sample[1].get("elapsed_gameplay_s") or 0))
            for left, right in zip(samples, samples[1:]):
                start_s, end_s = left[1].get("elapsed_gameplay_s"), right[1].get("elapsed_gameplay_s")
                if isinstance(start_s, (int, float)) and isinstance(end_s, (int, float)) and end_s >= start_s:
                    state_seconds[str(left[3].get("state") or "unknown")] += end_s - start_s
        measured_lifecycle_s = sum(state_seconds.values())
        uncertain_fraction = ((state_seconds.get("uncertain", 0) + state_seconds.get("unknown", 0)) /
            measured_lifecycle_s if measured_lifecycle_s else None)
        latest_spatial = spatial_rows[-1][2] if spatial_rows else {}
        player = {"track_id": latest_spatial.get("player_track_id"),
            "identity_confidence": latest_spatial.get("player_identity_confidence"),
            "identity_provenance": latest_spatial.get("player_identity_provenance"),
            "position": None, "position_event_id": None}
        position_rows = [(episode, event, payload) for episode, event, payload in spatial_rows
            if isinstance(payload.get("player_position_available"), bool)]
        position_available = sum(bool(payload.get("player_position_available"))
            for _, _, payload in position_rows)
        position_coverage = (position_available / len(position_rows) if position_rows else None)
        lifecycle_state_by_observation = {}
        for _, event, payload, lifecycle in lifecycle_decisions:
            observation_id = (payload.get("observation_id") or
                (event.get("correlations") or {}).get("observation_id"))
            if observation_id:
                lifecycle_state_by_observation[str(observation_id)] = str(
                    lifecycle.get("state") or "unknown")
        active_position_rows = [(event, payload) for _, event, payload in position_rows
            if lifecycle_state_by_observation.get(str(payload.get("source_observation_id") or
                (event.get("correlations") or {}).get("observation_id"))) == "active"]
        active_position_available = sum(bool(payload.get("player_position_available"))
            for _, payload in active_position_rows)
        active_position_coverage = (active_position_available / len(active_position_rows)
            if active_position_rows else None)
        identity_candidate_rows: list[dict[str, Any]] = []
        semantic_claim_accepted = semantic_claim_rejected = 0
        semantic_rejection_reasons: Counter = Counter()
        reassociation_rows: list[dict[str, str]] = []
        for _, event, payload in spatial_rows:
            diagnostics = payload.get("identity_diagnostics")
            if not isinstance(diagnostics, dict):
                continue
            claims = diagnostics.get("semantic_claims") or {}
            semantic_claim_accepted += int(claims.get("accepted_count") or 0)
            semantic_claim_rejected += int(claims.get("rejected_count") or 0)
            semantic_rejection_reasons.update(claims.get("rejected_reasons") or {})
            reassociation_rows.extend((diagnostics.get("reassociation") or {}).get("accepted", ()))
            for candidate in diagnostics.get("candidate_samples") or ():
                if isinstance(candidate, dict):
                    identity_candidate_rows.append({**candidate,
                        "observation_id": payload.get("source_observation_id"),
                        "event_id": event.get("event_id")})
        identity_candidate_rows.sort(key=lambda row: (
            not bool(row.get("input_dispatch_ids")),
            not bool(row.get("semantic_confidence")),
            row.get("identity_confidence", 0)))
        identity_diagnostics_summary = {
            "observed_snapshots": sum(isinstance(payload.get("identity_diagnostics"), dict)
                                       for _, _, payload in spatial_rows),
            "candidate_observation_count": len(identity_candidate_rows),
            "input_correlated_candidate_count": sum(
                bool(row.get("input_dispatch_ids")) for row in identity_candidate_rows),
            "semantic_claims_accepted": semantic_claim_accepted,
            "semantic_claims_rejected": semantic_claim_rejected,
            "semantic_claim_rejection_reasons": dict(semantic_rejection_reasons),
            "track_reassociations": reassociation_rows[:12],
            "representative_candidates": identity_candidate_rows[:8],
        }
        latest_tracks: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
        role_counts: Counter = Counter()
        for _, event, payload in entity_rows:
            role = str(payload.get("semantic_role") or payload.get("entity_type") or "unknown")
            role_counts[role] += 1
            track_id = str(payload.get("track_id") or f"{role}:{payload.get('source_frame_id')}")
            latest_tracks[track_id] = (event, payload)
            if role == "player":
                player.update({"track_id": payload.get("track_id"),
                    "position": payload.get("centroid_viewport_px"),
                    "position_event_id": event.get("event_id")})
        relevant_entities = {}
        for track_id, (event, payload) in sorted(latest_tracks.items()):
            role = str(payload.get("semantic_role") or payload.get("entity_type") or "unknown")
            position = payload.get("centroid_viewport_px")
            relation = None
            if (position and player.get("position") and role != "player" and
                    payload.get("source_frame_id") == next((row.get("source_frame_id") for _, row in
                        ((e, p) for _, e, p in entity_rows) if row.get("track_id") == player.get("track_id")), None)):
                relation = [round(float(position[i]) - float(player["position"][i]), 2) for i in range(2)]
            relevant_entities[track_id] = {"role": role, "state": payload.get("state"),
                "position": position, "relative_to_player_px": relation,
                "source_frame_id": payload.get("source_frame_id") or payload.get("event_frame_id"),
                "event_id": event.get("event_id")}
        spatial_times = [float(event.get("elapsed_gameplay_s")) for _, event, _ in spatial_rows
            if isinstance(event.get("elapsed_gameplay_s"), (int, float))]
        intervals = [right - left for left, right in zip(spatial_times, spatial_times[1:]) if right >= left]
        freshness_ages = []
        for _, event, payload in spatial_rows:
            capture = payload.get("source_capture_monotonic_s")
            emitted = event.get("timestamp_monotonic")
            if isinstance(capture, (int, float)) and isinstance(emitted, (int, float)) and emitted >= capture:
                freshness_ages.append(round(emitted - capture, 4))
        groups["G2"].update({"lifecycle_state_counts": dict(state_counts),
            "lifecycle_state_seconds": {key: round(value, 3) for key, value in state_seconds.items()},
            "uncertain_lifecycle_time_fraction": round(uncertain_fraction, 4) if uncertain_fraction is not None else None,
            "lifecycle_gate_status": lifecycle_confirmation_gates.get(game, {}).get("diagnostic_status", "not_observed"),
            "lifecycle_rejection_gates": lifecycle_confirmation_gates.get(game, {}).get("rejection_gates", {}),
            "player_identity": player,
            "player_position_observations": len(position_rows),
            "player_position_available_count": position_available,
            "player_position_coverage": (round(position_coverage, 4)
                if position_coverage is not None else None),
            "active_player_position_observations": len(active_position_rows),
            "active_player_position_available_count": active_position_available,
            "gameplay_player_position_coverage": (round(active_position_coverage, 4)
                if active_position_coverage is not None else None),
            "relevant_entities": relevant_entities,
            "entity_update_counts_by_role": dict(role_counts),
            "spatial_snapshot_count": len(spatial_rows),
            "spatial_update_interval_s_mean": (round(sum(intervals) / len(intervals), 4) if intervals else None),
            "spatial_source_freshness_s_max": max(freshness_ages, default=None),
            "latest_spatial_observation_id": latest_spatial.get("source_observation_id"),
            "player_identity_diagnostics": identity_diagnostics_summary})

        behavior_by_observation: dict[tuple[str, str], dict[str, Any]] = {}
        for episode_id, event, payload in payload_events:
            kind = event.get("event_type")
            observation_id = str(payload.get("observation_id") or (event.get("correlations") or {}).get("observation_id") or "")
            behavior_key = (episode_id, observation_id)
            if kind == "cpu.action_selection":
                chosen = payload.get("candidate_id")
                candidates = [row for row in payload.get("candidate_scores", []) if isinstance(row, dict) and row.get("candidate_id") != chosen]
                alternative = max(candidates, key=lambda row: float(row.get("score", float("-inf"))), default=None)
                chosen_row = next((row for row in payload.get("candidate_scores", [])
                    if isinstance(row, dict) and row.get("candidate_id") == chosen), None)
                behavior_by_observation.setdefault(behavior_key, {}).update({
                    "selected_candidate_id": chosen, "cpu_selected_candidate_id": chosen,
                    "trial_id": payload.get("trial_id"),
                    "observation_id": observation_id,
                    "cpu_selected_action": payload.get("selected_action"),
                    "selected_action": payload.get("selected_action"),
                    "behavior": payload.get("behavior") or ((chosen_row or {}).get("behavior_metadata") or {}).get("behavior"),
                    "behavior_type": payload.get("behavior_type") or ((chosen_row or {}).get("behavior_metadata") or {}).get("behavior_type"),
                    "objective": payload.get("behavior_objective") or ((chosen_row or {}).get("behavior_metadata") or {}).get("behavior_objective"),
                    "intended_effect": payload.get("expected_effect"),
                    "expected_effect": payload.get("expected_effect"),
                    "target_id": payload.get("target_id") or ((chosen_row or {}).get("behavior_metadata") or {}).get("target_id"),
                    "target": payload.get("target") or (chosen_row.get("target") if chosen_row else None),
                    "selection_rationale": payload.get("selection_rationale") or payload.get("decision_rationale") or
                        _functional_score_rationale(chosen_row),
                    "decision_source": "cpu",
                    "strongest_alternative": ({"candidate_id": alternative.get("candidate_id"),
                        "score": alternative.get("score"), "action": alternative.get("action"),
                        "expected_effect": alternative.get("expected_effect")} if alternative else None),
                    "event_id": event.get("event_id"), "elapsed_s": event.get("elapsed_gameplay_s"),
                    "selection_event_id": event.get("event_id")})
            elif kind == "tactical.recommendation_selection":
                row = behavior_by_observation.setdefault(behavior_key, {})
                row.update({"tactical_selected": bool(payload.get("selected")),
                    "observation_id": observation_id,
                    "tactical_changed_decision": bool(payload.get("changed_cpu_decision")),
                    "tactical_candidate_id": payload.get("candidate_id"),
                    "tactical_recommendation": {"behavior": payload.get("behavior"),
                        "target_id": payload.get("target_id"),
                        "expected_effect": payload.get("expected_effect"),
                        "candidate_id": payload.get("candidate_id"),
                        "selected": bool(payload.get("selected")),
                        "changed_cpu_decision": bool(payload.get("changed_cpu_decision"))},
                    "influence_source": "tactical_llm" if payload.get("changed_cpu_decision") else row.get("influence_source"),
                    "decision_source": "tactical_llm" if payload.get("changed_cpu_decision") else row.get("decision_source", "cpu"),
                    "tactical_event_id": event.get("event_id")})
                if payload.get("changed_cpu_decision"):
                    row.update({"behavior": payload.get("behavior") or row.get("behavior"),
                        "target_id": payload.get("target_id") or row.get("target_id"),
                        "expected_effect": payload.get("expected_effect") or row.get("expected_effect")})
            elif kind == "agent.decision":
                row = behavior_by_observation.setdefault(behavior_key, {})
                hybrid = payload.get("hybrid") if isinstance(payload.get("hybrid"), dict) else {}
                final_candidate = payload.get("candidate_id") or hybrid.get("selected_candidate_id")
                row.update({"final_action": payload.get("action"),
                    "selected_action": payload.get("action") or row.get("selected_action"),
                    "observation_id": observation_id,
                    "behavior": payload.get("behavior") or row.get("behavior"),
                    "target_id": payload.get("target_id") or row.get("target_id"),
                    "final_mode": payload.get("selected_execution_mode"),
                    "execution_owner": payload.get("execution_lifecycle_owner") or hybrid.get("execution_lifecycle_owner") or payload.get("selected_execution_mode"),
                    "execution_id": payload.get("execution_id") or hybrid.get("execution_id"),
                    "final_candidate_id": final_candidate,
                    "arbitration_reason": (payload.get("arbitration_reason") or hybrid.get("arbitration_reason") or
                        payload.get("note") or hybrid.get("note")),
                    "final_trial_id": payload.get("candidate_trial_id") or payload.get("trial_id"),
                    "decision_source": row.get("decision_source") or payload.get("selected_execution_mode"),
                    "decision_event_id": event.get("event_id"),
                    "candidate_id": final_candidate or row.get("selected_candidate_id")})
        observed_behaviours = sorted(behavior_by_observation.items(),
            key=lambda item: (item[0][0], float(item[1].get("elapsed_s") or 0)))
        transitions = []
        previous_behaviour: dict[str, dict[str, Any]] = {}
        signature_fields = ("behavior", "target_id", "selected_action", "expected_effect", "intended_effect", "selection_rationale",
            "decision_source", "strongest_alternative", "final_mode", "behavior_type")
        for (episode_id, _observation_id), row in observed_behaviours:
            row["episode_id"] = episode_id
            linked = assessments.get((game, episode_id, str(row.get("observation_id") or "")), [])
            if linked:
                visual = linked[-1]
                row["visual_appropriateness"] = visual.get("visual_appropriateness", "unclear")
                row["visual_evidence_basis"] = visual.get("visual_evidence_basis")
                row["visual_assessment_classification"] = visual.get("classification")
                row["causal_status"] = visual.get("causal_status")
            else:
                row["visual_appropriateness"] = "unclear"
                row["visual_evidence_basis"] = "no independent screenshot assessment linked to this episode and observation"
                if (game, str(row.get("observation_id") or "")) in observation_episodes and len(
                        observation_episodes[(game, str(row.get("observation_id") or ""))]) > 1:
                    row["visual_assessment_episode_ambiguous"] = True
            previous = previous_behaviour.get(episode_id)
            changed_fields = (["initial"] if previous is None else [field for field in signature_fields
                if previous.get(field) != row.get(field)])
            row["changed_fields"] = changed_fields
            row["behavior_id"] = f"{episode_id}:{row.get('decision_event_id') or row.get('selection_event_id') or row.get('observation_id') or 'unidentified'}"
            row.setdefault("physical_action_event_ids", [])
            row.setdefault("outcome_event_ids", [])
            row.setdefault("observed_outcome", None)
            if changed_fields:
                row["transition_index"] = len(transitions) + 1
                transitions.append(row)
            previous_behaviour[episode_id] = row
        transition_rows = transitions
        groups["G3"]["decision_count"] = len(observed_behaviours)
        groups["G3"]["behaviour_transitions"] = [row for row in transition_rows
            if row.get("selected_action") is not None or row.get("final_action") is not None]
        groups["G3"]["selected_behaviours"] = [{key: row.get(key) for key in (
            "elapsed_s", "behavior", "behavior_type", "target_id", "target", "expected_effect",
            "intended_effect", "selection_rationale", "decision_source", "selected_action",
            "cpu_candidate_id", "final_candidate_id", "final_mode", "execution_owner",
            "visual_appropriateness", "event_id")}
            for row in groups["G3"]["behaviour_transitions"]]
        groups["G3"]["independent_visual_assessments"] = dict(Counter(
            row.get("visual_appropriateness", "unclear") for _, row in observed_behaviours))
        behavior_lifecycle_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") == "behavior.lifecycle"]
        behavior_state_counts = Counter(str(payload.get("state") or "unknown")
            for _, _, payload in behavior_lifecycle_rows)
        behavior_candidate_rows: dict[tuple[str, str, str], dict[str, Any]] = {}
        pool_counts_by_observation: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)

        def behavior_key(candidate_id, episode_id, observation_id):
            return (str(episode_id), str(observation_id or ""), str(candidate_id or ""))

        def behavior_record(episode_id, observation_id, candidate_id):
            if not candidate_id:
                return None
            key = behavior_key(candidate_id, episode_id, observation_id)
            return behavior_candidate_rows.setdefault(key, {
                "episode_id": str(episode_id), "observation_id": str(observation_id or ""),
                "candidate_id": str(candidate_id), "behavior_type": None, "target_id": None,
                "objective": None, "eligible": None, "applicable": None,
                "score": None, "score_components": {}, "candidate_event_ids": [],
                "cpu_selection_event_ids": [], "final_arbitration_event_ids": [],
                "dispatch_event_ids": [], "outcome_event_ids": [],
                "cpu_selected": False, "final_arbitrated": False, "dispatched": False,
                "progress_or_completed": False, "cpu_selection_outcome": "not_observed",
                "cpu_rejection_reason": None, "final_arbitration_outcome": "not_observed",
                "dispatch_outcome": "not_observed",
            })

        for episode_id, event, payload in payload_events:
            kind = event.get("event_type")
            obs_id = str(payload.get("source_observation_id") or payload.get("observation_id") or
                (event.get("correlations") or {}).get("observation_id") or "")
            if kind in {"cpu.dynamic_candidate_evaluation", "cpu.dynamic_candidate_pool"}:
                pool_candidates = (payload.get("behavior_candidates") or payload.get("candidates") or
                    payload.get("added") or [])
                pool_counts_by_observation[(str(episode_id), obs_id)].append({
                    "event_id": event.get("event_id"), "event_type": kind,
                    "candidate_count": payload.get("candidate_count"),
                    "candidate_ids": [str(row.get("candidate_id")) for row in pool_candidates
                        if isinstance(row, dict) and row.get("candidate_id")],
                    "behavior_candidate_ids": [str(row.get("candidate_id")) for row in pool_candidates
                        if isinstance(row, dict) and row.get("candidate_id") and (
                            row.get("behavior_type") or
                            ((row.get("behavior_metadata") or {}).get("behavior_type")
                                if isinstance(row.get("behavior_metadata"), dict) else None) or
                            ":behavior:" in str(row.get("candidate_id")))],
                })
            if kind == "behavior.lifecycle" and payload.get("state") == "candidate_available":
                candidate_id = payload.get("candidate_id") or (event.get("correlations") or {}).get("candidate_id")
                record = behavior_record(episode_id, obs_id, candidate_id)
                if record is not None:
                    record.update({"behavior_type": payload.get("behavior_type") or record.get("behavior_type"),
                        "target_id": payload.get("target_track_id") or record.get("target_id"),
                        "target_entity_type": payload.get("target_entity_type"),
                        "objective": payload.get("objective") or payload.get("behavior_objective") or record.get("objective"),
                        "eligible": payload.get("eligible", record.get("eligible")),
                        "applicable": payload.get("applicable", record.get("applicable")),
                        "source": payload.get("source"),
                        "candidate_key": payload.get("candidate_key")})
                    record["candidate_event_ids"].append(event.get("event_id"))
            if kind == "behavior.lifecycle" and payload.get("state") == "selected":
                candidate_id = payload.get("candidate_id") or (event.get("correlations") or {}).get("candidate_id")
                record = behavior_record(episode_id, obs_id, candidate_id)
                if record is not None:
                    record.update({"behavior_type": payload.get("behavior_type") or record.get("behavior_type"),
                        "target_id": payload.get("target_track_id") or payload.get("target_id") or record.get("target_id"),
                        "objective": payload.get("objective") or record.get("objective"),
                        "objective_id": payload.get("objective_id") or record.get("objective_id"),
                        "trial_id": payload.get("trial_id") or (event.get("correlations") or {}).get("trial_id"),
                        "cpu_selected": True, "cpu_selection_outcome": "selected",
                        "selection_event_id": event.get("event_id")})
                    record["cpu_selection_event_ids"].append(event.get("event_id"))
                    record["candidate_event_ids"].append(event.get("event_id"))
            if kind == "cpu.dynamic_candidate_pool":
                for candidate in (payload.get("behavior_candidates") or payload.get("candidates") or payload.get("added") or []):
                    if not isinstance(candidate, dict) or not candidate.get("candidate_id"):
                        continue
                    if not candidate.get("behavior_type") and ":behavior:" not in str(candidate.get("candidate_id")):
                        continue
                    record = behavior_record(episode_id, obs_id, candidate.get("candidate_id"))
                    if record is not None:
                        record.update({"behavior_type": candidate.get("behavior_type") or record.get("behavior_type"),
                            "target_id": candidate.get("target_track_id") or candidate.get("track_id") or record.get("target_id"),
                            "target_entity_type": candidate.get("entity_type"),
                            "source": candidate.get("behavior_source"),
                            "candidate_key": candidate.get("candidate_key"),
                            "objective": candidate.get("objective") or record.get("objective"),
                            "current_objective": candidate.get("current_objective") or record.get("current_objective"),
                            "current_objective_id": candidate.get("current_objective_id") or record.get("current_objective_id"),
                            "objective_id": candidate.get("objective_id") or record.get("objective_id"),
                            "expected_effect": candidate.get("expected_effect") or record.get("expected_effect"),
                            "eligibility": candidate.get("eligibility") or record.get("eligibility"),
                            "applicability": candidate.get("applicability") or record.get("applicability"),
                            "eligible": candidate.get("eligible", record.get("eligible")),
                            "applicable": candidate.get("applicable", record.get("applicable")),
                            "source": candidate.get("behavior_source") or candidate.get("source") or record.get("source"),
                            "action": candidate.get("action") or record.get("action")})
                        record["candidate_event_ids"].append(event.get("event_id"))
            if kind == "cpu.dynamic_candidate_evaluation":
                for candidate in payload.get("candidates") or []:
                    if not isinstance(candidate, dict) or not candidate.get("candidate_id"):
                        continue
                    metadata = candidate.get("behavior_metadata") if isinstance(candidate.get("behavior_metadata"), dict) else {}
                    if not metadata.get("behavior_type") and ":behavior:" not in str(candidate.get("candidate_id")):
                        continue
                    record = behavior_record(episode_id, obs_id, candidate.get("candidate_id"))
                    if record is not None:
                        record.update({"behavior_type": metadata.get("behavior_type") or record.get("behavior_type"),
                            "target_id": metadata.get("target_id") or candidate.get("track_id") or record.get("target_id"),
                            "objective": metadata.get("behavior_objective") or record.get("objective"),
                        "objective_id": metadata.get("behavior_objective_id") or record.get("objective_id"),
                            "eligible": candidate.get("eligible", record.get("eligible")),
                            "applicable": candidate.get("applicable", record.get("applicable")),
                            "score": candidate.get("score", record.get("score")),
                            "score_components": candidate.get("score_components") or record.get("score_components"),
                            "source": candidate.get("source") or record.get("source")})
                        record["candidate_event_ids"].append(event.get("event_id"))
            if kind == "cpu.action_selection":
                scores = payload.get("candidate_scores") or []
                chosen = str(payload.get("candidate_id") or "")
                chosen_score_row = next((row for row in scores if isinstance(row, dict) and
                    str(row.get("candidate_id") or "") == chosen), {})
                chosen_score = chosen_score_row.get("score", chosen_score_row.get("final_score"))
                for score_row in scores:
                    if not isinstance(score_row, dict) or not score_row.get("candidate_id"):
                        continue
                    metadata = score_row.get("behavior_metadata") if isinstance(score_row.get("behavior_metadata"), dict) else {}
                    candidate_id = str(score_row.get("candidate_id"))
                    if not metadata.get("behavior_type") and ":behavior:" not in candidate_id and not (
                            candidate_id == chosen and payload.get("behavior_type")):
                        continue
                    record = behavior_record(episode_id, obs_id, candidate_id)
                    if record is None:
                        continue
                    record.update({"behavior_type": metadata.get("behavior_type") or
                            (payload.get("behavior_type") if candidate_id == chosen else None) or record.get("behavior_type"),
                        "target_id": metadata.get("target_id") or
                            (payload.get("target_id") if candidate_id == chosen else None) or record.get("target_id"),
                        "objective": metadata.get("behavior_objective") or
                            (payload.get("behavior_objective") if candidate_id == chosen else None) or record.get("objective"),
                        "expected_effect": metadata.get("expected_effect") or score_row.get("expected_effect"),
                        "current_objective": payload.get("objective") or
                            metadata.get("behavior_objective") or record.get("current_objective"),
                        "current_objective_provenance": ("decision_objective" if payload.get("objective") else
                            "candidate_behavior_objective_fallback" if metadata.get("behavior_objective") else
                            record.get("current_objective_provenance")),
                        "objective_id": payload.get("objective_id") or record.get("objective_id"),
                        "eligible": score_row.get("eligible", record.get("eligible")),
                        "eligibility_reason": score_row.get("eligibility_reason"),
                        "applicable": score_row.get("applicable", record.get("applicable")),
                        "score": score_row.get("score", score_row.get("final_score", record.get("score"))),
                        "score_components": score_row.get("score_components") or record.get("score_components"),
                        "score_details": {key: value for key, value in score_row.items()
                            if key not in {"action", "behavior_metadata"}},
                        "action": score_row.get("action"),
                        "cpu_selected": candidate_id == chosen,
                        "cpu_selection_outcome": "selected" if candidate_id == chosen else
                            ("rejected_ineligible" if score_row.get("eligible") is False else
                             "rejected_by_cpu_ranking"),
                        "cpu_rejection_reason": None if candidate_id == chosen else
                            (str(score_row.get("eligibility_reason") or "candidate_not_eligible")
                                if score_row.get("eligible") is False else
                             (f"lower_score_by:{float(chosen_score) - float(score_row.get('score', score_row.get('final_score'))):.6f}_than:{chosen}"
                                if isinstance(chosen_score, (int, float)) and
                                   isinstance(score_row.get("score", score_row.get("final_score")), (int, float)) else
                              f"not_selected_by_cpu:{chosen}")),
                        "cpu_selected_candidate_id": chosen or None,
                        "selection_event_id": event.get("event_id"),
                        "selection_sequence": event.get("sequence"),
                        "trial_id": payload.get("trial_id") if candidate_id == chosen else record.get("trial_id")})
                    if event.get("event_id") not in record["candidate_event_ids"]:
                        record["candidate_event_ids"].append(event.get("event_id"))
                    if candidate_id == chosen:
                        record["cpu_selection_event_ids"].append(event.get("event_id"))

        # Final arbitration is authoritative at agent.decision. A CPU selection
        # is retained as a counterfactual even when lifecycle/controller ownership
        # replaces it before the official action is returned.
        final_decisions = {}
        for episode_id, event, payload in payload_events:
            if event.get("event_type") != "agent.decision":
                continue
            observation_id = str(payload.get("observation_id") or
                (event.get("correlations") or {}).get("observation_id") or "")
            hybrid = payload.get("hybrid") if isinstance(payload.get("hybrid"), dict) else {}
            final_candidate = payload.get("candidate_id") or hybrid.get("selected_candidate_id")
            final_decisions[(str(episode_id), observation_id)] = (event, payload, hybrid, final_candidate)
        for key, record in behavior_candidate_rows.items():
            final = final_decisions.get((record["episode_id"], record["observation_id"]))
            if final:
                event, payload, hybrid, final_candidate = final
                if final_candidate and str(final_candidate) == record["candidate_id"]:
                    record["final_arbitrated"] = True
                    record["final_arbitration_outcome"] = "selected_by_final_arbitration"
                    record["final_arbitration_event_ids"].append(event.get("event_id"))
                    record["final_arbitration_reason"] = "candidate_selected_by_final_arbitration"
                else:
                    owner = payload.get("execution_lifecycle_owner") or hybrid.get("execution_lifecycle_owner")
                    lifecycle = hybrid.get("lifecycle") if isinstance(hybrid.get("lifecycle"), dict) else {}
                    record["final_arbitration_reason"] = (
                        "lifecycle_recovery_owned" if owner == "lifecycle" else
                        str(hybrid.get("arbitration_reason") or payload.get("arbitration_reason") or
                            lifecycle.get("recovery_reason") or "different_candidate_or_execution_owner_selected"))
                    record["final_arbitration_outcome"] = "rejected_by_arbitration"
                    record["final_arbitration_event_ids"].append(event.get("event_id"))
            else:
                record["final_arbitration_reason"] = "no_final_decision_for_observation"
                record["final_arbitration_outcome"] = "not_observed"

        # Some runtimes can fail while constructing the final proposal, before
        # agent.decision exists. Correlate only a nearby failure after the CPU
        # selection and before the next final decision; label this temporal
        # association explicitly because the failure event may lack candidate IDs.
        decisions_by_episode: dict[str, list[int]] = defaultdict(list)
        failures_by_episode: dict[str, list[tuple[int, dict[str, Any], dict[str, Any]]]] = defaultdict(list)
        for episode_id, event, payload in payload_events:
            sequence = event.get("sequence")
            if not isinstance(sequence, int):
                continue
            if event.get("event_type") == "agent.decision":
                decisions_by_episode[str(episode_id)].append(sequence)
            elif event.get("event_type") == "runtime.failure":
                failures_by_episode[str(episode_id)].append((sequence, event, payload))
        for record in behavior_candidate_rows.values():
            sequence = record.get("selection_sequence")
            if not record.get("cpu_selected") or not isinstance(sequence, int) or record.get("final_arbitrated"):
                continue
            next_decision = min((value for value in decisions_by_episode.get(record["episode_id"], [])
                if value > sequence), default=sequence + 17)
            failure = next(((failure_sequence, event, payload)
                for failure_sequence, event, payload in failures_by_episode.get(record["episode_id"], [])
                if sequence < failure_sequence < next_decision and failure_sequence - sequence <= 16), None)
            if failure is None:
                continue
            _, event, payload = failure
            error_type = payload.get("error_type") or payload.get("exception_type") or "runtime_failure"
            error = payload.get("error") or payload.get("message") or "final decision failed before dispatch"
            record.update({"final_arbitration_outcome": "decision_failed_before_final_arbitration",
                "final_arbitration_reason": f"runtime_failure:{error_type}:{error}",
                "final_arbitration_correlation": "temporal_only_no_explicit_candidate_link",
                "final_arbitration_event_ids": [*record.get("final_arbitration_event_ids", []),
                    event.get("event_id")]})

        for episode_id, event, payload in payload_events:
            kind = event.get("event_type")
            if kind not in {"input.dispatched", "action.execution_feedback", "behavior.lifecycle"}:
                continue
            observation_id = str(payload.get("source_observation_id") or payload.get("pre_action_observation_id") or
                payload.get("observation_id") or (event.get("correlations") or {}).get("observation_id") or "")
            candidate_id = str(payload.get("candidate_id") or (event.get("correlations") or {}).get("candidate_id") or "")
            trial_id = str(payload.get("candidate_trial_id") or payload.get("trial_id") or
                (event.get("correlations") or {}).get("trial_id") or "")
            execution_id = str(payload.get("execution_id") or (event.get("correlations") or {}).get("execution_id") or "")
            matching = []
            for key, record in behavior_candidate_rows.items():
                if key[0] != str(episode_id):
                    continue
                if (candidate_id and candidate_id == record["candidate_id"] or
                        trial_id and trial_id == str(record.get("trial_id") or "")):
                    matching.append(record)
                elif observation_id and observation_id == record["observation_id"] and kind == "behavior.lifecycle" and candidate_id == record["candidate_id"]:
                    matching.append(record)
            for record in matching:
                if kind == "input.dispatched":
                    record["dispatched"] = True
                    record["dispatch_outcome"] = "confirmed_input_dispatched"
                    record["dispatch_event_ids"].append(event.get("event_id"))
                    record["execution_id"] = execution_id or record.get("execution_id")
                elif kind == "action.execution_feedback" and payload.get("actual_input") is True:
                    record["execution_feedback_event_ids"] = record.get("execution_feedback_event_ids", []) + [event.get("event_id")]
                    record["execution_id"] = execution_id or record.get("execution_id")
                elif kind == "behavior.lifecycle" and payload.get("state") in {"progress", "completed"}:
                    record["progress_or_completed"] = True
                    record["outcome_event_ids"].append(event.get("event_id"))
                    record["outcome"] = payload.get("state")
                elif kind == "behavior.lifecycle" and payload.get("state") in {
                        "failed", "interrupted", "rejected", "expired"}:
                    record["outcome"] = payload.get("state")
                    record["outcome_reason"] = payload.get("reason") or payload.get("failure_reason")
                    record["outcome_event_ids"].append(event.get("event_id"))

        for record in behavior_candidate_rows.values():
            if not record.get("dispatched"):
                if not record.get("final_arbitrated"):
                    record["dispatch_outcome"] = ("not_dispatched_after_decision_failure"
                        if record.get("final_arbitration_outcome") == "decision_failed_before_final_arbitration"
                        else "not_dispatched_after_arbitration")
                    record.setdefault("dispatch_reason", record.get("final_arbitration_reason"))
                else:
                    record["dispatch_outcome"] = "selected_but_no_confirmed_input_dispatch"
                    record.setdefault("dispatch_reason", record.get("outcome_reason") or
                        "no_matching_input_dispatched_event")

        behavior_records = list(behavior_candidate_rows.values())
        behavior_candidate_ids = {row["candidate_id"] for row in behavior_records}
        behavior_selected_ids = {row["candidate_id"] for row in behavior_records if row["cpu_selected"]}
        behavior_selection_count = sum(bool(row["cpu_selected"]) for row in behavior_records)
        behavior_feedback_execution_ids = {str(payload.get("execution_id"))
            for _, event, payload in payload_events
            if event.get("event_type") == "action.execution_feedback" and
            payload.get("execution_id") and payload.get("candidate_id") and
            str(payload.get("candidate_id")) in behavior_candidate_ids | behavior_selected_ids and
            str(payload.get("state") or "").casefold() not in {"failed", "rejected"}}
        behavior_dispatch_ids = {str(payload.get("candidate_id") or
                (event.get("correlations") or {}).get("candidate_id"))
            for _, event, payload in payload_events
            if event.get("event_type") == "input.dispatched" and
            ((payload.get("candidate_id") or (event.get("correlations") or {}).get("candidate_id")) and
             str(payload.get("candidate_id") or
                (event.get("correlations") or {}).get("candidate_id")) in behavior_candidate_ids | behavior_selected_ids or
             payload.get("execution_id") and str(payload.get("execution_id")) in behavior_feedback_execution_ids)}
        behavior_dispatch_ids.update(str(payload.get("candidate_id"))
            for _, _, payload in behavior_lifecycle_rows
            if payload.get("state") == "physical_dispatch" and payload.get("candidate_id"))
        behavior_progress_ids = {str(payload.get("candidate_id"))
            for _, _, payload in behavior_lifecycle_rows
            if payload.get("state") in {"progress", "completed"} and payload.get("candidate_id")}
        groups["G3"]["reusable_behavior_pipeline"] = {
            "state_counts": dict(behavior_state_counts),
            "source_counts": dict(Counter(str(payload.get("source") or "unknown")
                for _, _, payload in behavior_lifecycle_rows
                if payload.get("state") == "candidate_available")),
            "candidate_count": len(behavior_records),
            "selected_count": behavior_selection_count,
            "cpu_selected_count": behavior_selection_count,
            "distinct_selected_candidate_count": len(behavior_selected_ids),
            "final_arbitrated_count": sum(bool(row["final_arbitrated"]) for row in behavior_records),
            "dispatched_candidate_count": sum(bool(row["dispatched"]) for row in behavior_records),
            "progress_or_completion_count": sum(bool(row["progress_or_completed"]) for row in behavior_records),
            "reported_dynamic_candidate_counts": [item["candidate_count"]
                for items in pool_counts_by_observation.values() for item in items
                if item.get("candidate_count") is not None],
            "candidate_pool_reconciliations": [
                {"episode_id": episode_id, "observation_id": observation_id,
                 "reported_candidate_count": pool_item.get("candidate_count"),
                 "reported_event_id": pool_item.get("event_id"),
                 "reported_event_type": pool_item.get("event_type"),
                 "candidate_ids_in_event": pool_item.get("candidate_ids", []),
                 "behavior_candidate_ids_in_event": pool_item.get("behavior_candidate_ids", []),
                 "scored_behavior_candidate_ids": [record["candidate_id"] for record in behavior_records
                    if record["episode_id"] == episode_id and record["observation_id"] == observation_id and
                    record.get("selection_event_id")],
                 "count_discrepancy": bool(pool_item.get("candidate_count") == 0 and (
                    pool_item.get("behavior_candidate_ids") or any(
                        record["episode_id"] == episode_id and record["observation_id"] == observation_id and
                        record.get("selection_event_id") for record in behavior_records)))}
                for (episode_id, observation_id), items in pool_counts_by_observation.items()
                for pool_item in items],
            "candidate_records": behavior_records,
            "candidate_event_ids": [event.get("event_id") for _, event, payload in behavior_lifecycle_rows
                if payload.get("state") == "candidate_available"][:32] +
                [event.get("event_id") for _, event, payload in payload_events
                 if event.get("event_type") == "cpu.action_selection" and
                 any((isinstance(row, dict) and ((row.get("behavior_metadata") or {}).get("behavior_type") or
                     ":behavior:" in str(row.get("candidate_id")))) for row in payload.get("candidate_scores", []))][:32],
            "selected_event_ids": list(dict.fromkeys(
                [event.get("event_id") for _, event, payload in behavior_lifecycle_rows
                 if payload.get("state") == "selected"] +
                [event.get("event_id") for _, event, payload in payload_events
                 if event.get("event_type") == "cpu.action_selection" and payload.get("candidate_id") in behavior_selected_ids]))[:32],
            "outcome_event_ids": [event.get("event_id") for _, event, payload in behavior_lifecycle_rows
                if payload.get("state") in {"progress", "regression", "completed", "failed", "interrupted"}][:32],
        }
        # Visual assessment coverage is about behavior transitions, not only
        # reusable-behavior candidates. The transition set includes primitive
        # CPU behavior changes that were previously invisible to this metric.
        behavior_obs = {(str(row.get("episode_id") or ""), str(row.get("observation_id") or ""))
            for row in groups["G3"].get("behaviour_transitions", []) if row.get("observation_id")}
        sampled_behavior_windows = [window for window in component_trace_windows
            if str(window.get("game_id") or "").casefold() == str(game).casefold() and
            (window.get("behavior_type") or window.get("behavior") or window.get("candidate_ids"))]
        sampled_behavior_obs = {(str(window.get("episode_id") or ""),
            str(window.get("observation_id") or "")) for window in sampled_behavior_windows}
        missing_visual = Counter()
        for window in sampled_behavior_windows:
            pair = window.get("action_screenshot_pair") or {}
            if not pair.get("pre_action"):
                missing_visual.update(pair.get("missing") or ["pre_action_screenshot_not_retained"])
            if pair.get("pre_action") and not pair.get("post_action"):
                missing_visual.update(pair.get("missing") or ["post_action_screenshot_not_retained"])
            if not pair.get("execution_ids"):
                missing_visual["confirmed_execution_not_linked_to_decision"] += 1
        visual_judgments = 0
        for episode_id, observation_id in behavior_obs:
            linked_rows = assessments.get((game, episode_id, observation_id), [])
            if any(row.get("visual_appropriateness") in {"appropriate", "inappropriate"}
                   for row in linked_rows):
                visual_judgments += 1
            elif linked_rows:
                missing_visual["assessment_returned_unclear"] += 1
            elif (episode_id, observation_id) not in sampled_behavior_obs:
                missing_visual["not_sampled_within_assessment_budget"] += 1
            else:
                missing_visual["assessment_not_returned"] += 1
        opportunity_count = len(behavior_obs)
        groups["G3"]["visual_assessment_coverage"] = {
            "candidate_opportunities": len(behavior_records),
            "candidate_observations": opportunity_count,
            "behavior_transitions": len(groups["G3"].get("behaviour_transitions", [])),
            "behavior_transition_observations": opportunity_count,
            "reusable_behavior_candidate_observations": len({(row["episode_id"], row["observation_id"])
                for row in behavior_records if row.get("observation_id")}),
            "cpu_selected_observations": len({(row["episode_id"], row["observation_id"])
                for row in behavior_records if row.get("cpu_selected") and row.get("observation_id")}),
            "sampled_for_assessment": len(sampled_behavior_obs),
            "assessment_windows": len(sampled_behavior_windows),
            "windows_with_pre_and_post_screenshots": sum(bool(
                (window.get("action_screenshot_pair") or {}).get("pre_action") and
                (window.get("action_screenshot_pair") or {}).get("post_action"))
                for window in sampled_behavior_windows),
            "visual_judgments_returned": visual_judgments,
            "assessment_coverage_fraction": round(visual_judgments / opportunity_count, 4)
                if opportunity_count else None,
            "unavailable_reasons": dict(missing_visual),
        }

        dispatch_rows = [(episode, event, payload) for episode, event, payload in payload_events
            if event.get("event_type") == "input.dispatched"]
        dispatch_rows.sort(key=lambda row: float(row[1].get("elapsed_gameplay_s") or 0))
        behavior_records = [row for _, row in observed_behaviours
            if row.get("selected_action") is not None or row.get("final_action") is not None]

        def action_signature(action):
            if not isinstance(action, dict):
                return None
            for label, keys in (("keyboard", ("key", "keys")),
                    ("mouse", ("button", "buttons", "x", "y", "x1", "y1", "x2", "y2"))):
                values = tuple((key, json.dumps(action.get(key), sort_keys=True, default=str))
                    for key in keys if key in action)
                if values:
                    return label, values
            return (("action", json.dumps(action.get("action"), sort_keys=True, default=str)),) if action.get("action") else None

        for behavior in behavior_records:
            intended = behavior.get("final_action") or behavior.get("selected_action")
            intended_signature = action_signature(intended)
            final_candidate = str(behavior.get("final_candidate_id") or behavior.get("selected_candidate_id") or "")
            final_trial = str(behavior.get("final_trial_id") or behavior.get("trial_id") or "")
            final_execution = str(behavior.get("execution_id") or "")
            correlated = False
            for episode, event, payload in dispatch_rows:
                if episode != behavior.get("episode_id"):
                    continue
                corr = event.get("correlations") or {}
                dispatch_candidate = str(payload.get("candidate_id") or corr.get("candidate_id") or "")
                dispatch_trial = str(payload.get("candidate_trial_id") or payload.get("trial_id") or corr.get("trial_id") or "")
                dispatch_execution = str(payload.get("execution_id") or corr.get("execution_id") or "")
                dispatch_action = payload.get("action")
                identifiers = []
                conflicts = False
                if final_execution:
                    if dispatch_execution:
                        identifiers.append(dispatch_execution == final_execution)
                    elif final_candidate or final_trial:
                        pass
                if final_candidate and dispatch_candidate:
                    identifiers.append(dispatch_candidate == final_candidate)
                if final_trial and dispatch_trial:
                    identifiers.append(dispatch_trial == final_trial)
                if any(value is False for value in identifiers):
                    conflicts = True
                action_matches = (intended_signature is not None and
                    action_signature(dispatch_action) == intended_signature)
                if identifiers and not conflicts and action_matches:
                    behavior["physical_action_event_ids"].append(event.get("event_id"))
                    physical_dispatch_id = payload.get("physical_dispatch_id")
                    if physical_dispatch_id:
                        behavior["physical_dispatch_ids"] = list(dict.fromkeys([
                            *behavior.get("physical_dispatch_ids", []), physical_dispatch_id]))
                    behavior["execution_id"] = behavior.get("execution_id") or dispatch_execution or None
                    correlated = True
            behavior["dispatch_association_status"] = "correlated" if correlated else "unavailable"

            for episode, feedback_event, feedback in payload_events:
                if episode != behavior.get("episode_id"):
                    continue
                if feedback_event.get("event_type") not in {"action.execution_feedback",
                        "action.effect_observed", "learning.action_trial"}:
                    continue
                corr = feedback_event.get("correlations") or {}
                feedback_execution = str(feedback.get("execution_id") or corr.get("execution_id") or "")
                feedback_trial = str(feedback.get("candidate_trial_id") or feedback.get("trial_id") or corr.get("trial_id") or "")
                feedback_candidate = str(feedback.get("candidate_id") or corr.get("candidate_id") or "")
                identity_match = bool(final_execution and feedback_execution == final_execution or
                    final_trial and feedback_trial == final_trial or
                    final_candidate and feedback_candidate == final_candidate)
                feedback_type = feedback_event.get("event_type")
                terminal_outcome = (feedback.get("completion_reason") or feedback.get("termination_reason") or
                    feedback.get("outcome"))
                if identity_match and feedback_type == "learning.action_trial" and terminal_outcome:
                    # Trial termination labels (for example maximum_duration) describe
                    # controller bookkeeping, not an observed gameplay effect.
                    behavior["trial_outcome"] = str(terminal_outcome)
                    behavior["outcome_event_ids"].append(feedback_event.get("event_id"))
                observed = feedback.get("observed_effect") or feedback.get("observed_outcome")
                if feedback_type == "learning.action_trial" and observed and str(observed) == str(terminal_outcome):
                    observed = None
                if identity_match and observed:
                    behavior["outcome_event_ids"].append(feedback_event.get("event_id"))
                    behavior["observed_outcome"] = str(observed)
        dispatch_states = Counter()
        for _, event, payload in payload_events:
            if event.get("event_type") == "action.execution_feedback":
                dispatch_states[str(payload.get("state") or "unknown")] += 1
        action_counts = Counter()
        for _, _, payload in dispatch_rows:
            action = payload.get("action") if isinstance(payload.get("action"), dict) else {}
            label = str(action.get("key") or action.get("action") or action.get("button") or action.get("event") or "unknown")
            action_counts[label] += 1
        dispatch_gaps = []
        for episode_id in sorted({row[0] for row in dispatch_rows}):
            episode_dispatches = [row for row in dispatch_rows if row[0] == episode_id]
            for left, right in zip(episode_dispatches, episode_dispatches[1:]):
                t0, t1 = left[1].get("elapsed_gameplay_s"), right[1].get("elapsed_gameplay_s")
                if isinstance(t0, (int, float)) and isinstance(t1, (int, float)) and t1 - t0 >= 1.0:
                    dispatch_gaps.append({"episode_id": episode_id, "start_s": t0, "end_s": t1,
                        "duration_s": round(t1 - t0, 3), "start_event_id": left[1].get("event_id"),
                        "end_event_id": right[1].get("event_id"),
                        "interpretation": "inter-dispatch gap; continued held input may mean gameplay was not idle"})
        execution_durations = []
        for _, _, payload in payload_events:
            started, completed = payload.get("started_at_monotonic_s"), payload.get("completed_at_monotonic_s")
            if isinstance(started, (int, float)) and isinstance(completed, (int, float)) and completed >= started:
                execution_durations.append(completed - started)
        groups["G4"].update({"confirmed_physical_actions": len(dispatch_rows),
            "action_counts": dict(action_counts), "execution_feedback_states": dict(dispatch_states),
            "execution_failure_count": sum(dispatch_states[state] for state in ("failed", "cancelled", "rejected")),
            "execution_duration_s_mean": round(sum(execution_durations) / len(execution_durations), 4) if execution_durations else None,
            "inter_dispatch_gaps_over_1s": dispatch_gaps[:40],
            "max_inter_dispatch_gap_s": max((row["duration_s"] for row in dispatch_gaps), default=0.0)})
        groups["G4"]["execution_problems"] = [{"event_id": event.get("event_id"),
            "event_type": event.get("event_type"), "state": payload.get("state"),
            "reason": payload.get("reason"), "execution_id": payload.get("execution_id"),
            "observation_id": (event.get("correlations") or {}).get("observation_id")}
            for _, event, payload in payload_events if
            (event.get("event_type") == "action.execution_feedback" and payload.get("state") in
                {"failed", "cancelled", "rejected"}) or
            event.get("event_type") in {"runtime.action_starvation", "runtime.action_failure"}]
        groups["G4"]["gameplay_interruptions"] = dispatch_gaps[:40]

        groups["G5"]["objective_reward_pipeline"] = copy.deepcopy(objective_reward_pipeline.get(game, {}))
        groups["G5"].update({"indicator_measurement_count": sum(1 for _, event, _ in payload_events
                if event.get("event_type") == "reward.indicator_measurement"),
            "valid_measurements": sum(1 for _, event, payload in payload_events
                if event.get("event_type") == "reward.indicator_measurement" and payload.get("valid") is True),
            "attributed_objective_rewards": sum(1 for _, event, payload in payload_events
                if event.get("event_type") in {"reward.objective_event", "learning.objective_reward"}
                and (payload.get("attributed_execution_ids") or payload.get("attributed_trial_ids")))})
        execution_context = {}
        trial_context = {}
        for episode_id, event, payload in payload_events:
            if event.get("event_type") not in {"input.dispatched", "action.execution_feedback"}:
                continue
            execution_id = str(payload.get("execution_id") or
                (event.get("correlations") or {}).get("execution_id") or "")
            candidate_id = str(payload.get("candidate_id") or "")
            trial_id = str(payload.get("candidate_trial_id") or payload.get("trial_id") or "")
            behavior = behavior_by_observation.get((episode_id, str(payload.get("source_observation_id") or
                (event.get("correlations") or {}).get("observation_id") or "")), {})
            context = {"action": payload.get("action") or behavior.get("selected_action"),
                "intended_effect": payload.get("intended_effect") or behavior.get("intended_effect"),
                "candidate_id": candidate_id or behavior.get("selected_candidate_id"),
                "event_id": event.get("event_id"), "episode_id": episode_id}
            if execution_id:
                execution_context[(episode_id, execution_id)] = context
            if trial_id:
                trial_context[(episode_id, trial_id)] = context
        progress_events = []
        for episode_id, event, payload in payload_events:
            kind = event.get("event_type")
            if kind not in {"reward.indicator_measurement", "reward.objective_event",
                            "learning.objective_reward", "objective.progress",
                            "objective.indicator_measurement"}:
                continue
            corr = event.get("correlations") or {}
            execution_ids = payload.get("attributed_execution_ids") or []
            if isinstance(execution_ids, str):
                execution_ids = [execution_ids]
            trial_ids = payload.get("attributed_trial_ids") or []
            if isinstance(trial_ids, str):
                trial_ids = [trial_ids]
            behavior = next((execution_context.get((episode_id, str(ident))) for ident in execution_ids
                if (episode_id, str(ident)) in execution_context), None)
            if behavior is None:
                behavior = next((trial_context.get((episode_id, str(ident))) for ident in trial_ids
                    if (episode_id, str(ident)) in trial_context), None)
            if behavior is None:
                observation_id = str(payload.get("observation_id") or corr.get("observation_id") or "")
                behavior = behavior_by_observation.get((episode_id, observation_id))
            progress_events.append({"event_id": event.get("event_id"), "event_type": kind,
                "elapsed_s": event.get("elapsed_gameplay_s"),
                "indicator_id": payload.get("indicator_id"), "valid": payload.get("valid"),
                "value": payload.get("value"), "delta": payload.get("delta"),
                "reward": payload.get("reward"), "outcome": payload.get("outcome"),
                "execution_ids": execution_ids, "trial_ids": trial_ids,
                "associated_behaviour": ({"intended_effect": behavior.get("intended_effect"),
                    "action": behavior.get("action") or behavior.get("selected_action"),
                    "candidate_id": behavior.get("candidate_id") or behavior.get("selected_candidate_id"),
                    "source_event_id": behavior.get("event_id")} if behavior else None),
                "association_status": "linked" if behavior and (execution_ids or trial_ids) else
                    "observation_only" if behavior else "unattributed"})
        groups["G5"]["progress_events"] = progress_events
        groups["G5"]["attributed_behaviour_outcomes"] = [row for row in progress_events
            if row["association_status"] == "linked"]

        learning_rows = [(event, payload) for _, event, payload in payload_events
            if str(event.get("event_type") or "").startswith("learning.") or
                event.get("event_type") in {"cpu.learning_update", "mechanics.learned"}]
        learning_types = Counter(str(event.get("event_type")) for event, _ in learning_rows)
        learning_updates = [(event, payload) for event, payload in learning_rows
            if event.get("event_type") in {"learning.objective_reward", "learning.rejection_penalty_applied",
                "learning.action_sequence", "learning.mechanics_hypothesis", "learning.context_reused",
                "cpu.learning_update", "mechanics.learned"} and payload.get("learning_applied", True)]
        cpu_selections = [(event, payload) for _, event, payload in payload_events
            if event.get("event_type") == "cpu.action_selection"]
        resulting_changes = []
        for learning_event, learning_payload in learning_updates:
            candidate_ids = set()
            if learning_payload.get("candidate_id"):
                candidate_ids.add(str(learning_payload["candidate_id"]))
            for update in learning_payload.get("sequence_updates", []) if isinstance(learning_payload.get("sequence_updates"), list) else []:
                if isinstance(update, dict) and update.get("candidate_id"):
                    candidate_ids.add(str(update["candidate_id"]))
            if not candidate_ids:
                continue
            learning_time = learning_event.get("elapsed_gameplay_s")
            for candidate_id in sorted(candidate_ids):
                def recorded_score(selection):
                    return next((row.get("score") for row in selection[1].get("candidate_scores", [])
                        if isinstance(row, dict) and str(row.get("candidate_id")) == candidate_id and
                        isinstance(row.get("score"), (int, float))), None)
                before = next((selection for selection in reversed(cpu_selections)
                    if (learning_time is None or (selection[0].get("elapsed_gameplay_s") is not None and
                        selection[0].get("elapsed_gameplay_s") < learning_time)) and recorded_score(selection) is not None), None)
                after = next((selection for selection in cpu_selections
                    if learning_time is None or (selection[0].get("elapsed_gameplay_s") is not None and
                        selection[0].get("elapsed_gameplay_s") > learning_time) if recorded_score(selection) is not None), None)
                if before and after and recorded_score(before) != recorded_score(after):
                    resulting_changes.append({"candidate_id": candidate_id,
                        "score_before": recorded_score(before), "score_after": recorded_score(after),
                        "delta": round(float(recorded_score(after)) - float(recorded_score(before)), 6),
                        "learning_event_id": learning_event.get("event_id"),
                        "decision_event_id": after[0].get("event_id"),
                        "causal_status": "temporally_associated_not_proven"})
        behavioural_adaptations = []
        for learning_event, learning_payload in learning_updates:
            learning_time = learning_event.get("elapsed_gameplay_s")
            before = next((row for row in reversed(cpu_selections)
                if learning_time is None or (row[0].get("elapsed_gameplay_s") is not None and
                    row[0].get("elapsed_gameplay_s") < learning_time)), None)
            after = next((row for row in cpu_selections
                if learning_time is None or (row[0].get("elapsed_gameplay_s") is not None and
                    row[0].get("elapsed_gameplay_s") > learning_time)), None)
            if after is None:
                continue
            before_payload = before[1] if before else {}
            after_payload = after[1]
            before_action = before_payload.get("selected_action")
            after_action = after_payload.get("selected_action")
            before_candidate = before_payload.get("candidate_id")
            after_candidate = after_payload.get("candidate_id")
            changed = before is not None and (before_candidate != after_candidate or before_action != after_action)
            behavioural_adaptations.append({"learning_event_id": learning_event.get("event_id"),
                "decision_event_id": after[0].get("event_id"),
                "candidate_id": learning_payload.get("candidate_id"),
                "before_candidate_id": before_candidate, "after_candidate_id": after_candidate,
                "before_action": before_action, "after_action": after_action,
                "behaviour_changed": changed,
                "causal_status": "temporally_associated_not_proven"})
        groups["G6"].update({"learning_event_counts": dict(learning_types),
            "learning_updates": len(learning_updates),
            "objective_learning_enabled": bool((groups["G5"].get("objective_reward_pipeline") or {}).get("objective_learning_enabled")),
            "objective_learning_updates": int((groups["G5"].get("objective_reward_pipeline") or {}).get("objective_learning_updates", 0)),
            "objective_learning_status": "unknown",
            "learned_mechanics": [{"hypothesis": payload.get("hypothesis") or payload.get("mechanic"),
                "state": payload.get("state") or payload.get("outcome"), "event_id": event.get("event_id")}
                for event, payload in learning_rows if event.get("event_type") in {
                    "learning.mechanics_hypothesis", "mechanics.learned"}],
            "adaptation_outcomes": [{"event_type": event.get("event_type"),
                "state": payload.get("state") or payload.get("outcome") or payload.get("event"),
                "candidate_id": payload.get("candidate_id"), "event_id": event.get("event_id")}
                for event, payload in learning_rows if event.get("event_type") in {
                    "learning.action_sequence", "learning.action_trial", "learning.rejection_selection",
                    "learning.rejection_penalty_applied"}],
            "resulting_decision_changes": resulting_changes,
            "behavioural_adaptations": behavioural_adaptations})

        # Derive actionable hypotheses from repeatedly observed barriers. These
        # are impact priorities, not estimates of measured score gain.
        findings = []
        def add_finding(group, key, status, impact, evidence, recommendation, frequency=1,
                        *, priority="medium", root_cause_key=None, depends_on=None):
            findings.append({"game_id": game, "group_id": group, "finding_id": f"{game}:{key}", "status": status,
                "expected_normalized_score_impact": impact, "normalized_score_impact_measured": None,
                "priority": priority, "root_cause_key": root_cause_key or f"{game}:{key}",
                "depends_on": list(depends_on or []),
                "frequency": frequency, "evidence_references": [str(ref) for ref in evidence if ref],
                "recommended_action": recommendation})
        latency = g1.get("initialization_latency_s")
        if isinstance(latency, (int, float)) and latency >= 15:
            add_finding("G1", "late_objective_initialization", "observed_weakness", "high_potential",
                [g1.get("initialization_event_id")],
                "Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency.")
        lifecycle_events = len(lifecycle_time_samples)
        uncertain = state_seconds.get("uncertain", 0) + state_seconds.get("unknown", 0)
        if lifecycle_events and uncertain_fraction is not None and uncertain_fraction >= .5:
            add_finding("G2", "lifecycle_uncertainty", "observed_weakness", "high_potential",
                [event.get("event_id") for _, event, payload in lifecycle_rows
                    if payload.get("state") in {"uncertain", "unknown"}][:8],
                "Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation.", uncertain)
        if spatial_rows and not player.get("track_id") and latest_spatial.get("provisional_entity_count", 0):
            add_finding("G2", "player_identity_unresolved", "evidence_backed_capability_gap", "high_potential",
                [event.get("event_id") for _, event, _ in spatial_rows[-4:]],
                "Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts.", len(spatial_rows))
        bad_visual = groups["G3"]["independent_visual_assessments"].get("inappropriate", 0)
        if bad_visual:
            add_finding("G3", "visually_inappropriate_behaviour", "independently_assessed_failure", "high_potential",
                [row.get("decision_event_id") for row in groups["G3"]["behaviour_transitions"]
                    if row.get("visual_appropriateness") == "inappropriate"][:8],
                "Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs.", bad_visual)
        behavior_pipeline = groups["G3"].get("reusable_behavior_pipeline", {})
        selected_behavior_rows = [row for row in behavior_pipeline.get("candidate_records", [])
            if row.get("cpu_selected")]
        decision_failures = [row for row in selected_behavior_rows
            if row.get("final_arbitration_outcome") == "decision_failed_before_final_arbitration"]
        if decision_failures:
            failure_reasons = list(dict.fromkeys(str(row.get("dispatch_reason") or
                row.get("final_arbitration_reason") or "decision failed before final arbitration")
                for row in decision_failures))
            add_finding("G4", "reusable_behavior_decision_failed_before_arbitration",
                "confirmed_runtime_failure", "high_potential",
                [event_id for row in decision_failures
                    for event_id in row.get("final_arbitration_event_ids", [])],
                "A reusable behavior was CPU-selected, then decision processing failed before final arbitration and physical dispatch. "
                f"Recorded failure: {'; '.join(failure_reasons)}. Inspect the benchmark source revision's decision-selection path; "
                "the trace does not show an alternate final owner, selected candidate, or physical input.", len(decision_failures),
                priority="high", root_cause_key=f"{game}:decision_failure_before_behavior_arbitration")
        elif (behavior_pipeline.get("candidate_count", 0) > 0 and
                behavior_pipeline.get("cpu_selected_count", behavior_pipeline.get("selected_count", 0)) == 0):
            add_finding("G3", "reusable_behavior_not_selected", "observed_failure", "high_potential",
                behavior_pipeline.get("candidate_event_ids", [])[:8],
                "No reusable behavior was selected by CPU scoring despite behavior candidates being created. Inspect eligibility and score components, then compare CPU selection with final arbitration; do not count candidate generation as execution.",
                behavior_pipeline["candidate_count"])
        elif (behavior_pipeline.get("cpu_selected_count", behavior_pipeline.get("selected_count", 0)) >
                behavior_pipeline.get("final_arbitrated_count", 0) and
                any(row.get("final_arbitration_event_ids") and
                    row.get("final_arbitration_outcome") not in {
                        "decision_failed_before_final_arbitration", "not_observed"}
                    for row in behavior_pipeline.get("candidate_records", []))):
            add_finding("G4", "reusable_behavior_not_arbitrated", "observed_failure", "high_potential",
                behavior_pipeline.get("selected_event_ids", [])[:8],
                "CPU selected a reusable behavior but final arbitration selected another owner or candidate. Follow the same observation, candidate and trial IDs; preserve the arbitration reason and distinguish suppression from dispatch failure.",
                behavior_pipeline["cpu_selected_count"] - behavior_pipeline.get("final_arbitrated_count", 0))
        elif behavior_pipeline.get("final_arbitrated_count", 0) > behavior_pipeline.get("dispatched_candidate_count", 0):
            add_finding("G4", "reusable_behavior_not_dispatched", "observed_failure", "high_potential",
                behavior_pipeline.get("selected_event_ids", [])[:8],
                "A reusable behavior reached final arbitration but lacks correlated physical dispatch. Follow candidate, trial and execution IDs and record the explicit executor outcome.",
                behavior_pipeline["final_arbitrated_count"] - behavior_pipeline.get("dispatched_candidate_count", 0))
        elif behavior_pipeline.get("dispatched_candidate_count", 0) > behavior_pipeline.get("progress_or_completion_count", 0):
            add_finding("G5", "reusable_behavior_effect_unverified", "insufficient_evidence", "unknown",
                behavior_pipeline.get("selected_event_ids", [])[:8],
                "Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists.",
                behavior_pipeline["dispatched_candidate_count"] - behavior_pipeline.get("progress_or_completion_count", 0))
        elif groups["G3"]["behaviour_transitions"] and not any(row.get("visual_appropriateness") != "unclear"
                for row in groups["G3"]["behaviour_transitions"]):
            add_finding("G3", "visual_quality_not_assessed", "insufficient_evidence", "unknown",
                [row.get("decision_event_id") for row in groups["G3"]["behaviour_transitions"][:4]],
                "Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change.", len(groups["G3"]["behaviour_transitions"]))
        if groups["G4"]["execution_failure_count"]:
            add_finding("G4", "physical_execution_failures", "observed_failure", "high_potential",
                [event.get("event_id") for _, event, payload in payload_events
                    if event.get("event_type") == "action.execution_feedback" and payload.get("state") in
                        {"failed", "cancelled", "rejected"}][:8],
                "Fix the executor failure path and validate that the selected command receives confirmed physical dispatch and terminal feedback.",
                groups["G4"]["execution_failure_count"])
        if groups["G4"]["max_inter_dispatch_gap_s"] >= 5:
            add_finding("G4", "long_inter_dispatch_gap", "observed_gap_needs_interpretation", "high_potential",
                [ref for gap in sorted(dispatch_gaps, key=lambda row: -row["duration_s"])[:4]
                    for ref in (gap["start_event_id"], gap["end_event_id"])],
                "Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action.",
                len(dispatch_gaps))
        pipeline = groups["G5"].get("objective_reward_pipeline", {})
        measurement_attempts = int(pipeline.get("measurement_attempts") or
            (pipeline.get("measurements", 0) + pipeline.get("measurement_skips", 0)))
        g5_finding = None
        if initial and pipeline and measurement_attempts > 0 and pipeline.get("valid_measurements", 0) == 0:
            root_key = f"objective-progress:{pipeline.get('stop_stage') or 'measurement-failure'}"
            add_finding("G5", "no_valid_objective_measurements", "observed_failure", "high_potential",
                pipeline.get("evidence_event_ids", [])[:8],
                "Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator.",
                measurement_attempts, priority="high", root_cause_key=root_key)
            g5_finding = findings[-1]
        elif (initial and pipeline and pipeline.get("valid_measurements", 0) > 0 and
                pipeline.get("measurement_change_observed", 0) > 0 and
                int(pipeline.get("objective_rewards", 0)) == 0):
            add_finding("G5", "objective_change_not_confirmed", "observed_failure", "high_potential",
                pipeline.get("evidence_event_ids", [])[:8],
                "Inspect the recorded value sequence, tolerance and repeat-confirmation diagnostics. Correct the confirmation gate only when a meaningful objective-linked change is supported; unchanged measurements are not failures.",
                int(pipeline.get("measurement_change_observed", 0)), priority="high",
                root_cause_key="objective-progress:change-confirmation")
            g5_finding = findings[-1]
        objective_rewards = int(pipeline.get("objective_rewards", 0))
        attributed_rewards = int(pipeline.get("attributed_rewards", 0))
        objective_learning_updates = int(pipeline.get("objective_learning_updates", 0))
        objective_learning_enabled = bool(pipeline.get("objective_learning_enabled"))
        if objective_learning_enabled:
            if measurement_attempts and not pipeline.get("valid_measurements", 0):
                groups["G6"]["objective_learning_status"] = "blocked_by_g5_evidence"
            elif objective_rewards and not attributed_rewards:
                groups["G6"]["objective_learning_status"] = "blocked_by_g5_attribution"
            elif attributed_rewards > objective_learning_updates:
                groups["G6"]["objective_learning_status"] = "attributed_reward_not_applied"
            elif objective_learning_updates:
                groups["G6"]["objective_learning_status"] = "updated"
            else:
                groups["G6"]["objective_learning_status"] = (
                    "no_objective_change_observed" if pipeline.get("unchanged_measurements") else
                    "no_attributed_reward_to_learn_from")
        else:
            groups["G6"]["objective_learning_status"] = "disabled"
        if (objective_rewards and not attributed_rewards and measurement_attempts and
                pipeline.get("valid_measurements", 0)):
            add_finding("G5", "objective_reward_unattributed", "observed_failure", "high_potential",
                pipeline.get("evidence_event_ids", [])[:8],
                "Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence.",
                max(1, objective_rewards), priority="high",
                root_cause_key=f"objective-progress:{pipeline.get('stop_stage') or 'attribution'}")
            g5_finding = findings[-1]
        objective_adaptation = sum(bool(row.get("behaviour_changed")) for row in behavioural_adaptations)
        # Objective reward application is a distinct learning path. A generic
        # rejection penalty or unrelated action change must not mask a failure
        # to measure, attribute, or apply objective-driven learning.
        if (objective_learning_enabled and attributed_rewards > objective_learning_updates):
            upstream = (g5_finding["root_cause_key"] if g5_finding else
                f"objective-learning:{pipeline.get('stop_stage') or 'no-applied-update'}")
            add_finding("G6", "objective_learning_not_adapting", "observed_failure", "high_potential",
                pipeline.get("evidence_event_ids", [])[:8],
                ("Resolve the linked G5 measurement failure first, then verify that a supported objective reward is attributed to a dispatched behaviour and changes a subsequent learning value or action ranking." if g5_finding else
                 "Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection."),
                max(1, measurement_attempts), priority="high", root_cause_key=upstream,
                depends_on=[g5_finding["finding_id"]] if g5_finding else [])
        if not learning_updates and any(payload.get("outcome") in {"repeated_stagnation", "rejected", "ineffective"}
                for event, payload in learning_rows):
            add_finding("G6", "no_confirmed_adaptation_from_stagnation", "observed_weakness", "medium_potential",
                [event.get("event_id") for event, payload in learning_rows
                    if payload.get("outcome") in {"repeated_stagnation", "rejected", "ineffective"}][:8],
                "Use confirmed trial outcomes to update candidate preferences and verify that later candidate rankings change; keep unobserved progress and evaluator-only scores out of learning.",
                len(learning_rows))
        context_failures = [(episode, event, payload) for episode, event, payload in payload_events
            if isinstance(payload.get("context_management"), dict) and
               payload.get("state") in {"failed", "timeout", "timed_out"}]
        if context_failures:
            failures_by_group: dict[str, list[tuple[str, dict[str, Any], dict[str, Any]]]] = defaultdict(list)
            for item in context_failures:
                episode, event, payload = item
                group_id = payload.get("functional_group") or "G3"
                if group_id in FUNCTIONAL_GROUP_DEFINITIONS:
                    failures_by_group[group_id].append(item)
            for group_id, failed_rows in failures_by_group.items():
                add_finding(group_id, "context_overflow_or_recovery_failure",
                    "observed_failure", "medium_potential",
                    [event.get("event_id") for _, event, _ in failed_rows][:8],
                    "Use the recorded model capacity, token estimate, compaction steps and retry outcome to reduce non-essential request context; preserve current visual evidence and the active capability contract, then confirm the request completes within its original deadline.",
                    len(failed_rows), priority="high",
                    root_cause_key=f"context-recovery:{group_id}")
        game_row["findings"] = findings
        for group_id in ("G1", "G2", "G3", "G4", "G5", "G6"):
            groups[group_id]["finding_ids"] = [finding["finding_id"] for finding in findings
                if finding["group_id"] == group_id]
        for group_id in ("G1", "G2", "G3", "G4", "G5", "G6"):
            groups[group_id]["effectiveness"] = _functional_effectiveness(
                group_id, groups[group_id], groups)

    # Keep distinct episode clocks separate and aggregate repeated
    # decision/dispatch samples and short positional jitter. Objective changes,
    # material state transitions, progress, failures and learning stay visible.
    timeline.sort(key=lambda row: (row.get("game_id", ""), row.get("episode_id", ""),
        row.get("elapsed_s") is None, float(row.get("elapsed_s") or 0),
        int(row.get("sequence") or 0)))
    aggregated_timeline = []
    last_repetition: dict[tuple[str, str], tuple[str, int]] = {}

    def minor_state_signature(row):
        """Identify frequent positional jitter while excluding meaningful state changes."""
        kind = row.get("event_type")
        details = row.get("details") or {}
        if kind == "visual.entity_track":
            changed = set(details.get("changed_fields") or [])
            position = details.get("position")
            if (changed and changed <= {"position"} and isinstance(position, (list, tuple))
                    and len(position) >= 2 and details.get("state") in {"tracked", "moved"}):
                return {"track_id": details.get("track_id"), "role": details.get("role"),
                    "state": "moving", "position": list(position[:2])}
        if kind == "spatial.world_state":
            if row.get("details", {}).get("scene_changed"):
                return None
            position = details.get("player_position")
            if (details.get("player_track_id") and isinstance(position, (list, tuple))
                    and len(position) >= 2):
                return {"track_id": details.get("player_track_id"),
                    "identity_confidence": details.get("player_identity_confidence"),
                    "entity_count": details.get("entity_count"),
                    "entities": details.get("entities"),
                    "position": list(position[:2])}
        return None

    def repetitive_signature(row):
        kind = row.get("event_type")
        details = row.get("details") or {}
        minor = minor_state_signature(row)
        if minor is not None:
            stable = {key: value for key, value in minor.items() if key not in {"position", "entities"}}
            entities = minor.get("entities")
            if isinstance(entities, (list, tuple)):
                stable["entities"] = [list(entity[:3]) if isinstance(entity, (list, tuple)) else entity
                    for entity in entities]
            return json.dumps({"minor_state": stable}, sort_keys=True, ensure_ascii=False, default=str)
        if kind == "cpu.action_selection":
            fields = ("behavior", "action", "target_id", "expected_effect", "intended_effect",
                "selection_rationale", "strongest_alternative", "decision_source")
        elif kind == "agent.decision":
            fields = ("action", "selected_execution_mode")
        elif kind == "input.dispatched":
            fields = ("action", "owner", "intended_effect")
        elif kind == "action.execution_feedback" and details.get("state") in {"completed", "running", "started"}:
            fields = ("state", "owner", "intended_effect")
        elif kind == "lifecycle.evidence":
            fields = ("state", "transition", "confirmation_gates", "timestamp_uncertain")
        elif kind == "tactical.recommendation_selection":
            fields = ("candidate_id", "cpu_candidate_id", "changed_cpu_decision", "final_owner")
        elif kind == "learning.action_trial":
            fields = ("candidate_id", "outcome", "observed_effect", "interruption_reason", "expected_effect")
        elif kind in {"reward.measurement_skipped", "reward.indicator_discovery_eligibility"}:
            fields = ("indicator_id", "reason", "eligibility", "blockers")
        elif kind == "reward.indicator_measurement":
            fields = ("indicator_id", "valid", "value", "delta", "reason", "visible_anchors")
        elif kind in {"reward.objective_event", "learning.objective_reward"}:
            fields = ("indicator_id", "classification", "outcome", "reward", "learning_applied",
                "attributed_execution_ids", "attributed_trial_ids")
        elif kind.startswith("learning.") or kind == "mechanics.learned":
            fields = ("state", "event", "outcome", "hypothesis", "candidate_id", "reason", "learning_applied")
        elif kind in {"objective.updated", "objective.revised", "strategy.objectives"}:
            fields = ("previous", "current", "objective", "reason")
        else:
            return None
        signature = json.dumps({"kind": kind, "groups": row.get("group_ids"),
            "summary": row.get("summary"),
            **{field: details.get(field) for field in fields}},
            sort_keys=True, ensure_ascii=False, default=str)
        return signature

    for row in timeline:
        kind = row.get("event_type")
        episode_id = str(row.get("episode_id") or "")
        minor = minor_state_signature(row)
        key = (episode_id, str(kind))
        signature = repetitive_signature(row)
        if signature is None:
            aggregated_timeline.append(row)
            continue
        previous = last_repetition.get(key)
        can_merge = bool(previous and previous[0] == signature)
        if can_merge and minor is not None:
            existing = aggregated_timeline[previous[1]]
            prior_minor = minor_state_signature(existing)
            first_position = (prior_minor or {}).get("position")
            current_position = minor.get("position")
            within_window = (isinstance(row.get("elapsed_s"), (int, float)) and
                isinstance(existing.get("last_elapsed_s", existing.get("elapsed_s")), (int, float)) and
                row["elapsed_s"] - existing.get("last_elapsed_s", existing.get("elapsed_s")) <= 2.0)
            within_drift = (first_position is not None and current_position is not None and
                sum((float(first_position[index]) - float(current_position[index])) ** 2
                    for index in range(2)) <= 48 ** 2)
            if within_drift and minor is not None:
                first_entities = (prior_minor or {}).get("entities") or []
                current_entities = minor.get("entities") or []
                first_by_id = {str(entity[0]): entity[3] for entity in first_entities
                    if isinstance(entity, (list, tuple)) and len(entity) >= 4}
                current_by_id = {str(entity[0]): entity[3] for entity in current_entities
                    if isinstance(entity, (list, tuple)) and len(entity) >= 4}
                if set(first_by_id) != set(current_by_id):
                    within_drift = False
                else:
                    for track_id in first_by_id:
                        left, right = first_by_id[track_id], current_by_id[track_id]
                        if left is not None and right is not None and sum(
                                (float(left[index]) - float(right[index])) ** 2
                                for index in range(2)) > 48 ** 2:
                            within_drift = False
                            break
            can_merge = within_window and within_drift
        if can_merge:
            existing = aggregated_timeline[previous[1]]
            existing["repeat_count"] = int(existing.get("repeat_count", 1)) + 1
            existing["last_elapsed_s"] = row.get("elapsed_s")
            existing["last_correlations"] = row.get("correlations")
            existing["last_event_id"] = (row.get("event_ids") or [None])[-1]
            existing["last_sequence"] = row.get("sequence")
            evidence_refs = existing.setdefault("evidence_event_ids", list(existing.get("event_ids") or []))
            evidence_refs.extend(row.get("evidence_event_ids") or row.get("event_ids") or [])
            existing["evidence_event_ids"] = list(dict.fromkeys(evidence_refs))
            if minor is not None:
                existing["details"]["minor_state_last_position"] = minor.get("position")
            last_ref = existing.get("last_event_id")
            if last_ref and last_ref not in existing["event_ids"]:
                existing["event_ids"] = list(dict.fromkeys(
                    [*existing["event_ids"][:1], last_ref]))
            continue
        row["repeat_count"] = 1
        row["first_sequence"] = row.get("sequence")
        row["last_sequence"] = row.get("sequence")
        index = len(aggregated_timeline)
        aggregated_timeline.append(row)
        if signature is not None:
            last_repetition[key] = (signature, index)
    timeline = aggregated_timeline
    timelines_by_episode: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in timeline:
        timelines_by_episode[str(row.get("episode_id") or "unknown")].append(row)
    for rows in timelines_by_episode.values():
        rows.sort(key=lambda row: (row.get("elapsed_s") is None,
            float(row.get("elapsed_s") or 0), int(row.get("sequence") or 0)))
    findings = [finding for game_row in per_game.values() for finding in game_row.get("findings", [])]
    impact_rank = {"high_potential": 0, "medium_potential": 1, "low_potential": 2, "unknown": 3}
    findings.sort(key=lambda row: (impact_rank.get(row["expected_normalized_score_impact"], 4),
        -row.get("frequency", 0), row["game_id"] if "game_id" in row else row["finding_id"]))
    issue_rows = _prioritized_issue_rows(investigation.get("issues", []), per_game)
    if _include_episode_summaries:
        for episode_id, episode_events in events_by_episode.items():
            if not episode_events:
                continue
            episode_game = episode_games.get(episode_id, "unknown")
            episode_investigation = {"issues": [], "decision_assessments": []}
            for assessment, fallback_game, fallback_episode in raw_assessments:
                resolved_game = str(assessment.get("game_id") or fallback_game or "unknown")
                resolved_episode = str(assessment.get("episode_id") or fallback_episode or "")
                obs_id = str(assessment.get("observation_id") or "")
                if not resolved_episode and len(observation_episodes.get((resolved_game, obs_id), set())) == 1:
                    resolved_episode = next(iter(observation_episodes[(resolved_game, obs_id)]))
                if resolved_game == episode_game and resolved_episode == episode_id:
                    episode_investigation["decision_assessments"].append(assessment)
            episode_windows = [window for window in component_trace_windows
                if str(window.get("episode_id") or "") == episode_id]
            episode_data = _functional_diagnostics({episode_id: episode_events},
                component_trace_windows=episode_windows,
                objective_reward_pipeline={episode_game: objective_reward_pipeline.get(episode_game, {})},
                lifecycle_confirmation_gates={}, investigation=episode_investigation,
                debug=debug, _include_episode_summaries=False)
            episode_row = episode_data["per_game"].get(episode_game, {})
            if not episode_row:
                continue
            episode_groups = episode_row.get("groups", {})
            episode_timeline = episode_data.get("timelines_by_episode", {}).get(episode_id, [])
            state_transitions = [row for row in episode_timeline if "G2" in row.get("group_ids", [])]
            lifecycle_state_counts = episode_groups.get("G2", {}).get("lifecycle_state_counts", {})
            perception_weaknesses = []
            player = episode_groups.get("G2", {}).get("player_identity", {})
            if not episode_groups.get("G2", {}).get("spatial_snapshot_count"):
                perception_weaknesses.append("no spatial snapshots were recorded")
            elif not player.get("track_id"):
                perception_weaknesses.append("player identity was unresolved")
            elif player.get("position") is None:
                perception_weaknesses.append("player identity was tracked without a usable position")
            if (episode_groups.get("G2", {}).get("uncertain_lifecycle_time_fraction") or 0) >= .5:
                perception_weaknesses.append("lifecycle remained uncertain for at least half of sampled time")
            if not episode_groups.get("G2", {}).get("relevant_entities"):
                perception_weaknesses.append("no relevant entity tracks were available")
            freshness = episode_groups.get("G2", {}).get("spatial_source_freshness_s_max")
            if isinstance(freshness, (int, float)) and freshness > 1.0:
                perception_weaknesses.append(f"spatial evidence reached {freshness:.2f}s source age")
            lost_tracks = [row for row in state_transitions
                if (row.get("details") or {}).get("state") in {"lost", "disappeared"}]
            if len(lost_tracks) >= 3:
                perception_weaknesses.append(f"{len(lost_tracks)} relevant entity tracks were lost or disappeared")
            episode_groups["G1"]["understood_objectives"] = [
                {"objective": episode_groups["G1"].get("initial_objective"),
                 "status": episode_groups["G1"].get("objective_status"),
                 "event_id": episode_groups["G1"].get("initialization_event_id")}
            ] if episode_groups["G1"].get("initial_objective") else []
            episode_groups["G1"]["objective_refinements"] = episode_groups["G1"].get("refinements", [])
            episode_groups["G2"]["state_transitions"] = state_transitions
            episode_groups["G2"]["perception_weaknesses"] = perception_weaknesses
            episode_groups["G3"]["behavior_summary"] = [
                {"behavior": row.get("behavior"),
                 "behavior_type": row.get("behavior_type"),
                 "action": row.get("final_action") or row.get("selected_action"),
                 "cpu_selected_action": row.get("cpu_selected_action"),
                 "cpu_candidate_id": row.get("cpu_selected_candidate_id"),
                 "final_candidate_id": row.get("final_candidate_id"),
                 "final_mode": row.get("final_mode"),
                 "execution_owner": row.get("execution_owner"),
                 "execution_id": row.get("execution_id"),
                 "expected_effect": row.get("expected_effect"),
                 "tactical_recommendation": row.get("tactical_recommendation"),
                 "intended_effect": row.get("intended_effect"),
                 "target": row.get("target"),
                 "target_id": row.get("target_id"),
                 "observed_outcome": row.get("observed_outcome"),
                 "reason": row.get("selection_rationale"),
                 "appropriateness": row.get("visual_appropriateness"),
                 "changed_fields": row.get("changed_fields"),
                 "event_id": row.get("event_id")}
                for row in episode_groups["G3"].get("behaviour_transitions", [])]
            episode_groups["G3"]["ambiguous_visual_assessment_count"] = sum(
                1 for row in episode_groups["G3"].get("behaviour_transitions", [])
                if row.get("visual_assessment_episode_ambiguous"))
            episode_limitations = list(episode_row.get("evidence_limitations", []))
            if episode_groups["G3"]["ambiguous_visual_assessment_count"]:
                episode_limitations.append("some visual assessments lacked episode identity and could not be safely associated")
            episode_groups["G4"]["interruption_summary"] = episode_groups["G4"].get("execution_problems", [])
            episode_groups["G5"]["progress_summary"] = episode_groups["G5"].get("progress_events", [])
            episode_groups["G6"]["knowledge_acquired"] = episode_groups["G6"].get("learned_mechanics", [])
            episode_groups["G6"]["behavioural_adaptations"] = episode_groups["G6"].get("behavioural_adaptations", [])
            per_game[episode_game].setdefault("episode_summaries", {})[episode_id] = {
                "groups": episode_groups, "findings": episode_row.get("findings", []),
                "evidence_limitations": episode_limitations,
                "timeline_event_count": len(episode_timeline),
                "lifecycle_state_counts": lifecycle_state_counts,
            }
    return {"schema_version": 1, "debug_mode": bool(debug),
        "group_definitions": copy.deepcopy(FUNCTIONAL_GROUP_DEFINITIONS),
        "per_game": per_game, "timeline": timeline,
        "timelines_by_episode": dict(timelines_by_episode),
        "ambiguous_visual_assessment_count": ambiguous_assessments,
        "prioritized_findings": findings,
        "prioritized_issues": issue_rows,
        "interpretation": "Expected normalized-score impact is qualitative priority only; no numeric gain is claimed without matched benchmark evidence."}


def _findings_linked_to_issue(issue: dict[str, Any], findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Link an investigation only to findings sharing explicit trace references."""
    references = {str(value) for value in issue.get("related_finding_ids", []) or [] if value}
    for field in ("evidence", "confirmed_evidence", "source"):
        value = issue.get(field)
        if isinstance(value, str):
            references.update(re.findall(r"\b[0-9a-f]{32}\b", value, re.I))
    linked = []
    for finding in findings:
        finding_refs = {str(value) for value in finding.get("evidence_references", []) or [] if value}
        finding_refs.add(str(finding.get("finding_id") or ""))
        if references & finding_refs:
            linked.append(finding)
    return linked


def _prioritized_issue_rows(issues: list[dict[str, Any]], per_game: dict[str, Any]) -> list[dict[str, Any]]:
    """Attach deterministic findings only where the issue cites the same evidence."""
    impact_rank = {"high_potential": 0, "medium_potential": 1, "low_potential": 2, "unknown": 3}
    issue_rows = []
    for issue in issues:
        functions = issue.get("functions") or []
        groups = sorted({FUNCTION_TO_GROUP[function] for function in functions if function in FUNCTION_TO_GROUP})
        affected = str(issue.get("affected_games") or "").lower()
        game_findings = [finding for game_row in per_game.values() for finding in game_row.get("findings", [])
            if (not affected or next((game for game in per_game
                if finding["finding_id"].startswith(game + ":")), "").lower() in affected)]
        related = _findings_linked_to_issue(issue, game_findings)
        impact = min((row["expected_normalized_score_impact"] for row in related),
            key=lambda value: impact_rank.get(value, 4), default="unknown")
        root_cause_keys = sorted({row.get("root_cause_key") for row in related if row.get("root_cause_key")})
        issue_rows.append({**issue, "functional_groups": groups,
            "expected_normalized_score_impact": impact,
            "related_finding_ids": [row["finding_id"] for row in related],
            "root_cause_key": root_cause_keys[0] if len(root_cause_keys) == 1 else issue.get("root_cause_key"),
            "normalized_score_impact_measured": None})
    issue_rows.sort(key=lambda row: (impact_rank.get(row["expected_normalized_score_impact"], 4),
        not bool(row.get("blocks_progression")),
        {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(row.get("severity"), 4),
        row.get("issue_id", "")))
    return issue_rows


def _functional_summary_report(data: dict[str, Any]) -> str:
    functional = data.get("functional_diagnostics") or {}
    lines = ["## Functional diagnostics (G1-G6)", "",
        "Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.", ""]
    score = (data.get("benchmark") or {}).get("aggregate_score")
    coverage = (data.get("benchmark") or {}).get("scoring_coverage")
    lines.append(f"Aggregate normalized score: {score if score is not None else 'N/A'}; coverage: {coverage if coverage is not None else 'N/A'}.")
    for game, row in sorted(functional.get("per_game", {}).items()):
        episodes = row.get("episode_summaries") or {}
        if episodes:
            for episode_id, episode in sorted(episodes.items()):
                lines.extend(["", f"### {game} — {episode_id}", ""])
                episode_findings = episode.get("findings", [])
                for group_id, definition in FUNCTIONAL_GROUP_DEFINITIONS.items():
                    group = episode.get("groups", {}).get(group_id, {})
                    weak = [finding for finding in episode_findings if finding.get("group_id") == group_id]
                    effectiveness = group.get("effectiveness") or {
                        "classification": "Unproven", "justification": "No effectiveness assessment was recorded.",
                        "upstream_dependencies": []}
                    status = effectiveness["classification"]
                    result = _functional_group_compact(group_id, group)
                    result += f" Justification: {effectiveness['justification']}"
                    if group_id == "G3" and group.get("reusable_behavior_pipeline"):
                        pipeline = group["reusable_behavior_pipeline"]
                        result += ("; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress="
                            f"{pipeline.get('candidate_count', 0)}/"
                            f"{pipeline.get('cpu_selected_count', pipeline.get('selected_count', 0))}/"
                            f"{pipeline.get('final_arbitrated_count', 0)}/"
                            f"{pipeline.get('dispatched_candidate_count', 0)}/"
                            f"{pipeline.get('progress_or_completion_count', 0)}")
                        coverage = group.get("visual_assessment_coverage") or {}
                        result += ("; independent visual behavior review="
                f"{coverage.get('visual_judgments_returned', 0)}/"
                f"{coverage.get('behavior_transition_observations', coverage.get('candidate_observations', 0))} behavior-transition observations; "
                            f"{coverage.get('windows_with_pre_and_post_screenshots', 0)} paired windows")
                    if effectiveness.get("upstream_dependencies"):
                        result += " Upstream dependencies: " + ", ".join(effectiveness["upstream_dependencies"]) + "."
                    failures = group.get("context_management_failures") or []
                    if failures:
                        result += f"; context recovery failed {len(failures)} time(s)"
                    elif group.get("context_compaction_count"):
                        result += f"; context compacted {group['context_compaction_count']} time(s)"
                    priority = ", ".join(f"{finding['finding_id']} ({finding.get('priority', 'medium')}; {finding['status']})"
                        for finding in weak) or "no priority finding"
                    lines.append(f"- **{group_id} — {definition['name']} ({status}):** {result} Priority: {priority}.")
        else:
            lines.extend(["", f"### {game}", ""])
            for group_id, definition in FUNCTIONAL_GROUP_DEFINITIONS.items():
                group = row.get("groups", {}).get(group_id, {})
                weak = [finding for finding in row.get("findings", []) if finding.get("group_id") == group_id]
                effectiveness = group.get("effectiveness") or {
                    "classification": "Unproven", "justification": "No effectiveness assessment was recorded.",
                    "upstream_dependencies": []}
                status = effectiveness["classification"]
                result = _functional_group_compact(group_id, group)
                result += f" Justification: {effectiveness['justification']}"
                if group_id == "G3" and group.get("reusable_behavior_pipeline"):
                    pipeline = group["reusable_behavior_pipeline"]
                    result += ("; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress="
                        f"{pipeline.get('candidate_count', 0)}/"
                        f"{pipeline.get('cpu_selected_count', pipeline.get('selected_count', 0))}/"
                        f"{pipeline.get('final_arbitrated_count', 0)}/"
                        f"{pipeline.get('dispatched_candidate_count', 0)}/"
                        f"{pipeline.get('progress_or_completion_count', 0)}")
                    coverage = group.get("visual_assessment_coverage") or {}
                    result += ("; independent visual behavior review="
                    f"{coverage.get('visual_judgments_returned', 0)}/"
                    f"{coverage.get('behavior_transition_observations', coverage.get('candidate_observations', 0))} behavior-transition observations; "
                        f"{coverage.get('windows_with_pre_and_post_screenshots', 0)} paired windows")
                if effectiveness.get("upstream_dependencies"):
                    result += " Upstream dependencies: " + ", ".join(effectiveness["upstream_dependencies"]) + "."
                failures = group.get("context_management_failures") or []
                if failures:
                    result += f"; context recovery failed {len(failures)} time(s)"
                elif group.get("context_compaction_count"):
                    result += f"; context compacted {group['context_compaction_count']} time(s)"
                priority = ", ".join(f"{finding['finding_id']} ({finding.get('priority', 'medium')}; {finding['status']})"
                    for finding in weak) or "no priority finding"
                lines.append(f"- **{group_id} — {definition['name']} ({status}):** {result} Priority: {priority}.")
    top = functional.get("prioritized_findings", [])[:6]
    lines.extend(["", "### Highest-priority actionable findings", ""])
    if top:
        for finding in top:
            refs = ", ".join(finding.get("evidence_references", [])[:5]) or "no event refs"
            lines.append(f"- **{finding['finding_id']} [{finding['group_id']}; {finding['expected_normalized_score_impact']}]:** {finding['recommended_action']} Evidence: {refs}.")
    else:
        lines.append("No functional weakness was supported by the available trace evidence.")
    confirmed = [issue for issue in functional.get("prioritized_issues", [])
        if issue.get("investigation_status") == "complete" and issue.get("confirmed_evidence")
        and issue.get("root_cause") and issue.get("correction")]
    lines.extend(["", "### Confirmed root causes and recommended corrections", ""])
    if confirmed:
        for issue in confirmed[:6]:
            refs = ", ".join(issue.get("related_finding_ids", []) or [])
            lines.append(f"- **{issue.get('issue_id')} [{', '.join(issue.get('functional_groups') or []) or 'G1–G6'}]**"
                f"{f' ({refs})' if refs else ''}: {issue['root_cause']} Correction: {issue['correction']}")
    else:
        lines.append("No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.")
    return "\n".join(lines) + "\n"


def _reusable_behavior_report(functional: dict[str, Any]) -> str:
    """Render one shared G3 evidence table for summary, trace, and improvement reports."""
    lines = ["## Reusable behavior evidence", "",
        "Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.", "",
        "| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    rows = []
    for game, game_row in sorted((functional.get("per_game") or {}).items()):
        groups = game_row.get("groups", {})
        if not groups and game_row.get("episode_summaries"):
            groups = {group_id: group for episode in game_row["episode_summaries"].values()
                for group_id, group in (episode.get("groups") or {}).items()}
        pipeline = (groups.get("G3") or {}).get("reusable_behavior_pipeline")
        if not pipeline:
            continue
        coverage = (groups.get("G3") or {}).get("visual_assessment_coverage") or {}
        discrepancies = [row for row in pipeline.get("candidate_pool_reconciliations", [])
            if row.get("count_discrepancy")]
        lines.append(f"| {game} | {pipeline.get('candidate_count', 0)} | "
            f"{pipeline.get('cpu_selected_count', pipeline.get('selected_count', 0))} | "
            f"{pipeline.get('final_arbitrated_count', 0)} | "
            f"{pipeline.get('dispatched_candidate_count', 0)} | "
            f"{pipeline.get('progress_or_completion_count', 0)} | "
            f"{coverage.get('visual_judgments_returned', 0)} / {coverage.get('behavior_transition_observations', coverage.get('candidate_observations', 0))} | "
            f"{coverage.get('windows_with_pre_and_post_screenshots', 0)} | {len(discrepancies)} |")
        rows.append((game, pipeline, coverage, discrepancies))
    if not rows:
        lines.append("| No reusable-behavior trace evidence | 0 | 0 | 0 | 0 | 0 | 0 / 0 | 0 | 0 |")
    for game, pipeline, coverage, discrepancies in rows:
        reasons = coverage.get("unavailable_reasons") or {}
        lines.extend(["", f"### {game} evidence details", ""])
        if reasons:
            lines.append("Visual assessment unavailable or not returned: " +
                "; ".join(f"{reason}={count}" for reason, count in sorted(reasons.items())) + ".")
        for row in discrepancies[:8]:
            refs = ", ".join(filter(None, [row.get("reported_event_id"), *row.get("scored_behavior_candidate_ids", [])]))
            lines.append(f"- Candidate-pool count mismatch at episode `{row.get('episode_id')}`, observation `{row.get('observation_id')}`: reported `{row.get('reported_candidate_count')}`, score evidence lists {len(row.get('scored_behavior_candidate_ids', []))} behavior candidates; refs: {refs or 'none'}.")
    return "\n".join(lines) + "\n"


def _functional_group_compact(group_id: str, group: dict[str, Any]) -> str:
    if group_id == "G1":
        objective = str(group.get("initial_objective") or "no objective understanding recorded")[:105]
        refinements = group.get("objective_refinements") or group.get("refinements") or []
        refinement = ""
        if refinements:
            item = refinements[-1]
            current = item.get("current") or item.get("objective") or "unspecified"
            if isinstance(current, dict):
                primary = current.get("primary") or current.get("primary_objective") or current
                current = primary.get("text") or primary.get("description") if isinstance(primary, dict) else primary
            refinement = f"; refined to {str(current)[:55]} for new evidence"
        latency = group.get("initialization_latency_s")
        latency_text = f" in {latency:.1f}s" if isinstance(latency, (int, float)) else ""
        return f"understood {group.get('objective_status', 'unknown')} objective {objective}{latency_text}{refinement}"
    if group_id == "G2":
        player = group.get("player_identity", {}).get("track_id") or "unidentified"
        identity = group.get("player_identity_diagnostics") or {}
        roles = sorted({str(row.get("role")) for row in group.get("relevant_entities", {}).values()
            if row.get("role")})
        weaknesses = group.get("perception_weaknesses") or []
        state = ", ".join(roles[:3]) or "no relevant entity roles recorded"
        weakness = f"; weakness: {weaknesses[0]}" if weaknesses else ""
        fraction = group.get("uncertain_lifecycle_time_fraction")
        lifecycle = f"; lifecycle uncertain {fraction:.0%}" if isinstance(fraction, (int, float)) else ""
        candidates = int(identity.get("candidate_observation_count") or 0)
        input_linked = int(identity.get("input_correlated_candidate_count") or 0)
        claims_ok = int(identity.get("semantic_claims_accepted") or 0)
        claims_rejected = int(identity.get("semantic_claims_rejected") or 0)
        identity_evidence = (f"; identity diagnostics {candidates} candidate samples, "
            f"{input_linked} input-correlated, semantic claims {claims_ok} accepted/"
            f"{claims_rejected} rejected") if identity.get("observed_snapshots") else ""
        rejection_reasons = identity.get("semantic_claim_rejection_reasons") or {}
        if rejection_reasons:
            common_reason = max(rejection_reasons, key=rejection_reasons.get)
            identity_evidence += f" (most common rejection: {common_reason})"
        return (f"player {player}; tracked {state}; {len(group.get('state_transitions', []))} meaningful state changes"
                f"{lifecycle}{identity_evidence}{weakness}")
    if group_id == "G3":
        behaviours = group.get("behavior_summary") or group.get("selected_behaviours") or []
        if not behaviours:
            return "no selected behaviour was recorded"
        row = behaviours[-1]
        behavior = str(row.get("behavior") or row.get("intended_effect") or "behaviour not recorded")[:55]
        action = row.get("action") or row.get("final_action") or row.get("selected_action")
        if isinstance(action, dict):
            params = action.get("params") if isinstance(action.get("params"), dict) else action
            action_name = action.get("tool") or action.get("action") or action.get("command")
            action_detail = params.get("key") or params.get("button") or params.get("action")
            action_text = " ".join(str(part) for part in (action_name, action_detail) if part)
            action_text = action_text or "action unavailable"
        else:
            action_text = "action unavailable"
        rationale = row.get("reason") or row.get("selection_rationale")
        reason = (_functional_score_rationale({"score_components": rationale})
            if isinstance(rationale, dict) else str(rationale or "reason not recorded"))
        reason = str(reason)[:65]
        visual = row.get("appropriateness") or row.get("visual_appropriateness") or "unclear"
        target = row.get("target") or row.get("target_id")
        target_text = f" targeting {target}" if target else " with target unavailable"
        outcome = row.get("observed_outcome")
        outcome_text = f"; observed outcome {outcome}" if outcome else "; observed outcome unavailable"
        return f"selected {behavior} via {action_text}{target_text} because {reason}; visual assessment {visual}{outcome_text}; {len(behaviours)} behaviour transitions"
    if group_id == "G4":
        problems = group.get("interruption_summary") or group.get("execution_problems") or []
        gaps = group.get("gameplay_interruptions") or group.get("inter_dispatch_gaps_over_1s") or []
        if problems:
            item = problems[0]
            problem = f"{item.get('event_type') or 'execution'} {item.get('state') or 'failed'}: {item.get('reason') or 'reason unavailable'}"
        elif gaps:
            problem = f"possible interruption {gaps[0].get('duration_s')}s (held-input state must be checked)"
        else:
            problem = "no execution failure or long interruption observed"
        return f"{problem}; {group.get('confirmed_physical_actions', 0)} confirmed inputs"
    if group_id == "G5":
        progress = group.get("progress_summary") or group.get("progress_events") or []
        attributed = next((row for row in reversed(progress)
            if row.get("association_status") == "linked"), None)
        if attributed:
            behaviour = attributed.get("associated_behaviour") or {}
            result = attributed.get("outcome") or attributed.get("reward") or attributed.get("value")
            return (f"progress {result} after {behaviour.get('intended_effect') or 'linked behaviour'}; "
                f"indicator {attributed.get('indicator_id') or 'unspecified'}")
        pipeline = group.get("objective_reward_pipeline", {})
        attempted = int(pipeline.get("measurement_attempts") or
            (pipeline.get("measurements", 0) + pipeline.get("measurement_skips", 0)))
        unchanged = int(pipeline.get("unchanged_measurements", 0))
        stage = str(pipeline.get("stop_stage") or "")
        reason = ("; valid indicators were unchanged" if stage == "no_objective_change_observed" else
                  "; measured changes remain unconfirmed" if stage == "objective_change_confirmation" else "")
        discovery = (f"indicator discovery {pipeline.get('definitions_accepted', 0)} accepted from "
            f"{pipeline.get('discovery_attempts', 0)} request(s); terminal states {pipeline.get('discovery_terminal_states', {})}; ")
        return (f"no behaviour-linked progress observed; {discovery}{group.get('valid_measurements', 0)} valid of "
            f"{attempted} attempted indicator measurements ({unchanged} unchanged){reason}; "
            f"pipeline stopped at {stage or 'unavailable'}; findings {', '.join(group.get('finding_ids', [])) or 'none'}")
    knowledge = group.get("knowledge_acquired") or group.get("learned_mechanics") or []
    adaptations = group.get("behavioural_adaptations") or group.get("resulting_decision_changes") or []
    changed = sum(bool(row.get("behaviour_changed")) for row in adaptations)
    learning = (f"objective learning {group.get('objective_learning_updates', 0)} applied updates"
        if group.get("objective_learning_enabled") else "objective learning not enabled")
    learning += f" ({group.get('objective_learning_status', 'unknown')})"
    if knowledge:
        item = knowledge[-1]
        hypothesis = str(item.get("hypothesis") or "mechanic")[:70]
        status = item.get("state") or "recorded"
        return (f"{learning}; {status} knowledge: {hypothesis}; "
            f"{changed} observed action-selection changes after learning events; temporally associated only, not causal proof, including any later behaviour change")
    return (f"{learning}; {changed} observed action-selection changes after learning events (not causal attribution); "
        f"{len(knowledge)} mechanics acquired; findings " +
        (", ".join(group.get("finding_ids", [])) or "none"))


def _functional_timeline_report(functional: dict[str, Any]) -> str:
    lines = ["## Chronological G1-G6 functional evolution", "",
        "Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.", ""]
    timelines = functional.get("timelines_by_episode")
    if not timelines:
        timelines = defaultdict(list)
        for row in functional.get("timeline", []):
            timelines[str(row.get("episode_id") or "unknown")].append(row)
    if not any(timelines.values()):
        return "\n".join(lines + ["No significant functional transitions were recorded.", ""])
    for episode_id, rows in sorted(timelines.items()):
        game = rows[0].get("game_id", "unknown") if rows else "unknown"
        lines.extend(["", f"### {game} — {episode_id}", ""])
        for row in rows:
            timestamp = f"{row['elapsed_s']:.2f}s" if isinstance(row.get("elapsed_s"), (int, float)) else "time N/A"
            groups = "/".join(row.get("group_ids", [])) or "G?"
            evidence_refs = row.get("evidence_event_ids") or row.get("event_ids", [])
            refs = ", ".join(evidence_refs[:3])
            if len(evidence_refs) > 3:
                refs += f", +{len(evidence_refs) - 3} trace refs"
            obs = row.get("correlations", {}).get("observation_id")
            details = row.get("details") or {}
            suffix = f"; obs={obs}" if obs else ""
            detail_parts = []
            for key in ("behavior", "action", "target_id", "expected_effect", "intended_effect", "selection_rationale", "strongest_alternative",
                        "execution_owner", "actual_input", "reason", "previous", "current",
                        "valid", "value", "reward", "outcome", "state", "changed_cpu_decision",
                        "player_track_id", "player_identity_confidence", "player_position", "entities",
                        "entity_count", "controller_result", "snapshots"):
                value = details.get(key)
                if value is None:
                    continue
                encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)
                detail_parts.append(f"{key}={encoded[:120]}")
                if len(detail_parts) == 3:
                    break
            if detail_parts:
                suffix += "; " + "; ".join(detail_parts)
            if details.get("visual_appropriateness"):
                suffix += f"; visual={details['visual_appropriateness']}"
            repeats = int(row.get("repeat_count", 1))
            if repeats > 1:
                suffix += f"; repeated {repeats} times through {row.get('last_elapsed_s')}s"
            lines.append(f"- **{timestamp} | {groups}** {row['summary']}{suffix}; refs: {refs or 'none'}")
    return "\n".join(lines) + "\n"


def _visual_decision_assessment_report(investigation: dict[str, Any]) -> str:
    """Render bounded Codex visual judgements without blending them into deterministic counts."""
    assessments = list(investigation.get("decision_assessments") or [])
    assessments.extend(row for issue in investigation.get("issues", [])
        for row in issue.get("decision_assessments", []))
    pair_by_observation: dict[tuple[str, str], dict[str, Any]] = {}
    for window in investigation.get("component_trace_windows", []):
        pair = window.get("action_screenshot_pair") or {}
        if pair.get("pre_action") or pair.get("post_action"):
            pair_by_observation[(str(window.get("observation_id")),
                                 str(window.get("component")))] = pair
    unique = {}
    for row in assessments:
        enriched = dict(row)
        enriched["action_screenshot_pair"] = pair_by_observation.get((
            str(row.get("observation_id")), str(row.get("component"))))
        unique[(row.get("event_id"), row.get("component"))] = enriched
    assessments = list(unique.values())
    if not assessments:
        return ("## LLM visual decision assessments (sampled)\n\n"
                "No structured semantic decision assessments were returned. Deterministic action-trial "
                "and reward assessments remain authoritative; this section is unavailable for this run.\n")
    counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for row in assessments:
        counts[(row.get("game_id", "unknown"), row.get("component", "unknown"))][
            row.get("classification", "inconclusive")] += 1
    lines = ["## LLM visual decision assessments (sampled)", "",
        "These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.",
        "", "| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |", "|---|---|---:|---:|---:|---:|---:|"]
    for (game, component), values in sorted(counts.items()):
        lines.append(f"| {game} | {component} | {sum(values.values())} | {values['effective']} | {values['ineffective']} | {values['erroneous']} | {values['inconclusive']} |")
    lines += ["", "### Evidence-cited assessments", "",
        "| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |",
        "|---|---|---|---|---:|---|---|---|---|"]
    for row in assessments:
        pair = row.get("action_screenshot_pair") or {}
        pair_refs = [item.get("path") for item in pair.values()
                     if isinstance(item, dict) and item.get("path")]
        refs = ", ".join([*row.get("evidence_references", []),
                           *row.get("screenshot_paths", []), *pair_refs]) or "none supplied"
        visual = row.get("visual_appropriateness", "unclear")
        basis = row.get("visual_evidence_basis") or row.get("reason")
        lines.append(f"| {row.get('game_id')} | {row.get('component')} | {visual} | {row.get('classification')} | {row.get('confidence')} | {row.get('causal_status')} | `{row.get('event_id')}` / `{row.get('observation_id')}` | {basis} | {refs} |")
    return "\n".join(lines) + "\n"


def _component_trace_windows(events_by_episode: dict[str, list[dict[str, Any]]],
                             effectiveness: dict[str, Any], *, max_windows_per_game: int = 24,
                             root: Path | None = None) -> list[dict[str, Any]]:
    """Select bounded, correlated trace excerpts around weak decisions for Codex."""
    episodes = {episode.get("episode_id"): episode
                for episode in effectiveness.get("episodes", [])}
    windows = []
    for game, game_report in sorted(effectiveness.get("per_game", {}).items()):
        by_component = {}
        for component_name, component in game_report.get("components", {}).items():
            rows = [{**row, "component": component_name}
                    for row in component.get("decision_records", [])
                    if row.get("classification") in {"erroneous", "ineffective"}
                    or row.get("recommendation_assessed_independently")]
            rows.sort(key=lambda row: (
                0 if row.get("screenshot_ref") else 1,
                row.get("behavior_priority", 2),
                0 if row.get("classification") == "erroneous" else
                1 if row.get("recommendation_assessed_independently") else
                2 if row.get("classification") == "ineffective" else 3,
                (row.get("decision_event") or {}).get("sequence", 0)))
            by_component[component_name] = rows
        # Include behavior transitions and reusable candidates even when
        # deterministic outcome attribution is inconclusive; otherwise the
        # visual review only sees choices already labelled as failures.
        for episode_id in game_report.get("episodes", []):
            previous_behavior_signature = None
            for event in events_by_episode.get(episode_id, []):
                if event.get("event_type") != "cpu.action_selection":
                    continue
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                score_rows = [row for row in payload.get("candidate_scores", []) if isinstance(row, dict)]
                behaviors = [row for row in score_rows if
                    (row.get("behavior_metadata") or {}).get("behavior_type") or
                    ":behavior:" in str(row.get("candidate_id") or "")]
                chosen_id = str(payload.get("candidate_id") or "")
                chosen_row = next((row for row in behaviors
                    if str(row.get("candidate_id") or "") == chosen_id), {})
                metadata = chosen_row.get("behavior_metadata") or {}
                behavior_type = payload.get("behavior_type") or metadata.get("behavior_type")
                behavior_label = payload.get("behavior") or metadata.get("behavior")
                signature = ((behavior_label, payload.get("target_id") or metadata.get("target_id"),
                    payload.get("selected_action"), payload.get("expected_effect"))
                    if behavior_label else None)
                is_transition = signature is not None and signature != previous_behavior_signature
                if signature is not None:
                    previous_behavior_signature = signature
                if not behaviors and not behavior_type and not is_transition:
                    continue
                event_ref = {key: event.get(key) for key in (
                    "event_id", "sequence", "event_type", "elapsed_gameplay_s")
                    if event.get(key) is not None}
                rows = by_component.setdefault("cpu", [])
                if any(row.get("decision_event", {}).get("event_id") == event.get("event_id") for row in rows):
                    continue
                rows.append({"component": "cpu", "classification": "inconclusive",
                    "reason": ("reusable behavior candidate requires independent visual review" if behaviors or behavior_type
                        else "significant CPU behavior transition requires independent visual review"),
                    "decision_event": event_ref,
                    "observation_id": payload.get("observation_id") or
                        (event.get("correlations") or {}).get("observation_id"),
                    "candidate_id": chosen_id or None, "trial_id": payload.get("trial_id"),
                    "candidate_ids": [str(row.get("candidate_id")) for row in behaviors if row.get("candidate_id")],
                    "behavior_type": behavior_type,
                    "behavior": behavior_label,
                    "behavior_selected_by_cpu": bool(behavior_type),
                    "behavior_priority": 0 if behaviors or behavior_type else 1,
                    "screenshot_ref": payload.get("screenshot_ref"),
                    "recommendation_assessed_independently": False,
                    "evidence": [event_ref]})
        # Behavior selections and alternatives are separate assessment targets;
        # sort again after inserting them so earlier generic decision failures
        # cannot crowd every reusable-behavior window out of the small budget.
        for rows in by_component.values():
            rows.sort(key=lambda row: (
                row.get("behavior_priority", 2),
                0 if row.get("screenshot_ref") else 1,
                0 if row.get("classification") == "erroneous" else
                1 if row.get("recommendation_assessed_independently") else
                2 if row.get("classification") == "ineffective" else 3,
                (row.get("decision_event") or {}).get("sequence", 0)))
        chosen = []
        # Reserve the bounded budget for actual behavior changes and reusable
        # candidates first. Evenly sample long transition sequences so reviews
        # cover the episode instead of only its startup.
        behavior_rows = [row for row in by_component.get("cpu", [])
            if row.get("behavior_priority", 2) < 2]
        if len(behavior_rows) > max_windows_per_game:
            indices = sorted({round(index * (len(behavior_rows) - 1) /
                max(1, max_windows_per_game - 1)) for index in range(max_windows_per_game)})
            behavior_rows = [behavior_rows[index] for index in indices]
        chosen.extend(behavior_rows[:max_windows_per_game])
        component_names = [name for name in ("cpu", "tactical_llm", "strategic_llm")
                           if by_component.get(name)]
        for index in range(max((len(by_component[name]) for name in component_names), default=0)):
            for component_name in component_names:
                rows = by_component[component_name]
                if (index < len(rows) and len(chosen) < max_windows_per_game and
                        rows[index] not in behavior_rows):
                    chosen.append(rows[index])
        if len(chosen) < max_windows_per_game:
            chosen.extend(game_report.get("action_sequence_assessments", [])[
                :max_windows_per_game-len(chosen)])
        for decision in chosen:
            episode_id = next((episode_id for episode_id in game_report.get("episodes", [])
                if episode_id in episodes and decision.get("decision_event", {}).get("event_id") in {
                    event.get("event_id") for event in events_by_episode.get(episode_id, [])}), None)
            if episode_id is None:
                continue
            events = events_by_episode[episode_id]
            target_id = (decision.get("decision_event") or {}).get("event_id")
            position = next((i for i, event in enumerate(events) if event.get("event_id") == target_id), None)
            if position is None:
                continue
            decision_payload = events[position].get("payload") if isinstance(
                events[position].get("payload"), dict) else {}
            source_decision = next((event for event in events
                if event.get("event_type") == "agent.decision" and
                isinstance(event.get("payload"), dict) and
                event["payload"].get("observation_id") == decision.get("observation_id")), None)
            if source_decision is not None:
                decision_payload = source_decision["payload"]
            observation_screenshots: dict[str, dict[str, Any]] = {}
            observation_frames: dict[str, int] = {}
            for event in events:
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                kind = event.get("event_type")
                if kind == "observation.available":
                    observation_id = payload.get("observation_id") or (event.get("correlations") or {}).get("observation_id")
                    screenshot = payload.get("screenshot")
                    frame_id = payload.get("frame_id")
                elif kind == "evidence.screenshot_retained":
                    observation_id = payload.get("observation_id") or (event.get("correlations") or {}).get("observation_id")
                    screenshot = payload.get("path")
                    frame_id = payload.get("frame_id")
                else:
                    continue
                if observation_id and isinstance(frame_id, int):
                    observation_frames[str(observation_id)] = frame_id
                if not observation_id or not isinstance(screenshot, str):
                    continue
                episode_dir = root / "episodes" / episode_id if root is not None else None
                candidates = ([root / screenshot, episode_dir / screenshot]
                              if root is not None and episode_dir is not None else [])
                image_path = next((path for path in candidates if path.is_file()), None)
                if image_path is not None:
                    observation_screenshots[str(observation_id)] = {
                        "observation_id": str(observation_id),
                        "frame_id": payload.get("frame_id"),
                        "path": image_path.relative_to(root).as_posix(),
                    }
            # Sampled frames retained by the diagnostic ring may lack a
            # screenshot_retained event. Recover exact, never nearest, pairs.
            episode_dir = root / "episodes" / episode_id if root is not None else None
            screenshot_dir = episode_dir / "screenshots" if episode_dir is not None else None
            if screenshot_dir is not None and screenshot_dir.is_dir():
                frame_to_observations: dict[int, list[str]] = defaultdict(list)
                observation_ids = {str((row.get("payload") or {}).get("observation_id") or
                    (row.get("correlations") or {}).get("observation_id") or "") for row in events}
                for observation_id in observation_ids:
                    if not observation_id:
                        continue
                    frame_id = observation_frames.get(observation_id)
                    if frame_id is None:
                        suffix = re.search(r":(\d+)$", observation_id)
                        frame_id = int(suffix.group(1)) if suffix else None
                    if frame_id is not None:
                        frame_to_observations[int(frame_id)].append(observation_id)
                for path in screenshot_dir.iterdir():
                    match = re.search(r"(?:frame-)?(\d+)\.(?:png|jpe?g)$", path.name, re.I)
                    if not match:
                        continue
                    frame_id = int(match.group(1))
                    for observation_id in frame_to_observations.get(frame_id, []):
                        observation_screenshots.setdefault(observation_id, {
                            "observation_id": observation_id, "frame_id": frame_id,
                            "path": path.relative_to(root).as_posix()})
            action_pair = {"pre_action": None, "post_action": None, "missing": []}
            decision_observation = str(decision.get("observation_id") or
                decision_payload.get("observation_id") or "")
            trial_id = decision.get("trial_id")
            retained_pairs = [event for event in events
                if event.get("event_type") == "abti.visual_action_pair" and
                isinstance(event.get("payload"), dict) and
                event["payload"].get("pre_action_observation_id") == decision_observation]
            retained_pair = retained_pairs[0] if retained_pairs else None
            if retained_pair is not None:
                pair_payload = retained_pair["payload"]
                action_pair["pre_action"] = observation_screenshots.get(str(decision_observation))
                action_pair["post_action"] = observation_screenshots.get(
                    str(pair_payload.get("post_action_observation_id")))
                action_pair["execution_ids"] = pair_payload.get("execution_ids", [])
                if action_pair["pre_action"] is None:
                    action_pair["missing"].append("pre_action_screenshot_not_retained")
                if action_pair["post_action"] is None:
                    action_pair["missing"].append("post_action_screenshot_not_retained")
            matching_executions = [event for event in events
                if event.get("event_type") == "action.execution_feedback" and
                isinstance(event.get("payload"), dict) and
                event["payload"].get("actual_input") is True and
                ((trial_id and event["payload"].get("candidate_trial_id") == trial_id) or
                 event["payload"].get("pre_action_observation_id") == decision_observation)]
            # Prefer a sampled execution with a retained pre-action frame so the
            # visual assessor receives an exact pair rather than an unrelated
            # first execution whose screenshots were intentionally omitted.
            execution = next((event for event in matching_executions
                if observation_screenshots.get(str((event.get("payload") or {}).get(
                    "pre_action_observation_id")))), None)
            if execution is None and matching_executions:
                execution = matching_executions[0]
            if retained_pair is not None and action_pair["pre_action"] and action_pair["post_action"]:
                pass
            elif execution is None:
                action_pair["missing"].append("confirmed_execution_not_linked_to_decision")
            else:
                execution_payload = execution["payload"]
                action_pair["execution_ids"] = [execution_payload.get("execution_id")]
                pre_id = execution_payload.get("pre_action_observation_id")
                action_pair["pre_action"] = observation_screenshots.get(str(pre_id))
                if action_pair["pre_action"] is None:
                    action_pair["missing"].append("pre_action_screenshot_not_retained")
                execution_trial = (trial_id or execution_payload.get("candidate_trial_id") or
                                   (execution.get("correlations") or {}).get("trial_id"))
                ended_trial = next((event for event in events
                    if event.get("event_type") == "learning.action_trial" and
                    isinstance(event.get("payload"), dict) and
                    event["payload"].get("event") in {"completed", "ended", "interrupted"} and
                    (event["payload"].get("trial_id") == execution_trial or
                     (event.get("correlations") or {}).get("trial_id") == execution_trial) and
                    event.get("sequence", 0) >= execution.get("sequence", 0)), None)
                post_id = None
                paired_post = next((event for event in events
                    if event.get("event_type") == "observation.available" and
                    isinstance(event.get("payload"), dict) and
                    event["payload"].get("paired_execution_id") ==
                        execution_payload.get("execution_id")), None)
                if paired_post is not None:
                    post_id = (paired_post.get("payload") or {}).get("observation_id")
                if ended_trial is not None:
                    post_id = post_id or ((ended_trial.get("correlations") or {}).get("observation_id") or
                               (ended_trial.get("payload") or {}).get("observation_id"))
                if not post_id:
                    next_observation = next((event for event in events
                        if event.get("event_type") == "observation.available" and
                        event.get("sequence", 0) > execution.get("sequence", 0)), None)
                    if next_observation is not None:
                        post_payload = next_observation.get("payload") or {}
                        post_id = post_payload.get("observation_id") or (
                            (next_observation.get("correlations") or {}).get("observation_id"))
                action_pair["post_action"] = observation_screenshots.get(str(post_id)) if post_id else None
                if action_pair["post_action"] is None:
                    action_pair["missing"].append("post_action_screenshot_not_retained")
            source_frame = decision_payload.get("source_frame_id")
            screenshot_context = []
            episode_dir = (root / "episodes" / episode_id) if root is not None else None
            screenshot_dir = episode_dir / "screenshots" if episode_dir is not None else None
            if screenshot_dir is not None and screenshot_dir.is_dir() and isinstance(source_frame, int):
                frame_paths = []
                for path in screenshot_dir.iterdir():
                    match = re.search(r"(?:frame-)?(\d+)\.(?:png|jpe?g)$", path.name, re.I)
                    if match:
                        frame_paths.append((int(match.group(1)), path))
                before = [item for item in frame_paths if item[0] <= source_frame]
                after = [item for item in frame_paths if item[0] >= source_frame]
                for item in ([max(before, default=None, key=lambda x: x[0]),
                              min(after, default=None, key=lambda x: x[0])]):
                    if item is None or abs(item[0] - source_frame) > 80:
                        continue
                    relative = item[1].relative_to(root).as_posix()
                    screenshot_context.append({"path": relative, "frame_id": item[0],
                        "offset_frames": item[0] - source_frame})
            # CPU selection can precede a failed or missing final agent.decision.
            # In that path, recover the exact source image from the observation
            # event instead of requiring source_frame_id on the decision payload.
            if not screenshot_context:
                source_observation_screenshot = observation_screenshots.get(decision_observation)
                if source_observation_screenshot:
                    screenshot_context.append({**source_observation_screenshot,
                        "offset_frames": 0})
            direct_screenshot = decision_payload.get("screenshot_ref")
            if direct_screenshot and not screenshot_context:
                direct_path = Path(str(direct_screenshot))
                possible_paths = ([direct_path] if direct_path.is_absolute() else
                    [root / direct_path, episode_dir / direct_path] if root is not None and episode_dir is not None else [])
                existing_path = next((path for path in possible_paths if path.is_file()), None)
                if (existing_path is not None and root is not None and
                        existing_path.resolve().is_relative_to(root.resolve())):
                    screenshot_context.append({"path": existing_path.resolve().relative_to(root.resolve()).as_posix(),
                        "frame_id": source_frame, "offset_frames": 0})
                else:
                    action_pair["missing"].append("decision_screenshot_reference_not_found")
            selected = events[max(0, position - 5):position + 8]
            related_ids = {decision.get("observation_id"), decision.get("candidate_id"), decision.get("trial_id")}
            related_ids.update(decision.get("candidate_ids", []))
            related_ids.update(decision.get("trial_ids", []))
            selected_ids = {event.get("event_id") for event in selected}
            for event in events:
                corr = event.get("correlations") if isinstance(event.get("correlations"), dict) else {}
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                if (event.get("event_id") not in selected_ids and
                    related_ids.intersection({str(corr.get(k) or payload.get(k))
                                             for k in ("observation_id", "candidate_id", "trial_id")})):
                    selected.append(event)
                    selected_ids.add(event.get("event_id"))
                if len(selected) >= 24:
                    break
            compact = []
            def bounded(value: Any, depth: int = 0) -> Any:
                if isinstance(value, str):
                    return value if len(value) <= 1200 else value[:1200] + "…[truncated]"
                if depth >= 4:
                    return "…[nested value omitted]"
                if isinstance(value, list):
                    return [bounded(item, depth + 1) for item in value[:24]]
                if isinstance(value, dict):
                    return {str(key): bounded(item, depth + 1)
                            for key, item in list(value.items())[:40]}
                if isinstance(value, (int, float, bool)) or value is None:
                    return value
                return str(value)[:1200]
            for event in selected[:24]:
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                # Keep responses and request metadata useful but bounded; raw prompts
                # remain available in the artifact files through read-only access.
                clipped = {}
                for key, value in payload.items():
                    if key in {"system_prompt", "user_prompt", "prompt", "screenshot_bytes", "image"}:
                        continue
                    if isinstance(value, (str, int, float, bool, type(None), list, dict)):
                        clipped[key] = bounded(value)
                compact.append({"event_id": event.get("event_id"), "sequence": event.get("sequence"),
                    "event_type": event.get("event_type"), "elapsed_gameplay_s": event.get("elapsed_gameplay_s"),
                    "correlations": event.get("correlations", {}), "payload": clipped})
            windows.append({"game_id": game, "episode_id": episode_id,
                "classification": decision.get("classification"), "reason": decision.get("reason"),
                "observation_id": decision.get("observation_id"),
                "component": decision.get("component"),
                "behavior_type": decision.get("behavior_type"),
                "behavior": decision.get("behavior"),
                "behavior_selected_by_cpu": decision.get("behavior_selected_by_cpu", False),
                "candidate_ids": decision.get("candidate_ids", []),
                "action_screenshot_pair": action_pair,
                # Only publish a reference the evidence collector actually
                # resolved to a retained file. A trace's direct reference can
                # be stale or relative to the runtime working directory.
                "screenshot_ref": (screenshot_context[0]["path"]
                    if screenshot_context else None),
                "screenshot_context": screenshot_context, "events": compact})
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for window in windows:
        grouped[window["game_id"]].append(window)
    balanced = []
    game_ids = sorted(grouped)
    for index in range(max((len(grouped[game]) for game in game_ids), default=0)):
        for game in game_ids:
            if index < len(grouped[game]) and len(balanced) < 24:
                balanced.append(grouped[game][index])
    return balanced


def _compact_component_context(report: dict[str, Any]) -> dict[str, Any]:
    """Bound Codex context while retaining aggregate and significant evidence."""
    def component_summary(row: dict[str, Any]) -> dict[str, Any]:
        keys = ("invocation_count", "invocations_per_minute", "mean_latency_s",
            "p95_latency_s", "valid_outputs", "invalid_outputs", "recommendations_accepted",
            "recommendations_rejected", "decisions_influenced", "decisions_changed",
            "actions_executed", "execution_completed", "execution_failed",
            "objective_progress_events", "quality", "recurring_failure_categories")
        return {key: row.get(key) for key in keys if key in row}
    per_game = {}
    for game, row in report.get("per_game", {}).items():
        scores = row.get("score_progression", [])
        if len(scores) > 12:
            indices = sorted({round(index * (len(scores) - 1) / 11) for index in range(12)})
            scores = [scores[index] for index in indices]
        weak = []
        for component, stats in row.get("components", {}).items():
            for decision in stats.get("decision_records", []):
                if decision.get("classification") not in {"erroneous", "ineffective"}:
                    continue
                weak.append({key: decision.get(key) for key in (
                    "component", "classification", "reason", "decision_event",
                    "observation_id", "request_id", "candidate_id", "trial_id", "evidence")
                    if key in decision})
                if len(weak) >= 6:
                    break
        per_game[game] = {"duration_s": row.get("duration_s"),
            "components": {name: component_summary(value)
                for name, value in row.get("components", {}).items()},
            "score_progression_sampled": scores,
            "timeline_30s": row.get("timeline_30s", []),
            "failure_patterns": row.get("failure_patterns", []),
            "representative_weak_decisions": weak}
    return {"schema_version": report.get("schema_version"),
        "overall": report.get("overall"), "per_game": per_game}


def _path_readable(path: Path) -> bool:
    try:
        if (path.name.endswith((".json", ".jsonl")) or
                path.name.endswith((".json.gz", ".jsonl.gz")) or
                _artifact_candidates(path) != [path]):
            with _open_artifact(path) as stream:
                while stream.read(1024 * 1024):
                    pass
        else:
            with path.open("rb") as stream:
                stream.read(1)
        return True
    except (OSError, ArtifactReadError):
        return False


def _investigation_access(root: Path, references: list[Path], games: list[str]) -> dict[str, Any]:
    """Check all evidence classes before Codex starts; paths are absolute in reports."""
    root = root.expanduser().resolve()
    source_paths = [
        ROOT / "AGENTS.md", ROOT / "docs/design/GCA-reference-design-v0.2.md",
        ROOT / "docs/design/functional-mapping.md", ROOT / "tools/abti/analysis.py",
        ROOT / "gca/gga_benchmark.py", ROOT / "harnesses/hybrid.py",
    ]
    source_missing = [str(path.resolve()) for path in source_paths
                      if not path.is_file() or not _path_readable(path)]
    missing: list[str] = []
    current_missing: list[str] = []

    def require(path: Path, *, current: bool) -> bool:
        resolved = path.resolve()
        candidates = _artifact_candidates(resolved)
        readable = bool(candidates) and _path_readable(resolved)
        if readable:
            return True
        missing.append(str(resolved))
        if current:
            current_missing.append(str(resolved))
        return False

    for name in ("config.json", "results.json"):
        require(root / name, current=True)
    run_config = _read_json(root / "config.json")
    artifact_profile = run_config.get("artifact_profile", "diagnostic")
    episode_dirs = [path.resolve() for path in (root / "episodes").iterdir()
                    if path.is_dir()] if (root / "episodes").is_dir() else []
    episode_inventory: dict[str, dict[str, Any]] = {}
    for game in games:
        episode = next((path for path in episode_dirs if path.name.endswith(f"_{game}")), None)
        if episode is None:
            current_missing.append(f"{root}/episodes/*_{game}")
            continue
        required = (("trace.jsonl",) if artifact_profile == "lean" else
                    ("trace.jsonl", "observations.jsonl", "inputs.jsonl",
                     "model_requests.jsonl", "model_responses.jsonl", "video.webm"))
        available = {name: require(episode / name, current=True) for name in required}
        screenshots = [path for folder in ("evidence", "screenshots", "observations")
                       if (episode / folder).is_dir()
                       for pattern in ("*.png", "*.jpg", "*.jpeg")
                       for path in (episode / folder).glob(pattern)]
        screenshot_ok = bool(screenshots) and _path_readable(screenshots[0])
        if not screenshot_ok and artifact_profile != "lean":
            missing.append(str((episode / "screenshots").resolve()))
            current_missing.append(str((episode / "screenshots").resolve()))
        episode_inventory[game] = {
            "directory": str(episode), "artifact_profile": artifact_profile,
            "files": available,
            "screenshots": len(screenshots), "screenshot_readable": screenshot_ok,
            "optional_artifacts_omitted": (["continuous screenshots", "video.webm",
                "observations.jsonl", "inputs.jsonl", "model_requests.jsonl",
                "model_responses.jsonl", "timeline.html"] if artifact_profile == "lean" else []),
        }

    reference_inventory = []
    for reference in references:
        reference = reference.expanduser().resolve()
        ref_missing = [str((reference / name).resolve()) for name in ("config.json", "results.json")
                       if not _artifact_candidates(reference / name) or
                       not _path_readable((reference / name).resolve())]
        traces = [episode / "trace.jsonl" for episode in (reference / "episodes").iterdir()
                  if episode.is_dir() and _artifact_exists(episode / "trace.jsonl")]
        if not traces:
            ref_missing.append(str((reference / "episodes").resolve()))
        reference_inventory.append({"directory": str(reference),
                                    "status": "available" if not ref_missing else "partial",
                                    "trace_files": len(traces), "missing": ref_missing})
        missing.extend(ref_missing)

    if source_missing:
        current_missing.extend(source_missing)
        missing.extend(source_missing)
    status = "blocked" if current_missing else "partial" if missing else "available"
    return {
        "status": status, "artifact_directory": str(root),
        "source_root": str(ROOT.resolve()), "source_files": [str(p.resolve()) for p in source_paths],
        "source_missing": source_missing, "games": episode_inventory,
        "references": reference_inventory, "missing": missing,
    }


def _verified_evidence_references(
    references: Any, *, artifact_root: Path, reference_roots: list[Path], games: list[str]
) -> list[dict[str, Any]]:
    if not isinstance(references, list):
        return []
    allowed_roots = [artifact_root.resolve(), ROOT.resolve(), *(p.resolve() for p in reference_roots)]
    verified = []
    for item in references:
        if not isinstance(item, dict):
            continue
        raw_path = item.get("artifact_path")
        game = item.get("game_id")
        evidence = item.get("evidence")
        if not isinstance(raw_path, str) or not raw_path.strip() or not isinstance(evidence, str) or not evidence.strip():
            continue
        path = Path(raw_path).expanduser()
        if not path.is_absolute():
            path = artifact_root / path
        path = path.resolve()
        if not _artifact_exists(path) or not _path_readable(path):
            continue
        if not any(path.is_relative_to(base) for base in allowed_roots):
            continue
        if game not in games and game != "source":
            continue
        event_id = item.get("event_id")
        if event_id is not None:
            if not isinstance(event_id, str) or not event_id:
                continue
            if path.name.endswith((".jsonl", ".jsonl.gz")):
                rows, malformed = _read_jsonl(path)
                if malformed or not any(row.get("event_id") == event_id for row in rows):
                    continue
        verified.append({**item, "artifact_path": str(path)})
    return verified


def _investigation_result(
    response: dict[str, Any], *, access: dict[str, Any], duration_s: float,
    token_usage: dict[str, int] | None, artifact_root: Path, reference_roots: list[Path],
    games: list[str],
) -> dict[str, Any]:
    claimed_games = response.get("inspected_games")
    inspected = list(dict.fromkeys(g for g in claimed_games if g in games)) if isinstance(claimed_games, list) else []
    evidence = _verified_evidence_references(
        response.get("evidence_references"), artifact_root=artifact_root,
        reference_roots=reference_roots, games=games)
    limitations = [str(item) for item in response.get("evidence_limitations", [])
                   if isinstance(item, str) and item.strip()] if isinstance(response.get("evidence_limitations"), list) else []
    missing_game_evidence = [game for game in games if not any(item.get("game_id") == game for item in evidence)]
    claimed_status = response.get("status")
    if access.get("status") == "blocked":
        status = "failed"
    elif claimed_status == "failed" or not evidence:
        status = "failed"
    elif (claimed_status == "complete" and access.get("status") == "available"
          and set(inspected) == set(games) and not missing_game_evidence and not limitations):
        status = "complete"
    else:
        status = "limited"
        if missing_game_evidence:
            limitations.append("No verified artifact reference was returned for: " + ", ".join(missing_game_evidence))
        if set(inspected) != set(games):
            limitations.append("Codex did not report inspecting all required games.")
        if access.get("status") != "available":
            limitations.extend(access.get("missing", []))
    issues = {issue["issue_id"]: issue for issue in response.get("issues", [])
              if isinstance(issue, dict) and issue.get("issue_id")}
    failure_reason = response.get("failure_reason")
    if status == "failed" and not failure_reason:
        failure_reason = "Codex did not produce verifiable artifact-backed findings."
    return {
        "status": status, "artifact_access": access, "inspected_games": inspected,
        "evidence_references": evidence, "evidence_limitations": list(dict.fromkeys(limitations)),
        "failure_reason": failure_reason if status == "failed" else None,
        "duration_s": round(duration_s, 3), "token_usage": token_usage,
        "issues": list(issues.values()), "issue_count": len(issues),
        "actionable_improvement_count": sum(bool(issue.get("correction") and issue.get("test")
            and issue.get("acceptance")) for issue in issues.values()),
        "trace_analysis": response.get("trace_analysis", ""),
        "improvements": response.get("improvements", ""),
        "quality_notes": response.get("quality_notes", ""),
    }


def _investigate(data: dict[str, Any], model: str, reasoning: str, timeout_s: int,
                 *, artifact_root: Path, references: list[Path]) -> dict[str, Any]:
    games = list(data["benchmark"]["config"].get("games") or OFFICIAL_GAME_ORDER)
    artifact_root = artifact_root.expanduser().resolve()
    references = [path.expanduser().resolve() for path in references]
    access = _investigation_access(artifact_root, references, games)
    compact_games = {}
    for game, row in data.get("per_game", {}).items():
        scores = row.get("score_progression", [])
        compact_games[game] = {"episode_id": row.get("episode_id"), "score_samples": len(scores),
            "first_score": scores[0] if scores else None, "last_score": scores[-1] if scores else None,
            "best_score": max((x.get("best", x.get("score")) for x in scores if isinstance(x.get("best", x.get("score")), (int,float))), default=None),
            "action_distribution": row.get("action_distribution"), "action_duration_mean_s": row.get("action_duration_mean_s"),
            "benchmark_metrics": row.get("benchmark_metrics")}
    benchmark = data["benchmark"]
    compact_benchmark = {"status": benchmark.get("status"), "aggregate_score": benchmark.get("aggregate_score"),
        "scoring_coverage": benchmark.get("scoring_coverage"), "config": benchmark.get("config"),
        "metrics": {k: benchmark.get("metrics", {}).get(k) for k in ("latency_s", "effective_actions", "effective_actions_per_s", "model_calls", "tokens", "execution_errors", "decision_timeouts", "episodes", "duration_s")},
        "games": {game: {k: row.get(k) for k in ("game_id", "status", "raw_score", "normalized_score", "duration_s", "seed", "model_calls", "effective_actions", "effective_actions_per_s", "execution_errors", "decision_timeouts", "latency_s")}
            for game, row in benchmark.get("games", {}).items()}}
    investigation_context = {"artifact_directory": str(artifact_root),
        "repository_root": str(ROOT.resolve()), "historical_reference_directories": [str(p) for p in references],
        "artifact_access": access, "configuration_validity": data["configuration_validity"],
        "benchmark": compact_benchmark, "checks": [{k: row.get(k) for k in ("check_id","status","severity","description","expected","observed","explanation","evidence")}
            for row in data["checks"]], "references": data["references"], "trace_summary": data["trace_summary"], "per_game": compact_games,
        "component_effectiveness": _compact_component_context(
            data.get("component_effectiveness", {})),
        "objective_reward_pipeline": data.get("objective_reward_pipeline", {}),
        "lifecycle_confirmation_gates": data.get("lifecycle_confirmation_gates", {}),
        "component_trace_windows": data.get("component_trace_windows", []),
        "relevant_source_files": ["agents/gga_adapter.py", "harnesses/hybrid.py",
            "harnesses/cpu/adaptive_explorer.py", "harnesses/tactical.py",
            "tools/abti/effectiveness.py", "tools/abti/analysis.py"]}
    roadmap_paths = ["AGENTS.md", "docs/roadmap.md", "docs/design/functional-mapping.md",
                     "docs/architecture.md", "docs/abti-issues.md"]
    version = str(benchmark.get("config", {}).get("hybrid_config") or "")
    experiment = next((path for path in (ROOT / "docs/experiments").glob("*.md")
                       if path.stem == version), None)
    if experiment:
        roadmap_paths.append(str(experiment.relative_to(ROOT)))
    investigation_context["roadmap_sources"] = {
        name: (ROOT / name).read_text(encoding="utf-8")
        for name in roadmap_paths if (ROOT / name).is_file()
    }
    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="abti-codex-") as temp:
        log=Path(temp)/"codex.jsonl"
        session=CodexSession(root=ROOT.resolve(),run_dir=Path(temp).resolve(),model=model,reasoning_effort=reasoning,
            turn_timeout_s=timeout_s,record_events=True,wait_for_usage_limit=False)
        sandbox_access = session.readonly_sandbox_preflight()
        access["sandbox"] = sandbox_access
        if access["status"] == "blocked" or sandbox_access.get("status") != "available":
            access["status"] = "blocked"
            reason = sandbox_access.get("error") or "Required source or benchmark evidence is not readable."
            return _investigation_result(
                {"status": "failed", "failure_reason": reason,
                 "evidence_limitations": [reason],
                 "trace_analysis": "Codex investigation was not started because the read-only artifact access preflight failed.",
                 "improvements": "# Improvements\n\nNo Codex recommendations were generated because artifact access was unavailable.\n",
                 "quality_notes": reason},
                access=access, duration_s=time.monotonic()-start, token_usage=None,
                artifact_root=artifact_root, reference_roots=references, games=games)
        schema={
            "type":"object", "properties":{
                "status":{"type":"string","enum":["complete","limited","failed"]},
                "inspected_games":{"type":"array","items":{"type":"string","enum":games}},
                "evidence_limitations":{"type":"array","items":{"type":"string"}},
                "failure_reason":{"type":["string","null"]},
                "evidence_references":{"type":"array","items":{"type":"object","properties":{
                    "game_id":{"type":"string","enum":[*games,"source"]},
                    "artifact_path":{"type":"string"}, "event_id":{"type":["string","null"]},
                    "evidence":{"type":"string"}},"required":["game_id","artifact_path","event_id","evidence"],
                    "additionalProperties":False}},
                "issues": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                    "properties": {
                        **{key: {"type": "string"} for key in ("issue_id", "title", "affected_games",
                            "evidence", "source", "root_cause", "correction", "test", "acceptance",
                            "roadmap_milestone", "target_version")},
                        "severity": {"type": "string", "enum": ["critical", "high", "medium", "low"]},
                        "category": {"type": "string", "enum": ["DEFECT", "CAPABILITY_GAP", "ROADMAP",
                            "OPTIMIZATION", "INVESTIGATION"]},
                        "functions": {"type": "array", "items": {"type": "string",
                            "enum": [f"F{i}" for i in range(1, 10)]}},
                        "blocks_progression": {"type": "boolean"},
                    },
                    "required": ["issue_id", "title", "severity", "category", "functions", "affected_games",
                                 "evidence", "source", "root_cause", "correction", "test", "acceptance",
                                 "roadmap_milestone", "target_version", "blocks_progression"]}},
                "trace_analysis":{"type":"string"}, "improvements":{"type":"string"},
                "quality_notes":{"type":"string"}},
            "required":["status","inspected_games","evidence_limitations","failure_reason",
                "evidence_references","issues","trace_analysis","improvements","quality_notes"],
            "additionalProperties":False}
        prompt = f"""Read-only investigation of a completed GCA benchmark. Do not modify source/artifacts and do not run gameplay.
Absolute paths and preflight: {json.dumps(investigation_context,ensure_ascii=False)}
Use the repository root as the working directory. Read the artifact directory and every listed historical reference directly using absolute paths. For each game, inspect bounded trace windows, screenshots/recordings, model requests/responses, actual inputs and evaluator-side score progression. Inspect the relevant source functions. Evaluator-side scores are diagnostic only and were not visible to the gameplay agent.

Status rules: `complete` only when all listed games and required evidence classes were inspected and you can cite existing artifact files/events for findings; `limited` when some direct inspection occurred but evidence coverage is incomplete; `failed` when you cannot meaningfully inspect the source/artifacts. List exactly which games you inspected and the evidence limitations. Return an evidence_references entry for each game, using an absolute artifact_path, an actual event_id when citing a JSONL event, and a brief evidence description. Do not claim a file/event was inspected unless you read it.

Interpret benchmark validity and references consistently: trust `configuration_validity` and each deterministic reference `compatible` field. A valid configuration compared with a compatible reference is a controlled comparison; an incompatible reference is contextual only. Preserve scores as recorded. F1-F9 guide investigation, but prioritize observed defects and gameplay impact. Evaluate every failed or warning check and every material per-game regression. Map each to unique issue IDs or explain why it needs no issue. Consolidate duplicate causes and preserve all supporting evidence. Read roadmap_sources before classifying issues. Use DEFECT for incorrect behavior in an implemented capability and CAPABILITY_GAP for an enabled, implemented capability that performs ineffectively; classify both as current-version corrections regardless of an associated future milestone or target_version. Reserve ROADMAP for a genuinely unimplemented capability that requires future work. Use OPTIMIZATION for potential efficiency improvements and INVESTIGATION for unresolved causes. Learned rejection recognition belongs to V8.1; comprehensive mechanics discovery belongs to V9. Identify affected F1–F9 capabilities, related implementation and milestone, recommended target version and whether the issue blocks progression. Reuse registered issue IDs for recurring causes and group overlapping evidence under one ID. Propose new stable IDs only for distinct issues. Treat returned issues as proposed register updates; never edit the issue register or mark a fix benchmark-validated without a new qualifying result. For each issue, put the supporting artifact path and exact event IDs, observation IDs, or timestamps directly in its evidence field. In acceptance, specify what to run, what to measure, and the threshold or expected result. For a hypothesis, define what evidence would justify an implementation change. Preserve the concrete code change and regression test in their own fields. Return structured status, inspected_games, evidence_limitations, failure_reason, evidence_references, trace_analysis, improvements and quality_notes."""
        prompt += "\nFor CPU, tactical LLM and strategic LLM, distinguish execution ownership from influence and assess invocation, latency, validation, acceptance, decision changes, linked action outcomes and objective progress. Use component_effectiveness and component_trace_windows; inspect cited raw trace intervals, screenshots when available, model requests/responses, and relevant source files listed in the context. Score change alone is not causal evidence. For each significant weak pattern, state responsible component, event/observation evidence, frequency, gameplay impact, root cause or uncertainty, severity and specific code correction."
        prompt += "\nUse G1-G6 as the primary gameplay effectiveness report. In improvements, prioritize by expected normalized-score improvement potential, supporting evidence, frequency, confidence, and regression risk; do not present a numeric gain without matched results. Consolidate findings with the same confirmed root cause across functional groups, retaining G5 as the upstream cause when G6 is downstream. For every completed root-cause investigation, cite the repository-relative source file, function or class, and line range plus exact trace event/observation IDs. If source lines or root cause are unavailable, mark the investigation incomplete and retain concrete next evidence steps. Keep the narrative compact: aggregate repetitions and identify only significant gameplay transitions, failures, score progress and learning."
        try:
            response=session.turn(prompt,schema,sandbox="read-only")
            return _investigation_result(
                response, access=access, duration_s=time.monotonic()-start,
                token_usage=logged_usage(log), artifact_root=artifact_root,
                reference_roots=references, games=games)
        except Exception as exc:
            reason = f"{type(exc).__name__}: {exc}"
            access["investigation_error"] = reason
            return _investigation_result(
                {"status": "failed", "failure_reason": reason,
                 "evidence_limitations": ["Codex session did not return a valid investigation."],
                 "trace_analysis": "Codex investigation failed; deterministic checks remain available.",
                 "improvements": "# Improvements\n\nNo Codex recommendations were generated; see deterministic findings in `trace-analysis.md`.\n",
                 "quality_notes": reason},
                access=access, duration_s=time.monotonic()-start, token_usage=logged_usage(log),
                artifact_root=artifact_root, reference_roots=references, games=games)


def _archive_prior_reports(directory: Path) -> None:
    for name in ("benchmark-report.md","trace-analysis.md","improvements.md","abti-summary.md"):
        original=directory/name
        archived=directory/"legacy"/name
        if original.is_file() and not archived.exists():
            archived.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(original,archived)


def _summary_report(data: dict[str, Any]) -> str:
    benchmark = data.get("benchmark", {})
    metrics = benchmark.get("metrics", {})
    score = benchmark.get("aggregate_score")
    coverage = benchmark.get("scoring_coverage")
    checks = data.get("checks", [])
    counts = {status: sum(row.get("status") == status for row in checks)
              for status in ("PASS", "WARNING", "FAIL", "INSUFFICIENT_EVIDENCE", "NOT_APPLICABLE")}
    lines = ["# ABTI Summary", "", f"- **Run:** `{benchmark.get('config', {}).get('benchmark_version') or 'unknown'}` / `"
             f"{benchmark.get('config', {}).get('run_id') or Path(data.get('artifact_directory', '.')).name}`",
             f"- **Configuration:** {data.get('configuration_validity', 'unknown')}",
             f"- **Benchmark status:** {benchmark.get('status', 'unknown')}",
             f"- **Aggregate normalized score:** {score if score is not None else 'N/A'}",
             f"- **Scoring coverage:** {coverage if coverage is not None else 'N/A'}",
             f"- **Effective checklist coverage:** {len(checks) - counts['INSUFFICIENT_EVIDENCE'] - counts['NOT_APPLICABLE']} / {len(checks)} registered checks supported by evidence",
             f"- **Checklist results:** {counts['PASS']} pass, {counts['WARNING']} warning, "
             f"{counts['FAIL']} fail, {counts['INSUFFICIENT_EVIDENCE']} insufficient evidence, "
             f"{counts['NOT_APPLICABLE']} not applicable",
             f"- **Model calls:** {metrics.get('model_calls', 'N/A')}", "",
             "Check-level details and evidence gaps are in `trace-analysis.md`.", ""]
    return "\n".join(lines)


def _improvements_report(investigation: dict[str, Any]) -> str:
    """Render concise, prioritized corrections without losing source-level evidence."""
    issues = [dict(issue) for issue in (investigation.get("issues") or [])]
    for issue in issues:
        proposal = issue.get("updated_classification")
        if isinstance(proposal, dict) and proposal.get("category"):
            issue["report_category"] = proposal["category"]
            issue["report_classification_proposed"] = True
    consolidated: dict[str, dict[str, Any]] = {}
    for issue in issues:
        key = str(issue.get("root_cause_key") or f"issue:{issue.get('issue_id')}")
        current = consolidated.get(key)
        if current is None:
            issue["consolidated_issue_ids"] = [issue.get("issue_id")]
            consolidated[key] = issue
            continue
        current["consolidated_issue_ids"] = list(dict.fromkeys([
            *current.get("consolidated_issue_ids", []), issue.get("issue_id")]))
        for field in ("functional_groups", "related_finding_ids", "functions"):
            current[field] = list(dict.fromkeys([*(current.get(field) or []), *(issue.get(field) or [])]))
        for field in ("evidence", "source", "correction", "test", "acceptance"):
            values = list(dict.fromkeys(value for value in
                [current.get(field), issue.get(field)] if isinstance(value, str) and value.strip()))
            current[field] = "\n\n".join(values)
        impact_order = {"high_potential": 0, "medium_potential": 1,
            "low_potential": 2, "unknown": 3}
        if impact_order.get(issue.get("expected_normalized_score_impact"), 3) < impact_order.get(
                current.get("expected_normalized_score_impact"), 3):
            current["expected_normalized_score_impact"] = issue["expected_normalized_score_impact"]
    issues = list(consolidated.values())
    if not issues:
        overview = (investigation.get("improvements") or "").strip()
        return (overview or "# Improvements\n\nNo actionable proposals were recorded. See `trace-analysis.md`.") + "\n"
    lines = ["# Improvements", ""]
    lines.extend(["Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.", ""])
    from collections import Counter

    for field in ("category", "severity", "target_version"):
        source_field = "report_category" if field == "category" else field
        counts = Counter(issue.get(source_field) or issue.get(field) or "Unclassified" for issue in issues)
        lines.extend([f"**Counts by {field.replace('_', ' ')}**", "",
                      ", ".join(f"{name} ({count})" for name, count in sorted(counts.items())), ""])
    severity_rank = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    impact_rank = {"high_potential": 0, "medium_potential": 1, "low_potential": 2, "unknown": 3}
    issues = sorted(issues, key=lambda issue: (
        impact_rank.get(issue.get("expected_normalized_score_impact"), 4),
        not bool(issue.get("blocks_progression")),
        severity_rank.get(issue.get("severity"), 4), issue.get("issue_id", "")))
    sections = {
        "Current-version corrections": {"DEFECT", "CAPABILITY_GAP"},
        "Future roadmap capabilities": {"ROADMAP"},
        "Optimization opportunities": {"OPTIMIZATION"},
        "Required investigations": {"INVESTIGATION"},
    }
    for section, categories in sections.items():
        lines.extend([f"## {section}", ""])
        group = []
        for issue in issues:
            category = issue.get("report_category") or issue.get("category") or "INVESTIGATION"
            # The category states whether this is an existing defect or genuinely
            # new roadmap work. A future target can be an optional association for
            # an existing capability and must not hide its current correction.
            if category in categories:
                group.append(issue)
        if not group:
            lines.extend(["No issues recorded.", ""])
        for issue in group:
            lines.extend([f"### {issue['issue_id']} — {issue.get('title') or 'Finding'}", ""])
            proposal_note = (" (proposed; persistent register update still requires approval)"
                if issue.get("report_classification_proposed") else "")
            for label, key in (
                ("Consolidated issue IDs", "consolidated_issue_ids"),
                ("Related findings / functional areas / groups", "related_finding_ids"),
                (f"Category{proposal_note}", "report_category" if issue.get("report_classification_proposed") else "category"),
                ("Severity", "severity"), ("Functional areas", "functions"), ("Functional groups", "functional_groups"),
                ("Expected normalized-score impact (qualitative)", "expected_normalized_score_impact"),
                ("Affected games", "affected_games"), ("Trace evidence", "evidence"),
                ("Source functions", "source"), ("Root cause", "root_cause"),
                ("Roadmap milestone", "roadmap_milestone"), ("Recommended target version", "target_version"),
                ("Classification rationale", "updated_classification"),
                ("Blocks progression", "blocks_progression"),
                ("Investigation status", "investigation_status"),
                ("Recommended correction", "correction"), ("Regression test", "test"),
                ("Measurable acceptance criteria", "acceptance"), ("Remaining uncertainties", "uncertainties"),
            ):
                value = issue.get(key)
                if isinstance(value, (list, dict)):
                    value = ", ".join(value)
                    if isinstance(issue.get(key), dict):
                        value = json.dumps(issue[key], ensure_ascii=False, sort_keys=True)
                lines.extend([f"**{label}**", "", str(value if value is not None else "Unavailable"), ""])
    return "\n".join(lines).rstrip() + "\n"


def _reconcile_functional_investigations(investigation: dict[str, Any],
                                         functional: dict[str, Any],
                                         prior_issues: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Preserve investigation history while withdrawing claims contradicted by trace facts."""
    reconciliations = []
    issue_rows = list(investigation.get("issues", []))
    known_ids = {str(row.get("issue_id")) for row in issue_rows}
    issue_rows.extend(row for row in (prior_issues or [])
        if str(row.get("issue_id")) not in known_ids)
    for issue in issue_rows:
        title = str(issue.get("title") or "").casefold()
        if "reusable behavior not selected" not in title and "reusable behaviour not selected" not in title:
            continue
        affected = str(issue.get("affected_games") or "").casefold()
        selected = []
        for game, row in functional.get("per_game", {}).items():
            if affected and game.casefold() not in affected:
                continue
            groups = row.get("groups", {})
            if not groups and row.get("episode_summaries"):
                groups = {group_id: group for episode in row["episode_summaries"].values()
                    for group_id, group in (episode.get("groups") or {}).items()}
            pipeline = (groups.get("G3") or {}).get("reusable_behavior_pipeline") or {}
            if pipeline.get("cpu_selected_count", pipeline.get("selected_count", 0)):
                selected.append((game, pipeline))
        if selected:
            references = list(dict.fromkeys(event_id for _, pipeline in selected
                for event_id in pipeline.get("selected_event_ids", [])))[:16]
            note = ("The original zero-selection claim is contradicted by later deterministic trace evidence: "
                "CPU selected at least one reusable behavior. Current reports distinguish CPU selection, "
                "final arbitration and physical dispatch; retain the original classification as history only.")
            issue["reconciliation_status"] = "withdrawn_contradicted"
            issue["reconciliation_note"] = note
            issue["reconciliation_evidence_references"] = references
            reconciliations.append({"issue_id": issue.get("issue_id"),
                "status": "withdrawn_contradicted", "reason": note,
                "evidence_references": references,
                "prior_investigation_status": (issue.get("prior_investigation") or {}).get("status"),
                "prior_root_cause": (issue.get("prior_investigation") or {}).get("root_cause")})
    investigation["reconciliations"] = reconciliations
    return investigation


def _prior_reusable_behavior_issues(root: Path) -> list[dict[str, Any]]:
    """Read older staged behavior findings for explicit reconciliation in labeled replays."""
    stage = root / "abti" / "staged-investigation"
    classification_path = stage / "classification.json"
    try:
        classification = json.loads(classification_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    previous = []
    for issue in classification.get("issues", []):
        title = str(issue.get("title") or "").casefold()
        if "reusable behavior not selected" not in title and "reusable behaviour not selected" not in title:
            continue
        item_path = stage / "issues" / f"{issue.get('issue_id')}.json"
        try:
            investigation = json.loads(item_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            investigation = None
        previous.append({**issue, "prior_investigation": investigation,
            "prior_classification_path": str(classification_path.relative_to(root)),
            "prior_investigation_path": str(item_path.relative_to(root)) if item_path.is_file() else None})
    return previous


def _write_reports(root: Path, data: dict[str, Any], investigation: dict[str, Any], *, report_label=None) -> None:
    out=root/"abti"
    run_id=str(data["benchmark"]["config"].get("run_id") or root.name)
    git_run_directory = _git_run_directory(run_id, root, data["benchmark"]["config"])
    if report_label:
        out = out / report_label
        # A labeled replay is a separate historical analysis. Do not replace
        # the run's unlabelled reports while publishing its labeled copies.
        mirrors = (out, git_run_directory / report_label)
    else:
        mirrors = (out, git_run_directory)
    for directory in mirrors: _archive_prior_reports(directory)
    raw_manifest = _publish_raw_evidence(root, run_id, git_run_directory)
    benchmark=_benchmark_report(data)
    benchmark += (f"\nRaw evidence publication: `{raw_manifest.get('status', 'unknown')}`; "
                 f"{len(raw_manifest.get('files', []))} files published; "
                 f"{len(raw_manifest.get('missing_evidence', []))} missing or blocked. "
                 "See `raw-evidence-manifest.json` for checksums, compression and omissions.\n")
    summary=("# ABTI Summary\n\n" + _functional_summary_report(data) + "\n" +
        _summary_report(data).replace("# ABTI Summary\n", "## Run and benchmark\n", 1))
    trace=_deterministic_report(data["checks"])
    if data.get("component_effectiveness"):
        trace += "\n" + _component_effectiveness_report(data["component_effectiveness"])
    trace += "\n" + _objective_reward_pipeline_report(data.get("objective_reward_pipeline", {}))
    trace += "\n" + _lifecycle_confirmation_gates_report(
        data.get("lifecycle_confirmation_gates", {}))
    trace += "\n" + _reusable_behavior_report(data.get("functional_diagnostics", {}))
    trace += "\n" + _functional_timeline_report(data.get("functional_diagnostics", {}))
    trace += "\n" + _visual_decision_assessment_report(investigation)
    if investigation.get("reconciliations"):
        trace += "\n## Investigation reconciliation with deterministic evidence\n\n"
        for row in investigation["reconciliations"]:
            refs = ", ".join(row.get("evidence_references", [])) or "no event IDs supplied"
            trace += f"- **{row.get('issue_id')} — {row.get('status')}:** {row.get('reason')} Evidence: {refs}.\n"
    coverage = data.get("original_checklist_coverage", [])
    if coverage:
        coverage_counts = Counter(str(row.get("coverage") or "unknown") for row in coverage)
        mapped_count = sum(bool(row.get("mapped_check")) for row in coverage)
        trace += "\n## Original 100-check coverage\n\n"
        trace += (f"{len(coverage)} requirements reviewed; {mapped_count} mapped to a registered deterministic check. "
            + "; ".join(f"{status}: {count}" for status, count in sorted(coverage_counts.items()))
            + ". Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.\n")
    if investigation.get("investigation_counts") is not None:
        trace += "\n## Root-cause investigation status\n\n"
        trace += "Investigation statuses: " + json.dumps(investigation["investigation_counts"], sort_keys=True) + "\n"
        trace += "Investigation attempt outcomes: " + json.dumps(
            investigation.get("investigation_attempt_counts", {}), sort_keys=True) + "\n"
        trace += (f"\nClassification freshness: `{investigation.get('classification_freshness', 'unknown')}`; "
                    f"classification duration: `{investigation.get('classification_duration_s', 'N/A')}s`; "
                    f"investigation duration this resume: `{investigation.get('investigation_duration_s', 'N/A')}s`; "
                    f"cumulative investigation duration: `{investigation.get('cumulative_investigation_duration_s', 'N/A')}s`; "
                    f"per-issue limit: `{investigation.get('issue_timeout_s', 'N/A')}s`; "
                    f"new calls: `{investigation.get('new_investigation_calls', 'N/A')}`; "
                    f"recorded calls: `{investigation.get('total_recorded_issue_calls', 'N/A')}`; "
                    f"reused results: `{investigation.get('reused_investigations', 'N/A')}`; "
                    f"remaining budget: `{investigation.get('remaining_total_budget_s', 'N/A')}s`.\n")
        trace += "\n| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |\n|---|---|---|---:|---:|---|\n"
        for ident, item in investigation.get("investigation_details", {}).items():
            error = str(item.get("error") or "").replace("|", "\\|").replace("\n", " ")
            trace += f"| {ident} | {item.get('status')} | {item.get('last_attempt_status', 'N/A')} | {item.get('duration_s', 'N/A')} | {item.get('allocated_timeout_s', 'N/A')} | {error} |\n"
    if "issue_count" in investigation:
        trace += (f"\nCodex reported {investigation['issue_count']} distinct issues and "
                  f"{investigation['actionable_improvement_count']} actionable improvements.\n")
    if investigation.get("status") in {"complete", "limited"}:
        narrative = investigation.get("trace_analysis")
        if not narrative:
            narrative = ("The saved investigation contains structured issue findings but no narrative trace analysis. "
                         "See `improvements.md` for issue evidence and recommended corrections.\n")
        trace += "\n## Codex Investigation\n\n"+narrative.rstrip()+"\n"
        if investigation.get("status") == "limited":
            trace += "\n## Investigation status: Limited\n\n" + "\n".join(
                f"- {item}" for item in investigation.get("evidence_limitations", [])) + "\n"
        if investigation.get("quality_notes"): trace += "\n## Analysis quality and limits\n\n"+investigation["quality_notes"].strip()+"\n"
    else:
        trace += f"\n## Codex Investigation: {investigation.get('status', 'failed').title()}\n\n" + str(
            investigation.get("failure_reason") or "Investigation could not proceed.") + "\n"
    functional_investigation = dict(investigation)
    if data.get("functional_diagnostics", {}).get("prioritized_issues"):
        functional_investigation["issues"] = data["functional_diagnostics"]["prioritized_issues"]
    improvements = (_improvements_report(functional_investigation) + "\n" +
        _reusable_behavior_report(data.get("functional_diagnostics", {})))
    if investigation.get("reconciliations"):
        improvements += "\n## Historical findings reconciled with current trace evidence\n\n"
        for row in investigation["reconciliations"]:
            references = ", ".join(row.get("evidence_references", [])) or "no event IDs available"
            improvements += (f"- **{row.get('issue_id')} — {row.get('status')}:** {row.get('reason')} "
                f"Current trace evidence: {references}. Prior investigation status: "
                f"{row.get('prior_investigation_status') or 'not recorded'}; prior root cause: "
                f"{row.get('prior_root_cause') or 'not recorded'}.\n")
    for directory in mirrors:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"abti-summary.md").write_text(summary,encoding="utf-8")
        (directory/"benchmark-report.md").write_text(benchmark,encoding="utf-8")
        (directory/"trace-analysis.md").write_text(trace,encoding="utf-8")
        (directory/"improvements.md").write_text(improvements,encoding="utf-8")
    data["investigation"]={key:investigation.get(key) for key in (
        "status", "artifact_access", "inspected_games", "evidence_references",
        "evidence_limitations", "failure_reason", "duration_s", "token_usage",
        "quality_notes", "issues", "issue_count", "actionable_improvement_count",
        "decision_assessments", "investigation_counts", "investigation_attempt_counts",
        "investigation_details", "classification_freshness", "classification_failure",
        "classification_duration_s", "issue_timeout_s", "investigation_duration_s",
        "cumulative_investigation_duration_s", "new_investigation_calls",
        "total_recorded_issue_calls", "parallel_investigation_workers",
        "investigation_timeout_allocations_s", "reused_investigations",
        "remaining_total_budget_s", "current_version", "reconciliations") if key in investigation}
    data["proposed_issue_register_updates"] = {
        "benchmark": run_id, "issues": investigation.get("issues", []),
    }
    (out/"analysis.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    for directory in mirrors:
        staged.atomic_json(directory/"proposed-issue-register-updates.json",
                           data["proposed_issue_register_updates"])
    # Retire only superseded ABTI analysis products for this reanalysed run.
    for name in ("evidence-index.json","evidence-packages.json","investigation-queue.json","improvements.json","investigation.json"):
        (out/name).unlink(missing_ok=True)
    shutil.rmtree(out/"investigator",ignore_errors=True)


def analyse_artifacts(root: Path, *, references: list[Path] | None=None,
                      model: str=DEFAULT_ANALYSIS_MODEL, reasoning: str=DEFAULT_ANALYSIS_REASONING,
                      timeout_s: int=720, thresholds: dict[str,float] | None=None,
                      report_label: str | None = None, deterministic_only: bool = False,
                      issue_timeout_s: int = staged.DEFAULT_ISSUE_TIMEOUT_S,
                      total_budget_s: int = staged.DEFAULT_TOTAL_INVESTIGATION_BUDGET_S, max_issues: int = 4,
                      refresh_classification: bool = False, rerun_issues: tuple[str, ...] = ()) -> dict[str,Any]:
    root=root.expanduser().resolve()
    references=[path.expanduser().resolve() for path in (references or [])]
    artifact_read_errors: list[str] = []
    results=_read_results(root, errors=artifact_read_errors)
    published_manifest = root / "raw-evidence-manifest.json"
    if published_manifest.is_file():
        manifest = _read_json(published_manifest, errors=artifact_read_errors, verify_manifest=False)
        if manifest.get("status") != "complete":
            artifact_read_errors.append(
                f"{published_manifest}: publication status is {manifest.get('status', 'unknown')}")
        artifact_read_errors.extend(
            f"{row.get('source')}: {row.get('reason', 'missing or incomplete evidence')}"
            for row in manifest.get("missing_evidence", []))
    config=results.get("config") or _read_json(root/"config.json")
    events_by_episode: dict[str,list[dict[str,Any]]]={}
    malformed=[]
    episode_paths = {episode.name: episode for episode in _episodes(root)}
    for episode in episode_paths.values():
        events,bad=_load_episode(episode, errors=artifact_read_errors)
        events_by_episode[episode.name]=events
        malformed.extend(f"{episode.name}/{item}" for item in bad)
    refs=_reference_info(results,config,references or [], errors=artifact_read_errors)
    checks=run_checks(events_by_episode, config=config, results=results, references=refs,
        malformed=malformed, thresholds=thresholds, episode_paths=episode_paths,
        artifact_read_errors=artifact_read_errors)
    capability_health = build_capability_health(events_by_episode, config, results)
    trace_summary, per_game = _summarize_trace(events_by_episode, malformed)
    component_effectiveness = analyze_component_effectiveness(events_by_episode)
    component_trace_windows = _component_trace_windows(events_by_episode, component_effectiveness, root=root)
    objective_reward_pipeline = _objective_reward_pipeline(events_by_episode, config)
    lifecycle_confirmation_gates = _lifecycle_confirmation_gates(events_by_episode)
    games=_result_games(results)
    score_distributions = _score_distributions(results, config.get("games"))
    for game,row in games.items():
        summary = per_game.setdefault(game, {})
        hybrid = row.get("hybrid") or {}
        if summary.get("recovery") is None and isinstance(hybrid.get("lifecycle"), dict):
            summary["recovery"] = {key: value for key, value in hybrid["lifecycle"].items()
                if key not in {"states", "state_seconds", "transitions"}}
        if summary.get("recognized_signatures") is None:
            summary["recognized_signatures"] = hybrid.get("visual_signatures_recognized")
        if "action_rejections" in hybrid:
            summary["action_rejections"] = hybrid["action_rejections"]
        summary["benchmark_metrics"]={k:row.get(k) for k in ("latency_s","model_calls","effective_actions","effective_actions_per_s","execution_errors","decision_timeouts")}
    metrics=_metrics(results)
    benchmark={"status":results.get("status"),"aggregate_score":results.get("aggregate_score"),"scoring_coverage":results.get("scoring_coverage") or metrics.get("scoring_coverage"),
        "config":config,"games":games,"episodes":_result_game_rows(results),"metrics":metrics,
        "artifact_storage":results.get("artifact_storage"),
        "hybrid_metrics":results.get("hybrid_metrics")}
    data={"schema_version":2,"generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"artifact_directory":str(root),
        "source_revision":config.get("source_revision"),"benchmark":benchmark,"configuration_validity":"invalid" if checks[0]["status"]=="FAIL" else "valid",
        "checks":checks,"original_checklist_coverage":original_coverage(checks),"references":refs,"trace_summary":trace_summary,"per_game":per_game}
    data["capability_health"] = capability_health
    data["score_distributions"] = score_distributions
    data["component_effectiveness"] = component_effectiveness
    data["component_trace_windows"] = component_trace_windows
    data["objective_reward_pipeline"] = objective_reward_pipeline
    data["lifecycle_confirmation_gates"] = lifecycle_confirmation_gates
    # Persist G1-G6 deterministic findings in the evidence package before the
    # classifier and issue investigations select what to inspect.
    functional_inputs = dict(component_trace_windows=component_trace_windows,
        objective_reward_pipeline=objective_reward_pipeline,
        lifecycle_confirmation_gates=lifecycle_confirmation_gates,
        debug=bool(config.get("abti_debug")))
    data["functional_diagnostics"] = _functional_diagnostics(
        events_by_episode, investigation={}, **functional_inputs)
    # Save deterministic evidence before any external investigation starts.
    evidence_dir = root / "abti"
    if report_label:
        evidence_dir /= report_label
    evidence_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=evidence_dir,
                                     prefix=".evidence-", delete=False) as stream:
        temporary_path = Path(stream.name)
        try:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temporary_path.unlink(missing_ok=True)
            raise
    os.replace(temporary_path, evidence_dir / "deterministic-evidence.json")
    investigation = ({"status": "skipped", "failure_reason": "Deterministic historical replay."}
                     if deterministic_only else staged.run(data, root, references, model=model, reasoning=reasoning,
                         output=evidence_dir / 'staged-investigation', timeout_s=timeout_s,
                         issue_timeout_s=issue_timeout_s,
                         total_budget_s=total_budget_s, max_issues=max_issues,
                         refresh=refresh_classification, rerun=rerun_issues))
    investigation["component_trace_windows"] = component_trace_windows
    data["functional_diagnostics"] = _functional_diagnostics(
        events_by_episode, investigation=investigation, **functional_inputs)
    _reconcile_functional_investigations(investigation, data["functional_diagnostics"],
        _prior_reusable_behavior_issues(root) if report_label else [])
    _write_reports(root, data, investigation, report_label=report_label)
    return data
