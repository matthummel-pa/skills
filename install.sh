#!/usr/bin/env bash
# Copies skills from this repo into your personal Claude Code skills folder.
#
#   bash install.sh                      install every skill
#   bash install.sh wp-code-review ...   install only the ones you name
#   bash install.sh --list               show the skill names
#
# New skills are copied, identical ones skipped, and different ones shown as a
# diff and replaced only if you type "y". A replaced copy is moved to the
# skills-backup folder next to your skills. Your other skills aren't touched.
set -euo pipefail

# Run from anywhere: skills are read from the folder this script sits in.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Claude Code uses ~/.claude unless CLAUDE_CONFIG_DIR says otherwise.
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
# Kept outside the skills folder so Claude doesn't load old copies.
BACKUP="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills-backup/$(date +%Y%m%d-%H%M%S)-$$"

# Every folder in skills/ that has a SKILL.md is a skill.
available=()
for dir in "$ROOT"/skills/*/; do
  if [ -f "${dir}SKILL.md" ]; then available+=("$(basename "$dir")"); fi
done
if [ "${#available[@]}" -eq 0 ]; then
  echo "No skills found next to install.sh. Run it from a clone of the repo." >&2
  exit 1
fi

case "${1:-}" in
  -h|--help)
    echo "Usage: bash install.sh [--list] [skill-name ...]"
    echo "With no names, installs every skill into $DEST"
    exit 0 ;;
  -l|--list)
    printf '%s\n' "${available[@]}"
    exit 0 ;;
esac

# Check every name before copying anything, so a typo installs nothing.
names=("$@")
if [ "$#" -eq 0 ]; then names=("${available[@]}"); fi
for name in "${names[@]}"; do
  found=no
  for known in "${available[@]}"; do
    if [ "$name" = "$known" ]; then found=yes; fi
  done
  if [ "$found" = no ]; then
    echo "No skill named \"$name\". Nothing was installed. Available:" >&2
    printf '  %s\n' "${available[@]}" >&2
    exit 1
  fi
done

mkdir -p "$DEST"
installed=""; skipped=""; replaced=""; kept=""; failed=""

for name in "${names[@]}"; do
  src="$ROOT/skills/$name"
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
      y|Y|yes) mkdir -p "$BACKUP"; mv "$target" "$BACKUP/$name"; cp -R "$src" "$target"; replaced="$replaced $name" ;;
      *) kept="$kept $name" ;;
    esac
  fi

  [ -f "$target/SKILL.md" ] || failed="$failed $name"
done

echo
echo "Skills folder:        $DEST"
echo "Installed:            ${installed:- none}"
echo "Skipped (same):       ${skipped:- none}"
echo "Replaced:             ${replaced:- none}"
echo "Kept yours (differs): ${kept:- none}"
if [ -n "$replaced" ]; then echo "Old copies saved in:  $BACKUP"; fi
if [ -n "$failed" ]; then
  echo "Missing SKILL.md:     $failed" >&2
  exit 1
fi
