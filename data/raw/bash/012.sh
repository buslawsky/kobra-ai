#!/usr/bin/env bash
set -euo pipefail
log_file=./application.log
if [[ ! -f "$log_file" ]]; then printf "Log missing\n" >&2; exit 1; fi
tail -n 50 -- "$log_file"

# Extended reporting: list local candidate files without changing them.
list_candidates_2() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
