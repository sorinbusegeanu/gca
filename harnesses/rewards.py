"""Public-observation progress indicators and objective-aligned reward events.

This module intentionally has no benchmark/evaluator imports. It accepts only
agent-visible screenshots, objective claims, and physical execution records.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import math
import re
import shutil
import subprocess
import time
from collections import deque
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Literal

from PIL import Image, ImageChops, ImageStat

from harnesses.cpu.perception import (OBSERVATION_IMAGE_CACHE, color_mask,
    connected_components, fill_length, foreground_occupancy, subtract_background)


IndicatorCategory = Literal["score", "resource", "health", "progress", "objective",
                           "penalty", "terminal", "other"]
ValueType = Literal["numeric", "boolean", "categorical", "proportional", "count",
                    "spatial", "event"]
ExtractionMethod = Literal["numeric_ocr", "visual_template", "color_fill",
                           "connected_components", "region_change", "spatial_measurement"]
RewardDirection = Literal["increase", "decrease", "target", "target_range",
                          "state_transition", "event_occurrence"]
Classification = Literal["beneficial", "detrimental", "neutral", "uncertain"]

_CATEGORIES = {"score", "resource", "health", "progress", "objective", "penalty", "terminal", "other"}
_VALUE_TYPES = {"numeric", "boolean", "categorical", "proportional", "count", "spatial", "event"}
_METHODS = {"numeric_ocr", "visual_template", "color_fill", "connected_components",
            "region_change", "spatial_measurement"}
_DIRECTIONS = {"increase", "decrease", "target", "target_range", "state_transition", "event_occurrence"}
_IMPORTANCE = {"critical": 1.0, "high": .8, "medium": .55, "low": .3}

INDICATOR_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "indicator_id": {"type": "string", "minLength": 1, "maxLength": 64},
        "objective_id": {"type": "string", "minLength": 1, "maxLength": 64},
        "label": {"type": "string", "minLength": 1, "maxLength": 80},
        "category": {"type": "string", "enum": sorted(_CATEGORIES)},
        "value_type": {"type": "string", "enum": sorted(_VALUE_TYPES)},
        "region": {"type": "array", "minItems": 4, "maxItems": 4,
            "items": {"type": "number", "minimum": 0, "maximum": 1}},
        "extraction_method": {"type": "string", "enum": sorted(_METHODS)},
        "reward_direction": {"type": "string", "enum": sorted(_DIRECTIONS)},
        "importance": {"type": "number", "minimum": 0, "maximum": 1},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "applicability": {"type": "string", "maxLength": 120},
        "evidence": {"type": "string", "maxLength": 240},
        "target_value": {"anyOf": [
            {"type": "number"}, {"type": "string"}, {"type": "boolean"},
            {"type": "null"},
            {"type": "array", "minItems": 2, "maxItems": 4,
             "items": {"type": "number"}},
            {"type": "object", "additionalProperties": False,
             "properties": {"x": {"type": "number", "minimum": 0, "maximum": 1},
                            "y": {"type": "number", "minimum": 0, "maximum": 1}},
             "required": ["x", "y"]},
        ]},
        "target_range": {"type": ["array", "null"], "minItems": 2, "maxItems": 2,
            "items": {"type": "number"}},
        "expected_min": {"type": ["number", "null"]},
        "expected_max": {"type": ["number", "null"]},
        "max_effect_delay_s": {"type": "number", "minimum": 0, "maximum": 30},
        "extraction_parameters": {"type": "object", "additionalProperties": False,
            "properties": {
                "attribution_mode": {"type": "string", "enum": ["action_dependent", "passive", "mixed", "delayed_action", "held_input"]},
                "expected_action_ids": {"type": "array", "maxItems": 16, "items": {"type": "string"}},
                "expected_action_kinds": {"type": "array", "maxItems": 16, "items": {"type": "string"}},
                "numeric_format": {"type": "string", "enum": ["auto", "integer", "decimal", "percentage", "ratio"]},
                "foreground_ranges": {"type": "array", "maxItems": 8, "items": {"type": "object", "additionalProperties": False,
                    "properties": {"lower": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "number", "minimum": 0, "maximum": 255}},
                                   "upper": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "number", "minimum": 0, "maximum": 255}}}, "required": ["lower", "upper"]}},
                "background_ranges": {"type": "array", "maxItems": 8, "items": {"type": "object", "additionalProperties": False,
                    "properties": {"lower": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "number", "minimum": 0, "maximum": 255}},
                                   "upper": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "number", "minimum": 0, "maximum": 255}}}, "required": ["lower", "upper"]}},
                "foreground_gray_range": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number", "minimum": 0, "maximum": 255}},
                "color_space": {"type": "string", "enum": ["RGB", "HSV"]},
                "orientation": {"type": "string", "enum": ["horizontal", "vertical"]},
                "fill_direction": {"type": "string", "enum": ["left", "right", "top", "bottom"]},
                "measurement_mode": {"type": "string", "enum": ["contiguous_fill", "foreground_occupancy"]},
                "tolerance": {"type": "integer", "minimum": 0, "maximum": 255},
                "min_area": {"type": "number", "minimum": 0}, "threshold": {"type": "number", "minimum": 0, "maximum": 1},
                "scale": {"type": "number", "minimum": 0}, "psm": {"type": "integer", "minimum": 0, "maximum": 13},
                "channel": {"type": "string"}, "delayed_effect_window_s": {"type": "number", "minimum": 0, "maximum": 30},
                "value_tolerance": {"type": "number", "minimum": 0},
                "transition_polarity": {"type": "string", "enum": ["beneficial", "detrimental"]},
                "event_polarity": {"type": "string", "enum": ["beneficial", "detrimental", "neutral"]},
                "event_appearance_polarity": {"type": "string", "enum": ["beneficial", "detrimental", "neutral"]},
                "event_disappearance_polarity": {"type": "string", "enum": ["beneficial", "detrimental", "neutral"]},
                "present_value": {"anyOf": [{"type": "number"}, {"type": "string"}, {"type": "boolean"}, {"type": "null"}]},
                "absence_value": {"anyOf": [{"type": "number"}, {"type": "string"}, {"type": "boolean"}, {"type": "null"}]},
                "event_value": {"anyOf": [{"type": "number"}, {"type": "string"}, {"type": "boolean"}, {"type": "null"}]},
                "objective_transition": {"type": "object", "additionalProperties": False,
                    "properties": {"kind": {"type": "string", "enum": ["appearance", "disappearance", "state_change"]},
                                   "polarity": {"type": "string", "enum": ["beneficial", "detrimental"]},
                                   "threshold": {"type": "number", "minimum": 0, "maximum": 1},
                                   "min_delta": {"type": "number", "minimum": 0, "maximum": 1}},
                    "required": ["kind", "polarity"]},
            }, "required": []},
        "applicability_conditions": {"type": "object", "additionalProperties": False,
            "properties": {
                "lifecycle_states": {"type": "array", "maxItems": 10, "items": {"type": "string", "enum": ["unknown", "uncertain", "title", "overlay", "loading", "active", "failure", "success", "recovery", "recovery_exhausted"]}},
                "required_anchors": {"type": "array", "maxItems": 12, "items": {"type": "string"}},
                "any_anchors": {"type": "array", "maxItems": 12, "items": {"type": "string"}},
                "uncertain_state_anchors": {"type": "array", "maxItems": 12, "items": {"type": "string"}},
                "scene_ids": {"type": "array", "maxItems": 12, "items": {"type": "string"}},
                "objective_ids": {"type": "array", "maxItems": 12, "items": {"type": "string"}},
            }, "required": []},
        "revision": {"type": "integer", "minimum": 1},
    },
    "required": ["indicator_id", "objective_id", "label", "category", "value_type",
        "region", "extraction_method", "reward_direction", "importance", "confidence",
        "applicability", "evidence"],
}


@dataclass(frozen=True, slots=True)
class ProgressIndicator:
    indicator_id: str
    objective_id: str
    label: str
    category: IndicatorCategory
    value_type: ValueType
    region: tuple[float, float, float, float]
    extraction_method: ExtractionMethod
    reward_direction: RewardDirection
    importance: float
    confidence: float
    applicability: str
    evidence: str
    source_observation_id: str
    screenshot_provenance: str
    target_value: Any = None
    target_range: tuple[float, float] | None = None
    expected_min: float | None = None
    expected_max: float | None = None
    max_effect_delay_s: float = 0.0
    extraction_parameters: dict[str, Any] = field(default_factory=dict)
    applicability_conditions: dict[str, Any] = field(default_factory=dict)
    revision: int = 1

    @classmethod
    def from_mapping(cls, raw: Any, *, observation_id: str,
                     screenshot_path: str) -> "ProgressIndicator":
        if not isinstance(raw, dict):
            raise ValueError("indicator must be an object")
        required = {"indicator_id", "objective_id", "label", "category", "value_type",
                    "region", "extraction_method", "reward_direction", "importance",
                    "confidence", "applicability", "evidence"}
        if required - set(raw) or set(raw) - required - {
                "target_value", "target_range", "expected_min", "expected_max",
                "max_effect_delay_s", "extraction_parameters", "applicability_conditions", "revision"}:
            raise ValueError("indicator fields do not match the supported contract")
        def short(name: str, limit: int, *, optional: bool = False) -> str:
            value = raw.get(name)
            if optional and value is None:
                return ""
            if not isinstance(value, str) or not value.strip() or len(value) > limit:
                raise ValueError(f"{name} must be a nonempty string of at most {limit} characters")
            return value.strip()
        region = raw["region"]
        if (not isinstance(region, (list, tuple)) or len(region) != 4 or
                any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
                    for v in region)):
            raise ValueError("region must contain four finite normalized values")
        x, y, w, h = map(float, region)
        if not (0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 and 0 < h <= 1 and x + w <= 1 and y + h <= 1):
            raise ValueError("region must be nonempty and inside the normalized screenshot")
        category, value_type = raw["category"], raw["value_type"]
        method, direction = raw["extraction_method"], raw["reward_direction"]
        if category not in _CATEGORIES or value_type not in _VALUE_TYPES or method not in _METHODS or direction not in _DIRECTIONS:
            raise ValueError("indicator category, value type, extraction method, or reward direction is invalid")
        compatibility = {
            "numeric_ocr": {"numeric", "proportional", "count"},
            "color_fill": {"proportional", "numeric"},
            "connected_components": {"count"},
            "spatial_measurement": {"spatial"},
            "region_change": {"event", "boolean", "proportional"},
            "visual_template": {"boolean", "categorical", "proportional", "event"},
        }
        if value_type not in compatibility[method]:
            raise ValueError(f"unsupported extraction combination: {method} cannot extract {value_type}")
        numeric_types = {"numeric", "proportional", "count"}
        if direction in {"increase", "decrease", "target_range"} and value_type not in numeric_types:
            raise ValueError(f"{direction} reward semantics require a numeric, proportional, or count indicator")
        if direction == "target_range" and value_type not in {"numeric", "proportional"}:
            raise ValueError("target_range semantics require numeric or proportional values")
        if direction == "target" and value_type not in {"numeric", "proportional", "spatial"}:
            raise ValueError("target semantics require numeric or spatial values")
        if direction == "event_occurrence" and value_type not in {"event", "boolean", "categorical"}:
            raise ValueError("event_occurrence semantics require event, boolean, or categorical values")
        if direction == "state_transition" and value_type not in {"boolean", "categorical", "event"}:
            raise ValueError("state_transition semantics require boolean, categorical, or event values")
        parameters = raw.get("extraction_parameters", {})
        conditions = raw.get("applicability_conditions", {})
        if not isinstance(parameters, dict) or not isinstance(conditions, dict):
            raise ValueError("extraction_parameters and applicability_conditions must be objects")
        parameters = dict(parameters)
        conditions = dict(conditions)
        attribution_mode = parameters.get("attribution_mode", "mixed")
        if attribution_mode not in {"action_dependent", "passive", "mixed", "delayed_action", "held_input"}:
            raise ValueError("attribution_mode must be action_dependent, passive, mixed, delayed_action, or held_input")
        for key in ("expected_action_ids", "expected_action_kinds"):
            values = parameters.get(key, [])
            if not isinstance(values, list) or any(not isinstance(value, str) or not value for value in values):
                raise ValueError(f"{key} must be a list of nonempty strings")
        if (attribution_mode in {"action_dependent", "delayed_action"} and
                not (parameters.get("expected_action_ids") or parameters.get("expected_action_kinds"))):
            raise ValueError(
                f"{attribution_mode} attribution requires expected_action_ids or expected_action_kinds")
        if method == "numeric_ocr" and parameters.get("numeric_format", "auto") not in {
                "auto", "integer", "decimal", "percentage", "ratio"}:
            raise ValueError("numeric_ocr numeric_format must be auto, integer, decimal, percentage, or ratio")
        if method == "color_fill":
            foreground = parameters.get("foreground_ranges")
            orientation = parameters.get("orientation", "horizontal")
            color_space = parameters.get("color_space", "RGB")
            fill_direction = parameters.get("fill_direction", "left" if orientation == "horizontal" else "top")
            mode = parameters.get("measurement_mode", "contiguous_fill")
            if foreground is not None and (not isinstance(foreground, list) or not foreground):
                raise ValueError("foreground_ranges must be a nonempty list")
            if (orientation not in {"horizontal", "vertical"} or color_space not in {"RGB", "HSV"} or
                    fill_direction not in {"left", "right", "top", "bottom"} or
                    (orientation == "horizontal") != (fill_direction in {"left", "right"}) or
                    mode not in {"contiguous_fill", "foreground_occupancy"}):
                raise ValueError("color_fill orientation or color_space is invalid")
        else:
            color_space = parameters.get("color_space", "RGB")
            fill_direction = parameters.get("fill_direction", "left")
            mode = parameters.get("measurement_mode", "contiguous_fill")
        if color_space not in {"RGB", "HSV"}:
            raise ValueError("color_space must be RGB or HSV")
        template_threshold = parameters.get("threshold", .8)
        if method == "visual_template" and (
                isinstance(template_threshold, bool) or
                not isinstance(template_threshold, (int, float)) or
                not math.isfinite(template_threshold) or
                not .75 <= template_threshold <= 1):
            raise ValueError("visual_template threshold must be in [0.75, 1]")
        tolerance = parameters.get("tolerance", 0)
        if isinstance(tolerance, bool) or not isinstance(tolerance, int) or not 0 <= tolerance <= 255:
            raise ValueError("color tolerance must be an integer in [0,255]")
        for name in ("foreground_ranges", "background_ranges"):
            ranges = parameters.get(name, [])
            if not isinstance(ranges, list):
                raise ValueError(f"{name} must be an array of color ranges")
            for row in ranges:
                if not isinstance(row, dict) or set(row) != {"lower", "upper"}:
                    raise ValueError(f"{name} entries require lower and upper bounds")
                lower, upper = row["lower"], row["upper"]
                if (not isinstance(lower, (list, tuple)) or not isinstance(upper, (list, tuple)) or
                    len(lower) != 3 or len(upper) != 3 or
                    any(isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 255
                        for v in (*lower, *upper))):
                    raise ValueError(f"{name} bounds require three channels in [0,255]")
                if any(lower[i] > upper[i] for i in (1, 2)) or (
                        color_space != "HSV" and lower[0] > upper[0]):
                    raise ValueError(f"{name} lower channel bounds exceed upper bounds")
        gray_range = parameters.get("foreground_gray_range")
        if gray_range is not None and (not isinstance(gray_range, (list, tuple)) or len(gray_range) != 2 or
                any(isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 255 for v in gray_range)
                or gray_range[0] > gray_range[1]):
            raise ValueError("foreground_gray_range must be an ordered pair in [0,255]")
        delayed_window = parameters.get("delayed_effect_window_s", 0.0)
        if isinstance(delayed_window, bool) or not isinstance(delayed_window, (int, float)) or not 0 <= delayed_window <= 30:
            raise ValueError("delayed_effect_window_s must be in [0,30]")
        value_tolerance = parameters.get("value_tolerance", 0.0)
        if isinstance(value_tolerance, bool) or not isinstance(value_tolerance, (int, float)) or not math.isfinite(value_tolerance) or value_tolerance < 0:
            raise ValueError("value_tolerance must be a non-negative finite number")
        transition = parameters.get("objective_transition")
        if transition is not None and (not isinstance(transition, dict) or
                transition.get("kind") not in {"appearance", "disappearance", "state_change"} or
                transition.get("polarity") not in {"beneficial", "detrimental"}):
            raise ValueError("objective_transition requires kind and beneficial/detrimental polarity")
        if transition is not None:
            for key, default in (("threshold", .25), ("min_delta", .25)):
                value = transition.get(key, default)
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
                    raise ValueError(f"objective_transition.{key} must be in [0,1]")
        def bounded(name: str, default: float, low: float, high: float) -> float:
            value = raw.get(name, default)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
                raise ValueError(f"{name} must be finite and in [{low}, {high}]")
            return float(value)
        target_range = raw.get("target_range")
        parsed_range = None
        if target_range is not None:
            if (not isinstance(target_range, (list, tuple)) or len(target_range) != 2 or
                    any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in target_range) or
                    float(target_range[0]) > float(target_range[1])):
                raise ValueError("target_range must be an ordered pair of finite numbers")
            parsed_range = (float(target_range[0]), float(target_range[1]))
        target_value = raw.get("target_value")
        if target_value is not None and not isinstance(target_value, (bool, int, float, str, list, tuple, dict)):
            raise ValueError("target_value must be a supported scalar, spatial point/region, or null")
        if direction == "event_occurrence":
            if target_value is None:
                raise ValueError("event_occurrence requires target_value to identify the expected event")
            for polarity_key in ("event_appearance_polarity", "event_disappearance_polarity"):
                if parameters.get(polarity_key) not in {None, "beneficial", "detrimental", "neutral"}:
                    raise ValueError(f"{polarity_key} must be beneficial, detrimental, or neutral")
            if (parameters.get("event_polarity") not in {None, "beneficial", "detrimental", "neutral"}
                    or not any(parameters.get(key) in {"beneficial", "detrimental"}
                               for key in ("event_appearance_polarity", "event_disappearance_polarity", "event_polarity"))):
                raise ValueError("event_occurrence requires an explicit appearance or disappearance polarity")
        if direction == "state_transition" and target_value is not None and parameters.get("transition_polarity") not in {"beneficial", "detrimental"}:
            raise ValueError("state_transition with a target requires extraction_parameters.transition_polarity")
        if method in {"color_fill", "connected_components"} and parameters.get("foreground_ranges"):
            for color_range in parameters["foreground_ranges"]:
                if not isinstance(color_range, dict) or len(color_range.get("lower", ())) != 3 or len(color_range.get("upper", ())) != 3:
                    raise ValueError("foreground color ranges require lower and upper 3-channel bounds")
                low, high = color_range["lower"], color_range["upper"]
                if (any(isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 255
                        for v in (*low, *high)) or
                    any(low[i] > high[i] for i in range(3)
                        if not (parameters.get("color_space", "RGB") == "HSV" and i == 0))):
                    raise ValueError("foreground color bounds are invalid")
        if value_type == "spatial":
            if method != "spatial_measurement":
                raise ValueError("spatial indicators require spatial_measurement")
            if direction == "target":
                if isinstance(target_value, dict):
                    point = (target_value.get("x"), target_value.get("y"))
                    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 1 for v in point):
                        raise ValueError("spatial point target x/y must be normalized to [0,1]")
                elif isinstance(target_value, (list, tuple)) and len(target_value) == 4:
                    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in target_value):
                        raise ValueError("spatial region target must contain normalized numeric coordinates")
                    tx, ty, tw, th = map(float, target_value)
                    if not (0 <= tx <= 1 and 0 <= ty <= 1 and tw > 0 and th > 0 and tx + tw <= 1 and ty + th <= 1):
                        raise ValueError("spatial target region must be normalized and inside the viewport")
                else:
                    raise ValueError("spatial target must be a normalized point or [x,y,width,height] region")
        if direction == "target_range" and parsed_range is None:
            raise ValueError("target_range reward direction requires target_range")
        if direction == "target" and target_value is None:
            raise ValueError("target reward direction requires target_value")
        lifecycle_states = conditions.get("lifecycle_states", ["active"])
        if (not isinstance(lifecycle_states, list) or any(state not in {
                "unknown", "uncertain", "title", "overlay", "loading", "active",
                "failure", "success", "recovery", "recovery_exhausted"}
                for state in lifecycle_states)):
            raise ValueError("applicability_conditions.lifecycle_states contains an invalid lifecycle label")
        for name in ("required_anchors", "any_anchors", "uncertain_state_anchors", "scene_ids", "objective_ids"):
            values = conditions.get(name, [])
            if not isinstance(values, list) or any(not isinstance(value, str) or not value for value in values):
                raise ValueError(f"applicability_conditions.{name} must be a list of nonempty strings")
        expected_min = (bounded("expected_min", 0, -1e12, 1e12)
                        if raw.get("expected_min") is not None else None)
        expected_max = (bounded("expected_max", 0, -1e12, 1e12)
                        if raw.get("expected_max") is not None else None)
        if expected_min is not None and expected_max is not None and expected_min > expected_max:
            raise ValueError("expected value range is inverted")
        return cls(
            indicator_id=short("indicator_id", 64), objective_id=short("objective_id", 64),
            label=short("label", 80), category=category, value_type=value_type,
            region=(x, y, w, h), extraction_method=method, reward_direction=direction,
            importance=bounded("importance", .5, 0, 1), confidence=bounded("confidence", .5, 0, 1),
            applicability=short("applicability", 120), evidence=short("evidence", 240),
            source_observation_id=observation_id, screenshot_provenance=str(Path(screenshot_path)),
            target_value=target_value, target_range=parsed_range,
            expected_min=expected_min, expected_max=expected_max,
            max_effect_delay_s=bounded("max_effect_delay_s", 0.0, 0, 30),
            extraction_parameters=parameters, applicability_conditions=conditions,
            revision=max(1, int(raw.get("revision", 1))),
        )


@dataclass(frozen=True, slots=True)
class IndicatorMeasurement:
    indicator_id: str
    value: Any
    confidence: float
    observation_id: str
    captured_at_monotonic_s: float
    source_region: tuple[int, int, int, int]
    valid: bool
    reason: str | None = None
    screenshot_path: str | None = None
    episode_id: str | None = None
    scene_id: str | None = None
    processing_latency_s: float = 0.0
    indicator_revision: int = 1
    lifecycle_state: str | None = None
    visible_anchors: tuple[str, ...] = ()
    applicable_objective_ids: tuple[str, ...] | None = None
    lifecycle_epoch: int = 0
    capture_timestamp_uncertain: bool = False
    captured_at_game_time_s: float | None = None


@dataclass(frozen=True, slots=True)
class RewardEvent:
    reward_event_id: str
    indicator_id: str
    objective_id: str
    previous_value: Any
    current_value: Any
    classification: Classification
    reward: float
    confidence: float
    extraction_confidence: float
    interpretation_confidence: float
    attribution_confidence: float
    source_observation_id: str
    previous_observation_id: str | None
    source_screenshot: str | None
    scene_id: str | None
    context_key: str | None = None
    attributed_execution_ids: tuple[str, ...] = ()
    candidate_id: str | None = None
    components: dict[str, float] = field(default_factory=dict)
    evidence: str = ""
    applied_to_learning: bool = False
    attributed_dispatch_ids: tuple[str, ...] = ()
    execution_type: str | None = None
    execution_elapsed_s: float | None = None
    execution_terminal_state: str | None = None
    semantic_confidence: float = 0.0
    objective_relevance: float = 0.0
    learning_eligible: bool = False
    parent_program_id: str | None = None
    first_changed_observation_id: str | None = None
    attributed_trial_ids: tuple[str, ...] = ()
    attributed_components: tuple[str, ...] = ()
    pre_action_observation_ids: tuple[str, ...] = ()
    intended_effects: tuple[str, ...] = ()
    attributed_context_keys: tuple[str, ...] = ()


def _influencing_components(execution: dict[str, Any]) -> set[str]:
    """Return components with evidence that they affected this dispatched action."""
    influence = execution.get("component_influence")
    if not isinstance(influence, dict):
        influence = {}
    candidate_id = str(execution.get("candidate_id") or "")
    cpu_candidate_id = str(influence.get("cpu_candidate_id") or "")
    owner = str(execution.get("owner") or influence.get("execution_owner") or "").casefold()
    components: set[str] = set()
    if ((cpu_candidate_id and candidate_id == cpu_candidate_id) or
            (not cpu_candidate_id and owner in {
                "cpu", "cpu_explorer", "hybrid-cpu-explorer-async-vlm-v3"})):
        components.add("cpu")
    tactical = influence.get("tactical")
    if (isinstance(tactical, dict) and tactical.get("selected") is True and
            tactical.get("changed_cpu_decision") is True):
        components.add("tactical_llm")
    strategic = influence.get("strategic")
    if isinstance(strategic, dict) and strategic.get("action_selection_changed") is True:
        components.add("strategic_llm")
    if owner in {"tactical", "tactical_llm"}:
        components.add("tactical_llm")
    if owner in {"strategic", "strategic_llm", "model", "immediate_model"}:
        components.add("strategic_llm")
    return components


def _crop_box(image: Image.Image, region: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    w, h = image.size
    x, y, rw, rh = region
    return (max(0, int(x * w)), max(0, int(y * h)),
            min(w, max(1, int((x + rw) * w))), min(h, max(1, int((y + rh) * h))))


def _ocr_value(crop: Image.Image, parameters: dict[str, Any] | None = None) -> tuple[float | None, float]:
    executable = shutil.which("tesseract")
    if not executable:
        return None, 0.0
    try:
        params = parameters or {}
        prepared = crop.convert("L")
        scale = max(1, min(4, int(params.get("scale", 2))))
        if scale > 1:
            prepared = prepared.resize((prepared.width * scale, prepared.height * scale), Image.Resampling.LANCZOS)
        if params.get("threshold") is not None:
            cutoff = max(0, min(255, int(params["threshold"])))
            prepared = Image.eval(prepared, lambda value: 255 if value >= cutoff else 0)
        result = subprocess.run([executable, "stdin", "stdout", "--psm",
                                 str(int(params.get("psm", 7))), "-c",
                                 "tessedit_create_tsv=1"],
                                input=_image_bytes(prepared), capture_output=True, timeout=.45, check=False)
        rows = result.stdout.decode("utf-8", errors="replace").splitlines()
        tokens, confidence_values = [], []
        for row in rows[1:]:
            fields = row.split("\t")
            # Tesseract emits page/block/paragraph/line rows with confidence
            # -1 and blank text. Only word rows should affect OCR confidence.
            if len(fields) >= 12 and fields[11].strip() and fields[10].strip():
                try:
                    confidence_values.append(max(0.0, min(1.0, float(fields[10]) / 100.0)))
                except ValueError:
                    continue
                tokens.append(fields[11].strip())
        text = "".join(tokens).replace(",", "").replace(" ", "")
        numeric_format = (parameters or {}).get("numeric_format", "auto")
        if numeric_format == "ratio":
            ratio = re.search(r"(-?\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)", text)
            if not ratio or float(ratio.group(2)) == 0:
                return None, 0.0
            value = float(ratio.group(1)) / float(ratio.group(2))
            confidence = sum(confidence_values) / len(confidence_values) if confidence_values else 0.0
            return value, confidence
        match = re.search(r"-?\d+(?:\.\d+)?", text)
        if result.returncode != 0 or not match:
            return None, 0.0
        value = float(match.group())
        if numeric_format == "percentage" or text.strip().endswith("%"):
            value /= 100.0
        confidence = sum(confidence_values) / len(confidence_values) if confidence_values else 0.0
        return value, confidence
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return None, 0.0


def _image_bytes(image: Image.Image) -> bytes:
    from io import BytesIO
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def extract_indicator(indicator: ProgressIndicator, screenshot: Any, *,
                      observation_id: str, captured_at_monotonic_s: float,
                      previous_screenshot: str | Path | None = None,
                      episode_id: str | None = None,
                      scene_id: str | None = None,
                      lifecycle_state: str | None = None,
                      visible_anchors: tuple[str, ...] = (),
                      applicable_objective_ids: tuple[str, ...] | None = None,
                      lifecycle_epoch: int = 0) -> IndicatorMeasurement:
    """CPU extraction for one localized indicator; safe to run in a worker thread."""
    started = time.perf_counter()
    screenshot_ref = (str(Path(screenshot)) if isinstance(screenshot, (str, Path)) else
                      f"memory:{getattr(screenshot, 'episode_id', 'unknown')}:"
                      f"{getattr(screenshot, 'frame_id', 'unknown')}")
    try:
        image = OBSERVATION_IMAGE_CACHE.load(screenshot)
        box = _crop_box(image, indicator.region)
        crop = image.crop(box)
        if crop.width < 2 or crop.height < 2:
            raise ValueError("indicator region is too small")
        params = indicator.extraction_parameters
        confidence = .85
        if indicator.extraction_method == "numeric_ocr":
                value, confidence = _ocr_value(crop, params)
        elif indicator.extraction_method == "color_fill":
            ranges = params.get("foreground_ranges")
            gray_range = params.get("foreground_gray_range")
            if gray_range is not None:
                gray = crop.convert("L")
                mask = ImageChops.darker(
                    gray.point([255 if i >= gray_range[0] else 0 for i in range(256)]),
                    gray.point([255 if i <= gray_range[1] else 0 for i in range(256)]))
                confidence = .8
            elif not ranges:
                hsv = crop.convert("HSV")
                mask = Image.eval(hsv.getchannel("S"), lambda channel: 255 if channel >= 48 else 0)
                confidence = .4  # generic saturation is exploratory evidence only
            else:
                mask = color_mask(crop, ranges, color_space=params.get("color_space", "RGB"),
                                  tolerance=int(params.get("tolerance", 0)))
                confidence = .82
            if params.get("background_ranges"):
                mask = subtract_background(mask, params["background_ranges"], source=crop,
                    color_space=params.get("color_space", "RGB"),
                    tolerance=int(params.get("tolerance", 0)))
            value = (foreground_occupancy(mask) if params.get("measurement_mode") == "foreground_occupancy"
                else fill_length(mask, orientation=params.get("orientation", "horizontal"),
                    direction=params.get("fill_direction")))
        elif indicator.extraction_method == "connected_components":
            ranges = params.get("foreground_ranges")
            mask = (color_mask(crop, ranges, color_space=params.get("color_space", "RGB"),
                               tolerance=int(params.get("tolerance", 0))) if ranges else
                    Image.eval(crop.convert("L"), lambda channel: 255 if channel < int(params.get("threshold", 96)) else 0))
            if params.get("background_ranges"):
                mask = subtract_background(mask, params["background_ranges"], source=crop,
                    color_space=params.get("color_space", "RGB"), tolerance=int(params.get("tolerance", 0)))
            components = connected_components(mask, min_area=int(params.get("min_area", 3)))
            value, confidence = len(components), .8 if ranges else .5
        elif indicator.extraction_method == "spatial_measurement":
            sample = crop.resize((min(128, crop.width), min(128, crop.height))).convert("L")
            pixels = sample.load(); width, height = sample.size
            threshold = float(params.get("threshold", sum(sample.get_flattened_data()) / max(1, width * height)))
            points = [(xx, yy) for yy in range(height) for xx in range(width) if pixels[xx, yy] < threshold]
            if points:
                local_x = sum(x for x, _ in points) / len(points) / max(1, width - 1)
                local_y = sum(y for _, y in points) / len(points) / max(1, height - 1)
                value = ((box[0] / image.width) + local_x * (box[2] - box[0]) / image.width,
                         (box[1] / image.height) + local_y * (box[3] - box[1]) / image.height)
                confidence = .55
            else:
                value, confidence = None, 0.0
        elif indicator.extraction_method == "region_change":
            if previous_screenshot is None:
                value, confidence = None, 0.0
            else:
                prior = OBSERVATION_IMAGE_CACHE.load(previous_screenshot)
                prior_crop = prior.crop(_crop_box(prior, indicator.region)).resize(crop.size)
                channel = params.get("channel", "L")
                value = float(ImageStat.Stat(ImageChops.difference(
                    crop.convert(channel), prior_crop.convert(channel))).mean[0]) / 255
                confidence = .8
        else:
            source = Path(indicator.screenshot_provenance)
            if not source.is_absolute():
                source = Path.cwd() / source
            template_image = OBSERVATION_IMAGE_CACHE.load(source)
            template = template_image.crop(_crop_box(template_image, indicator.region)).convert("L").resize((24, 24))
            observed = crop.convert("L").resize((24, 24))
            mean_error = float(ImageStat.Stat(ImageChops.difference(observed, template)).mean[0]) / 255.0
            similarity = max(0.0, min(1.0, 1.0 - mean_error))
            target = params.get("threshold", .8)
            present = similarity >= target
            if indicator.value_type == "boolean":
                value = present
            elif indicator.value_type == "categorical":
                value = params.get("present_value") if present else params.get("absence_value")
                if value is None:
                    raise ValueError("categorical template extraction requires present_value and absence_value")
            elif indicator.value_type == "event":
                value = params.get("event_value") if present else params.get("absence_value")
                if value is None:
                    raise ValueError("event template extraction requires event_value and absence_value")
            else:
                value = similarity
            if present:
                margin = (similarity - float(target)) / max(1e-9, 1.0 - float(target))
            else:
                margin = (float(target) - similarity) / max(1e-9, float(target))
            confidence = max(.5, min(1.0, .5 + .5 * margin))
        valid = value is not None
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            valid &= math.isfinite(float(value))
            if indicator.expected_min is not None:
                valid &= float(value) >= indicator.expected_min
            if indicator.expected_max is not None:
                valid &= float(value) <= indicator.expected_max
        return IndicatorMeasurement(indicator.indicator_id, value, confidence, observation_id,
            captured_at_monotonic_s, box, bool(valid), None if valid else "extraction unavailable or outside expected range", screenshot_ref, episode_id, scene_id,
            max(0.0, time.perf_counter() - started), indicator.revision, lifecycle_state,
            visible_anchors, applicable_objective_ids, lifecycle_epoch)
    except (OSError, ValueError, ZeroDivisionError) as exc:
        return IndicatorMeasurement(indicator.indicator_id, None, 0.0, observation_id,
            captured_at_monotonic_s, (0, 0, 0, 0), False, str(exc)[:160], screenshot_ref, episode_id, scene_id,
            max(0.0, time.perf_counter() - started), indicator.revision, lifecycle_state,
            visible_anchors, applicable_objective_ids, lifecycle_epoch)


def assess_change(indicator: ProgressIndicator, previous: Any, current: Any, *,
                  extraction_confidence: float, objective_relevance: float = 1.0) -> tuple[Classification, float, float, dict[str, float]]:
    """Interpret typed change semantics and return a bounded, explainable reward."""
    extraction = max(0.0, min(1.0, extraction_confidence))
    semantic = max(0.0, min(1.0, indicator.confidence))
    relevance = max(0.0, min(1.0, objective_relevance))
    confidence = extraction * semantic * relevance
    if previous == current:
        return "neutral", 0.0, confidence, {"unchanged": 0.0}
    if (indicator.extraction_method == "region_change" and
            not indicator.extraction_parameters.get("objective_transition")):
        return "neutral", 0.0, confidence, {"perceptual_change_only": 0.0}
    beneficial: bool | None = None
    magnitude = 0.0
    neutral_reason = None
    if indicator.value_type == "spatial" and indicator.reward_direction == "target":
        try:
            px, py = map(float, previous)
            cx, cy = map(float, current)
            target = indicator.target_value
            if isinstance(target, dict):
                tx, ty = float(target["x"]), float(target["y"])
                old_distance, new_distance = math.hypot(px - tx, py - ty), math.hypot(cx - tx, cy - ty)
            else:
                tx, ty, tw, th = map(float, target)
                old_distance = math.hypot(max(tx-px, 0, px-tx-tw), max(ty-py, 0, py-ty-th))
                new_distance = math.hypot(max(tx-cx, 0, cx-tx-tw), max(ty-cy, 0, cy-ty-th))
            beneficial = new_distance < old_distance
            magnitude = min(1.0, abs(old_distance - new_distance) * 2.0)
            neutral_reason = "equivalent_target_distance" if math.isclose(old_distance, new_distance, abs_tol=1e-6) else None
        except (TypeError, ValueError, KeyError):
            beneficial = None
    elif (indicator.reward_direction in {"increase", "decrease"} and
            isinstance(previous, (int, float)) and isinstance(current, (int, float))):
        delta = float(current) - float(previous)
        beneficial = delta > 0 if indicator.reward_direction == "increase" else delta < 0
        span = ((indicator.expected_max - indicator.expected_min)
                if indicator.expected_min is not None and indicator.expected_max is not None
                else max(1.0, abs(float(previous)), abs(float(current))))
        magnitude = min(1.0, abs(delta) / max(1.0, span) * 4.0)
    elif indicator.reward_direction == "target" and indicator.target_value is not None:
        try:
            old = abs(float(previous) - float(indicator.target_value))
            new = abs(float(current) - float(indicator.target_value))
            beneficial = new < old
            magnitude = min(1.0, abs(old - new) / max(1.0, old))
        except (TypeError, ValueError):
            beneficial = current == indicator.target_value
    elif indicator.reward_direction == "target_range" and indicator.target_range is not None:
        def distance(value: Any) -> float:
            number = float(value); lo, hi = indicator.target_range
            return max(lo-number, 0, number-hi)
        try:
            old, new = distance(previous), distance(current)
            in_old, in_new = old == 0, new == 0
            beneficial = new < old
            magnitude = min(1.0, abs(old-new) / max(1, abs(float(current))))
            neutral_reason = "target_range_satisfied" if in_old and in_new else None
        except (TypeError, ValueError):
            beneficial = None
    elif indicator.reward_direction in {"state_transition", "event_occurrence"}:
        expected = indicator.target_value
        if expected is None:
            beneficial = None
        elif indicator.reward_direction == "event_occurrence":
            appeared = current == expected and previous != expected
            disappeared = previous == expected and current != expected
            params = indicator.extraction_parameters
            if appeared:
                polarity = params.get("event_appearance_polarity", params.get("event_polarity"))
            elif disappeared:
                polarity = params.get("event_disappearance_polarity")
            else:
                polarity = "neutral"
            if polarity == "neutral":
                return "neutral", 0.0, confidence, {"event_transition_neutral": 0.0}
            if polarity not in {"beneficial", "detrimental"}:
                return "neutral", 0.0, confidence, {"event_transition_unspecified": 0.0}
            if appeared or disappeared:
                beneficial = polarity == "beneficial"
                magnitude = 1.0
            else:
                return "neutral", 0.0, confidence, {"event_not_transitioned": 0.0}
        else:
            entered = current == expected and previous != expected
            departed = previous == expected and current != expected
            polarity = indicator.extraction_parameters.get("transition_polarity", "beneficial")
            if polarity not in {"beneficial", "detrimental"}:
                beneficial = None
            elif entered:
                beneficial = polarity == "beneficial"
                magnitude = 1.0
            elif departed:
                beneficial = polarity != "beneficial"
                magnitude = 1.0
            else:
                return "neutral", 0.0, confidence, {"target_state_unchanged": 0.0}
    if (indicator.extraction_method == "region_change" and
            indicator.extraction_parameters.get("objective_transition")):
        transition = indicator.extraction_parameters["objective_transition"]
        threshold = float(transition.get("threshold", .25))
        kind = transition["kind"]
        old_present, new_present = float(previous) >= threshold, float(current) >= threshold
        if kind == "appearance":
            occurred = not old_present and new_present
        elif kind == "disappearance":
            occurred = old_present and not new_present
        else:
            occurred = abs(float(current) - float(previous)) >= float(transition.get("min_delta", threshold))
        if not occurred:
            return "neutral", 0.0, confidence, {"objective_transition_not_observed": 0.0}
        beneficial = transition["polarity"] == "beneficial"
        magnitude = min(1.0, abs(float(current) - float(previous)) * 2.0)
    if beneficial is None:
        return "uncertain", 0.0, confidence * .5, {"direction_unknown": 0.0}
    if neutral_reason or magnitude <= 1e-9:
        return "neutral", 0.0, confidence, {neutral_reason or "zero_magnitude": 0.0}
    importance = indicator.importance
    reward = max(0.0, min(1.0, magnitude * importance))
    classification: Classification = "beneficial" if beneficial else "detrimental"
    return classification, reward if beneficial else -reward, confidence, {
        "magnitude": magnitude, "importance": importance,
        "measurement_confidence": extraction, "semantic_confidence": semantic,
        "objective_relevance": relevance, "combined_confidence": confidence,
        "raw_reward": reward}


class ObjectiveRewardEngine:
    """Bounded async screenshot extraction and episode-local indicator tracking."""

    def __init__(self, *, enabled: bool = False, max_indicators: int = 12,
                 history_size: int = 8, max_pending: int = 12, max_workers: int = 2,
                 min_extraction_confidence: float = .45, confirmation_samples: int = 2,
                 max_measurement_age_s: float = .75, mode: str = "disabled",
                 min_semantic_confidence: float = .50,
                 min_objective_relevance: float = .50,
                 min_attribution_confidence: float = .70):
        if max_indicators < 1 or history_size < 2 or max_pending < 1 or max_workers < 1:
            raise ValueError("reward engine capacities must be positive; history_size must be >=2")
        if mode not in {"disabled", "observe", "learn", "coach"}:
            raise ValueError("reward mode must be disabled, observe, learn, or coach")
        self.enabled, self.mode = bool(enabled), mode
        self.max_indicators, self.history_size = max_indicators, history_size
        self.max_pending, self.max_workers = max_pending, max_workers
        self.min_extraction_confidence = min_extraction_confidence
        self.min_semantic_confidence = min_semantic_confidence
        self.min_objective_relevance = min_objective_relevance
        self.min_attribution_confidence = min_attribution_confidence
        self.confirmation_samples = confirmation_samples
        if not math.isfinite(max_measurement_age_s) or max_measurement_age_s <= 0:
            raise ValueError("max_measurement_age_s must be positive and finite")
        self.max_measurement_age_s = max_measurement_age_s
        self.indicators: dict[str, ProgressIndicator] = {}
        self.measurements: dict[str, deque[IndicatorMeasurement]] = {}
        self._confirmed_measurements: dict[str, IndicatorMeasurement] = {}
        self.events: deque[RewardEvent] = deque(maxlen=256)
        self.last_measurements: list[IndicatorMeasurement] = []
        self.last_measurement_diagnostics: list[dict[str, Any]] = []
        self.last_skips: list[dict[str, Any]] = []
        self._last_skip_reason: dict[str, str] = {}
        self.execution_history: deque[dict[str, Any]] = deque(maxlen=128)
        self._pending: dict[str, asyncio.Task] = {}
        self._previous_screenshot: str | None = None
        self._previous_frame: Any | None = None
        self._pending_values: dict[str, tuple[Any, int]] = {}
        self._first_changed_measurements: dict[str, IndicatorMeasurement] = {}
        self._seen_changes: set[str] = set()
        self.extraction_health: dict[str, dict[str, Any]] = {}
        self._last_episode_id: str | None = None
        self._last_scene_id: str | None = None
        self._last_lifecycle_state: str | None = None
        self._lifecycle_epoch = 0
        self._workers = asyncio.Semaphore(max_workers)
        self.metrics = {"discovered": 0, "scheduled": 0, "valid_measurements": 0,
            "invalid_measurements": 0, "stale_measurements": 0, "events": 0, "attributed": 0,
            "unattributed": 0, "applied_learning_updates": 0, "duplicate_updates": 0,
            "processing_latency_s": [], "applicability_rejections": 0,
            "revision_stale_results": 0, "rediscovery_requests": 0}
        self.metrics["skip_reasons"] = {}

    def reset(self) -> None:
        for task in self._pending.values():
            task.cancel()
        self._pending.clear(); self.indicators.clear(); self.measurements.clear()
        self.events.clear(); self.last_measurements.clear(); self.execution_history.clear(); self._pending_values.clear()
        self.last_measurement_diagnostics.clear()
        self.last_skips.clear(); self._last_skip_reason.clear()
        self._first_changed_measurements.clear()
        self._confirmed_measurements.clear()
        self._seen_changes.clear(); self._previous_screenshot = None; self._previous_frame = None
        self.extraction_health.clear()
        self._last_episode_id = None
        self._last_scene_id = None
        self._last_lifecycle_state = None
        self._lifecycle_epoch = 0
        for key in self.metrics:
            if key == "processing_latency_s":
                self.metrics[key] = []
            elif key == "skip_reasons":
                # Keep the metric's shape stable across episode resets.  This
                # is updated as a reason -> count mapping in observe().
                self.metrics[key] = {}
            else:
                self.metrics[key] = 0

    def register(self, definitions: list[ProgressIndicator]) -> list[str]:
        self.retire_obsolete()
        accepted = []
        for item in definitions:
            old = self.indicators.get(item.indicator_id)
            if old is not None and (old.objective_id != item.objective_id or old.category != item.category):
                continue  # stable identity cannot silently change meaning
            if old is None and len(self.indicators) >= self.max_indicators:
                break
            if old is not None:
                material_old = (old.region, old.value_type, old.extraction_method,
                    old.reward_direction, old.target_value, old.target_range,
                    old.extraction_parameters, old.applicability_conditions,
                    old.expected_min, old.expected_max, old.max_effect_delay_s,
                    old.screenshot_provenance)
                material_new = (item.region, item.value_type, item.extraction_method,
                    item.reward_direction, item.target_value, item.target_range,
                    item.extraction_parameters, item.applicability_conditions,
                    item.expected_min, item.expected_max, item.max_effect_delay_s,
                    item.screenshot_provenance)
                if material_old != material_new:
                    for key, task in list(self._pending.items()):
                        if key.startswith(item.indicator_id + "|"):
                            task.cancel(); self._pending.pop(key, None)
                    item = replace(item, revision=old.revision + 1)
                    self._confirmed_measurements.pop(item.indicator_id, None)
                    self._pending_values.pop(item.indicator_id, None)
                    self._first_changed_measurements.pop(item.indicator_id, None)
                    self.extraction_health[item.indicator_id] = {
                        "valid": 0, "invalid": 0, "consecutive_failures": 0,
                        "last_valid_observation_id": None, "last_successful_at": None,
                        "last_applicable": None, "valid_rate": 0.0, "recent": deque(maxlen=16)}
                else:
                    item = replace(item, revision=old.revision)
            self.indicators[item.indicator_id] = item
            self.measurements.setdefault(item.indicator_id, deque(maxlen=self.history_size))
            self.extraction_health.setdefault(item.indicator_id, {
                "valid": 0, "invalid": 0, "consecutive_failures": 0,
                "last_valid_observation_id": None, "last_applicable": None,
                "valid_rate": 0.0, "recent": deque(maxlen=16)})
            accepted.append(item.indicator_id)
        self.metrics["discovered"] = len(self.indicators)
        return accepted

    def record_executions(self, observation: Any, *, scene_id: str | None,
                          context_key: str | None = None,
                          context_resolver=None) -> None:
        outcome = getattr(observation, "action_outcome", None)
        if outcome is None:
            return
        executions = {str(row.get("execution_id")): row for row in outcome.execution_events
            if row.get("execution_id") and row.get("state") in {"running", "completed"} and not row.get("error")}
        parent_rows = {str(row.get("parent_execution_id")): row for row in outcome.execution_events
            if row.get("parent_execution_id") and row.get("state") in {"running", "completed"} and not row.get("error")}
        dispatch_groups: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
        dispatch_metadata: dict[tuple[str, str, str], dict[str, Any]] = {}
        for event in outcome.input_events:
            physical_execution_id = str(event.get("execution_id") or "")
            parent_id = str(event.get("parent_execution_id") or "")
            row = executions.get(physical_execution_id) or parent_rows.get(parent_id)
            if row is None:
                continue
            action_index = str(event.get("action_index", ""))
            source_observation = str(event.get("source_observation_id") or observation.observation_id or "")
            group_key = (physical_execution_id or parent_id, source_observation, action_index)
            dispatch_groups.setdefault(group_key, []).append(event)
            dispatch_metadata[group_key] = row
        for group_key, events in dispatch_groups.items():
            execution_id, source_observation, action_index = group_key
            event_ids = sorted(str(item.get("event_id")) for item in events if item.get("event_id"))
            physical_id = (f"{execution_id}:{source_observation}:action:{action_index}" if action_index
                           else f"{execution_id}:{source_observation}:events:{','.join(event_ids)}")
            if any(item.get("physical_dispatch_id") == physical_id for item in self.execution_history):
                continue
            timestamps = [float(item["input_dispatch_monotonic_s"]) for item in events
                if isinstance(item.get("input_dispatch_monotonic_s"), (int, float)) and
                math.isfinite(item["input_dispatch_monotonic_s"])]
            if not timestamps:
                continue
            row = dispatch_metadata[group_key]
            candidate_id = row.get("candidate_id") or events[0].get("candidate_id")
            original_context = row.get("context_key") or events[0].get("context_key")
            self.execution_history.append({**row, "execution_id": execution_id,
                "physical_dispatch_id": physical_id, "candidate_id": candidate_id,
                "action_index": action_index or None, "source_observation_id": source_observation,
                "action": events[0].get("action"), "dispatched_at": min(timestamps),
                "episode_id": observation.episode_id, "scene_id": row.get("scene_id") or scene_id,
                "context_key": original_context, "actual_input": True,
                "dispatch_context_key": events[0].get("dispatch_context_key"),
                "dispatched_at_game_time_s": events[0].get("input_dispatch_game_time_s"),
                "dispatch_timestamp_uncertain": any(item.get(
                    "input_dispatch_timestamp_uncertain", True) for item in events),
                "pre_action_observation_id": next((item.get("pre_action_observation_id")
                    for item in events if item.get("pre_action_observation_id")), None),
                "intended_effect": next((item.get("intended_effect")
                    for item in events if item.get("intended_effect")), None),
                "component_influence": next((item.get("component_influence")
                    for item in events if isinstance(item.get("component_influence"), dict)), {}),
                "trial_id": row.get("trial_id") or row.get("candidate_trial_id"),
                "held_keys": list(events[0].get("held_keys") or ()),
                "held_buttons": list(events[0].get("held_buttons") or ())})

    def observe(self, observation: Any, *, scene_id: str | None,
                objective_ids: set[str] | None = None,
                lifecycle_state: str | None = None,
                visible_anchors: set[str] | None = None) -> list[RewardEvent]:
        """Schedule current screenshot work and return only already-finished results."""
        self.last_skips = []
        self.last_measurements = []
        self.last_measurement_diagnostics = []
        if not self.enabled or not self.indicators or not (observation.visual_frame is not None or observation.screenshot_path):
            return []
        now = time.monotonic(); screenshot = str(observation.screenshot_archive_path or observation.screenshot_path or
            f"memory:{observation.visual_frame.episode_id}:{observation.visual_frame.frame_id}")
        source_image = observation.visual_frame or observation.screenshot_path
        visible_anchors = visible_anchors or set()
        baseline_reset_recorded = False
        def record_baseline_reset(reason: str, *, preserve_event_indicators: bool = False) -> None:
            nonlocal baseline_reset_recorded
            if baseline_reset_recorded:
                return
            baseline_reset_recorded = True
            for indicator_id in sorted(set(self._confirmed_measurements) | set(self._pending_values)):
                indicator = self.indicators.get(indicator_id)
                if preserve_event_indicators and indicator is not None and indicator.reward_direction == "event_occurrence":
                    continue
                previous = self._confirmed_measurements.get(indicator_id)
                pending = self._pending_values.get(indicator_id)
                self.last_measurement_diagnostics.append({
                    "indicator_id": indicator_id,
                    "observation_id": observation.observation_id,
                    "previous_value": previous.value if previous else None,
                    "current_value": None,
                    "extraction_confidence": None,
                    "value_tolerance": float(self.indicators.get(indicator_id).extraction_parameters.get(
                        "value_tolerance", 0.0)) if self.indicators.get(indicator_id) else None,
                    "confirmation_count": pending[1] if pending else 0,
                    "confirmation_required": self.confirmation_samples,
                    "outcome": "baseline_reset",
                    "reason": reason,
                })
        def reset_measurement_state(*, preserve_event_indicators: bool = False) -> None:
            for indicator_id, indicator in self.indicators.items():
                if preserve_event_indicators and indicator.reward_direction == "event_occurrence":
                    continue
                self._confirmed_measurements.pop(indicator_id, None)
                self._pending_values.pop(indicator_id, None)
                self._first_changed_measurements.pop(indicator_id, None)
        if self._last_episode_id is not None and observation.episode_id != self._last_episode_id:
            record_baseline_reset("episode_changed")
            reset_measurement_state()
            self._lifecycle_epoch += 1
        if self._last_scene_id is not None and scene_id != self._last_scene_id:
            record_baseline_reset("scene_changed")
            reset_measurement_state()
            for task in self._pending.values():
                task.cancel()
            self._pending.clear()
            self._lifecycle_epoch += 1
        terminal_states = {"failure", "success", "title", "recovery", "recovery_exhausted"}
        if lifecycle_state != self._last_lifecycle_state and (
                lifecycle_state in terminal_states or self._last_lifecycle_state in terminal_states):
            record_baseline_reset("lifecycle_epoch_changed", preserve_event_indicators=True)
            self._lifecycle_epoch += 1
            reset_measurement_state(preserve_event_indicators=True)
        if (self._last_lifecycle_state in {"active", "uncertain"} and
                lifecycle_state in {"failure", "success", "title", "recovery", "recovery_exhausted"}):
            record_baseline_reset("entered_terminal_or_recovery_lifecycle",
                preserve_event_indicators=True)
            reset_measurement_state(preserve_event_indicators=True)
        self._last_episode_id = observation.episode_id
        self._last_scene_id = scene_id
        self._last_lifecycle_state = lifecycle_state
        emitted: list[RewardEvent] = []
        for key, task in list(self._pending.items()):
            if not task.done():
                continue
            self._pending.pop(key, None)
            try:
                measurement = task.result()
            except asyncio.CancelledError:
                continue
            except Exception as exc:
                ident = key.split("|", 1)[0]
                self.last_skips.append({"indicator_id": ident,
                    "observation_id": observation.observation_id,
                    "reason": f"extraction_failed:{type(exc).__name__}"})
                health = self.extraction_health.get(ident)
                if health is not None:
                    health["invalid"] += 1
                    health["consecutive_failures"] += 1
                    health["recent"].append(False)
                    health["valid_rate"] = sum(health["recent"]) / len(health["recent"])
                continue
            self.metrics["processing_latency_s"].append(measurement.processing_latency_s)
            indicator = self.indicators.get(measurement.indicator_id)
            if indicator is None or measurement.indicator_revision != indicator.revision:
                self.metrics["revision_stale_results"] += 1
                self.last_skips.append({"indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id,
                    "reason": "indicator_revision_changed"})
                continue
            if (measurement.episode_id != observation.episode_id or
                    measurement.lifecycle_epoch != self._lifecycle_epoch or
                    not self._applicable(indicator, scene_id=measurement.scene_id,
                    lifecycle_state=measurement.lifecycle_state,
                    objective_ids=(set(measurement.applicable_objective_ids)
                        if measurement.applicable_objective_ids is not None else None),
                    visible_anchors=set(measurement.visible_anchors),
                    has_screenshot=bool(measurement.screenshot_path))):
                self.metrics["applicability_rejections"] += 1
                reason = ("episode_changed" if measurement.episode_id != observation.episode_id else
                    "lifecycle_epoch_or_applicability_changed")
                self.last_skips.append({"indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id, "reason": reason})
                continue
            if (now - measurement.captured_at_monotonic_s > self.max_measurement_age_s or
                    (measurement.scene_id is not None and measurement.scene_id != scene_id)):
                self.metrics["stale_measurements"] += 1
                health = self.extraction_health.get(measurement.indicator_id)
                if health is not None:
                    health["invalid"] += 1; health["consecutive_failures"] += 1
                    health["recent"].append(False)
                    health["valid_rate"] = sum(health["recent"]) / len(health["recent"])
                self.last_skips.append({"indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id,
                    "reason": "stale_measurement"})
                continue
            self.metrics["valid_measurements" if measurement.valid else "invalid_measurements"] += 1
            health = self.extraction_health.setdefault(measurement.indicator_id, {
                "valid": 0, "invalid": 0, "consecutive_failures": 0,
                "last_valid_observation_id": None, "last_applicable": None,
                "valid_rate": 0.0, "recent": deque(maxlen=16)})
            usable = measurement.valid and measurement.confidence >= self.min_extraction_confidence
            health["recent"].append(usable)
            if usable:
                health["valid"] += 1; health["consecutive_failures"] = 0
                health["last_valid_observation_id"] = measurement.observation_id
                health["last_successful_at"] = measurement.captured_at_monotonic_s
            else:
                health["invalid"] += 1; health["consecutive_failures"] += 1
            health["valid_rate"] = sum(health["recent"]) / len(health["recent"])
            if not usable:
                self.last_measurements.append(measurement)
                self.last_measurement_diagnostics.append({
                    "indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id,
                    "previous_value": None,
                    "current_value": measurement.value,
                    "extraction_confidence": measurement.confidence,
                    "value_tolerance": float(indicator.extraction_parameters.get("value_tolerance", 0.0)),
                    "confirmation_count": 0,
                    "confirmation_required": self.confirmation_samples,
                    "outcome": "measurement_rejected",
                    "reason": measurement.reason or "confidence_or_extraction_invalid",
                })
                uncertain_id = hashlib.sha256(
                    f"uncertain|{measurement.indicator_id}|{measurement.observation_id}".encode()).hexdigest()[:24]
                if uncertain_id not in self._seen_changes:
                    self._seen_changes.add(uncertain_id)
                    indicator = self.indicators[measurement.indicator_id]
                    event = RewardEvent(uncertain_id, indicator.indicator_id,
                        indicator.objective_id, None, measurement.value, "uncertain", 0.0,
                        0.0, measurement.confidence, indicator.confidence, 0.0,
                        measurement.observation_id, None, measurement.screenshot_path,
                        measurement.scene_id,
                        evidence=measurement.reason or "measurement confidence insufficient")
                    self.events.append(event); emitted.append(event); self.metrics["events"] += 1
                continue
            self.last_measurements.append(measurement)
            indicator = self.indicators[measurement.indicator_id]
            history = self.measurements[measurement.indicator_id]
            history.append(measurement)
            previous = self._confirmed_measurements.get(measurement.indicator_id)
            first_event_appearance = False
            if previous is None or previous.scene_id != measurement.scene_id or previous.episode_id != measurement.episode_id:
                params = indicator.extraction_parameters
                expected_event = indicator.target_value
                appearance_polarity = params.get("event_appearance_polarity",
                    params.get("event_polarity"))
                absence_value = params.get("absence_value", False if isinstance(expected_event, bool) else None)
                first_event_appearance = (
                    indicator.reward_direction == "event_occurrence" and
                    expected_event is not None and measurement.value == expected_event and
                    absence_value != expected_event and
                    appearance_polarity in {"beneficial", "detrimental"})
                if first_event_appearance:
                    # Event indicators are often applicable only in terminal or
                    # overlay states, so their valid absence baseline is not
                    # measurable before the first positive observation. Treat
                    # an explicitly configured first appearance as a transition;
                    # its attribution is still bounded by the declared delay and
                    # confirmed physical dispatch evidence below.
                    first_event_appearance = True
                    previous = replace(measurement, value=absence_value,
                        observation_id="", capture_timestamp_uncertain=False)
                    self._confirmed_measurements[measurement.indicator_id] = previous
                    self._pending_values[measurement.indicator_id] = (measurement.value, 0)
                    self._first_changed_measurements[measurement.indicator_id] = measurement
                    self.last_measurement_diagnostics.append({
                        "indicator_id": measurement.indicator_id,
                        "observation_id": measurement.observation_id,
                        "previous_value": absence_value, "current_value": measurement.value,
                        "extraction_confidence": measurement.confidence,
                        "value_tolerance": float(params.get("value_tolerance", 0.0)),
                        "confirmation_count": 1,
                        "confirmation_required": self.confirmation_samples,
                        "outcome": "first_event_appearance",
                        "reason": "explicit_event_value_seen_without_applicable_absence_baseline",
                    })
                else:
                    self._confirmed_measurements[measurement.indicator_id] = measurement
                    self.last_measurement_diagnostics.append({
                        "indicator_id": measurement.indicator_id,
                        "observation_id": measurement.observation_id,
                        "previous_value": None, "current_value": measurement.value,
                        "extraction_confidence": measurement.confidence,
                        "value_tolerance": float(indicator.extraction_parameters.get("value_tolerance", 0.0)),
                        "confirmation_count": 0,
                        "confirmation_required": self.confirmation_samples,
                        "outcome": "baseline_initialized",
                        "reason": "no_compatible_confirmed_baseline",
                    })
                    continue
            old_value = previous.value
            tolerance = float(indicator.extraction_parameters.get("value_tolerance", 0.0))
            unchanged = (old_value == measurement.value or
                (isinstance(old_value, (int, float)) and isinstance(measurement.value, (int, float))
                 and abs(float(old_value) - float(measurement.value)) <= tolerance))
            if unchanged:
                pending_before_reset = self._pending_values.get(indicator.indicator_id)
                self._pending_values.pop(indicator.indicator_id, None)
                self._first_changed_measurements.pop(indicator.indicator_id, None)
                # Keep the original confirmed numeric anchor when values are
                # merely within tolerance; otherwise gradual increments never
                # accumulate into an observable transition.
                if not (isinstance(old_value, (int, float)) and
                        isinstance(measurement.value, (int, float)) and
                        tolerance > 0 and float(old_value) != float(measurement.value)):
                    self._confirmed_measurements[indicator.indicator_id] = measurement
                self.last_measurement_diagnostics.append({
                    "indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id,
                    "previous_value": old_value, "current_value": measurement.value,
                    "extraction_confidence": measurement.confidence,
                    "value_tolerance": tolerance,
                    "confirmation_count": pending_before_reset[1] if pending_before_reset else 0,
                    "confirmation_required": self.confirmation_samples,
                    "outcome": "change_confirmation_reset" if pending_before_reset else "no_change_observed",
                    "reason": "value_returned_within_tolerance" if pending_before_reset else "unchanged_within_tolerance",
                })
                continue
            pending = self._pending_values.get(indicator.indicator_id)
            count = pending[1] + 1 if pending and pending[0] == measurement.value else 1
            self._pending_values[indicator.indicator_id] = (measurement.value, count)
            if count == 1:
                self._first_changed_measurements[indicator.indicator_id] = measurement
            if measurement.confidence < .8 and count < self.confirmation_samples:
                self.last_measurement_diagnostics.append({
                    "indicator_id": measurement.indicator_id,
                    "observation_id": measurement.observation_id,
                    "previous_value": old_value, "current_value": measurement.value,
                    "extraction_confidence": measurement.confidence,
                    "value_tolerance": tolerance,
                    "confirmation_count": count,
                    "confirmation_required": self.confirmation_samples,
                    "outcome": "awaiting_confirmation",
                    "reason": "repeat_observation_required",
                })
                continue
            self.last_measurement_diagnostics.append({
                "indicator_id": measurement.indicator_id,
                "observation_id": measurement.observation_id,
                "previous_value": old_value, "current_value": measurement.value,
                "extraction_confidence": measurement.confidence,
                "value_tolerance": tolerance,
                "confirmation_count": count,
                "confirmation_required": self.confirmation_samples,
                "outcome": "change_confirmed",
                "reason": "change_met_confidence_or_repeat_threshold",
            })
            first_changed = self._first_changed_measurements.get(indicator.indicator_id, measurement)
            self._pending_values.pop(indicator.indicator_id, None)
            self._first_changed_measurements.pop(indicator.indicator_id, None)
            self._confirmed_measurements[indicator.indicator_id] = measurement
            identity = hashlib.sha256(f"{measurement.indicator_id}|{previous.observation_id}|{measurement.observation_id}|{old_value!r}|{measurement.value!r}".encode()).hexdigest()[:24]
            if identity in self._seen_changes:
                continue
            self._seen_changes.add(identity)
            observed_objectives = (set(measurement.applicable_objective_ids)
                if measurement.applicable_objective_ids is not None else None)
            relevance = 1.0 if observed_objectives is None or indicator.objective_id in observed_objectives else .25
            classification, reward, confidence, parts = assess_change(indicator, old_value,
                measurement.value, extraction_confidence=measurement.confidence,
                objective_relevance=relevance)
            delayed_window = float(indicator.extraction_parameters.get(
                "delayed_effect_window_s", indicator.max_effect_delay_s))
            frame_clock = (all(item.captured_at_game_time_s is not None
                    for item in (previous, first_changed, measurement)) and
                any(item.get("episode_id") == observation.episode_id and
                    item.get("scene_id") == measurement.scene_id and
                    item.get("dispatched_at_game_time_s") is not None and
                    not item.get("dispatch_timestamp_uncertain")
                    for item in self.execution_history))
            transition_start = ((previous.captured_at_game_time_s if frame_clock else
                previous.captured_at_monotonic_s) - delayed_window)
            transition_end = (first_changed.captured_at_game_time_s if frame_clock else
                first_changed.captured_at_monotonic_s)
            uncertain_transition_time = (not frame_clock and any(item.capture_timestamp_uncertain
                for item in (previous, first_changed, measurement)))
            eligible = [item for item in self.execution_history
                if item.get("episode_id") == observation.episode_id and item.get("actual_input")
                and item.get("scene_id") == measurement.scene_id
                and ((not frame_clock and transition_start <= float(
                        item.get("dispatched_at", 0)) <= transition_end) or
                    (frame_clock and item.get("dispatched_at_game_time_s") is not None
                        and not item.get("dispatch_timestamp_uncertain") and
                        transition_start <= float(item["dispatched_at_game_time_s"]) <= transition_end) or
                    ((item.get("held_keys") or item.get("held_buttons")) and
                     not frame_clock and
                     float(item.get("dispatched_at", 0)) <= transition_end and
                     float(item.get("released_at", float("inf"))) >= previous.captured_at_monotonic_s))]
            attribution_mode = indicator.extraction_parameters.get("attribution_mode", "mixed")
            expected_ids = set(indicator.extraction_parameters.get("expected_action_ids", ()))
            expected_kinds = set(indicator.extraction_parameters.get("expected_action_kinds", ()))
            if attribution_mode == "passive":
                eligible = []
            elif attribution_mode == "held_input":
                eligible = [row for row in eligible if row.get("held_keys") or row.get("held_buttons")]
            elif attribution_mode in {"action_dependent", "delayed_action"}:
                # Temporal proximity alone is insufficient: the indicator must
                # declare action semantics that can explain this transition.
                def explains(row):
                    return self._action_matches_expected(row, expected_ids, expected_kinds)
                eligible = [row for row in eligible if explains(row)]
            else:
                # Mixed/passive progression remains an observation unless a
                # specific expected action explains the transition.
                eligible = [row for row in eligible if self._action_matches_expected(
                    row, expected_ids, expected_kinds)]
            if uncertain_transition_time:
                # Keep the observed change and its provenance, but uncertain
                # capture timing cannot support a causal execution claim.
                eligible = []
            trials: dict[str, list[dict[str, Any]]] = {}
            for item in eligible:
                trial = str(item.get("trial_id") or
                    f"{item.get('execution_id')}|{item.get('candidate_id') or item.get('controller_id') or 'unknown'}")
                trials.setdefault(trial, []).append(item)
            grouped_behavior_sequence = False
            winner_rows = next(iter(trials.values())) if len(trials) == 1 else []
            if len(trials) > 1:
                # Repeated physical actions can be separate short CPU trials
                # for one stable candidate while harmless state changes refine
                # its context key. Group only when the candidate, action
                # signature, target and already-filtered scene are unambiguous.
                candidate_ids_in_window = {str(row.get("candidate_id"))
                    for row in eligible if row.get("candidate_id")}
                action_signatures = {json.dumps(row.get("action"), sort_keys=True,
                    separators=(",", ":"), default=str) for row in eligible}
                target_ids_in_window = {str(row.get("target_id"))
                    for row in eligible if row.get("target_id")}
                all_rows_identified = all(row.get("candidate_id") for row in eligible)
                if (eligible and all_rows_identified and len(candidate_ids_in_window) == 1
                        and len(action_signatures) == 1 and len(target_ids_in_window) <= 1):
                    winner_rows = eligible
                    grouped_behavior_sequence = True
            winner = winner_rows[0] if winner_rows else None
            latency = ((first_changed.captured_at_game_time_s - float(
                winner.get("dispatched_at_game_time_s"))) if winner and frame_clock else
                (first_changed.captured_at_monotonic_s - float(winner.get("dispatched_at", 0)))
                if winner else None)
            interval = max(.1, (first_changed.captured_at_game_time_s -
                previous.captured_at_game_time_s) if frame_clock else
                first_changed.captured_at_monotonic_s - previous.captured_at_monotonic_s)
            causal_window = interval + delayed_window
            temporal_support = max(0.0, min(1.0, 1.0 - max(0.0, latency or 0.0) / max(.1, causal_window)))
            attribution_confidence = (
                max(.70, min(.80, .70 + .10 * temporal_support))
                if winner_rows and grouped_behavior_sequence and not uncertain_transition_time else
                max(.50, min(.95, .75 + .2 * temporal_support))
                if winner_rows and len(trials) == 1 and not uncertain_transition_time else 0.0)
            attributed_execution_ids = tuple(dict.fromkeys(str(row["execution_id"])
                for row in winner_rows if row.get("execution_id")))
            attributed_dispatch_ids = tuple(str(row["physical_dispatch_id"])
                for row in winner_rows if row.get("physical_dispatch_id"))
            candidate_ids = {str(row.get("candidate_id")) for row in winner_rows if row.get("candidate_id")}
            candidate_id = next(iter(candidate_ids)) if len(candidate_ids) == 1 else None
            context_keys = {str(row.get("context_key")) for row in winner_rows if row.get("context_key")}
            # For a verified same-candidate, same-action sequence spanning
            # context refinements, update the context from the most recent
            # dispatch. Preserve every contributing context for diagnostics.
            original_context = next(iter(context_keys)) if len(context_keys) == 1 else None
            attributed_context_keys = tuple(sorted(context_keys))
            influenced_components: set[str] = set()
            pre_action_observation_ids: set[str] = set()
            intended_effects: set[str] = set()
            for row in winner_rows:
                influenced_components.update(_influencing_components(row))
                if row.get("pre_action_observation_id"):
                    pre_action_observation_ids.add(str(row["pre_action_observation_id"]))
                if row.get("intended_effect"):
                    intended_effects.add(str(row["intended_effect"]))
            component_order = ("cpu", "tactical_llm", "strategic_llm")
            attributed_components = tuple(name for name in component_order if name in influenced_components)
            event = RewardEvent(identity, indicator.indicator_id, indicator.objective_id,
                old_value, measurement.value, classification, reward, confidence,
                measurement.confidence, indicator.confidence,
                attribution_confidence, measurement.observation_id,
                None if first_event_appearance else previous.observation_id,
                measurement.screenshot_path, measurement.scene_id,
                original_context, attributed_execution_ids, candidate_id,
                parts, (f"{indicator.label} changed {old_value!r} -> {measurement.value!r}; {classification}" +
                    ("; attributed to a single-candidate, same-action multi-trial sequence"
                     if grouped_behavior_sequence else "") +
                    ("; reward distributed across the contributing contexts"
                     if grouped_behavior_sequence and len(context_keys) > 1 else "")),
                attributed_dispatch_ids=attributed_dispatch_ids,
                attributed_components=attributed_components,
                pre_action_observation_ids=tuple(sorted(pre_action_observation_ids)),
                intended_effects=tuple(sorted(intended_effects)),
                attributed_context_keys=attributed_context_keys,
                semantic_confidence=indicator.confidence, objective_relevance=relevance,
                learning_eligible=(not uncertain_transition_time and
                    (original_context is not None or bool(attributed_context_keys)) and
                    bool(attributed_dispatch_ids) and
                    measurement.confidence >= self.min_extraction_confidence and
                    indicator.confidence >= self.min_semantic_confidence and
                    relevance >= self.min_objective_relevance and
                    attribution_confidence >= self.min_attribution_confidence and candidate_id is not None))
            event = replace(event, first_changed_observation_id=first_changed.observation_id,
                attributed_trial_ids=tuple(sorted(trials)) if winner_rows else ())
            if winner:
                started_at = winner.get("started_at_monotonic_s", winner.get("start_monotonic_s", winner["dispatched_at"]))
                event = replace(event,
                    execution_type=str(winner.get("execution_type") or winner.get("program_type") or
                        ("generated_controller" if winner.get("controller_id") not in {None, "hybrid-cpu-explorer-async-vlm-v3"} else "cpu_action")),
                    execution_elapsed_s=max(0.0, measurement.captured_at_monotonic_s - float(started_at)),
                    execution_terminal_state=str(winner.get("state") or "unknown"),
                    parent_program_id=str(winner.get("macro_id") or winner.get("controller_id") or "") or None)
            self.events.append(event); emitted.append(event); self.metrics["events"] += 1
            self.metrics["attributed" if winner else "unattributed"] += 1
        # Never enqueue duplicate work for an indicator or retain a backlog of screenshots.
        if len(self._pending) < min(self.max_pending, self.max_indicators):
            for ident, indicator in self.indicators.items():
                if not self._applicable(indicator, scene_id=scene_id,
                        lifecycle_state=lifecycle_state, objective_ids=objective_ids,
                        visible_anchors=visible_anchors, has_screenshot=True):
                    self.extraction_health[ident]["last_applicable"] = False
                    if self.extraction_health[ident].get("last_inapplicable_at") is None:
                        self.extraction_health[ident]["last_inapplicable_at"] = now
                    reason = self._applicability_reason(indicator, scene_id=scene_id,
                        lifecycle_state=lifecycle_state, objective_ids=objective_ids,
                        visible_anchors=visible_anchors, has_screenshot=True)
                    self.metrics["applicability_rejections"] += 1
                    reasons = self.metrics.setdefault("skip_reasons", {})
                    reasons[reason] = int(reasons.get(reason, 0)) + 1
                    self.last_skips.append({"indicator_id": ident,
                        "observation_id": observation.observation_id,
                        "lifecycle_state": lifecycle_state, "reason": reason,
                        "scene_id": scene_id,
                        "objective_id": indicator.objective_id,
                        "visible_anchors": sorted(visible_anchors)[:12],
                        "required_anchors": sorted(set(
                            indicator.applicability_conditions.get("required_anchors", ())))[:12],
                        "alternative_anchors": sorted(set(
                            indicator.applicability_conditions.get("any_anchors", ())))[:12],
                        "uncertain_state_anchors": sorted(set(
                            indicator.applicability_conditions.get("uncertain_state_anchors", ())))[:12],
                        "screenshot_available": True,
                        "extraction_method": indicator.extraction_method,
                        "indicator_revision": indicator.revision})
                    continue
                self.extraction_health[ident]["last_applicable"] = True
                self.extraction_health[ident]["last_inapplicable_at"] = None
                self._last_skip_reason.pop(ident, None)
                health = self.extraction_health[ident]
                health["last_applicable_observation_id"] = observation.observation_id
                health["last_applicable_at"] = float(observation.captured_at_monotonic_s or now)
                if len(health["recent"]) >= 8 and health["valid_rate"] < .4:
                    self.metrics["rediscovery_requests"] += 1
                if any(key.startswith(ident + "|") for key in self._pending):
                    continue
                key = f"{ident}|{observation.observation_id}"
                captured = float(observation.captured_at_monotonic_s or now)
                task = asyncio.create_task(self._extract(indicator, source_image,
                    observation.observation_id or f"step:{observation.step_index}", captured,
                    float(observation.t) if isinstance(observation.t, (int, float)) and
                        math.isfinite(float(observation.t)) else None,
                    (self._previous_frame if observation.visual_frame is not None else self._previous_screenshot), observation.episode_id, scene_id, lifecycle_state,
                    tuple(sorted(visible_anchors)),
                    tuple(sorted(objective_ids)) if objective_ids is not None else None,
                    self._lifecycle_epoch,
                    bool(getattr(observation, "capture_timestamp_uncertain", False))))
                self._pending[key] = task; self.metrics["scheduled"] += 1
        self._previous_screenshot = screenshot
        self._previous_frame = observation.visual_frame
        return emitted

    def rediscovery_diagnostics(self, *, now: float | None = None) -> list[dict[str, Any]]:
        now = time.monotonic() if now is None else now
        result = []
        for ident, item in self.extraction_health.items():
            applicable_at = item.get("last_applicable_at")
            inapplicable_at = item.get("last_inapplicable_at")
            unavailable = bool(applicable_at is not None and now - applicable_at > 10.0
                and item.get("last_successful_at") is None)
            obsolete = bool(inapplicable_at is not None and now - inapplicable_at > 90.0)
            unhealthy = len(item.get("recent", ())) >= 4 and item.get("valid_rate", 1.0) < .5
            if unavailable or obsolete or unhealthy:
                result.append({"indicator_id": ident,
                    "reason": "obsolete_inapplicability" if obsolete else
                        "expected_but_unavailable" if unavailable else "low_recent_validity",
                    "last_applicable_at": applicable_at,
                    "last_successful_at": item.get("last_successful_at"),
                    "consecutive_failures": item.get("consecutive_failures", 0),
                    "valid_rate": item.get("valid_rate")})
        return result

    def retire_obsolete(self, *, now: float | None = None, age_s: float = 90.0) -> list[str]:
        now = time.monotonic() if now is None else now
        retired = []
        for ident, health in list(self.extraction_health.items()):
            since = health.get("last_inapplicable_at")
            if health.get("last_applicable") is not False or since is None or now - since < age_s:
                continue
            for key, task in list(self._pending.items()):
                if key.startswith(ident + "|"):
                    task.cancel(); self._pending.pop(key, None)
            self.indicators.pop(ident, None); self.measurements.pop(ident, None)
            self._confirmed_measurements.pop(ident, None); self.extraction_health.pop(ident, None)
            retired.append(ident)
        self.metrics["discovered"] = len(self.indicators)
        return retired

    async def _extract(self, indicator: ProgressIndicator, screenshot: Any,
                       observation_id: str, captured: float,
                       captured_game_time_s: float | None,
                       previous_screenshot: Any | None, episode_id: str | None,
                       scene_id: str | None, lifecycle_state: str | None,
                       visible_anchors: tuple[str, ...],
                       applicable_objective_ids: tuple[str, ...] | None,
                       lifecycle_epoch: int, capture_timestamp_uncertain: bool = False) -> IndicatorMeasurement:
        async with self._workers:
            measurement = await asyncio.to_thread(extract_indicator, indicator, screenshot,
                observation_id=observation_id, captured_at_monotonic_s=captured,
                previous_screenshot=previous_screenshot, episode_id=episode_id,
                scene_id=scene_id, lifecycle_state=lifecycle_state,
                visible_anchors=visible_anchors,
                applicable_objective_ids=applicable_objective_ids,
                lifecycle_epoch=lifecycle_epoch)
            return replace(measurement, capture_timestamp_uncertain=capture_timestamp_uncertain,
                captured_at_game_time_s=captured_game_time_s)

    def _applicable(self, indicator: ProgressIndicator, *, scene_id: str | None,
                    lifecycle_state: str | None, objective_ids: set[str] | None,
                    visible_anchors: set[str], has_screenshot: bool) -> bool:
        return self._applicability_reason(indicator, scene_id=scene_id,
            lifecycle_state=lifecycle_state, objective_ids=objective_ids,
            visible_anchors=visible_anchors, has_screenshot=has_screenshot) is None

    @staticmethod
    def _anchor_matches(required: set[str], visible: set[str]) -> bool:
        normalize = lambda value: re.findall(r"[a-z0-9]+", value.casefold())
        visible_tokens = [normalize(value) for value in visible if isinstance(value, str)]
        for anchor in required:
            needle = [token for token in normalize(anchor)
                      if token not in {"hud", "icon", "icons", "bar", "visible", "display", "counter"}]
            if not needle or not any(all(token in tokens for token in needle)
                                     for tokens in visible_tokens):
                return False
        return bool(required)

    @staticmethod
    def _action_matches_expected(row: dict[str, Any], expected_ids: set[str],
                                 expected_kinds: set[str]) -> bool:
        if str(row.get("candidate_id") or "") in expected_ids:
            return True
        action = row.get("action")
        if not isinstance(action, dict):
            return str(action or "") in expected_kinds
        action_type = str(action.get("action") or "")
        observed = {action_type}
        for key in ("key", "button"):
            if action.get(key) is not None:
                observed.add(str(action[key]))
        for name in ("keys", "buttons"):
            values = action.get(name, ())
            if isinstance(values, str):
                values = (values,)
            if isinstance(values, (list, tuple, set)):
                observed.update(str(value) for value in values)
        if observed.intersection(expected_kinds):
            return True
        # Discovery prompts may return a precise canonical input kind such as
        # ``press_key:ArrowDown``. Match that identity as a pair so it neither
        # loses causal credit nor broadens to every press_key action.
        observed_values = {
            str(action.get("key")) if action.get("key") is not None else "",
            str(action.get("button")) if action.get("button") is not None else "",
        }
        for name in ("keys", "buttons"):
            values = action.get(name, ())
            if isinstance(values, str):
                values = (values,)
            if isinstance(values, (list, tuple, set)):
                observed_values.update(str(value) for value in values)
        if any(":" in expected and
                expected.partition(":")[0].casefold() == action_type.casefold() and
                expected.partition(":")[2].casefold() in {value.casefold() for value in observed_values}
                for expected in expected_kinds):
            return True
        expected_semantics = {re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()
            for value in expected_kinds}
        action_type = action_type.casefold()
        action_keys = [action.get("key")]
        listed_keys = action.get("keys", ())
        if isinstance(listed_keys, (list, tuple, set)):
            action_keys.extend(listed_keys)
        directional_keys = {str(value).casefold() for value in action_keys if value is not None}
        directional_move_semantics = {
            "move", "movement", "directional move", "directional movement",
            "arrow key move", "arrow key movement", "arrow key step",
        }
        if (action_type in {"press_key", "keydown", "key_down", "hold_key", "hold", "set_keys"} and
                directional_keys.intersection({"arrowup", "arrowdown", "arrowleft", "arrowright"}) and
                expected_semantics.intersection(directional_move_semantics)):
            return True
        return False

    def _applicability_reason(self, indicator: ProgressIndicator, *, scene_id: str | None,
                    lifecycle_state: str | None, objective_ids: set[str] | None,
                    visible_anchors: set[str], has_screenshot: bool) -> str | None:
        conditions = indicator.applicability_conditions
        if not isinstance(conditions, dict):
            return "invalid_applicability_conditions"
        states = conditions.get("lifecycle_states", ["active"])
        current_state = lifecycle_state or "active"
        if not has_screenshot:
            return "screenshot_unavailable"
        state_allowed = current_state in states
        if current_state == "uncertain" and "active" in states:
            uncertain_anchors = set(conditions.get("uncertain_state_anchors", ()))
            if uncertain_anchors:
                state_allowed = any(self._anchor_matches({anchor}, visible_anchors)
                                    for anchor in uncertain_anchors)
            else:
                required_anchors = set(conditions.get("required_anchors", ()))
                state_allowed = bool(required_anchors and
                    self._anchor_matches(required_anchors, visible_anchors))
        if not state_allowed:
            return f"lifecycle_state_not_applicable:{current_state}"
        scenes = conditions.get("scene_ids", [])
        if scenes and scene_id not in scenes:
            return "scene_not_applicable"
        required = set(conditions.get("required_anchors", []))
        # A confirmed active lifecycle state is itself the current scene gate.
        # Requiring OCR/signature text as a second gate made OCR-optional visual
        # indicators impossible to measure, even when the VLM had grounded the
        # indicator region in the current episode. Retain anchor checks while
        # lifecycle is uncertain, where an anchor is needed to justify applying
        # an active-only indicator at all.
        if (required and current_state == "uncertain" and
                not self._anchor_matches(required, visible_anchors)):
            return "required_visual_anchor_missing"
        alternatives = set(conditions.get("any_anchors", []))
        if (alternatives and current_state == "uncertain" and
                not any(self._anchor_matches({anchor}, visible_anchors)
                        for anchor in alternatives)):
            return "alternative_visual_anchor_missing"
        objective_conditions = set(conditions.get("objective_ids", []))
        if objective_conditions and not objective_conditions.intersection(objective_ids or set()):
            return "objective_condition_not_applicable"
        if objective_ids is not None and indicator.objective_id not in objective_ids:
            return "indicator_objective_not_current"
        return None


__all__ = ["ProgressIndicator", "IndicatorMeasurement", "RewardEvent",
           "ObjectiveRewardEngine", "extract_indicator", "assess_change",
           "INDICATOR_SCHEMA"]
