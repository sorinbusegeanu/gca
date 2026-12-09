"""Compact, asynchronous tactical VLM for immediate action recommendations.

The worker is deliberately separate from the strategic VLM. It owns no input
executor and can only recommend an action from the immutable candidate snapshot
attached to a source observation.
"""
from __future__ import annotations

import asyncio
import atexit
import base64
import contextlib
import json
import logging
import math
from collections import deque
from dataclasses import dataclass, replace
from io import BytesIO
import re
import os
import time
import uuid
from types import MappingProxyType
from typing import Any, Callable, Mapping
from urllib.parse import urlsplit
from urllib.request import urlopen
from pathlib import Path

import requests
from PIL import Image
from harnesses.actions import validate_competition_actions
from agents.context_management import (ContextManager, ContextOverflowError,
                                       normalize_provider_overflow)

LOGGER = logging.getLogger(__name__)


TACTICAL_SYSTEM_PROMPT = (
    "Identify the most useful immediate behaviour for the current goal from the screen and recent outcomes. "
    "Choose a reachable target or useful interaction. Continue progress-making approaches and change repeatedly "
    "ineffective ones. Select the available action that implements the behaviour. Return only its action ID; "
    "return 0 when evidence is insufficient."
)
TACTICAL_STRUCTURED_SYSTEM_PROMPT = (
    "Identify the most useful immediate behaviour for advancing the objective from the screenshot, visible entities, "
    "legal controls and recent action outcomes. Choose a reachable target or useful interaction; continue approaches "
    "producing progress and change approaches that repeatedly fail. Return the behaviour, target_id if identifiable, "
    "expected visible effect, and the immediate action that implements it. Abstain when evidence is insufficient. "
    "Return one compact JSON object using a supported selector kind and shown controls only."
)

_BEHAVIOUR_PROPERTIES: dict[str, Any] = {
    "behavior": {"type": "string", "minLength": 1, "maxLength": 96},
    "target_id": {"type": "string", "minLength": 1, "maxLength": 64},
    "expected_effect": {"type": "string", "minLength": 1, "maxLength": 120},
}
_BEHAVIOUR_REQUIRED = ["behavior", "expected_effect"]

TACTICAL_ACTION_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "kind": {"type": "string", "enum": ["candidate", "action", "entity", "target", "move", "abstain"]},
        "id": {"type": "string"},
        "action": {"type": "object"},
        "entity_id": {"type": "string"},
        "mode": {"type": "string", "enum": ["approach", "avoid", "interact"]},
        "direction": {"type": "string", "enum": ["left", "right", "up", "down"]},
        "x": {"type": "number", "minimum": 0, "maximum": 1},
        "y": {"type": "number", "minimum": 0, "maximum": 1},
        "reason": {"type": "string", "enum": ["insufficient_visual_evidence", "no_useful_intervention", "unclear_objective", "no_suitable_action", "model_uncertain"]},
        "findings": {"type": "array", "maxItems": 1, "items": {"type": "object",
            "additionalProperties": False, "properties": {
                "entity_id": {"type": "string"}, "semantic_role": {"type": "string"},
                "bbox": {"type": "array", "items": {"type": "number", "minimum": 0, "maximum": 1}, "minItems": 4, "maxItems": 4},
                "confidence": {"type": "number", "minimum": 0, "maximum": 1},
            }, "required": ["semantic_role", "bbox", "confidence"]}},
    }, "required": ["kind"],
}


def _structured_decoding_schema(candidate_ids: tuple[str, ...], *,
                                allow_mouse: bool = True) -> dict[str, Any]:
    """A discriminated schema avoids asking the model for unrelated fields."""
    findings = TACTICAL_ACTION_SCHEMA["properties"]["findings"]
    normalized_coordinate = {"type": "number", "minimum": 0, "maximum": 1}
    action_schema = {"oneOf": [
        {"type": "object", "additionalProperties": False,
         "properties": {"action": {"const": "press_key"},
                        "key": {"type": "string", "minLength": 1, "maxLength": 24}},
         "required": ["action", "key"]},
        {"type": "object", "additionalProperties": False,
         "properties": {"action": {"const": "press_keys"},
                        "keys": {"type": "array", "items": {"type": "string"},
                                 "minItems": 1, "maxItems": 4}},
         "required": ["action", "keys"]},
        {"type": "object", "additionalProperties": False,
         "properties": {"action": {"const": "click"}, "x": normalized_coordinate,
                        "y": normalized_coordinate}, "required": ["action", "x", "y"]},
        {"type": "object", "additionalProperties": False,
         "properties": {"action": {"const": "click_hold"}, "x": normalized_coordinate,
                        "y": normalized_coordinate,
                        "button": {"type": "string", "enum": ["left", "middle", "right"]}},
         "required": ["action", "x", "y"]},
        {"type": "object", "additionalProperties": False,
         "properties": {"action": {"const": "mouse_move"}, "x": normalized_coordinate,
                        "y": normalized_coordinate}, "required": ["action", "x", "y"]},
    ]}
    if not allow_mouse:
        action_schema["oneOf"] = [variant for variant in action_schema["oneOf"]
            if variant["properties"]["action"].get("const") not in {
                "click", "click_hold", "mouse_move"}]
    interaction_modes = ["approach", "avoid", "interact"] if allow_mouse else ["approach", "avoid"]
    branches = [
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "candidate"},
                        "id": {"type": "string", "enum": list(candidate_ids) or [""]},
                        **_BEHAVIOUR_PROPERTIES, "findings": findings},
         "required": ["kind", "id", *_BEHAVIOUR_REQUIRED]},
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "action"}, "action": action_schema,
                        **_BEHAVIOUR_PROPERTIES, "findings": findings},
         "required": ["kind", "action", *_BEHAVIOUR_REQUIRED]},
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "entity"}, "entity_id": {"type": "string"},
                        "mode": {"type": "string", "enum": interaction_modes},
                        **_BEHAVIOUR_PROPERTIES, "findings": findings},
         "required": ["kind", "entity_id", "mode", *_BEHAVIOUR_REQUIRED]},
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "target"},
                        "x": {"type": "number", "minimum": 0, "maximum": 1},
                        "y": {"type": "number", "minimum": 0, "maximum": 1},
                        "mode": {"type": "string", "enum": interaction_modes},
                        **_BEHAVIOUR_PROPERTIES, "findings": findings},
         "required": ["kind", "x", "y", *_BEHAVIOUR_REQUIRED] +
                            (["mode"] if not allow_mouse else [])},
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "move"},
                        "direction": {"type": "string", "enum": ["left", "right", "up", "down"]},
                        **_BEHAVIOUR_PROPERTIES, "findings": findings},
         "required": ["kind", "direction", *_BEHAVIOUR_REQUIRED]},
        {"type": "object", "additionalProperties": False,
         "properties": {"kind": {"const": "abstain"},
                        "reason": TACTICAL_ACTION_SCHEMA["properties"]["reason"],
                        "findings": findings}, "required": ["kind", "reason"]},
    ]
    return {"oneOf": branches}


@dataclass(frozen=True, slots=True)
class TacticalConfig:
    enabled: bool = False
    model: str = "Qwen/Qwen3.5-0.8B"
    endpoint: str = "http://127.0.0.1:30001/v1"
    timeout_s: float = 2.5
    recommendation_ttl_s: float = 2.0
    max_image_size: tuple[int, int] = (384, 384)
    response_mode: str = "numeric"
    adaptive_visual_input: bool = False
    max_visual_crops: int = 4
    max_output_tokens: int = 16
    max_candidates: int = 12
    max_recent_actions: int = 5
    max_mechanics: int = 3
    temperature: float = 0.0
    top_p: float = 1.0
    top_k: int = 1
    constrained_decoding: bool = True
    context_capacity: int | None = None
    backend_context_capacity: int | None = None
    provider_context_capacity: int | None = None
    context_profile: str | None = "qwen3.5-0.8b-tactical"

    def __post_init__(self) -> None:
        if not self.model.strip() or not self.endpoint.strip():
            raise ValueError("tactical model and endpoint must be non-empty")
        if self.timeout_s <= 0 or self.recommendation_ttl_s <= 0:
            raise ValueError("tactical timeout and recommendation TTL must be positive")
        if any(value < 1 or value > 768 for value in self.max_image_size):
            raise ValueError("tactical image dimensions must be in 1..768")
        if self.response_mode not in {"numeric", "structured"}:
            raise ValueError("tactical response mode must be numeric or structured")
        if not 0 <= self.max_visual_crops <= 6:
            raise ValueError("tactical visual crops must be in 0..6")
        if not 1 <= self.max_output_tokens <= (256 if self.response_mode == "structured" else 16) or not 1 <= self.max_candidates <= 12:
            raise ValueError("tactical output and candidate limits exceed supported budgets")
        if not 0 <= self.max_recent_actions <= 5 or not 0 <= self.max_mechanics <= 3:
            raise ValueError("tactical recent actions/mechanics exceed prompt limits")
        if not math.isfinite(self.temperature) or not 0 <= self.temperature <= 2:
            raise ValueError("tactical temperature must be finite and in 0..2")
        if not math.isfinite(self.top_p) or not 0 < self.top_p <= 1:
            raise ValueError("tactical top_p must be finite and in (0, 1]")
        if not 1 <= self.top_k <= 128:
            raise ValueError("tactical top_k must be in 1..128")


class TacticalResponseTruncatedError(RuntimeError):
    """Bounded response was truncated on both tactical inference attempts."""

    def __init__(self, attempts: list[dict[str, Any]]):
        super().__init__("tactical response remained truncated after compact recovery")
        self.attempts = tuple(dict(row) for row in attempts)


@dataclass(frozen=True, slots=True)
class TacticalRecommendation:
    request_id: str
    episode_id: str
    frame_id: int
    source_capture_s: float
    scene_id: str
    objective_id: str
    candidate_id: str | None
    action: Mapping[str, Any] | None
    selected_alias: int
    expires_at_s: float
    completed_at_s: float
    latency_s: float
    usage: dict[str, Any]
    candidate_mapping: tuple[tuple[int, str], ...]
    kind: str = "candidate"
    proposal: Mapping[str, Any] | None = None
    abstention_reason: str | None = None
    entity_id: str | None = None
    visual_findings: tuple[Mapping[str, Any], ...] = ()
    behavior: str | None = None
    target_id: str | None = None
    expected_effect: str | None = None


def describe_action(action: dict[str, Any]) -> str:
    """Short, effect-oriented action description suitable for a small model."""
    kind = str(action.get("action", "action"))
    key = str(action.get("key", ""))
    keys = action.get("keys") or action.get("key") or ()
    if isinstance(keys, str):
        keys = (keys,)
    key_text = "+".join(str(item) for item in keys if item)
    if kind in {"press_key", "set_keys", "press_keys"}:
        return f"move/interact {key_text or key or 'with controls'}"
    if kind in {"click", "click_hold"}:
        x, y = action.get("x"), action.get("y")
        return f"interact at {x:.2f},{y:.2f}" if isinstance(x, (float, int)) and isinstance(y, (float, int)) else "interact with target"
    if kind in {"wait", "noop"}:
        return "wait"
    return f"{kind.replace('_', ' ')} {key_text or key}".strip()


def build_tactical_context(*, objective: str, guidance: str = "",
                           controls: str = "",
                           mechanics: tuple[str, ...] = (), player: str | None = None,
                           targets: tuple[str, ...] = (), threats: tuple[str, ...] = (),
                           obstacles: tuple[str, ...] = (),
                           spatial_context: str = "",
                           recent: tuple[str, ...] = (),
                           candidates: tuple[tuple[Any, ...], ...]) -> str:
    objective_text = str(objective).strip()[:512] or "make useful progress"
    goal_line = f"Goal: {objective_text}"
    if not goal_line.endswith((".", "!", "?")):
        goal_line += "."
    lines = [goal_line]
    control_text = " ".join(str(controls).split())
    if control_text:
        lines.append(f"Controls: {control_text}")
    if guidance:
        lines.append(f"Tactic: {guidance[:150]}.")
    lines.extend(f"Mechanic: {item[:90]}" for item in mechanics[:3])
    if player:
        lines.append(f"Player: {player[:60]}.")
    lines.extend(f"Target: {item[:70]}." for item in targets[:3])
    lines.extend(f"Threat: {item[:70]}." for item in threats[:3])
    lines.extend(f"Constraint: {item[:70]}." for item in obstacles[:2])
    if spatial_context:
        lines.append(f"Spatial estimate: {spatial_context[:600]}")
    lines.extend(f"Recent: {item[:90]}" for item in recent[:5])
    lines.append("Actions:")
    for row in candidates:
        alias, action = row[0], row[1]
        details = row[2] if len(row) > 2 and isinstance(row[2], Mapping) else {}
        description = describe_action(action)
        qualifiers = []
        for field, label, limit in (("behavior", "intent", 70), ("target_id", "target", 48),
                                    ("expected_effect", "effect", 70)):
            value = details.get(field)
            if isinstance(value, str) and value.strip():
                qualifiers.append(f"{label}={value.strip()[:limit]}")
        suffix = f" | {'; '.join(qualifiers)}" if qualifiers else ""
        lines.append(f"{alias} {description}{suffix}")
    lines.append("0 abstain")
    return "\n".join(lines)


def split_public_instructions(game_rules: str = "", control_notes: str = "",
                              task_prompt: str = "", fallback_brief: str = ""
                              ) -> tuple[str, str]:
    """Separate the public goal from controls without repeating a combined brief."""
    import re

    def split_controls(value: str) -> tuple[str, str]:
        text = "\n".join(str(value or "").splitlines()).strip()
        match = re.search(r"\bControls\s*:\s*", text, re.IGNORECASE)
        if match is None:
            return text, ""
        return text[:match.start()].strip(), text[match.end():].strip()

    rules = " ".join(str(game_rules or "").split())
    notes = " ".join(str(control_notes or "").split())
    task_goal, task_controls = split_controls(task_prompt)
    fallback_goal, fallback_controls = split_controls(fallback_brief)
    goal = rules or " ".join(task_goal.split()) or " ".join(fallback_goal.split())
    controls = notes or " ".join(task_controls.split()) or " ".join(fallback_controls.split())
    return goal, controls


def encode_tactical_image(image: Image.Image, *, max_size: tuple[int, int] = (384, 384),
                          upscale: bool = False) -> tuple[str, tuple[int, int]]:
    rgb = image.convert("RGB")
    if upscale:
        scale = min(max_size[0] / max(1, rgb.width), max_size[1] / max(1, rgb.height))
        if scale > 1:
            rgb = rgb.resize((max(1, round(rgb.width*scale)), max(1, round(rgb.height*scale))),
                             Image.Resampling.LANCZOS)
        else:
            rgb.thumbnail(max_size, Image.Resampling.LANCZOS)
    else:
        rgb.thumbnail(max_size, Image.Resampling.LANCZOS)
    output = BytesIO()
    rgb.save(output, format="JPEG", quality=80, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(output.getvalue()).decode("ascii"), rgb.size


def parse_tactical_alias(text: str, candidate_count: int) -> int:
    value = text.strip()
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)", value):
        raise ValueError("tactical response must contain exactly one numeric action ID")
    alias = int(value)
    if alias > candidate_count:
        raise ValueError("tactical response selected an unavailable action ID")
    return alias


def parse_tactical_response(text: str, candidate_ids: set[str], *,
                            mode: str = "numeric", allow_mouse: bool = True) -> dict[str, Any]:
    """Parse the bounded tactical response; semantic action validation happens at runtime."""
    if mode == "numeric":
        alias = parse_tactical_alias(text, len(candidate_ids))
        return {"kind": "candidate" if alias else "abstain", "alias": alias,
                "reason": None if alias else "no_useful_intervention"}
    try:
        value = json.loads(text)
    except (TypeError, json.JSONDecodeError) as exc:
        # Some constrained-decoding backends wrap otherwise valid JSON in a
        # short explanation or a markdown fence. Recover only a JSON object;
        # the normal contract validation below remains authoritative.
        value = None
        if isinstance(text, str):
            decoder = json.JSONDecoder()
            # Permit prose or a markdown fence before the response object, but
            # never promote an inner object from a truncated outer response.
            index = text.find("{")
            if index >= 0:
                try:
                    candidate, _ = decoder.raw_decode(text[index:])
                except json.JSONDecodeError:
                    candidate = None
                if isinstance(candidate, dict):
                    value = candidate
            if value is None and re.fullmatch(r"(?:0|[1-9][0-9]*)", text.strip()):
                # A model may return the legacy alias despite a structured
                # request. Aliases are still bounded by the supplied candidates.
                alias = int(text.strip())
                if alias == 0:
                    value = {"kind": "abstain", "reason": "no_useful_intervention"}
                elif str(alias) in candidate_ids:
                    value = {"kind": "candidate", "id": str(alias)}
        if value is None:
            raise ValueError("tactical response must contain a valid JSON object") from exc
    if not isinstance(value, dict) or value.get("kind") not in {
            "candidate", "action", "entity", "target", "move", "abstain"}:
        raise ValueError("tactical response has an unsupported decision kind")
    kind = value["kind"]
    allowed = {
        "candidate": {"kind", "id", *_BEHAVIOUR_PROPERTIES},
        "action": {"kind", "action", *_BEHAVIOUR_PROPERTIES},
        "entity": {"kind", "entity_id", "mode", *_BEHAVIOUR_PROPERTIES},
        "target": {"kind", "x", "y", "mode", *_BEHAVIOUR_PROPERTIES},
        "move": {"kind", "direction", *_BEHAVIOUR_PROPERTIES},
        "abstain": {"kind", "reason"},
    }[kind] | {"findings"}
    if set(value) - allowed:
        raise ValueError("tactical response contains unexpected fields")
    if kind == "action" and not value.get("behavior") and isinstance(value.get("action"), dict):
        # Small local models sometimes return the executable action and its
        # expected effect but omit the behavior label. Preserve the usable
        # recommendation with a deterministic label derived from the action.
        value["behavior"] = describe_action(value["action"])
    if kind != "abstain":
        for field, maximum in (("behavior", 96), ("expected_effect", 120)):
            field_value = value.get(field)
            if not isinstance(field_value, str) or not field_value.strip() or len(field_value) > maximum:
                raise ValueError(f"tactical {field} must be a non-empty string of at most {maximum} characters")
            value[field] = field_value.strip()
        target_id = value.get("target_id")
        if target_id is not None and (not isinstance(target_id, str) or
                not target_id.strip() or len(target_id) > 64):
            raise ValueError("tactical target_id must be a non-empty string of at most 64 characters")
        if isinstance(target_id, str):
            value["target_id"] = target_id.strip()
    if kind == "candidate" and (not isinstance(value.get("id"), str) or value["id"] not in candidate_ids):
        raise ValueError("tactical response selected an unavailable candidate")
    if kind == "action" and not isinstance(value.get("action"), dict):
        raise ValueError("tactical action proposal must be an action object")
    if kind == "action":
        if not allow_mouse and value["action"].get("action") in {
                "click", "click_hold", "mouse_move", "drag", "scroll"}:
            raise ValueError("mouse interactions are not available in this game")
        try:
            normalized = validate_competition_actions([value["action"]],
                viewport=(100000, 100000), max_actions=1).actions[0]
        except (ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"tactical action proposal violates the action contract: {exc}") from exc
        value["action"] = normalized
    if kind == "entity" and (not isinstance(value.get("entity_id"), str) or
                              value.get("mode") not in {"approach", "avoid", "interact"}):
        raise ValueError("tactical entity proposal is incomplete")
    if kind == "entity" and value.get("mode") == "interact" and not allow_mouse:
        raise ValueError("mouse interactions are not available in this game")
    if kind == "target":
        if any(not isinstance(value.get(key), (int, float)) or isinstance(value.get(key), bool)
               or not 0 <= float(value[key]) <= 1 for key in ("x", "y")):
            raise ValueError("tactical target coordinates must be normalized to [0,1]")
        target_mode = value.get("mode", "approach" if not allow_mouse else "interact")
        if target_mode not in {"approach", "avoid", "interact"}:
            raise ValueError("tactical target mode is invalid")
        if target_mode == "interact" and not allow_mouse:
            raise ValueError("mouse interactions are not available in this game")
        value["mode"] = target_mode
    if kind == "move" and value.get("direction") not in {"left", "right", "up", "down"}:
        raise ValueError("tactical movement direction is invalid")
    if kind == "abstain" and value.get("reason") not in {
            "insufficient_visual_evidence", "no_useful_intervention", "unclear_objective",
            "no_suitable_action", "model_uncertain"}:
        raise ValueError("tactical abstention reason is invalid")
    findings = value.get("findings", [])
    if not isinstance(findings, list):
        findings = []
    valid_findings = []
    for finding in findings[:4]:
        if not isinstance(finding, dict) or set(finding) - {"entity_id", "semantic_role", "bbox", "confidence"}:
            continue
        box = finding.get("bbox")
        confidence = finding.get("confidence")
        if (not isinstance(finding.get("semantic_role"), str) or not finding["semantic_role"].strip() or
                not isinstance(box, list) or len(box) != 4 or
                any(not isinstance(part, (int, float)) or isinstance(part, bool) or not 0 <= float(part) <= 1
                    for part in box) or box[2] <= box[0] or box[3] <= box[1] or
                not isinstance(confidence, (int, float)) or isinstance(confidence, bool) or
                not 0 <= float(confidence) <= 1):
            # Findings are optional enrichment. A malformed finding must not
            # discard an otherwise valid action recommendation.
            continue
        valid_findings.append(finding)
    value["findings"] = valid_findings
    value.setdefault("reason", "no_useful_intervention" if kind == "abstain" else None)
    return value


def build_tactical_views(image: Image.Image, *, max_size: tuple[int, int] = (384, 384),
                         entities: tuple[Mapping[str, Any], ...] = (),
                         ui_regions: tuple[tuple[float, float, float, float, str], ...] = (),
                         max_crops: int = 4) -> tuple[tuple[str, str], ...]:
    """Create a frame overview and bounded normalized crops for salient evidence."""
    source = image.convert("RGB")
    views: list[tuple[str, Image.Image]] = [("overview", source.copy())]
    width, height = source.size
    ordered = sorted((item for item in entities if isinstance(item, Mapping)),
        key=lambda item: (0 if str(item.get("semantic_role", "")).casefold() in {"player", "threat", "enemy"} else 1,
                          -float(item.get("confidence", 0.0))))
    for item in ordered:
        if len(views) - 1 >= max_crops:
            break
        bbox = item.get("bbox")
        if not isinstance(bbox, (tuple, list)) or len(bbox) != 4:
            continue
        x0, y0, x1, y1 = (float(part) for part in bbox)
        pad_x, pad_y = max(24, (x1-x0)*1.25), max(24, (y1-y0)*1.25)
        bounds = (max(0, int(x0-pad_x)), max(0, int(y0-pad_y)),
                  min(width, int(x1+pad_x)), min(height, int(y1+pad_y)))
        if bounds[2] - bounds[0] < 2 or bounds[3] - bounds[1] < 2:
            continue
        role, ident = str(item.get("semantic_role", "entity")), str(item.get("track_id", "unknown"))
        normalized_box = tuple(value / max(1, dimension) for value, dimension in zip(
            bounds, (width, height, width, height)))
        views.append((f"{role} entity {ident} full-frame region " +
            ",".join(f"{value:.3f}" for value in normalized_box), source.crop(bounds)))
    for x, y, w, h, label in ui_regions:
        if len(views) - 1 >= max_crops:
            break
        bounds = (int(max(0, min(1, x))*width), int(max(0, min(1, y))*height),
                  int(max(0, min(1, x+w))*width), int(max(0, min(1, y+h))*height))
        if bounds[2] > bounds[0] and bounds[3] > bounds[1]:
            normalized_box = (bounds[0]/max(1,width), bounds[1]/max(1,height),
                              bounds[2]/max(1,width), bounds[3]/max(1,height))
            views.append((f"{str(label)[:32]} full-frame region " +
                ",".join(f"{value:.3f}" for value in normalized_box), source.crop(bounds)))
    encoded = []
    for label, view in views:
        limit = max_size
        if label == "overview":
            limit = (min(384, max_size[0]), min(384, max_size[1]))
        elif "player" in label.casefold() or "threat" in label.casefold() or "enemy" in label.casefold():
            limit = max_size
        else:
            limit = (min(512, max_size[0]), min(512, max_size[1]))
        data_url, _ = encode_tactical_image(view, max_size=limit,
            upscale=label != "overview")
        encoded.append((label, data_url))
    return tuple(encoded)


class TacticalHTTPClient:
    """Persistent OpenAI-compatible HTTP client; request runs off the event loop."""
    def __init__(self, config: TacticalConfig, *, post: Callable[..., Any] | None = None):
        self.config = config
        self._session = requests.Session()
        self._post_override = post
        self.last_health_error: str | None = None
        self.provider_context_capacity: int | None = config.provider_context_capacity
        self.catalog_context_capacity: int | None = config.context_capacity
        self.catalog_tokenizer: str | None = None
        self.catalog_image_processor: str | None = None
        self.image_detail = "auto"
        if config.context_profile:
            try:
                from catalog.models import load_model
                profile = load_model(config.context_profile)
                if profile.model.casefold().rstrip("/") == config.model.casefold().rstrip("/"):
                    if self.catalog_context_capacity is None:
                        self.catalog_context_capacity = profile.context_capacity
                    self.catalog_tokenizer = profile.tokenizer
                    self.catalog_image_processor = profile.image_processor
                    self.image_detail = profile.image_detail
            except (FileNotFoundError, ValueError):
                pass

    def request(self, *, text: str, image_data_url: str | None = None,
                image_views: tuple[tuple[str, str], ...] = (),
                candidate_count: int, candidate_ids: tuple[str, ...] = (),
                response_mode: str | None = None,
                allow_mouse: bool = True,
                deadline_monotonic_s: float | None = None) -> tuple[str, dict[str, Any]]:
        mode = response_mode or self.config.response_mode
        images = tuple(image_views)
        if not images and image_data_url:
            images = (("overview", image_data_url),)
        aliases = "|".join(str(value) for value in range(candidate_count + 1))
        system_prompt = (TACTICAL_STRUCTURED_SYSTEM_PROMPT
            if mode == "structured" else TACTICAL_SYSTEM_PROMPT)
        if not allow_mouse:
            system_prompt += " Mouse input is unavailable; use keyboard actions or abstain."
        url = self.config.endpoint.rstrip("/") + "/chat/completions"
        manager = ContextManager(model=self.config.model,
            context_capacity=self.catalog_context_capacity,
            backend_capacity=self.config.backend_context_capacity,
            provider_capacity=self.provider_context_capacity,
            tokenizer=self.catalog_tokenizer,
            image_processor=self.catalog_image_processor)
        original_text = text
        current_images = list(images)
        compactions: list[dict[str, Any]] = []
        inference_attempts: list[dict[str, Any]] = []
        recovery_used = False
        max_tokens = self.config.max_output_tokens

        def build_payload() -> dict[str, Any]:
            content: list[dict[str, Any]] = [{"type": "text", "text": text}]
            for label, data_url in current_images:
                if data_url:
                    content.append({"type": "text", "text": f"Visual: {label}."})
                    content.append({"type": "image_url", "image_url": {"url": data_url,
                        **({"detail": self.image_detail} if self.image_detail != "auto" else {})}})
            payload: dict[str, Any] = {
                "model": self.config.model,
                "messages": [{"role": "system", "content": system_prompt},
                             {"role": "user", "content": content}],
                "temperature": self.config.temperature, "top_p": self.config.top_p,
                "top_k": self.config.top_k, "max_tokens": max_tokens,
                "chat_template_kwargs": {"enable_thinking": False},
            }
            if self.config.constrained_decoding:
                if mode == "numeric":
                    payload["regex"] = rf"^(?:{aliases})$"
                else:
                    payload["response_format"] = {"type": "json_schema", "json_schema": {
                        "name": "tactical_action", "strict": True,
                        "schema": _structured_decoding_schema(candidate_ids,
                            allow_mouse=allow_mouse)}}
            return payload

        def compact_once() -> None:
            nonlocal text, current_images, max_tokens
            def record(stage: str, before, images_before: int) -> None:
                after = manager.estimate(build_payload())
                compactions.append({"stage": stage,
                    "context_tokens_before": before.total_tokens,
                    "context_tokens_after": after.total_tokens,
                    "images_before": images_before, "images_after": len(current_images)})

            before = manager.estimate(build_payload())
            images_before = len(current_images)
            previous = [row for row in current_images if "previous frame" in row[0].casefold()]
            if previous:
                current_images = [row for row in current_images if row not in previous]
                record("remove_previous_observation_image", before, images_before)

            before = manager.estimate(build_payload())
            images_before = len(current_images)
            overview = [row for row in current_images if row[0] == "overview"]
            if len(current_images) > len(overview) and overview:
                current_images = overview
                record("remove_historical_or_low_priority_views", before, images_before)

            before = manager.estimate(build_payload())
            images_before = len(current_images)
            lines = text.splitlines()
            compact_lines = [line for line in lines if not line.startswith((
                "Spatial estimate:", "Recent:", "Threat:", "Target:", "Constraint:"))]
            compact_text = "\n".join(compact_lines)
            if compact_text != text:
                text = compact_text
                record("reduce_low_relevance_tactical_context", before, images_before)

            before = manager.estimate(build_payload())
            available = max(0, manager.capacity - before.total_input_tokens)
            increased = min(available, max(max_tokens + 128, max_tokens * 2))
            if increased > max_tokens:
                max_tokens = increased
                record("reserve_completion_capacity", before, len(current_images))

        last_estimate = manager.estimate(build_payload())
        if last_estimate.total_tokens > manager.capacity:
            compact_once()
            last_estimate = manager.estimate(build_payload())
            if last_estimate.total_tokens > manager.capacity:
                raise ContextOverflowError("essential tactical request exceeds model capacity",
                    last_estimate, recoverable=False)
        while True:
            if deadline_monotonic_s is not None:
                timeout = deadline_monotonic_s - time.monotonic()
                if timeout <= 0:
                    raise TimeoutError("tactical inference deadline elapsed")
            else:
                timeout = self.config.timeout_s
            payload = build_payload()
            estimate = manager.validate(payload)
            request_started = time.monotonic()
            try:
                response = (self._post_override or self._session.post)(url, json=payload,
                    timeout=min(self.config.timeout_s, timeout))
                status_code = int(getattr(response, "status_code", 200))
                if not bool(getattr(response, "ok", 200 <= status_code < 300)):
                    body = str(getattr(response, "text", ""))[:2000]
                    if normalize_provider_overflow(body, status_code=status_code):
                        raise ContextOverflowError(body or "provider rejected context size",
                            estimate, provider_reported=True, recoverable=True)
                    response.raise_for_status()
                data = response.json()
            except ContextOverflowError:
                if recovery_used:
                    raise
                recovery_used = True
                compact_once()
                continue
            choices = data.get("choices") or []
            choice = choices[0] if choices and isinstance(choices[0], dict) else {}
            finish_reason = choice.get("finish_reason")
            message_content = (choice.get("message") or {}).get("content")
            attempt_usage = data.get("usage") or {}
            attempt = {
                "attempt": len(inference_attempts) + 1,
                "max_tokens": max_tokens,
                "finish_reason": finish_reason,
                "prompt_tokens": attempt_usage.get("prompt_tokens", attempt_usage.get("input_tokens")),
                "completion_tokens": attempt_usage.get("completion_tokens", attempt_usage.get("output_tokens")),
                "latency_s": max(0.0, time.monotonic() - request_started),
            }
            if finish_reason in {"length", "max_tokens", "max_output_tokens"}:
                if isinstance(message_content, str):
                    attempt["response_excerpt"] = (message_content if len(message_content) <= 600 else
                        message_content[:300] + " ...[excerpt omitted]... " + message_content[-300:])
                inference_attempts.append(attempt)
                if recovery_used:
                    raise TacticalResponseTruncatedError(inference_attempts)
                recovery_used = True
                compact_once()
                continue
            inference_attempts.append(attempt)
            content = message_content
            if not isinstance(content, str):
                raise ValueError("tactical response content is not text")
            usage = dict(data.get("usage") or {})
            usage["_gca_context"] = {**estimate.as_dict(), "compactions": compactions,
                "recovery_used": recovery_used,
                "latency_s": max(0.0, time.monotonic() - request_started),
                "inference_attempts": inference_attempts}
            return content, usage

    def health_check(self, timeout_s: float = 1.0) -> bool:
        try:
            response = self._session.get(self.config.endpoint.rstrip("/") + "/models",
                                         timeout=timeout_s)
            if not 200 <= int(response.status_code) < 300:
                self._report_health_error(f"HTTP {response.status_code}")
                return False
            data = response.json()
            rows = data.get("data", []) if isinstance(data, dict) else []
            served = {str(row.get("id", "")) for row in rows if isinstance(row, dict)}
            expected = self.config.model.casefold().rstrip("/")
            matching = [row for row in rows if isinstance(row, dict) and
                str(row.get("id", "")).casefold().rstrip("/") == expected]
            if not matching:
                self._report_health_error(
                    f"expected model {self.config.model!r} not served; found {sorted(served)}")
                return False
            for key in ("context_length", "max_context_length", "max_model_len",
                        "context_capacity", "n_ctx"):
                try:
                    capacity = int(matching[0].get(key) or 0)
                except (TypeError, ValueError, OverflowError):
                    capacity = 0
                if capacity > 0:
                    self.provider_context_capacity = capacity
                    break
            self.last_health_error = None
            return True
        except Exception as exc:
            self._report_health_error(f"{type(exc).__name__}: {exc}")
            return False

    def _report_health_error(self, reason: str) -> None:
        if reason == self.last_health_error:
            return
        self.last_health_error = reason
        LOGGER.warning("Tactical endpoint health check failed for %s: %s",
                       self.config.endpoint, reason)

    def close(self) -> None:
        self._session.close()


class TacticalServerManager:
    """Start the catalogued local SGLang endpoint when none is already available."""
    def __init__(self, *, profile_name: str, endpoint: str, precision: str = "bfloat16",
                 startup_timeout_s: float = 600.0, log_path: Path | None = None,
                 interpreter: str | None = None,
                 expected_model: str | None = None,
                 probe: Callable[[str], Any] | None = None,
                 spawn: Callable[..., Any] | None = None):
        if precision not in {"auto", "bfloat16", "float16", "float32"}:
            raise ValueError("unsupported tactical precision")
        if startup_timeout_s <= 0:
            raise ValueError("tactical startup timeout must be positive")
        self.profile_name = profile_name
        self.endpoint = endpoint.rstrip("/")
        self.precision = precision
        self.startup_timeout_s = startup_timeout_s
        self.log_path = log_path
        self.interpreter = str(interpreter or __import__("sys").executable)
        self.expected_model = str(expected_model or {
            "qwen3.5-0.8b-tactical": "Qwen/Qwen3.5-0.8B"}.get(profile_name, profile_name))
        self.command: tuple[str, ...] = ()
        self._probe_override = probe
        self._spawn_override = spawn
        self.process: Any | None = None
        self.log_handle: Any | None = None
        self.ownership = "not_started"
        self.last_probe_error: str | None = None
        self._exit_callback = self._terminate_on_exit
        atexit.register(self._exit_callback)

    def _terminate_on_exit(self) -> None:
        if self.process is not None and getattr(self.process, "returncode", None) is None:
            try:
                self.process.kill()
            except ProcessLookupError:
                pass
            except Exception:
                LOGGER.exception("Failed to terminate tactical server during process exit")

    def _probe(self, endpoint: str) -> bool:
        try:
            if self._probe_override is not None:
                advertised = self._probe_override(endpoint)
                if isinstance(advertised, bool):
                    return False
            else:
                with urlopen(endpoint + "/models", timeout=1.0) as response:
                    if not 200 <= int(response.status) < 300:
                        return False
                    advertised = json.loads(response.read().decode("utf-8"))
            rows = advertised.get("data", []) if isinstance(advertised, dict) else advertised
            served = {str(row.get("id", "")).casefold().rstrip("/")
                      for row in rows if isinstance(row, dict)}
            return self.expected_model.casefold().rstrip("/") in served
        except Exception as exc:
            self._report_probe_error(f"{type(exc).__name__}: {exc}")
            return False

    def _report_probe_error(self, reason: str) -> None:
        if reason == self.last_probe_error:
            return
        self.last_probe_error = reason
        LOGGER.warning("Tactical server probe failed for %s: %s", self.endpoint, reason)

    async def ensure_ready(self) -> str:
        if await asyncio.to_thread(self._probe, self.endpoint):
            self.ownership = "preexisting_endpoint"
            return self.ownership
        parsed = urlsplit(self.endpoint)
        host, port = parsed.hostname or "127.0.0.1", parsed.port or (443 if parsed.scheme == "https" else 80)
        command = ["-m", "tools.serve_model", "--model", self.profile_name,
                   "--host", host, "--port", str(port), "--dtype", self.precision]
        self.command = (self.interpreter, *command)
        if self.log_path is not None:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            self.log_handle = self.log_path.open("ab")
        spawn = self._spawn_override or asyncio.create_subprocess_exec
        kwargs = {"stdout": self.log_handle or asyncio.subprocess.DEVNULL,
                  "stderr": self.log_handle or asyncio.subprocess.STDOUT}
        # SGLang and JIT helpers (notably ninja) are installed beside the
        # selected isolated interpreter.  Keep them discoverable even when the
        # benchmark itself runs from a different Python environment.
        env = dict(os.environ)
        # Preserve the configured venv path even when its python executable is
        # a symlink to a system interpreter outside that venv.
        interpreter_bin = os.path.dirname(os.path.abspath(os.path.expanduser(self.interpreter)))
        env["PATH"] = interpreter_bin + os.pathsep + env.get("PATH", "")
        # This profile is explicitly local inference. Hugging Face resolution
        # must use the existing cache and fail locally when files are absent;
        # it must never turn a benchmark inference into a Hub request.
        env.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                    "HF_DATASETS_OFFLINE": "1", "HF_HUB_DISABLE_TELEMETRY": "1"})
        kwargs["env"] = env
        self.process = await spawn(self.interpreter, *command, **kwargs)
        self.ownership = "managed_local"
        deadline = time.monotonic() + self.startup_timeout_s
        while time.monotonic() < deadline:
            if getattr(self.process, "returncode", None) is not None:
                raise RuntimeError(f"tactical SGLang server exited during startup ({self.process.returncode})")
            if await asyncio.to_thread(self._probe, self.endpoint):
                return self.ownership
            await asyncio.sleep(.5)
        await self.close()
        raise TimeoutError(f"tactical SGLang server did not become ready in {self.startup_timeout_s:g}s")

    async def close(self) -> None:
        try:
            atexit.unregister(self._exit_callback)
        except ValueError:
            pass  # The callback was already unregistered by an earlier close.
        except Exception:
            LOGGER.exception("Could not unregister tactical server exit cleanup callback")
        process, self.process = self.process, None
        if process is not None and getattr(process, "returncode", None) is None:
            process.terminate()
            try:
                await asyncio.wait_for(process.wait(), timeout=5.0)
            except TimeoutError:
                process.kill()
                await process.wait()
        if self.log_handle is not None:
            self.log_handle.close()
            self.log_handle = None


class TacticalWorker:
    """One in-flight request and a latest-only replaceable pending request."""
    def __init__(self, config: TacticalConfig, client: TacticalHTTPClient | None = None):
        self.config = config
        self.client = client or TacticalHTTPClient(config)
        self.recommendation: TacticalRecommendation | None = None
        self.metrics: dict[str, Any] = {
            "requests": 0, "valid": 0, "invalid": 0, "expired": 0,
            "abstained": 0, "errors": 0, "latency_s": [], "superseded": 0,
            "submitted": 0, "skipped": 0, "health_checks": 0, "recoveries": 0,
            "text_input_tokens": 0, "image_tokens": 0, "image_tokens_available": False,
            "output_tokens": 0, "recommendation_age_s": [],
            "reported_input_tokens": 0,
            "cpu_agreement": 0, "accepted": 0, "selected": 0, "dispatched": 0, "events": [],
            "recommendation_event_count": 0, "selection_event_count": 0,
            "dispatch_event_count": 0,
            "event_sink_errors": 0, "last_event_sink_error": None,
        }
        self._task: asyncio.Task | None = None
        self._latest_pending: tuple[Any, ...] | None = None
        self._closed = False
        self._generation = 0
        self._consumed: set[str] = set()
        self._last_frame_encoded: tuple[str, int, tuple[tuple[str, str], ...]] | None = None
        self.available = bool(config.enabled)
        self.unavailable_reason: str | None = None
        self._health_check_after_s = 0.0
        self._recorded_request_ids: set[str] = set()
        self._recorded_response_ids: set[str] = set()
        self.event_sink: Callable[[str, dict[str, Any]], Any] | None = None
        self.metrics["event_sink_errors"] = 0
        self.metrics["last_event_sink_error"] = None

    def _emit_event(self, kind: str, record: dict[str, Any]) -> None:
        if self.event_sink is None:
            return
        try:
            self.event_sink(kind, dict(record))
        except Exception as exc:
            # Instrumentation must not interrupt autonomous CPU gameplay.
            error = f"{type(exc).__name__}: {exc}"
            self.metrics["event_sink_errors"] = int(self.metrics.get("event_sink_errors", 0)) + 1
            self.metrics["last_event_sink_error"] = error
            LOGGER.error("Tactical event sink failed while emitting %s: %s", kind, error,
                         exc_info=True)
            return

    def set_available(self, available: bool, reason: str | None = None) -> None:
        self.available = bool(available)
        self.unavailable_reason = None if available else (reason or "endpoint unavailable")
        self._health_check_after_s = time.monotonic() + (0.0 if available else 0.25)

    async def warmup(self) -> dict[str, Any]:
        """Warm the already-running local/external endpoint before timed gameplay."""
        started = time.monotonic()
        image_data_url, _ = await asyncio.to_thread(encode_tactical_image,
            Image.new("RGB", (32, 32), "black"), max_size=self.config.max_image_size)
        prompt = ("Goal: warmup.\nActions:\n0 abstain" if self.config.response_mode == "numeric"
                  else "Goal: warmup.\nNo useful action is needed.")
        text, _ = await asyncio.to_thread(self.client.request, text=prompt,
            image_data_url=image_data_url, candidate_count=0, candidate_ids=(),
            response_mode=self.config.response_mode)
        if self.config.response_mode == "numeric":
            parse_tactical_alias(text, 0)
            response_kind = "abstain"
        else:
            # Warm-up only checks transport and schema validity. The response is
            # discarded and cannot reach arbitration or the input executor.
            parsed = parse_tactical_response(text, set(), mode="structured")
            response_kind = str(parsed["kind"])
        return {"latency_s": time.monotonic() - started, "response": text.strip(),
                "response_kind": response_kind}

    def reset_episode(self, episode_id: str | None = None) -> None:
        if self._task is not None and not self._task.done():
            raise RuntimeError("finish tactical episode before resetting its worker")
        self._generation += 1
        self._latest_pending = None
        self.recommendation = None
        self._consumed.clear()
        self._last_frame_encoded = None
        self._recorded_request_ids.clear()
        self._recorded_response_ids.clear()
        # Endpoint availability is process-level state and must survive the
        # harness's sequential per-game episode resets.
        self.metrics = {
            "requests": 0, "valid": 0, "invalid": 0, "expired": 0,
            "abstained": 0, "errors": 0, "latency_s": [], "superseded": 0,
            "submitted": 0, "skipped": 0, "health_checks": 0, "recoveries": 0,
            "text_input_tokens": 0, "image_tokens": 0, "image_tokens_available": False,
            "output_tokens": 0, "recommendation_age_s": [],
            "reported_input_tokens": 0,
            "cpu_agreement": 0, "accepted": 0, "selected": 0, "dispatched": 0,
            "events": [],
            "recommendation_event_count": 0, "selection_event_count": 0,
            "dispatch_event_count": 0,
            "event_sink_errors": 0, "last_event_sink_error": None,
        }

    def submit(self, observation: Any, *, objective: str, objective_id: str | None = None,
               guidance: str = "",
               controls: str = "",
               mechanics: tuple[str, ...] = (), player: str | None = None,
               targets: tuple[str, ...] = (), threats: tuple[str, ...] = (),
               obstacles: tuple[str, ...] = (),
               spatial_context: str = "",
               recent: tuple[str, ...] = (),
               candidates: tuple[tuple[Any, ...], ...],
               cpu_candidate_id: str | None = None, scene_id: str = "",
               entities: tuple[Mapping[str, Any], ...] = (),
               ui_regions: tuple[tuple[float, float, float, float, str], ...] = (),
               previous_image: Any | None = None,
               allow_mouse: bool = True) -> None:
        if self._closed or not self.config.enabled or observation.visual_frame is None:
            return
        limited = candidates[:self.config.max_candidates]
        aliases = tuple((index + 1, str(item[0])) for index, item in enumerate(limited))
        actions = tuple((index + 1, MappingProxyType(dict(item[1])))
                        for index, item in enumerate(limited))
        tactical_candidates = tuple((alias, dict(action), item[2] if len(item) > 2 else None)
            for (alias, _candidate_id), (_action_alias, action), item in
            zip(aliases, actions, limited))
        text = build_tactical_context(objective=objective, guidance=guidance,
            controls=controls,
            mechanics=mechanics[:self.config.max_mechanics], player=player,
            targets=targets, threats=threats, obstacles=obstacles,
            spatial_context=spatial_context,
            recent=recent[:self.config.max_recent_actions],
            candidates=tactical_candidates)
        if self.config.response_mode == "structured":
            text += "\nSpatial x/y are normalized to the full screenshot, including cropped views."
        frame = observation.visual_frame
        request_id = uuid.uuid4().hex
        if self._latest_pending is not None:
            old = self._latest_pending
            self.metrics["superseded"] = int(self.metrics.get("superseded", 0)) + 1
            self._emit_event("tactical.request.skipped", {
                "request_id": old[1], "episode_id": old[2], "observation_id": old[3],
                "source_frame_id": old[4], "source_capture_s": old[5],
                "state": "skipped", "reason": "superseded_by_newer_frame"})
        self._latest_pending = (self._generation, request_id, observation.episode_id,
            observation.observation_id, frame.frame_id, frame.captured_at_monotonic_s,
            bool(frame.timestamp_uncertain), str(scene_id), str(objective_id or objective), text,
            tuple((alias, candidate_id, action) for (alias, candidate_id), (_, action)
                  in zip(aliases, actions)), frame, cpu_candidate_id,
            tuple(dict(item) for item in entities), tuple(ui_regions), previous_image,
            bool(allow_mouse),
            time.monotonic())
        # Keep a completed answer available until the harness arbitrates it.
        # The normal TTL, episode/scene/objective checks and candidate lookup in
        # take_valid() decide whether it is still applicable. Clearing here
        # creates a race when inference completes between take_valid() and this
        # new request submission: the just-completed recommendation is lost.
        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._run_pending())

    async def _run_pending(self) -> None:
        while self._latest_pending is not None and not self._closed:
            item = self._latest_pending
            self._latest_pending = None
            (generation, request_id, episode_id, observation_id, frame_id, capture_s,
             timestamp_uncertain, scene_id, objective, text, mapping, frame, cpu_id,
             entities, ui_regions, previous_image, allow_mouse, queued_at) = item
            started = time.monotonic()
            recovery_pending = False
            http_task: asyncio.Task | None = None
            response: str | None = None
            event_record = {
                "request_id": request_id, "state": "sent", "episode_id": episode_id,
                "request_type": "tactical", "functional_group": "G3",
                "observation_id": observation_id, "source_frame_id": frame_id,
                "source_capture_s": capture_s, "scene_id": scene_id,
                "queued_at_s": queued_at,
                "frame_available_age_s": max(0.0, queued_at - float(capture_s)),
                # The static prompt is defined once by the tactical protocol;
                # traces retain its version rather than copying it per request.
                "objective_id": objective, "prompt_version": "tactical-v1",
                "user_prompt": text,
                "candidate_mapping": [{"alias": alias, "candidate_id": candidate_id,
                    "action": dict(action)} for alias, candidate_id, action in mapping],
            }
            try:
                if not self.available:
                    if time.monotonic() < self._health_check_after_s:
                        self.metrics["skipped"] += 1
                        self._emit_event("tactical.request.skipped", {
                            **event_record, "state": "skipped",
                            "reason": self.unavailable_reason or "health_check_cooldown"})
                        continue
                    health_check = getattr(self.client, "health_check", None)
                    health_started = time.monotonic()
                    self.metrics["health_checks"] += 1
                    healthy = (await asyncio.to_thread(health_check, 1.0)
                               if callable(health_check) else False)
                    self._health_check_after_s = time.monotonic() + 1.0
                    self._emit_event("tactical.health_check", {
                        "episode_id": episode_id, "request_id": request_id,
                        "state": "healthy" if healthy else "unavailable",
                        "latency_s": time.monotonic() - health_started})
                    if not healthy:
                        self.metrics["skipped"] += 1
                        self._emit_event("tactical.request.skipped", {
                            **event_record, "state": "skipped",
                            "reason": self.unavailable_reason or "endpoint_unavailable"})
                        continue
                    recovery_pending = True
                    self.set_available(True)
                cached = self._last_frame_encoded
                preprocess_started = time.monotonic()
                if cached is None or cached[0] != episode_id or cached[1] != frame_id:
                    def prepare_image() -> tuple[tuple[str, str], ...]:
                        if self.config.adaptive_visual_input:
                            views = list(build_tactical_views(frame.rgb_image(),
                                max_size=self.config.max_image_size, entities=entities,
                                ui_regions=ui_regions, max_crops=self.config.max_visual_crops))
                            if previous_image is not None and len(views) < self.config.max_visual_crops + 1:
                                try:
                                    old = (previous_image.copy() if isinstance(previous_image, Image.Image)
                                           else Image.open(previous_image).convert("RGB"))
                                    old_url, _ = encode_tactical_image(old,
                                        max_size=self.config.max_image_size)
                                    views.append(("previous frame for motion comparison", old_url))
                                except (OSError, ValueError):
                                    pass
                            return tuple(views)
                        data_url, _ = encode_tactical_image(frame.rgb_image(),
                            max_size=self.config.max_image_size)
                        return (("overview", data_url),)
                    image_views = await asyncio.to_thread(prepare_image)
                    self._last_frame_encoded = (episode_id, frame_id, image_views)
                else:
                    image_views = cached[2]
                preprocess_done = time.monotonic()
                self.metrics.setdefault("preprocessing_s", []).append(preprocess_done - preprocess_started)
                event_record.update({
                    "adaptive_visual_input": bool(self.config.adaptive_visual_input),
                    "visual_view_count": len(image_views),
                    "crop_count": sum(label != "overview" and
                                      not label.casefold().startswith("previous frame")
                                      for label, _ in image_views),
                    "visual_view_labels": [label for label, _ in image_views],
                    "max_image_size": list(self.config.max_image_size),
                })
                self.metrics.setdefault("visual_view_counts", {})
                for label, _ in image_views:
                    view_key = "overview" if label == "overview" else "crop"
                    self.metrics["visual_view_counts"][view_key] = int(
                        self.metrics["visual_view_counts"].get(view_key, 0)) + 1
                event_record["preprocessing_started_at_s"] = preprocess_started
                event_record["preprocessing_completed_at_s"] = preprocess_done
                if request_id not in self._recorded_request_ids:
                    self._recorded_request_ids.add(request_id)
                    event_record["state"] = "submitted"
                    event_record["inference_submitted_at_s"] = time.monotonic()
                    self.metrics["submitted"] += 1
                    self.metrics["events"].append(event_record)
                    if len(self.metrics["events"]) > 64:
                        del self.metrics["events"][:-64]
                    self._emit_event("tactical.request", event_record)
                inference_started = time.monotonic()
                event_record["inference_started_at_s"] = inference_started
                http_task = asyncio.create_task(asyncio.to_thread(
                    self.client.request, text=text,
                    image_views=image_views, image_data_url=image_views[0][1] if image_views else None,
                    candidate_count=len(mapping),
                    candidate_ids=tuple(str(alias) for alias, _, _ in mapping),
                    response_mode=self.config.response_mode,
                    allow_mouse=allow_mouse,
                    deadline_monotonic_s=inference_started + self.config.timeout_s))
                try:
                    response, usage = await asyncio.wait_for(asyncio.shield(http_task),
                        timeout=self.config.timeout_s + .25)
                except TimeoutError:
                    # Keep the one-request invariant until the bounded HTTP call
                    # itself has returned, even though the asyncio wait timed out.
                    try:
                        await http_task
                    except Exception as late_exc:
                        event_record["late_http_error"] = f"{type(late_exc).__name__}: {late_exc}"[:300]
                        LOGGER.error("Tactical request %s failed while draining after timeout: %s",
                                     request_id, event_record["late_http_error"], exc_info=True)
                    raise
                event_record["raw_response"] = str(response)[:4000]
                parsed = parse_tactical_response(response,
                    {str(alias) for alias, _, _ in mapping},
                    mode=self.config.response_mode, allow_mouse=allow_mouse)
                alias = int(parsed.get("alias", parsed.get("id", 0)
                    if parsed.get("kind") == "candidate" else 0))
                completed = time.monotonic()
                event_record["inference_completed_at_s"] = completed
                self.metrics.setdefault("inference_latency_s", []).append(completed-inference_started)
                if generation != self._generation:
                    continue
                if recovery_pending:
                    self.metrics["recoveries"] += 1
                    self._emit_event("tactical.endpoint_recovered", {
                        "episode_id": episode_id, "request_id": request_id,
                        "state": "inference_succeeded"})
                if parsed.get("kind") == "candidate" and self.config.response_mode == "structured":
                    candidate_id = next((cid for a, cid, _ in mapping
                                         if str(a) == str(parsed["id"])), None)
                else:
                    candidate_id = next((cid for candidate_alias, cid, _ in mapping
                                         if candidate_alias == alias), None)
                action = next((dict(candidate_action) for candidate_alias, _, candidate_action in mapping
                               if candidate_alias == alias), None)
                if parsed.get("kind") == "action":
                    action = dict(parsed["action"])
                if parsed.get("kind") == "abstain" or alias == 0 and parsed.get("kind") == "candidate":
                    self.metrics["abstained"] += 1
                if alias and timestamp_uncertain:
                    # Recommendation can still be considered for immediate control, but causal
                    # learning must not claim a precise source/action interval.
                    pass
                details = usage.get("prompt_tokens_details") or usage.get("input_tokens_details") or {}
                image_tokens = details.get("image_tokens")
                self.metrics["requests"] += 1
                self.metrics["valid"] += 1
                self.metrics["latency_s"].append(completed - started)
                self.metrics.setdefault("capture_to_completion_s", []).append(
                    max(0.0, completed - float(capture_s)))
                self.metrics.setdefault("queue_wait_s", []).append(max(0.0, started - queued_at))
                input_tokens = int(usage.get("prompt_tokens", usage.get("input_tokens", 0)) or 0)
                if image_tokens is not None:
                    self.metrics["text_input_tokens"] += max(0, input_tokens - int(image_tokens))
                self.metrics.setdefault("reported_input_tokens", 0)
                self.metrics["reported_input_tokens"] += input_tokens
                self.metrics["output_tokens"] += int(usage.get("completion_tokens", usage.get("output_tokens", 0)) or 0)
                if image_tokens is not None:
                    self.metrics["image_tokens"] += int(image_tokens)
                    self.metrics["image_tokens_available"] = True
                if parsed.get("kind") == "abstain":
                    self.metrics.setdefault("abstention_reasons", {})
                    reason = str(parsed.get("reason") or "model_uncertain")
                    self.metrics["abstention_reasons"][reason] = self.metrics["abstention_reasons"].get(reason, 0) + 1
                self.recommendation = TacticalRecommendation(request_id, str(episode_id),
                    int(frame_id), float(capture_s), str(scene_id), str(objective),
                    candidate_id, action, alias,
                    float(capture_s) + self.config.recommendation_ttl_s, completed,
                    completed - started, dict(usage), tuple((a, cid) for a, cid, _ in mapping),
                    str(parsed.get("kind", "candidate")),
                    MappingProxyType(dict(parsed)) if parsed.get("kind") != "candidate" else None,
                    parsed.get("reason"), parsed.get("entity_id"),
                    tuple(MappingProxyType(dict(item)) for item in parsed.get("findings", ())),
                    parsed.get("behavior"), parsed.get("target_id"),
                    parsed.get("expected_effect"))
                if candidate_id and candidate_id == cpu_id:
                    self.metrics["cpu_agreement"] += 1
                event_record.update({
                    "state": "completed", "response": response, "selected_alias": alias,
                    "candidate_id": candidate_id, "latency_s": completed - started,
                    "usage": usage, "validation": "valid",
                    "image_tokens": image_tokens,
                    "context_management": usage.get("_gca_context"),
                    "decision": parsed,
                })
                if request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    event_record["state"] = "completed"
                    self._emit_event("tactical.response", event_record)
            except asyncio.CancelledError:
                if http_task is not None and not http_task.done():
                    try:
                        await asyncio.shield(http_task)
                    except asyncio.CancelledError:
                        pass  # The worker cancellation is the expected terminal signal.
                    except Exception as late_exc:
                        event_record["late_http_error"] = f"{type(late_exc).__name__}: {late_exc}"[:300]
                        LOGGER.error("Tactical request %s failed while draining cancelled work: %s",
                                     request_id, event_record["late_http_error"], exc_info=True)
                if request_id in self._recorded_request_ids and request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    self._emit_event("tactical.response", {**event_record, "state": "cancelled",
                        "error": "tactical worker cancelled"})
                return
            except Exception as exc:
                if generation != self._generation:
                    continue
                # A returned but malformed model response is a validation
                # failure, not evidence that the inference endpoint is down.
                # Keep the endpoint available and continue with CPU arbitration;
                # transport failures (no response object) still trigger the
                # normal health-check backoff.
                if response is None:
                    self.set_available(False, f"{type(exc).__name__}: {exc}"[:300])
                self.metrics["requests"] += 1
                self.metrics["errors"] += 1
                self.metrics["invalid"] += 1
                self.metrics.setdefault("error_details", []).append({
                    "request_id": request_id, "error": f"{type(exc).__name__}: {exc}"[:300],
                    **({"inference_attempts": [dict(row) for row in exc.attempts]}
                       if isinstance(exc, TacticalResponseTruncatedError) else {}),
                    **({"raw_response": str(response)[:4000]} if response is not None else {})})
                event_record.update({"state": "failed",
                    "error": f"{type(exc).__name__}: {exc}"[:300],
                    "request_type": "tactical",
                    "functional_group": "G3",
                    **({"inference_attempts": [dict(row) for row in exc.attempts]}
                       if isinstance(exc, TacticalResponseTruncatedError) else {}),
                    "context_management": (exc.estimate.as_dict()
                        if isinstance(exc, ContextOverflowError) else None),
                    **({"raw_response": str(response)[:4000]} if response is not None else {}),
                    "latency_s": time.monotonic() - started})
                if request_id in self._recorded_request_ids and request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    self._emit_event("tactical.response", event_record)
                elif request_id not in self._recorded_request_ids:
                    self.metrics["skipped"] += 1
                    self._emit_event("tactical.request.skipped", {**event_record,
                        "state": "skipped", "reason": "image_preparation_failed"})

    def take_valid(self, observation: Any, *, scene_id: str, objective: str,
                   current_candidates: tuple[dict[str, Any], ...],
                   now_s: float | None = None) -> TacticalRecommendation | None:
        rec = self.recommendation
        now = time.monotonic() if now_s is None else now_s
        if rec is None or rec.request_id in self._consumed:
            return None
        age = now - rec.source_capture_s
        self.metrics["recommendation_age_s"].append(age)
        self.metrics.setdefault("capture_to_arbitration_s", []).append(max(0.0, age))
        self.metrics.setdefault("arbitration_at_s", []).append(now)
        if age < 0 or now > rec.expires_at_s:
            self.metrics["expired"] += 1
            self._consumed.add(rec.request_id)
            return None
        if (rec.episode_id != observation.episode_id or rec.frame_id is None or
                rec.scene_id != str(scene_id) or rec.objective_id != str(objective) or
                observation.visual_frame is None):
            self.metrics["invalid"] += 1
            self._consumed.add(rec.request_id)
            return None
        if rec.kind == "abstain":
            self._consumed.add(rec.request_id)
            self.metrics.setdefault("abstentions_delivered", 0)
            self.metrics["abstentions_delivered"] += 1
            return rec
        if rec.candidate_id is None and (rec.action is None or rec.kind not in {"action", "target", "move", "entity"}):
            self._consumed.add(rec.request_id)
            self.metrics["invalid"] += 1
            return None
        if rec.candidate_id is None:
            self._consumed.add(rec.request_id)
            self.metrics["accepted"] += 1
            return rec
        current = next((item for item in current_candidates if item.get("id") == rec.candidate_id), None)
        if current is None:
            self.metrics["invalid"] += 1
            self._consumed.add(rec.request_id)
            return None
        self._consumed.add(rec.request_id)
        self.metrics["accepted"] += 1
        return replace(rec, action=MappingProxyType(dict(current["action"])))

    async def finish_episode(self) -> None:
        """Drain the in-flight HTTP request before its trace sink can be replaced."""
        pending, self._latest_pending = self._latest_pending, None
        if pending is not None:
            _generation, request_id, episode_id, observation_id, frame_id, capture_s, *_ = pending
            self.metrics["skipped"] += 1
            self._emit_event("tactical.request.skipped", {
                "request_id": request_id, "episode_id": episode_id,
                "observation_id": observation_id, "source_frame_id": frame_id,
                "source_capture_s": capture_s, "state": "skipped",
                "reason": "episode_finished_before_submission"})
        if self._task is not None and not self._task.done():
            try:
                await asyncio.wait_for(asyncio.shield(self._task),
                    timeout=self.config.timeout_s + 2.0)
            except TimeoutError:
                # The HTTP client has its own bounded socket timeout. Keep the task
                # owned by this episode until its worker thread returns.
                await asyncio.shield(self._task)
        self._generation += 1
        self._task = None

    async def close(self) -> None:
        self._closed = True
        await self.finish_episode()
        self.client.close()

