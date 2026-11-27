from __future__ import annotations

import logging
import sys
from pathlib import Path

from agents.cli_process import run_cli


def test_run_cli_hides_prompt_notice_but_keeps_useful_stderr(
    tmp_path: Path, caplog,
) -> None:
    script = (
        "import json, sys; "
        "sys.stderr.write('Reading prompt from stdin...\\n'); "
        "sys.stderr.write('model backend connected\\n'); "
        "print(json.dumps({'type': 'turn.completed'}))"
    )

    with caplog.at_level(logging.WARNING):
        events, returncode, stderr = run_cli(
            [sys.executable, "-c", script],
            prompt="test prompt",
            cwd=tmp_path,
            timeout=5,
            label="Test CLI",
            failed=lambda event: False,
        )

    assert returncode == 0
    assert events == [{"type": "turn.completed"}]
    assert stderr.strip() == "model backend connected"
    assert "Reading prompt from stdin" not in caplog.text
    assert "Test CLI stderr: model backend connected" in caplog.text
