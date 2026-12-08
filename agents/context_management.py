"""Deterministic token budgeting for provider-ready multimodal chat requests."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import json
import math
import re
from functools import lru_cache
from typing import Any, Callable, Iterable

from .types import ContextEntry


@dataclass(frozen=True, slots=True)
class ContextEstimate:
    model: str
    context_capacity: int
    capacity_source: str
    message_count: int
    text_input_tokens: int
    image_input_tokens: int
    schema_tool_tokens: int
    completion_tokens: int
    total_input_tokens: int
    total_tokens: int
    utilization: float

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


class ContextOverflowError(RuntimeError):
    """A request cannot fit the model context, locally or per provider response."""

    def __init__(self, message: str, estimate: ContextEstimate, *,
                 provider_reported: bool = False, recoverable: bool = True):
        super().__init__(message)
        self.estimate = estimate
        self.provider_reported = provider_reported
        self.recoverable = recoverable


def _positive_int(value: Any) -> int | None:
    try:
        result = int(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return result if result > 0 else None


def _walk_images(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        if value.get("type") in {"image_url", "input_image"}:
            yield value
        for child in value.values():
            yield from _walk_images(child)
    elif isinstance(value, (list, tuple)):
        for child in value:
            yield from _walk_images(child)


def _text_fragments(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, child in value.items():
            if key in {"url", "image_url", "data", "image"}:
                continue
            if isinstance(child, str):
                yield key
                yield child
            else:
                yield key
                yield from _text_fragments(child)
    elif isinstance(value, (list, tuple)):
        for child in value:
            yield from _text_fragments(child)


def _fallback_tokens(text: str) -> int:
    # English prose averages more than four characters per token; 3 chars/token
    # deliberately overestimates structured and non-English text.
    return math.ceil(len(text) / 3) if text else 0


@lru_cache(maxsize=8)
def _load_local_tokenizer(name: str) -> Any | None:
    try:
        from transformers import AutoTokenizer
        return AutoTokenizer.from_pretrained(name, local_files_only=True)
    except Exception:
        return None


@lru_cache(maxsize=8)
def _load_local_processor(name: str) -> Any | None:
    try:
        from transformers import AutoProcessor
        return AutoProcessor.from_pretrained(name, local_files_only=True)
    except Exception:
        return None


class ContextManager:
    """Resolve a safe context limit, estimate complete requests and compact history."""

    _ESSENTIAL_FIELDS = frozenset({
        "current", "current_objective", "objective", "current_state", "game_state",
        "actionable_guidance", "previous_strategic_guidance", "learned_mechanics",
        "mechanics", "response_contract", "notes", "review", "current_screenshot",
        "public_instructions", "allowed_controls", "cpu_candidates", "cpu_action_candidates",
        "runtime_constraints", "held_state", "program_left", "last_action", "action_outcome",
        "timing", "provisional_objective", "previous_objective_model", "active_strategic_state",
        "execution_behaviors", "learned_gameplay_knowledge", "game_knowledge",
        "public_game_instructions", "recent_actions", "previous_coaching",
        "spatial_world_model", "objective_indicator_context", "visual_entity_context",
        "objective_reward_context", "tactical_memory", "focused_request_context",
        "objective_retry_feedback",
    })
    _LOW_RELEVANCE_FIELDS = frozenset({
        "recent_execution_effect", "execution_effect", "feedback", "old_knowledge",
        "recent_effects", "temporal_memory",
    })

    def __init__(self, *, model: str, context_capacity: int | None = None,
                 backend_capacity: int | None = None, provider_capacity: int | None = None,
                 fallback_capacity: int = 8192,
                 tokenizer: Callable[[str], int] | Any | None = None,
                 image_processor: Any | str | None = None,
                 image_token_estimator: Callable[[dict[str, Any], str], int] | None = None):
        self.model = str(model)
        capacities = [("catalogue", _positive_int(context_capacity)),
                      ("backend", _positive_int(backend_capacity)),
                      ("provider", _positive_int(provider_capacity))]
        known = [(source, value) for source, value in capacities if value]
        if known:
            self.capacity_source, self.capacity = min(known, key=lambda row: row[1])
        else:
            self.capacity_source, self.capacity = "fallback", max(1, int(fallback_capacity))
        self.tokenizer = (_load_local_tokenizer(tokenizer)
            if isinstance(tokenizer, str) and tokenizer else tokenizer)
        self.image_processor = (_load_local_processor(image_processor)
            if isinstance(image_processor, str) and image_processor else image_processor)
        self.image_token_estimator = image_token_estimator

    def _tokens(self, text: str) -> int:
        if self.tokenizer is None:
            return _fallback_tokens(text)
        try:
            if callable(self.tokenizer):
                count = self.tokenizer(text)
            elif callable(getattr(self.tokenizer, "encode", None)):
                count = len(self.tokenizer.encode(text, add_special_tokens=False))
            else:
                return _fallback_tokens(text)
            return max(0, int(count))
        except Exception:
            return _fallback_tokens(text)

    def _image_tokens(self, image: dict[str, Any]) -> int:
        if self.image_token_estimator:
            try:
                return max(0, int(self.image_token_estimator(image, self.model)))
            except Exception:
                pass
        if self.image_processor is not None:
            try:
                import base64
                from io import BytesIO
                from PIL import Image
                image_url = image.get("image_url")
                url = (image_url.get("url") if isinstance(image_url, dict) else
                       image.get("url"))
                if isinstance(url, str) and url.startswith("data:") and "," in url:
                    raw = base64.b64decode(url.split(",", 1)[1])
                    with Image.open(BytesIO(raw)) as source:
                        pixels = source.convert("RGB")
                    processed = self.image_processor(images=pixels, return_tensors="pt")
                    grid = processed.get("image_grid_thw") if hasattr(processed, "get") else None
                    if grid is not None:
                        try:
                            values = grid.tolist()
                            merge = int(getattr(getattr(self.image_processor, "image_processor", None),
                                                "merge_size", 1) or 1)
                            return max(1, sum(int(t) * int(h) * int(w)
                                              for t, h, w in values) // (merge * merge))
                        except Exception:
                            pass
                    pixel_values = processed.get("pixel_values") if hasattr(processed, "get") else None
                    shape = getattr(pixel_values, "shape", ())
                    if len(shape) >= 3:
                        return max(1, int(shape[-2]) * int(shape[-1]) // 196)
            except Exception:
                pass
        detail = "auto"
        image_url = image.get("image_url")
        if isinstance(image_url, dict):
            detail = str(image_url.get("detail") or "auto").lower()
        # Conservative OpenAI-style image estimates when a local processor is not
        # available. A per-model callback can replace this estimate.
        return {"low": 256, "high": 2048, "original": 2048}.get(detail, 1024)

    def estimate(self, payload: dict[str, Any]) -> ContextEstimate:
        messages = payload.get("messages") or []
        message_count = len(messages) if isinstance(messages, list) else 0
        text = "\n".join(_text_fragments(messages))
        # Include non-message request metadata only for schema/tool contracts and
        # template configuration; do not count base64 image data as text.
        schema = {key: payload[key] for key in ("response_format", "tools", "tool_choice")
                  if key in payload}
        template = {key: payload[key] for key in ("chat_template_kwargs", "template")
                    if key in payload}
        text_tokens = self._tokens(text) + message_count * 4 + self._tokens(json.dumps(
            template, ensure_ascii=False, sort_keys=True, default=str))
        schema_tokens = self._tokens(json.dumps(schema, ensure_ascii=False, sort_keys=True,
                                                default=str)) if schema else 0
        images = list(_walk_images(messages))
        image_tokens = sum(self._image_tokens(image) for image in images)
        completion = _positive_int(payload.get("max_tokens") or payload.get("max_completion_tokens")) or 0
        input_tokens = text_tokens + schema_tokens + image_tokens
        total = input_tokens + completion
        return ContextEstimate(
            self.model, self.capacity, self.capacity_source, message_count,
            text_tokens, image_tokens, schema_tokens, completion, input_tokens,
            total, total / self.capacity,
        )

    def validate(self, payload: dict[str, Any]) -> ContextEstimate:
        estimate = self.estimate(payload)
        if estimate.total_tokens > estimate.context_capacity:
            raise ContextOverflowError(
                f"request estimate {estimate.total_tokens} exceeds context capacity "
                f"{estimate.context_capacity}", estimate, recoverable=False)
        return estimate

    @classmethod
    def compact_context_entries(cls, entries: Iterable[ContextEntry], *, stage: int
                                 ) -> list[ContextEntry]:
        """Apply one deterministic compaction stage to supplied historical context."""
        rows = list(entries)
        if stage <= 0:
            return rows
        if stage >= 1:
            seen: set[tuple[str, str]] = set()
            unique_reversed: list[ContextEntry] = []
            for entry in reversed(rows):
                marker = (entry.field or "", entry.text or entry.image_path or "")
                if marker[1] and marker in seen:
                    continue
                if marker[1]:
                    seen.add(marker)
                unique_reversed.append(entry)
            rows = list(reversed(unique_reversed))
            history_fields = {"step", "screen", "note", "feedback", "action"}
            blocks: list[list[ContextEntry]] = []
            outside: list[ContextEntry] = []
            current_block: list[ContextEntry] | None = None
            for entry in rows:
                if entry.field == "step":
                    current_block = []
                    blocks.append(current_block)
                if current_block is not None and entry.field in history_fields:
                    current_block.append(entry)
                elif entry.field not in history_fields:
                    outside.append(entry)
            if len(blocks) > 3:
                rows = [entry for block in blocks[-3:] for entry in block] + outside
        if stage >= 2:
            rows = [entry for entry in rows if not (
                entry.type == "image" and (entry.field or "").lower() not in cls._ESSENTIAL_FIELDS
            )]
        if stage >= 3:
            rows = [entry for entry in rows if (entry.field or "").lower()
                    not in cls._LOW_RELEVANCE_FIELDS]
        if stage >= 4:
            historical: list[str] = []
            retained: list[ContextEntry] = []
            for entry in rows:
                field = (entry.field or "").lower()
                if entry.type == "text" and field not in cls._ESSENTIAL_FIELDS and entry.text:
                    historical.append(json.dumps({"field": field, "text": entry.text},
                                                  ensure_ascii=False))
                else:
                    retained.append(entry)
            if historical:
                summary = json.dumps({"historical_context": historical[-8:]},
                                     ensure_ascii=False)
                retained.append(ContextEntry("text", "user", text=summary[:1800],
                                             field="history_summary"))
            rows = retained
        return rows

    def compact_to_fit(self, entries: Iterable[ContextEntry],
                       build_payload: Callable[[list[ContextEntry]], dict[str, Any]]
                       ) -> tuple[list[ContextEntry], ContextEstimate, list[dict[str, Any]]]:
        current = list(entries)
        events: list[dict[str, Any]] = []
        for stage in range(5):
            estimate = self.estimate(build_payload(current))
            if estimate.total_tokens <= estimate.context_capacity:
                return current, estimate, events
            if stage == 4:
                break
            before = estimate.total_tokens
            updated = self.compact_context_entries(current, stage=stage + 1)
            if updated == current:
                continue
            current = updated
            after = self.estimate(build_payload(current)).total_tokens
            events.append({"stage": stage + 1, "context_tokens_before": before,
                           "context_tokens_after": after})
        estimate = self.estimate(build_payload(current))
        if estimate.total_tokens > estimate.context_capacity:
            raise ContextOverflowError("essential request context exceeds model capacity",
                                       estimate, recoverable=False)
        return current, estimate, events


def normalize_provider_overflow(message: str, *, status_code: int | None = None) -> bool:
    text = str(message).casefold()
    markers = ("context length", "context_length", "maximum context", "context window",
               "too many tokens", "prompt is too long", "input is too long",
               "exceeds the model's maximum", "token limit exceeded")
    return status_code == 413 or any(marker in text for marker in markers)


def validate_structured_value(value: Any, schema: dict[str, Any]) -> str | None:
    """Validate the JSON Schema subset used by GCA response contracts."""
    if not isinstance(schema, dict):
        return "response schema is not an object"
    if "const" in schema and value != schema["const"]:
        return "value does not match required constant"
    if isinstance(schema.get("enum"), list) and value not in schema["enum"]:
        return "value is outside the allowed enum"
    for branch_name in ("oneOf", "anyOf"):
        branches = schema.get(branch_name)
        if isinstance(branches, list):
            matches = [validate_structured_value(value, branch) is None for branch in branches]
            if (sum(matches) != 1 if branch_name == "oneOf" else not any(matches)):
                return f"value does not satisfy {branch_name} response contract"
    expected = schema.get("type")
    type_matches = {
        "object": lambda x: isinstance(x, dict),
        "array": lambda x: isinstance(x, list),
        "string": lambda x: isinstance(x, str),
        "integer": lambda x: isinstance(x, int) and not isinstance(x, bool),
        "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
        "boolean": lambda x: isinstance(x, bool),
        "null": lambda x: x is None,
    }
    if isinstance(expected, str):
        expected_types = [expected]
    elif isinstance(expected, list) and all(isinstance(item, str) for item in expected):
        expected_types = expected
    elif expected is None:
        expected_types = []
    else:
        return "response schema type must be a string or array of strings"
    unknown_types = [item for item in expected_types if item not in type_matches]
    if unknown_types:
        return f"unsupported response schema type(s): {', '.join(unknown_types)}"
    if expected_types and not any(type_matches[item](value) for item in expected_types):
        expected_label = " or ".join(expected_types)
        return f"expected one of {expected_label}, received {type(value).__name__}"
    if isinstance(value, dict):
        missing = [key for key in schema.get("required", []) if key not in value]
        if missing:
            return f"missing required field(s): {', '.join(missing)}"
        properties = schema.get("properties") if isinstance(schema.get("properties"), dict) else {}
        if schema.get("additionalProperties") is False:
            extra = sorted(set(value) - set(properties))
            if extra:
                return f"unexpected field(s): {', '.join(extra)}"
        for key, item in value.items():
            if key in properties:
                error = validate_structured_value(item, properties[key])
                if error:
                    return f"{key}: {error}"
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for index, item in enumerate(value):
            error = validate_structured_value(item, schema["items"])
            if error:
                return f"item {index}: {error}"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            return "value is below minimum"
        if "maximum" in schema and value > schema["maximum"]:
            return "value exceeds maximum"
    if isinstance(value, str):
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            return "string exceeds maximum length"
        if "minLength" in schema and len(value) < schema["minLength"]:
            return "string is shorter than minimum length"
    if isinstance(value, list):
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            return "array exceeds maximum item count"
        if "minItems" in schema and len(value) < schema["minItems"]:
            return "array has fewer than minimum items"
    return None


__all__ = ["ContextEstimate", "ContextManager", "ContextOverflowError",
           "normalize_provider_overflow", "validate_structured_value"]
