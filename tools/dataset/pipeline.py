"""Resumable GCA browser-game dataset campaign using Game2Player Scout/Builder."""

from __future__ import annotations

import argparse
import asyncio
import math
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import shutil
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml
from filelock import FileLock, Timeout as FileLockTimeout

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "datasets" / "browser_games_v1"
DEFAULT_G2P = Path("/home/zodrak/Game2Player")
CATEGORIES = (
    "platformer", "shooter", "arcade", "puzzle", "racing", "strategy",
    "adventure", "simulation", "rpg", "sports_other",
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-.") or "run"


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + f".{os.getpid()}.{time.monotonic_ns()}.tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def _persist_candidate_updates(updates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Merge per-candidate stage changes under a process lock to avoid lost updates."""
    path = DATASET / "candidates.json"
    lock = ROOT / ".cache" / "dataset-campaign.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with FileLock(str(lock)):
        current = _read_json(path, [])
        index = {row.get("candidate_id"): i for i, row in enumerate(current)}
        for row in updates:
            key = row.get("candidate_id")
            if key in index:
                previous = current[index[key]]
                for field in ("dataset_eligible", "dataset_exclusion_reason"):
                    if field not in row and field in previous:
                        row[field] = previous[field]
                current[index[key]] = row
            else:
                index[key] = len(current)
                current.append(row)
        _write_json(path, current)
        return current


def _read_json(path: Path, default: Any) -> Any:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def _load_config(path: Path = DATASET / "config.yaml") -> dict[str, Any]:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or raw.get("dataset_id") != "browser_games_v1":
        raise ValueError(f"Invalid dataset configuration: {path}")
    return raw


def _g2p_root(path: Path | None = None, revision: str | None = None) -> Path:
    root = (path or DEFAULT_G2P).expanduser().resolve()
    if not (root / "tools" / "environment_factory" / "scout.py").is_file():
        raise FileNotFoundError(
            f"Game2Player Scout/Builder not found under {root}; pass --g2p-root or set GCA_GAME2PLAYER"
        )
    if revision:
        current = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                                  text=True, capture_output=True, check=True).stdout.strip()
        if current != revision:
            raise RuntimeError(f"Game2Player revision mismatch: expected {revision}, got {current}")
    return root


def _run_g2p(root: Path, args: list[str], timeout_s: float, model: str, effort: str) -> subprocess.CompletedProcess[str]:
    """Run upstream modules from their checkout so its `tools` package stays isolated."""
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    profile_dir = ROOT / ".cache" / "dataset-agent-profiles"
    profile = profile_dir / f"agent-{re.sub(r'[^a-z0-9-]', '-', model.lower())}-{effort}.yaml"
    profile_dir.mkdir(parents=True, exist_ok=True)
    profile_tmp = profile.with_suffix(profile.suffix + f".{os.getpid()}.{time.monotonic_ns()}.tmp")
    profile_tmp.write_text(
        f"backend: codex\nexecutable: codex\nmodel: {model}\nreasoning_effort: {effort}\n",
        encoding="utf-8",
    )
    profile_tmp.replace(profile)
    if "--agent" in args:
        args[args.index("--agent") + 1] = str(profile)
    else:
        args.extend(["--agent", str(profile)])
    return subprocess.run(
        [sys.executable, "-m", "tools.environment_factory", *args], cwd=root,
        env=env, text=True, capture_output=True, timeout=timeout_s, check=False,
    )


def _last_json(text: str) -> dict[str, Any]:
    for start in range(len(text) - 1, -1, -1):
        if text[start] != "{":
            continue
        try:
            value, end = json.JSONDecoder().raw_decode(text[start:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict) and not text[start + end:].strip():
            return value
    raise ValueError(f"upstream agent did not return a final JSON object: {text[-1000:]}")


def _id_for(url: str, title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40] or "game"
    digest = hashlib.sha256(url.encode()).hexdigest()[:8]
    number = 80000 + int(digest[:6], 16)
    return f"{number}_{slug}_{digest}"


def discover(args: argparse.Namespace) -> int:
    config = _load_config(args.config)
    g2p = _g2p_root(args.g2p_root, config["sources"].get("game2player_revision"))
    campaign = args.campaign or "browser-games-v1-discovery"
    target = args.target or int(config.get("target_candidates", 300))
    rows = _read_json(DATASET / "candidates.json", [])
    additional_target = max(0, target - len(rows))
    model = args.model or config["ds01"]["scout_model"]
    effort = args.reasoning_effort or config["ds01"]["scout_reasoning_effort"]
    qualified_categories = {r.get("category") for r in _read_json(DATASET / "candidates.json", [])
                            if r.get("status") in {"qualified", "prepared", "validated"}}
    missing_categories = [c for c in CATEGORIES if c not in qualified_categories]
    if args.categories:
        missing_categories = [c for c in args.categories.split(",") if c in CATEGORIES]
    brief = (
        f"Discover up to {additional_target} additional distinct single-player HTML5 browser games "
        "on itch.io, using Open Source and explicit code-license filters as sources. "
        "Prioritize these still-missing categories: " + ", ".join(missing_categories)
        + ". Prefer projects whose linked source repository and asset notices clearly "
        "license code AND game assets (MIT, Apache, GPL, CC0/CC-BY, etc.); identify the "
        "exact repository URL, controls, short objective, engine, author, and separate "
        "asset licenses. Do not infer license from the Open Source tag. Return multiple "
        "candidates per missing category when possible, varied by author and engine. "
        "Exclude multiplayer-only, live-service-dependent, non-browser, duplicate ports, "
        "asset packs, noncommercial-only assets, and projects whose playable build is not reproducible offline."
    )
    started = time.monotonic()
    result = _run_g2p(g2p, ["scout", campaign, "--brief", brief,
                            "--root", str(ROOT), "--turn-timeout-minutes", str(args.timeout_minutes)],
                      timeout_s=args.timeout_minutes * 60 + 120, model=model, effort=effort)
    if result.returncode:
        raise RuntimeError(f"Game2Player Scout failed ({result.returncode}): {result.stderr[-2000:]}")
    report = _last_json(result.stdout)
    existing = {str(row.get("source_url", "")).rstrip("/"): row for row in rows}
    new_rows: list[dict[str, Any]] = []
    for item in report.get("candidates", []):
        url = str(item.get("source_url", "")).strip()
        title = str(item.get("title", "")).strip()
        if not url or not title or urlparse(url).scheme not in {"https", "http"}:
            continue
        key = url.rstrip("/")
        if key not in existing:
            row = {
                "candidate_id": _id_for(url, title), "title": title, "source_url": url,
                "source_kind": "itch" if ".itch.io/" in url else "other",
                "category": None, "genre": None, "engine": "unknown",
                "author": None, "license": None, "source_repository": None,
                "status": "discovered", "rejection_reason": None,
                "discovery_campaign": campaign, "discovered_at": _now(),
                "source_metadata": "Scout discovery result; unverified",
            }
            rows.append(row)
            new_rows.append(row)
            existing[key] = row
    rows = _persist_candidate_updates(new_rows) if new_rows else _read_json(DATASET / "candidates.json", [])
    _write_json(DATASET / "state.json", {
        "dataset_id": config["dataset_id"], "dataset_version": config["dataset_version"],
        "campaign": campaign, "stage": "discover", "updated_at": _now(),
        "elapsed_s": round(time.monotonic() - started, 3),
        "scout_turns": None,
        "scout_tokens": _upstream_usage(g2p, ROOT / ".cache" / "environment-factory" / "scout" / campaign),
        "scout_summary": report.get("summary"), "candidate_count": len(rows),
    })
    print(json.dumps({"campaign": campaign, "found_this_turn": len(report.get("candidates", [])),
                      "candidate_count": len(rows), "target": target,
                      "summary": report.get("summary")}, indent=2))
    return 0


def _upstream_usage(g2p: Path, run_dir: Path) -> dict[str, int] | None:
    try:
        script = "from pathlib import Path; from tools.coding_session import agent_usage; import json,sys; print(json.dumps(agent_usage(Path(sys.argv[1]))))"
        proc = subprocess.run([sys.executable, "-c", script, str(run_dir)], cwd=g2p,
                              text=True, capture_output=True, timeout=10, check=False)
        if proc.returncode == 0:
            value = json.loads(proc.stdout.strip().splitlines()[-1])
            return value if isinstance(value, dict) else None
    except (OSError, ValueError, subprocess.SubprocessError, IndexError):
        pass
    return None


def _selected_rows(path: Path, limit: int | None = None) -> list[dict[str, Any]]:
    rows = _read_json(path, [])
    selected = [row for row in rows if row.get("status") == "discovered"]
    if limit:
        selected = selected[:limit]
    return selected


def _apply_qualification(row: dict[str, Any], item: dict[str, Any], summary: str | None) -> None:
    row["qualification"] = item
    row["qualification_summary"] = summary
    decision = item.get("decision")
    rights = str(item.get("rights_note", ""))
    explicit_license = bool(re.search(r"\b(MIT|Apache|GPL|LGPL|AGPL|BSD|MPL|CC0|CC BY|ISC|zlib|Unlicense)\b", rights, re.I))
    reason = str(item.get("decision_reason", ""))
    hard_rights_blocker = bool(re.search(
        r"asset rights (?:are )?(?:not established|unclear|remain unclear)|"
        r"rights for.{0,30}assets.{0,30}(?:are not|not established|unclear|not verified|not clear)|"
        r"license (?:is )?(?:unclear|conflict|inconsistent)|license discrepancy|source-license discrepancy|license sources disagree|"
        r"no explicit license|rights cannot be established|no redistribution permission|"
        r"source code (?:is )?(?:not available|unavailable)", rights + " " + reason, re.I,
    ))
    hard_task_blocker = bool(re.search(
        r"(?:not|cannot|does not) (?:fit|complete|show meaningful progress).*ten minutes|"
        r"no.{0,30}evidence.{0,100}(?:establish|support).{0,100}(?:objective|progress|task|ten.minute)|"
        r"exceed(?:s|ing)? the .*ten.minute|task duration .*uncertain|"
        r"objective .*not established|requires? .*live service", reason, re.I,
    ))
    genre = str(item.get("genre", "")).lower()
    category = _category(genre)
    row.update(genre=genre or None, category=category,
               engine=item.get("engine"), mechanics=item.get("task_ideas", []),
               author=_first_author(item), description="; ".join(item.get("quality_evidence", [])),
               controls="; ".join(item.get("play_evidence", [])), license=rights or None,
               source_repository=(_first_url(rights + " " + " ".join(item.get("quality_evidence", [])))
                                  or row.get("source_repository")))
    listed_controls = bool(item.get("play_evidence"))
    objective_evidence = bool(item.get("task_ideas"))
    source_or_code_license = explicit_license and bool(rights.strip())
    browser_only_uncertainty = bool(re.search(
        r"(?:could not|unable to|not) (?:verify|reach|control|launch|play).*?(?:browser|game|play|live)|"
        r"(?:could not|unable to).{0,40}(?:independently )?(?:play|control|reach|launch|verify)|"
        r"(?:no|not).{0,80}(?:direct )?(?:browser )?(?:gameplay|play|control).{0,60}(?:evidence|verification)|"
        r"(?:not|missing|unavailable|unverified).{0,60}(?:reached and controlled|direct play evidence|gameplay/control evidence)|"
        r"direct.{0,80}(?:gameplay|play|control).{0,50}(?:not obtained|unverified|missing|absent)|"
        r"(?:unverified|not established).{0,80}(?:play|control|gameplay)|"
        r"(?:direct|actual).{0,60}(?:gameplay|play|control).{0,40}(?:not|missing|unverified|unavailable)|"
        r"(?:browser play|hands.on play|live controlled play|controllability).*?(?:not verified|not reached|could not|unable)|"
        r"catalog overlap", reason, re.I,
    ))
    source_access = bool(row.get("source_repository")) or bool(re.search(
        r"source (?:code )?(?:is )?(?:available|public|linked)|public source|repository (?:is )?(?:available|linked)|linked repository|links? (?:to )?(?:the )?(?:public )?source repository|linked public .*?(?:repository|mirror).*?source|public github.*?source",
        rights + " " + " ".join(item.get("quality_evidence", [])), re.I,
    ))
    reviewable_decision = decision in {"recommend", "reserve"} or (
        decision == "reject" and browser_only_uncertainty and not hard_rights_blocker and not hard_task_blocker
    )
    if reviewable_decision and source_or_code_license and source_access and category and listed_controls and objective_evidence and not hard_rights_blocker and not hard_task_blocker:
        row.update(status="qualified", qualification_stage=(
            "provisional" if decision != "recommend" or browser_only_uncertainty else "qualified"
        ), dataset_eligible=True, dataset_exclusion_reason=None, rejection_reason=None)
    elif decision == "reject":
        reason = item.get("decision_reason") or "Scout rejected candidate"
        row.update(status="rejected", dataset_eligible=False,
                   dataset_exclusion_reason=reason, rejection_reason=reason)
    elif not category:
        reason = f"genre not mapped to dataset categories: {genre or 'unspecified'}"
        row.update(status="rejected", dataset_eligible=False,
                   dataset_exclusion_reason=reason, rejection_reason=reason)
    else:
        rejection = f"license evidence insufficient: {reason}"
        row.update(status="rejected", dataset_eligible=False,
                   dataset_exclusion_reason=rejection, rejection_reason=rejection)
    row["qualified_at"] = _now()


def _recover_qualification_reports(rows: list[dict[str, Any]]) -> None:
    by_url = {r["source_url"].rstrip("/"): r for r in rows}
    base = ROOT / ".cache" / "environment-factory" / "scout"
    for path in base.glob("qualify-*/state.json"):
        try:
            state = _read_json(path, {})
            reports = state.get("reports", [])
            for report in reports:
                for item in report.get("candidates", []):
                    row = by_url.get(str(item.get("source_url", "")).rstrip("/"))
                    if row is not None:
                        previous = row.copy()
                        _apply_qualification(row, item, report.get("summary"))
                        qualification_fields = {
                            key: row.get(key) for key in
                            ("qualification_stage", "dataset_eligible", "dataset_exclusion_reason")
                            if key in row
                        }
                        if previous.get("status") in {"prepared", "validated", "validation_failed", "build_failed", "preparation_failed"}:
                            row.update(previous)
                            row.update(qualification_fields)
                            row["qualification"] = item
                            row["qualification_summary"] = report.get("summary")
        except (OSError, ValueError, TypeError):
            continue


def _recover_validation_records(rows: list[dict[str, Any]], outcomes: list[dict[str, Any]]) -> None:
    """Restore later validation status after merging an older candidate snapshot."""
    by_id = {row.get("candidate_id"): row for row in rows}
    grouped: dict[str, list[dict[str, Any]]] = {}
    for outcome in outcomes:
        candidate_id = outcome.get("candidate_id")
        if candidate_id:
            grouped.setdefault(candidate_id, []).append(outcome)
    for candidate_id, runs in grouped.items():
        row = by_id.get(candidate_id)
        if row is None or not runs or not all(run.get("status") == "validated" for run in runs):
            continue
        row["status"] = "validated"
        row["validation_runs"] = runs
        row["validation"] = max(runs, key=lambda run: str(run.get("validated_at", "")))
        row["rejection_reason"] = None


def reconcile(args: argparse.Namespace) -> int:
    """Recover candidate rows from a pre-builder snapshot and persistent Scout reports."""
    snapshot_path = args.snapshot or (ROOT / ".cache" / "ds01-candidates-snapshot-20261128.json")
    source_rows = _read_json(snapshot_path, [])
    current_rows = _read_json(DATASET / "candidates.json", [])
    merged: dict[str, dict[str, Any]] = {}
    ordered: list[str] = []
    for row in [*source_rows, *current_rows]:
        key = str(row.get("candidate_id") or _id_for(row.get("source_url", ""), row.get("title", "game")))
        if key not in merged:
            ordered.append(key)
            merged[key] = {}
        merged[key].update(row)
    scout_state = ROOT / ".cache" / "environment-factory" / "scout" / "browser-games-v1-ds01" / "state.json"
    state = _read_json(scout_state, {})
    for report in state.get("reports", []):
        for item in report.get("candidates", []):
            url = str(item.get("source_url", "")).strip()
            title = str(item.get("title", "")).strip()
            if not url or not title:
                continue
            key = _id_for(url, title)
            if key not in merged:
                ordered.append(key)
                merged[key] = {
                    "candidate_id": key, "title": title, "source_url": url,
                    "source_kind": "itch" if ".itch.io/" in url else "other",
                    "category": None, "genre": None, "engine": item.get("engine", "unknown"),
                    "author": None, "license": None, "source_repository": None,
                    "status": "discovered", "rejection_reason": None,
                    "discovery_campaign": "browser-games-v1-ds01",
                    "source_metadata": "Restored from persistent Game2Player Scout report.",
                }
    for row in _read_json(ROOT / ".cache" / "ds01-manual-candidates.json", []):
        key = row.get("candidate_id")
        if not key:
            continue
        if key not in merged:
            ordered.append(key)
            merged[key] = {}
        advanced = merged[key].copy()
        merged[key].update(row)
        if advanced.get("status") in {"qualified", "prepared", "validated", "validation_failed", "build_failed", "preparation_failed"}:
            merged[key].update(advanced)
    rows = [merged[key] for key in ordered]
    _recover_qualification_reports(rows)
    _recover_validation_records(rows, _read_json(DATASET / "validation.json", []))
    with FileLock(str(ROOT / ".cache" / "dataset-campaign.lock")):
        _write_json(DATASET / "candidates.json", rows)
    print(json.dumps({"snapshot": str(snapshot_path), "restored_candidates": len(rows),
                      "qualified": sum(r.get("status") in {"qualified", "prepared", "validated"} for r in rows),
                      "scout_reports": len(state.get("reports", []))}, indent=2))
    return 0


def qualify(args: argparse.Namespace) -> int:
    config = _load_config(args.config)
    g2p = _g2p_root(args.g2p_root, config["sources"].get("game2player_revision"))
    model = args.model or config["ds01"]["scout_model"]
    effort = args.reasoning_effort or config["ds01"]["scout_reasoning_effort"]
    rows = _read_json(DATASET / "candidates.json", [])
    eligible_statuses = {"discovered", "qualification_failed"} | ({"rejected"} if args.retry else set())
    eligible_ids = {r["candidate_id"] for r in rows if r.get("status") in eligible_statuses
                    and (not args.game or r["candidate_id"] == args.game)}
    _recover_qualification_reports(rows)
    pending = [r for r in rows if r["candidate_id"] in eligible_ids]
    if args.limit:
        pending = pending[:args.limit]
    started_all = time.monotonic()
    batch_size = max(1, args.batch_size)
    for offset in range(0, len(pending), batch_size):
        batch = pending[offset:offset + batch_size]
        batch_started = time.monotonic()
        group_id = hashlib.sha256("\n".join(row["candidate_id"] for row in batch).encode()).hexdigest()[:10]
        brief = (
            "Inspect each exact candidate below for the GCA browser-game dataset. Return "
            "exactly one report for every supplied source URL, preserving URLs exactly. "
            "For each, give evidence for HTML5 browser-compatible single-player play, "
            "controls, objective, mechanics, engine, author, repository and explicit "
            "code/assets license. The Open Source tag alone is not license evidence. "
            "Recommend only if source code and rights are established and meaningful "
            "progress is feasible within ten minutes; otherwise reject and state a concrete "
            "reason. Candidate batch: " + json.dumps([
                {"title": row["title"], "source_url": row["source_url"]} for row in batch
            ], ensure_ascii=False)
        )
        try:
            result = _run_g2p(g2p, ["scout", f"qualify-{group_id}", "--brief", brief,
                                    "--root", str(ROOT),
                                    "--turn-timeout-minutes", str(args.timeout_minutes)],
                              timeout_s=args.timeout_minutes * 60 + 120, model=model, effort=effort)
            if result.returncode:
                raise RuntimeError(f"Game2Player Scout failed: {result.stderr[-1500:]}")
            report = _last_json(result.stdout)
            reported = {c.get("source_url", "").rstrip("/"): c for c in report.get("candidates", [])}
            for row in batch:
                item = reported.get(row["source_url"].rstrip("/"))
                if item is None:
                    row.update(status="qualification_failed", rejection_reason="Scout qualification omitted candidate")
                    continue
                _apply_qualification(row, item, report.get("summary"))
        except Exception as exc:
            for row in batch:
                row.update(status="qualification_failed", rejection_reason=f"qualification execution failed: {type(exc).__name__}: {exc}", qualified_at=_now())
        per_game_s = round((time.monotonic() - batch_started) / max(1, len(batch)), 3)
        for row in batch:
            row["qualification_seconds"] = per_game_s
        rows = _persist_candidate_updates(batch)
        for row in batch:
            print(f"{row['candidate_id']}: {row['status']} — {row.get('rejection_reason') or row.get('qualification', {}).get('decision_reason', '')}", flush=True)
    _set_state("qualify", elapsed_s=round(time.monotonic() - started_all, 3),
               candidates=len(rows), qualified=sum(r.get("status") == "qualified" for r in rows),
               rejected=sum(r.get("status") == "rejected" for r in rows))
    return 0


def _acquisition_candidates(rows: list[dict[str, Any]], *, retry: bool,
                            game_id: str | None, limit: int | None) -> list[dict[str, Any]]:
    selectable_status = {"qualified", "build_failed"} if retry else {"qualified"}
    if retry and game_id:
        # Explicitly named retries may recover a false unsuitable decision when
        # Builder execution itself was blocked by a host sandbox limitation.
        selectable_status.add("rejected")
    selected = [r for r in rows if r.get("status") in selectable_status
                and (not game_id or r["candidate_id"] == game_id)]
    if not game_id:
        covered = {r.get("category") for r in rows if r.get("status") in {"prepared", "validated"}}
        by_category: dict[str, dict[str, Any]] = {}
        for row in selected:
            category = row.get("category", "")
            if category not in covered:
                by_category.setdefault(category, row)
        selected = [by_category[key] for key in CATEGORIES if key in by_category]
    return selected[:limit] if limit else selected


def acquire(args: argparse.Namespace) -> int:
    """Builder acquires source and records the upstream license/provenance in its artifact."""
    config = _load_config(args.config)
    g2p = _g2p_root(args.g2p_root, config["sources"].get("game2player_revision"))
    model = args.model or config["ds01"]["scout_model"]
    effort = args.reasoning_effort or config["ds01"]["scout_reasoning_effort"]
    rows = _read_json(DATASET / "candidates.json", [])
    selected = _acquisition_candidates(rows, retry=args.retry, game_id=args.game, limit=args.limit)
    if not selected:
        raise ValueError("No qualified candidates selected; run qualify first")
    started_all = time.monotonic()

    def build(row: dict[str, Any]) -> tuple[str, dict[str, Any]]:
        started = time.monotonic()
        game_id = row["candidate_id"]
        lock_path = ROOT / ".cache" / "dataset-build-locks" / f"{game_id}.lock"
        lock_path.parent.mkdir(parents=True, exist_ok=True)
        candidate_lock = FileLock(str(lock_path))
        try:
            candidate_lock.acquire(timeout=0)
        except FileLockTimeout:
            row["acquisition_skip_reason"] = "another Builder process already owns this game"
            return game_id, row
        brief = ("Prepare this game for the GCA browser dataset. Preserve original licenses "
                   "and attribution, obtain a locally reproducible offline build, expose an "
                   "evaluator-only game_api.js with start/progress/score/end signals, and "
                   "verify screenshot and keyboard/mouse controls through the standardized "
                   "Game2Player runtime. Keep all internal state out of player observations. "
                   "Use a meaningful measurable objective completable within 600 seconds. "
                   "Do not package/play assets whose rights are not established; omit and document "
                   "them (for example, an unlicensed soundtrack) rather than redistributing them. "
                   f"Candidate category: {row.get('category') or 'unknown'}. "
                   f"Engine evidence: {row.get('engine') or 'unknown'}; inspect the linked source "
                   "repository and identify the engine from its manifests/project files if needed. "
                   f"Source repository: {row.get('source_repository') or 'not established'}. "
                   f"License evidence to preserve/audit: {row.get('license') or 'see source notices'}. "
                   f"Controls: {row.get('controls') or 'inspect game/source'}. "
                   f"Candidate task/mechanics: {json.dumps(row.get('mechanics') or [], ensure_ascii=False)}. "
                   f"Read {g2p / '.agents' / 'skills' / 'builder' / 'SKILL.md'} first and then "
                   "the matching engine skill from the same directory (godot, unity-webgl, "
                   "html5-capture, etc.); use only skill paths that actually exist. "
                   "Keep the project-local source/output under the supplied root.")
        try:
            build_args = ["build", game_id, "--source-url", row["source_url"],
                                   "--title", row["title"], "--brief", brief,
                                   "--root", str(ROOT),
                                   "--run-id", "ds01", "--max-revisions", str(args.max_revisions),
                                   "--turn-timeout-minutes", str(args.timeout_minutes)]
            if args.retry:
                # Retry with the current evidence-rich brief instead of resuming
                # a cached session whose immutable request is now stale.
                build_args.append("--fresh")
            if config["ds01"].get("builder_full_access", False):
                # Builder must run local browser/tool checks; this host cannot
                # create Codex's bwrap loopback namespace in sandboxed mode.
                build_args.append("--full-access")
            result = _run_g2p(g2p, build_args,
                              timeout_s=args.timeout_minutes * 60 * (args.max_revisions + 5) + 180,
                              model=model, effort=effort)
            if result.returncode not in {0, 1}:
                raise RuntimeError(f"Game2Player Builder failed: {result.stderr[-2000:]}")
            state = _last_json(result.stdout)
            passed = state.get("status") == "passed"
            row.update(status="prepared" if passed else "rejected",
                       builder_status=state.get("status"), engine=state.get("engine"),
                       builder_turns=state.get("turns"), builder_revisions=state.get("revisions"),
                       builder_summary=state.get("summary"),
                       preparation_seconds=round(time.monotonic() - started, 3),
                       rejection_reason=(state.get("last_error") or state.get("summary") or "Builder marked unsuitable") if not passed else None,
                       prepared_at=_now())
        except Exception as exc:
            row.update(status="build_failed", rejection_reason=f"Builder error: {type(exc).__name__}: {exc}",
                       preparation_seconds=round(time.monotonic() - started, 3), prepared_at=_now())
        finally:
            candidate_lock.release()
        attempt_history = row.get("preparation_attempts")
        if not isinstance(attempt_history, list):
            attempt_history = []
        attempt_history.append({
            "attempt": len(attempt_history) + 1,
            "retry": bool(args.retry), "status": row.get("status"),
            "builder_status": row.get("builder_status"),
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "reason": row.get("rejection_reason"), "completed_at": _now(),
            "model": model, "reasoning_effort": effort,
            "full_access": bool(config["ds01"].get("builder_full_access", False)),
        })
        row["preparation_attempts"] = attempt_history
        return game_id, row

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = [pool.submit(build, row.copy()) for row in selected]
        for future in as_completed(futures):
            game_id, updated = future.result()
            rows = _persist_candidate_updates([updated])
            print(f"{game_id}: {updated['status']} in {updated.get('preparation_seconds')}s", flush=True)
    _set_state("acquire", elapsed_s=round(time.monotonic() - started_all, 3),
               prepared=sum(r.get("status") == "prepared" for r in rows))
    return 0


def prepare(args: argparse.Namespace) -> int:
    """Builder performs acquisition and preparation atomically; this stage checks artifacts."""
    config = _load_config(args.config)
    g2p = _g2p_root(args.g2p_root, config["sources"].get("game2player_revision"))
    rows = _read_json(DATASET / "candidates.json", [])
    prepared = [r for r in rows if r.get("status") in {"prepared", "validated"}]
    recoverable = [r for r in rows if args.recover_builder_artifacts
                   and (not args.game or r["candidate_id"] == args.game) and (
                       r.get("status") == "build_failed" or _is_progress_signal_gate_recovery(r)
                   )]
    failed = []
    updated = []
    for row in recoverable:
        issues = _builder_artifact_issues(row["candidate_id"], row)
        is_gate_recovery = _is_progress_signal_gate_recovery(row)
        gate_evidence = None
        if not issues and is_gate_recovery:
            gate_evidence = _rerun_builder_artifact_gate(g2p, row["candidate_id"])
            if not gate_evidence.get("passed"):
                issues.extend(gate_evidence.get("errors") or ["Game2Player artifact gate did not pass"])
        if issues:
            row["artifact_recovery_issues"] = issues
            failed.append(row)
            continue
        recovery_reason = (
            "Game2Player marked the artifact unsuitable because the frozen progress signal used a shorthand field name. The task metadata now uses the evaluator's fully qualified score path; the upstream artifact gate was rerun and passed. Standard GCA runtime validation is still required."
            if is_gate_recovery else
            "Game2Player Builder exceeded its subprocess wall-clock budget after writing a structurally complete artifact set; recovery is followed by standard GCA runtime validation."
        )
        row.update(
            status="prepared", builder_status=row.get("builder_status") or "runner_timeout",
            preparation_override={
                "reason": recovery_reason,
                "artifact_checks": "passed",
                "upstream_artifact_gate": gate_evidence,
                "recovered_at": _now(),
            }, rejection_reason=None,
        )
        row.pop("artifact_recovery_issues", None)
        prepared.append(row)
        updated.append(row)
    for row in prepared:
        if not (ROOT / "games" / "benchmark" / row["candidate_id"] / "index.html").is_file():
            row.update(status="preparation_failed", rejection_reason="Builder passed but offline entrypoint index.html is missing")
            failed.append(row)
        else:
            row.pop("artifact_recovery_issues", None)
            row["provenance"] = _source_provenance(
                row["candidate_id"], row.get("source_repository"),
                row.get("source_repository_revision"),
            )
            row["builder_model_usage"] = _upstream_usage(
                DEFAULT_G2P,
                ROOT / ".cache" / "environment-factory" / "builder" / row["candidate_id"] / "ds01",
            )
            row["acquired_at"] = row.get("prepared_at") or _now()
            updated.append(row)
    if updated:
        rows = _persist_candidate_updates(updated)
    if failed:
        rows = _persist_candidate_updates(failed)
        prepared = [r for r in rows if r.get("status") in {"prepared", "validated"}]
    _set_state("prepare", prepared=len(prepared), artifact_count=sum(
        (ROOT / "games" / "benchmark" / r["candidate_id"] / "index.html").is_file() for r in prepared
    ))
    print(f"Prepared candidates recorded: {len(prepared)}")
    return 0


def _builder_artifact_issues(game_id: str, candidate: dict[str, Any]) -> list[str]:
    """Structural gate for artifacts left by a Builder process that timed out."""
    game_root = ROOT / "games" / "benchmark" / game_id
    game_yaml = ROOT / "catalog" / "games" / f"{game_id}.yaml"
    task_paths = sorted((ROOT / "catalog" / "tasks" / game_id).glob("*.yaml"))
    issues: list[str] = []
    for name in ("index.html", "game_api.js"):
        if not (game_root / name).is_file():
            issues.append(f"missing build artifact: {name}")
    packaged_files = list(game_root.iterdir()) if game_root.is_dir() else []
    license_files = [p for p in packaged_files if p.is_file() and "LICENSE" in p.name.upper()]
    if not license_files:
        issues.append("missing packaged license text")
    attribution_files = [
        p for p in packaged_files
        if p.is_file() and any(token in p.name.upper() for token in ("CREDIT", "NOTICE", "ATTRIBUTION", "ASSET_LICENSE"))
    ]
    if not attribution_files:
        issues.append("missing packaged attribution or asset-license record")
    if not game_yaml.is_file():
        issues.append("missing catalog game definition")
    if not task_paths:
        issues.append("missing catalog task definitions")
    if not candidate.get("source_repository") or not re.search(
        r"\b(MIT|Apache|GPL|LGPL|AGPL|BSD|MPL|CC0|CC BY|ISC|zlib|Unlicense)\b",
        str(candidate.get("license") or ""), re.I,
    ):
        issues.append("source repository or explicit license evidence is missing")
    if issues:
        return issues
    try:
        game = yaml.safe_load(game_yaml.read_text(encoding="utf-8"))
        if not isinstance(game, dict) or game.get("game_name") != game_id:
            issues.append("catalog game ID does not match candidate")
        for path in task_paths:
            task = yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(task, dict) or task.get("game_id") != game_id or not task.get("evaluator_id"):
                issues.append(f"invalid task/evaluator definition: {path.name}")
                continue
            signal = task.get("progress_signal")
            signal_field = signal.get("field") if isinstance(signal, dict) else None
            evaluator = task.get("evaluator_config")
            score_field = evaluator.get("score_field") if isinstance(evaluator, dict) else None
            aggregate = evaluator.get("aggregate_score_fields") if isinstance(evaluator, dict) else None
            score_sources = ([score_field] if isinstance(score_field, str) else [])
            if isinstance(aggregate, list):
                score_sources.extend(value for value in aggregate if isinstance(value, str))
            if not isinstance(signal_field, str) or signal_field not in score_sources:
                issues.append(f"task progress signal does not match evaluator score source: {path.name}")
    except (OSError, yaml.YAMLError) as exc:
        issues.append(f"catalog YAML could not be read: {type(exc).__name__}: {exc}")
    node = shutil.which("node")
    if node:
        for path in (game_root / "game_api.js", game_root / "index.js"):
            if not path.is_file():
                continue
            checked = subprocess.run([node, "--check", str(path)], text=True,
                                     capture_output=True, check=False)
            if checked.returncode:
                issues.append(f"JavaScript syntax check failed for {path.name}: {checked.stderr[-500:]}")
    return issues


def _is_progress_signal_gate_recovery(row: dict[str, Any]) -> bool:
    """Only recover the known upstream rejection caused by shorthand progress fields."""
    if row.get("status") != "rejected" or row.get("builder_status") != "unsuitable":
        return False
    state_path = (
        ROOT / ".cache" / "environment-factory" / "builder" /
        row["candidate_id"] / "ds01" / "state.json"
    )
    try:
        state = _read_json(state_path, {})
    except (OSError, json.JSONDecodeError):
        return False
    blocker = str(state.get("last_blocker") or "")
    return (state.get("status") == "unsuitable" and
            "evaluator does not use its frozen progress signal" in blocker)


def _rerun_builder_artifact_gate(g2p: Path, game_id: str) -> dict[str, Any]:
    """Rerun upstream's deterministic browser artifact gate against current task contracts."""
    state_path = ROOT / ".cache" / "environment-factory" / "builder" / game_id / "ds01" / "state.json"
    state = _read_json(state_path, {})
    plan = state.get("task_plan") or []
    task_dir = ROOT / "catalog" / "tasks" / game_id
    tasks = {}
    for path in task_dir.glob("*.yaml"):
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(value, dict):
            tasks[value.get("task_id")] = value
    for planned in plan:
        task = tasks.get(planned.get("task_id"))
        task_signal = task.get("progress_signal") if isinstance(task, dict) else None
        if isinstance(task_signal, dict):
            planned.setdefault("progress_signal", {})["field"] = task_signal.get("field")
    script = (
        "import json,sys; from pathlib import Path; "
        "from tools.environment_factory.artifact_gate import validate_artifact; "
        "d=json.load(sys.stdin); r=validate_artifact(Path(d['root']),d['game_id'],d['plan']); "
        "print(json.dumps({'passed':r.passed,'errors':r.errors,'evidence':r.evidence})); "
        "raise SystemExit(0 if r.passed else 1)"
    )
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    try:
        proc = subprocess.run(
            [sys.executable, "-c", script], cwd=g2p, env=env,
            input=json.dumps({"root": str(ROOT), "game_id": game_id, "plan": plan}),
            text=True, capture_output=True, timeout=900, check=False,
        )
        result = _last_json(proc.stdout)
        if proc.returncode and result.get("passed"):
            result["passed"] = False
            result["errors"].append(proc.stderr[-1000:] or "artifact gate exited non-zero")
        return result
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"passed": False, "errors": [f"could not rerun upstream artifact gate: {exc}"]}


def _source_provenance(game_id: str, repository: str | None = None,
                       repository_revision: str | None = None) -> dict[str, Any]:
    """Record a pinned VCS revision when available, otherwise a source snapshot hash."""
    run_dir = ROOT / ".cache" / "environment-factory" / "builder" / game_id / "ds01"
    source = _source_checkout_path(run_dir)
    revision = None
    if (source / ".git").exists():
        proc = subprocess.run(["git", "-C", str(source), "rev-parse", "HEAD"],
                              text=True, capture_output=True, check=False)
        if proc.returncode == 0:
            revision = proc.stdout.strip()
    remote_revision = repository_revision or revision
    if remote_revision is None and repository:
        try:
            proc = subprocess.run(["git", "ls-remote", repository, "HEAD"],
                                  text=True, capture_output=True, check=False, timeout=15)
            if proc.returncode == 0 and proc.stdout.strip():
                remote_revision = proc.stdout.strip().split()[0]
        except (OSError, subprocess.TimeoutExpired):
            pass
    digest = hashlib.sha256()
    file_count = 0
    if source.is_dir():
        excluded = {".git", ".zig-cache", "zig-cache", "zig-out", "node_modules",
                    ".godot", ".autoconverted"}
        for path in sorted(p for p in source.rglob("*") if p.is_file()
                           and not excluded.intersection(p.relative_to(source).parts)):
            relative = path.relative_to(source).as_posix()
            digest.update(relative.encode("utf-8"))
            digest.update(b"\0")
            with path.open("rb") as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(chunk)
            file_count += 1
    build = ROOT / "games" / "benchmark" / game_id
    notices = sorted(p.name for p in build.iterdir() if p.is_file()
                     and re.search(r"license|licence|credit|notice|copying", p.name, re.I)) if build.is_dir() else []
    source_label = str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else str(source)
    return {"source_checkout": source_label, "source_revision": revision,
            "repository_url": repository, "repository_head_at_acquisition": remote_revision,
            "source_snapshot_sha256": digest.hexdigest() if file_count else None,
            "source_file_count": file_count,
            "license_and_attribution_files": notices}


def _source_checkout_path(run_dir: Path) -> Path:
    """Find Builder source checkouts across its common archive and git layouts."""
    candidates = [run_dir / "source", run_dir / "src", run_dir / "recovered", run_dir / "buildsrc"]
    for candidate in candidates:
        if (candidate / ".git").exists():
            return candidate
        if candidate.is_dir():
            nested = sorted(path for path in candidate.iterdir()
                            if path.is_dir() and (path / ".git").exists())
            if nested:
                return nested[0]
    for candidate in candidates:
        if candidate.is_dir() and any(candidate.iterdir()):
            return candidate
    return candidates[0]


async def _validate_one(row: dict[str, Any], duration_s: float, seed: int) -> dict[str, Any]:
    """Exercise GCA's launcher/browser/action/evaluator path with a visual-only interface."""
    from catalog.games import load_game
    from catalog.tasks import load_task
    from env import BrowserConfig, BrowserGameManager, GameLauncher, build_task_evaluator
    from env.action_executor import ActionExecutor
    from env.game_launcher import append_url_suffix
    from env.game_state_tracker import build_game_state_tracker
    from tools.unity_webgl.profile import load_profile_for_game

    game_id = row["candidate_id"]
    game = load_game(game_id)
    task_files = sorted((ROOT / "catalog" / "tasks" / game_id).glob("*.yaml"))
    if not task_files:
        raise FileNotFoundError("Builder did not register any measurable tasks")
    task = load_task(game_id, task_files[0].stem)
    unity_profile = load_profile_for_game(game_id)
    launcher = GameLauncher(game_id)
    started = time.monotonic()
    base_url = launcher.start()
    try:
        record_dir = DATASET / "recordings" / game_id / f"seed_{seed}"
        screenshot_dir = record_dir / "screenshots"
        video_dir = record_dir / "video"
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        video_dir.mkdir(parents=True, exist_ok=True)
        scratch_root = ROOT / ".cache" / "dataset-screenshots"
        scratch_root.mkdir(parents=True, exist_ok=True)
        scratch_screenshot_dir = scratch_root / f"{game_id}_{seed}_{time.monotonic_ns()}"
        async with BrowserGameManager(BrowserConfig(
            game_url=append_url_suffix(base_url, task.game_url_suffix), width=game.width,
            height=game.height, headless=True, random_seed=seed,
            block_external_network=True, screenshot_dir=scratch_screenshot_dir,
            record_video_dir=video_dir, record_video_size=(game.width, game.height),
            unity_profile=unity_profile,
            gpu_webgl=bool(unity_profile and sys.platform.startswith("linux")),
        )) as browser:
            page = browser.page
            ready = await browser.wait_until_actionable(
                "DS-01 startup", timeout_s=float(game.readiness_timeout_s or 60.0)
            )
            if not ready:
                raise AssertionError("game did not become actionable before the startup timeout")
            gameplay_started = time.monotonic()
            await page.wait_for_timeout(1000)
            observation_started = time.perf_counter()
            captured0 = await browser.capture_screenshot("ds01-before.png")
            observation_latency = time.perf_counter() - observation_started
            shot0 = screenshot_dir / "ds01-before.png"
            shutil.copy2(captured0, shot0)
            tracker = build_game_state_tracker()
            initial_state = await tracker.capture(page)
            no_action_elapsed = time.monotonic() - gameplay_started
            remaining_no_action_s = max(0.0, float(duration_s) - no_action_elapsed)
            if remaining_no_action_s > 0:
                await page.wait_for_timeout(int(remaining_no_action_s * 1000))
            captured1 = await browser.capture_screenshot("ds01-after.png")
            shot1 = screenshot_dir / "ds01-after.png"
            shutil.copy2(captured1, shot1)
            state = await tracker.capture(page)
            if not isinstance(state, dict):
                raise AssertionError("evaluator state is unavailable")
            controls = game.player.controls
            executor = ActionExecutor(page, controls)
            action = _probe_action(game, page)
            action_report = executor.inspect_action(action)
            if not action_report.get("is_valid"):
                raise AssertionError(f"probe action invalid: {action_report}")
            action_started = time.perf_counter()
            await executor.execute_actions([action])
            action_latency = time.perf_counter() - action_started
            evaluator = build_task_evaluator(task.evaluator_id, task.evaluator_config,
                                             task.task_start_score_field, task.task_target_score_field,
                                             max_steps=100)
            result = await evaluator(state, 0, {})
            if not result.metrics or result.metrics.get("evaluation_runtime_issues"):
                raise AssertionError(f"score/evaluator check failed: {result.metrics}")
            if shot0.stat().st_size < 500 or shot1.stat().st_size < 500:
                raise AssertionError("rendered screenshots are empty")
            trace = {
                "candidate_id": game_id, "seed": seed, "game_id": game_id,
                "task_id": task.task_id, "observation": {
                    "screenshot_before": str(shot0.relative_to(ROOT)),
                    "screenshot_after": str(shot1.relative_to(ROOT)),
                    "captured_at": _now(),
                },
                "evaluator_only": {"start_state": initial_state, "end_state": state,
                                   "score": _evaluator_result_score(result), "metrics": result.metrics},
                "action": {"input": action, "latency_s": action_latency,
                           "executed_at_elapsed_s": round(time.monotonic() - started, 3)},
                "episode": {"duration_s": duration_s, "offline": True, "headless": True},
            }
            _write_json(record_dir / "trace.json", trace)
            # Exercise the standardized episode reset hook. Reloading the page
            # bypasses BrowserGameManager's gameAPI.init lifecycle and leaves
            # adapters that require explicit initialization in a false
            # "loading" state; reset_game invokes the same public reset
            # contract used by the runtime and waits for actionability.
            reset_ready = await browser.reset_game(wait_actionable=True)
            reset_state = await tracker.capture(page)
            if not reset_ready or not isinstance(reset_state, dict) or reset_state.get("is_actionable") is not True:
                raise AssertionError("episode reset did not restore an actionable evaluator state")
            score_field = task.evaluator_config.get("score_field")
            initial_score = _score_from_state(initial_state, task, score_field)
            reset_score = _score_from_state(reset_state, task, score_field)
            if initial_score is not None and reset_score is not None and reset_score != initial_score:
                raise AssertionError(f"reset score mismatch: initial={initial_score}, reset={reset_score}")
            return {
                "candidate_id": game_id, "status": "validated", "task_id": task.task_id,
                "evaluator": task.evaluator_id, "score": _evaluator_result_score(result),
                "task_target_progress": result.metrics.get("progress_current"),
                "no_action_score": _score_from_state(initial_state, task, task.task_start_score_field),
                "no_action_end_score": _score_from_state(state, task, task.evaluator_config.get("score_field")),
                "reference_policy_score": None,
                "normalized_score": _baseline_normalized_score(
                    _score_from_state(state, task, task.evaluator_config.get("score_field")),
                    _score_from_state(state, task, task.evaluator_config.get("score_field")),
                    None,
                ),
                "screenshots": [str(shot0.relative_to(ROOT)), str(shot1.relative_to(ROOT))],
                "trace": str((record_dir / "trace.json").relative_to(ROOT)),
                "probe_action": action, "action_latency_s": action_latency,
                "observation_latency_s": observation_latency,
                "seed": seed,
                "no_action_duration_s": round(no_action_elapsed + remaining_no_action_s, 3),
                "reset_state": reset_state,
                "reset_verified": True,
                "validation_wall_s": round(time.monotonic() - started, 3),
                "offline_network_blocking": True, "headless": True,
                "validated_at": _now(),
            }
    finally:
        launcher.stop()


def _probe_action(game: Any, page: Any) -> dict[str, Any]:
    controls = game.player.controls
    if controls.allow_clicks:
        return {"action": "click", "x": int(game.width * 0.5), "y": int(game.height * 0.8)}
    keys = sorted(controls.allowed_keys, key=lambda value: str(value).lower())
    preferred = next((key for wanted in ("space", "z", "x", "enter") for key in keys
                      if str(key).lower() == wanted), None)
    return {"action": "press_key", "key": preferred or (keys[0] if keys else "Space"), "duration": 0.1}


def _score_from_state(state: Any, task: Any, field: Any = None) -> float | None:
    if not isinstance(state, dict):
        return None
    field = task.task_start_score_field if field is None else field
    if isinstance(field, (int, float)) and not isinstance(field, bool):
        return float(field)
    value: Any = state
    for part in str(field or "").split("."):
        if not part:
            continue
        value = value.get(part) if isinstance(value, dict) else None
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _baseline_normalized_score(score: float | None, no_action: float | None, reference: float | None) -> float | None:
    """Normalize between no-action and reference scores; omit until both exist."""
    if score is None or no_action is None or reference is None or reference <= no_action:
        return None
    return max(0.0, min(1.0, (score - no_action) / (reference - no_action)))


def _apply_reference_outcomes(validation_rows: list[dict[str, Any]],
                              reference_rows: list[dict[str, Any]],
                              reference_scores: dict[str, float] | None = None) -> None:
    """Attach evaluator-isolated reference results to their matching validation run."""
    index = {(row.get("candidate_id"), row.get("seed")): row for row in validation_rows}
    for reference in reference_rows:
        row = index.get((reference.get("candidate_id"), reference.get("seed")))
        if row is None:
            continue
        score = reference.get("score")
        baseline = (reference_scores or {}).get(reference.get("candidate_id"), score)
        row["reference_policy_score"] = baseline
        row["reference_policy_progress"] = reference.get("normalized_score")
        row["normalized_score"] = _baseline_normalized_score(
            score, row.get("no_action_end_score"), baseline
        )


def _evaluator_result_score(result: Any) -> float | None:
    metrics = getattr(result, "metrics", None)
    if not isinstance(metrics, dict):
        return None
    for key in ("score_current", "score", "score_best"):
        value = metrics.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def _category(genre: str) -> str | None:
    value = genre.lower().replace("&", "and")
    if re.search(r"\bsport(?:s)?\b", value):
        return "sports_other"
    aliases = {
        "platformer": ("platform", "metroidvania"),
        "shooter": ("shooter", "shoot 'em up", "shoot-em-up", "fps", "bullet hell"),
        "arcade": ("arcade", "action", "rhythm", "survival"),
        "puzzle": ("puzzle", "logic", "match-3"),
        "racing": ("racing", "driving", "racer"),
        "strategy": ("strategy", "tower defense", "tactics", "management"),
        "adventure": ("adventure", "exploration", "stealth", "visual novel"),
        "simulation": ("simulation", "simulator", "sandbox", "idle"),
        "rpg": ("rpg", "role-playing", "role playing", "roguelike"),
        "sports_other": ("sports", "sport", "other", "educational", "card", "board"),
    }
    # Simulation is checked before strategy because games such as operating-system
    # or sports management sims often contain the word "management" in their title.
    order = ("simulation", "platformer", "shooter", "rpg", "arcade", "puzzle", "racing",
             "strategy", "adventure", "sports_other")
    return next((category for category in order if any(term in value for term in aliases[category])), None)


def _first_author(item: dict[str, Any]) -> str | None:
    values = item.get("quality_evidence", []) + item.get("play_evidence", [])
    for value in values:
        match = re.search(r"(?:author|by|creator)[: ]+([^,.;]+)", str(value), re.I)
        if match:
            return match.group(1).strip()
    return None


def _first_url(value: str) -> str | None:
    match = re.search(r"https?://(?:www\.)?(?:github\.com|gitlab\.com)/[^\s,;)]+", value, re.I)
    return match.group(0).rstrip(".,`;)]") if match else None


def _validation_candidates(rows: list[dict[str, Any]], *, retry: bool, game_id: str | None,
                           include_validated: bool = False,
                           game_ids: set[str] | None = None) -> list[dict[str, Any]]:
    return [r for r in rows if (
        r.get("status") == "prepared"
        or (retry and r.get("status") == "validation_failed")
        or (include_validated and r.get("status") == "validated")
    ) and (not game_id or r["candidate_id"] == game_id)
        and (not game_ids or r["candidate_id"] in game_ids)]


def validate(args: argparse.Namespace) -> int:
    rows = _read_json(DATASET / "candidates.json", [])
    requested_game_ids = {value.strip() for value in (args.games or "").split(",") if value.strip()}
    if args.game and requested_game_ids:
        raise ValueError("Use either --game or --games, not both")
    selected = _validation_candidates(rows, retry=args.retry, game_id=args.game,
                                      include_validated=args.include_validated,
                                      game_ids=requested_game_ids or None)
    missing_ids = requested_game_ids - {row["candidate_id"] for row in selected}
    if missing_ids:
        raise ValueError(f"Requested games are not eligible for validation: {', '.join(sorted(missing_ids))}")
    outcomes = _read_json(DATASET / "validation.json", [])
    known = {(item.get("candidate_id"), item.get("seed")) for item in outcomes}
    targets: list[tuple[dict[str, Any], int, int]] = []
    for row in selected:
        for run_index in range(max(1, args.runs)):
            run_seed = args.seed + run_index
            if (row["candidate_id"], run_seed) not in known or args.retry or args.include_validated:
                targets.append((row.copy(), run_index, run_seed))

    def run_target(target: tuple[dict[str, Any], int, int]) -> tuple[dict[str, Any], int, int, dict[str, Any]]:
        row, run_index, run_seed = target
        try:
            result = asyncio.run(_validate_one(row, args.no_action_s, run_seed))
        except Exception as exc:
            result = {"candidate_id": row["candidate_id"], "seed": run_seed,
                      "status": "failed", "error": f"{type(exc).__name__}: {exc}",
                      "validated_at": _now()}
        result["run_index"] = run_index
        return row, run_index, run_seed, result

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = [pool.submit(run_target, target) for target in targets]
        for future in as_completed(futures):
            row, _run_index, run_seed, result = future.result()
            game_id = row["candidate_id"]
            outcomes = [x for x in outcomes if (x.get("candidate_id"), x.get("seed")) != (game_id, run_seed)]
            outcomes.append(result)
            run_results = [x for x in outcomes if x.get("candidate_id") == game_id]
            row["validation_runs"] = run_results
            row["validation"] = result
            row["status"] = "validated" if all(x.get("status") == "validated" for x in run_results) else "validation_failed"
            if row["status"] == "validation_failed":
                row["rejection_reason"] = result.get("error") or "at least one validation run failed"
            rows = _persist_candidate_updates([row])
            _write_json(DATASET / "validation.json", outcomes)
            print(json.dumps(result, indent=2), flush=True)
    _set_state("validate", validated=sum(r.get("status") == "validated" for r in rows),
               validation_failed=sum(r.get("status") == "validation_failed" for r in rows))
    return 0


def _reference_candidates(rows: list[dict[str, Any]], *, game: str | None,
                          games: str | None, limit: int | None) -> list[dict[str, Any]]:
    requested_game_ids = {value.strip() for value in (games or "").split(",") if value.strip()}
    if game and requested_game_ids:
        raise ValueError("Use either --game or --games, not both")
    eligible = [r for r in rows if r.get("status") in {"prepared", "validated"}
                and r.get("dataset_eligible", True) is not False
                and (not game or r["candidate_id"] == game)
                and (not requested_game_ids or r["candidate_id"] in requested_game_ids)]
    missing_ids = requested_game_ids - {row["candidate_id"] for row in eligible}
    if missing_ids:
        raise ValueError(f"Requested games are not prepared/validated: {', '.join(sorted(missing_ids))}")
    return eligible[:limit] if limit else eligible


def reference(args: argparse.Namespace) -> int:
    """Run the unchanged V0 visual Codex/GPT policy as the dataset reference player."""
    config = _load_config(args.config)
    rows = _read_json(DATASET / "candidates.json", [])
    eligible = _reference_candidates(rows, game=args.game, games=getattr(args, "games", None),
                                     limit=args.limit)
    if not eligible:
        raise ValueError("No prepared games selected for reference evaluation")
    game_ids = [r["candidate_id"] for r in eligible]
    model = args.model or config["ds01"]["reference_model"]
    effort = args.reasoning_effort or config["ds01"]["reference_reasoning_effort"]
    episode_duration_s = args.duration_s or float(config["ds01"]["episode_duration_s"])
    full_duration = episode_duration_s >= float(config["ds01"]["episode_duration_s"])
    run_id = args.run_id or f"reference-{_slug(model)}-{effort}-s{args.seed}-{int(time.time())}"
    output = DATASET / "reference_runs" / run_id
    command = [
        sys.executable, "-m", "gca.benchmark", "--suite", "browser-dataset",
        "--games", ",".join(game_ids), "--model", model,
        "--reasoning-effort", effort, "--seed", str(args.seed),
        "--runs", str(args.runs), "--wall-clock-s", str(args.wall_clock_s),
        "--action-interval-s", str(config["ds01"]["action_interval_ms"] / 1000),
        "--workers", str(args.jobs), "--run-id", run_id, "--output", str(output),
    ]
    if args.duration_s is not None:
        command.extend(["--duration-s", str(args.duration_s)])
    started = time.monotonic()
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True,
                            timeout=args.wall_clock_s * math.ceil(len(game_ids) * max(1, args.runs) / max(1, args.jobs)) + 300,
                            check=False)
    if result.returncode:
        raise RuntimeError(f"Reference benchmark failed ({result.returncode}): {result.stderr[-3000:]}\n{result.stdout[-2000:]}")
    result_path = output / "results.json"
    benchmark = _read_json(result_path, {})
    usage_rows: list[dict[str, Any]] = []
    scores_by_game: dict[str, list[float]] = {}
    progresses_by_game: dict[str, list[float]] = {}
    for episode in benchmark.get("tasks", []):
        row = next((item for item in eligible if item["candidate_id"] == episode.get("game_id")), None)
        if row is None:
            continue
        candidate_id = row["candidate_id"]
        if isinstance(episode.get("score"), (int, float)):
            scores_by_game.setdefault(candidate_id, []).append(float(episode["score"]))
        if isinstance(episode.get("normalized_score"), (int, float)):
            progresses_by_game.setdefault(candidate_id, []).append(float(episode["normalized_score"]))
        row["last_reference_run"] = str(result_path.relative_to(ROOT))
        row["last_reference_model"] = {"model": model, "reasoning_effort": effort,
                                       "seed_start": args.seed, "runs": args.runs,
                                       "duration_s": episode_duration_s,
                                       "full_duration": full_duration,
                                       "task_id": episode.get("task_id")}
        usage_rows.append({"candidate_id": row["candidate_id"], **episode})
    reference_scores = {
        game_id: sum(scores) / len(scores) for game_id, scores in scores_by_game.items() if scores
    }
    for row in eligible:
        game_id = row["candidate_id"]
        if game_id not in reference_scores:
            continue
        reference_score = reference_scores[game_id]
        progress = progresses_by_game.get(game_id, [])
        progress_mean = sum(progress) / len(progress) if progress else None
        if full_duration:
            row["reference_policy_score"] = reference_score
            row["reference_policy_progress"] = progress_mean
            row["reference_policy_run"] = str(result_path.relative_to(ROOT))
            row["reference_policy_model"] = row["last_reference_model"]
            if isinstance(row.get("validation"), dict):
                no_action = row["validation"].get("no_action_end_score")
                row["validation"]["reference_policy_score"] = reference_score
                row["validation"]["normalized_score"] = _baseline_normalized_score(
                    reference_score, no_action, reference_score
                )
        else:
            row["reference_policy_smoke_score"] = reference_score
            row["reference_policy_smoke_progress"] = progress_mean
            row["reference_policy_smoke_run"] = str(result_path.relative_to(ROOT))
            if not row.get("reference_policy_model", {}).get("full_duration"):
                row.pop("reference_policy_score", None)
                row.pop("reference_policy_progress", None)
                row.pop("reference_policy_run", None)
                row.pop("reference_policy_model", None)
                if isinstance(row.get("validation"), dict):
                    row["validation"].pop("reference_policy_score", None)
                    row["validation"]["normalized_score"] = None
    if usage_rows:
        _persist_candidate_updates(eligible)
        if full_duration:
            validation_rows = _read_json(DATASET / "validation.json", [])
            _apply_reference_outcomes(validation_rows, usage_rows, reference_scores)
            _write_json(DATASET / "validation.json", validation_rows)
        else:
            full_baselines = {row["candidate_id"] for row in eligible
                              if row.get("reference_policy_model", {}).get("full_duration")}
            validation_rows = _read_json(DATASET / "validation.json", [])
            for validation in validation_rows:
                if validation.get("candidate_id") in {r["candidate_id"] for r in eligible} - full_baselines:
                    validation.pop("reference_policy_score", None)
                    validation.pop("reference_policy_progress", None)
                    validation["normalized_score"] = None
            _write_json(DATASET / "validation.json", validation_rows)
    history = _read_json(DATASET / "reference_policy_runs.json", [])
    history.append({"run_id": run_id, "suite": "browser-dataset", "model": model,
                    "reasoning_effort": effort, "seed": args.seed,
                    "duration_s": episode_duration_s, "full_duration": full_duration,
                    "recorded_results": str(result_path.relative_to(ROOT)),
                    "results": usage_rows, "elapsed_s": round(time.monotonic() - started, 3),
                    "completed_at": _now()})
    _write_json(DATASET / "reference_policy_runs.json", history)
    print(json.dumps({"run_id": run_id, "output": str(output.relative_to(ROOT)),
                      "games": len(usage_rows), "aggregate": benchmark.get("aggregate"),
                      "elapsed_s": round(time.monotonic() - started, 3)}, indent=2))
    return 0


def register(args: argparse.Namespace) -> int:
    config = _load_config(args.config)
    rows = _read_json(DATASET / "candidates.json", [])
    valid = _eligible_validated(rows)
    run_rows = _read_json(DATASET / "validation.json", [])
    successful_runs = [r for r in run_rows if r.get("status") == "validated"]
    seed = int(config["ds01"]["split_seed"])
    split_assignments = _assign_splits(valid, seed, config.get("genres", {}))
    for row in valid:
        group = _group_key(row)
        row["group_key"] = group
        row["split"] = split_assignments[group]
        row["dataset_version"] = config["dataset_version"]
        row.setdefault("license", row.get("qualification", {}).get("rights_note"))
    manifest = {
        "dataset_id": config["dataset_id"], "version": config["dataset_version"],
        "milestone": config["milestone"], "split_seed": seed,
        "episode_protocol": config["ds01"], "games": valid,
        "updated_at": _now(),
    }
    _write_json(DATASET / "manifest.json", manifest)
    (DATASET / "manifest.yaml").write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False), encoding="utf-8")
    for split in ("development", "validation", "held_out"):
        games = [r for r in valid if r["split"] == split]
        _write_json(DATASET / f"{split}.json", games)
        (DATASET / f"{split}.yaml").write_text(yaml.safe_dump(games, allow_unicode=True, sort_keys=False), encoding="utf-8")
    (DATASET / "candidates.yaml").write_text(yaml.safe_dump(rows, allow_unicode=True, sort_keys=False), encoding="utf-8")
    report(args)
    return 0


def _summarize_reference_episodes(episodes: list[dict[str, Any]]) -> dict[str, Any]:
    scores = [float(row["score"]) for row in episodes
              if isinstance(row.get("score"), (int, float))]
    progress = [float(row["normalized_score"]) for row in episodes
                if isinstance(row.get("normalized_score"), (int, float))]
    model_metrics: dict[str, Any] = {"calls": 0, "tokens": {}}
    for key in ("observation_latency_s", "inference_latency_s", "action_latency_s",
                "observation_to_action_latency_s"):
        count = 0
        total = 0.0
        for row in episodes:
            stat = (row.get("model_metrics") or {}).get(key) or {}
            if stat.get("total") is not None:
                count += int(stat.get("count") or 0)
                total += float(stat["total"])
        model_metrics[key] = {"count": count,
                              "mean": round(total / count, 6) if count else None,
                              "total": round(total, 6) if count else None}
    outcomes = Counter(row.get("outcome", "unknown") for row in episodes)
    for row in episodes:
        metrics = row.get("model_metrics") or {}
        model_metrics["calls"] += int(metrics.get("calls") or 0)
        for token, count in (metrics.get("tokens") or {}).items():
            if isinstance(count, (int, float)):
                model_metrics["tokens"][token] = model_metrics["tokens"].get(token, 0) + int(count)
    return {
        "seeds": [row.get("seed") for row in episodes], "runs": len(episodes),
        "score": sum(scores) / len(scores) if scores else None,
        "task_progress_percent": sum(progress) / len(progress) if progress else None,
        "outcomes": dict(outcomes), "model_metrics": model_metrics,
    }


def _eligible_validated(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return validated records that passed source/task qualification."""
    return [row for row in rows if row.get("status") == "validated"
            and row.get("dataset_eligible", True) is not False]


def report(args: argparse.Namespace) -> int:
    rows = _read_json(DATASET / "candidates.json", [])
    # The ledger stores each candidate's validation history, while validation.json
    # may be a legacy flat run list (or a synchronized candidate snapshot).
    run_rows = [run for candidate in rows for run in candidate.get("validation_runs", [])]
    if not run_rows:
        run_rows = _read_json(DATASET / "validation.json", [])
    successful_runs = [run for run in run_rows if run.get("status") == "validated"]
    all_validated = [r for r in rows if r.get("status") == "validated"]
    valid = _eligible_validated(rows)
    rejected = [r for r in rows if r.get("status") in {"rejected", "qualification_failed", "build_failed", "preparation_failed", "validation_failed"}]
    by_genre = Counter(r.get("category") or r.get("genre") or "unclassified" for r in valid)
    by_engine = Counter(r.get("engine") or "unknown" for r in valid)
    total_bytes = sum(p.stat().st_size for r in valid for p in (ROOT / "games" / "benchmark" / r["candidate_id"]).rglob("*") if p.is_file())
    recording_root = DATASET / "recordings"
    recording_bytes = sum(p.stat().st_size for p in recording_root.rglob("*") if p.is_file()) if recording_root.exists() else 0
    reference_history = _read_json(DATASET / "reference_policy_runs.json", [])
    latest_episodes = reference_history[-1].get("results", []) if reference_history else []
    latest_reference: dict[str, list[dict[str, Any]]] = {}
    for episode in latest_episodes:
        candidate_id = episode.get("candidate_id")
        if candidate_id:
            latest_reference.setdefault(candidate_id, []).append(episode)
    reference_latency: dict[str, dict[str, Any]] = {}
    reference_token_totals: dict[str, int] = {}
    for key in ("observation_latency_s", "inference_latency_s", "action_latency_s",
                "observation_to_action_latency_s"):
        count = 0
        total = 0.0
        for episode in latest_episodes:
            stat = (episode.get("model_metrics") or {}).get(key) or {}
            if stat.get("total") is not None:
                count += int(stat.get("count") or 0)
                total += float(stat["total"])
        reference_latency[key] = {"count": count,
                                  "mean": round(total / count, 6) if count else None,
                                  "total": round(total, 6) if count else None}
    for episode in latest_episodes:
        metrics = episode.get("model_metrics") or {}
        for key, value in (metrics.get("tokens") or {}).items():
            if isinstance(value, (int, float)):
                reference_token_totals[key] = reference_token_totals.get(key, 0) + int(value)
    report_obj = {
        "dataset_id": "browser_games_v1", "milestone": "DS-01", "candidate_count": len(rows),
        "discovered": len(rows),
        "pending_qualification": sum(r.get("status") == "discovered" for r in rows),
        "qualified": sum(r.get("status") in {"qualified", "prepared", "validated"}
                          and r.get("dataset_eligible", True) is not False for r in rows),
        "acquired": sum(r.get("status") in {"prepared", "validated"}
                         and r.get("dataset_eligible", True) is not False for r in rows),
        "prepared": sum(r.get("status") in {"prepared", "validated"}
                         and r.get("dataset_eligible", True) is not False for r in rows),
        "validated": len(valid), "validated_total": len(all_validated),
        "rejections": [{"candidate_id": r.get("candidate_id"), "title": r.get("title"), "reason": r.get("rejection_reason")} for r in rejected],
        "dataset_exclusions": [{"candidate_id": r.get("candidate_id"), "title": r.get("title"),
                                "reason": r.get("dataset_exclusion_reason")}
                               for r in rows if r.get("dataset_eligible") is False],
        "validation_run_count": len(run_rows), "successful_validation_runs": len(successful_runs),
        "failed_validation_runs": len(run_rows) - len(successful_runs),
        "genre_distribution": dict(by_genre), "engine_distribution": dict(by_engine),
        "mechanics_coverage": sorted({m for r in valid for m in r.get("mechanics", [])}),
        "processing_seconds": {r["candidate_id"]: r.get("preparation_seconds") for r in rows if r.get("preparation_seconds") is not None},
        "processing_seconds_total": {
            r["candidate_id"]: round(sum(float(attempt.get("elapsed_seconds") or 0)
                                         for attempt in r.get("preparation_attempts", [])), 3)
            for r in rows if r.get("preparation_attempts")
        },
        "preparation_attempts": {r["candidate_id"]: r["preparation_attempts"]
                                  for r in rows if r.get("preparation_attempts")},
        "qualification_seconds": {r["candidate_id"]: r.get("qualification_seconds") for r in rows if r.get("qualification_seconds") is not None},
        "validation_seconds": {r["candidate_id"]: r.get("validation", {}).get("validation_wall_s") for r in valid},
        "validation_metrics": {
            "observation_latency_s": _stats([r.get("observation_latency_s") for r in successful_runs]),
            "action_latency_s": _stats([r.get("action_latency_s") for r in successful_runs]),
            "no_action_duration_s": _stats([r.get("no_action_duration_s") for r in successful_runs]),
            "scores": {r["candidate_id"]: [{
                "seed": run.get("seed"),
                "no_action_start": run.get("no_action_score"),
                "no_action_end": run.get("no_action_end_score"),
                "task_target_progress": run.get("task_target_progress"),
                "normalized_score": run.get("normalized_score"),
                "reference_policy": run.get("reference_policy_score"),
                "reference_policy_progress": run.get("reference_policy_progress"),
            } for run in successful_runs if run.get("candidate_id") == r["candidate_id"]]
                for r in valid},
        },
        "reference_policy": {
            "run_count": len(reference_history),
            "latest_duration_s": reference_history[-1].get("duration_s") if reference_history else None,
            "latest_full_duration": reference_history[-1].get("full_duration") if reference_history else None,
            "latest_episodes": len(latest_episodes),
            "latest_by_game": {game_id: _summarize_reference_episodes(episodes)
                               for game_id, episodes in latest_reference.items()},
            "latency": reference_latency,
            "tokens": reference_token_totals,
        },
        "storage_bytes": total_bytes, "storage_human": _bytes(total_bytes),
        "recording_storage_bytes": recording_bytes, "recording_storage_human": _bytes(recording_bytes),
        "provenance": {r["candidate_id"]: r.get("provenance") for r in valid},
        "per_game_codex_usage": {r["candidate_id"]: r.get("builder_model_usage") for r in rows if r.get("builder_model_usage")},
        "codex_usage": _all_usage(),
        "updated_at": _now(),
    }
    _write_json(DATASET / "report.json", report_obj)
    obs = report_obj["validation_metrics"]["observation_latency_s"]
    action = report_obj["validation_metrics"]["action_latency_s"]
    usage = report_obj.get("codex_usage") or {}
    reference = report_obj["reference_policy"]
    lines = ["# Browser game dataset DS-01 report", "", f"- Candidates discovered/recorded: {len(rows)}",
             f"- Qualified: {report_obj['qualified']}", f"- Acquired: {report_obj['acquired']}",
             f"- Prepared: {report_obj['prepared']}", f"- Validated: {len(valid)}",
             f"- Excluded from dataset (qualification blockers): {len(report_obj['dataset_exclusions'])}",
             f"- Validation runs: {report_obj['successful_validation_runs']} passed / {report_obj['failed_validation_runs']} failed",
             f"- Storage for validated game builds: {_bytes(total_bytes)}",
             f"- Gameplay recording storage: {_bytes(recording_bytes)}",
             f"- Codex token totals: {json.dumps(usage, sort_keys=True) if usage else 'unavailable'}", "",
             "## Validation timing", "",
             f"- Observation capture latency: {_stats_text(obs)}",
             f"- Probe action latency: {_stats_text(action)}", "",
             "## Latest reference-policy runs", "",
             f"- Latest episodes: {reference['latest_episodes']} across {reference['run_count']} runs; "
             f"duration={reference['latest_duration_s']} s; full-duration baseline={reference['latest_full_duration']}",
             f"- Tokens: {json.dumps(reference['tokens'], sort_keys=True) if reference['tokens'] else 'unavailable'}",
             f"- Observation / inference / action / observation-to-action means: "
             f"{reference['latency']['observation_latency_s']['mean']} / "
             f"{reference['latency']['inference_latency_s']['mean']} / "
             f"{reference['latency']['action_latency_s']['mean']} / "
             f"{reference['latency']['observation_to_action_latency_s']['mean']} s", "",
             "## Latest per-game reference scores", "",
             "| Game | Seed(s) | Score | Task progress | Outcome(s) |",
             "|---|---:|---:|---:|---|"]
    lines += [f"| {game_id} | {', '.join(str(seed) for seed in episode.get('seeds', []))} | {episode.get('score')} | "
              f"{episode.get('task_progress_percent')}% | {json.dumps(episode.get('outcomes', {}), sort_keys=True)} |"
              for game_id, episode in sorted(reference["latest_by_game"].items())] or ["| None | | | | |"]
    lines += [
             "## Genre distribution", ""]
    lines += [f"- {k}: {v}" for k, v in sorted(by_genre.items())] or ["- None"]
    lines += ["", "## Engine distribution", ""] + ([f"- {k}: {v}" for k, v in sorted(by_engine.items())] or ["- None"])
    lines += ["", "## Mechanics coverage", ""] + ([f"- {m}" for m in report_obj["mechanics_coverage"]] or ["- None"])
    lines += ["", "## Rejected candidates", ""] + ([f"- {r.get('title')}: {r.get('rejection_reason')}" for r in rejected] or ["- None"])
    (DATASET / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(report_obj, indent=2))
    return 0


def _bytes(n: int) -> str:
    size = float(n)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if size < 1024 or unit == "GiB":
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} GiB"


def _stats(values: list[Any]) -> dict[str, float | int] | None:
    numbers = sorted(float(value) for value in values if isinstance(value, (int, float)))
    if not numbers:
        return None
    middle = len(numbers) // 2
    median = numbers[middle] if len(numbers) % 2 else (numbers[middle - 1] + numbers[middle]) / 2
    return {"count": len(numbers), "min": numbers[0], "median": median, "max": numbers[-1]}


def _stats_text(stats: dict[str, float | int] | None) -> str:
    if not stats:
        return "unavailable"
    return (f"n={stats['count']}, median={float(stats['median']) * 1000:.1f} ms, "
            f"range={float(stats['min']) * 1000:.1f}–{float(stats['max']) * 1000:.1f} ms")


def _group_key(row: dict[str, Any]) -> str:
    """Group a source project and variants; use author/domain only as a fallback."""
    repository = row.get("source_repository")
    if repository:
        match = re.search(r"github\.com/([^/]+/[^/#]+)", repository, re.I)
        if match:
            return f"repo:{match.group(1).lower()}"
    return str(row.get("author") or urlparse(row["source_url"]).hostname or row["candidate_id"]).lower()


def _assign_splits(rows: list[dict[str, Any]], seed: int, quotas: dict[str, Any]) -> dict[str, str]:
    """Assign complete author/project groups with deterministic near-quota balancing."""
    totals = {split: sum(int(values.get(split, 0)) for values in quotas.values())
              for split in ("development", "validation", "held_out")}
    if not sum(totals.values()):
        totals = {"development": 70, "validation": 15, "held_out": 15}
    groups: dict[str, int] = Counter(_group_key(row) for row in rows)
    order = sorted(groups, key=lambda key: (-groups[key], hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()))
    assigned: dict[str, str] = {}
    current = {split: 0 for split in totals}
    target_total = sum(groups.values())
    target = {split: target_total * count / sum(totals.values()) for split, count in totals.items()}
    for group in order:
        count = groups[group]
        split = min(totals, key=lambda name: (
            ((current[name] + count - target[name]) / max(target[name], 1)) ** 2
            - ((current[name] - target[name]) / max(target[name], 1)) ** 2,
            hashlib.sha256(f"{seed}:{group}:{name}".encode()).hexdigest(),
        ))
        assigned[group] = split
        current[split] += count
    return assigned


def _split_for(group: str, seed: int) -> str:
    """Stable per-group split helper retained for callers that need one assignment."""
    value = hashlib.sha256(f"{seed}:{group}".encode()).digest()[0]
    return "development" if value < 179 else ("validation" if value < 217 else "held_out")


def _set_state(stage: str, **values: Any) -> None:
    state = _read_json(DATASET / "state.json", {})
    state.update(stage=stage, updated_at=_now(), **values)
    _write_json(DATASET / "state.json", state)


def _all_usage() -> dict[str, int] | None:
    """Read model token counters from Scout/Builder logs, when upstream recorded them."""
    run_dirs = [p.parent for p in (ROOT / ".cache" / "environment-factory").rglob("codex.jsonl")]
    totals: dict[str, int] = {}
    for run_dir in run_dirs:
        value = _upstream_usage(DEFAULT_G2P, run_dir)
        for key, count in (value or {}).items():
            if isinstance(count, (int, float)):
                totals[key] = totals.get(key, 0) + int(count)
    return totals or None


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("discover", "qualify", "reconcile", "acquire", "prepare", "validate", "reference", "register", "report"))
    p.add_argument("--config", type=Path, default=DATASET / "config.yaml")
    p.add_argument("--snapshot", type=Path, help="candidate ledger snapshot used by reconcile")
    p.add_argument("--g2p-root", type=Path, default=Path(os.environ.get("GCA_GAME2PLAYER", DEFAULT_G2P)))
    p.add_argument("--campaign")
    p.add_argument("--target", type=int)
    p.add_argument("--categories", help="comma-separated dataset categories to prioritize during discovery")
    p.add_argument("--limit", type=int)
    p.add_argument("--batch-size", type=int, default=5)
    p.add_argument("--game")
    p.add_argument("--games", help="comma-separated game IDs for multi-game validation or reference runs")
    p.add_argument("--timeout-minutes", type=float, default=25)
    p.add_argument("--max-revisions", type=int, default=3)
    p.add_argument("--jobs", type=int, default=None, help="parallel acquisition or validation workers (acquisition defaults to ds01.max_parallel_builders)")
    p.add_argument("--recover-builder-artifacts", action="store_true",
                   help="structurally validate complete outputs from a timed-out Builder before GCA runtime validation")
    p.add_argument("--model", help="Codex model (default from dataset config)")
    p.add_argument("--reasoning-effort", choices=("low", "medium", "high", "xhigh"), help="Codex reasoning effort")
    p.add_argument("--no-action-s", type=float, default=2)
    p.add_argument("--duration-s", type=float, help="reference policy episode duration; defaults to configured competition duration")
    p.add_argument("--seed", type=int, help="validation seed; default from config")
    p.add_argument("--runs", type=int, default=1, help="repeat validation with consecutive seeds")
    p.add_argument("--run-id", help="stable reference evaluation run ID")
    p.add_argument("--wall-clock-s", type=float, default=3600, help="reference episode safety timeout")
    p.add_argument("--retry", action="store_true")
    p.add_argument("--include-validated", action="store_true",
                   help="rerun previously validated games, for complete-duration baselines")
    return p


def _default_jobs(stage: str, config: dict[str, Any]) -> int:
    if stage == "acquire":
        return max(1, int(config.get("ds01", {}).get("max_parallel_builders", 2)))
    return 2


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    config = _load_config(args.config)
    if args.seed is None:
        args.seed = int(config["ds01"]["validation_seed"])
    if args.jobs is None:
        args.jobs = _default_jobs(args.stage, config)
    return {"discover": discover, "qualify": qualify, "reconcile": reconcile, "acquire": acquire,
            "prepare": prepare, "validate": validate, "reference": reference, "register": register,
            "report": report}[args.stage](args)


if __name__ == "__main__":
    raise SystemExit(main())
