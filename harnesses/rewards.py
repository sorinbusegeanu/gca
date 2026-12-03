"""Public-observation progress indicators and objective-aligned reward events.

This module intentionally has no benchmark/evaluator imports. It accepts only
agent-visible screenshots, objective claims, and physical execution records.
"""
from __future__ import annotations

import asyncio
import hashlib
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
        "target_value": {"type": ["number", "string", "null"]},
        "target_range": {"type": ["array", "null"], "minItems": 2, "maxItems": 2,
            "items": {"type": "number"}},
        "expected_min": {"type": ["number", "null"]},
        "expected_max": {"type": ["number", "null"]},
        "max_effect_delay_s": {"type": "number", "minimum": 0, "maximum": 30},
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
    target_value: float | str | None = None
    target_range: tuple[float, float] | None = None
    expected_min: float | None = None
    expected_max: float | None = None
    max_effect_delay_s: float = 2.0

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
                "max_effect_delay_s"}:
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
        if target_value is not None and (isinstance(target_value, bool) or not isinstance(target_value, (int, float, str))):
            raise ValueError("target_value must be numeric, categorical, or null")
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
            max_effect_delay_s=bounded("max_effect_delay_s", 2.0, 0, 30),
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


def _crop_box(image: Image.Image, region: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    w, h = image.size
    x, y, rw, rh = region
    return (max(0, int(x * w)), max(0, int(y * h)),
            min(w, max(1, int((x + rw) * w))), min(h, max(1, int((y + rh) * h))))


def _ocr_value(crop: Image.Image) -> tuple[float | None, float]:
    executable = shutil.which("tesseract")
    if not executable:
        return None, 0.0
    try:
        result = subprocess.run([executable, "stdin", "stdout", "--psm", "7", "-c",
                                 "tessedit_char_whitelist=0123456789.,/%-"],
                                input=_image_bytes(crop), capture_output=True, timeout=.45, check=False)
        text = result.stdout.decode("utf-8", errors="replace").strip().replace(",", "")
        match = re.search(r"-?\d+(?:\.\d+)?", text)
        if result.returncode != 0 or not match:
            return None, 0.0
        return float(match.group()), .72
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return None, 0.0


def _image_bytes(image: Image.Image) -> bytes:
    from io import BytesIO
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def extract_indicator(indicator: ProgressIndicator, screenshot: str | Path, *,
                      observation_id: str, captured_at_monotonic_s: float,
                      previous_screenshot: str | Path | None = None,
                      episode_id: str | None = None,
                      scene_id: str | None = None) -> IndicatorMeasurement:
    """CPU extraction for one localized indicator; safe to run in a worker thread."""
    started = time.perf_counter()
    path = Path(screenshot)
    try:
        with Image.open(path) as src:
            image = src.convert("RGB")
            box = _crop_box(image, indicator.region)
            crop = image.crop(box)
            if crop.width < 2 or crop.height < 2:
                raise ValueError("indicator region is too small")
            confidence = .85
            if indicator.extraction_method == "numeric_ocr":
                value, confidence = _ocr_value(crop)
            elif indicator.extraction_method == "color_fill":
                sample = crop.resize((min(64, crop.width), min(32, crop.height)))
                px = list(sample.get_flattened_data())
                background = tuple(sorted(p[i] for p in px)[len(px) // 2] for i in range(3))
                threshold = 35
                value = sum(sum((p[i] - background[i]) ** 2 for i in range(3)) ** .5 > threshold for p in px) / len(px)
                confidence = .68
            elif indicator.extraction_method == "connected_components":
                gray = crop.convert("L").resize((min(128, crop.width), min(128, crop.height)))
                pix = gray.load(); width, height = gray.size
                threshold = sum(gray.get_flattened_data()) / max(1, width * height)
                seen: set[tuple[int, int]] = set(); count = 0
                for yy in range(height):
                    for xx in range(width):
                        if (xx, yy) in seen or pix[xx, yy] >= threshold:
                            continue
                        count += 1; stack = [(xx, yy)]; seen.add((xx, yy)); area = 0
                        while stack:
                            cx, cy = stack.pop(); area += 1
                            for nx, ny in ((cx-1,cy),(cx+1,cy),(cx,cy-1),(cx,cy+1)):
                                if 0 <= nx < width and 0 <= ny < height and (nx,ny) not in seen and pix[nx,ny] < threshold:
                                    seen.add((nx,ny)); stack.append((nx,ny))
                        if area < 3:
                            count -= 1
                value, confidence = count, .55
            elif indicator.extraction_method == "spatial_measurement":
                sample = crop.resize((min(128, crop.width), min(128, crop.height))).convert("L")
                pixels = sample.load(); width, height = sample.size
                threshold = sum(sample.get_flattened_data()) / max(1, width * height)
                points = [(xx, yy) for yy in range(height) for xx in range(width) if pixels[xx, yy] < threshold]
                if points:
                    value = (sum(x for x, _ in points) / len(points) / max(1, width - 1),
                             sum(y for _, y in points) / len(points) / max(1, height - 1))
                    confidence = .5
                else:
                    value, confidence = None, 0.0
            elif indicator.extraction_method == "region_change":
                if previous_screenshot is None:
                    value, confidence = None, 0.0
                else:
                    with Image.open(previous_screenshot) as prior_src:
                        prior = prior_src.convert("RGB")
                        prior_crop = prior.crop(_crop_box(prior, indicator.region)).resize(crop.size)
                        value = float(ImageStat.Stat(ImageChops.difference(crop, prior_crop)).mean[0]) / 255
                        confidence = .8
            else:  # Compare against the discovery screenshot as a visual state template.
                source = Path(indicator.screenshot_provenance)
                if not source.is_absolute():
                    source = Path.cwd() / source
                with Image.open(source) as template_src:
                    template_image = template_src.convert("RGB")
                    template = template_image.crop(_crop_box(
                        template_image, indicator.region)).convert("L").resize((24, 24))
                observed = crop.convert("L").resize((24, 24))
                difference = ImageChops.difference(observed, template)
                mean_error = float(ImageStat.Stat(difference).mean[0]) / 255.0
                value, confidence = max(0.0, min(1.0, 1.0 - mean_error)), .72
            valid = value is not None
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                valid &= math.isfinite(float(value))
                if indicator.expected_min is not None:
                    valid &= float(value) >= indicator.expected_min
                if indicator.expected_max is not None:
                    valid &= float(value) <= indicator.expected_max
            return IndicatorMeasurement(indicator.indicator_id, value, confidence, observation_id,
                captured_at_monotonic_s, box, bool(valid), None if valid else "extraction unavailable or outside expected range", str(path), episode_id, scene_id,
                max(0.0, time.perf_counter() - started))
    except (OSError, ValueError, ZeroDivisionError) as exc:
        return IndicatorMeasurement(indicator.indicator_id, None, 0.0, observation_id,
            captured_at_monotonic_s, (0, 0, 0, 0), False, str(exc)[:160], str(path), episode_id, scene_id,
            max(0.0, time.perf_counter() - started))


def assess_change(indicator: ProgressIndicator, previous: Any, current: Any, *,
                  extraction_confidence: float, objective_relevance: float = 1.0) -> tuple[Classification, float, float, dict[str, float]]:
    """Return bounded objective progress using direction-aware semantics."""
    confidence = max(0.0, min(1.0, extraction_confidence * indicator.confidence * objective_relevance))
    if previous == current:
        return "neutral", 0.0, confidence, {"unchanged": 0.0}
    beneficial: bool | None = None
    magnitude = 1.0
    if indicator.reward_direction in {"increase", "decrease"} and isinstance(previous, (int, float)) and isinstance(current, (int, float)):
        delta = float(current) - float(previous)
        beneficial = delta > 0 if indicator.reward_direction == "increase" else delta < 0
        scale = max(1.0, abs(float(previous)), abs(float(current)))
        magnitude = min(1.0, abs(delta) / scale * 4.0)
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
            beneficial = new < old
            magnitude = min(1.0, abs(old-new) / max(1, abs(float(current))))
        except (TypeError, ValueError):
            beneficial = None
    elif indicator.reward_direction in {"state_transition", "event_occurrence"}:
        if indicator.reward_direction == "state_transition":
            beneficial = current == indicator.target_value if indicator.target_value is not None else None
        else:
            beneficial = True
    if beneficial is None:
        return "uncertain", 0.0, confidence * .5, {"direction_unknown": 0.0}
    importance = indicator.importance
    reward = max(-1.0, min(1.0, (magnitude or .1) * importance * confidence))
    classification: Classification = "beneficial" if beneficial else "detrimental"
    return classification, reward if beneficial else -reward, confidence, {
        "magnitude": magnitude, "importance": importance,
        "confidence": confidence, "objective_relevance": objective_relevance}


class ObjectiveRewardEngine:
    """Bounded async screenshot extraction and episode-local indicator tracking."""

    def __init__(self, *, enabled: bool = False, max_indicators: int = 12,
                 history_size: int = 8, max_pending: int = 12, max_workers: int = 2,
                 min_extraction_confidence: float = .45, confirmation_samples: int = 2,
                 max_measurement_age_s: float = .75, mode: str = "disabled"):
        if max_indicators < 1 or history_size < 2 or max_pending < 1 or max_workers < 1:
            raise ValueError("reward engine capacities must be positive; history_size must be >=2")
        if mode not in {"disabled", "observe", "learn", "coach"}:
            raise ValueError("reward mode must be disabled, observe, learn, or coach")
        self.enabled, self.mode = bool(enabled), mode
        self.max_indicators, self.history_size = max_indicators, history_size
        self.max_pending, self.max_workers = max_pending, max_workers
        self.min_extraction_confidence = min_extraction_confidence
        self.confirmation_samples = confirmation_samples
        if not math.isfinite(max_measurement_age_s) or max_measurement_age_s <= 0:
            raise ValueError("max_measurement_age_s must be positive and finite")
        self.max_measurement_age_s = max_measurement_age_s
        self.indicators: dict[str, ProgressIndicator] = {}
        self.measurements: dict[str, deque[IndicatorMeasurement]] = {}
        self._confirmed_measurements: dict[str, IndicatorMeasurement] = {}
        self.events: deque[RewardEvent] = deque(maxlen=256)
        self.last_measurements: list[IndicatorMeasurement] = []
        self.execution_history: deque[dict[str, Any]] = deque(maxlen=128)
        self._pending: dict[str, asyncio.Task] = {}
        self._previous_screenshot: str | None = None
        self._pending_values: dict[str, tuple[Any, int]] = {}
        self._seen_changes: set[str] = set()
        self._workers = asyncio.Semaphore(max_workers)
        self.metrics = {"discovered": 0, "scheduled": 0, "valid_measurements": 0,
            "invalid_measurements": 0, "stale_measurements": 0, "events": 0, "attributed": 0,
            "unattributed": 0, "applied_learning_updates": 0, "duplicate_updates": 0,
            "processing_latency_s": []}

    def reset(self) -> None:
        for task in self._pending.values():
            task.cancel()
        self._pending.clear(); self.indicators.clear(); self.measurements.clear()
        self.events.clear(); self.last_measurements.clear(); self.execution_history.clear(); self._pending_values.clear()
        self._confirmed_measurements.clear()
        self._seen_changes.clear(); self._previous_screenshot = None
        for key in self.metrics:
            self.metrics[key] = [] if key == "processing_latency_s" else 0

    def register(self, definitions: list[ProgressIndicator]) -> list[str]:
        accepted=[]
        for item in definitions:
            old=self.indicators.get(item.indicator_id)
            if old is not None and (old.objective_id != item.objective_id or old.category != item.category):
                continue  # stable identity cannot silently change meaning
            if old is None and len(self.indicators) >= self.max_indicators:
                break
            self.indicators[item.indicator_id] = item
            self.measurements.setdefault(item.indicator_id, deque(maxlen=self.history_size))
            accepted.append(item.indicator_id)
        self.metrics["discovered"] = len(self.indicators)
        return accepted

    def record_executions(self, observation: Any, *, scene_id: str | None,
                          context_key: str | None = None) -> None:
        outcome = getattr(observation, "action_outcome", None)
        if outcome is None:
            return
        executions = {str(row.get("execution_id")): row for row in outcome.execution_events
            if row.get("execution_id") and row.get("state") in {"running", "completed"} and not row.get("error")}
        dispatch_groups: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
        for event in outcome.input_events:
            execution_id = str(event.get("parent_execution_id") or event.get("execution_id") or "")
            if execution_id not in executions:
                continue
            action_index = str(event.get("action_index", ""))
            source_observation = str(event.get("source_observation_id") or observation.observation_id or "")
            dispatch_groups.setdefault((execution_id, source_observation, action_index), []).append(event)
        for (execution_id, source_observation, action_index), events in dispatch_groups.items():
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
            row = executions[execution_id]
            self.execution_history.append({**row, "execution_id": execution_id,
                "physical_dispatch_id": physical_id, "candidate_id": row.get("candidate_id") or events[0].get("candidate_id"),
                "action_index": action_index or None, "source_observation_id": source_observation,
                "action": events[0].get("action"), "dispatched_at": min(timestamps),
                "episode_id": observation.episode_id, "scene_id": scene_id,
                "context_key": context_key, "actual_input": True})

    def observe(self, observation: Any, *, scene_id: str | None,
                objective_ids: set[str] | None = None,
                lifecycle_state: str | None = None) -> list[RewardEvent]:
        """Schedule current screenshot work and return only already-finished results."""
        if not self.enabled or not self.indicators or not observation.screenshot_path:
            return []
        if lifecycle_state not in (None, "active"):
            return []
        now = time.monotonic(); screenshot = str(observation.screenshot_archive_path or observation.screenshot_path)
        emitted: list[RewardEvent] = []
        self.last_measurements = []
        for key, task in list(self._pending.items()):
            if not task.done():
                continue
            self._pending.pop(key, None)
            try:
                measurement = task.result()
            except (asyncio.CancelledError, Exception):
                continue
            self.metrics["processing_latency_s"].append(measurement.processing_latency_s)
            if (now - measurement.captured_at_monotonic_s > self.max_measurement_age_s or
                    (measurement.scene_id is not None and measurement.scene_id != scene_id)):
                self.metrics["stale_measurements"] += 1
                continue
            self.metrics["valid_measurements" if measurement.valid else "invalid_measurements"] += 1
            if not measurement.valid or measurement.confidence < self.min_extraction_confidence:
                self.last_measurements.append(measurement)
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
            if previous is None or previous.scene_id != measurement.scene_id or previous.episode_id != measurement.episode_id:
                self._confirmed_measurements[measurement.indicator_id] = measurement
                continue
            old_value = previous.value
            if old_value == measurement.value:
                self._pending_values.pop(indicator.indicator_id, None)
                self._confirmed_measurements[indicator.indicator_id] = measurement
                continue
            pending = self._pending_values.get(indicator.indicator_id)
            if measurement.confidence < .8:
                count = pending[1] + 1 if pending and pending[0] == measurement.value else 1
                self._pending_values[indicator.indicator_id] = (measurement.value, count)
                if count < self.confirmation_samples:
                    continue
            self._pending_values.pop(indicator.indicator_id, None)
            self._confirmed_measurements[indicator.indicator_id] = measurement
            identity = hashlib.sha256(f"{measurement.indicator_id}|{previous.observation_id}|{measurement.observation_id}|{old_value!r}|{measurement.value!r}".encode()).hexdigest()[:24]
            if identity in self._seen_changes:
                continue
            self._seen_changes.add(identity)
            relevance = 1.0 if objective_ids is None or indicator.objective_id in objective_ids else .5
            classification, reward, confidence, parts = assess_change(indicator, old_value,
                measurement.value, extraction_confidence=measurement.confidence,
                objective_relevance=relevance)
            eligible = [item for item in self.execution_history
                if item.get("episode_id") == observation.episode_id and item.get("actual_input")
                and item.get("scene_id") == measurement.scene_id
                and previous.captured_at_monotonic_s <= float(item.get("dispatched_at", 0)) <= measurement.captured_at_monotonic_s
                and measurement.captured_at_monotonic_s - float(item.get("dispatched_at", 0)) <= indicator.max_effect_delay_s]
            winner = eligible[0] if len(eligible) == 1 else None
            attribution_confidence = .85 if winner else 0.0
            event = RewardEvent(identity, indicator.indicator_id, indicator.objective_id,
                old_value, measurement.value, classification, reward, confidence,
                measurement.confidence, indicator.confidence * relevance,
                attribution_confidence, measurement.observation_id,
                previous.observation_id, measurement.screenshot_path, measurement.scene_id,
                str(winner.get("context_key")) if winner and winner.get("context_key") else None,
                (str(winner["execution_id"]),) if winner else (),
                str(winner.get("candidate_id")) if winner and winner.get("candidate_id") else None,
                parts, f"{indicator.label} changed {old_value!r} -> {measurement.value!r}; {classification}")
            if winner:
                started_at = winner.get("started_at_monotonic_s", winner.get("start_monotonic_s", winner["dispatched_at"]))
                event = replace(event,
                    attributed_dispatch_ids=(str(winner["physical_dispatch_id"]),),
                    execution_type=str(winner.get("execution_type") or winner.get("program_type") or
                        ("generated_controller" if winner.get("controller_id") not in {None, "hybrid-cpu-explorer-async-vlm-v3"} else "cpu_action")),
                    execution_elapsed_s=max(0.0, measurement.captured_at_monotonic_s - float(started_at)),
                    execution_terminal_state=str(winner.get("state") or "unknown"))
            self.events.append(event); emitted.append(event); self.metrics["events"] += 1
            self.metrics["attributed" if winner else "unattributed"] += 1
        # Never enqueue duplicate work for an indicator or retain a backlog of screenshots.
        if len(self._pending) < min(self.max_pending, self.max_indicators):
            for ident, indicator in self.indicators.items():
                if any(key.startswith(ident + "|") for key in self._pending):
                    continue
                key = f"{ident}|{observation.observation_id}"
                captured = float(observation.captured_at_monotonic_s or now)
                task = asyncio.create_task(self._extract(indicator, screenshot,
                    observation.observation_id or f"step:{observation.step_index}", captured,
                    self._previous_screenshot, observation.episode_id, scene_id))
                self._pending[key] = task; self.metrics["scheduled"] += 1
        self._previous_screenshot = screenshot
        return emitted

    async def _extract(self, indicator: ProgressIndicator, screenshot: str,
                       observation_id: str, captured: float,
                       previous_screenshot: str | None, episode_id: str | None,
                       scene_id: str | None) -> IndicatorMeasurement:
        async with self._workers:
            return await asyncio.to_thread(extract_indicator, indicator, screenshot,
                observation_id=observation_id, captured_at_monotonic_s=captured,
                previous_screenshot=previous_screenshot, episode_id=episode_id,
                scene_id=scene_id)


__all__ = ["ProgressIndicator", "IndicatorMeasurement", "RewardEvent",
           "ObjectiveRewardEngine", "extract_indicator", "assess_change",
           "INDICATOR_SCHEMA"]
