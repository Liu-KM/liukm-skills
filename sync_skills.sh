#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_ROOT="${CODEX_HOME:-$HOME/.codex}/skills"
DEST_ROOT="$SCRIPT_DIR/skills"

DEFAULT_SKILLS=(
  "cs-paper-core"
  "cs-paper-audit"
  "cs-citation-grounding"
  "cs-venue-submission"
  "brainstorming"
  "systematic-debugging"
  "verification-before-completion"
  "writing-plans"
)

if [[ $# -gt 0 ]]; then
  SKILLS=("$@")
else
  SKILLS=("${DEFAULT_SKILLS[@]}")
fi

mkdir -p "$DEST_ROOT"

for skill in "${SKILLS[@]}"; do
  src="$SOURCE_ROOT/$skill"
  dest="$DEST_ROOT/$skill"

  if [[ ! -d "$src" ]]; then
    echo "Missing source skill: $src" >&2
    exit 1
  fi

  rm -rf "$dest"
  cp -R "$src" "$dest"
  echo "Synced $skill"
done

echo
echo "Done. Review changes with:"
echo "  git -C \"$SCRIPT_DIR\" status"
