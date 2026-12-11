#!/usr/bin/env bash
# Fail if any commit in the range is not Patrick's (or a GitHub bot's) or carries AI credit.
set -euo pipefail
range="${1:-HEAD}"
status=0
while read -r sha; do
  author="$(git log -1 --format='%ae' "$sha")"
  case "$author" in
    53632177+patrickemoore@users.noreply.github.com | noreply@github.com | *[bot]@users.noreply.github.com) ;;
    *)
      echo "$sha: author $author is not allowed"
      status=1
      ;;
  esac
  if git log -1 --format='%B' "$sha" | grep -Eiq 'co-authored-by|claude-session|generated (with|by)|session_0'; then
    echo "$sha: message carries attribution"
    status=1
  fi
done < <(git rev-list "$range")
[ "$status" -eq 0 ] && echo "commits: ok"
exit "$status"
