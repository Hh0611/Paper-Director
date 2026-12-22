#!/usr/bin/env bash
set -eo pipefail

SCOPE="user"
DEST=""
FORCE=0

while [ $# -gt 0 ]; do
  case "$1" in
    --project) SCOPE="project" ;;
    --dest) shift; DEST="$1" ;;
    --force) FORCE=1 ;;
    -h|--help)
      echo "Usage: install.sh [--project] [--dest PATH] [--force]"
      exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

if [ -z "$DEST" ]; then
  if [ "$SCOPE" = "project" ]; then
    DEST="$(pwd)/.codex/skills"
  elif [ -n "$CODEX_HOME" ]; then
    DEST="$CODEX_HOME/skills"
  else
    DEST="$HOME/.codex/skills"
  fi
fi

mkdir -p "$DEST"

for skill in paper-director research-council; do
  SRC="$REPO_ROOT/skills/$skill"
  DST="$DEST/$skill"
  if [ ! -f "$SRC/SKILL.md" ]; then
    echo "Source skill missing: $SRC" >&2
    exit 1
  fi
  if [ -e "$DST" ]; then
    if [ "$FORCE" -eq 0 ]; then
      echo "Skipping existing skill (use --force to overwrite): $DST"
      continue
    fi
    rm -rf "$DST"
  fi
  cp -R "$SRC" "$DST"
  echo "Installed: $skill -> $DST"
done

echo ""
echo "Done. Start a new Codex session and ask for paper-director."
echo "Optional specialist skills: see docs/DEPENDENCIES.md"
