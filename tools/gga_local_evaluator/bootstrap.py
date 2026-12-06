"""Gateway-only registration for the local evaluator readers."""
from __future__ import annotations

import json
import os
import sys
import types
from pathlib import Path
from typing import Any


def should_register_gateway(argv: list[str] | tuple[str, ...] = (),
                            command_line: bytes | str | None = None) -> bool:
    """Only the separate official gateway process may load evaluator code.

    During ``sitecustomize`` Python has not yet rewritten ``sys.argv`` for
    ``-m``: the module name is only reliably available in the process cmdline.
    """
    if command_line is not None:
        raw = command_line.decode("utf-8", "replace") if isinstance(command_line, bytes) else command_line
        parts = [part for part in raw.split("\0") if part]
        return any(parts[index:index + 2] == ["-m", "gga.gateway"]
                   for index in range(max(0, len(parts) - 1)))
    return len(argv) >= 3 and argv[1] == "-m" and argv[2] == "gga.gateway"


def install_gateway_readers(readers_module: Any, modules: dict[str, Any] | None = None) -> None:
    """Register before gga.game imports its READERS reference."""
    from .readers import READERS, verify_asset_pins

    verify_asset_pins()
    readers_module.READERS.update(READERS)
    generated_path = os.environ.get("GCA_GGA_DS01_READER_CONFIG")
    if generated_path:
        from gga.state import Hook, Reader
        entries = json.loads(Path(generated_path).read_text(encoding="utf-8"))
        for game_id, spec in entries.items():
            hook = Hook(path=spec["hook"], sha256=spec["sha256"], append=spec["code"])
            readers_module.READERS[game_id] = Reader(
                game=game_id, hooks=(hook,), aggregation="max",
                note="SHA-pinned validated gameAPI engine score")
    module_map = sys.modules if modules is None else modules
    pause = types.ModuleType("gga.readers.pause")
    pause.without_pause = lambda reader: reader
    # The four public games expose no reliable pause input. Keep game time and
    # action semantics untouched; reader support must not introduce pause keys.
    pause.pause_input_script = lambda game_id: ""
    module_map["gga.readers.pause"] = pause


def install_if_gateway(argv: list[str] | tuple[str, ...] | None = None) -> bool:
    argv = list(sys.argv if argv is None else argv)
    try:
        command_line = open("/proc/self/cmdline", "rb").read()
    except OSError:
        command_line = None
    if not should_register_gateway(argv, command_line):
        return False
    from gga import readers
    install_gateway_readers(readers)
    return True


__all__ = ["should_register_gateway", "install_gateway_readers", "install_if_gateway"]
