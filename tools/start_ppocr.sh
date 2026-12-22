#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="${PPOCR_PYTHON:-$ROOT/data/experiments/.ppocrv5-venv/bin/python}"
WORKER="$ROOT/agents/_gcastarter/ppocr_worker.py"
STATE_DIR="$ROOT/.cache/ppocr-standalone"
PID_FILE="$STATE_DIR/server.pid"
REQUEST_FIFO="$STATE_DIR/requests.jsonl"
LOG_FILE="$STATE_DIR/server.jsonl"

if [[ $# -ne 0 ]]; then
    echo "Usage: $0" >&2
    exit 2
fi
if [[ ! -x "$PYTHON" ]]; then
    echo "PaddleOCR Python not found or not executable: $PYTHON" >&2
    exit 1
fi
if [[ ! -f "$WORKER" ]]; then
    echo "PP-OCR worker not found: $WORKER" >&2
    exit 1
fi
mkdir -p -- "$STATE_DIR"
if [[ -f "$PID_FILE" ]]; then
    old_pid="$(cat -- "$PID_FILE")"
    if [[ "$old_pid" =~ ^[0-9]+$ ]] && kill -0 "$old_pid" 2>/dev/null; then
        echo "PP-OCR GPU server is already running (PID $old_pid)."
        echo "Requests: $REQUEST_FIFO"
        echo "Responses and startup status: $LOG_FILE"
        exit 0
    fi
    rm -f -- "$PID_FILE"
fi

rm -f -- "$REQUEST_FIFO"
mkfifo -- "$REQUEST_FIFO"
: >"$LOG_FILE"
# Opening the FIFO read/write keeps the resident worker alive between requests.
nohup bash -c 'exec 3<>"$1"; exec "$2" -u "$3" <&3 >>"$4" 2>&1' \
    ppocr-server "$REQUEST_FIFO" "$PYTHON" "$WORKER" "$LOG_FILE" \
    </dev/null >/dev/null 2>&1 &
PID=$!
printf '%s\n' "$PID" >"$PID_FILE"

for _ in {1..120}; do
    if ! kill -0 "$PID" 2>/dev/null; then
        rm -f -- "$PID_FILE" "$REQUEST_FIFO"
        echo "PP-OCR GPU server failed to start. Check $LOG_FILE" >&2
        tail -n 30 "$LOG_FILE" >&2 || true
        exit 1
    fi
    if rg -q '"ready": true' "$LOG_FILE" 2>/dev/null; then
        echo "PP-OCR GPU server is ready (PID $PID)."
        echo "Send one JSON request per line to: $REQUEST_FIFO"
        echo "Read readiness and JSON responses from: $LOG_FILE"
        exit 0
    fi
    sleep 0.25
done
echo "PP-OCR GPU server is still initializing (PID $PID). Check $LOG_FILE"
