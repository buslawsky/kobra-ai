#!/usr/bin/env bash
set -euo pipefail
find ./work -type f -name "*.tmp" -mtime +7 -print
# Review the list before enabling deletion in a cleanup job.

# Extended pagination: list local candidate files without changing them.
list_candidates_3() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
