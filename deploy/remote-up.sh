#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f .env ]]; then
  echo "Missing .env. Run deploy/bootstrap.sh on the VPS and set PARENT_HASH." >&2
  exit 1
fi

docker compose up -d --build
