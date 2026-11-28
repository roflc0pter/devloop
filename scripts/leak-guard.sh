#!/usr/bin/env bash
# Fails when any tracked file or file path contains a denylisted term.
# With --history it also checks every commit on every branch: added or removed content, changed paths,
# commit messages, author and committer emails, and annotated tags (name, message, tagger email).
# Names are not checked: the author name is public on purpose and may share a word with a denylisted email.
# The denylist never lives in the repo: CI reads the LEAK_DENYLIST secret, locally .leak-denylist (gitignored).
# One term per line, matched case-insensitively. Blank lines are skipped. There are no comments: a line
# starting with # is a term too, so channel names can be listed.
# Binary files are scanned too (-a), so plain-text metadata such as PNG tEXt chunks or EXIF fields is caught.
# Matches are reported as file:line, denylist entry number or commit or tag object hash only, so the term itself
# never appears in a log. A content hit in a file whose path contains the term shows the entry number instead of the path.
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

# Prints the hashes from "<RS>commit <hash>" header lines whose following lines contain $TERM_TO_FIND.
# The record separator (0x1e) keeps a message line that starts with "commit " from passing as a header.
commits_matching() {
  awk 'BEGIN { t = tolower(ENVIRON["TERM_TO_FIND"]); hdr = sprintf("%ccommit ", 30) }
       index($0, hdr) == 1 { h = $2; next }
       index(tolower($0), t) { print h }'
}

if [[ "$history" -eq 1 ]]; then
  path_log="$(git log --all --format='%x1ecommit %h' --name-only)"
  identity_log="$(git log --all --format='%x1ecommit %h%n%ae%n%ce')"
  tag_log="$(git for-each-ref refs/tags --format='%1ecommit %(objectname:short)%0a%(refname:short)%0a%(taggeremail)%0a%(contents)')"
fi

found=0
entry=0
while IFS= read -r term; do
  term="$(printf '%s' "$term" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
  [[ -z "$term" ]] && continue
  entry=$((entry + 1))
  hits="$(git ls-files -z | xargs -0 grep -a -H -n -i -F -- "$term" 2>/dev/null | LC_ALL=C cut -d: -f1,2 \
          | TERM_TO_FIND="$term" ENTRY="$entry" awk -F: 'BEGIN { t = tolower(ENVIRON["TERM_TO_FIND"]) }
              { n = $NF; f = substr($0, 1, length($0) - length(n) - 1)
                if (index(tolower(f), t)) f = "<path matching entry " ENVIRON["ENTRY"] ">"
                print f ":" n }' || true)"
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
                 printf '%s\n' "$identity_log" | TERM_TO_FIND="$term" commits_matching
                 printf '%s\n' "$tag_log" | TERM_TO_FIND="$term" commits_matching) | sort -u | tr '\n' ' ' )"
    if [[ -n "${commits// /}" ]]; then
      found=1
      echo "leak-guard: denylisted term in history (content, paths, message, identity or tag), commits or tags: $commits"
    fi
  fi
done <<< "$list"

if [[ "$found" -ne 0 ]]; then
  echo "leak-guard: FAILED" >&2
  exit 1
fi
echo "leak-guard: clean$([[ "$history" -eq 1 ]] && echo ", history included")"
