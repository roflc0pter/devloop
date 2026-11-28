#!/usr/bin/env bash
# Fails when any tracked file contains a denylisted term.
# With --history it also checks every commit on every branch: added or removed content and commit messages.
# The denylist never lives in the repo: CI reads the LEAK_DENYLIST secret, locally .leak-denylist (gitignored).
# Matches are reported as file:line or commit hash only, so the term itself never appears in a log.
set -euo pipefail

history=0
[[ "${1:-}" == "--history" ]] && history=1

list="${LEAK_DENYLIST:-}"
if [[ -z "$list" && -f .leak-denylist ]]; then
  list="$(cat .leak-denylist)"
fi
if [[ -z "$(printf '%s' "$list" | tr -d '[:space:]')" ]]; then
  echo "leak-guard: no denylist configured (LEAK_DENYLIST secret or .leak-denylist). Refusing to report a pass." >&2
  exit 2
fi

found=0
while IFS= read -r term; do
  term="${term%%#*}"
  term="$(printf '%s' "$term" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
  [[ -z "$term" ]] && continue
  hits="$(git ls-files -z | xargs -0 grep -I -n -i -F -- "$term" 2>/dev/null | cut -d: -f1,2 || true)"
  if [[ -n "$hits" ]]; then
    found=1
    echo "$hits" | sed 's/^/leak-guard: denylisted term at /'
  fi
  if [[ "$history" -eq 1 ]]; then
    commits="$( (git log --all --format=%h -i -S"$term"; git log --all --format=%h -i -F --grep="$term") | sort -u | tr '\n' ' ' )"
    if [[ -n "${commits// /}" ]]; then
      found=1
      echo "leak-guard: denylisted term in history, commits: $commits"
    fi
  fi
done <<< "$list"

if [[ "$found" -ne 0 ]]; then
  echo "leak-guard: FAILED" >&2
  exit 1
fi
echo "leak-guard: clean$([[ "$history" -eq 1 ]] && echo ", history included")"
