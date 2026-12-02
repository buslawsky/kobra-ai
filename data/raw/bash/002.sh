#!/usr/bin/env bash
set -euo pipefail
log_file=./application.log
if [[ ! -f "$log_file" ]]; then printf "Log missing\n" >&2; exit 1; fi
tail -n 50 -- "$log_file"
