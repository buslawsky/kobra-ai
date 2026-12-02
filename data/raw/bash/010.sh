#!/usr/bin/env bash
set -euo pipefail
count=$(find ./reports -maxdepth 1 -type f | wc -l)
printf "%s regular files in reports\n" "$count"
