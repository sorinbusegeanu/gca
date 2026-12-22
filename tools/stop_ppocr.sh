#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
STATE_DIR="$ROOT/.cache/ppocr-standalone"
PID_FILE="$STATE_DIR/server.pid"
REQUEST_FIFO="$STATE_DIR/requests.jsonl"

if [[ ! -f "$PID_FILE" ]]; then
    echo "No standalone PP-OCR run is recorded."
    exit 0
fi
PID="$(cat -- "$PID_FILE")"
if [[ ! "$PID" =~ ^[0-9]+$ ]]; then
    echo "Invalid PID in $PID_FILE; refusing to signal a process." >&2
    exit 1
fi
if ! kill -0 "$PID" 2>/dev/null; then
    rm -f -- "$PID_FILE"
    echo "The recorded PP-OCR run has already exited."
    exit 0
fi

CMD="$(tr '\0' ' ' <"/proc/$PID/cmdline" 2>/dev/null || true)"
if [[ "$CMD" != *"$ROOT/agents/_gcastarter/ppocr_worker.py"* ]]; then
    echo "PID $PID does not match the standalone PP-OCR command; refusing to signal it." >&2
    exit 1
fi
kill -TERM "$PID"
for _ in {1..20}; do
    if ! kill -0 "$PID" 2>/dev/null; then
        rm -f -- "$PID_FILE" "$REQUEST_FIFO"
        echo "Stopped standalone PP-OCR server (PID $PID)."
        exit 0
    fi
    sleep 0.25
done
echo "PP-OCR received SIGTERM but has not exited yet (PID $PID)." >&2
exit 1
