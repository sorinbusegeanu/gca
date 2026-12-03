"""Expose a catalogued local model with the inference engine in its profile.

Example: python -m tools.serve_model --model game2player-4b --port 30000
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

from catalog.models import load_model


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("game2player-4b", "game2player-9b",
        "qwen3.5-0.8b-tactical"), required=True)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=30000)
    parser.add_argument("--context-length", type=int,
                        help="override the serving engine maximum context length")
    parser.add_argument("--dtype", choices=("auto", "bfloat16", "float16", "float32"),
                        help="override model weight dtype")
    parser.add_argument("--quantization", help="serving-engine weight quantization mode")
    parser.add_argument("--kv-cache-dtype", help="serving-engine KV cache dtype")
    parser.add_argument("--mem-fraction-static", type=float,
                        help="fraction of device memory reserved for the static model/KV pool")
    args = parser.parse_args(argv)
    if args.model == "qwen3.5-0.8b-tactical":
        # Qwen tactical inference is local-only. Keep model resolution inside
        # the user's existing cache and prevent Hub metadata/download calls.
        os.environ.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                           "HF_DATASETS_OFFLINE": "1", "HF_HUB_DISABLE_TELEMETRY": "1"})
    profile = load_model(args.model)
    if profile.serve is None:
        parser.error(f"{args.model} has no local serving configuration")
    if profile.serve.engine == "sglang":
        local_executable = Path(sys.executable).with_name("sglang")
        executable = str(local_executable) if local_executable.is_file() else shutil.which("sglang")
        if executable is None or importlib.util.find_spec("sglang") is None:
            parser.error("SGLang is not installed in this project environment; install it in an isolated environment")
        command = [executable, "serve", profile.serve.weights,
                   "--served-model-name", profile.model,
                   "--host", args.host, "--port", str(args.port)]
    else:
        local_executable = Path(sys.executable).with_name("vllm")
        executable = str(local_executable) if local_executable.is_file() else shutil.which("vllm")
        if not executable:
            parser.error("vLLM executable is unavailable")
        command = [executable, "serve", profile.serve.weights,
                   "--served-model-name", profile.model, "--host", args.host,
                   "--port", str(args.port)]
    command.extend(profile.serve.args)
    # Explicit command-line settings override same-named catalog defaults.
    overrides = {
        "--context-length": args.context_length,
        "--dtype": args.dtype,
        "--quantization": args.quantization,
        "--kv-cache-dtype": args.kv_cache_dtype,
        "--mem-fraction-static": args.mem_fraction_static,
    }
    for flag, value in overrides.items():
        if value is None:
            continue
        while flag in command:
            index = command.index(flag)
            del command[index:min(index + 2, len(command))]
        command.extend((flag, str(value)))
    print("Starting model server:", " ".join(command), flush=True)
    return subprocess.call(command, env=os.environ.copy())


if __name__ == "__main__":
    raise SystemExit(main())
