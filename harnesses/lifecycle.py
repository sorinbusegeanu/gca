"""Screenshot-led lifecycle and visible rejection recognition.

OCR is an optional, background enhancement. The control loop consumes cached
text only; missing OCR never delays browser input.
"""
from __future__ import annotations

import asyncio
import csv
import json
import logging
import re
import shutil
import subprocess
import time
import hashlib
import math
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from collections import deque
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path
from typing import Any

from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageStat

from harnesses.actions import normalize_key, validate_competition_actions
from harnesses.cpu.perception import OBSERVATION_IMAGE_CACHE

LOGGER = logging.getLogger(__name__)


_START = re.compile(r"\b(title|press .{1,18} to start|click .{1,18} to start|start game|new game)\b", re.I)
_PLAY_MENU = re.compile(r"\bplay\b", re.I)
_MENU_CONTEXT = re.compile(r"\b(settings|credits|options)\b", re.I)
_CONTROL_INSTRUCTION_CONTEXT = re.compile(
    r"\b(?:use\s+.{0,35}(?:wasd|arrow\s+keys|keyboard)|"
    r"(?:wasd|arrow\s+keys).{0,45}(?:move|steer|aim)|"
    r"(?:aim|shoot|fire).{0,35}mouse)\b", re.I)
_FAIL = re.compile(r"\b(game over|you died|dead|try again|failed|failure|restart)\b", re.I)
_SUCCESS = re.compile(r"\b(level complete|level completed|you win|victory|mission complete|success)\b", re.I)
_OVERLAY = re.compile(r"\b(pause|paused|resume|continue|settings|confirm|cancel|dialog)\b", re.I)
_LOADING = re.compile(r"\b(loading|please wait|connecting|starting|preparing)\b", re.I)
_ACTIVE_HUD = re.compile(r"\b(?:score|health|lives?|battery|energy|floor|level)\s*[:#]?\s*\d+", re.I)
_REJECTION = re.compile(
    r"\b(can't|cannot|invalid|not allowed|can't use|cannot use|blocked|no space|"
    r"can't dig|cannot dig|failed interaction)\b|"
    # OCR of collision feedback is often imperfect (e.g. "run inte a wall").
    # Require a collision verb near a physical barrier term so ordinary scene
    # descriptions such as "a wall is ahead" do not count as rejection.
    r"\b(?:run|ran|bump(?:ed)?|hit)\w*\b.{0,24}\b(?:wall|obstacle)\b",
    re.I,
)
_PRESS_KEY = re.compile(
    r"\bpress\s+['\"`‘’“”]*(space(?:bar)?|enter|return|escape|esc|[a-z])"
    r"['\"`‘’“”]*(?=\s|$)", re.I)
_RESTART_COMMAND = re.compile(
    r"\bpress\s+['\"`‘’“”]*(?:space(?:bar)?|enter|return|escape|esc|[a-z])['\"`‘’“”]*"
    r"\s+to\s+(?:restart|play\s+again|start\s+over|try\s+again)\b", re.I)
_KEY_START = re.compile(
    r"\bpress\s+(any\s+key|space(?:bar)?|enter|return|escape|esc|[a-z])"
    r"\s+to\s+(?:start|begin|play)\b", re.I)
_CLICK_START = re.compile(r"\b(click|tap)\b.{0,30}\b(start|begin|play|continue)\b", re.I)
LIFECYCLE_LABELS = ("title", "overlay", "loading", "active", "failure", "success", "recovery", "uncertain")
LIFECYCLE_ALIASES = {"active gameplay": "active", "active_gameplay": "active",
                     "in game": "active", "gameplay": "active"}


def normalize_lifecycle_label(label: Any) -> str | None:
    if not isinstance(label, str):
        return None
    normalized = re.sub(r"[\s_-]+", " ", label.strip().casefold())
    normalized = LIFECYCLE_ALIASES.get(normalized, normalized)
    return normalized if normalized in LIFECYCLE_LABELS else None


@dataclass(frozen=True, slots=True)
class LifecycleDecision:
    state: str
    action: dict[str, Any] | None = None
    transition: str | None = None
    recovery_failed: bool = False
    confidence: float = 0.0
    evidence: tuple[str, ...] = ()
    control_required: bool = False
    escalate: bool = False
    # OCR findings belong to the immutable source frame. They can describe a
    # short-lived source state without overriding the current state selected
    # from newer evidence.
    source_recognition: dict[str, Any] | None = None
    confirmation_gates: dict[str, Any] | None = None


@dataclass(slots=True)
class RecoveryProgram:
    owner: str
    deadline: float
    macro: bool
    dispatch_ids: set[str | float]
    first_dispatch: float | None = None


@dataclass(frozen=True, slots=True)
class VisualSignature:
    signature_id: str
    kind: str
    label: str
    meaning: str
    region: tuple[float, float, float, float]
    visual_anchor: str
    associated_action: dict[str, Any] | None
    observation_id: str
    scene_id: str | None
    confidence: float
    template_bytes: bytes
    color_template_bytes: bytes
    quality: float


class VisualKnowledgeMemory:
    """Bounded per-episode visual signatures learned from VLM-grounded frames."""

    def __init__(self, *, max_signatures: int = 48, similarity_threshold: float = 0.95,
                 minimum_confidence: float = 0.7, conflict_margin: float = 0.035):
        self.max_signatures = max(1, max_signatures)
        self.similarity_threshold = similarity_threshold
        self.minimum_confidence = minimum_confidence
        self.conflict_margin = conflict_margin
        self._items: list[VisualSignature] = []
        self._relocated_regions: dict[str, tuple[float, float, float, float]] = {}

    def clear(self) -> None:
        self._items.clear()
        self._relocated_regions.clear()

    @staticmethod
    def _similarity(signature: VisualSignature, image, color, box) -> float:
        # ImageChops performs the per-pixel absolute difference in Pillow's
        # native code. The previous Python generator walked up to 4,096
        # channel values for every signature on every 200 ms decision.
        gray_crop = image.crop(box).resize((32, 32), Image.Resampling.BILINEAR)
        color_crop = color.crop(box).resize((32, 32), Image.Resampling.BILINEAR)
        gray_template, color_template = VisualKnowledgeMemory._template_images(
            signature.template_bytes, signature.color_template_bytes)
        gray_similarity = 1.0 - ImageStat.Stat(
            ImageChops.difference(gray_template, gray_crop)).mean[0] / 255.0
        color_difference = ImageChops.difference(color_template, color_crop)
        color_similarity = 1.0 - sum(ImageStat.Stat(color_difference).mean) / (3.0 * 255.0)
        return 0.4 * gray_similarity + 0.6 * color_similarity

    @staticmethod
    @lru_cache(maxsize=256)
    def _template_images(gray_bytes: bytes, color_bytes: bytes):
        """Reuse immutable Pillow templates across repeated per-frame matches."""
        return (Image.frombytes("L", (32, 32), gray_bytes),
                Image.frombytes("RGB", (32, 32), color_bytes))

    @staticmethod
    def _has_rejection_color_evidence(signature: VisualSignature, color, box) -> bool:
        """Require a learned chromatic cue if the template contains one."""
        template = Image.frombytes("RGB", (32, 32), signature.color_template_bytes)
        template_chroma = VisualKnowledgeMemory._chromatic_fraction(template)
        if template_chroma < .01:
            return True
        current = color.crop(box).resize((32, 32), Image.Resampling.BILINEAR).tobytes()
        current_image = Image.frombytes("RGB", (32, 32), current)
        current_chroma = VisualKnowledgeMemory._chromatic_fraction(current_image)
        return current_chroma >= max(.005, template_chroma * .25)

    @staticmethod
    def _chromatic_fraction(image) -> float:
        """Fraction of visibly chromatic pixels using Pillow's native image ops."""
        red, green, blue = image.split()
        maximum = ImageChops.lighter(ImageChops.lighter(red, green), blue)
        minimum = ImageChops.darker(ImageChops.darker(red, green), blue)
        chroma = ImageChops.subtract(maximum, minimum)
        chroma_mask = chroma.point(bytes(0 if value < 48 else 255 for value in range(256)))
        brightness_mask = maximum.point(bytes(0 if value < 80 else 255 for value in range(256)))
        visible = ImageChops.multiply(chroma_mask, brightness_mask)
        return ImageStat.Stat(visible).mean[0] / 255.0

    @classmethod
    def _relocated_rejection_match(cls, signature, image, color):
        """Match a VLM-grounded notice near its learned spatial action anchor."""
        action = signature.associated_action or {}
        if action.get('action') not in {'click', 'click_hold'}:
            return None
        width, height = image.size
        x, y, w, h = signature.region
        rw = round((x + w) * width) - round(x * width)
        rh = round((y + h) * height) - round(y * height)
        # The indicator may animate vertically; use a narrow x band at the
        # learned horizontal anchor and a bounded vertical search.
        left_center = round((x + w/2) * width)
        lefts = range(max(0, left_center - rw//2 - 8), min(width-rw, left_center-rw//2+8)+1, 8)
        center_y = y + h/2
        tops = range(max(0, round((center_y-.25)*height)),
                     min(height-rh, round((center_y+.25)*height))+1, 6)
        lefts = tuple(lefts)
        tops = tuple(tops)
        if not lefts or not tops:
            return None
        # Score a sparse vertical grid first, then refine around its strongest
        # candidate. Relocation is evaluated on every decision while a cue is
        # absent; scanning every six pixels multiplied by repeated Pillow
        # crops made one rejection signature consume a substantial fraction of
        # the 200 ms CPU decision budget. This bounds comparisons while still
        # covering the full region and retaining six-to-eight pixel refinement.
        coarse_tops = list(range(tops[0], tops[-1] + 1, 36))
        if coarse_tops[-1] != tops[-1]:
            coarse_tops.append(tops[-1])
        best_score, best_box = 0.0, None
        coarse_scores = []
        evaluated = set()

        def evaluate(top_values):
            nonlocal best_score, best_box
            for left in lefts:
                for top in top_values:
                    if (left, top) in evaluated:
                        continue
                    evaluated.add((left, top))
                    box = (left, top, left+rw, top+rh)
                    score = cls._similarity(signature, image, color, box)
                    if top in coarse_tops:
                        coarse_scores.append((score, top))
                    if (score > best_score and (score < .90 or
                            cls._has_rejection_color_evidence(signature, color, box))):
                        best_score, best_box = score, box

        evaluate(coarse_tops)
        refinement_seeds = []
        for score, top in sorted(coarse_scores, reverse=True):
            if all(abs(top - prior) >= 36 for prior in refinement_seeds):
                refinement_seeds.append(top)
                if len(refinement_seeds) == 2:
                    break
        for seed in refinement_seeds:
            refine_min = max(tops[0], seed - 36)
            refine_max = min(tops[-1], seed + 36)
            refine_tops = list(range(refine_min, refine_max + 1, 6))
            if refine_tops[-1] != refine_max:
                refine_tops.append(refine_max)
            evaluate(refine_tops)
        if best_box is None:
            return None
        return best_score, (best_box[0]/width, best_box[1]/height,
                            (best_box[2]-best_box[0])/width,
                            (best_box[3]-best_box[1])/height)

    def summaries(self) -> list[dict[str, Any]]:
        """Return bounded semantic memory without exposing retained image bytes."""
        return [{"signature_id": item.signature_id, "kind": item.kind,
                 "label": item.label, "meaning": item.meaning,
                 "region": item.region, "visual_anchor": item.visual_anchor,
                 "associated_action": item.associated_action,
                 "observation_id": item.observation_id,
                 "confidence": item.confidence}
                for item in self._items]

    def action_hints(self, match: dict[str, Any]) -> list[dict[str, Any]]:
        """Return chronologically learned actions for the same visual cue class."""
        kind, label = match.get('kind'), match.get('label')
        values = [item for item in self._items if item.kind == kind and item.label == label
                  and item.associated_action]
        values.reverse()
        return [item.associated_action for item in values]

    @staticmethod
    def _templates(path: Path, region: tuple[float, float, float, float]) -> tuple[bytes, bytes, float]:
        color = OBSERVATION_IMAGE_CACHE.load(path)
        image = color.convert("L")
        width, height = image.size
        x, y, w, h = region
        bounds = (round(x * width), round(y * height), round((x + w) * width),
                  round((y + h) * height))
        box = (max(0, bounds[0]), max(0, bounds[1]), min(width, bounds[2]),
               min(height, bounds[3]))
        gray_crop = image.crop(box).resize((32, 32), Image.Resampling.BILINEAR)
        color_crop = color.crop(box).resize((32, 32), Image.Resampling.BILINEAR)
        quality = sum(ImageStat.Stat(color_crop).stddev) / 3.0
        return gray_crop.tobytes(), color_crop.tobytes(), quality

    @staticmethod
    def _localized_active_region(path: Path, region: tuple[float, float, float, float]):
        """Choose a compact high-detail patch when a finding covers most of the screen."""
        x, y, width, height = region
        if width * height <= 0.25:
            return region
        image = OBSERVATION_IMAGE_CACHE.load(path)
        bounds = (round(x * image.width), round(y * image.height),
                  round((x + width) * image.width), round((y + height) * image.height))
        bounds = (max(0, bounds[0]), max(0, bounds[1]),
                  min(image.width, bounds[2]), min(image.height, bounds[3]))
        source_width, source_height = bounds[2] - bounds[0], bounds[3] - bounds[1]
        patch_w = max(24, min(source_width, round(image.width * 0.20)))
        patch_h = max(24, min(source_height, round(image.height * 0.20)))
        stride_x, stride_y = max(8, patch_w // 4), max(8, patch_h // 4)
        candidates = []
        last_x, last_y = max(bounds[0], bounds[2] - patch_w), max(bounds[1], bounds[3] - patch_h)
        for py in range(bounds[1], last_y + 1, stride_y):
            for px in range(bounds[0], last_x + 1, stride_x):
                box = (px, py, min(bounds[2], px + patch_w), min(bounds[3], py + patch_h))
                crop = image.crop(box).resize((32, 32), Image.Resampling.BILINEAR)
                detail = sum(ImageStat.Stat(crop).stddev) / 3.0
                candidates.append((detail, box))
        if not candidates:
            return region
        _, box = max(candidates, key=lambda item: item[0])
        return (box[0] / image.width, box[1] / image.height,
                (box[2] - box[0]) / image.width, (box[3] - box[1]) / image.height)

    def learn(self, path: Path | str, finding: dict[str, Any], *,
              observation_id: str, scene_id: str | None) -> VisualSignature | None:
        try:
            label = (normalize_lifecycle_label(finding.get("label"))
                     if finding.get("kind") == "lifecycle" else finding.get("label"))
            if not isinstance(label, str):
                return None
            region = tuple(float(item) for item in finding["region"])
            if finding.get("kind") == "lifecycle" and normalize_lifecycle_label(finding.get("label")) == "active":
                region = self._localized_active_region(Path(path), region)
            if float(finding["confidence"]) < self.minimum_confidence:
                return None
            template, color_template, quality = self._templates(Path(path), region)
            if quality < 3.0:
                return None
        except (KeyError, OSError, TypeError, ValueError):
            return None
        signature_id = hashlib.sha256((observation_id + repr(finding) +
            hashlib.sha256(template).hexdigest()).encode()).hexdigest()[:16]
        signature = VisualSignature(signature_id, finding["kind"], label,
            finding["meaning"], region, finding["visual_anchor"],
            finding.get("associated_action"), observation_id, scene_id,
            float(finding["confidence"]), template, color_template, quality)
        # Avoid retaining duplicate signatures from repeated strategic requests.
        for index, prior in enumerate(self._items):
            if (prior.kind, prior.label, prior.region, prior.scene_id) == (
                    signature.kind, signature.label, signature.region, signature.scene_id):
                distance = sum(abs(a - b) for a, b in zip(prior.template_bytes, template)) / (255 * len(template))
                if distance < 0.04:
                    if prior.associated_action == signature.associated_action and prior.scene_id == scene_id:
                        signature = replace(signature, signature_id=prior.signature_id)
                    self._items[index] = signature
                    return signature
        self._items.append(signature)
        if len(self._items) > self.max_signatures:
            self._items.pop(0)
        return signature

    def recognize(self, path: Path | str | object, *, scene_id: str | None = None) -> list[dict[str, Any]]:
        matches = []
        try:
            color = OBSERVATION_IMAGE_CACHE.load(path)
            image = OBSERVATION_IMAGE_CACHE.load_grayscale(path)
            relocated_searches = 0
            for signature in self._items:
                    if signature.confidence < self.minimum_confidence or signature.quality < 3.0:
                        continue
                    cross_scene = signature.scene_id is not None and signature.scene_id != scene_id
                    if (signature.kind == "mechanic" and cross_scene) or (
                            signature.kind == "rejection" and cross_scene and signature.confidence < 0.85):
                        continue
                    width, height = image.size
                    x, y, w, h = signature.region
                    box = (round(x * width), round(y * height),
                           round((x + w) * width), round((y + h) * height))
                    similarity = self._similarity(signature, image, color, box)
                    threshold = self.similarity_threshold
                    if signature.kind == "lifecycle" and normalize_lifecycle_label(signature.label) == "active":
                        # Broad active findings are localized when learned, but a
                        # title/menu can still share a low-detail patch. Require a
                        # stronger match for this label to avoid the known Off Line
                        # whole-screen hash collision.
                        threshold = max(threshold, 0.98)
                    if cross_scene and signature.kind == "rejection":
                        threshold = max(threshold, 0.97)
                    matched_region = signature.region
                    if (signature.kind == 'rejection' and similarity >= threshold and
                            not self._has_rejection_color_evidence(signature, color, box)):
                        similarity = 0.0
                    if similarity < threshold and signature.kind == 'rejection':
                        if not signature.associated_action:
                            continue
                        prior_region = self._relocated_regions.get(signature.signature_id)
                        relocated = None
                        relocated_threshold = max(.98, threshold)
                        if prior_region:
                            # Once a high-confidence cue is located, allow its
                            # observed animation to shift slightly frame to frame.
                            relocated_threshold = max(.975, threshold)
                            px, py, pw, ph = prior_region
                            pbox = (round(px*width), round(py*height),
                                    round((px+pw)*width), round((py+ph)*height))
                            prior_score = self._similarity(signature, image, color, pbox)
                            if not self._has_rejection_color_evidence(signature, color, pbox):
                                prior_score = 0.0
                            if prior_score >= max(.97, threshold):
                                relocated = (prior_score, prior_region)
                                relocated_threshold = max(.97, threshold)
                        if relocated is None:
                            # Bound work per decision. Previously matched cue
                            # locations are checked cheaply; only two new
                            # spatial searches run in one 200 ms control turn.
                            if relocated_searches < 2:
                                relocated_searches += 1
                                relocated = self._relocated_rejection_match(signature, image, color)
                        if relocated and relocated[0] >= relocated_threshold:
                            similarity, matched_region = relocated
                            self._relocated_regions[signature.signature_id] = matched_region
                    score = similarity * signature.confidence
                    if similarity >= threshold and score >= 0.7:
                        matches.append({"signature_id": signature.signature_id,
                            "kind": signature.kind, "label": signature.label,
                            "meaning": signature.meaning, "region": matched_region,
                            "visual_anchor": signature.visual_anchor,
                            "associated_action": signature.associated_action,
                            "observation_id": signature.observation_id,
                            "scene_id": signature.scene_id,
                            "confidence": signature.confidence,
                            "quality": round(signature.quality, 3),
                            "score": round(score, 5),
                            "similarity": round(similarity, 4),
                            "scene_id": signature.scene_id})
        except (OSError, ValueError):
            return []
        matches.sort(key=lambda item: item["score"], reverse=True)
        if len(matches) > 1:
            first, second = matches[:2]
            ax, ay, aw, ah = first["region"]
            bx, by, bw, bh = second["region"]
            overlap = max(0.0, min(ax + aw, bx + bw) - max(ax, bx)) * max(
                0.0, min(ay + ah, by + bh) - max(ay, by))
            smaller = min(aw * ah, bw * bh)
            same_region = smaller > 0 and overlap / smaller >= 0.5
            if (same_region and (first["kind"], first["label"], first["meaning"]) !=
                    (second["kind"], second["label"], second["meaning"]) and
                    first["score"] - second["score"] < self.conflict_margin):
                return [{"kind": "lifecycle", "label": "uncertain",
                         "meaning": "Conflicting learned signatures match this region",
                         "signature_id": "signature-conflict", "confidence": 0.0,
                         "similarity": min(first["similarity"], second["similarity"]),
                         "region": first["region"], "associated_action": None}]
        return matches


def _ocr_image(path: Any, executable: str) -> str:
    """Return OCR text through a local Tesseract executable, if configured."""
    from io import BytesIO
    if callable(getattr(path, "rgb_image", None)):
        source = path.rgb_image().convert("RGB")
    else:
        with Image.open(path) as opened:
            source = opened.convert("RGB")

    # A small status strip is common across games and lets us recognize a
    # gameplay HUD without OCR scanning the high-detail playfield. This fast
    # path is particularly important for text-mode games whose entire game
    # board is visually dense; the complete menu/screen OCR remains the
    # fallback when no numeric HUD is found.
    width, height = source.size
    hud_strip = source.crop((0, 0, width, max(1, round(height * .09))))
    hud_strip = ImageEnhance.Contrast(ImageOps.grayscale(hud_strip)).enhance(2.0)
    hud_buffer = BytesIO()
    hud_strip.save(hud_buffer, format="PNG", optimize=False)
    full_frame = ImageEnhance.Contrast(ImageOps.grayscale(source)).enhance(1.5)
    # Full-scene sparse OCR remains responsible for catching menus and terminal
    # cues outside the status strip. Downscale only this scan to keep it
    # responsive on text-heavy playfields; the dedicated HUD scan keeps native
    # resolution. The two scans run concurrently in this background worker.
    full_frame.thumbnail((800, 800), Image.Resampling.LANCZOS)
    full_buffer = BytesIO()
    full_frame.save(full_buffer, format="PNG", optimize=False)
    center = source.crop((round(width * .2), round(height * .25),
        round(width * .8), round(height * .75)))
    center = ImageEnhance.Contrast(ImageOps.grayscale(center).resize(
        (max(1, center.width * 3), max(1, center.height * 3)),
        Image.Resampling.LANCZOS)).enhance(3.0)
    center_buffer = BytesIO()
    center.save(center_buffer, format="PNG", optimize=False)
    # Pixel-font games often place success, failure, or restart messages over
    # the lower playfield. The full-frame sparse scan loses these small glyphs,
    # while the centered crop misses messages aligned to the left edge. Scan a
    # broad lower overlay band with nearest-neighbor enlargement and a binary
    # threshold so the original pixel glyphs remain legible to OCR.
    banner = source.crop((0, round(height * .55), width, round(height * .82)))
    banner = banner.resize((max(1, banner.width * 3), max(1, banner.height * 3)),
        Image.Resampling.NEAREST)
    banner = ImageOps.grayscale(banner).point(lambda value: 255 if value > 155 else 0)
    banner_buffer = BytesIO()
    banner.save(banner_buffer, format="PNG", optimize=False)
    def run_ocr(payload: bytes, psm: str, timeout: float):
        try:
            return subprocess.run([executable, "stdin", "stdout", "--psm", psm],
                input=payload, capture_output=True, text=False,
                timeout=timeout, check=False)
        except (OSError, subprocess.TimeoutExpired):
            return None

    # Terminal overlays often preserve an otherwise valid HUD. Read this
    # targeted region first so explicit completion/failure evidence can
    # preempt expensive full-frame and menu OCR. This function runs in the
    # lifecycle OCR worker; the gameplay decision loop never waits on it.
    banner_result = run_ocr(banner_buffer.getvalue(), "6", 1.5)
    banner_text = (banner_result.stdout.decode("utf-8", errors="replace")
        if banner_result is not None and isinstance(banner_result.stdout, bytes) else
        banner_result.stdout if banner_result is not None else "")
    banner_state = (VisualLifecycleManager.classify_text(banner_text)
                    if banner_result is not None and banner_result.returncode == 0 else None)
    if banner_state in {"title", "overlay", "loading", "failure", "success"}:
        return _OcrText(banner_text, full_frame_scan_complete=False)

    fast_hud_text = ""
    full_frame_scan_complete = False
    hud_result = full_result = center_result = None
    with ThreadPoolExecutor(max_workers=4, thread_name_prefix="lifecycle-ocr") as pool:
        hud_future = pool.submit(run_ocr, hud_buffer.getvalue(), "6", 1.5)
        full_future = pool.submit(run_ocr, full_buffer.getvalue(), "11", 3.0)
        center_future = pool.submit(run_ocr, center_buffer.getvalue(), "6", 1.5)
        try:
            hud_result = hud_future.result(timeout=2.0)
        except FutureTimeout:
            pass
        try:
            full_result = full_future.result(timeout=3.5)
        except FutureTimeout:
            pass
        try:
            center_result = center_future.result(timeout=2.0)
        except FutureTimeout:
            pass
    if hud_result is not None:
        hud_text = (hud_result.stdout.decode("utf-8", errors="replace")
                    if isinstance(hud_result.stdout, bytes) else hud_result.stdout or "")
        if hud_result.returncode == 0 and _ACTIVE_HUD.search(hud_text) and not any(
                pattern.search(hud_text) for pattern in (_START, _FAIL, _SUCCESS, _LOADING, _OVERLAY)):
            fast_hud_text = hud_text
    # Sparse-text mode scans the whole image for terminal/menu overlays while
    # avoiding the long page-segmentation stalls seen on dense game boards.
    # Keep this independent from the fast HUD crop: HUD text alone must never
    # confirm play if this full-frame check could not complete.
    if full_result is not None:
        full_frame_scan_complete = full_result.returncode == 0
        output = full_result.stdout[:4000] if full_frame_scan_complete else b""
        text = output.decode("utf-8", errors="replace") if isinstance(output, bytes) else output
    else:
        text = ""
    center_text = (center_result.stdout.decode("utf-8", errors="replace")
        if center_result is not None and isinstance(center_result.stdout, bytes) else
        center_result.stdout if center_result is not None else "")
    # Recover compact menu labels from their source pixels. The resized sparse
    # scan often drops small pixel-font controls even when the full title is
    # readable, so inspect the central menu area independently and map its
    # word box back to the original screenshot coordinates.
    play_region = None
    menu_crop_text = ""
    try:
        # Keep the full start-control box and the nearby control hint in the
        # crop. Some browser games place PLAY just below the central title copy.
        left, right = round(width * .20), round(width * .80)
        top, bottom = round(height * .20), round(height * .82)
        menu_crop = source.crop((left, top, right, bottom)).resize(
            (max(1, (right - left) * 2), max(1, (bottom - top) * 2)),
            Image.Resampling.BICUBIC)
        menu_crop = ImageEnhance.Contrast(ImageOps.grayscale(menu_crop)).enhance(3.0)
        boxes = subprocess.run([executable, "stdin", "stdout", "--psm", "6",
                "-c", "tessedit_create_tsv=1"],
            input=_png_bytes(menu_crop), capture_output=True, text=False,
            timeout=3.0, check=False)
        if boxes.returncode == 0:
            tsv_text = (boxes.stdout.decode("utf-8", errors="replace")
                        if isinstance(boxes.stdout, bytes) else boxes.stdout or "")
            rows = list(csv.DictReader(tsv_text.splitlines(), delimiter="\t",
                                      quoting=csv.QUOTE_NONE))
            words = [str(row.get("text", "")).strip() for row in rows
                     if str(row.get("text", "")).strip()]
            menu_crop_text = " ".join(words)
            candidates = []
            for row in rows:
                if str(row.get("text", "")).strip().casefold() not in {
                        "play", "start", "begin"}:
                    continue
                try:
                    x, y, w, h, confidence = (float(row[key]) for key in
                        ("left", "top", "width", "height", "conf"))
                except (TypeError, ValueError, KeyError):
                    continue
                if confidence >= 40 and w > 0 and h > 0:
                    candidates.append((confidence,
                        (left + x / 2) / width,
                        (top + y / 2) / height,
                        (w / 2) / width, (h / 2) / height))
            has_menu_context = bool(_MENU_CONTEXT.search(menu_crop_text) or
                _MENU_CONTEXT.search(text) or _CONTROL_INSTRUCTION_CONTEXT.search(text))
            if candidates and has_menu_context:
                _, x, y, w, h = max(candidates)
                play_region = (x, y, w, h)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        play_region = None
        menu_crop_text = ""
    localized_menu_text = (menu_crop_text if play_region and
                           not _PLAY_MENU.search(text) else "")
    base_text = "\n".join(item for item in
        (fast_hud_text, text, localized_menu_text, banner_text) if item)
    # Restrict the extra OCR pass to lifecycle cues, and use it only when the
    # existing OCR paths did not already classify the source frame. This keeps
    # noisy center-board OCR from overriding clear menu or HUD evidence.
    center_cues = ([pattern.search(center_text).group(0) for pattern in
        (_SUCCESS, _FAIL, _START, _OVERLAY, _LOADING) if pattern.search(center_text)]
        if not VisualLifecycleManager.classify_text(base_text) else [])
    combined_text = "\n".join(item for item in (*base_text.splitlines(), *center_cues) if item)
    # Numeric indicators are localized from source-frame glyph components,
    # rather than from a presumed HUD location. Do this only after the full
    # frame scan, and skip menus, overlays and already-labeled HUDs. This keeps
    # colorful menu text from triggering repeated per-glyph OCR work.
    numeric_indicator = None
    if (full_frame_scan_complete and not fast_hud_text and
            not VisualLifecycleManager.classify_text(combined_text) and
            not _ACTIVE_HUD.search(combined_text)):
        numeric_indicator = _numeric_indicator_from_frame(source, executable)
    return _OcrText(combined_text, play_region, numeric_indicator,
                    full_frame_scan_complete)


def _numeric_indicator_from_frame(source: Image.Image, executable: str):
    """Locate OCR-able number glyphs by their source pixels; return value and region."""
    try:
        from io import BytesIO
        import cv2
        import numpy as np
        rgb = np.asarray(source.convert("RGB"))
        hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
        height, width = rgb.shape[:2]
        glyphs: dict[tuple[int, int, int, int], tuple[int, int, int, int]] = {}
        # Separate hue bands prevent the dominant game background from joining
        # colored text into one giant component. Achromatic HUDs remain covered
        # by the labeled fast/full-frame OCR paths.
        # Broad adjacent hue bands keep antialiased glyphs connected. Fifteen
        # degree bins split small score digits into fragments that Tesseract
        # could not recognize, especially when the hue varied at the edges.
        for hue_start in range(0, 180, 30):
            mask = cv2.inRange(hsv, (hue_start, 65, 70), (min(179, hue_start + 29), 255, 255))
            count, _, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
            for x, y, w, h, area in stats[1:count]:
                ratio = float(w) / max(1, h)
                fill = float(area) / max(1, w * h)
                if (6 <= h <= max(40, round(height * .12)) and .16 <= ratio <= 1.15
                        and .12 <= fill <= .88):
                    glyphs[(int(x), int(y), int(w), int(h))] = (
                        int(x), int(y), int(w), int(h))
        ordered = sorted(glyphs.values(), key=lambda box: (box[1] + box[3], box[0]))
        candidates = []
        for glyph in ordered:
            x, y, w, h = glyph
            group = [glyph]
            right = x + w
            for other in ordered:
                ox, oy, ow, oh = other
                if ox <= x or ox - right > max(h, oh) * .65:
                    continue
                if abs((y + h) - (oy + oh)) <= max(h, oh) * .3 and .6 <= oh / h <= 1.6:
                    group.append(other)
                    right = ox + ow
            if len(group) <= 4:
                x0 = min(item[0] for item in group)
                y0 = min(item[1] for item in group)
                x1 = max(item[0] + item[2] for item in group)
                y1 = max(item[1] + item[3] for item in group)
                box = (x0, y0, x1, y1)
                if box not in candidates:
                    candidates.append(box)
        # Rank compact glyph-like regions and cap work per screenshot.
        candidates.sort(key=lambda box: ((box[3] - box[1]) * (box[2] - box[0]),
                                         box[3] - box[1]), reverse=True)
        for x0, y0, x1, y1 in candidates[:3]:
            pad = max(2, round((y1 - y0) * .12))
            crop = source.crop((max(0, x0 - pad), max(0, y0 - pad),
                min(width, x1 + pad), min(height, y1 + pad)))
            crop = ImageOps.grayscale(crop).resize(
                (max(1, crop.width * 4), max(1, crop.height * 4)), Image.Resampling.LANCZOS)
            buffer = BytesIO()
            crop.save(buffer, format="PNG", optimize=False)
            result = subprocess.run([executable, "stdin", "stdout", "--psm",
                    "10" if x1 - x0 < (y1 - y0) * 1.5 else "7",
                    "-c", "tessedit_char_whitelist=0123456789"],
                input=buffer.getvalue(), capture_output=True, text=False,
                    timeout=.25, check=False)
            raw = result.stdout.decode("utf-8", errors="replace") if isinstance(result.stdout, bytes) else result.stdout or ""
            match = re.search(r"(?<!\d)\d{1,4}(?!\d)", raw)
            if result.returncode == 0 and match:
                return {"value": match.group(), "region": (
                    x0 / width, y0 / height, (x1 - x0) / width, (y1 - y0) / height)}
    except (ImportError, OSError, ValueError, subprocess.TimeoutExpired):
        return None
    return None


class _OcrText(str):
    def __new__(cls, value: str, play_region=None, numeric_indicator=None,
                full_frame_scan_complete: bool = True):
        result = super().__new__(cls, value)
        result.play_region = play_region
        result.numeric_indicator = numeric_indicator
        result.full_frame_scan_complete = full_frame_scan_complete
        return result


def _png_bytes(image: Image.Image) -> bytes:
    from io import BytesIO
    buffer = BytesIO()
    image.save(buffer, format="PNG", optimize=False)
    return buffer.getvalue()


@dataclass(frozen=True, slots=True)
class _OcrResult:
    text: str
    observation_id: str | None
    frame_id: int | None
    captured_at_monotonic_s: float | None
    capture_timestamp_uncertain: bool
    elapsed_gameplay_s: float | None
    scene_id: str | None
    perceptual_hash: str | None
    episode_id: str | None = None
    screenshot_reference: str | None = None
    play_region: tuple[float, float, float, float] | None = None
    numeric_indicator: dict[str, Any] | None = None
    full_frame_scan_complete: bool = True


def _frame_perceptual_hash(frame: Any) -> str | None:
    """Fingerprint a captured source frame even when CPU features are pending."""
    try:
        image = getattr(frame, "grayscale_image", None)
        if callable(image):
            image = image()
        else:
            rgb_image = getattr(frame, "rgb_image", None)
            if callable(rgb_image):
                image = rgb_image().convert("L")
            elif isinstance(frame, (str, Path)):
                with Image.open(frame) as opened:
                    image = opened.convert("L")
            else:
                return None
        image = image.convert("L").resize((96, 54), Image.Resampling.BILINEAR)
        small = image.resize((8, 8), Image.Resampling.BILINEAR)
        pixels = list(small.tobytes())
        mean = sum(pixels) / len(pixels)
        return f"{sum((1 << (63 - index)) for index, value in enumerate(pixels) if value >= mean):016x}"
    except (AttributeError, OSError, TypeError, ValueError):
        return None


def _dispatch_events(observation) -> tuple[dict[str, Any], ...]:
    outcome = getattr(observation, "action_outcome", None)
    if outcome is not None:
        return tuple(outcome.input_events)
    result = getattr(observation, "previous_result", None) or {}
    return tuple(result.get("actual_inputs", ()))


def _dispatch_matches(action: dict[str, Any], event: dict[str, Any]) -> bool:
    kind = str(action.get("action", ""))
    event_kind = str(event.get("event", "")).casefold()
    tagged = event.get("action", "")
    tagged_kind = str(tagged.get("action", "") if isinstance(tagged, dict) else tagged).casefold()
    if kind in {"press_key", "press_keys", "set_keys"}:
        keys = action.get("keys", [action.get("key")])
        if isinstance(keys, str):
            keys = [keys]
        return (event_kind in {"keydown", "key_down", "keyboarddown"} and
                any(normalize_key(str(key)) == normalize_key(str(event.get("key", "")))
                    for key in keys))
    if kind in {"click", "click_hold"}:
        return tagged_kind in {"click", "click_hold"} and event_kind in {"mousedown", "mouse_down"}
    if kind == "mouse_move":
        return tagged_kind == "mouse_move" and event_kind in {"mousemove", "mouse_move"}
    return False


def causal_dispatched_actions(observation, *, viewport=(1280, 720)) -> list[dict[str, Any]]:
    """Reconstruct individual canonical actions from timestamped low-level dispatches."""
    groups: dict[tuple[Any, ...], dict[str, Any]] = {}
    for event in _dispatch_events(observation):
        event_kind = str(event.get("event", "")).casefold()
        tagged = event.get("action", "")
        action_kind = str(tagged.get("action", "") if isinstance(tagged, dict) else tagged).casefold()
        if event_kind not in {"keydown", "key_down", "keyboarddown", "mousedown", "mouse_down",
                              "mousemove", "mouse_move"}:
            continue
        if action_kind not in {"press_key", "press_keys", "set_keys", "key_chunk", "click",
                               "click_hold", "mouse_move", "drag"}:
            action_kind = ("press_key" if event_kind in {"keydown", "key_down", "keyboarddown"}
                           else "click" if event_kind in {"mousedown", "mouse_down"}
                           else "mouse_move")
        if action_kind in {"press_key", "press_keys", "set_keys", "key_chunk"} and event_kind not in {
                "keydown", "key_down", "keyboarddown"}:
            continue
        if action_kind in {"click", "click_hold", "drag"} and event_kind not in {"mousedown", "mouse_down"}:
            continue
        key = (event.get("execution_id"), event.get("action_index"), event.get("source_observation_id"), action_kind)
        group = groups.setdefault(key, {"action": action_kind, "keys": [],
            "execution_id": event.get("parent_execution_id") or event.get("execution_id"),
            "action_index": event.get("action_index"),
            "candidate_id": event.get("candidate_id"), "dispatches": [],
            "scene_id": event.get("source_scene_id"),
            "source_observation_id": event.get("source_observation_id")})
        if action_kind in {"press_key", "press_keys", "set_keys", "key_chunk"}:
            raw_key = normalize_key(str(event.get("key", "")))
            if raw_key and raw_key not in group["keys"]:
                group["keys"].append(raw_key)
        else:
            x = event.get("client_x", event.get("x"))
            y = event.get("client_y", event.get("y"))
            if x is not None and y is not None:
                group["x"], group["y"] = float(x), float(y)
            group["coordinate_space"] = event.get("coordinate_space", "pixels")
            button = event.get("button_name", event.get("button", "left"))
            group["button"] = {0: "left", 1: "middle", 2: "right"}.get(button, button)
        group["dispatches"].append(event)
        if action_kind in {"press_key", "press_keys", "set_keys", "key_chunk"} and group["keys"]:
            group["action"] = "press_key" if len(group["keys"]) == 1 else "press_keys"
            group["key"] = group["keys"][0] if len(group["keys"]) == 1 else None
            group["keys"] = list(group["keys"])
    actions = list(groups.values())
    for action in actions:
        action["dispatch_monotonic_s"] = max(float(item.get("input_dispatch_monotonic_s", 0))
            for item in action["dispatches"])
        game_times = [float(item["input_dispatch_game_time_s"])
                      for item in action["dispatches"]
                      if isinstance(item.get("input_dispatch_game_time_s"), (int, float))]
        action["dispatch_game_time_s"] = max(game_times) if game_times else None
        action["identity"], action["target_region"] = RejectionFeedback.action_identity(action, viewport=viewport)
        parent = action.get("execution_id") or "execution:unknown"
        source = action.get("source_observation_id") or "observation:unknown"
        index = action.get("action_index")
        event_ids = sorted(str(item.get("event_id")) for item in action["dispatches"]
                           if item.get("event_id"))
        physical_ids = sorted({str(item.get("physical_dispatch_id"))
            for item in action["dispatches"] if item.get("physical_dispatch_id")})
        action["physical_dispatch_ids"] = physical_ids or event_ids
        if len(physical_ids) == 1:
            action["physical_dispatch_id"] = physical_ids[0]
        else:
            action["physical_dispatch_id"] = (f"{parent}:{source}:action:{index}" if index is not None else
                f"{parent}:{source}:events:{','.join(event_ids)}")
    return sorted(actions, key=lambda item: item["dispatch_monotonic_s"])


def collect_eligible_dispatches(actions: list[dict[str, Any]], *,
                                captured_at_monotonic_s: float | None,
                                max_age_s: float = 2.0, scene_id: str | None = None,
                                visual_rejection: dict[str, Any] | None = None,
                                viewport=(1280, 720),
                                captured_at_game_time_s: float | None = None) -> list[dict[str, Any]]:
    """Return all physical actions compatible with the cue, including ambiguity."""
    if captured_at_monotonic_s is None and captured_at_game_time_s is None:
        return []
    eligible = []
    for item in actions:
        if item.get("scene_id") not in (None, scene_id):
            continue
        if captured_at_monotonic_s is not None:
            age = captured_at_monotonic_s - item["dispatch_monotonic_s"]
        else:
            dispatch_game_time = item.get("dispatch_game_time_s")
            if dispatch_game_time is None:
                continue
            age = captured_at_game_time_s - float(dispatch_game_time)
        if -1e-9 <= age <= max_age_s:
            eligible.append(item)
    hint = (visual_rejection or {}).get("associated_action")
    if hint:
        identity, region = RejectionFeedback.action_identity(hint, viewport=viewport)
        eligible = [item for item in eligible if item["identity"] == identity and
                    (region in ("", "unknown") or item["target_region"] == region)]
    return eligible


def select_causal_dispatch(actions: list[dict[str, Any]], *, captured_at_monotonic_s: float | None,
                           max_age_s: float = 2.0, scene_id: str | None = None,
                           visual_rejection: dict[str, Any] | None = None,
                           viewport=(1280, 720)) -> tuple[dict[str, Any] | None, float]:
    eligible = collect_eligible_dispatches(actions,
        captured_at_monotonic_s=captured_at_monotonic_s, max_age_s=max_age_s,
        scene_id=scene_id, visual_rejection=visual_rejection, viewport=viewport)
    if not eligible:
        return None, 0.0
    # A caller may select only one distinct physical dispatch.
    if len(eligible) != 1:
        return None, 0.0
    return eligible[0], 0.95


def select_causal_action_identity(actions: list[dict[str, Any]], *,
                                  captured_at_monotonic_s: float | None,
                                  captured_at_game_time_s: float | None = None,
                                  max_age_s: float = 2.0,
                                  scene_id: str | None = None,
                                  visual_rejection: dict[str, Any] | None = None,
                                  viewport=(1280, 720)
                                  ) -> tuple[dict[str, Any] | None, float]:
    """Attribute a cue to one action identity when several dispatches agree.

    This is useful for screenshot sources with uncertain wall-clock capture
    timestamps: ordered game-clock evidence can identify the action family even
    when repeated same-key dispatches make one physical dispatch ambiguous.
    """
    eligible = collect_eligible_dispatches(actions,
        captured_at_monotonic_s=captured_at_monotonic_s,
        captured_at_game_time_s=captured_at_game_time_s,
        max_age_s=max_age_s, scene_id=scene_id,
        visual_rejection=visual_rejection, viewport=viewport)
    if not eligible:
        return None, 0.0
    if len(eligible) == 1:
        return eligible[0], 0.95
    identities = {(item.get("identity"), item.get("target_region", "unknown"))
                  for item in eligible}
    if len(identities) != 1:
        return None, 0.0
    latest = max(eligible, key=lambda item: (
        float(item.get("dispatch_game_time_s") or 0.0),
        float(item.get("dispatch_monotonic_s") or 0.0)))
    candidate_ids = {item.get("candidate_id") for item in eligible}
    aggregate = {**latest,
        "execution_id": None,
        "physical_dispatch_id": None,
        "candidate_id": next(iter(candidate_ids)) if len(candidate_ids) == 1 else None,
        "dispatches": [dispatch for item in eligible for dispatch in item.get("dispatches", ())],
        "causal_dispatch_ids": list(dict.fromkeys(dispatch_id
            for item in eligible
            for dispatch_id in (item.get("physical_dispatch_ids") or
                ([item.get("physical_dispatch_id")]
                 if item.get("physical_dispatch_id") else [])))),
        "physical_dispatch_ids": list(dict.fromkeys(dispatch_id
            for item in eligible
            for dispatch_id in (item.get("physical_dispatch_ids") or
                ([item.get("physical_dispatch_id")]
                 if item.get("physical_dispatch_id") else [])))),
        "attribution_kind": "consistent_action_identity",
    }
    return aggregate, 0.8


class VisualLifecycleManager:
    """Bounded lifecycle state machine; no evaluator state or input authority."""

    MAX_ATTEMPTS = 3
    RETRY_BACKOFF_S = 1.0
    TRANSITION_GRACE_S = 1.0
    OCR_MAX_AGE_S = 3.0
    # Source-frame OCR runs asynchronously and may take several 200 ms
    # observation periods. A slightly wider window is safe because the caller
    # also requires a same-scene, same-episode frame with a near-identical
    # perceptual hash before applying a result.
    # Full-frame OCR on dense official screenshots can take about two seconds.
    # Allow that bounded delay while requiring ordered source frames, matching
    # episode/scene identity, a three-second retention limit, and a close visual
    # fingerprint before applying a delayed result.
    OCR_CURRENT_MAX_AGE_S = 2.5
    POST_DISPATCH_GAMEPLAY_EVIDENCE_S = 8.0
    OCR_STARTUP_WINDOW_S = 5.0
    OCR_STARTUP_INTERVAL_S = 0.20
    OCR_UNRESOLVED_INTERVAL_S = 0.35
    OCR_STEADY_INTERVAL_S = 0.75
    OWNERSHIP_LIMIT_S = 5.0
    DISPATCH_CONFIRMATION_S = 0.45
    LIFECYCLE_CONFLICT_MARGIN = 0.035
    NON_GAMEPLAY = frozenset({"title", "overlay", "loading", "failure", "success",
                              "recovery", "recovery_exhausted", "uncertain", "unknown"})

    def __init__(self, *, enabled: bool = True, ocr_executable: str | None = None):
        self.enabled = enabled
        self.ocr_executable = ocr_executable or shutil.which("tesseract")
        self.state = "unknown"
        self._task: asyncio.Task | None = None
        self._task_source: tuple[str | None, int | None, float | None, bool,
                                 float | None, str | None, str | None,
                                 str | None, str | None] | None = None
        self._last_ocr_schedule = 0.0
        self._text = ""
        self._text_source: _OcrResult | None = None
        self._initial_hash: str | None = None
        self._pending_action: dict[str, Any] | None = None
        self._recovery_program: RecoveryProgram | None = None
        self._pending_observation_id: str | None = None
        self._pending_capture_s: float | None = None
        self._attempts = 0
        self._failed_attempts = 0
        self._last_dispatch_monotonic_s = None
        self._last_dispatch_game_time_s = None
        self._last_dispatch_frame_id = None
        self._last_failed_t = None
        self._awaiting_transition = False
        self._last_dispatch_t: float | None = None
        self._strategic_alternatives = set()
        self._last_action: dict[str, Any] | None = None
        self._unresolved_state: str | None = None
        self._evidence_key: tuple[Any, ...] | None = None
        self._last_t: float | None = None
        self._ownership_since: float | None = None
        self._ownership_timed_out = False
        self._escalated_key: tuple[Any, ...] | None = None
        self._gameplay_activity_streak = 0
        self._gameplay_activity_last_identity: tuple[Any, ...] | None = None
        self._gameplay_activity_last_capture_s: float | None = None
        self._gameplay_activity_scene_id: str | None = None
        self._gameplay_activity_idle_baseline: deque[tuple[float, float, float]] = deque(maxlen=8)
        self._baseline_pause_scene_id: str | None = None
        self._baseline_pause_observations: set[str] = set()
        self._baseline_pause_decisions = 0
        self._gameplay_activity_last_dispatch_s: float | None = None
        self._gameplay_activity_dispatches: dict[str, dict[str, Any]] = {}
        # Keep a bounded history instead of only the most recent event per key.
        # OCR may finish after a newer input has been sent; that later input
        # must not erase proof that the source screenshot followed an earlier
        # confirmed dispatch.
        self._gameplay_dispatch_history: deque[dict[str, Any]] = deque(maxlen=256)
        self._numeric_indicator_history: deque[dict[str, Any]] = deque(maxlen=8)
        self._lifecycle_start_reference_hash: str | None = None
        self._lifecycle_start_reference_capture_s: float | None = None
        self._lifecycle_start_episode_id: str | None = None
        self._lifecycle_start_scene_id: str | None = None
        self._lifecycle_start_activity_streak = 0
        self._lifecycle_start_last_identity: tuple[Any, ...] | None = None
        self._lifecycle_start_last_capture_s: float | None = None
        self.metrics = self._new_metrics()

    @staticmethod
    def _new_metrics():
        return {"states": {}, "state_seconds": {}, "transitions": 0,
                "start_attempts": 0, "restart_attempts": 0,
                "successful_transitions": 0, "recovery_failures": 0,
                "recovery_exhaustions": 0, "recovery_latency_s": [],
                "confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0,
                "recovery_program_attempts": 0}

    def reset(self) -> None:
        if self._task and not self._task.done():
            self._task.cancel()
        self._task = None
        self._task_source = None
        self._last_ocr_schedule = 0.0
        self._text = ""
        self._text_source = None
        self.state = "unknown"
        self._initial_hash = None
        self._pending_action = None
        self._recovery_program = None
        self._pending_observation_id = None
        self._pending_capture_s = None
        self._attempts = 0
        self._failed_attempts = 0
        self._last_dispatch_monotonic_s = None
        self._last_dispatch_game_time_s = None
        self._last_dispatch_frame_id = None
        self._last_failed_t = None
        self._awaiting_transition = False
        self._last_dispatch_t = None
        self._last_action = None
        self._unresolved_state = None
        self._strategic_alternatives.clear()
        self._evidence_key = None
        self._last_t = None
        self._ownership_since = None
        self._ownership_timed_out = False
        self._escalated_key = None
        self._gameplay_activity_streak = 0
        self._gameplay_activity_last_identity = None
        self._gameplay_activity_last_capture_s = None
        self._gameplay_activity_scene_id = None
        self._gameplay_activity_idle_baseline.clear()
        self._baseline_pause_scene_id = None
        self._baseline_pause_observations.clear()
        self._baseline_pause_decisions = 0
        self._gameplay_activity_last_dispatch_s = None
        self._gameplay_activity_dispatches.clear()
        self._gameplay_dispatch_history.clear()
        self._numeric_indicator_history.clear()
        self._lifecycle_start_reference_hash = None
        self._lifecycle_start_reference_capture_s = None
        self._lifecycle_start_episode_id = None
        self._lifecycle_start_scene_id = None
        self._lifecycle_start_activity_streak = 0
        self._lifecycle_start_last_identity = None
        self._lifecycle_start_last_capture_s = None
        self.metrics = self._new_metrics()

    @staticmethod
    def _capture_metadata(observation) -> tuple[float | None, bool, int | None]:
        """Return capture provenance from the authoritative frame when present."""
        frame = getattr(observation, "visual_frame", None)
        frame_capture = getattr(frame, "captured_at_monotonic_s", None)
        capture = (frame_capture if frame_capture is not None else
                   getattr(observation, "captured_at_monotonic_s", None))
        uncertain = bool(getattr(observation, "capture_timestamp_uncertain", False) or
                         getattr(frame, "capture_timestamp_uncertain", False) or
                         getattr(frame, "timestamp_uncertain", False))
        frame_id = getattr(frame, "frame_id", getattr(frame, "frame_number", None))
        return capture, uncertain, frame_id

    @staticmethod
    def classify_text(text: str) -> str | None:
        # Successful game states can also offer a restart command (for example,
        # Blarglike's "MISSION SUCCESS — Press R to restart"). Resolve the
        # explicit outcome before interpreting the recovery instruction.
        if _SUCCESS.search(text): return "success"
        if _RESTART_COMMAND.search(text): return "failure"
        if _FAIL.search(text): return "failure"
        if (_START.search(text) or _KEY_START.search(text) or _CLICK_START.search(text) or
                (_PLAY_MENU.search(text) and (_MENU_CONTEXT.search(text) or
                 _CONTROL_INSTRUCTION_CONTEXT.search(text)))): return "title"
        if _OVERLAY.search(text): return "overlay"
        if re.search(r"\bcredits\b", text, re.I): return "title"
        if _LOADING.search(text): return "loading"
        return None

    @staticmethod
    def _canonical(key: str) -> str:
        return normalize_key(key) or key

    def _consume_ocr(self, observation, scene_id: str | None, now: float, features=None
                     ) -> _OcrResult | None:
        completed: _OcrResult | None = None
        if self._task is not None and self._task.done():
            source = self._task_source or (None, None, None, True, None, None, None, None, None)
            # Older callers/tests may have queued the pre-frame-provenance tuple.
            if len(source) == 4:
                source = (source[0], None, source[1], True, None, source[2], source[3],
                          getattr(observation, "episode_id", None), None)
            try:
                text = self._task.result()
            except Exception as exc:
                LOGGER.warning("Optional lifecycle OCR task failed: %s: %s",
                               type(exc).__name__, exc, exc_info=True)
                text = ""
            completed = _OcrResult(text, *source, getattr(text, "play_region", None),
                                   getattr(text, "numeric_indicator", None),
                                   getattr(text, "full_frame_scan_complete", False))
            self._text_source = completed
            self._text = text
            self._task = None
            self._task_source = None
        frame = getattr(observation, "visual_frame", None)
        captured = getattr(frame, "captured_at_monotonic_s",
                           getattr(observation, "captured_at_monotonic_s", None))
        timestamp_uncertain = bool(getattr(frame, "timestamp_uncertain",
            getattr(observation, "capture_timestamp_uncertain", False)))
        path = frame or getattr(observation, "screenshot_path", None)
        if self._text_source is not None:
            src = self._text_source
            current_capture = getattr(frame, "captured_at_monotonic_s",
                                     getattr(observation, "captured_at_monotonic_s", None))
            age = (current_capture - src.captured_at_monotonic_s
                   if current_capture is not None and src.captured_at_monotonic_s is not None
                   else now - src.captured_at_monotonic_s
                   if src.captured_at_monotonic_s is not None else float("inf"))
            current_hash = (getattr(features, "perceptual_hash", None) or
                            _frame_perceptual_hash(frame))
            try:
                visual_distance = ((int(src.perceptual_hash, 16) ^ int(current_hash, 16)).bit_count() / 64.0
                                   if src.perceptual_hash and current_hash else float("inf"))
            except ValueError:
                visual_distance = float("inf")
            if (age < 0 or age > self.OCR_MAX_AGE_S or
                    src.scene_id != scene_id or
                    (src.episode_id is not None and
                     src.episode_id != getattr(observation, "episode_id", None)) or
                    visual_distance > 0.12):
                self._text = ""
                self._text_source = None
        if observation.t <= self.OCR_STARTUP_WINDOW_S:
            ocr_interval = self.OCR_STARTUP_INTERVAL_S
        elif self.state in {"unknown", "uncertain", "loading", "title"}:
            ocr_interval = self.OCR_UNRESOLVED_INTERVAL_S
        else:
            ocr_interval = self.OCR_STEADY_INTERVAL_S
        if (self.ocr_executable and path and self._task is None and
                now - self._last_ocr_schedule >= ocr_interval):
            # Lifecycle observation is also used directly by synchronous
            # offline callers and unit tests.  Only create the worker
            # coroutine when an event loop owns the asynchronous OCR task.
            # Constructing asyncio.to_thread() before checking this used to
            # raise RuntimeError (and leak the coroutine) when Tesseract was
            # installed but observe() ran outside asyncio.
            try:
                asyncio.get_running_loop()
            except RuntimeError:
                return completed
            self._task_source = (getattr(observation, "observation_id", None),
                                 getattr(frame, "frame_id", None), captured,
                                 timestamp_uncertain,
                                 float(getattr(observation, "t", 0.0)), scene_id,
                                 (getattr(features, "perceptual_hash", None) or
                                  _frame_perceptual_hash(path)),
                                 getattr(observation, "episode_id", None),
                                 str(getattr(observation, "screenshot_archive_path", None) or
                                     getattr(observation, "screenshot_path", None) or "") or None)
            self._task = asyncio.create_task(asyncio.to_thread(_ocr_image, path, self.ocr_executable))
            self._last_ocr_schedule = now
        return completed

    @property
    def recovery_program_running(self) -> bool:
        return self._recovery_program is not None

    def begin_recovery_program(self, owner: str, *, deadline: float, macro: bool) -> None:
        self._pending_action = None
        self._recovery_program = RecoveryProgram(owner, deadline, macro, set())

    def finish_recovery_program(self, observation, *, verify: bool = False,
                                completed_at: float | None = None) -> None:
        program = self._recovery_program
        if program is None:
            return
        self._recovery_program = None
        if program.first_dispatch is None:
            self._failed_attempts += 1
            self._last_failed_t = float(observation.t)
            self.metrics["failed_lifecycle_dispatches"] += 1
        else:
            # The observation that closes a program is itself a post-dispatch
            # verification frame. Start the transition grace from that evidence,
            # while retaining the actual dispatch timestamp for latency metrics.
            self._last_dispatch_t = float(observation.t)
        self._awaiting_transition = verify and program.first_dispatch is not None

    def _observe_recovery_program(self, observation) -> None:
        program = self._recovery_program
        if program is None:
            return
        capture, capture_uncertain, frame_id = self._capture_metadata(observation)
        public_info = getattr(observation, "public_info", None)
        official_frame_order = bool(
            frame_id is not None and
            isinstance(public_info, dict) and float(public_info.get("fps") or 0) > 0 and
            isinstance(observation.t, (int, float)) and math.isfinite(float(observation.t)))
        for event in _dispatch_events(observation):
            timestamp = event.get("input_dispatch_monotonic_s")
            owner = event.get("parent_execution_id" if program.macro else "controller_id")
            monotonic_order = bool(not capture_uncertain and capture is not None and
                isinstance(timestamp, (int, float)) and timestamp <= capture)
            game_time = event.get("input_dispatch_game_time_s")
            game_clock_order = bool(official_frame_order and
                isinstance(game_time, (int, float)) and math.isfinite(float(game_time)) and
                float(game_time) <= float(observation.t))
            if (owner != program.owner or timestamp is None or
                    not (monotonic_order or game_clock_order) or
                    event.get("event") not in {"keydown", "mousedown", "mousemove"}):
                continue
            action_index = event.get("action_index")
            dispatch_id = (f"{program.owner}:{event.get('source_observation_id')}:{action_index}"
                           if action_index is not None else
                           event.get("event_id") or timestamp)
            if dispatch_id in program.dispatch_ids:
                continue
            program.dispatch_ids.add(dispatch_id)
            self._attempts += 1
            self.metrics["confirmed_lifecycle_dispatches"] += 1
            if program.first_dispatch is None:
                program.first_dispatch = timestamp
                self._last_dispatch_monotonic_s = timestamp
            self.metrics["recovery_program_attempts"] += 1
            self.metrics["start_attempts" if self.state == "title" else "restart_attempts"] += 1
            if program.first_dispatch == timestamp:
                self._last_dispatch_monotonic_s = timestamp
                self._last_dispatch_game_time_s = game_time
        outcome = observation.action_outcome
        if program.macro and outcome is not None:
            for event in outcome.execution_events:
                completed_at = event.get("completed_at_monotonic_s")
                if (event.get("execution_id") != program.owner or
                        capture is not None and completed_at is not None and completed_at > capture):
                    continue
                state = event.get("state")
                if state in {"completed", "cancelled", "failed", "horizon_exhausted", "interrupted"}:
                    self.finish_recovery_program(observation, verify=state == "completed",
                                                 completed_at=completed_at)
                    return
        if capture is not None and capture >= program.deadline:
            self.finish_recovery_program(observation)

    def _confirm_pending_dispatch(self, observation) -> None:
        if self._pending_action is None:
            return
        events = _dispatch_events(observation)
        capture, capture_uncertain, _ = self._capture_metadata(observation)
        public_info = getattr(observation, "public_info", None)
        official_frame_order = bool(
            self._capture_metadata(observation)[2] is not None and
            isinstance(public_info, dict) and float(public_info.get("fps") or 0) > 0 and
            isinstance(observation.t, (int, float)) and math.isfinite(float(observation.t)))
        # GGA frame/game-clock ordering is authoritative even when host capture
        # time is only the observation-receipt time. Use the event's game clock
        # to prove that the physical dispatch precedes this frame.
        if capture_uncertain and not official_frame_order:
            return
        matched = None
        for event in events:
            if (event.get("source_observation_id") != self._pending_observation_id or
                    not _dispatch_matches(self._pending_action, event)):
                continue
            monotonic_order = bool(not capture_uncertain and capture is not None and
                isinstance(event.get("input_dispatch_monotonic_s"), (int, float)) and
                event["input_dispatch_monotonic_s"] <= capture)
            game_clock_order = bool(official_frame_order and
                isinstance(event.get("input_dispatch_game_time_s"), (int, float)) and
                math.isfinite(float(event["input_dispatch_game_time_s"])) and
                float(event["input_dispatch_game_time_s"]) <= float(observation.t))
            if monotonic_order or game_clock_order:
                matched = event
                break
        if (matched is None and capture is not None and self._pending_capture_s is not None
                and capture - self._pending_capture_s < self.DISPATCH_CONFIRMATION_S):
            # Dispatch on the next grid boundary can follow the next capture start.
            # The observation stream delivers that physical input on a later frame.
            return
        self._last_action = self._pending_action
        if matched is not None:
            self._attempts += 1
            self._awaiting_transition = True
            self._last_dispatch_monotonic_s = matched.get("input_dispatch_monotonic_s")
            self._last_dispatch_game_time_s = matched.get("input_dispatch_game_time_s")
            try:
                self._last_dispatch_frame_id = int(str(
                    matched.get("source_observation_id", "")).rsplit(":", 1)[1])
            except (IndexError, TypeError, ValueError):
                self._last_dispatch_frame_id = None
            capture, _, _ = self._capture_metadata(observation)
            dispatch = self._last_dispatch_monotonic_s
            self._last_dispatch_t = float(observation.t)
            if capture is not None and dispatch is not None:
                self._last_dispatch_t -= max(0.0, capture - dispatch)
            self.metrics["confirmed_lifecycle_dispatches"] += 1
            self.metrics["start_attempts" if self.state == "title" else "restart_attempts"] += 1
        else:
            self.metrics["failed_lifecycle_dispatches"] += 1
            self._failed_attempts += 1
            self._last_failed_t = float(observation.t)
            self._awaiting_transition = False
        self._pending_action = None
        self._pending_observation_id = None

    @property
    def recovery_context_state(self):
        return self._unresolved_state if self.state == "recovery_exhausted" else self.state

    @property
    def requires_idle_baseline(self) -> bool:
        """Bound startup idling even when official capture timestamps are proxies."""
        return (self.state == "uncertain" and len(self._baseline_pause_observations) < 2 and
                self._baseline_pause_decisions < 2)

    def accept_alternative(self, identity) -> bool:
        if identity in self._strategic_alternatives:
            return False
        self._strategic_alternatives.add(identity)
        self._attempts = self._failed_attempts = 0
        self._awaiting_transition = False
        self._last_failed_t = None
        self._escalated_key = None
        return True

    def track_strategic_dispatch(self, observation, action):
        self._pending_action = action
        self._pending_observation_id = observation.observation_id
        self._pending_capture_s = self._capture_metadata(observation)[0]

    @staticmethod
    def _typed_action(raw, region, *, controls, lifecycle, allow_mouse, viewport):
        if not isinstance(raw, dict):
            return None
        action = dict(raw)
        kind = action.get("action")
        if kind in {"click", "click_hold", "mouse_move"}:
            if not allow_mouse:
                return None
            if "x" not in action or "y" not in action:
                x, y, width, height = region
                action["x"], action["y"] = x + width / 2, y + height / 2
            if action.pop("coordinate_space", "normalized") == "normalized":
                action["x"] = min(viewport[0] - 1, round(float(action["x"]) * viewport[0]))
                action["y"] = min(viewport[1] - 1, round(float(action["y"]) * viewport[1]))
        try:
            return validate_competition_actions([action], allowed_keys=controls,
                lifecycle_keys=lifecycle, allow_clicks=allow_mouse,
                viewport=viewport, max_actions=1).actions[0]
        except (TypeError, ValueError):
            return None

    def observe(self, observation, *, features=None, visual_matches=(), public_instructions: str = "",
                allowed_keys=(), lifecycle_keys=(), allow_mouse: bool = True,
                viewport: tuple[int, int] = (1280, 720), scene_id: str | None = None,
                positive_gameplay_evidence: bool = False) -> LifecycleDecision:
        if not self.enabled:
            return LifecycleDecision(self.state, control_required=False)
        now = time.monotonic()
        scene_id = scene_id or getattr(observation, "scene_id", None)
        if self._baseline_pause_scene_id != scene_id:
            self._baseline_pause_scene_id = scene_id
            self._baseline_pause_observations.clear()
            self._baseline_pause_decisions = 0
        observation_id = getattr(observation, "observation_id", None)
        if self.state in {"unknown", "uncertain"}:
            self._baseline_pause_decisions += 1
        if observation_id is not None:
            self._baseline_pause_observations.add(str(observation_id))
        self._observe_recovery_program(observation)
        self._confirm_pending_dispatch(observation)
        completed_ocr = self._consume_ocr(observation, scene_id, now, features)
        current_capture, capture_uncertain, current_frame = self._capture_metadata(observation)
        feature_frame_id = getattr(features, "source_frame_id", None)
        if feature_frame_id is None:
            feature_frame_id = current_frame
        feature_capture = getattr(features, "source_capture_monotonic_s", None)
        if feature_capture is None:
            feature_capture = current_capture
        feature_episode = getattr(features, "source_episode_id", None) or observation.episode_id
        feature_scene = getattr(features, "source_scene_id", None) or scene_id
        public_info = getattr(observation, "public_info", None)
        official_frame_order = bool(
            current_frame is not None and
            isinstance(public_info, dict) and float(public_info.get("fps") or 0) > 0 and
            feature_episode == observation.episode_id and feature_scene == scene_id and
            current_capture is not None and math.isfinite(float(current_capture)))
        official_evidence_after_dispatch = bool(official_frame_order and
            (self._last_dispatch_game_time_s is None or
             observation.t >= self._last_dispatch_game_time_s))
        controls = {self._canonical(str(key)) for key in allowed_keys}
        lifecycle = {self._canonical(str(key)) for key in lifecycle_keys}
        instructions = str(public_instructions)
        ocr_source = self._text_source
        ocr_capture = ocr_source.captured_at_monotonic_s if ocr_source else None
        numeric_source_value = (ocr_source.numeric_indicator
            if ocr_source and isinstance(ocr_source.numeric_indicator, dict) else None)
        if numeric_source_value is not None:
            source_key = (ocr_source.observation_id or ocr_source.frame_id)
            previous_key = (self._numeric_indicator_history[-1].get("source_key")
                if self._numeric_indicator_history else None)
            try:
                numeric_value = float(str(numeric_source_value.get("value", "")).strip())
            except (TypeError, ValueError):
                numeric_value = None
            region = numeric_source_value.get("region")
            try:
                normalized_region = tuple(float(item) for item in region)
            except (TypeError, ValueError):
                normalized_region = ()
            if (source_key is not None and source_key != previous_key and
                    numeric_value is not None and math.isfinite(numeric_value) and
                    len(normalized_region) == 4 and
                    ocr_source.episode_id == observation.episode_id and
                    ocr_source.scene_id == scene_id):
                self._numeric_indicator_history.append({
                    "source_key": source_key, "value": numeric_value,
                    "region": normalized_region,
                    "capture_s": ocr_capture,
                    "game_time_s": ocr_source.elapsed_gameplay_s,
                    "episode_id": ocr_source.episode_id,
                    "scene_id": ocr_source.scene_id,
                })
        ocr_timestamp_valid = bool(ocr_source and ocr_source.observation_id and
            ocr_capture is not None and math.isfinite(float(ocr_capture)) and
            not ocr_source.capture_timestamp_uncertain and
            ocr_source.episode_id == observation.episode_id and
            ocr_source.scene_id == scene_id)
        ocr_frame_age = float("inf")
        ocr_frame_ordered = False
        if (ocr_source and isinstance(current_frame, int) and isinstance(ocr_source.frame_id, int) and
                isinstance(public_info, dict) and float(public_info.get("fps") or 0) > 0 and
                ocr_source.episode_id == observation.episode_id and ocr_source.scene_id == scene_id):
            fps = float(public_info["fps"])
            frame_delta = current_frame - ocr_source.frame_id
            ocr_frame_age = frame_delta / fps
            dispatch_precedes_ocr = any(
                record.get("episode_id") == ocr_source.episode_id and
                record.get("scene_id") == ocr_source.scene_id and
                ((isinstance(record.get("game_time_s"), (int, float)) and
                  isinstance(ocr_source.elapsed_gameplay_s, (int, float)) and
                  float(record["game_time_s"]) < float(ocr_source.elapsed_gameplay_s)) or
                 (isinstance(record.get("timestamp_s"), (int, float)) and
                  isinstance(ocr_capture, (int, float)) and
                  float(record["timestamp_s"]) < float(ocr_capture)))
                for record in self._gameplay_dispatch_history)
            if not self._gameplay_dispatch_history:
                dispatch_precedes_ocr = bool(
                    self._last_dispatch_game_time_s is None or
                    isinstance(ocr_source.elapsed_gameplay_s, (int, float)) and
                    float(self._last_dispatch_game_time_s) <
                        float(ocr_source.elapsed_gameplay_s) and
                    (self._last_dispatch_frame_id is None or
                     ocr_source.frame_id > self._last_dispatch_frame_id))
            ocr_frame_ordered = bool(0 <= frame_delta and
                ocr_frame_age <= self.OCR_CURRENT_MAX_AGE_S and
                isinstance(ocr_source.elapsed_gameplay_s, (int, float)) and
                float(ocr_source.elapsed_gameplay_s) <= float(observation.t) + .001 and
                dispatch_precedes_ocr)
        ocr_source_current = bool(ocr_timestamp_valid or ocr_frame_ordered)
        source_recognition = None
        if completed_ocr is not None:
            source_state = self.classify_text(completed_ocr.text)
            source_capture = completed_ocr.captured_at_monotonic_s
            source_is_current_episode = (completed_ocr.episode_id is None or
                                         completed_ocr.episode_id == observation.episode_id)
            numeric_source = completed_ocr.numeric_indicator
            if ((source_state is not None or isinstance(numeric_source, dict)) and
                    source_capture is not None and
                    math.isfinite(float(source_capture)) and source_is_current_episode):
                source_recognition = {
                    "state": source_state,
                    "evidence_type": ("text_state" if source_state is not None else
                                      "numeric_indicator"),
                    "recognized_text_excerpt": str(completed_ocr.text)[:200],
                    "numeric_indicator": numeric_source,
                    "source_observation_id": completed_ocr.observation_id,
                    "source_frame_id": completed_ocr.frame_id,
                    "source_capture_monotonic_s": float(source_capture),
                    "source_capture_timestamp_uncertain": completed_ocr.capture_timestamp_uncertain,
                    "source_episode_id": completed_ocr.episode_id,
                    "source_scene_id": completed_ocr.scene_id,
                    "source_screenshot": completed_ocr.screenshot_reference,
                    "recognized_at_monotonic_s": now,
                }
        # OCR can finish after a newer lifecycle input was dispatched. Its
        # classification remains diagnostic, but cannot verify that dispatch.
        ocr_after_dispatch = bool(ocr_source_current and (self._last_dispatch_monotonic_s is None or
            ocr_frame_ordered or ocr_capture >= self._last_dispatch_monotonic_s))
        ocr_age = (ocr_frame_age if ocr_frame_ordered else
            float(current_capture) - float(ocr_capture)
            if current_capture is not None and ocr_capture is not None else float("inf"))
        ocr_fresh_for_current = (ocr_source_current and
            (ocr_frame_ordered or not capture_uncertain) and
            0.0 <= ocr_age <= self.OCR_CURRENT_MAX_AGE_S)
        # Every OCR-derived lifecycle claim, including numeric gameplay HUD,
        # must satisfy the same source-frame, episode, scene, freshness and
        # post-dispatch checks.
        text_state = self.classify_text(self._text) if ocr_after_dispatch and ocr_fresh_for_current else None
        # A terminal-state instruction in the current screenshot can authorize
        # its named recovery key even when that key is absent from ordinary
        # gameplay controls. This is narrowly scoped to OCR-confirmed lifecycle
        # text and still passes through the canonical action validator.
        visible_recovery = (_PRESS_KEY.search(self._text) if text_state in
            {"title", "failure", "success", "overlay"} else None)
        if visible_recovery and (_SUCCESS.search(self._text) or _FAIL.search(self._text) or
                _START.search(self._text) or _OVERLAY.search(self._text)):
            lifecycle.add(self._canonical(visible_recovery.group(1)))
        ranked = []
        for item in visual_matches:
            source_frame = item.get("source_frame_id")
            exact_current_official_frame = bool(official_frame_order and
                source_frame is not None and source_frame == current_frame and
                item.get("source_episode_id", observation.episode_id) == observation.episode_id and
                item.get("source_scene_id", scene_id) == scene_id)
            source_uncertain = item.get("source_timestamp_uncertain",
                                        observation.capture_timestamp_uncertain) is not False
            if (item.get("kind") != "lifecycle" or
                    float(item.get("confidence", 0)) < .75 or
                    normalize_lifecycle_label(item.get("label")) is None or
                    item.get("source_episode_id", observation.episode_id) != observation.episode_id or
                    source_uncertain and not exact_current_official_frame):
                continue
            if current_frame is not None and source_frame is not None and source_frame != current_frame:
                continue
            source_capture = item.get("source_capture_s", current_capture)
            age = (current_capture - source_capture
                   if current_capture is not None and isinstance(source_capture, (int, float)) else 0.0)
            if age < -0.02 or age > self.OCR_MAX_AGE_S:
                continue
            region = item.get("region") or (0.0, 0.0, 1.0, 1.0)
            try:
                area = min(1.0, max(0.0, float(region[2]) * float(region[3])))
            except (TypeError, ValueError, IndexError):
                area = 1.0
            label = normalize_lifecycle_label(item.get("label"))
            specificity = (1.0 - area) * .04
            terminal_priority = .24 if label in {"failure", "success", "loading", "overlay"} else 0.0
            freshness = .02 * max(0.0, 1.0 - max(0.0, age) / self.OCR_MAX_AGE_S)
            ranked.append({**item, "label": label,
                "_evidence_score": (float(item.get("similarity", 1.0)) *
                    float(item.get("confidence", 0.0)) + specificity + terminal_priority + freshness)})
        ranked.sort(key=lambda item: item["_evidence_score"], reverse=True)
        definite = [item for item in ranked if item["label"] != "uncertain"]
        visual = definite[0] if definite else (ranked[0] if ranked else None)
        arbitration_reason = None
        if visual is not None:
            uncertain_match = next((item for item in ranked if item["label"] == "uncertain"), None)
            if (uncertain_match is not None and
                    visual["_evidence_score"] - uncertain_match["_evidence_score"] <
                    self.LIFECYCLE_CONFLICT_MARGIN):
                visual = {**uncertain_match, "meaning": "Ambiguous lifecycle visual evidence"}
                arbitration_reason = "uncertain signature is competitive with the strongest lifecycle match"
            elif len(definite) > 1:
                second = definite[1]
                if (visual["label"] != second["label"] and
                        visual["_evidence_score"] - second["_evidence_score"] <
                        self.LIFECYCLE_CONFLICT_MARGIN):
                    visual = {**visual, "label": "uncertain",
                        "meaning": f"Conflicting {visual['label']} and {second['label']} evidence",
                        "confidence": 0.0}
                    arbitration_reason = "competing lifecycle signatures have similar evidence strength"
        # Compare OCR and visual evidence on one scale. OCR text is more
        # specific than a broad playfield template, while freshness decays its
        # score and same-frame visual evidence remains strongest when tied.
        if text_state is not None and visual is not None and visual.get("label") != "uncertain":
            visual_score = float(visual.get("_evidence_score", 0.0))
            ocr_specificity = .13 if text_state in {"failure", "success", "loading", "overlay", "title"} else .08
            ocr_freshness = max(0.0, 1.0 - max(0.0, ocr_age) / self.OCR_CURRENT_MAX_AGE_S)
            ocr_score = .92 + ocr_specificity + .02 * ocr_freshness
            if visual["label"] != text_state:
                difference = ocr_score - visual_score
                if abs(difference) < self.LIFECYCLE_CONFLICT_MARGIN:
                    visual = {**visual, "label": "uncertain",
                        "meaning": f"Conflicting OCR {text_state} and visual {visual['label']} evidence",
                        "confidence": 0.0}
                    arbitration_reason = "fresh OCR and visual lifecycle evidence conflict"
                elif difference > 0:
                    visual = None
                    arbitration_reason = f"fresh specific OCR {text_state} outranked visual signature"
                else:
                    arbitration_reason = f"visual {visual['label']} signature outranked OCR {text_state}"
        visual_score = float(visual.get("_evidence_score", 0.0)) if visual is not None else 0.0
        if visual is not None:
            visual.pop("_evidence_score", None)
        state = visual.get("label") if visual else text_state
        evidence: list[str] = []
        if arbitration_reason:
            evidence.append(arbitration_reason)
        state_evidence_capture = (visual.get("source_capture_s", current_capture)
                                  if visual else ocr_capture if text_state else current_capture)
        state_evidence_uncertain = (bool(visual.get("source_timestamp_uncertain",
                    capture_uncertain)) if visual else
                    not ocr_timestamp_valid if text_state else capture_uncertain)
        state_evidence_id = (visual.get("source_observation_id", observation.observation_id)
                             if visual else ocr_source.observation_id if text_state and ocr_source else
                             observation.observation_id)
        state_evidence_confidence = (float(visual.get("confidence", 0.0)) if visual else
            0.92 if text_state in {"failure", "success", "loading", "overlay"} else
            0.78 if text_state else 0.2)
        evidence.append(f"source:{state_evidence_id}:capture={state_evidence_capture}:uncertain={state_evidence_uncertain}")
        # A fresh numeric gameplay HUD is positive evidence even when an old
        # broad title template still resembles the current frame. Explicit
        # start/terminal text prevents static menu counters being mistaken for
        # active play. OCR source identity is retained in the evidence record.
        # A numeric HUD by itself is not sufficient when the same screen also
        # carries a reliable terminal, pause, or loading signature. Those
        # states commonly preserve the score display in an overlay.
        visual_blocks_active = bool(visual and visual.get("label") in {
            "overlay", "loading", "failure", "success", "recovery"})
        active_hud = bool(ocr_source and ocr_source_current and ocr_after_dispatch and
                          ocr_fresh_for_current and ocr_source.full_frame_scan_complete and
                          self._text and _ACTIVE_HUD.search(self._text) and
                          not _START.search(self._text) and not _FAIL.search(self._text) and
                          not _SUCCESS.search(self._text) and not _LOADING.search(self._text) and
                          not _OVERLAY.search(self._text) and
                          not _MENU_CONTEXT.search(self._text) and
                          not visual_blocks_active)
        # Generic gameplay confirmation requires unique, certain feature frames
        # captured after physical input and activity above an input-free
        # animation baseline. A held-state flag alone is not causal evidence.
        # Official GGA provides an ordered frame counter and episode clock but
        # not the browser's wall-clock capture instant. Receipt monotonic time
        # plus the authoritative frame number is sufficient for ordering; keep
        # the original uncertainty flag in emitted provenance.
        feature_uncertain = bool(capture_uncertain or
            getattr(features, "source_timestamp_uncertain", False)) and not official_frame_order
        feature_identity = (feature_episode,
            feature_frame_id if feature_frame_id is not None else observation.observation_id)
        feature_valid = bool(features is not None and feature_capture is not None and
            isinstance(feature_capture, (int, float)) and math.isfinite(float(feature_capture)) and
            not feature_uncertain and feature_episode == observation.episode_id and
            feature_scene == scene_id and
            (current_capture is None or feature_capture <= current_capture + .001))
        if self._gameplay_activity_scene_id != scene_id:
            self._gameplay_activity_streak = 0
            self._gameplay_activity_last_identity = None
            self._gameplay_activity_last_capture_s = None
            self._gameplay_activity_idle_baseline.clear()
            self._gameplay_activity_last_dispatch_s = None
            self._gameplay_activity_dispatches.clear()
            self._lifecycle_start_reference_hash = None
            self._lifecycle_start_reference_capture_s = None
            self._lifecycle_start_episode_id = None
            self._lifecycle_start_scene_id = None
            self._lifecycle_start_activity_streak = 0
            self._lifecycle_start_last_identity = None
            self._lifecycle_start_last_capture_s = None
            self._gameplay_activity_scene_id = scene_id
        allowed_game_controls = {self._canonical(str(key)) for key in controls - lifecycle}
        held_state = getattr(observation, "held_state", None)
        held_keys: set[str] = set()
        held_buttons: set[str] = set()
        if isinstance(held_state, dict):
            held_keys = {"key:" + self._canonical(str(key)) for key in
                (held_state.get("keys") or held_state.get("held_keys") or ())}
            button_names = {0: "left", 1: "middle", 2: "right",
                            "0": "left", "1": "middle", "2": "right"}
            held_buttons = {"button:" + str(button_names.get(button, button)).casefold()
                for button in (held_state.get("buttons") or held_state.get("held_buttons") or ())}
        for event in _dispatch_events(observation):
            kind = str(event.get("event", "")).casefold()
            event_episode = event.get("episode_id", observation.episode_id)
            event_scene = event.get("scene_id", event.get("source_scene_id", scene_id))
            if event_episode != observation.episode_id or event_scene != scene_id:
                continue
            timestamp = event.get("input_dispatch_monotonic_s")
            if not isinstance(timestamp, (int, float)) or not math.isfinite(float(timestamp)):
                continue
            timestamp = float(timestamp)
            key = self._canonical(str(event.get("key", "")))
            if kind in {"keydown", "key_down", "keyboarddown"}:
                identity = "key:" + key
                dispatch_record = {
                    "control": identity, "timestamp_s": timestamp,
                    "game_time_s": event.get("input_dispatch_game_time_s"),
                    "episode_id": event_episode, "scene_id": event_scene,
                    "held_capable": True, "released_at_s": None}
                self._gameplay_dispatch_history.append(dict(dispatch_record))
                if key in allowed_game_controls:
                    self._gameplay_activity_dispatches[identity] = dispatch_record
                    self._gameplay_activity_last_dispatch_s = max(
                        timestamp, self._gameplay_activity_last_dispatch_s or timestamp)
            elif kind in {"keyup", "key_up", "keyboardup"}:
                identity = "key:" + key
                record = self._gameplay_activity_dispatches.get(identity)
                if record and record["episode_id"] == event_episode and record["scene_id"] == event_scene:
                    record["released_at_s"] = timestamp
            elif kind in {"mousedown", "mouse_down"}:
                number = event.get("button", event.get("button_name", "left"))
                names = {0: "left", 1: "middle", 2: "right",
                         "0": "left", "1": "middle", "2": "right"}
                identity = "button:" + str(names.get(number, number)).casefold()
                dispatch_record = {
                    "control": identity, "timestamp_s": timestamp,
                    "game_time_s": event.get("input_dispatch_game_time_s"),
                    "episode_id": event_episode, "scene_id": event_scene,
                    "held_capable": True, "released_at_s": None}
                self._gameplay_dispatch_history.append(dict(dispatch_record))
                if allow_mouse:
                    self._gameplay_activity_dispatches[identity] = dispatch_record
                    self._gameplay_activity_last_dispatch_s = max(
                        timestamp, self._gameplay_activity_last_dispatch_s or timestamp)
            elif kind in {"mouseup", "mouse_up"}:
                number = event.get("button", event.get("button_name", "left"))
                names = {0: "left", 1: "middle", 2: "right",
                         "0": "left", "1": "middle", "2": "right"}
                identity = "button:" + str(names.get(number, number)).casefold()
                record = self._gameplay_activity_dispatches.get(identity)
                if record and record["episode_id"] == event_episode and record["scene_id"] == event_scene:
                    record["released_at_s"] = timestamp
            elif kind in {"mousemove", "mouse_move"} and allow_mouse:
                identity = f"mouse_move:{event.get('event_id', timestamp)}"
                self._gameplay_activity_dispatches[identity] = {
                    "control": "mouse_move", "timestamp_s": timestamp,
                    "episode_id": event_episode, "scene_id": event_scene,
                    "held_capable": False, "released_at_s": timestamp}
                self._gameplay_activity_last_dispatch_s = max(
                    timestamp, self._gameplay_activity_last_dispatch_s or timestamp)
        # The held-state snapshot is authoritative for continuous controls.
        if isinstance(held_state, dict):
            for identity, record in self._gameplay_activity_dispatches.items():
                if (record.get("held_capable") and record.get("released_at_s") is None and
                        identity not in held_keys and identity not in held_buttons):
                    record["released_at_s"] = feature_capture
        # Bound recent dispatch evidence. Released inputs remain usable only
        # for the original one-second discrete response window.
        self._gameplay_activity_dispatches = {identity: record
            for identity, record in self._gameplay_activity_dispatches.items()
            if (feature_capture is None or
                (record.get("held_capable") and record.get("released_at_s") is None and
                 record.get("control") in (held_keys | held_buttons)) or
                feature_capture - float(record.get("released_at_s") or record["timestamp_s"]) <= 1.05)}
        confirmed_input_interval = bool(feature_valid and any(
            record.get("episode_id") == feature_episode and record.get("scene_id") == feature_scene and
            float(record["timestamp_s"]) <= float(feature_capture) and
            ((record.get("held_capable") and record.get("released_at_s") is None and
              record.get("control") in (held_keys | held_buttons)) or
             float(feature_capture) - float(record.get("released_at_s") or record["timestamp_s"]) <= 1.0)
            for record in self._gameplay_activity_dispatches.values()))
        confirmed_transition_interval = bool(
            self._last_dispatch_game_time_s is not None and ocr_frame_ordered and
            ocr_source is not None and
            isinstance(ocr_source.elapsed_gameplay_s, (int, float)) and
            0.0 < float(ocr_source.elapsed_gameplay_s) -
                float(self._last_dispatch_game_time_s) <= self.POST_DISPATCH_GAMEPLAY_EVIDENCE_S)
        numeric_indicator = (ocr_source.numeric_indicator if ocr_source and
            isinstance(ocr_source.numeric_indicator, dict) else None)
        numeric_region = numeric_indicator.get("region") if numeric_indicator else None
        numeric_region_valid = bool(numeric_region and len(numeric_region) == 4 and
            all(isinstance(value, (int, float)) and math.isfinite(float(value))
                for value in numeric_region) and
            0 <= numeric_region[0] < 1 and 0 <= numeric_region[1] < 1 and
            0 < numeric_region[2] <= 1 and 0 < numeric_region[3] <= 1 and
            numeric_region[0] + numeric_region[2] <= 1.001 and
            numeric_region[1] + numeric_region[3] <= 1.001)
        held_control = bool(held_keys or held_buttons)
        duplicate_or_out_of_order = bool(feature_valid and (
            feature_identity == self._gameplay_activity_last_identity or
            (self._gameplay_activity_last_capture_s is not None and
             float(feature_capture) <= self._gameplay_activity_last_capture_s)))
        if feature_valid and not duplicate_or_out_of_order:
            self._gameplay_activity_last_identity = feature_identity
            self._gameplay_activity_last_capture_s = float(feature_capture)
        # Aggregate grayscale motion is small in games with a large, steady
        # playfield and small moving sprites. Keep a low floor here; the
        # separate input-free baseline comparison below rejects ordinary menu
        # animation and still requires distinct post-dispatch frames.
        screen_activity = bool(features is not None and
            float(getattr(features, "difference", 0.0) or 0.0) >= .0025 and
            float(getattr(features, "changed_fraction", 0.0) or 0.0) >= .008)
        baseline = list(self._gameplay_activity_idle_baseline)
        if baseline:
            ordered_difference = sorted(item[0] for item in baseline)
            ordered_changed = sorted(item[1] for item in baseline)
            ordered_motion = sorted(item[2] for item in baseline)
            baseline_difference = ordered_difference[len(ordered_difference) // 2]
            baseline_changed = ordered_changed[len(ordered_changed) // 2]
            baseline_motion = ordered_motion[len(ordered_motion) // 2]
        else:
            baseline_difference = baseline_changed = baseline_motion = float("inf")
        try:
            motion_level = math.hypot(float(getattr(features, "motion_x", 0.0)),
                                      float(getattr(features, "motion_y", 0.0)))
            observed_difference = float(getattr(features, "difference", 0.0))
            observed_changed = float(getattr(features, "changed_fraction", 0.0))
        except (TypeError, ValueError):
            motion_level = observed_difference = observed_changed = 0.0
        exceeds_idle_baseline = bool(baseline and
            observed_difference >= max(.0025, baseline_difference + .001) and
            observed_changed >= max(.008, baseline_changed + .003) and
            (motion_level >= baseline_motion + .08 or
             observed_difference >= baseline_difference + .02))
        numeric_supported_by_change = bool(numeric_region_valid and ocr_source and
            ocr_source.full_frame_scan_complete and ocr_source_current and
            ocr_after_dispatch and ocr_fresh_for_current and feature_valid and
            (confirmed_input_interval or confirmed_transition_interval) and
            observed_difference >= .0015 and
            observed_changed >= .01 and not text_state and
            not (visual and visual.get("label") in {
                "title", "loading", "overlay", "failure", "success", "recovery"}))
        numeric_supported_by_signature = bool(numeric_region_valid and ocr_source and
            ocr_source.full_frame_scan_complete and ocr_source_current and
            ocr_after_dispatch and ocr_fresh_for_current and visual and
            visual.get("label") == "active")
        numeric_progress_rows = []
        if numeric_region_valid and ocr_source is not None:
            current_region = tuple(float(value) for value in numeric_region)
            numeric_progress_rows = [row for row in self._numeric_indicator_history
                if row.get("episode_id") == observation.episode_id and
                   row.get("scene_id") == scene_id and
                   all(abs(float(row["region"][index]) - current_region[index]) <= .02
                       for index in range(4))][-3:]
        numeric_progress_dispatch = bool(numeric_progress_rows and any(
            record.get("episode_id") == observation.episode_id and
            record.get("scene_id") == scene_id and
            isinstance(record.get("game_time_s"), (int, float)) and
            isinstance(numeric_progress_rows[0].get("game_time_s"), (int, float)) and
            float(record["game_time_s"]) < float(numeric_progress_rows[0]["game_time_s"])
            for record in self._gameplay_dispatch_history))
        numeric_progress_current = bool(numeric_progress_rows and ocr_source and
            numeric_progress_rows[-1].get("source_key") ==
                (ocr_source.observation_id or ocr_source.frame_id))
        numeric_progress = bool(
            len(numeric_progress_rows) == 3 and ocr_source and
            numeric_progress_current and
            ocr_source.full_frame_scan_complete and ocr_source_current and
            ocr_after_dispatch and ocr_fresh_for_current and
            all(numeric_progress_rows[index + 1]["value"] > numeric_progress_rows[index]["value"]
                for index in range(2)) and
            numeric_progress_rows[-1].get("capture_s") is not None and
            numeric_progress_rows[0].get("capture_s") is not None and
            float(numeric_progress_rows[-1]["capture_s"]) -
                float(numeric_progress_rows[0]["capture_s"]) <= 3.0 and
            numeric_progress_dispatch and not text_state and
            not (visual and visual.get("label") in {
                "title", "loading", "overlay", "failure", "success", "recovery"}))
        numeric_active_hud = (numeric_supported_by_change or
            numeric_supported_by_signature or numeric_progress)
        if numeric_indicator:
            evidence.append("numeric_hud_gate=" + json.dumps({
                "region_valid": numeric_region_valid,
                "source_current": ocr_source_current,
                "official_frame_order": official_frame_order,
                "official_after_dispatch": official_evidence_after_dispatch,
                "post_dispatch": ocr_after_dispatch,
                "fresh": ocr_fresh_for_current,
                "full_scan": bool(ocr_source and ocr_source.full_frame_scan_complete),
                "recent_increasing_samples": len(numeric_progress_rows),
                "current_sample_matches": numeric_progress_current,
                "prior_dispatch": numeric_progress_dispatch,
                "text_state": text_state,
                "visual_state": visual.get("label") if visual else None,
                "changed_fraction": round(float(getattr(features, "changed_fraction", 0) or 0), 4),
                "difference": round(float(getattr(features, "difference", 0) or 0), 4),
                "active": numeric_active_hud,
            }, separators=(",", ":")))
        explicit_title = bool(text_state == "title" or
            (visual is not None and visual.get("label") == "title"))
        public_start_instruction = bool(_KEY_START.search(instructions))
        if (self.state == "unknown" and public_start_instruction and
                self._initial_hash is None and features is not None):
            self._initial_hash = getattr(features, "perceptual_hash", None)
        # The first screenshot may be an unlabelled loading frame. Startup
        # inference from public controls happens later in this method, so gather
        # a short input-free baseline while state is still unknown or title.
        startup_baseline_phase = bool(self.state in {"unknown", "title"} and
            public_start_instruction and self._last_dispatch_monotonic_s is None and
            not self._awaiting_transition and feature_valid)
        title_baseline_phase = bool((state == "title" or startup_baseline_phase) and
            self._last_dispatch_monotonic_s is None and not self._awaiting_transition)
        explicit_non_gameplay = bool((visual and visual.get("label") in {
            "title", "loading", "overlay", "failure", "success"}) or
            text_state in {"title", "failure", "success", "loading", "overlay"})
        if explicit_non_gameplay:
            self._gameplay_activity_streak = 0
            # Keep an input-free title baseline until the first lifecycle
            # action is physically dispatched. Preserve that baseline while
            # its transition is being verified; later title visits (for
            # example after a death) begin a fresh baseline after the previous
            # confirmed dispatch has been cleared.
            if not title_baseline_phase and not (explicit_title and self._awaiting_transition):
                self._gameplay_activity_idle_baseline.clear()
        elif (feature_valid and not duplicate_or_out_of_order and confirmed_input_interval and
              screen_activity and exceeds_idle_baseline and not explicit_title and
              not visual_blocks_active):
            self._gameplay_activity_streak += 1
        elif feature_valid and not duplicate_or_out_of_order:
            self._gameplay_activity_streak = 0
        if (feature_valid and not duplicate_or_out_of_order and not confirmed_input_interval and
                not held_control and (not explicit_non_gameplay or title_baseline_phase)):
            self._gameplay_activity_idle_baseline.append((observed_difference,
                observed_changed, motion_level))
            if (title_baseline_phase and isinstance(feature_frame_id, int) and
                    isinstance(getattr(features, "perceptual_hash", None), str) and
                    getattr(features, "perceptual_hash", "")):
                self._lifecycle_start_reference_hash = features.perceptual_hash
                self._lifecycle_start_reference_capture_s = float(feature_capture)
                self._lifecycle_start_episode_id = feature_episode
                self._lifecycle_start_scene_id = feature_scene
        if explicit_non_gameplay:
            self._lifecycle_start_activity_streak = 0
            self._lifecycle_start_last_identity = None
            self._lifecycle_start_last_capture_s = None
        start_transition_frame = False
        dispatch_capture = self._last_dispatch_monotonic_s
        reference_hash = self._lifecycle_start_reference_hash
        if (reference_hash and dispatch_capture is not None and self._attempts > 0 and
                feature_valid and feature_capture is not None and
                self._lifecycle_start_reference_capture_s is not None and
                self._lifecycle_start_episode_id == feature_episode and
                self._lifecycle_start_scene_id == feature_scene and
                self._lifecycle_start_reference_capture_s <= dispatch_capture <= feature_capture and
                0.0 <= float(feature_capture) - dispatch_capture <= 8.0 and
                not explicit_non_gameplay):
            try:
                reference_value = int(reference_hash, 16)
                current_value = int(str(getattr(features, "perceptual_hash", "")), 16)
                hash_changed = ((reference_value ^ current_value).bit_count() / 64.0) >= .12
            except (TypeError, ValueError):
                hash_changed = False
            # A newly entered playfield can be static (turn-based grids and
            # paused-by-default games are common). Require distinct, certain
            # frames that differ from the pre-input source instead of requiring
            # motion between adjacent frames.
            start_transition_frame = hash_changed
        if start_transition_frame and not duplicate_or_out_of_order:
            if (feature_identity != self._lifecycle_start_last_identity and
                    (self._lifecycle_start_last_capture_s is None or
                     float(feature_capture) > self._lifecycle_start_last_capture_s)):
                self._lifecycle_start_activity_streak += 1
                self._lifecycle_start_last_identity = feature_identity
                self._lifecycle_start_last_capture_s = float(feature_capture)
        elif feature_valid and not duplicate_or_out_of_order:
            self._lifecycle_start_activity_streak = 0
            self._lifecycle_start_last_identity = None
            self._lifecycle_start_last_capture_s = None
        start_transition_confirmation = self._lifecycle_start_activity_streak >= 2
        activity_confirmation = self._gameplay_activity_streak >= 2
        if activity_confirmation:
            evidence.append("two changing agent-visible playfield frames followed actual input")
        # A specific terminal/loading/overlay OCR finding wins over a generic
        # active template on the same or newer source frame. Conversely, fresh
        # gameplay HUD text may defeat a broad title template.
        terminal_text = text_state in {"failure", "success", "loading", "overlay"}
        if terminal_text and visual and visual.get("label") == "active" and ocr_timestamp_valid:
            state = text_state
            state_evidence_capture = ocr_capture
            state_evidence_uncertain = False
            state_evidence_id = ocr_source.observation_id
            state_evidence_confidence = .92
            evidence.append(f"specific OCR state {text_state} outranked generic active signature")
        if active_hud and text_state is None:
            hud_score = .82 + .12 + .02 * max(
                0.0, 1.0 - max(0.0, ocr_age) / self.OCR_CURRENT_MAX_AGE_S)
            if (visual and visual.get("label") == "title" and
                    abs(hud_score - visual_score) < self.LIFECYCLE_CONFLICT_MARGIN):
                state = "uncertain"
                evidence.append("numeric HUD and title signature have competing evidence strength")
            elif visual and visual.get("label") == "title" and visual_score > hud_score:
                evidence.append("specific title signature outranked numeric gameplay HUD")
            else:
                state = "active"
                state_evidence_capture = ocr_capture if ocr_timestamp_valid else None
                state_evidence_uncertain = not ocr_source_current
                state_evidence_id = ocr_source.observation_id
                state_evidence_confidence = .82
                evidence.append(f"fresh gameplay HUD text:{self._text_source.observation_id if self._text_source else 'unknown'}")
        if numeric_active_hud and not active_hud:
            state = "active"
            state_evidence_capture = ocr_capture if ocr_timestamp_valid else None
            state_evidence_uncertain = not ocr_source_current
            state_evidence_id = ocr_source.observation_id
            state_evidence_confidence = .8
            support = ("active visual signature" if numeric_supported_by_signature else
                       "repeated increasing source-grounded indicator" if numeric_progress else
                       "observed post-input visual change")
            evidence.append(f"source-grounded numeric indicator {numeric_indicator.get('value')} at "
                f"region={tuple(round(float(value), 4) for value in numeric_region)} supported by {support}")
        capture = state_evidence_capture
        pending_capture = capture if capture is not None else current_capture
        pending_dispatch_is_future = bool(self._pending_action and pending_capture is not None and any(
            event.get("source_observation_id") == self._pending_observation_id and
            _dispatch_matches(self._pending_action, event) and
            event.get("input_dispatch_monotonic_s") is not None and
            event["input_dispatch_monotonic_s"] > pending_capture for event in _dispatch_events(observation)))
        positive_capture = current_capture
        positive_is_current = (official_evidence_after_dispatch or
            (not capture_uncertain and
             (self._last_dispatch_monotonic_s is None or positive_capture is not None and
              positive_capture >= self._last_dispatch_monotonic_s)))
        protected_current_state = bool(
            text_state in {"failure", "success", "loading", "overlay"} or
            (visual and visual.get("label") in {"failure", "success", "loading", "overlay"} and
             visual_score >= .95))
        # Motion caused by a menu selection or credits screen is not sufficient
        # to establish gameplay. Generic activity may resolve an uncertain
        # state, but an established non-gameplay state needs explicit current
        # gameplay evidence (HUD, active signature, or strategic confirmation).
        activity_can_confirm = bool((activity_confirmation or start_transition_confirmation) and (
            self.state not in {"title", "overlay", "loading", "failure", "success", "recovery"} or
            # A source-grounded lifecycle action has already been physically
            # dispatched. Its distinct, post-dispatch response may therefore
            # resolve a previously confirmed title state once its OCR evidence
            # is no longer current.
            self._awaiting_transition and self.state == "title" or
            start_transition_confirmation and self.state in {"title", "uncertain"}))
        if ((positive_gameplay_evidence or activity_can_confirm) and not pending_dispatch_is_future and
                positive_is_current and not protected_current_state):
            state = "active"
            capture = positive_capture
            state_evidence_capture = positive_capture
            state_evidence_uncertain = capture_uncertain
            state_evidence_id = observation.observation_id
            state_evidence_confidence = max(state_evidence_confidence, .95)
            evidence.append("explicit agent-visible gameplay confirmation" if positive_gameplay_evidence
                            else "distinct post-dispatch playfield frames differ from the title source"
                            if start_transition_confirmation else
                            "agent-visible activity confirmed after dispatched gameplay input")
        elif (positive_gameplay_evidence or activity_can_confirm) and protected_current_state:
            evidence.append("positive gameplay evidence retained below stronger current terminal or overlay evidence")
        elif positive_gameplay_evidence:
            evidence.append("positive gameplay evidence lacks a certain post-dispatch capture timestamp")
        if text_state:
            evidence.append(f"ocr:{text_state}:{self._text_source.observation_id if self._text_source else 'unknown'}")
        if visual:
            evidence.append(f"signature:{visual.get('signature_id')}:{visual.get('meaning')}")
        if (state == "active" and self._last_dispatch_monotonic_s is not None and
                not official_evidence_after_dispatch and
                (capture is None or state_evidence_uncertain or
                 capture < self._last_dispatch_monotonic_s)):
            evidence.append("active evidence cannot verify the newer lifecycle dispatch")
            state = None
        if state is None and self.state == "active" and not self._awaiting_transition:
            state = "active"
            evidence.append("continuity from previously confirmed gameplay")
        bootstrap = _KEY_START.search(instructions)
        waiting = self._awaiting_transition and self._last_dispatch_t is not None and (
            float(observation.t) - self._last_dispatch_t < self.TRANSITION_GRACE_S - 1e-9)
        if state is None and (self.recovery_program_running or waiting):
            state = self.recovery_context_state
            evidence.append("bounded transition verification")
        if state is None and self._pending_action is not None:
            state = self.recovery_context_state
            evidence.append("waiting for physical lifecycle dispatch confirmation")
        if self.state == "unknown" and bootstrap:
            self._initial_hash = getattr(features, "perceptual_hash", None)
        if (state is None and bootstrap and self.state in {"unknown", "uncertain", "title"}
                and self._initial_hash is not None and
                getattr(features, "perceptual_hash", None) == self._initial_hash):
            state = "title"
            evidence.append("unchanged startup frame while lifecycle transition remains unconfirmed")
        if state is None and bootstrap and self.state == "unknown":
            state = "title"
            evidence.append("explicit public start control at startup")
        if state is None and self.state == "recovery_exhausted":
            state = self.state
        if state is None:
            state = "uncertain"
            evidence.append("no positive gameplay or lifecycle evidence")

        cue_key = (visual.get("signature_id") if visual else None,
                   repr(visual.get("associated_action")) if visual else None, text_state,
                   str(self._text).casefold()[:160] if text_state else None,
                   instructions.casefold()[:120], tuple(sorted(controls | lifecycle)))
        if (not visual and not text_state and self._evidence_key is not None
                and state in (self.state, "recovery_exhausted", "uncertain")
                and cue_key[-2:] == self._evidence_key[-2:]):
            cue_key = self._evidence_key
        if cue_key != self._evidence_key:
            self._ownership_since = None
            self._ownership_timed_out = False
            self._strategic_alternatives.clear()
            self._attempts = self._failed_attempts = 0
            self._last_failed_t = None
            self._escalated_key = None
            self._unresolved_state = None
        self._evidence_key = cue_key
        if state == "recovery_exhausted":
            state = self._unresolved_state

        # State-specific transition action, all routed through the public action validator.
        action = None
        recovery_failed = False
        actionable = state in {"title", "overlay", "failure", "success", "recovery"}
        if state == "title":
            match = bootstrap
            key_text = match.group(1).casefold() if match else ""
            if key_text == "any key":
                key = next((self._canonical(str(candidate)) for candidate in
                    (*allowed_keys, *lifecycle_keys)
                    if self._canonical(str(candidate)) in controls | lifecycle), None)
            else:
                key = self._canonical(key_text) if match else None
            if visual and visual.get("associated_action"):
                raw = visual["associated_action"]
            elif key in controls | lifecycle:
                raw = {"action": "press_key", "key": key, "duration": 0.05}
            elif _CLICK_START.search(instructions) and allow_mouse and visual and visual.get("region"):
                raw = {"action": "click"}
            elif (_PLAY_MENU.search(self._text) and (_MENU_CONTEXT.search(self._text) or
                    _CONTROL_INSTRUCTION_CONTEXT.search(self._text))
                    and allow_mouse and ocr_source and ocr_source.play_region):
                region = ocr_source.play_region
                raw = {"action": "click"}
                evidence.append("OCR-confirmed Play control; click grounded in its detected text region")
            else:
                raw = None
        elif state in {"failure", "overlay", "success", "recovery"}:
            raw = visual.get("associated_action") if visual else None
            if not raw and state == "failure":
                key = next((item for item in ("r", "Space", "Enter") if item in controls | lifecycle), None)
                raw = {"action": "press_key", "key": key, "duration": 0.05} if key else None
            elif not raw and state == "overlay":
                key = next((item for item in ("Escape", "Enter", "Space") if item in controls | lifecycle), None)
                raw = {"action": "press_key", "key": key, "duration": 0.05} if key else None
            elif not raw and state == "success":
                match = _PRESS_KEY.search(self._text)
                key = self._canonical(match.group(1)) if match else None
                raw = {"action": "press_key", "key": key, "duration": 0.05} if key in controls | lifecycle else None
            elif not raw and state == "recovery":
                raw = self._last_action
        else:
            raw = None
        if state == "uncertain" and visual and visual.get("associated_action"):
            raw = visual["associated_action"]
            actionable = True
        if (state == "title" and ocr_source and ocr_source.play_region and
                _PLAY_MENU.search(self._text) and (_MENU_CONTEXT.search(self._text) or
                _CONTROL_INSTRUCTION_CONTEXT.search(self._text))):
            region = tuple(ocr_source.play_region)
        elif visual and visual.get("region"):
            region = tuple(visual["region"])
        else:
            region = (0.0, 0.0, 1.0, 1.0)
        if raw is not None:
            action = self._typed_action(raw, region, controls=controls, lifecycle=lifecycle,
                                        allow_mouse=allow_mouse, viewport=viewport)
        if (state == "title" and action is not None and features is not None and
                feature_valid and feature_frame_id is not None and
                self._last_dispatch_monotonic_s is None and
                len(self._gameplay_activity_idle_baseline) < 2):
            action = None
            evidence.append("collecting distinct input-free title frames before the first start action")
        if self._awaiting_transition and self._last_dispatch_t is not None:
            elapsed = float(observation.t) - self._last_dispatch_t
            if elapsed < self.TRANSITION_GRACE_S - 1e-9:
                action = None
            else:
                self._awaiting_transition = False
                self._gameplay_activity_streak = 0
        if state != "active" and not self._awaiting_transition and not self.recovery_program_running and (
                self._attempts >= self.MAX_ATTEMPTS or self._failed_attempts >= self.MAX_ATTEMPTS):
            self._unresolved_state = state
            state = "recovery_exhausted"
        previous_state = self.state
        transition = f"{previous_state}->{state}" if previous_state != state else None
        if transition:
            self.metrics["transitions"] += 1
        if self._last_t is not None:
            spent = max(0.0, float(observation.t) - self._last_t)
            times = self.metrics["state_seconds"]
            times[previous_state] = times.get(previous_state, 0.0) + spent
        self._last_t = float(observation.t)

        if state == "active" and (previous_state != "active" or self._awaiting_transition):
            recovery_confirmed = bool(self._last_dispatch_monotonic_s is not None and
                ((capture is not None and not state_evidence_uncertain and
                  capture >= self._last_dispatch_monotonic_s) or
                 official_evidence_after_dispatch))
            if self.recovery_program_running:
                self.finish_recovery_program(observation)
            self.metrics["successful_transitions"] += int(previous_state != "active" and recovery_confirmed)
            capture = state_evidence_capture
            dispatch = self._last_dispatch_monotonic_s
            if (capture is not None and dispatch is not None and
                    not state_evidence_uncertain and capture >= dispatch):
                self.metrics["recovery_latency_s"].append(capture - dispatch)
            elif (self._last_dispatch_game_time_s is not None and official_evidence_after_dispatch):
                self.metrics["recovery_latency_s"].append(
                    max(0.0, float(observation.t) - float(self._last_dispatch_game_time_s)))
            self._last_dispatch_monotonic_s = None
            self._last_dispatch_game_time_s = None
            self._last_dispatch_frame_id = None
            self._pending_action = None
            self._failed_attempts = 0
            self._last_failed_t = None
            self._attempts = 0
            self._awaiting_transition = False
            self._last_dispatch_t = None
            self._escalated_key = None
        self.state = state
        self.metrics["states"][state] = self.metrics["states"].get(state, 0) + 1

        if self.recovery_program_running or self._pending_action is not None:
            action = None
        if state == "recovery_exhausted":
            action = None
            recovery_failed = True
            actionable = False
            evidence.append("lifecycle retry limit exhausted")
            if self._escalated_key != self._evidence_key:
                self.metrics["recovery_exhaustions"] += 1
                self.metrics["recovery_failures"] += 1
                self._escalated_key = self._evidence_key
        elif actionable and not self._awaiting_transition and action is not None:
            last = max((t for t in (self._last_dispatch_t, self._last_failed_t) if t is not None), default=None)
            if last is None or float(observation.t) - last >= self.RETRY_BACKOFF_S - 1e-9:
                self._pending_action = action
                self._pending_observation_id = observation.observation_id
                self._pending_capture_s = current_capture
            else:
                action = None
        control_required = state != "active" and (
            self.recovery_program_running or waiting or self._pending_action is not None or action is not None or
            (state not in {"uncertain", "unknown", "recovery_exhausted"} and bool(visual or text_state)))
        if control_required and not self.recovery_program_running:
            if self._ownership_since is None:
                self._ownership_since = float(observation.t)
            if not self._ownership_timed_out and float(observation.t) - self._ownership_since >= self.OWNERSHIP_LIMIT_S:
                self._ownership_timed_out = True
                self.metrics["ownership_timeouts"] = self.metrics.get("ownership_timeouts", 0) + 1
            if self._ownership_timed_out:
                control_required = False
                action = self._pending_action = None
                evidence.append("ownership watchdog returned execution to gameplay")
        elif state == "active":
            self._ownership_since = None
            self._ownership_timed_out = False
        escalate = (state in {"uncertain", "unknown", "recovery", "recovery_exhausted", "success"} or
                    self._ownership_timed_out or recovery_failed or (state != "active" and actionable and action is None))
        confirmation_gates = {
            "official_frame_order": official_frame_order,
            "capture_timestamp_uncertain": capture_uncertain,
            "feature_timestamp_uncertain": feature_uncertain,
            "feature_valid": feature_valid,
            "feature_episode_matches": feature_episode == observation.episode_id,
            "feature_scene_matches": feature_scene == scene_id,
            "feature_age_s": (round(float(current_capture) - float(feature_capture), 4)
                if current_capture is not None and feature_capture is not None else None),
            "duplicate_or_out_of_order": duplicate_or_out_of_order,
            "confirmed_input_interval": confirmed_input_interval,
            "activity_streak": self._gameplay_activity_streak,
            "activity_streak_required": 2,
            "start_frame_hash_changed": start_transition_frame,
            "start_activity_streak": self._lifecycle_start_activity_streak,
            "start_streak_required": 2,
            "ocr_source_current": ocr_source_current,
            "ocr_after_dispatch": ocr_after_dispatch,
            "ocr_fresh_for_current": ocr_fresh_for_current,
            "ocr_frame_age_s": (round(ocr_frame_age, 4) if math.isfinite(ocr_frame_age) else None),
            "active_hud": active_hud,
            "positive_gameplay_evidence": positive_gameplay_evidence,
            "activity_confirmation": activity_confirmation,
            "start_transition_confirmation": start_transition_confirmation,
            "positive_capture_is_current": positive_is_current,
            "pending_dispatch_is_future": pending_dispatch_is_future,
            "protected_terminal_or_overlay": protected_current_state,
            "accepted_active_confirmation": bool(state == "active" and (
                positive_gameplay_evidence or activity_can_confirm or active_hud or
                numeric_active_hud)),
        }
        gate_failures = []
        active_hud_candidate = bool(self._text and _ACTIVE_HUD.search(self._text))
        if active_hud_candidate and not active_hud:
            if not ocr_source_current:
                gate_failures.append("ocr_source_not_current_by_timestamp_or_frame_order")
            elif not ocr_fresh_for_current:
                gate_failures.append("ocr_source_outside_current_frame_freshness_window")
            elif not ocr_after_dispatch:
                gate_failures.append("ocr_source_does_not_follow_latest_dispatch")
            if not ocr_source or not ocr_source.full_frame_scan_complete:
                gate_failures.append("ocr_full_frame_scan_not_complete")
            if _START.search(self._text) or _FAIL.search(self._text) or _SUCCESS.search(self._text) or _LOADING.search(self._text) or _OVERLAY.search(self._text) or _MENU_CONTEXT.search(self._text):
                gate_failures.append("ocr_text_contains_non_gameplay_or_terminal_context")
            if visual_blocks_active:
                gate_failures.append("active_hud_blocked_by_terminal_or_overlay_signature")
        if not (positive_gameplay_evidence or active_hud or numeric_active_hud or activity_can_confirm):
            if not feature_valid:
                gate_failures.append("feature_frame_not_fresh_valid_or_same_episode_scene")
            if feature_uncertain:
                gate_failures.append("feature_timestamp_uncertain_without_official_frame_order")
            if duplicate_or_out_of_order:
                gate_failures.append("duplicate_or_out_of_order_feature_frame")
            if not confirmed_input_interval:
                gate_failures.append("no_confirmed_post_dispatch_gameplay_input_interval")
            if not activity_confirmation and not start_transition_confirmation:
                gate_failures.append("two_frame_activity_or_title_transition_confirmation_not_reached")
            if (self.state in {"title", "uncertain"} and self._awaiting_transition and
                    not start_transition_confirmation):
                if not reference_hash:
                    gate_failures.append("pre_dispatch_title_reference_frame_missing")
                elif not start_transition_frame:
                    gate_failures.append("post_dispatch_frame_did_not_differ_from_title_reference")
                elif self._lifecycle_start_activity_streak < 2:
                    gate_failures.append("two_distinct_post_dispatch_title_transition_frames_not_confirmed")
        if visual and normalize_lifecycle_label(visual.get("label")) == "active" and not positive_gameplay_evidence:
            gate_failures.append("active_visual_signature_did_not_pass_state_arbitration")
        if pending_dispatch_is_future:
            gate_failures.append("pending_lifecycle_dispatch_occurs_after_evidence_capture")
        if protected_current_state:
            gate_failures.append("current_terminal_loading_or_overlay_evidence_blocks_active")
        if not (positive_gameplay_evidence or activity_can_confirm or active_hud or numeric_active_hud):
            gate_failures.append("no_positive_active_gameplay_evidence")
        confirmation_gates["rejection_gates"] = gate_failures
        return LifecycleDecision(state, action, transition, recovery_failed,
            state_evidence_confidence,
            tuple(evidence), control_required=control_required, escalate=escalate,
            source_recognition=source_recognition,
            confirmation_gates=confirmation_gates)


class RejectionFeedback:
    """Deduplicates visual rejection onsets and penalizes matching action identities."""

    def __init__(self, *, enabled: bool = True, suppression_s: float = 30.0):
        self.enabled = enabled
        self.suppression_s = suppression_s
        self._active_cues: set[str] = set()
        self._counts: dict[tuple[str, str, str], int] = {}
        self._expires: dict[tuple[str, str, str], float] = {}
        self._seen_attributions: set[tuple[str, str, str | None]] = set()
        self._seen_attribution_order: list[tuple[str, str, str | None]] = []
        self._last_scene: str | None = None
        self.events: deque[dict[str, Any]] = deque(maxlen=256)

    @staticmethod
    def _coordinate(value: float, extent: float, space: str) -> float:
        numeric = float(value)
        return min(1.0, max(0.0, numeric if space == "normalized" else numeric / max(1.0, extent)))

    @classmethod
    def action_identity(cls, action: dict[str, Any], *, viewport=(1280, 720)) -> tuple[str, str]:
        kind = str(action.get("action", "unknown")).casefold()
        if kind in {"press_key", "press_keys", "set_keys", "key_chunk"}:
            keys = action.get("keys", [action.get("key")])
            if isinstance(keys, str): keys = [keys]
            canonical = tuple(sorted(normalize_key(str(key)) or str(key).casefold()
                                     for key in keys if key))
            return "keys:" + "+".join(canonical), ""
        if kind in {"click", "click_hold", "mouse_move", "drag"}:
            # Runtime adaptation can turn a click into a held click. Both
            # dispatch the same button-down at the rejection target.
            if kind == "click_hold":
                kind = "click"
            x = action.get("x", action.get("x1"))
            y = action.get("y", action.get("y1"))
            if x is None or y is None:
                return f"spatial:{kind}:{action.get('button', 'left')}", "unknown"
            space = action.get("coordinate_space", "pixels")
            nx, ny = cls._coordinate(x, viewport[0], space), cls._coordinate(y, viewport[1], space)
            # 2% bins tolerate rounding and normalized/pixel provenance differences.
            region = f"{round(nx * 50)}:{round(ny * 50)}"
            return f"spatial:{kind}:{action.get('button', 'left')}", region
        stable = {key: value for key, value in action.items()
                  if key not in {"duration", "candidate_id", "execution_id"}}
        return "action:" + str(stable), ""

    def begin_frame(self, *, text: str, visual_rejection: dict[str, Any] | None) -> tuple[str | None, bool]:
        semantic = str(visual_rejection.get("meaning", "")) if visual_rejection else text
        match = _REJECTION.search(semantic or text or "")
        if match is None and not visual_rejection:
            self._active_cues.clear()
            return None, False
        # HUD counters and noisy OCR often change while a rejection banner
        # persists. Key onset detection to the matched cue, not the full frame.
        cue_text = (semantic if visual_rejection else match.group(0)) or text
        cue = re.sub(r"\W+", " ", cue_text.casefold()).strip()[:160]
        cue_id = "cue:" + cue
        onset = cue_id not in self._active_cues
        self._active_cues = {cue_id}
        return cue_id, onset

    def observe(self, text: str, action: dict[str, Any] | None, *, scene_id: str,
                now: float, confirmed_dispatch: bool,
                visual_rejection: dict[str, Any] | None = None,
                observation_id: str | None = None, execution_id: str | None = None,
                physical_dispatch_id: str | None = None,
                certainty: float = 1.0, viewport=(1280, 720), cue_onset: bool | None = None) -> dict[str, Any] | None:
        cue_id, onset = self.begin_frame(text=text, visual_rejection=visual_rejection)
        if cue_onset is not None:
            onset = cue_onset
        if (not self.enabled or cue_id is None or not onset or not confirmed_dispatch or
                not action or certainty < 0.75):
            return None
        # A persistent cue seen on consecutive screenshots must not re-credit
        # the same physical input. New physical presses remain independently
        # eligible even when a game repeats the same rejection text.
        attribution_id = (physical_dispatch_id or execution_id or "", cue_id)
        if execution_id and attribution_id in self._seen_attributions:
            return None
        if execution_id:
            self._seen_attributions.add(attribution_id)
            self._seen_attribution_order.append(attribution_id)
            if len(self._seen_attribution_order) > 4096:
                expired = self._seen_attribution_order.pop(0)
                self._seen_attributions.discard(expired)
        identity, region = self.action_identity(action, viewport=viewport)
        key = (scene_id, identity, region)
        count = (self._counts.get(key, 0) if now < self._expires.get(key, 0) else 0) + 1
        self._counts[key] = count
        self._expires[key] = now + self.suppression_s
        event = {"candidate_id": str(action.get("candidate_id", "")),
                 "action_identity": identity, "target_region": region,
                 "scene_id": scene_id, "count": count, "text": str(
                     visual_rejection.get("meaning", text) if visual_rejection else text)[:240],
                 "signature_id": visual_rejection.get("signature_id") if visual_rejection else None,
                 "observation_id": observation_id, "execution_id": execution_id,
                 "cue_observation_id": observation_id,
                 "physical_dispatch_id": physical_dispatch_id,
                 "certainty": certainty, "cue_id": cue_id, "confirmed": True}
        self.events.append(event)
        return event

    def penalties(self, *, scene_id: str, now: float,
                  candidates: tuple[dict[str, Any], ...] = (), viewport=(1280, 720)) -> dict[str, float]:
        if not self.enabled:
            return {}
        result: dict[str, float] = {}
        for key in tuple(self._counts):
            event_scene, identity, region = key
            expiry = self._expires.get(key, 0)
            if expiry <= now:
                self._counts.pop(key, None)
                self._expires.pop(key, None)
                continue
            count = self._counts[key]
            if event_scene != scene_id:
                continue
            value = min(2.0, 0.8 * count)
            for candidate in candidates:
                action_identity, candidate_region = self.action_identity(candidate.get("action", {}), viewport=viewport)
                if action_identity == identity and candidate_region == region:
                    result[str(candidate.get("id"))] = max(value, result.get(str(candidate.get("id")), 0.0))
        return result

    def scene_changed(self, scene_id: str) -> None:
        if scene_id != self._last_scene:
            self._last_scene = scene_id
            self._active_cues.clear()

