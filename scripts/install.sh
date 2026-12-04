#!/usr/bin/env bash
# Install agent-toolbelt skills.
#   ./scripts/install.sh claude [skill ...]   -> ~/.claude/skills (or ./.claude/skills with --project)
#   ./scripts/install.sh cursor [skill ...]   -> ./.cursor/rules  (run inside your project)
# With no skill names, installs all of them.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target="${1:-}"; shift || true
project=0
names=()
for a in "$@"; do
  if [ "$a" = "--project" ]; then project=1; else names+=("$a"); fi
done
if [ ${#names[@]} -eq 0 ]; then
  for d in "$here"/skills/*/; do names+=("$(basename "$d")"); done
fi

case "$target" in
  claude)
    dest="$HOME/.claude/skills"; [ $project -eq 1 ] && dest="./.claude/skills"
    mkdir -p "$dest"
    for n in "${names[@]}"; do
      [ -d "$here/skills/$n" ] || { echo "unknown skill: $n" >&2; exit 1; }
      rm -rf "$dest/$n"; mkdir -p "$dest/$n"
      cp "$here/skills/$n/SKILL.md" "$dest/$n/SKILL.md"
      echo "installed $n -> $dest/$n"
    done ;;
  cursor)
    dest="./.cursor/rules"; mkdir -p "$dest"
    for n in "${names[@]}"; do
      [ -d "$here/skills/$n" ] || { echo "unknown skill: $n" >&2; exit 1; }
      cp "$here/skills/$n/rule.mdc" "$dest/$n.mdc"
      echo "installed $n -> $dest/$n.mdc"
    done ;;
  *) echo "usage: $0 claude|cursor [skill ...] [--project]" >&2; exit 2 ;;
esac
