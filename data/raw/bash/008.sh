#!/usr/bin/env bash
set -euo pipefail
if [[ -d ./build ]]; then find ./build -maxdepth 1 -type f -printf "%f\n" | sort; else printf "Build directory missing\n" >&2; exit 1; fi
