"""Expose a catalogued local model with the inference engine in its profile.

Example: python -m tools.serve_model --model game2player-4b --port 30000
"""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

from catalog.models import load_model


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("game2player-4b", "game2player-9b"), required=True)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=30000)
    args = parser.parse_args(argv)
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
    print("Starting model server:", " ".join(command), flush=True)
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())
