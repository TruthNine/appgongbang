#!/usr/bin/env bash
# appgongbang-* 스킬 폴더마다 ~/.claude/skills, ~/.agents/skills에 심볼릭 링크를 만든다(맥 · 리눅스). 윈도는 install.ps1.
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for base in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$base"
  # 저장소에서 사라진 스킬(합치거나 지운 것)의 링크는 지운다
  for old in "$base"/appgongbang*; do
    [ -L "$old" ] && [ ! -d "$repo/$(basename "$old")" ] && rm "$old" && echo "옛 링크 지움: $old"
  done
  for dir in "$repo"/appgongbang*/; do
    name="$(basename "$dir")"
    link="$base/$name"
    if [ -e "$link" ] && [ ! -L "$link" ]; then echo "실제 폴더가 있어 건너뜀: $link" >&2; continue; fi
    ln -sfn "${dir%/}" "$link"
    echo "링크: $link"
  done
done
