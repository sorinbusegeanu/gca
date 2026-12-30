"""Isolated CPU/CUDA comparison for the GCA V4 P03/P04 image detector paths.

This tool patches only temporary Detector instances. The production perception
and behaviour pipeline is never changed.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import cv2
import numpy as np

from agents._gcav4.perception import COLOURS, SHAPES, SIZES, Detector
from agents._gcav4.behaviour import BehaviourController


RUN_ROOT = Path("data/experiments/V4.5.41-GCA-Starter/20261230T101502Z")
GAME_KEYS = {
    "Asteroid Capitalist": "asteroid_capitalist",
    "Blarglike": "blarglike",
    "Cavebots": "cavebots",
    "Off Line": "off_line",
}
@dataclass(frozen=True)
class DetectionSummary:
    count: int
    detections: tuple[dict, ...]


@dataclass
class Timing:
    total_ms: float
    upload_ms: float = 0.0
    processing_ms: float = 0.0
    download_ms: float = 0.0
    cpu_remainder_ms: float = 0.0


def percentile_summary(values: Iterable[float]) -> dict[str, float]:
    values = [float(value) for value in values]
    if not values:
        return {"mean_ms": 0.0, "p50_ms": 0.0, "p95_ms": 0.0}
    return {"mean_ms": statistics.fmean(values),
        "p50_ms": float(np.percentile(values, 50)),
        "p95_ms": float(np.percentile(values, 95))}


def summarize(objects) -> DetectionSummary:
    rows = tuple({"id": int(item.id), "point": tuple(float(v) for v in item.point),
        "bbox": None if item.bbox is None else tuple(int(v) for v in item.bbox),
        "confidence": float(item.confidence), "size": float(item.size),
        "displacement": None if item.displacement is None else tuple(
            float(v) for v in item.displacement)} for item in objects)
    return DetectionSummary(len(rows), rows)


def discover_screenshots(run_root: Path = RUN_ROOT) -> dict[str, list[Path]]:
    episodes = run_root / "episodes"
    result = {}
    for game, key in GAME_KEYS.items():
        folders = sorted(path for path in episodes.glob("*/screenshots")
            if key in path.parent.name.casefold())
        if not folders:
            raise FileNotFoundError(f"no retained {game} screenshots under {episodes}")
        paths = sorted((path for path in folders[-1].glob("*.jpg")),
            key=lambda path: (int(path.stem.rsplit("-", 1)[-1]), path.name))
        if not paths:
            raise FileNotFoundError(f"no JPEG screenshots in {folders[-1]}")
        result[game] = paths
    return result


def discover_descriptors(run_root: Path, game: str) -> list[tuple[str, str | None, str | None]]:
    key = GAME_KEYS[game]
    folders = sorted(path for path in (run_root / "gcav4_debug").glob("*")
        if key in path.name.casefold())
    descriptors = []
    for folder in folders:
        for answer_path in sorted(folder.glob("answer_*.json")):
            try:
                answer = json.loads(answer_path.read_text())
                parsed = answer.get("parsed") if isinstance(answer, dict) else None
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(parsed, dict):
                continue
            objects = parsed.get("objects")
            rows = [parsed.get("player"), *(objects if isinstance(objects, list) else ())]
            for row in rows:
                if not isinstance(row, dict):
                    continue
                descriptor = (row.get("colour"), row.get("shape"), row.get("size"))
                if descriptor[0] not in COLOURS:
                    continue
                if (descriptor[1] is not None and descriptor[1] not in SHAPES or
                        descriptor[2] is not None and descriptor[2] not in SIZES):
                    continue
                if descriptor not in descriptors:
                    descriptors.append(descriptor)
    if not descriptors:
        raise ValueError(f"no retained V4 strategic descriptors found for {game}")
    return descriptors


def evenly_spaced(paths: list[Path], count: int) -> list[Path]:
    if count <= 0 or count >= len(paths):
        return paths
    indexes = np.linspace(0, len(paths) - 1, count, dtype=int)
    return [paths[int(index)] for index in indexes]


def _ranges(colour: str):
    """Return the exact HSV ranges used by Detector._connected_colour_components."""
    if colour == "red":
        return [((0, 150, 100), (9, 255, 255)),
            ((171, 150, 100), (179, 255, 255))]
    if colour == "pink":
        return [((152, 55, 80), (179, 149, 255)),
            ((0, 55, 80), (5, 149, 255))]
    if colour in {"orange", "yellow"}:
        low, high, saturation = ((8, 23, 65) if colour == "orange" else (24, 42, 55))
        return [((low, saturation, 45), (high, 255, 255))]
    if colour == "white":
        return [((0, 0, 179), (179, 55, 255)), ((90, 56, 185), (120, 85, 255))]
    if colour == "gray":
        return [((0, 0, 48), (179, 55, 178)), ((90, 56, 185), (120, 85, 255))]
    if colour in {"brown", "green", "cyan", "blue", "purple"}:
        low, high = {"brown": (4, 23), "green": (37, 86), "cyan": (87, 101),
            "blue": (102, 128), "purple": (129, 151)}[colour]
        v_min, v_max = (32, 155) if colour == "brown" else (55, 255)
        return [((low, 75, v_min), (high, 255, v_max))]
    v_min, v_max = (0, 47) if colour == "black" else (48, 178)
    return [((0, 0, v_min), (179, 255, v_max))]


def _cuda_timed(operation):
    start, end = cv2.cuda_Event(), cv2.cuda_Event()
    start.record()
    result = operation()
    end.record()
    end.waitForCompletion()
    return result, float(cv2.cuda_Event.elapsedTime(start, end))


class CudaFrame:
    """One GPU-resident frame with CPU CCL as the required downstream fallback."""
    def __init__(self, frame: np.ndarray, scale: float = 1.0):
        cuda = cv2.cuda
        self.original_shape = frame.shape
        self.upload_ms = 0.0
        self.preprocess_ms = 0.0
        started = time.perf_counter()
        self.bgr = cuda_GpuMat()
        self.bgr.upload(frame)
        self.upload_ms += (time.perf_counter() - started) * 1000
        self.scale = None
        self.frame_shape = None
        self.hsv = None
        self._component_cache = {}
        self.set_scale(scale)
        self.download_ms = 0.0
        self.processing_ms = 0.0

    def set_scale(self, scale: float):
        if self.scale == scale:
            return
        cuda = cv2.cuda
        def prepare():
            if scale == 1:
                self.scaled_bgr = self.bgr
            else:
                height, width = self.original_shape[:2]
                dimensions = (int(width / scale), int(height / scale))
                self.scaled_bgr = cuda.resize(self.bgr, dimensions,
                    interpolation=cv2.INTER_AREA)
            self.frame_shape = self.scaled_bgr.size()[::-1] + (3,)
            self.hsv = cuda.cvtColor(self.scaled_bgr, cv2.COLOR_BGR2HSV)
        _result, device_ms = _cuda_timed(prepare)
        self.preprocess_ms += device_ms
        self.scale = scale
        self._component_cache.clear()

    def components(self, _hsv_host, colour):
        cached = self._component_cache.get(colour)
        if cached is not None:
            return cached
        cuda = cv2.cuda
        height, width = self.frame_shape[:2]
        kernel_size = min(7, max(3, round(min(width, height) / 150) | 1))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,
            (kernel_size, kernel_size))
        morph = cuda.createMorphologyFilter(cv2.MORPH_CLOSE, cv2.CV_8UC1, kernel)
        def process():
            mask = None
            for lower, upper in _ranges(colour):
                selected = cuda.inRange(self.hsv, lower, upper)
                mask = selected if mask is None else cuda.bitwise_or(mask, selected)
            return morph.apply(mask)
        mask, device_ms = _cuda_timed(process)
        self.processing_ms += device_ms
        started = time.perf_counter()
        host_mask = mask.download()
        self.download_ms += (time.perf_counter() - started) * 1000
        count_labels, labels, stats, centers = cv2.connectedComponentsWithStats(host_mask)
        components = (kernel_size, count_labels, labels, stats, centers, host_mask, {})
        self._component_cache[colour] = components
        return components

    def reset_timings(self):
        self.upload_ms = self.preprocess_ms = self.download_ms = self.processing_ms = 0.0


def cuda_GpuMat():
    return cv2.cuda_GpuMat()


def cuda_status() -> dict:
    cuda = getattr(cv2, "cuda", None)
    count = (cuda.getCudaEnabledDeviceCount() if cuda is not None and
        hasattr(cuda, "getCudaEnabledDeviceCount") else 0)
    required = ["cvtColor", "resize", "inRange", "bitwise_or",
        "createMorphologyFilter"]
    missing = [name for name in required if cuda is None or not hasattr(cuda, name)]
    if not hasattr(cv2, "cuda_GpuMat"):
        missing.append("cuda_GpuMat")
    return {"opencv_version": cv2.__version__, "cuda_devices": count,
        "required_operations": required, "missing_operations": missing}


def cpu_detect(detector: Detector, frame: np.ndarray, descriptors, timestamp: float,
        *, include_appearance_signature=True, component_cache=None):
    return _cpu_detect_scaled(detector, frame, descriptors, timestamp,
        include_appearance_signature=include_appearance_signature,
        component_cache=component_cache, scale=1.0)


def _cpu_detect_scaled(detector: Detector, frame: np.ndarray, descriptors,
        timestamp: float, *, include_appearance_signature=True,
        component_cache=None, scale=1.0):
    started = time.perf_counter()
    if scale != 1:
        height, width = frame.shape[:2]
        frame = cv2.resize(frame, (int(width / scale), int(height / scale)),
            interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    component_cache = {} if component_cache is None else component_cache
    template_mask_cache, template_gray_cache, appearance_cache = {}, {}, {}
    output = []
    for descriptor in descriptors:
        output.append(detector.detect(frame, descriptor, hsv=hsv, now=timestamp,
            component_cache=component_cache, template_mask_cache=template_mask_cache,
            template_gray_cache=template_gray_cache, appearance_cache=appearance_cache,
            include_appearance_signature=include_appearance_signature))
    return output, (time.perf_counter() - started) * 1000


def gpu_detect(detector: Detector, frame: np.ndarray, descriptors, timestamp: float,
        *, include_appearance_signature=True, cuda_frame=None, scale=1.0):
    cuda_frame = CudaFrame(frame, scale) if cuda_frame is None else cuda_frame
    cuda_frame.set_scale(scale)
    # Detector only inspects the supplied image shape and passes it to this bound
    # hook for colour components. The CPU appearance/template/tracking code stays
    # the reference implementation.
    detector._connected_colour_components = cuda_frame.components
    component_cache, template_mask_cache, template_gray_cache, appearance_cache = {}, {}, {}, {}
    detector_frame = (frame if scale == 1 else np.empty(cuda_frame.frame_shape,
        dtype=np.uint8))
    started = time.perf_counter()
    output = []
    for descriptor in descriptors:
        output.append(detector.detect(detector_frame, descriptor, hsv=detector_frame,
            now=timestamp,
            component_cache=component_cache, template_mask_cache=template_mask_cache,
            template_gray_cache=template_gray_cache, appearance_cache=appearance_cache,
            include_appearance_signature=include_appearance_signature))
    elapsed = (time.perf_counter() - started) * 1000
    timing = Timing(total_ms=elapsed + cuda_frame.upload_ms + cuda_frame.preprocess_ms,
        upload_ms=cuda_frame.upload_ms,
        processing_ms=cuda_frame.preprocess_ms + cuda_frame.processing_ms,
        download_ms=cuda_frame.download_ms,
        cpu_remainder_ms=max(0.0, elapsed - cuda_frame.processing_ms))
    return output, timing


def _motion_step(controller: BehaviourController, frame: np.ndarray, timestamp: float,
        backend: str, cuda_frame: CudaFrame | None = None):
    controller.now = timestamp
    detector = controller.motion_detector
    original_detect = detector.detect
    detections = []
    def capture(*args, **kwargs):
        objects = original_detect(*args, **kwargs)
        detections.append(objects)
        return objects
    detector.detect = capture
    cuda_frame = None
    started = time.perf_counter()
    if backend == "gpu":
        scale = max(1.0, max(frame.shape[:2]) / 640.0)
        cuda_frame = CudaFrame(frame, scale) if cuda_frame is None else cuda_frame
        cuda_frame.set_scale(scale)
        small = np.empty(cuda_frame.frame_shape, dtype=np.uint8)
        cache = {}
        detector._connected_colour_components = cuda_frame.components
        controller._motion_preprocess_context = {"frame": small, "hsv": small,
            "component_cache": cache, "template_mask_cache": {},
            "template_gray_cache": {}, "appearance_cache": {}}
        controller._motion_player(small, ())
    else:
        controller._motion_preprocess_context = None
        controller._motion_player(frame, ())
    elapsed = (time.perf_counter() - started) * 1000
    detector.detect = original_detect
    if cuda_frame is None:
        return detections, Timing(elapsed)
    return detections, Timing(total_ms=elapsed,
        upload_ms=cuda_frame.upload_ms,
        processing_ms=cuda_frame.preprocess_ms + cuda_frame.processing_ms,
        download_ms=cuda_frame.download_ms,
        cpu_remainder_ms=max(0.0, elapsed - cuda_frame.processing_ms))


def compare_outputs(cpu_rows, gpu_rows, point_tolerance=1e-4,
        confidence_tolerance=1e-5) -> dict:
    mismatches = []
    max_point_delta = max_confidence_delta = max_size_delta = 0.0
    if len(cpu_rows) != len(gpu_rows):
        mismatches.append({"kind": "descriptor_count", "cpu": len(cpu_rows),
            "gpu": len(gpu_rows)})
    for descriptor_index, (cpu_objects, gpu_objects) in enumerate(zip(cpu_rows, gpu_rows)):
        cpu, gpu = summarize(cpu_objects), summarize(gpu_objects)
        if cpu.count != gpu.count:
            mismatches.append({"kind": "candidate_count", "descriptor_index": descriptor_index,
                "cpu": cpu.count, "gpu": gpu.count})
        if len(cpu.detections) != len(gpu.detections):
            continue
        for index, (left, right) in enumerate(zip(cpu.detections, gpu.detections)):
            point_delta = max(abs(a - b) for a, b in zip(left["point"], right["point"]))
            confidence_delta = abs(left["confidence"] - right["confidence"])
            size_delta = abs(left["size"] - right["size"])
            max_point_delta = max(max_point_delta, point_delta)
            max_confidence_delta = max(max_confidence_delta, confidence_delta)
            max_size_delta = max(max_size_delta, size_delta)
            for field in ("id", "bbox"):
                if left[field] != right[field]:
                    mismatches.append({"kind": field, "descriptor_index": descriptor_index,
                        "candidate_index": index, "cpu": left[field], "gpu": right[field]})
                    break
            if point_delta > point_tolerance:
                mismatches.append({"kind": "point", "descriptor_index": descriptor_index,
                    "candidate_index": index, "max_delta": point_delta})
            if confidence_delta > confidence_tolerance:
                mismatches.append({"kind": "confidence", "descriptor_index": descriptor_index,
                    "candidate_index": index, "delta": confidence_delta})
            if size_delta > point_tolerance:
                mismatches.append({"kind": "size", "descriptor_index": descriptor_index,
                    "candidate_index": index, "delta": size_delta})
            if left["displacement"] != right["displacement"]:
                mismatches.append({"kind": "displacement", "descriptor_index": descriptor_index,
                    "candidate_index": index})
    return {"mismatch_count": len(mismatches), "mismatches": mismatches,
        "cpu_candidate_counts": [len(row) for row in cpu_rows],
        "gpu_candidate_counts": [len(row) for row in gpu_rows],
        "max_point_delta_px": max_point_delta,
        "max_confidence_delta": max_confidence_delta,
        "max_size_delta_px": max_size_delta}


def _timed_repetitions(paths, descriptors, warmup, repetitions, backend,
        *, include_appearance_signature=True, scale=1.0, p04=False):
    values, upload, process, download, cpu_remainder, no_transfer = [], [], [], [], [], []
    for repeat in range(warmup + repetitions):
        for index, path in enumerate(paths):
            frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
            if p04:
                controller = BehaviourController()
                _objects, timing = _motion_step(controller, frame,
                    float(index) / 30, backend)
            else:
                detector = Detector()
                if backend == "cpu":
                    _objects, elapsed = _cpu_detect_scaled(detector, frame, descriptors,
                        float(index) / 30,
                        include_appearance_signature=include_appearance_signature,
                        scale=scale)
                    timing = Timing(elapsed)
                else:
                    _objects, timing = gpu_detect(detector, frame, descriptors,
                        float(index) / 30,
                        include_appearance_signature=include_appearance_signature,
                        scale=scale)
            if repeat >= warmup:
                values.append(timing.total_ms)
                upload.append(timing.upload_ms)
                process.append(timing.processing_ms)
                download.append(timing.download_ms)
                cpu_remainder.append(timing.cpu_remainder_ms)
                no_transfer.append(max(0.0, timing.total_ms - timing.upload_ms -
                    timing.download_ms))
    return {"total": percentile_summary(values), "total_samples_ms": values,
        "upload": percentile_summary(upload),
        "upload_samples_ms": upload,
        "processing": percentile_summary(process), "download": percentile_summary(download),
        "processing_samples_ms": process, "download_samples_ms": download,
        "cpu_remainder": percentile_summary(cpu_remainder),
        "cpu_remainder_samples_ms": cpu_remainder,
        "no_transfer": percentile_summary(no_transfer),
        "no_transfer_samples_ms": no_transfer, "samples": len(values)}


def _cpu_combined(frame, p03_descriptors, p04_descriptors, timestamp):
    started = time.perf_counter()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    p03_detector = Detector()
    p03_components = {}
    for descriptor in p03_descriptors:
        p03_detector.detect(frame, descriptor, hsv=hsv, now=timestamp,
            component_cache=p03_components, template_mask_cache={},
            template_gray_cache={}, appearance_cache={})
    _motion_step(BehaviourController(), frame, timestamp, "cpu")
    return Timing((time.perf_counter() - started) * 1000)


def _gpu_combined(frame, p03_descriptors, p04_descriptors, timestamp):
    started = time.perf_counter()
    cuda_frame = CudaFrame(frame, 1.0)
    detector = Detector()
    gpu_detect(detector, frame, p03_descriptors, timestamp,
        include_appearance_signature=True, cuda_frame=cuda_frame)
    _motion_step(BehaviourController(), frame, timestamp, "gpu", cuda_frame=cuda_frame)
    elapsed = (time.perf_counter() - started) * 1000
    return Timing(total_ms=elapsed, upload_ms=cuda_frame.upload_ms,
        processing_ms=cuda_frame.preprocess_ms + cuda_frame.processing_ms,
        download_ms=cuda_frame.download_ms,
        cpu_remainder_ms=max(0.0, elapsed - cuda_frame.processing_ms))


def _timed_combined(paths, p03_descriptors, p04_descriptors, warmup, repetitions, backend):
    totals, uploads, processing, downloads, cpu_remainder, no_transfer = [], [], [], [], [], []
    for repeat in range(warmup + repetitions):
        for index, path in enumerate(paths):
            frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
            timing = (_cpu_combined(frame, p03_descriptors, p04_descriptors,
                    float(index) / 30) if backend == "cpu" else
                _gpu_combined(frame, p03_descriptors, p04_descriptors,
                    float(index) / 30))
            if repeat >= warmup:
                totals.append(timing.total_ms)
                uploads.append(timing.upload_ms)
                processing.append(timing.processing_ms)
                downloads.append(timing.download_ms)
                cpu_remainder.append(timing.cpu_remainder_ms)
                no_transfer.append(max(0.0, timing.total_ms - timing.upload_ms -
                    timing.download_ms))
    return {"total": percentile_summary(totals), "total_samples_ms": totals,
        "upload": percentile_summary(uploads), "upload_samples_ms": uploads,
        "processing": percentile_summary(processing), "processing_samples_ms": processing,
        "download": percentile_summary(downloads), "download_samples_ms": downloads,
        "cpu_remainder": percentile_summary(cpu_remainder),
        "cpu_remainder_samples_ms": cpu_remainder,
        "no_transfer": percentile_summary(no_transfer),
        "no_transfer_samples_ms": no_transfer, "samples": len(totals)}


def _pool(rows, backend):
    pooled = {}
    for field in ("total", "upload", "processing", "download", "cpu_remainder",
            "no_transfer"):
        values = [value for row in rows for value in
            row[backend][f"{field}_samples_ms"]]
        pooled[field] = percentile_summary(values)
        pooled[f"{field}_samples_ms"] = values
    pooled["samples"] = len(pooled["total_samples_ms"])
    return pooled


def _state_fingerprint(objects_by_descriptor):
    return [summarize(objects).detections for objects in objects_by_descriptor]


def sequential_replay(paths, descriptors, backend, *, include_appearance_signature=True,
        scale=1.0):
    detector = Detector()
    output = []
    for index, path in enumerate(paths):
        frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
        if backend == "cpu":
            objects, _ = _cpu_detect_scaled(detector, frame, descriptors,
                float(index) / 30,
                include_appearance_signature=include_appearance_signature, scale=scale)
        else:
            objects, _ = gpu_detect(detector, frame, descriptors, float(index) / 30,
                include_appearance_signature=include_appearance_signature, scale=scale)
        output.append(_state_fingerprint(objects))
    return output


def sequential_motion_replay(paths, backend):
    controller = BehaviourController()
    output = []
    for index, path in enumerate(paths):
        frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
        objects, _timing = _motion_step(controller, frame, float(index) / 30, backend)
        output.append(_state_fingerprint(objects))
    return output


def _print_table(rows):
    print("| Game / operation | CPU mean | CPU P50 | CPU P95 | GPU upload | GPU processing | GPU download | GPU total mean | GPU total P50 | GPU total P95 | Speedup incl. transfers | Speedup excl. transfers |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in rows:
        cpu = row["cpu"]["total"]
        gpu = row["gpu"]["total"]
        speedup = cpu["mean_ms"] / gpu["mean_ms"] if gpu["mean_ms"] else 0
        no_transfer = row["gpu"]["no_transfer"]["mean_ms"]
        no_transfer_speedup = cpu["mean_ms"] / no_transfer if no_transfer else 0
        print(f"| {row['game']} / {row['operation']} | {cpu['mean_ms']:.3f} ms | {cpu['p50_ms']:.3f} ms | {cpu['p95_ms']:.3f} ms | {row['gpu']['upload']['mean_ms']:.3f} ms | {row['gpu']['processing']['mean_ms']:.3f} ms | {row['gpu']['download']['mean_ms']:.3f} ms | {gpu['mean_ms']:.3f} ms | {gpu['p50_ms']:.3f} ms | {gpu['p95_ms']:.3f} ms | {speedup:.3f}x | {no_transfer_speedup:.3f}x |")


def write_markdown_report(report: dict, output_path: Path) -> Path:
    lines = ["# GCA V4 P03/P04 CUDA smoke benchmark", "",
        f"- Screenshots: `{report['run_root']}`",
        f"- Timed frames per game: {report['benchmark_frames_per_game']}",
        f"- Warmups per frame: {report['warmup_iterations_per_frame']}",
        f"- Repetitions per frame: {report['repetitions_per_benchmark_frame']}",
        f"- OpenCV: {report['cuda']['opencv_version']}; CUDA devices: {report['cuda']['cuda_devices']}",
        "- P04 uses `BehaviourController._motion_player`; connected-components-with-stats and later tracking remain CPU work.",
        "", "## End-to-end timing", "",
        "Speedup is CPU mean divided by GPU mean. The transfer-excluded value subtracts measured upload and download from GPU total while retaining the CPU fallback.",
        "", "| Game | Operation | CPU mean | CPU P50 | CPU P95 | GPU total mean | GPU total P50 | GPU total P95 | Speedup with transfers | Speedup without transfers |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for row in report["results"]:
        cpu, gpu = row["cpu"]["total"], row["gpu"]["total"]
        no_transfer = row["gpu"]["no_transfer"]["mean_ms"]
        lines.append(f"| {row['game']} | {row['operation']} | {cpu['mean_ms']:.3f} ms | {cpu['p50_ms']:.3f} ms | {cpu['p95_ms']:.3f} ms | {gpu['mean_ms']:.3f} ms | {gpu['p50_ms']:.3f} ms | {gpu['p95_ms']:.3f} ms | {cpu['mean_ms'] / gpu['mean_ms']:.3f}x | {cpu['mean_ms'] / no_transfer:.3f}x |")
    lines.extend(["", "## GPU stage timing", "",
        "Each stage reports mean, P50, and P95 across the same timing samples.",
        "", "| Game | Operation | Upload mean/P50/P95 | GPU processing mean/P50/P95 | Download mean/P50/P95 | CPU remainder mean/P50/P95 |",
        "|---|---|---:|---:|---:|---:|"])
    for row in report["results"]:
        stages = [row["gpu"][key] for key in ("upload", "processing", "download", "cpu_remainder")]
        cells = [" / ".join(f"{stage[key]:.3f}" for key in ("mean_ms", "p50_ms", "p95_ms")) + " ms" for stage in stages]
        lines.append(f"| {row['game']} | {row['operation']} | " + " | ".join(cells) + " |")
    lines.extend(["", "## Equivalence", "",
        "| Game | Frames replayed | P03 sampled mismatches | P04 sampled mismatches | P03 sequential tracking mismatches | P04 sequential tracking mismatches | Max point delta | Max confidence delta |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"])
    for game, result in report["equivalence"].items():
        p03, p04 = result["p03_sampled_checks"], result["p04_sampled_checks"]
        p03_mismatches = sum(row["mismatch_count"] for row in p03)
        p04_mismatches = sum(row["mismatch_count"] for row in p04)
        point_delta = max([row["max_point_delta_px"] for row in (*p03, *p04)], default=0)
        confidence_delta = max([row["max_confidence_delta"] for row in (*p03, *p04)], default=0)
        lines.append(f"| {game} | {result['replayed_frames']} / {result['retained_frames']} | {p03_mismatches} | {p04_mismatches} | {result['p03_sequential_tracking_frame_mismatches']} | {result['p04_sequential_tracking_frame_mismatches']} | {point_delta:.6g} px | {confidence_delta:.6g} |")
    output_path.write_text("\n".join(lines) + "\n")
    return output_path


def run(args) -> dict:
    status = cuda_status()
    print("CUDA capability:", json.dumps(status, sort_keys=True))
    if status["cuda_devices"] < 1 or status["missing_operations"]:
        raise RuntimeError("CUDA OpenCV unavailable; build the isolated CUDA OpenCV environment first")
    all_paths = discover_screenshots(Path(args.run_root))
    results, replay = [], {}
    for game, paths in all_paths.items():
        benchmark_paths = evenly_spaced(paths, args.benchmark_frames)
        descriptors = discover_descriptors(Path(args.run_root), game)
        p03_cpu = _timed_repetitions(benchmark_paths, descriptors, args.warmup,
            args.repetitions, "cpu")
        p03_gpu = _timed_repetitions(benchmark_paths, descriptors, args.warmup,
            args.repetitions, "gpu")
        p04_descriptors = [(colour, None, None) for colour in COLOURS]
        p04_cpu = _timed_repetitions(benchmark_paths, p04_descriptors, args.warmup,
            args.repetitions, "cpu", include_appearance_signature=False,
            p04=True)
        p04_gpu = _timed_repetitions(benchmark_paths, p04_descriptors, args.warmup,
            args.repetitions, "gpu", include_appearance_signature=False,
            p04=True)
        combined_cpu = _timed_combined(benchmark_paths, descriptors, p04_descriptors,
            args.warmup, args.repetitions, "cpu")
        combined_gpu = _timed_combined(benchmark_paths, descriptors, p04_descriptors,
            args.warmup, args.repetitions, "gpu")
        results.extend([
            {"game": game, "operation": "P03", "cpu": p03_cpu, "gpu": p03_gpu},
            {"game": game, "operation": "P04", "cpu": p04_cpu, "gpu": p04_gpu},
            {"game": game, "operation": "P03 + P04", "cpu": combined_cpu,
                "gpu": combined_gpu},
        ])
        # Verify each sampled input with fresh trackers, then compare the complete
        # retained chronological replay with persistent tracking state.
        sampled_checks = {"p03": [], "p04": []}
        p04_descriptors = [(colour, None, None) for colour in COLOURS]
        for index, path in enumerate(benchmark_paths):
            frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
            for name, operation_descriptors, include_signature in (
                    ("p03", descriptors, True), ("p04", p04_descriptors, False)):
                cpu = None
                if name == "p03":
                    cpu, _ = cpu_detect(Detector(), frame, operation_descriptors,
                        float(index) / 30,
                        include_appearance_signature=include_signature)
                    gpu, _ = gpu_detect(Detector(), frame, operation_descriptors,
                        float(index) / 30, include_appearance_signature=include_signature)
                else:
                    cpu, _ = _motion_step(BehaviourController(), frame,
                        float(index) / 30, "cpu")
                    gpu, _ = _motion_step(BehaviourController(), frame,
                        float(index) / 30, "gpu")
                compared = compare_outputs(cpu, gpu)
                sampled_checks[name].append({"image": path.name, **compared})
        replay_paths = (paths if args.replay_frames <= 0 else
            evenly_spaced(paths, args.replay_frames))
        p04_cpu_replay = sequential_motion_replay(replay_paths, "cpu")
        p04_gpu_replay = sequential_motion_replay(replay_paths, "gpu")
        p03_cpu_replay = sequential_replay(replay_paths, descriptors, "cpu")
        p03_gpu_replay = sequential_replay(replay_paths, descriptors, "gpu")
        replay[game] = {"retained_frames": len(paths),
            "replayed_frames": len(replay_paths),
            "p03_sampled_checks": sampled_checks["p03"],
            "p04_sampled_checks": sampled_checks["p04"],
            "p03_sequential_tracking_frame_mismatches": sum(
                left != right for left, right in zip(p03_cpu_replay, p03_gpu_replay)),
            "p04_sequential_tracking_frame_mismatches": sum(
                left != right for left, right in zip(p04_cpu_replay, p04_gpu_replay))}
        print(f"Completed {game}: {len(paths)} replay frames, {len(benchmark_paths)} timing frames")
    pooled = []
    for operation in ("P03", "P04", "P03 + P04"):
        selected = [row for row in results if row["operation"] == operation]
        pooled.append({"game": "POOLED", "operation": operation,
            "cpu": _pool(selected, "cpu"), "gpu": _pool(selected, "gpu")})
    results.extend(pooled)
    print("\nPer-game timings")
    _print_table(results)
    report = {"cuda": status, "run_root": str(args.run_root),
        "warmup_iterations_per_frame": args.warmup,
        "repetitions_per_benchmark_frame": args.repetitions,
        "benchmark_frames_per_game": args.benchmark_frames,
        "results": results, "equivalence": replay}
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2) + "\n")
        markdown_path = write_markdown_report(report, output.with_suffix(".md"))
        print(f"JSON report: {output}")
        print(f"Markdown report: {markdown_path}")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-root", default=str(RUN_ROOT))
    parser.add_argument("--warmup", type=int, default=2)
    parser.add_argument("--repetitions", type=int, default=5)
    parser.add_argument("--benchmark-frames", type=int, default=16)
    parser.add_argument("--replay-frames", type=int, default=0,
        help="limit sequential equivalence replay; 0 replays every retained frame")
    parser.add_argument("--output", default=".cache/gcav4-cuda-smoke/report.json")
    args = parser.parse_args(argv)
    if min(args.warmup, args.repetitions, args.benchmark_frames) <= 0 or args.replay_frames < 0:
        parser.error("warmup, repetitions, and benchmark-frames must be positive")
    try:
        run(args)
    except Exception as exc:
        print(f"CUDA smoke test failed: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
