#!/usr/bin/env bash
set -euo pipefail
input=./data.txt
output=./nonempty-lines.txt
if [[ ! -f "$input" ]]; then printf "Input missing\n" >&2; exit 1; fi
awk "NF { print }" "$input" > "$output"
