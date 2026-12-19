#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT="${1:-8822}"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required. In Termux, run: pkg install python"
  exit 1
fi

echo "Starting Agent Memory OS UI on http://127.0.0.1:${PORT}"
echo "Press Ctrl+C to stop."
exec python3 "$SCRIPT_DIR/scripts/memory_ui.py" --host 127.0.0.1 --port "$PORT"
