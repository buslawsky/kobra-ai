#!/usr/bin/env bash
set -euo pipefail
mkdir -p ./reports-copy
while IFS= read -r -d "" file; do cp -- "$file" ./reports-copy/; done < <(find ./reports -maxdepth 1 -type f -name "*.csv" -print0)

# Extended aggregation: list local candidate files without changing them.
list_candidates_6() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
