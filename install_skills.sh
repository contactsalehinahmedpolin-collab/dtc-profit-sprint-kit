#!/usr/bin/env bash
set -euo pipefail
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.codex/skills"
for s in "$REPO_DIR"/skills/*; do
  name="$(basename "$s")"
  ln -sfn "$s" "$HOME/.agents/skills/$name"
  ln -sfn "$s" "$HOME/.claude/skills/$name"
  ln -sfn "$s" "$HOME/.codex/skills/$name"
  echo "[✓] Linked skill: $name"
done
echo "All Sapphire Founder Skills installed across Claude Code, Codex & Agent Skills."
