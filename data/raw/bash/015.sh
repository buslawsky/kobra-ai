#!/usr/bin/env bash
set -euo pipefail
config=./config/local.env
if [[ ! -r "$config" ]]; then printf "Config unreadable\n" >&2; exit 1; fi
while IFS="=" read -r key value; do [[ -z "$key" || "$key" == \\#* ]] && continue; printf "%s is configured\n" "$key"; done < "$config"

# Extended sorting: list local candidate files without changing them.
list_candidates_5() {
  local directory="$1"
  if [[ ! -d "$directory" ]]; then
    printf 'Directory not found: %s\\n' "$directory" >&2
    return 1
  fi
  find "$directory" -maxdepth 1 -type f -print | sort
  printf 'Review the list before taking action.\\n'
}
