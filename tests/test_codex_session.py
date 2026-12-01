from __future__ import annotations

import subprocess

from tools.codex_session import readonly_sandbox_preflight


def test_readonly_sandbox_preflight_uses_resolved_readonly_isolated_probe(tmp_path, monkeypatch):
    calls = []

    def run(command, **kwargs):
        calls.append((command, kwargs))
        return subprocess.CompletedProcess(command, 0, b"", b"")

    monkeypatch.setattr("tools.codex_session.shutil.which", lambda _: "/usr/bin/bwrap")
    monkeypatch.setattr("tools.codex_session.subprocess.run", run)
    result = readonly_sandbox_preflight(tmp_path / "missing" / "..", bwrap=None)

    assert result["status"] == "available"
    command, kwargs = calls[0]
    assert command[0] == "/usr/bin/bwrap"
    assert "--ro-bind" in command and "--unshare-net" in command
    assert str((tmp_path.resolve())) in command
    assert kwargs["timeout"] > 0


def test_readonly_sandbox_preflight_reports_bubblewrap_failure(tmp_path, monkeypatch):
    def run(command, **kwargs):
        return subprocess.CompletedProcess(command, 1, b"", b"bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted")

    monkeypatch.setattr("tools.codex_session.shutil.which", lambda _: "/usr/bin/bwrap")
    monkeypatch.setattr("tools.codex_session.subprocess.run", run)
    result = readonly_sandbox_preflight(tmp_path, bwrap=None)
    assert result["status"] == "unavailable"
    assert "RTM_NEWADDR" in result["error"]


def test_readonly_sandbox_preflight_reports_missing_bubblewrap(tmp_path, monkeypatch):
    monkeypatch.setattr("tools.codex_session.shutil.which", lambda _: None)
    result = readonly_sandbox_preflight(tmp_path)
    assert result["status"] == "unavailable"
    assert "not found" in result["error"]
