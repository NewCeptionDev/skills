#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
root=$(pwd -P)
destination=~/.agents/skills
git submodule update --init --recursive
shopt -s nullglob
sources=("$root"/skills/* "$root"/plugins/personal-skills/skills/*)

for source in "${sources[@]}"; do
    target="$destination/${source##*/}"
    if [[ ! -f "$source/SKILL.md" ]]; then
        echo "Missing $source/SKILL.md" >&2
        exit 1
    fi
    if [[ -e "$target" || -L "$target" ]]; then
        if [[ -L "$target" && "$target" -ef "$source" ]]; then continue; fi
        echo "Existing skill at $target. Resolve the name conflict before installing." >&2
        exit 1
    fi
done

for source in "${sources[@]}"; do
    target="$destination/${source##*/}"
    mkdir -p "$destination"
    if [[ ! -L "$target" ]]; then
        ln -s "$source" "$destination/"
    fi
    echo "$target"
done
