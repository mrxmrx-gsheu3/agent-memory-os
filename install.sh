#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="agent-memory-os"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Installing ${SKILL_NAME} (Starlake)..."

mkdir -p "$HOME/.agent-memory-os"

for target in \
  "$HOME/.claude/skills/${SKILL_NAME}" \
  "$HOME/.gemini/skills/${SKILL_NAME}" \
  "$HOME/.codex/skills/${SKILL_NAME}"
do
  mkdir -p "$(dirname "$target")"
  rm -rf "$target"
  cp -r "$SCRIPT_DIR" "$target"
  rm -rf "$target/.git"
  echo "  -> Installed to $target"
done

python3 "$SCRIPT_DIR/scripts/memory_os.py" stats >/dev/null 2>&1 || true

echo ""
echo "Done! Try:"
echo "  python3 \"$HOME/.claude/skills/${SKILL_NAME}/scripts/memory_os.py\" add \"Hello\" \"First memory\" --category notes"
echo "  python3 \"$HOME/.claude/skills/${SKILL_NAME}/scripts/memory_ui.py\" --port 8822"
