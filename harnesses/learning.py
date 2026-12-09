"""Bounded, evaluator-isolated learning carried between game episodes."""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
from typing import Any, Mapping


@dataclass(slots=True)
class CorrectiveAdaptation:
    correction_id: str
    domain: str
    request_type: str
    failure: str
    evidence: tuple[str, ...]
    observation_id: str | None
    status: str = "pending"
    attempts: int = 0
    last_attempt_observation_id: str | None = None
    revision: int = 0
    instruction: str = ""
    last_outcome_evidence: tuple[str, ...] = ()


class CorrectiveAdaptationRouter:
    """Map observed failure signals to focused reassessment instructions."""

    _RULES = (
        (("lifecycle", "recovery", "title", "overlay", "loading"),
         "lifecycle_recognition", "lifecycle_recovery",
         "Recheck current visual state evidence, resolve conflicting lifecycle cues, then propose a verified recovery action."),
        (("entity", "discovery", "missing_role", "detector"),
         "entity_discovery", "entity_discovery",
         "Inspect the current screenshot for the missing actionable entity role and return a grounded detector or entity definition."),
        (("perception", "signature", "visual_match"),
         "perception", "entity_discovery",
         "Reassess the visual signature against the current frame; refine its region or discriminative features."),
        (("track", "player_identity", "localization", "reacquisition"),
         "tracking", "entity_discovery",
         "Reconcile the current entity with recent tracks using appearance, semantic role and confirmed input-motion evidence."),
        (("spatial", "navigation", "pathfinding", "camera"),
         "spatial_reasoning", "strategy_reassessment",
         "Reassess coordinate provenance, camera compensation and reachable spatial options before choosing a route."),
        (("behavior", "controller", "behavior_execution"),
         "behavior_execution", "strategy_reassessment",
         "Check behavior prerequisites and recent observed effects; adjust its parameters or select an applicable behavior."),
        (("action", "stagnation", "rejection", "action_loop"),
         "action_selection", "strategy_reassessment",
         "Use current action outcomes to stop repeating ineffective actions and select a different evidence-supported candidate."),
        (("strategy", "objective", "regression", "trial"),
         "strategy", "strategy_reassessment",
         "Compare the active strategy with objective progress and replace it if recent evidence shows failure or regression."),
    )

    def __init__(self, *, max_records: int = 64):
        self.max_records = max(1, int(max_records))
        self.records: dict[str, CorrectiveAdaptation] = {}
        self.prior_corrections: dict[tuple[str, str], dict[str, Any]] = {}

    def load_prior(self, records: list[Mapping[str, Any]]) -> None:
        for row in records:
            if row.get("category") != "corrective_adaptations":
                continue
            content = row.get("content", {})
            domain, failure = content.get("domain"), content.get("failure")
            instruction = content.get("instruction")
            if domain and failure and instruction:
                self.prior_corrections[(str(domain), str(failure))] = dict(content)

    def route(self, failure: str, evidence: Mapping[str, Any] | None = None
              ) -> CorrectiveAdaptation:
        signal = str(failure or "").casefold().replace("-", "_")
        details = dict(evidence or {})
        domain, request_type, instruction = "strategy", "strategy_reassessment", (
            "Reassess the current approach against the latest observations and objective progress.")
        for tokens, candidate_domain, candidate_request, candidate_instruction in self._RULES:
            if any(token in signal for token in tokens):
                domain, request_type, instruction = candidate_domain, candidate_request, candidate_instruction
                break
        evidence_rows = details.get("evidence", ())
        if isinstance(evidence_rows, str):
            evidence_rows = [evidence_rows]
        evidence_rows = tuple(str(item)[:300] for item in evidence_rows
                              if isinstance(item, (str, int, float)))[:8]
        observation_id = details.get("observation_id")
        fingerprint = json.dumps([domain, signal], sort_keys=True, separators=(",", ":"))
        ident = "correction:" + hashlib.sha256(fingerprint.encode()).hexdigest()[:20]
        current = self.records.get(ident)
        if current is None:
            prior = self.prior_corrections.get((domain, signal), {})
            current = CorrectiveAdaptation(ident, domain, request_type, signal,
                evidence_rows, str(observation_id) if observation_id is not None else None,
                revision=max(0, int(prior.get("revision", 0))),
                instruction=str(prior.get("instruction") or instruction))
            self.records[ident] = current
            while len(self.records) > self.max_records:
                self.records.pop(next(iter(self.records)))
        else:
            current.observation_id = str(observation_id) if observation_id is not None else current.observation_id
            current.evidence = tuple(dict.fromkeys((*current.evidence, *evidence_rows)))[-8:]
        return current

    def evaluate(self, correction_id: str, outcome: Mapping[str, Any]
                 ) -> CorrectiveAdaptation:
        correction = self.records[correction_id]
        evidence = outcome.get("evidence", ())
        if isinstance(evidence, str):
            evidence = [evidence]
        correction.last_outcome_evidence = tuple(str(item)[:300] for item in evidence
                                                  if item)[:8]
        correction.attempts += 1
        if outcome.get("productive") is True:
            correction.status = "effective"
        elif outcome.get("productive") is False:
            correction.status = "revise"
            correction.revision += 1
            correction.instruction = (
                f"The previous correction did not work. Try an alternative within {correction.domain}: "
                + correction.instruction)
            self.prior_corrections[(correction.domain, correction.failure)] = {
                "domain": correction.domain, "failure": correction.failure,
                "instruction": correction.instruction, "revision": correction.revision}
        else:
            correction.status = "inconclusive"
        return correction


KNOWLEDGE_CATEGORIES = frozenset({"entity_definitions", "confirmed_mechanics",
    "action_effectiveness", "behavior_parameters", "successful_strategies",
    "corrective_adaptations"})


def _contains_evaluator_data(value: Any) -> bool:
    if isinstance(value, Mapping):
        for key, item in value.items():
            lowered = str(key).casefold()
            if any(term in lowered for term in ("evaluator", "ground_truth", "official_score",
                    "raw_score", "normalized_score", "benchmark_score")):
                return True
            if _contains_evaluator_data(item):
                return True
    elif isinstance(value, (list, tuple)):
        return any(_contains_evaluator_data(item) for item in value)
    return False


class GameKnowledgeStore:
    """Atomic per-game JSON store; loaded entries remain provisional until rechecked."""

    SCHEMA_VERSION = 1

    def __init__(self, root: str | Path | None = None, *, max_records: int = 256,
                 min_confidence: float = .65):
        self.root = Path(root or os.environ.get("GCA_KNOWLEDGE_DIR", ".cache/gca/learned_knowledge"))
        self.max_records = max(1, int(max_records))
        self.min_confidence = max(0.0, min(1.0, float(min_confidence)))

    def path_for(self, game_id: str) -> Path:
        digest = hashlib.sha256(str(game_id).encode("utf-8")).hexdigest()[:24]
        return self.root / f"{digest}.json"

    def _read(self, game_id: str) -> dict[str, Any]:
        path = self.path_for(game_id)
        if not path.exists():
            return {"schema_version": self.SCHEMA_VERSION, "game_id": str(game_id), "records": []}
        try:
            if path.stat().st_size > 4 * 1024 * 1024:
                raise ValueError("learned game knowledge exceeds the 4 MiB store limit")
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"cannot read learned game knowledge: {exc}") from exc
        if (not isinstance(value, dict) or value.get("schema_version") != self.SCHEMA_VERSION or
                value.get("game_id") != str(game_id) or not isinstance(value.get("records"), list)):
            raise ValueError("learned game knowledge has an unsupported schema or game identity")
        for row in value["records"]:
            if (not isinstance(row, dict) or row.get("category") not in KNOWLEDGE_CATEGORIES or
                    not isinstance(row.get("knowledge_id"), str) or
                    not isinstance(row.get("content"), dict) or
                    _contains_evaluator_data(row)):
                raise ValueError("learned game knowledge contains an invalid or evaluator-derived record")
        return value

    def _write(self, game_id: str, document: dict[str, Any]) -> None:
        path = self.path_for(game_id)
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp_path = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(document, stream, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp_path, path)
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)

    def remember(self, game_id: str, category: str, content: Mapping[str, Any], *,
                 confidence: float, provenance: Mapping[str, Any],
                 evidence: list[str] | tuple[str, ...]) -> dict[str, Any]:
        if category not in KNOWLEDGE_CATEGORIES:
            raise ValueError(f"unsupported learned knowledge category: {category}")
        if not isinstance(content, Mapping) or _contains_evaluator_data(content):
            raise ValueError("evaluator data cannot be stored as agent knowledge")
        if not isinstance(provenance, Mapping) or _contains_evaluator_data(provenance):
            raise ValueError("evaluator provenance cannot be stored as agent knowledge")
        try:
            confidence = float(confidence)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("learned knowledge confidence must be finite numeric evidence") from exc
        if not 0 <= confidence <= 1 or confidence < self.min_confidence:
            raise ValueError("learned knowledge confidence is below the validation threshold")
        if not isinstance(evidence, (list, tuple)):
            raise ValueError("supporting evidence must be a list of agent-visible observations")
        evidence_rows = [str(item)[:300] for item in evidence if str(item).strip()][:8]
        if not evidence_rows:
            raise ValueError("learned knowledge requires supporting agent-visible evidence")
        portable_provenance = {key: value for key, value in provenance.items()
            if key in {"source", "observation_id", "confidence_method"} and
            not _contains_evaluator_data({key: value})}
        record_content = json.loads(json.dumps(dict(content), ensure_ascii=False, default=str))
        if len(json.dumps(record_content, ensure_ascii=False).encode("utf-8")) > 16_384:
            raise ValueError("learned knowledge record exceeds the 16 KiB size limit")
        fingerprint = json.dumps([category, record_content], sort_keys=True, separators=(",", ":"))
        record = {"knowledge_id": hashlib.sha256(fingerprint.encode()).hexdigest()[:24],
            "category": category, "content": record_content, "confidence": confidence,
            "provenance": portable_provenance, "evidence": evidence_rows,
            "created_at": time.time(), "revalidation_status": "pending"}
        document = self._read(game_id)
        records = [row for row in document["records"] if row.get("knowledge_id") != record["knowledge_id"]]
        records.append(record)
        document["records"] = records[-self.max_records:]
        self._write(game_id, document)
        return record

    def load_candidates(self, game_id: str) -> list[dict[str, Any]]:
        rows = [{**row, "revalidation_status": "pending", "loaded_for_episode": True}
            for row in self._read(game_id)["records"]
            if row.get("category") in KNOWLEDGE_CATEGORIES and
            float(row.get("confidence", 0.0)) >= self.min_confidence]
        return sorted(rows, key=lambda item: (float(item.get("confidence", 0.0)),
            float(item.get("created_at", 0.0))), reverse=True)

    def revalidate(self, game_id: str, knowledge_id: str,
                   observation: Mapping[str, Any]) -> dict[str, Any]:
        observation_id = observation.get("observation_id")
        evidence = observation.get("evidence", ())
        if not observation_id or not isinstance(evidence, (list, tuple)) or not evidence:
            raise ValueError("revalidation requires a current observation ID and evidence")
        document = self._read(game_id)
        for row in document["records"]:
            if row.get("knowledge_id") == knowledge_id:
                row.update(revalidation_status="validated",
                    last_revalidated_observation_id=str(observation_id),
                    last_revalidation_evidence=[str(item)[:300] for item in evidence][:8])
                self._write(game_id, document)
                return dict(row)
        raise KeyError(knowledge_id)
