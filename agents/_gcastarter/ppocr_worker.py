"""Line-protocol PP-OCRv5 worker, launched with the experiment Paddle venv."""
from __future__ import annotations

from contextlib import redirect_stdout
import base64
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import time


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def _regions_and_text(detector, recognizer, image_bytes):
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


def extract_capabilities(regions, image_size):
    from agents._gcastarter.start_restart import _classify_lifecycle
    lines = _joined_lines(regions)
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
    score = score or {"status": "missing", "value": None, "text": None,
        "source_region_indices": [], "source_bbox": None}
    score["high_score"] = high_score["value"] if high_score else None
    score["high_score_text"] = high_score["text"] if high_score else None
    score["high_score_source_region_indices"] = (high_score["source_region_indices"]
        if high_score else [])
    score["high_score_source_bbox"] = high_score["source_bbox"] if high_score else None
    health_pattern = re.compile(
        r"\b(battery|nutrients?|energy|health|lives?|iron|stone|wood|gold|coins?|"
        r"fuel|food|water|ore|crystals?|ammo|ammunition|mana)\b"
        r"(?:\s*[:：]?\s*([0-9]+(?:\.[0-9]+)?)(?:\s*/\s*([0-9]+(?:\.[0-9]+)?))?\b)?", re.I)
    indicators = []
    for line in lines:
        for match in health_pattern.finditer(line["text"]):
            indicators.append({"kind": match.group(1), "value": match.group(2),
                "max_value": match.group(3),
                "text": line["text"], "source_region_indices": line["region_indices"],
                "source_bbox": line["bbox"]})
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
    boxes = [(f"BUTTON:{region['text']}", tuple(region["bbox"])) for region in regions]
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
            if lifecycle.button is not None else None}
    if lifecycle.state == "unknown" and text.strip():
        lifecycle_result["status"] = "uncertain"
    return {"GetTextRegions": {"status": "found" if regions else "missing",
            "count": len(regions)},
        "StartRestart": lifecycle_result,
        "GetScore": score,
        "GetHealth": health,
        "ReadInstructions": instructions}


def main():
    root = Path(__file__).resolve().parents[2]
    models = root / "data/experiments/ppocrv5_score_recognition/models"
    try:
        from paddleocr import TextDetection, TextRecognition
        with redirect_stdout(sys.stderr):
            detector = TextDetection(model_name="PP-OCRv5_mobile_det",
                model_dir=str(models / "PP-OCRv5_mobile_det_infer"), device="cpu")
            recognizer = TextRecognition(model_name="PP-OCRv5_mobile_rec",
                model_dir=str(models / "PP-OCRv5_mobile_rec_infer"), device="cpu")
        print(json.dumps({"ready": True}), flush=True)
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
                size, regions, detection_ms, recognition_ms = _regions_and_text(
                    detector, recognizer, image_bytes)
                extraction_started = time.perf_counter()
                capabilities = extract_capabilities(regions, size)
            extraction_ms = (time.perf_counter() - extraction_started) * 1000
            result = {"status": "complete", "inference_started_at_utc": inference_started_at_utc,
                "inference_completed_at_utc": utc_now(), "image_width": size[0],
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
