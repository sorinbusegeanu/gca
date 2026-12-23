"""Small aggregate-only metrics for paired OCR observations."""
from __future__ import annotations

from difflib import SequenceMatcher
import re
from typing import Any


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1,
        int((percentile / 100.0) * len(ordered) + 0.999999) - 1))
    return ordered[index]


def _normalized(text: str) -> str:
    return " ".join(re.findall(r"\w+", str(text).casefold()))


class OCRComparisonMetrics:
    """Accumulate numeric metrics only; OCR text is not retained."""

    def __init__(self) -> None:
        self.paired = 0
        self.text_present = {"tesseract": 0, "ppocr": 0}
        self.recognized_tokens = {"tesseract": 0, "ppocr": 0}
        self.ppocr_regions = 0
        self.both_text_present = 0
        self.exact_agreements = 0
        self.similarity_total = 0.0
        self.similarity_count = 0
        self.latencies = {"tesseract": [], "ppocr": []}
        self.lifecycle = {"tesseract_only": 0, "ppocr_only": 0,
            "agree": 0, "conflict": 0, "neither": 0,
            "ppocr_changed_combined_state": 0,
            "tesseract_changed_combined_state": 0}

    def record(self, *, tesseract_text: str, ppocr_text: str,
               tesseract_latency_ms: float | None, ppocr_latency_ms: float | None,
               tesseract_state: str, ppocr_state: str, combined_state: str,
               ppocr_region_count: int = 0) -> None:
        self.paired += 1
        texts = {"tesseract": _normalized(tesseract_text),
            "ppocr": _normalized(ppocr_text)}
        for name, text in texts.items():
            self.text_present[name] += bool(text)
            self.recognized_tokens[name] += len(text.split())
        self.ppocr_regions += max(0, int(ppocr_region_count))
        if all(texts.values()):
            self.both_text_present += 1
            self.exact_agreements += texts["tesseract"] == texts["ppocr"]
            self.similarity_total += SequenceMatcher(None, texts["tesseract"],
                texts["ppocr"]).ratio()
            self.similarity_count += 1
        for name, value in (("tesseract", tesseract_latency_ms),
                            ("ppocr", ppocr_latency_ms)):
            try:
                latency = float(value)
            except (TypeError, ValueError):
                continue
            if latency >= 0:
                self.latencies[name].append(latency)
        left, right = str(tesseract_state), str(ppocr_state)
        if left == "unknown" and right == "unknown":
            self.lifecycle["neither"] += 1
        elif left == "unknown":
            self.lifecycle["ppocr_only"] += 1
        elif right == "unknown":
            self.lifecycle["tesseract_only"] += 1
        elif left == right:
            self.lifecycle["agree"] += 1
        else:
            self.lifecycle["conflict"] += 1
        self.lifecycle["ppocr_changed_combined_state"] += combined_state != left
        self.lifecycle["tesseract_changed_combined_state"] += combined_state != right

    def summary(self) -> dict[str, Any]:
        paired = self.paired
        return {
            "paired_observations": paired,
            "accuracy_ground_truth_available": False,
            "exact_text_agreement_pct": (100.0 * self.exact_agreements /
                self.similarity_count if self.similarity_count else None),
            "mean_character_similarity_pct": (100.0 * self.similarity_total /
                self.similarity_count if self.similarity_count else None),
            "nonempty_transcript_pct": {name: (100.0 * count / paired if paired else None)
                for name, count in self.text_present.items()},
            "recognized_token_counts": dict(self.recognized_tokens),
            "ppocr_region_count": self.ppocr_regions,
            "both_text_present_count": self.both_text_present,
            "latency_ms": {name: {"count": len(values),
                "mean": (sum(values) / len(values) if values else None),
                "p50": _percentile(values, 50), "p95": _percentile(values, 95)}
                for name, values in self.latencies.items()},
            "hypothetical_lifecycle_decision_counts": dict(self.lifecycle),
        }
