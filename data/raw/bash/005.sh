#!/usr/bin/env bash
set -euo pipefail
config=./config/local.env
if [[ ! -r "$config" ]]; then printf "Config unreadable\n" >&2; exit 1; fi
while IFS="=" read -r key value; do [[ -z "$key" || "$key" == \\#* ]] && continue; printf "%s is configured\n" "$key"; done < "$config"
