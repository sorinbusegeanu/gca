"""Paired detector benchmark over retained, independently annotated screenshots.

The production PP-OCR worker is not imported or modified by this evaluator.
Run with data/experiments/.ppocrv5-venv/bin/python.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import statistics
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GT_DIR = ROOT / "abti/ppocrv5_score_recognition/text_regions"
OUT_DEFAULT = ROOT / "data/experiments/ppocr_detector_benchmark"
MODELS = (
    "PP-OCRv5_mobile_det", "PP-OCRv5_server_det",
    "PP-OCRv6_tiny_det", "PP-OCRv6_small_det",
)
SCENARIOS = {
    "S01": {"resolution": "detector default (960 px max)", "preprocessing": "original", "scale": 1, "contrast_retry": False},
    "S02": {"resolution": "native", "preprocessing": "original", "scale": 1, "contrast_retry": False},
    "S03": {"resolution": "native", "preprocessing": "contrast normalization", "scale": 1, "contrast_retry": False},
    "S04": {"resolution": "native", "preprocessing": "original + contrast retry, combined regions", "scale": 1, "contrast_retry": True},
    "S05": {"resolution": "2x native", "preprocessing": "original", "scale": 2, "contrast_retry": False},
    "S06": {"resolution": "2x native", "preprocessing": "original + contrast retry, combined regions", "scale": 2, "contrast_retry": True},
}


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def source_path(source: str) -> Path:
    p = ROOT / source
    if not p.is_file():
        raise FileNotFoundError(f"retained screenshot missing: {source}")
    return p


def build_manifest():
    # This is the existing 285-image text/lifecycle audit population. Every
    # model/scenario is run against these exact paths and labels.
    lifecycle = read_jsonl(GT_DIR / "start_restart_ground_truth.jsonl")
    score = {
        x["source"]: x for x in read_jsonl(
            ROOT / "abti/ppocrv5_score_recognition/score_ground_truth.jsonl")
        if "gcastarter_debug" in x["source"]
    }
    presence_rows = list(csv.DictReader((ROOT / "abti/cpu_ocr01_annotations.csv").open()))
    presence = defaultdict(dict)
    for row in presence_rows:
        if row["screenshot"].startswith("data/experiments/v243-20261221_120059-gcastarter/"):
            presence[row["screenshot"]][row["tool"]] = row
    items = []
    for row in lifecycle:
        path = source_path(row["source"])
        items.append({
            "source": row["source"], "game": row["game"],
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "lifecycle": row,
            "score": score.get(row["source"]),
            "presence": presence.get(row["source"], {}),
        })
    items.sort(key=lambda x: (x["game"], x["source"]))
    return items


def contrast_normalize(array):
    import cv2
    import numpy as np
    lab = cv2.cvtColor(array, cv2.COLOR_RGB2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(l)
    return cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2RGB)


def iou(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0, x1-x0) * max(0, y1-y0)
    area_a = max(0, a[2]-a[0]) * max(0, a[3]-a[1])
    area_b = max(0, b[2]-b[0]) * max(0, b[3]-b[1])
    return inter / max(1, area_a + area_b - inter)


def recognition(detector, recognizer, image, source_size, *, scale=1, enhancer=None):
    """Detect and recognize one view; return source-coordinate boxes and text."""
    import numpy as np
    from PIL import Image
    view = image
    if scale != 1:
        view = view.resize((image.width * scale, image.height * scale), Image.Resampling.LANCZOS)
    arr = np.asarray(view.convert("RGB"))
    if enhancer:
        arr = enhancer(arr)
    result = detector.predict(arr)[0]
    polys = result.get("dt_polys")
    if polys is None:
        polys = result.get("rec_polys")
    regions = []
    for poly in polys if polys is not None else ():
        points = [[int(q[0]), int(q[1])] for q in poly]
        x0, y0 = max(0, min(p[0] for p in points)), max(0, min(p[1] for p in points))
        x1, y1 = min(arr.shape[1], max(p[0] for p in points)+1), min(arr.shape[0], max(p[1] for p in points)+1)
        crop = arr[y0:y1, x0:x1]
        if crop.size == 0:
            continue
        rec = recognizer.predict(crop)[0]
        div = scale
        regions.append({
            "bbox": [x0 // div, y0 // div, min(source_size[0], math.ceil(x1/div)), min(source_size[1], math.ceil(y1/div))],
            "text": str(rec.get("rec_text", "")), "confidence": float(rec.get("rec_score", 0.0)),
        })
    return regions


def combined_regions(first, retry):
    out = list(first)
    for candidate in retry:
        if not any(iou(candidate["bbox"], old["bbox"]) >= 0.45 for old in out):
            out.append(candidate)
    return out


def line_text(regions):
    return " ".join(r["text"] for r in sorted(regions, key=lambda r: ((r["bbox"][1]+r["bbox"][3])/2, r["bbox"][0])))


def lifecycle_prediction(text):
    folded = " ".join(text.casefold().split())
    start = bool(re.search(r"press\s+(?:any\s+)?key.{0,35}(?:start|begin|play)|press\s+(?:space|enter|return)\s+to\s+(?:start|begin|play)|\bplay\b", folded))
    restart = bool(re.search(r"game\s+over|try\s+again|play\s+again|restart", folded))
    return "restart" if restart else "start" if start else "active"


def score_result(regions, gt):
    if not gt:
        return None
    roi = gt.get("localized_roi")
    if not roi:
        return {"supported": False}
    candidates = [r for r in regions if iou(r["bbox"], roi) > 0 or (
        max(0, min(r["bbox"][2], roi[2])-max(r["bbox"][0], roi[0])) > 0 and
        max(0, min(r["bbox"][3], roi[3])-max(r["bbox"][1], roi[1])) > 0)]
    union = ([min(r["bbox"][0] for r in candidates), min(r["bbox"][1] for r in candidates),
              max(r["bbox"][2] for r in candidates), max(r["bbox"][3] for r in candidates)] if candidates else [0, 0, 0, 0])
    localized = bool(candidates) and iou(union, roi) >= 0.30
    text = " ".join(r["text"] for r in sorted(candidates, key=lambda r: r["bbox"][0]))
    value = re.search(r"(?i)\b(?:score|high\s*score)\s*[:#]?\s*([0-9]+)\b", text)
    if value is None:
        bare = [r["text"].strip() for r in candidates if re.fullmatch(r"\s*\d+\s*", r["text"])]
        numeric = bare[-1] if bare else None
    else:
        numeric = value.group(1)
    expected = str(gt.get("ground_truth", gt.get("expected", "")))
    return {"supported": True, "localized": localized, "expected": expected,
            "recognized": numeric, "exact": localized and numeric == expected, "roi": roi}


def gpu_peak(paddle):
    try:
        return int(paddle.device.cuda.max_memory_allocated())
    except Exception:
        try:
            return int(paddle.device.cuda.memory_allocated())
        except Exception:
            return None


def percentile(values, p):
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p * len(ordered)) - 1)]


def summarize(rows):
    images = len(rows)
    score_rows = [r["score"] for r in rows if r.get("score") and r["score"].get("supported")]
    # Lifecycle's retained labels have start/active frames, but contain zero
    # restart frames. The complete requested lifecycle metric is therefore N/A.
    times = [r["latency_ms"] for r in rows]
    return {
        "images": images,
        "lifecycle_accuracy": None,
        "lifecycle_label_coverage": {"start_active_labeled": sum(r["lifecycle_expected"] is not None for r in rows), "restart_labeled": 0},
        "indicator_accuracy": sum(bool(x["exact"]) for x in score_rows) / len(score_rows) if score_rows else None,
        "indicator_count": len(score_rows),
        "text_detection_coverage": sum(bool(x["localized"]) for x in score_rows) / len(score_rows) if score_rows else None,
        "text_region_label_scope": "score ROI only; full text-region coverage is not annotated",
        "latency_p50_ms": percentile(times, .5), "latency_p95_ms": percentile(times, .95),
        "peak_gpu_bytes": max((r["gpu_peak_bytes"] or 0 for r in rows), default=0) or None,
    }


def fmt_percent(x):
    return "N/A" if x is None else f"{100*x:.1f}%"


def rank_key(result):
    # Accuracy-first, then latency and memory. Missing metrics sort below
    # measured values so unsupported evidence never wins a rank by omission.
    return (result["lifecycle_accuracy"] if result["lifecycle_accuracy"] is not None else -1,
            result["indicator_accuracy"] if result["indicator_accuracy"] is not None else -1,
            result["text_detection_coverage"] if result["text_detection_coverage"] is not None else -1,
            -(result["latency_p95_ms"] if result["latency_p95_ms"] is not None else float("inf")),
            -(result["peak_gpu_bytes"] if result["peak_gpu_bytes"] is not None else float("inf")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT_DEFAULT)
    parser.add_argument("--models", nargs="+", choices=MODELS, default=list(MODELS))
    parser.add_argument("--scenarios", nargs="+", choices=list(SCENARIOS), default=list(SCENARIOS))
    parser.add_argument("--limit", type=int, default=0, help="debug cap; 0 evaluates the full frozen corpus")
    parser.add_argument("--device", default="gpu:0")
    parser.add_argument("--recompute-existing", action="store_true",
        help="rejoin corrected labels and regenerate metrics from retained per-image outputs")
    args = parser.parse_args()

    import numpy as np
    import paddle
    from PIL import Image
    from paddleocr import TextDetection, TextRecognition

    args.output.mkdir(parents=True, exist_ok=True)
    manifest = build_manifest()
    if args.limit:
        manifest = manifest[:args.limit]
    (args.output / "dataset_manifest.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False)+"\n" for x in manifest))
    run_rows = []
    total = len(args.models) * len(args.scenarios) * len(manifest)
    done = 0
    for model_name in ([] if args.recompute_existing else args.models):
        print(f"Loading {model_name} with PP-OCRv5_mobile_rec", flush=True)
        common = {"enable_mkldnn": False} if args.device == "cpu" else {}
        detector = TextDetection(model_name=model_name, device=args.device, **common)
        recognizer = TextRecognition(model_name="PP-OCRv5_mobile_rec", device=args.device, **common)
        resize = detector.paddlex_predictor.pre_tfs["Resize"]
        original_resize = resize.resize
        raster_sizes = []

        def capture_resize(img, *a, **kw):
            result, shape = original_resize(img, *a, **kw)
            raster_sizes.append([int(result.shape[1]), int(result.shape[0])])
            return result, shape
        resize.resize = capture_resize

        for scenario in args.scenarios:
            cfg = SCENARIOS[scenario]
            raster_sizes.clear()
            detector.paddlex_predictor.pre_tfs["Resize"].limit_side_len = 960 if scenario == "S01" else 4000
            detector.paddlex_predictor.pre_tfs["Resize"].limit_type = "max"
            try:
                paddle.device.cuda.reset_max_memory_allocated()
            except Exception:
                pass
            rows = []
            for item in manifest:
                start = time.perf_counter()
                image = Image.open(source_path(item["source"])).convert("RGB")
                if scenario == "S03":
                    regions = recognition(detector, recognizer, image, image.size, enhancer=contrast_normalize)
                else:
                    regions = recognition(detector, recognizer, image, image.size, scale=cfg["scale"])
                    if cfg["contrast_retry"] and lifecycle_prediction(line_text(regions)) == "active":
                        retry = recognition(detector, recognizer, image, image.size, scale=cfg["scale"], enhancer=contrast_normalize)
                        regions = combined_regions(regions, retry)
                extracted_text = line_text(regions)
                life_pred = lifecycle_prediction(extracted_text)
                score = score_result(regions, item.get("score"))
                elapsed = (time.perf_counter() - start) * 1000
                expected = item["lifecycle"].get("prompt")
                rows.append({"source": item["source"], "game": item["game"],
                    "regions": regions, "text": extracted_text,
                    "lifecycle_expected": ("start" if expected else "active"),
                    "lifecycle_predicted": life_pred,
                    "lifecycle_required_controls": item["lifecycle"].get("required_controls", []),
                    "score": score, "latency_ms": elapsed,
                    "gpu_peak_bytes": gpu_peak(paddle) if args.device.startswith("gpu") else None})
                done += 1
                if done % 100 == 0 or done == total:
                    print(f"{done}/{total}", flush=True)
            summary = summarize(rows)
            summary["actual_detector_input_dimensions"] = {
                f"{width}x{height}": count
                for (width, height), count in sorted(__import__("collections").Counter(
                    tuple(size) for size in raster_sizes).items())
            }
            record = {"detector": model_name, "scenario": scenario, "scenario_config": cfg, "aggregate": summary, "per_game": {}}
            for game in sorted({x["game"] for x in rows}):
                record["per_game"][game] = summarize([x for x in rows if x["game"] == game])
            safe = model_name.replace("-", "_")
            (args.output / f"{safe}_{scenario}.json").write_text(json.dumps({"summary": record, "screenshots": rows}, indent=2, ensure_ascii=False)+"\n")
            run_rows.append(record)
        detector.close(); recognizer.close()

    if args.recompute_existing:
        for model_name in args.models:
            for scenario in args.scenarios:
                safe = model_name.replace("-", "_")
                path = args.output / f"{safe}_{scenario}.json"
                saved = json.loads(path.read_text())
                rows = saved["screenshots"]
                by_source = {item["source"]: item for item in manifest}
                for row in rows:
                    item = by_source[row["source"]]
                    row["score"] = score_result(row["regions"], item.get("score"))
                old = saved["summary"]
                aggregate = summarize(rows)
                aggregate["actual_detector_input_dimensions"] = old["aggregate"].get(
                    "actual_detector_input_dimensions", {})
                record = {**old, "aggregate": aggregate, "per_game": {}}
                for game in sorted({row["game"] for row in rows}):
                    record["per_game"][game] = summarize(
                        [row for row in rows if row["game"] == game])
                saved["summary"] = record
                path.write_text(json.dumps(saved, indent=2, ensure_ascii=False)+"\n")
                run_rows.append(record)

    aggregate = [(r, r["aggregate"]) for r in run_rows]
    ordered = sorted(aggregate, key=lambda pair: rank_key(pair[1]))
    lines = ["# PP-OCR detector benchmark results", "",
        f"Corpus: {len(manifest)} retained screenshots from all four games; same manifest/labels for every cell.",
        "Recognition model: `PP-OCRv5_mobile_rec` for all configurations. GPU: " + args.device + ".", "",
        "Lifecycle accuracy is N/A because retained ground truth has no restart examples. Text coverage uses manually labeled score ROIs only; independent full-page text boxes are unavailable. Indicator accuracy is exact score-value accuracy over screenshots with numeric score labels. These are evidence limits, not zero scores.", "",
        "## Aggregate (worst to best)", "",
        "| Rank | Detector | Scenario | Lifecycle accuracy | Indicator accuracy | Text coverage | P50 / P95 latency | Peak VRAM |",
        "|---:|---|---|---:|---:|---:|---:|---:|"]
    for rank, (record, s) in enumerate(ordered, 1):
        vram = "N/A" if s["peak_gpu_bytes"] is None else f"{s['peak_gpu_bytes']/1024**3:.2f} GiB"
        latency = "N/A" if s["latency_p50_ms"] is None else f"{s['latency_p50_ms']:.1f} / {s['latency_p95_ms']:.1f} ms"
        lines.append(f"| {rank} | {record['detector']} | {record['scenario']} | {fmt_percent(s['lifecycle_accuracy'])} | {fmt_percent(s['indicator_accuracy'])} ({s['indicator_count']}) | {fmt_percent(s['text_detection_coverage'])} ({s['indicator_count']}) | {latency} | {vram} |")
    best_record, best = ordered[-1]
    best_vram = "N/A" if best["peak_gpu_bytes"] is None else f"{best['peak_gpu_bytes']/1024**3:.2f} GiB"
    lines += ["", "## Best supported configuration", "",
        f"**{best_record['detector']} / {best_record['scenario']}** — exact score indicator accuracy {fmt_percent(best['indicator_accuracy'])} on {best['indicator_count']} labeled score screenshots; score-ROI detection coverage {fmt_percent(best['text_detection_coverage'])}; P50/P95 {best['latency_p50_ms']:.1f}/{best['latency_p95_ms']:.1f} ms; peak VRAM {best_vram}.",
        "Complete lifecycle accuracy and full-page text coverage remain unrankable because the retained labels do not include restart cases or independent general text boxes."]
    lines += ["", "## Per-game results", "", "| Detector | Scenario | Game | Lifecycle accuracy | Indicator accuracy | Text coverage | P50 / P95 latency | Peak VRAM |", "|---|---|---|---:|---:|---:|---:|---:|"]
    for record in run_rows:
        for game, s in record["per_game"].items():
            vram = "N/A" if s["peak_gpu_bytes"] is None else f"{s['peak_gpu_bytes']/1024**3:.2f} GiB"
            latency = "N/A" if s["latency_p50_ms"] is None else f"{s['latency_p50_ms']:.1f} / {s['latency_p95_ms']:.1f} ms"
            lines.append(f"| {record['detector']} | {record['scenario']} | {game} | {fmt_percent(s['lifecycle_accuracy'])} | {fmt_percent(s['indicator_accuracy'])} ({s['indicator_count']}) | {fmt_percent(s['text_detection_coverage'])} ({s['indicator_count']}) | {latency} | {vram} |")
    lines += ["", "## Actual detector input dimensions", "", "| Detector | Scenario | Detector raster dimensions (count) |", "|---|---|---|"]
    for record in run_rows:
        dims = record["aggregate"].get("actual_detector_input_dimensions", {})
        rendered = ", ".join(f"{size} ({count})" for size, count in dims.items()) or "N/A"
        lines.append(f"| {record['detector']} | {record['scenario']} | {rendered} |")
    (args.output / "results.md").write_text("\n".join(lines)+"\n")
    (args.output / "run_metadata.json").write_text(json.dumps({"models": args.models, "scenarios": args.scenarios, "images": len(manifest), "paddle": paddle.__version__, "paddleocr": __import__("paddleocr").__version__, "device": paddle.device.get_device(), "detector_rasters_recorded": True, "production_configuration_modified": False}, indent=2)+"\n")
    print(args.output / "results.md")


if __name__ == "__main__":
    main()
