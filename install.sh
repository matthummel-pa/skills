#!/usr/bin/env bash
# Copies every skill in this repo into ~/.claude/skills.
# New skills are copied, identical ones skipped, and different ones shown as a
# diff and replaced only if you type "y". Nothing else in ~/.claude is touched.
set -euo pipefail

# Run from anywhere: skills are read from the folder this script sits in.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="$HOME/.claude/skills"

if [ ! -d "$ROOT/skills" ]; then
  echo "No skills/ folder next to install.sh. Run it from a clone of the repo." >&2
  exit 1
fi

mkdir -p "$DEST"
installed=""; skipped=""; replaced=""; kept=""; failed=""

for src in "$ROOT"/skills/*/; do
  src="${src%/}"
  [ -f "$src/SKILL.md" ] || continue
  name="$(basename "$src")"
  target="$DEST/$name"

  if [ ! -e "$target" ] && [ ! -L "$target" ]; then
    cp -R "$src" "$target"
    installed="$installed $name"
  elif diff -r "$target" "$src" >/dev/null 2>&1; then
    skipped="$skipped $name"
  else
    echo
    echo "=== $name differs (- yours, + repo) ==="
    diff -ru "$target" "$src" || true
    answer=""
    read -r -p "Replace your $name with the repo version? [y/N] " answer || true
    case "$answer" in
      y|Y|yes) rm -rf "$target"; cp -R "$src" "$target"; replaced="$replaced $name" ;;
      *) kept="$kept $name" ;;
    esac
  fi

  [ -f "$target/SKILL.md" ] || failed="$failed $name"
done

echo
echo "Installed:            ${installed:- none}"
echo "Skipped (same):       ${skipped:- none}"
echo "Replaced:             ${replaced:- none}"
echo "Kept yours (differs): ${kept:- none}"
if [ -n "$failed" ]; then
  echo "Missing SKILL.md:     $failed" >&2
  exit 1
fi
