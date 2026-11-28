#!/usr/bin/env bash
# Fails when any tracked file or file path contains a denylisted term.
# With --history it also checks every commit on every branch: added or removed content, changed paths,
# commit messages, and author and committer names and emails.
# The denylist never lives in the repo: CI reads the LEAK_DENYLIST secret, locally .leak-denylist (gitignored).
# One term per line, matched case-insensitively. Blank lines are skipped. There are no comments: a line
# starting with # is a term too, so channel names can be listed.
# Binary files are scanned too (-a), so plain-text metadata such as PNG tEXt chunks or EXIF fields is caught.
# Matches are reported as file:line, denylist entry number or commit hash only, so the term itself never appears in a log.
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

# Prints the commit hashes from "commit <hash>" header lines whose following lines contain $TERM.
commits_matching() {
  awk 'BEGIN { t = tolower(ENVIRON["TERM_TO_FIND"]) }
       /^commit / { h = $2; next }
       index(tolower($0), t) { print h }'
}

if [[ "$history" -eq 1 ]]; then
  path_log="$(git log --all --format='commit %h' --name-only)"
  identity_log="$(git log --all --format='commit %h%n%an%n%ae%n%cn%n%ce')"
fi

found=0
entry=0
while IFS= read -r term; do
  term="$(printf '%s' "$term" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
  [[ -z "$term" ]] && continue
  entry=$((entry + 1))
  hits="$(git ls-files -z | xargs -0 grep -a -H -n -i -F -- "$term" 2>/dev/null | LC_ALL=C cut -d: -f1,2 || true)"
  if [[ -n "$hits" ]]; then
    found=1
    echo "$hits" | sed 's/^/leak-guard: denylisted term at /'
  fi
  paths="$(git ls-files | grep -c -i -F -- "$term" || true)"
  if [[ "$paths" -ne 0 ]]; then
    found=1
    echo "leak-guard: denylist entry $entry is in $paths tracked file path(s)"
  fi
  if [[ "$history" -eq 1 ]]; then
    commits="$( (git log --all --format=%h -i -S"$term"
                 git log --all --format=%h -i -F --grep="$term"
                 printf '%s\n' "$path_log" | TERM_TO_FIND="$term" commits_matching
                 printf '%s\n' "$identity_log" | TERM_TO_FIND="$term" commits_matching) | sort -u | tr '\n' ' ' )"
    if [[ -n "${commits// /}" ]]; then
      found=1
      echo "leak-guard: denylisted term in history (content, paths, message or identity), commits: $commits"
    fi
  fi
done <<< "$list"

if [[ "$found" -ne 0 ]]; then
  echo "leak-guard: FAILED" >&2
  exit 1
fi
echo "leak-guard: clean$([[ "$history" -eq 1 ]] && echo ", history included")"
