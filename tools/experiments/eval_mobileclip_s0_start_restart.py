#!/usr/bin/env python3
"""Standalone CPU zero-shot evaluation of MobileCLIP-S0 on retained screenshots."""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
import time
from pathlib import Path

import torch
from PIL import Image

LIFECYCLE_PROMPTS = {
    "recovery_required": "A video game title, start, or restart screen waiting for the player to begin or resume.",
    "active_gameplay": "A screenshot of a video game while active gameplay is in progress.",
    "unknown": "A video game screenshot where it is unclear whether gameplay is active or waiting to start.",
}
CONTROL_PROMPTS = {
    "Space": "A video game screen instructing the player to press the Space key to start or continue.",
    "R": "A video game screen instructing the player to press the R key to start or continue.",
    "Enter": "A video game screen instructing the player to press the Enter key to start or continue.",
    "any key": "A video game screen instructing the player to press any key to start or continue.",
    "mouse click": "A video game screen instructing the player to click the mouse to start or continue.",
    "unknown": "A video game screenshot with no identifiable instruction for a key or mouse click to start or continue.",
}


def expected(path: Path) -> tuple[str, str, str]:
    name = path.name
    if "asteroid_capitalist" in name:
        frame = int(path.stem.rsplit("_", 1)[1])
        recovery = frame in {4, 28, 52, 76}
        control = "mouse click" if recovery else "unknown"
        source = "Screenshot title/PLAY button; trace start opportunity at frame 4 and confirmed left-button dispatch at 1.4s."
    elif "blarglike" in name:
        frame = int(path.stem.rsplit("_", 1)[1])
        recovery = frame in {4, 36, 76}
        control = "any key" if recovery else "unknown"
        source = "Screenshot text 'Press Any Key to Begin'; trace start opportunity at frame 4, R input at frame 36, active result at frame 144."
    elif "off_line" in name:
        frame = int(path.stem.rsplit("_", 1)[1])
        recovery = frame in {4, 16, 28} or frame >= 196
        control = "Space" if recovery else "unknown"
        source = "Screenshot text 'press space to start' on the initial and post-game screens vs numeric live-play scene; trace frame ID and episode timing."
    else:
        raise ValueError(f"Unrecognized game screenshot: {path}")
    return ("recovery_required" if recovery else "active_gameplay", control, source)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--screenshots", type=Path, required=True)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mobileclip-source", type=Path, required=True)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()

    sys.path.insert(0, str(args.mobileclip_source))
    import mobileclip

    torch.set_num_threads(args.threads)
    torch.set_num_interop_threads(1)
    torch.backends.mkldnn.enabled = True
    model, _, preprocess = mobileclip.create_model_and_transforms(
        "mobileclip_s0", pretrained=str(args.weights)
    )
    model.eval().to("cpu")
    tokenizer = mobileclip.get_tokenizer("mobileclip_s0")

    # Text embeddings are computed exactly once per task and reused for every image.
    with torch.inference_mode():
        life_names = list(LIFECYCLE_PROMPTS)
        life_text = model.encode_text(tokenizer([LIFECYCLE_PROMPTS[x] for x in life_names]))
        life_text = torch.nn.functional.normalize(life_text.float(), dim=-1)
        control_names = list(CONTROL_PROMPTS)
        control_text = model.encode_text(tokenizer([CONTROL_PROMPTS[x] for x in control_names]))
        control_text = torch.nn.functional.normalize(control_text.float(), dim=-1)

    paths = sorted(args.screenshots.rglob("*.png"), key=lambda p: (p.parent.name, p.name))
    if not paths:
        raise RuntimeError(f"No PNG screenshots under {args.screenshots}")

    rows: list[dict[str, object]] = []
    all_latencies: list[float] = []
    args.output.mkdir(parents=True, exist_ok=True)
    with torch.inference_mode():
        # Warm up the image path, excluded from recorded per-image latency.
        warm = preprocess(Image.open(paths[0]).convert("RGB")).unsqueeze(0)
        for _ in range(3):
            model.encode_image(warm)
        for path in paths:
            gold_life, gold_control, label_source = expected(path)
            image = preprocess(Image.open(path).convert("RGB")).unsqueeze(0)
            start = time.perf_counter()
            image_embedding = model.encode_image(image)
            image_embedding = torch.nn.functional.normalize(image_embedding.float(), dim=-1)
            life_scores = (image_embedding @ life_text.T)[0]
            control_scores = (image_embedding @ control_text.T)[0]
            latency_ms = (time.perf_counter() - start) * 1000.0
            all_latencies.append(latency_ms)
            life_prediction = life_names[int(life_scores.argmax())]
            control_prediction = control_names[int(control_scores.argmax())]
            row: dict[str, object] = {
                "game": path.parent.name.split("_r01_")[-1].removesuffix("_game_episode"),
                "screenshot": str(path),
                "frame_id": int(path.stem.rsplit("_", 1)[1]),
                "expected_lifecycle": gold_life,
                "predicted_lifecycle": life_prediction,
                "expected_control": gold_control,
                "predicted_control": control_prediction,
                "inference_latency_ms": latency_ms,
                "label_evidence": label_source,
            }
            row.update({f"lifecycle_cosine_{k}": float(life_scores[i]) for i, k in enumerate(life_names)})
            row.update({f"control_cosine_{k}": float(control_scores[i]) for i, k in enumerate(control_names)})
            rows.append(row)

    csv_path = args.output / "per_screenshot.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    def metric(subset: list[dict[str, object]]) -> dict[str, object]:
        n = len(subset)
        recovery = [r for r in subset if r["expected_lifecycle"] == "recovery_required"]
        active = [r for r in subset if r["expected_lifecycle"] == "active_gameplay"]
        recovery_pred = [r for r in subset if r["predicted_lifecycle"] == "recovery_required"]
        tp = sum(r["expected_lifecycle"] == r["predicted_lifecycle"] == "recovery_required" for r in subset)
        latency = [float(r["inference_latency_ms"]) for r in subset]
        latency_sorted = sorted(latency)
        p95_position = 0.95 * (n - 1)
        p95_floor = int(p95_position)
        p95_fraction = p95_position - p95_floor
        p95 = latency_sorted[p95_floor]
        if p95_floor + 1 < n:
            p95 += p95_fraction * (latency_sorted[p95_floor + 1] - p95)
        return {
            "screenshots": n,
            "lifecycle_accuracy": sum(r["expected_lifecycle"] == r["predicted_lifecycle"] for r in subset) / n,
            "recovery_precision": tp / len(recovery_pred) if recovery_pred else 0.0,
            "recovery_recall": tp / len(recovery) if recovery else None,
            "false_recovery_detections_during_active": sum(r["predicted_lifecycle"] == "recovery_required" for r in active),
            "active_screenshots": len(active),
            "recovery_screenshots": len(recovery),
            "recovery_control_accuracy": sum(r["expected_control"] == r["predicted_control"] for r in subset) / n,
            "mean_inference_latency_ms": statistics.fmean(latency),
            "p95_inference_latency_ms": p95,
        }

    metrics = {game: metric([r for r in rows if r["game"] == game]) for game in sorted({str(r["game"]) for r in rows})}
    metrics["overall"] = metric(rows)
    summary = {
        "model": "Apple MobileCLIP-S0",
        "weights": str(args.weights),
        "device": "cpu",
        "torch_version": torch.__version__,
        "threads": args.threads,
        "screenshots": len(rows),
        "prompt_embeddings_precomputed_once_per_task": True,
        "lifecycle_prompts": LIFECYCLE_PROMPTS,
        "control_prompts": CONTROL_PROMPTS,
        "metrics": metrics,
    }
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary["metrics"], indent=2))


if __name__ == "__main__":
    main()
