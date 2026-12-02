#!/usr/bin/env bash
set -euo pipefail
# Read-only report for a local CSV file.
input=./tasks.csv
if [[ ! -r "$input" ]]; then printf 'Cannot read CSV: %s\n' "$input" >&2; exit 1; fi
line_count=$(awk 'END { print NR }' "$input")
if (( line_count == 0 )); then printf 'The file is empty.\n'; exit 0; fi
header=$(head -n 1 -- "$input"); data_rows=$((line_count - 1))
printf 'File: %s\nHeader: %s\nData rows: %d\n' "$input" "$header" "$data_rows"
if [[ "$header" != "title,priority,done" ]]; then printf 'Unexpected CSV header.\n' >&2; exit 2; fi
awk -F, 'NR > 1 && NF != 3 { printf "Malformed row: %d\n", NR; bad = 1 } END { if (bad) exit 1; print "All rows have three columns." }' "$input"
