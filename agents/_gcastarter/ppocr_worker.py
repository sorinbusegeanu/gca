"""Line-protocol PP-OCRv5 worker, launched with the experiment Paddle venv."""
from __future__ import annotations

from contextlib import redirect_stdout
import base64
from datetime import datetime, timezone
import json
from difflib import SequenceMatcher
from pathlib import Path
import re
import sys
import time


def utc_now():
    return datetime.now(timezone.utc).isoformat()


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
        pad_x, pad_y = max(2, int((x1-x0) * .04)), max(2, int((y1-y0) * .08))
        crop_x0, crop_y0 = max(0, x0-pad_x), max(0, y0-pad_y)
        crop_x1, crop_y1 = min(image.width, x1+pad_x), min(image.height, y1+pad_y)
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
            "normalized_bbox": [nx0, ny0, nx1, ny1], "enlargement": round(scale, 3)})
    return image.size, regions, detection_ms, recognition_ms


def _joined_lines(regions):
    lines = []
    for index, region in enumerate(regions):
        x0, y0, x1, y1 = region["bbox"]
        center_y = (y0 + y1) / 2
        line = next((item for item in lines if abs(item[0] - center_y) <=
            max(10, (y1-y0) * .65)), None)
        if line is None:
            line = [center_y, []]
            lines.append(line)
        line[1].append((x0, index, region["text"]))
    return [{"text": " ".join(text for _, _, text in sorted(items)),
        "region_indices": [index for _, index, _ in sorted(items)],
        "bbox": [min(regions[index]["bbox"][0] for _, index, _ in items),
            min(regions[index]["bbox"][1] for _, index, _ in items),
            max(regions[index]["bbox"][2] for _, index, _ in items),
            max(regions[index]["bbox"][3] for _, index, _ in items)]}
        for _center, items in sorted(lines, key=lambda item: item[0])]


def _field_capability(lines, pattern, *, numeric_group=1):
    for line in lines:
        match = re.search(pattern, line["text"], re.I)
        if match:
            value = match.group(numeric_group) if match.lastindex else line["text"]
            return {"status": "found", "value": value, "text": line["text"],
                "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"]}
    return {"status": "missing", "value": None, "text": None,
        "source_region_indices": [], "source_bbox": None}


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


def extract_capabilities(regions, image_size, *, visual_button_boxes=()):
    from agents._gcastarter.start_restart import _classify_lifecycle
    lines = _joined_lines([region for region in regions if not region.get("targeted")])
    targeted_numeric_scores = []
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
        label = "Score" if region.get("indicator_kind") == "score" else name
        label_present = re.search(rf"\b{re.escape(label)}\b", recognized, re.I)
        if label_present or re.search(r"[$£€]\s*[0-9]|\b[0-9]+(?:\.[0-9]+)?\s*(?:pts?\.?|points?)\b",
                recognized, re.I):
            target_text = recognized
        elif region.get("indicator_kind") == "score":
            numeric = re.search(r"[0-9]+(?:\.[0-9]+)?", recognized)
            if numeric is None:
                continue
            target_text = f"Score: {numeric.group(0)}"
            targeted_numeric_scores.append((numeric.group(0), index, list(region["bbox"])))
        else:
            target_text = f"{name}: {recognized}"
        lines.append({"text": target_text, "region_indices": [index],
            "bbox": list(region["bbox"])})
    targeted_score_ambiguous = len({value for value, _index, _box in
        targeted_numeric_scores}) > 1
    if targeted_score_ambiguous:
        ambiguous_indices = {index for _value, index, _box in targeted_numeric_scores}
        lines = [line for line in lines if not ambiguous_indices.intersection(
            line["region_indices"])]
    text = " ".join(line["text"] for line in lines)
    score = None
    high_score = None
    score_label_pattern = re.compile(
        r"\b(high\s*score|score)\s*[:#]?\s*([0-9]+(?:\.[0-9]+)?)\b", re.I)
    for line in lines:
        for match in score_label_pattern.finditer(line["text"]):
            candidate = {"status": "found", "value": match.group(2),
                "text": line["text"], "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"]}
            if "high" in match.group(1).casefold():
                high_score = candidate
            else:
                score = candidate
    for pattern in (r"[$£€]\s*([0-9]+(?:\.[0-9]+)?)\b",
            r"\b([0-9]+(?:\.[0-9]+)?)\s*(?:pts?\.?|points?)\b"):
        if score is not None:
            break
        candidate = _field_capability(lines, pattern)
        if candidate["status"] == "found":
            score = candidate
            break
    if score is None and targeted_score_ambiguous:
        score = {"status": "uncertain", "value": None,
            "text": "multiple configured score regions contain different unlabeled values",
            "source_region_indices": [index for _value, index, _box in targeted_numeric_scores],
            "source_bbox": [box for _value, _index, box in targeted_numeric_scores]}
    score = score or {"status": "missing", "value": None, "text": None,
        "source_region_indices": [], "source_bbox": None}
    score["high_score"] = high_score["value"] if high_score else None
    score["high_score_text"] = high_score["text"] if high_score else None
    score["high_score_source_region_indices"] = (high_score["source_region_indices"]
        if high_score else [])
    score["high_score_source_bbox"] = high_score["source_bbox"] if high_score else None
    targeted_resource_names = [str(region.get("indicator_name") or "").strip()
        for region in regions if region.get("targeted") and
        region.get("indicator_kind") == "resource" and region.get("indicator_name")]
    resource_labels = (r"battery|nutrients?|energy|health|lives?|iron|stone|wood|gold|coins?|"
        r"fuel|food|water|ore|crystals?|ammo|ammunition|mana")
    if targeted_resource_names:
        resource_labels += "|" + "|".join(re.escape(name) for name in targeted_resource_names)
    health_pattern = re.compile(
        rf"\b({resource_labels})\b"
        r"(?:\s*[:：]?\s*([0-9]+(?:\.[0-9]+)?)(?:\s*/\s*([0-9]+(?:\.[0-9]+)?))?\b)?", re.I)
    indicators = []
    for line in lines:
        for match in health_pattern.finditer(line["text"]):
            indicators.append({"kind": match.group(1), "value": match.group(2),
                "max_value": match.group(3),
                "text": line["text"], "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"]})
    deduplicated_indicators = {}
    targeted_indices = {index for index, region in enumerate(regions)
        if region.get("targeted")}
    for indicator in indicators:
        key = indicator["kind"].casefold()
        previous = deduplicated_indicators.get(key)
        targeted = bool(set(indicator["source_region_indices"]) & targeted_indices)
        previous_targeted = bool(previous and
            set(previous["source_region_indices"]) & targeted_indices)
        if previous is None or targeted or not previous_targeted:
            deduplicated_indicators[key] = indicator
    indicators = list(deduplicated_indicators.values())
    health = {"status": "found" if indicators else "missing",
        "indicators": indicators,
        "value": indicators[0]["value"] if indicators else None,
        "text": indicators[0]["text"] if indicators else None,
        "source_region_indices": indicators[0]["source_region_indices"] if indicators else [],
        "source_bbox": indicators[0]["source_bbox"] if indicators else None}
    instruction_pattern = re.compile(
        r"\b(?:press|move|controls?|use\s+(?:wasd|arrow)|stay\s+on|pick\s+up|avoid|"
        r"hover|right.mouse|rmb|left.mouse|lmb|to\s+move|to\s+start|to\s+begin)\b", re.I)
    instruction_lines = [line for line in lines if instruction_pattern.search(line["text"])]
    instructions = {"status": "found" if instruction_lines else "missing",
        "text": " ".join(line["text"] for line in instruction_lines),
        "source_region_indices": [index for line in instruction_lines
            for index in line["region_indices"]],
        "source_regions": [line["bbox"] for line in instruction_lines]}
    boxes = _button_boxes_from_visual_evidence(regions, visual_button_boxes, image_size)
    lifecycle = _classify_lifecycle(text, boxes, image_size)
    lifecycle_result = {"status": "missing" if lifecycle.state == "unknown" else "found",
        "state": lifecycle.state, "text": lifecycle.text,
        "start_key": lifecycle.start_key, "restart_key": lifecycle.restart_key,
        "controls": [{"key": key, "instruction": line["text"]}
            for line in lines for key in re.findall(
                r"\bpress\s+(space(?:bar)?|enter|return|escape|[a-z])\s+to\s+"
                r"(?:start|begin|play|restart|try again)\b", line["text"], re.I)],
        "recovery_instructions": [line["text"] for line in lines if re.search(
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
    if lifecycle.state == "unknown" and text.strip():
        lifecycle_result["status"] = "uncertain"
    return {"GetTextRegions": {"status": "found" if regions else "missing",
            "count": len(regions)},
        "StartRestart": lifecycle_result,
        "GetScore": score,
        "GetHealth": health,
        "ReadInstructions": instructions}


def _regions_need_lifecycle_retry(regions, capabilities):
    """Flag OCR output that found a text-like punctuation fragment but no cue."""
    lifecycle = capabilities.get("StartRestart", {})
    if lifecycle.get("state") in {"start", "restart"}:
        return False
    return any(not region.get("targeted") and
        re.fullmatch(r"[\W_]+", str(region.get("text") or "").strip(), re.UNICODE)
        for region in regions)


def _contrast_enhanced_image(image_bytes):
    """Return a same-size contrast-normalized screenshot for difficult text."""
    from io import BytesIO
    from PIL import Image, ImageOps

    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    enhanced = ImageOps.autocontrast(ImageOps.grayscale(image)).convert("RGB")
    output = BytesIO()
    enhanced.save(output, format="PNG")
    return output.getvalue()


def _recognize_with_lifecycle_fallback(detector, recognizer, image_bytes, *,
        objective_indicators=(), visual_button_boxes=()):
    """Retry lifecycle OCR with contrast normalization only for inconclusive text fragments."""
    size, regions, detection_ms, recognition_ms = _regions_and_text(
        detector, recognizer, image_bytes, objective_indicators=objective_indicators)
    extraction_started = time.perf_counter()
    capabilities = extract_capabilities(regions, size,
        visual_button_boxes=visual_button_boxes)
    extraction_ms = (time.perf_counter() - extraction_started) * 1000
    if not _regions_need_lifecycle_retry(regions, capabilities):
        return size, regions, capabilities, (
            detection_ms, recognition_ms, extraction_ms)

    enhanced_size, enhanced_regions, retry_detection_ms, retry_recognition_ms = (
        _regions_and_text(detector, recognizer,
            _contrast_enhanced_image(image_bytes),
            objective_indicators=objective_indicators))
    extraction_started = time.perf_counter()
    retry_capabilities = extract_capabilities(enhanced_regions, enhanced_size,
        visual_button_boxes=visual_button_boxes)
    extraction_ms += (time.perf_counter() - extraction_started) * 1000
    if retry_capabilities.get("StartRestart", {}).get("state") not in {
            "start", "restart"}:
        return size, regions, capabilities, (
            detection_ms, recognition_ms, extraction_ms)

    merged = []
    seen = set()
    for region in (*regions, *enhanced_regions):
        key = (str(region.get("text") or "").strip().casefold(),
            tuple(region.get("bbox", ())), bool(region.get("targeted")))
        if key not in seen:
            seen.add(key)
            merged.append(region)
    extraction_started = time.perf_counter()
    capabilities = extract_capabilities(merged, size,
        visual_button_boxes=visual_button_boxes)
    extraction_ms += (time.perf_counter() - extraction_started) * 1000
    return size, merged, capabilities, (
        detection_ms + retry_detection_ms,
        recognition_ms + retry_recognition_ms, extraction_ms)


def _inference_device(paddle_module):
    """Use the installed Paddle CUDA backend when it exposes a device."""
    try:
        if (paddle_module.is_compiled_with_cuda() and
                int(paddle_module.device.cuda.device_count()) > 0):
            return "gpu:0"
    except Exception:
        pass
    return "cpu"


def main():
    root = Path(__file__).resolve().parents[2]
    models = root / "data/experiments/ppocrv5_score_recognition/models"
    try:
        import paddle
        from paddleocr import TextDetection, TextRecognition
        device = _inference_device(paddle)
        with redirect_stdout(sys.stderr):
            detector = TextDetection(model_name="PP-OCRv5_mobile_det",
                model_dir=str(models / "PP-OCRv5_mobile_det_infer"), device=device)
            recognizer = TextRecognition(model_name="PP-OCRv5_mobile_rec",
                model_dir=str(models / "PP-OCRv5_mobile_rec_infer"), device=device)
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
                from agents._gcastarter.start_restart import _visual_button_rectangles
                visual_button_boxes = _visual_button_rectangles(image_bytes)
                size, regions, capabilities, (detection_ms, recognition_ms,
                    extraction_ms) = (
                    _recognize_with_lifecycle_fallback(detector, recognizer,
                        image_bytes,
                        objective_indicators=request.get("objective_indicators", ()),
                        visual_button_boxes=visual_button_boxes))
            result = {"status": "complete", "inference_started_at_utc": inference_started_at_utc,
                "inference_completed_at_utc": utc_now(), "image_width": size[0],
                "inference_device": device,
                "image_height": size[1], "regions": regions, "capabilities": capabilities,
                "latency_ms": {"detection": round(detection_ms, 3),
                    "recognition": round(recognition_ms, 3),
                    "extraction": round(extraction_ms, 3),
                    "total": round((time.perf_counter() - total_started) * 1000, 3)}}
        except Exception as exc:
            result = {"error": f"{type(exc).__name__}: {exc}"}
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
