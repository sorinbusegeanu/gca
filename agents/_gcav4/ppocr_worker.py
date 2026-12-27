"""Line-protocol PP-OCR worker, launched with the experiment Paddle venv."""
from __future__ import annotations

from contextlib import redirect_stdout
import base64
from datetime import datetime, timezone
import json
import os
from difflib import SequenceMatcher
from pathlib import Path
import re
import sys
import time


MEASUREMENT_CONFIDENCE_THRESHOLD = 0.70
PPOCR_DETECTION_MODEL_NAME = "PP-OCRv6_tiny_det"
PPOCR_DETECTION_MODEL_DIRECTORY = "PP-OCRv6_tiny_det"
PPOCR_RECOGNITION_MODEL_NAME = "PP-OCRv6_tiny_rec"
PPOCR_RECOGNITION_MODEL_DIRECTORY = "PP-OCRv6_tiny_rec"
PPOCR_DETECTION_LIMIT_SIDE_LEN = 4000
PPOCR_DETECTION_LIMIT_TYPE = "max"


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def _create_detector(text_detection_type, root: Path, device: str):
    models = root / "models/ocr"
    backend = {"enable_mkldnn": False} if device == "cpu" else {}
    return text_detection_type(model_name=PPOCR_DETECTION_MODEL_NAME,
        model_dir=str(models / PPOCR_DETECTION_MODEL_DIRECTORY), device=device,
        limit_side_len=PPOCR_DETECTION_LIMIT_SIDE_LEN,
        limit_type=PPOCR_DETECTION_LIMIT_TYPE, **backend)


def _create_recognizer(text_recognition_type, root: Path, device: str):
    models = root / "models/ocr"
    backend = {"enable_mkldnn": False} if device == "cpu" else {}
    return text_recognition_type(model_name=PPOCR_RECOGNITION_MODEL_NAME,
        model_dir=str(models / PPOCR_RECOGNITION_MODEL_DIRECTORY), device=device, **backend)


def _regions_and_text(detector, recognizer, image_bytes, *, objective_indicators=()):
    import numpy as np
    from PIL import Image
    image = Image.open(__import__("io").BytesIO(image_bytes)).convert("RGB")
    array = np.asarray(image)
    started = time.perf_counter()
    detected = detector.predict(array)[0]
    detection_ms = (time.perf_counter() - started) * 1000
    polygons = detected.get("dt_polys")
    if polygons is None:
        polygons = detected.get("rec_polys")
    if polygons is None:
        polygons = ()
    regions = []
    recognition_ms = 0.0
    for polygon in polygons:
        points = [[int(point[0]), int(point[1])] for point in polygon]
        x0 = max(0, min(point[0] for point in points))
        y0 = max(0, min(point[1] for point in points))
        x1 = min(image.width, max(point[0] for point in points) + 1)
        y1 = min(image.height, max(point[1] for point in points) + 1)
        crop = array[y0:y1, x0:x1]
        if crop.size == 0:
            continue
        started = time.perf_counter()
        recognized = recognizer.predict(crop)[0]
        elapsed = (time.perf_counter() - started) * 1000
        recognition_ms += elapsed
        regions.append({"polygon": points, "bbox": [x0, y0, x1, y1],
            "text": str(recognized.get("rec_text", "")),
            "confidence": float(recognized.get("rec_score", 0.0)),
            "recognition_ms": round(elapsed, 3)})
    valid_indicators = []
    for indicator in objective_indicators or ():
        if not isinstance(indicator, dict):
            continue
        name = str(indicator.get("name") or "").strip()
        kind = indicator.get("kind")
        normalized = indicator.get("bbox_normalized")
        if (not name or not isinstance(kind, str) or kind not in {"score", "resource"} or
                not isinstance(normalized, (list, tuple)) or len(normalized) != 4):
            continue
        try:
            nx0, ny0, nx1, ny1 = (float(value) for value in normalized)
        except (TypeError, ValueError):
            continue
        if (not all(0 <= value <= 1 for value in (nx0, ny0, nx1, ny1)) or
                nx1 <= nx0 or ny1 <= ny0):
            continue
        x0, y0 = int(nx0 * image.width), int(ny0 * image.height)
        x1, y1 = int(nx1 * image.width), int(ny1 * image.height)
        if x1 <= x0 or y1 <= y0:
            continue
        valid_indicators.append({"name": name, "kind": kind, "box": (x0, y0, x1, y1)})

    # Nearby score-labelled boxes often split one HUD row (for example
    # "Score: 0 | High Score: 2"). Read their union so OCR can distinguish
    # the current value from the neighboring record instead of treating a
    # cropped "High Score" as the current score.
    score_indicators = [item for item in valid_indicators if item["kind"] == "score"]
    score_groups = []
    for item in sorted(score_indicators, key=lambda value: (value["box"][1], value["box"][0])):
        x0, y0, x1, y1 = item["box"]
        matched = None
        for group in score_groups:
            gx0, gy0, gx1, gy1 = group["box"]
            vertical_overlap = min(y1, gy1) - max(y0, gy0)
            minimum_height = min(y1 - y0, gy1 - gy0)
            gap = max(gx0 - x1, x0 - gx1, 0)
            if (vertical_overlap > 0 and vertical_overlap >= minimum_height * .5 and
                    gap <= max(1, min(x1 - x0, gx1 - gx0) * .25)):
                matched = group
                break
        if matched is None:
            score_groups.append({"box": item["box"], "items": [item]})
        else:
            bx0, by0, bx1, by1 = matched["box"]
            matched["box"] = (min(bx0, x0), min(by0, y0), max(bx1, x1), max(by1, y1))
            matched["items"].append(item)

    grouped_score_ids = {id(item) for group in score_groups for item in group["items"]}
    recognition_indicators = [item for item in valid_indicators
        if item["kind"] != "score" or id(item) not in grouped_score_ids]
    recognition_indicators.extend({"name": " | ".join(item["name"] for item in group["items"]),
        "kind": "score", "box": group["box"],
        "contributing_indicators": [{"name": item["name"], "kind": item["kind"],
            "bbox_normalized": [item["box"][0] / image.width,
                item["box"][1] / image.height, item["box"][2] / image.width,
                item["box"][3] / image.height]} for item in group["items"]]}
        for group in score_groups)

    for indicator in recognition_indicators:
        name, kind = indicator["name"], indicator["kind"]
        x0, y0, x1, y1 = indicator["box"]
        pad_left = max(2, int((x1-x0) * .04))
        pad_right = max(2, int((x1-x0) * (.35 if kind == "resource" else .04)))
        if kind == "resource":
            for other in valid_indicators:
                if (other["name"] == name and other["box"] == indicator["box"]):
                    continue
                ox0, oy0, ox1, oy1 = other["box"]
                if min(y1, oy1) <= max(y0, oy0):
                    continue
                if ox1 <= x0:
                    pad_left = min(pad_left, x0 - ox1)
                elif ox0 >= x1:
                    pad_right = min(pad_right, ox0 - x1)
        pad_y = max(2, int((y1-y0) * .08))
        crop_x0, crop_y0 = max(0, x0-pad_left), max(0, y0-pad_y)
        crop_x1, crop_y1 = min(image.width, x1+pad_right), min(image.height, y1+pad_y)
        crop = array[crop_y0:crop_y1, crop_x0:crop_x1]
        if crop.size == 0:
            continue
        scale = min(4.0, max(1.0, 48.0 / max(1, crop.shape[0])))
        if scale > 1:
            from PIL import Image
            crop = np.asarray(Image.fromarray(crop).resize(
                (max(1, round(crop.shape[1] * scale)),
                 max(1, round(crop.shape[0] * scale))), Image.Resampling.LANCZOS))
        started = time.perf_counter()
        recognized = recognizer.predict(crop)[0]
        elapsed = (time.perf_counter() - started) * 1000
        recognition_ms += elapsed
        regions.append({"bbox": [x0, y0, x1, y1], "text": str(
            recognized.get("rec_text", "")), "confidence": float(
            recognized.get("rec_score", 0.0)), "recognition_ms": round(elapsed, 3),
            "targeted": True, "indicator_name": name, "indicator_kind": kind,
            **({"contributing_indicators": indicator["contributing_indicators"]}
                if indicator.get("contributing_indicators") else {}),
            "normalized_bbox": [x0 / image.width, y0 / image.height,
                x1 / image.width, y1 / image.height], "enlargement": round(scale, 3)})
    return image.size, regions, detection_ms, recognition_ms, len(polygons)


def _joined_lines(regions):
    lines = []
    for index, region in enumerate(regions):
        x0, y0, x1, y1 = region["bbox"]
        center_y = (y0 + y1) / 2
        height = max(1, y1-y0)
        line = None
        best_distance = float("inf")
        for item in lines:
            line_height = item[2]
            if abs(item[0] - center_y) > max(4, min(height, line_height) * .55):
                continue
            horizontal_gap = min(max(x0 - other_x1, other_x0 - x1, 0)
                for other_x0, other_x1 in item[3])
            if horizontal_gap > max(12, max(height, line_height) * 1.5):
                continue
            distance = abs(item[0] - center_y) + horizontal_gap * .01
            if distance < best_distance:
                best_distance, line = distance, item
        if line is None:
            line = [center_y, [], height, []]
            lines.append(line)
        line[1].append((x0, index, region["text"]))
        line[2] = max(line[2], height)
        line[3].append((x0, x1))
    return [{"text": " ".join(text for _, _, text in sorted(items)),
        "region_indices": [index for _, index, _ in sorted(items)],
        "bbox": [min(regions[index]["bbox"][0] for _, index, _ in items),
            min(regions[index]["bbox"][1] for _, index, _ in items),
            max(regions[index]["bbox"][2] for _, index, _ in items),
            max(regions[index]["bbox"][3] for _, index, _ in items)]}
        for _center, items, _height, _spans in sorted(lines, key=lambda item: item[0])]


def _region_confidence(region):
    try:
        value = float(region.get("confidence", 1.0))
    except (TypeError, ValueError):
        return 0.0
    return value if 0 <= value <= 1 else 0.0


def _button_boxes_from_visual_evidence(regions, visual_button_boxes, image_size):
    """Return actual button rectangles whose centered label OCR agrees with a target."""
    labels = ("ok", "start", "begin", "play", "continue", "restart", "try again", "play again")
    width, height = image_size
    grounded = []
    for region in regions:
        if region.get("targeted"):
            continue
        text = re.sub(r"[^a-z ]", "", str(region.get("text") or "").casefold()).strip()
        label = max(labels, key=lambda candidate: SequenceMatcher(None, text, candidate).ratio())
        if SequenceMatcher(None, text, label).ratio() < .90:
            continue
        x0, y0, x1, y1 = map(float, region.get("bbox", (0, 0, 0, 0)))
        center_x, center_y = (x0 + x1) / 2, (y0 + y1) / 2
        for button_box in visual_button_boxes or ():
            bx0, by0, bx1, by1 = map(float, button_box)
            if bx0 <= center_x <= bx1 and by0 <= center_y <= by1:
                grounded.append((f"BUTTON:{label}", (bx0, by0, bx1, by1)))
    unique = []
    for item in grounded:
        if item not in unique:
            unique.append(item)
    return unique


def _complete_numeric_reading(raw):
    """Normalize a complete OCR number; reject malformed or partial readings."""
    value = re.sub(r"\s+", "", str(raw or "")).replace("’", "'")
    if not value or not re.fullmatch(r"[+-]?[0-9][0-9.,']*", value):
        return None
    sign = value[0] if value[0] in "+-" else ""
    value = value.lstrip("+-")
    separators = [char for char in value if char in ".,'"]
    if not separators:
        return sign + str(int(value))

    if len(separators) == 1:
        separator = separators[0]
        head, tail = value.split(separator, 1)
        if not head.isdigit() or not tail.isdigit():
            return None
        if separator == "'":
            return sign + head + tail if len(tail) == 3 else None
        if len(tail) == 3 and head != "0":
            # A single three-digit comma/dot suffix is locale ambiguous.
            return None
        return sign + head + "." + tail

    # A single separator is resolved as decimal or ambiguous above. Only
    # multi-group forms reach this thousands-separator validation.
    grouped = re.fullmatch(r"\d{1,3}([,.'])\d{3}(?:\1\d{3})+", value)
    if grouped:
        return sign + re.sub(r"[.,']", "", value)

    separator = separators[-1]
    if separator == "'":
        return None
    head, tail = value.rsplit(separator, 1)
    if not tail.isdigit():
        return None
    if not (head.isdigit() or re.fullmatch(
            r"\d{1,3}([,.'])\d{3}(?:\1\d{3})*", head)):
        return None
    return sign + re.sub(r"[.,']", "", head) + "." + tail


def extract_capabilities(regions, image_size, *, visual_button_boxes=()):
    from agents._gcav4.start_restart import _classify_lifecycle
    lines = _joined_lines([region for region in regions if not region.get("targeted")])
    targeted_numeric_scores = []
    targeted_score_unresolved = False
    targeted_resource_unresolved_indices = set()
    score_numeric_unresolved = False
    targeted_resource_unresolved = {}
    currency_symbols = "$£€¥₹₩"
    resource_names = [str(region.get("indicator_name") or "").strip()
        for region in regions if region.get("targeted") and
        region.get("indicator_kind") == "resource" and region.get("indicator_name")]
    resource_names = list(dict.fromkeys(resource_names))
    for index, region in enumerate(regions):
        if not region.get("targeted"):
            continue
        name = str(region.get("indicator_name") or "").strip()
        recognized = str(region.get("text") or "").strip()
        if not name or not recognized:
            continue
        if region.get("indicator_kind") == "score":
            labels = re.findall(r"\b(high\s*score|score)\s*[:#]?\s*[0-9]", recognized, re.I)
            if labels and all("high" in label.casefold() for label in labels):
                continue
            if "high score" in name.casefold() or "best score" in name.casefold():
                continue
        elif region.get("indicator_kind") == "resource":
            label_match = re.search(rf"(?<!\w){re.escape(name)}(?!\w)\s*[:：]?\s*",
                recognized, re.I)
            if label_match:
                next_labels = [match.start() for other_name in resource_names
                    if other_name.casefold() != name.casefold()
                    for match in re.finditer(rf"(?<!\w){re.escape(other_name)}(?!\w)",
                        recognized[label_match.end():], re.I)]
                value_end = label_match.end() + min(next_labels) if next_labels else len(recognized)
                numeric_text = recognized[label_match.end():value_end].strip(" \t|;,")
                numeric_text = re.sub(r"\s*\([+-]\s*\d[\d.,']*\)\s*$", "", numeric_text)
            elif re.fullmatch(rf"\s*[{re.escape(currency_symbols)}]?\s*[+-]?[\d.,']+"
                    r"(?:\s*/\s*[+-]?[\d.,']+)?\s*", recognized):
                numeric_text = recognized.strip()
            else:
                numeric_text = ""
            parts = re.split(r"\s*/\s*", numeric_text.strip()) if numeric_text else []
            normalized_parts = [part.strip() for part in parts]
            if normalized_parts and normalized_parts[0][:1] in currency_symbols:
                normalized_parts[0] = normalized_parts[0][1:].strip()
            valid_parts = (len(normalized_parts) in {1, 2} and all(
                _complete_numeric_reading(part) is not None for part in normalized_parts))
            if not valid_parts:
                targeted_resource_unresolved_indices.add(index)
                targeted_resource_unresolved[name.casefold()] = region
                continue
            target_text = (f"{name}: " + "/".join(normalized_parts))
            lines.append({"text": target_text, "region_indices": [index],
                "bbox": list(region["bbox"]), "confidence": _region_confidence(region),
                "targeted": True, "synthetic_label": target_text != recognized})
            continue
        label = "Score" if region.get("indicator_kind") == "score" else name
        label_present = re.search(rf"\b{re.escape(label)}\b", recognized, re.I)
        if region.get("indicator_kind") == "score" and label_present:
            candidates = list(re.finditer(
                r"\b(?:current\s+)?score\s*[:#]?\s*[$£€]?\s*"
                r"([+-]?[0-9][0-9\s.,'+-]*)", recognized, re.I))
            current_match = next((match for match in candidates if not re.search(
                r"\b(?:high|best)\s*$", recognized[:match.start()], re.I)), None)
            if current_match is not None:
                parsed_number = _complete_numeric_reading(current_match.group(1))
                if parsed_number is None:
                    targeted_score_unresolved = True
                    continue
                # Keep adjacent values such as High Score in the validated
                # text; downstream extraction still needs that distinction.
                target_text = recognized
                targeted_numeric_scores.append((parsed_number, index,
                    list(region["bbox"])))
            else:
                continue
        elif (region.get("indicator_kind") == "score" and
                re.fullmatch(rf"\s*[{re.escape(currency_symbols)}]\s*"
                    r"[+-]?[0-9][0-9\s.,']*\s*", recognized)):
            raw_number = re.sub(rf"[{re.escape(currency_symbols)}]", "", recognized).strip()
            parsed_number = _complete_numeric_reading(raw_number)
            if parsed_number is None:
                targeted_score_unresolved = True
                continue
            target_text = f"Score: {parsed_number}"
            targeted_numeric_scores.append((parsed_number, index, list(region["bbox"])))
        elif label_present or re.search(r"[$£€]\s*[+-]?[0-9]|\b[+-]?[0-9]+(?:[.,][0-9]+)?\s*(?:pts?\.?|points?)\b",
                recognized, re.I):
            target_text = recognized
            if region.get("targeted") and region.get("indicator_kind") == "resource" and label_present:
                target_start = label_present.start()
                other_labels = [str(candidate.get("indicator_name") or "").strip()
                    for candidate in regions if candidate.get("targeted") and
                    candidate.get("indicator_kind") == "resource" and
                    str(candidate.get("indicator_name") or "").strip().casefold() != name.casefold()]
                other_starts = [match.start() for other_name in other_labels
                    if (match := re.search(rf"\b{re.escape(other_name)}\b",
                        recognized[target_start + len(name):], re.I))]
                if other_starts:
                    target_text = recognized[target_start:target_start + len(name) +
                        min(other_starts)]
        elif region.get("indicator_kind") == "score":
            if re.fullmatch(r"[\s\d.,'+-]+", recognized):
                # Validate the full OCR crop. Taking the first numeric prefix
                # would turn malformed values such as 12-34 into a valid 12.
                parsed_number = _complete_numeric_reading(recognized)
                if parsed_number is None:
                    targeted_score_unresolved = True
                    continue
                target_text = f"Score: {parsed_number}"
                targeted_numeric_scores.append((parsed_number, index,
                    list(region["bbox"])))
            else:
                # A score crop can overlap another labeled counter. Do not
                # promote its first number (for example, Floor:1) to score
                # when OCR only captured a fragment of the requested label.
                targeted_score_unresolved = True
                continue
        else:
            target_text = f"{name}: {recognized}"
        lines.append({"text": target_text, "region_indices": [index],
            "bbox": list(region["bbox"]), "confidence": _region_confidence(region),
            "targeted": True,
            "synthetic_label": bool(target_text != recognized or
                region.get("indicator_kind") == "score" and
                target_text.startswith("Score: ") and not label_present and
                not re.search(r"[$£€]|\b(?:pts?\.?|points?)\b", recognized, re.I))})
    targeted_score_ambiguous = len({value for value, _index, _box in
        targeted_numeric_scores}) > 1
    if targeted_score_ambiguous:
        ambiguous_indices = {index for _value, index, _box in targeted_numeric_scores}
        lines = [line for line in lines if not ambiguous_indices.intersection(
            line["region_indices"])]
    text = " ".join(line["text"] for line in lines)
    score_candidates = []
    high_score = None
    score_label_pattern = re.compile(
        r"\b(high\s*score|best\s*score|current\s*score|score)\s*[:#]?\s*"
        rf"[{re.escape(currency_symbols)}]?\s*([+-]?[0-9][0-9\s.,'+-]*)", re.I)
    for line_index, line in enumerate(lines):
        for match in score_label_pattern.finditer(line["text"]):
            synthetic_label = bool(line.get("synthetic_label", False))
            numeric_value = _complete_numeric_reading(match.group(2))
            if numeric_value is None:
                score_numeric_unresolved = True
                continue
            candidate = {"status": "found", "value": numeric_value,
                "text": line["text"], "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"], "confidence": line.get("confidence",
                    min((_region_confidence(regions[index]) for index in
                        line["region_indices"]), default=1.0)),
                "validated_score_region": True,
                "synthetic_label": synthetic_label,
                "synthetic_label_provenance": ("targeted_numeric_score" if synthetic_label else None)}
            if re.search(r"\b(?:high|best)\s*score\b", match.group(1), re.I):
                high_score = candidate
            else:
                candidate["label_rank"] = (0 if synthetic_label else
                    2 if "current" in match.group(1).casefold() else 1)
                score_candidates.append(candidate)
    for line in lines:
        line_confidence = line.get("confidence", min((_region_confidence(regions[index])
            for index in line["region_indices"]), default=1.0))
        for match in re.finditer(r"(?<![\w])([+-]?[0-9][0-9\s.,'+-]*)\s*(?:pts?\.?|points?)\b",
                line["text"], re.I):
            if (re.search(r"\b(?:high|best)\s*score\b", line["text"], re.I) and
                    not re.search(r"\bcurrent\s*score\b", line["text"], re.I)):
                continue
            numeric_value = _complete_numeric_reading(match.group(1))
            if numeric_value is None:
                score_numeric_unresolved = True
                continue
            score_candidates.append({"status": "found", "value": numeric_value,
                "text": line["text"], "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"], "confidence": line_confidence,
                "validated_score_region": True})
    for value, index, box in targeted_numeric_scores:
        score_candidates.append({"status": "found", "value": value,
            "text": regions[index].get("text"), "source_region_indices": [index],
            "source_bbox": box, "confidence": _region_confidence(regions[index]),
            "validated_score_region": True, "label_rank": 0,
            "synthetic_label": True,
            "synthetic_label_provenance": "targeted_numeric_score"})
    reliable_scores = [candidate for candidate in score_candidates
        if candidate["confidence"] >= MEASUREMENT_CONFIDENCE_THRESHOLD]
    # Keep each candidate's source regions intact. A later consumer may reject
    # stale indicator definitions before deduplicating numeric values.
    distinct_scores = {float(candidate["value"]) for candidate in reliable_scores}
    ordered_scores = sorted(reliable_scores,
        key=lambda item: (item.get("label_rank", 0), item["confidence"]), reverse=True)
    by_numeric_value = {}
    for candidate in ordered_scores:
        by_numeric_value.setdefault(float(candidate["value"]), candidate)
    ranked_distinct = sorted(by_numeric_value.values(),
        key=lambda item: (item.get("label_rank", 0), item["confidence"]), reverse=True)
    if len(distinct_scores) > 1 and len(ranked_distinct) > 1 and (
            ranked_distinct[0].get("label_rank", 0) == ranked_distinct[1].get("label_rank", 0)
            and ranked_distinct[0]["confidence"] - ranked_distinct[1]["confidence"] < .15):
        score = {"status": "uncertain", "value": None,
            "text": "conflicting score candidates have similar recognition confidence",
            "source_region_indices": list(dict.fromkeys(index for item in reliable_scores
                for index in item["source_region_indices"])),
            "source_bbox": [item["source_bbox"] for item in reliable_scores],
            "confidence": None}
    elif ranked_distinct:
        score = dict(ranked_distinct[0])
    elif score_candidates:
        score = {"status": "uncertain", "value": None,
            "text": "score recognition confidence is below the required threshold",
            "source_region_indices": list(dict.fromkeys(index for item in score_candidates
                for index in item["source_region_indices"])),
            "source_bbox": [item["source_bbox"] for item in score_candidates],
            "confidence": max(item["confidence"] for item in score_candidates)}
    elif targeted_score_ambiguous:
        score = {"status": "uncertain", "value": None,
            "text": "conflicting targeted numeric score readings",
            "source_region_indices": [index for _value, index, _box in
                targeted_numeric_scores],
            "source_bbox": [box for _value, _index, box in targeted_numeric_scores],
            "confidence": None}
    elif targeted_score_unresolved:
        score = {"status": "uncertain", "value": None,
            "text": "targeted score region contains an adjacent label or partial text",
            "source_region_indices": [index for index, region in enumerate(regions)
                if region.get("targeted") and region.get("indicator_kind") == "score"],
            "source_bbox": [region.get("bbox") for region in regions
                if region.get("targeted") and region.get("indicator_kind") == "score"],
            "confidence": None}
    elif score_numeric_unresolved:
        score = {"status": "uncertain", "value": None,
            "text": "complete score number could not be interpreted reliably",
            "source_region_indices": [], "source_bbox": None, "confidence": None}
    else:
        score = {"status": "missing", "value": None, "text": None,
            "source_region_indices": [], "source_bbox": None, "confidence": None}
    score["high_score"] = high_score["value"] if high_score else None
    score["high_score_text"] = high_score["text"] if high_score else None
    score["high_score_source_region_indices"] = (high_score["source_region_indices"]
        if high_score else [])
    score["high_score_source_bbox"] = high_score["source_bbox"] if high_score else None
    score["candidates"] = [dict(item) for item in sorted(score_candidates,
        key=lambda item: (item.get("label_rank", 0), item["confidence"]), reverse=True)]
    targeted_resource_names = [str(region.get("indicator_name") or "").strip()
        for region in regions if region.get("targeted") and
        region.get("indicator_kind") == "resource" and region.get("indicator_name")]
    resource_labels = (r"battery|nutrients?|energy|health|lives?|iron|stone|wood|gold|coins?|"
        r"fuel|food|water|ore|crystals?|ammo|ammunition|mana|currency|money|cash")
    if targeted_resource_names:
        resource_labels += "|" + "|".join(re.escape(name) for name in targeted_resource_names)
    health_pattern = re.compile(
        rf"\b({resource_labels})\b"
        rf"(?:\s*[:：]?\s*[{re.escape(currency_symbols)}]?\s*([+-]?[0-9][0-9\s.,'+-]*)(?:\s*/\s*([+-]?[0-9][0-9\s.,'+-]*))?)?", re.I)
    resource_numeric_confusable = re.compile(
        rf"(\b(?:{resource_labels})\b\s*[:：]\s*)(日)(?=\s|$|/)", re.I)
    indicators = []
    targeted_indices = {index for index, region in enumerate(regions)
        if region.get("targeted")}
    for line in lines:
        confidence = line.get("confidence", min((_region_confidence(regions[index])
            for index in line["region_indices"]), default=1.0))
        raw_text = line["text"]
        correction_positions = []
        def repair_resource_zero(match):
            correction_positions.append(match.start(2))
            return match.group(1) + "0"
        numeric_text = resource_numeric_confusable.sub(repair_resource_zero, raw_text)
        for match in health_pattern.finditer(numeric_text):
            parsed_value = (_complete_numeric_reading(match.group(2))
                if match.group(2) is not None else None)
            parsed_max = (_complete_numeric_reading(match.group(3))
                if match.group(3) is not None else None)
            indicator = {"kind": match.group(1), "value": parsed_value,
                "max_value": parsed_max,
                "numeric_unresolved": ((match.group(2) is not None and parsed_value is None) or
                    (match.group(3) is not None and parsed_max is None) or
                    bool(set(line["region_indices"]) & targeted_resource_unresolved_indices)),
                "text": raw_text, "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"], "confidence": confidence,
                "targeted": bool(set(line["region_indices"]) & targeted_indices)}
            corrections = [{"from": "日", "to": "0"} for position in
                correction_positions if match.start(2) <= position < match.end(2)]
            if corrections:
                indicator["numeric_corrections"] = corrections
            indicators.append(indicator)
        has_named_currency = False
        for match in health_pattern.finditer(numeric_text):
            if match.group(2) is not None and re.search(r"[$£€]", line["text"]):
                has_named_currency = True
        for match in re.finditer(rf"[{re.escape(currency_symbols)}]\s*([+-]?[0-9][0-9.,']*)\b", line["text"]):
            if has_named_currency or re.search(r"\bscore\b", line["text"], re.I):
                continue
            indicators.append({"kind": "currency", "value": _complete_numeric_reading(match.group(1)),
                "max_value": None, "text": line["text"],
                "source_region_indices": line["region_indices"], "source_bbox": line["bbox"],
                "confidence": confidence, "targeted": False})
    deduplicated_indicators = {}
    for name, region in targeted_resource_unresolved.items():
        if not any(item["kind"].casefold() == name for item in indicators):
            indicators.append({"kind": str(region.get("indicator_name") or name),
                "value": None, "max_value": None, "numeric_unresolved": True,
                "text": str(region.get("text") or ""),
                "source_region_indices": [next(index for index, candidate in enumerate(regions)
                    if candidate is region)], "source_bbox": list(region.get("bbox") or []),
                "confidence": _region_confidence(region), "targeted": True})
    for indicator in indicators:
        key = indicator["kind"].casefold()
        previous = deduplicated_indicators.get(key)
        targeted = bool(set(indicator["source_region_indices"]) & targeted_indices)
        previous_targeted = bool(previous and
            set(previous["source_region_indices"]) & targeted_indices)
        reliable = indicator["confidence"] >= MEASUREMENT_CONFIDENCE_THRESHOLD
        previous_reliable = bool(previous and previous["confidence"] >=
            MEASUREMENT_CONFIDENCE_THRESHOLD)
        numeric = reliable and indicator.get("value") is not None
        previous_numeric = bool(previous and previous_reliable and
            previous.get("value") is not None)
        if (previous is None or (numeric and not previous_numeric) or
                (numeric == previous_numeric and reliable and not previous_reliable) or
                (numeric == previous_numeric and reliable == previous_reliable and
                    targeted and not previous_targeted) or
                (numeric == previous_numeric and reliable == previous_reliable and
                    targeted == previous_targeted and
                 indicator["confidence"] >= previous["confidence"])):
            deduplicated_indicators[key] = indicator
    indicators = list(deduplicated_indicators.values())
    for indicator in indicators:
        if (indicator["confidence"] < MEASUREMENT_CONFIDENCE_THRESHOLD or
                indicator.get("numeric_unresolved") or
                indicator.get("value") is None):
            indicator["status"] = "uncertain"
            indicator["value"] = None
            indicator["max_value"] = None
        else:
            indicator["status"] = "found"
    primary_indicator = next((item for item in indicators if item["status"] == "found"),
        indicators[0] if indicators else None)
    health = {"status": ("found" if any(item["status"] == "found" for item in indicators)
            else "uncertain" if indicators else "missing"),
        "indicators": indicators,
        "value": primary_indicator["value"] if primary_indicator else None,
        "text": primary_indicator["text"] if primary_indicator else None,
        "source_region_indices": primary_indicator["source_region_indices"]
            if primary_indicator else [],
        "source_bbox": primary_indicator["source_bbox"] if primary_indicator else None}
    instruction_pattern = re.compile(
        r"\b(?:press|move|controls?|use\s+(?:wasd|arrow)|stay\s+on|pick\s+up|avoid|"
        r"hover|right[ -]mouse|rmb|left[ -]mouse|lmb|to\s+move|to\s+start|to\s+begin|"
        r"score|scoring|collect|gather|objective|goal|earn|survive|defeat|destroy|unlock|"
        r"requires?|need|must|before|after|reach|complete|deliver|build|craft|upgrade|"
        r"escape|exit|jump|attack|click|hold|release|drag|shoot)\b", re.I)
    instruction_lines = [line for line in lines if instruction_pattern.search(line["text"])]
    instructions = {"status": "found" if instruction_lines else "missing",
        "text": " ".join(line["text"] for line in instruction_lines),
        "source_region_indices": [index for line in instruction_lines
            for index in line["region_indices"]],
        "source_regions": [line["bbox"] for line in instruction_lines]}
    boxes = _button_boxes_from_visual_evidence(regions, visual_button_boxes, image_size)
    lifecycle_lines = [line for line in lines if not line.get("synthetic_label")]
    lifecycle_text = " ".join(line["text"] for line in lifecycle_lines)
    lifecycle = _classify_lifecycle(lifecycle_text, boxes, image_size)
    lifecycle_result = {"status": "missing" if lifecycle.state == "unknown" else "found",
        "state": lifecycle.state, "text": lifecycle.text,
        "start_key": lifecycle.start_key, "restart_key": lifecycle.restart_key,
        "controls": [{"key": key, "instruction": line["text"]}
            for line in lines for key in re.findall(
                r"\bpress\s+(space(?:bar)?|enter|return|escape|[a-z])\s+to\s+"
                r"(?:start|begin|play|restart|try again)\b", line["text"], re.I)
                for line in lifecycle_lines],
        "recovery_instructions": [line["text"] for line in lifecycle_lines if re.search(
            r"\b(?:press|start|begin|play|restart|again|continue|game over|died|victory|complete)\b",
            line["text"], re.I)],
        "button_coordinates_normalized": list(lifecycle.button)
            if lifecycle.button is not None else None,
        "button_candidates_normalized": [list(position) for position in (
            *((lifecycle.button,) if lifecycle.button is not None else ()),
            *lifecycle.alternative_buttons)],
        "button_regions_normalized": [
            {"label": label, "bbox": list(box)}
            for label, box in lifecycle.button_regions_normalized]}
    if lifecycle.state == "unknown" and lifecycle_text.strip():
        lifecycle_result["status"] = "uncertain"
    return {"GetTextRegions": {"status": "found" if regions else "missing",
            "count": len(regions)},
        "StartRestart": lifecycle_result,
        "GetScore": score,
        "GetHealth": health,
        "ReadInstructions": instructions}


def _recognize_screenshot(detector, recognizer, image_bytes, *,
        objective_indicators=(), visual_button_boxes=()):
    """Run and report one original PP-OCR pass for a screenshot."""
    size, regions, detection_ms, recognition_ms, detected_count = _regions_and_text(
        detector, recognizer, image_bytes, objective_indicators=objective_indicators)
    extraction_started = time.perf_counter()
    capabilities = extract_capabilities(regions, size,
        visual_button_boxes=visual_button_boxes)
    extraction_ms = (time.perf_counter() - extraction_started) * 1000
    detected_regions = [region for region in regions if not region.get("targeted")]
    pass_record = {"pass_id": "original", "image_variant": "original",
        "retry_reason": None,
        "detected_region_count": int(detected_count),
        "analyzed_detected_region_count": len(detected_regions),
        "unprocessed_detected_region_count": max(
            0, int(detected_count) - len(detected_regions)),
        "targeted_roi_count": sum(bool(region.get("targeted")) for region in regions),
        "recognized_region_count": sum(bool(str(region.get("text") or "").strip())
            for region in detected_regions),
        "empty_text_region_count": sum(not str(region.get("text") or "").strip()
            for region in detected_regions),
        "regions": regions,
        "lifecycle_state": capabilities.get("StartRestart", {}).get("state"),
        "lifecycle_text": capabilities.get("StartRestart", {}).get("text", ""),
        "timing_ms": {"detection": round(detection_ms, 3),
            "recognition": round(recognition_ms, 3),
            "extraction": round(extraction_ms, 3)},
        "disposition": "final_result"}
    return size, regions, capabilities, (detection_ms, recognition_ms,
        extraction_ms), [pass_record]

def _inference_device(paddle_module):
    """Use the installed Paddle CUDA backend when it exposes a device."""
    requested = os.environ.get("GCA_PPOCR_DEVICE", "auto").strip().lower()
    if requested == "cpu":
        return "cpu"
    if requested not in {"auto", "gpu", "gpu:0"}:
        raise ValueError(f"unsupported GCA_PPOCR_DEVICE value: {requested!r}")
    try:
        if (paddle_module.is_compiled_with_cuda() and
                int(paddle_module.device.cuda.device_count()) > 0):
            return "gpu:0"
    except Exception:
        pass
    if requested in {"gpu", "gpu:0"}:
        raise RuntimeError("GCA_PPOCR_DEVICE requests GPU but Paddle CUDA is unavailable")
    return "cpu"


def main():
    root = Path(__file__).resolve().parents[2]
    try:
        import paddle
        from paddleocr import TextDetection, TextRecognition
        device = _inference_device(paddle)
        with redirect_stdout(sys.stderr):
            detector = _create_detector(TextDetection, root, device)
            recognizer = _create_recognizer(TextRecognition, root, device)
        print(json.dumps({"ready": True, "inference_device": device}), flush=True)
    except Exception as exc:
        print(json.dumps({"ready": False, "error": f"{type(exc).__name__}: {exc}"}), flush=True)
        return 1
    for line in sys.stdin:
        try:
            request = json.loads(line)
            image_bytes = base64.b64decode(request["image_b64"])
            total_started = time.perf_counter()
            inference_started_at_utc = utc_now()
            with redirect_stdout(sys.stderr):
                from agents._gcav4.start_restart import _visual_button_rectangles
                visual_button_boxes = _visual_button_rectangles(image_bytes)
                size, regions, capabilities, (detection_ms, recognition_ms,
                    extraction_ms), ocr_passes = (
                    _recognize_screenshot(detector, recognizer,
                        image_bytes,
                        objective_indicators=request.get("objective_indicators", ()),
                        visual_button_boxes=visual_button_boxes))
            result = {"status": "complete", "inference_started_at_utc": inference_started_at_utc,
                "inference_completed_at_utc": utc_now(), "image_width": size[0],
                "inference_device": device,
                "image_height": size[1], "regions": regions, "ocr_passes": ocr_passes,
                "capabilities": capabilities,
                "latency_ms": {"detection": round(detection_ms, 3),
                    "recognition": round(recognition_ms, 3),
                    "extraction": round(extraction_ms, 3),
                    "total": round((time.perf_counter() - total_started) * 1000, 3)}}
        except Exception as exc:
            result = {"error": f"{type(exc).__name__}: {exc}"}
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
