#!/usr/bin/env bash
set -euo pipefail
source_dir=./reports
destination=./archive
mkdir -p -- "$destination"
tar -czf "$destination/reports.tar.gz" -C "$source_dir" .
printf "Archive saved\n"
