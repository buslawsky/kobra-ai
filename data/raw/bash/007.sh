#!/usr/bin/env bash
set -euo pipefail
url=http://127.0.0.1:8080/health
if curl --fail --silent --show-error --max-time 3 "$url" >/dev/null; then printf "Local service is healthy\n"; else printf "Local service failed\n" >&2; exit 1; fi
