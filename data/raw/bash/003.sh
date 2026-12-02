#!/usr/bin/env bash
set -euo pipefail
find ./work -type f -name "*.tmp" -mtime +7 -print
# Review the list before enabling deletion in a cleanup job.
