#!/usr/bin/env bash
set -euo pipefail
mkdir -p ./reports-copy
while IFS= read -r -d "" file; do cp -- "$file" ./reports-copy/; done < <(find ./reports -maxdepth 1 -type f -name "*.csv" -print0)
