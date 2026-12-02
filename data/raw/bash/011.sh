#!/usr/bin/env bash
set -euo pipefail
source_dir=./reports
destination=./archive
mkdir -p -- "$destination"
tar -czf "$destination/reports.tar.gz" -C "$source_dir" .
printf "Archive saved\n"

# Extended validation: list local candidate files without changing them.
list_candidates_1() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
