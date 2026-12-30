#!/usr/bin/env bash
# Installs all 6 Educational Content QC MIT skills + /qc command into
# Claude Code, OpenAI Codex, and/or Google Antigravity on macOS/Linux.
#
# Usage:
#   ./install.sh                    # installs to all 3 agents
#   ./install.sh --target claude    # claude | codex | antigravity | all
#   ./install.sh --target all --force

set -euo pipefail

TARGET="all"
FORCE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-all}"
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      echo "Usage: ./install.sh [--target all|claude|codex|antigravity] [--force]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_ROOT/.agents/skills"
CMD_SRC="$REPO_ROOT/.claude/commands/qc.md"

if [[ ! -d "$SKILLS_SRC" ]]; then
  echo "Error: Skills directory not found: $SKILLS_SRC" >&2
  exit 1
fi

install_skills() {
  local label="$1"
  local dest="$2"
  echo ""
  echo "[$label] -> $dest"
  mkdir -p "$dest"
  for dir in "$SKILLS_SRC"/*/; do
    [[ -d "$dir" ]] || continue
    local name
    name="$(basename "$dir")"
    local target_dir="$dest/$name"
    if [[ -d "$target_dir" && "$FORCE" -ne 1 ]]; then
      echo "  SKIP  $name (already exists; pass --force to update)"
    else
      rm -rf "$target_dir"
      cp -R "$dir" "$target_dir"
      echo "  OK    $name"
    fi
  done
}

case "$TARGET" in
  all|claude|codex|antigravity) ;;
  *)
    echo "Invalid --target '$TARGET'. Use: all, claude, codex, or antigravity." >&2
    exit 1
    ;;
esac

if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
  install_skills "Claude Code Skills" "$HOME/.claude/skills"
  mkdir -p "$HOME/.claude/commands"
  if [[ -f "$HOME/.claude/commands/qc.md" && "$FORCE" -ne 1 ]]; then
    echo "  SKIP  /qc command (already exists; pass --force to update)"
  else
    cp "$CMD_SRC" "$HOME/.claude/commands/qc.md"
    echo "  OK    /qc command -> $HOME/.claude/commands/qc.md"
  fi
fi

if [[ "$TARGET" == "all" || "$TARGET" == "codex" ]]; then
  install_skills "OpenAI Codex Skills" "$HOME/.codex/skills"
fi

if [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]]; then
  install_skills "Google Antigravity Skills" "$HOME/.gemini/config/skills"
fi

echo ""
echo "Verifying bundled skill SHA-256 digests..."
if command -v python3 >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  PY=""
fi

if [[ -n "$PY" ]]; then
  "$PY" "$REPO_ROOT/scripts/verify_skills.py"
  if "$PY" -c "import openpyxl" >/dev/null 2>&1; then
    echo "  OK    openpyxl installed"
  else
    echo "  WARN  openpyxl missing. Run: pip install openpyxl"
  fi
else
  echo "  WARN  Python not found. Install Python 3.9+ and openpyxl for .xlsx reports."
fi

echo ""
echo "Done! Open this folder in Claude Code, Codex, or Antigravity and share your file."
