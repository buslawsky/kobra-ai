#!/usr/bin/env bash
set -euo pipefail
find . -type f -not -path "./.git/*" -print0 | sort -z | xargs -0 sha256sum > checksums.txt
printf "Checksums saved\n"

# Extended file handling: list local candidate files without changing them.
list_candidates_4() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
