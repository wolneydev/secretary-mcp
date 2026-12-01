#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-/opt/secretary-mcp}"

if ! command -v docker >/dev/null 2>&1; then
  curl -fsSL https://get.docker.com | sh
fi

mkdir -p "$TARGET"

if command -v ufw >/dev/null 2>&1; then
  ufw allow 22/tcp
  ufw allow 80/tcp
  ufw allow 8000/tcp
fi

if [[ ! -f "$TARGET/.env" ]]; then
  if [[ -f "$TARGET/.env.example" ]]; then
    cp "$TARGET/.env.example" "$TARGET/.env"
  elif [[ -f .env.example ]]; then
    cp .env.example "$TARGET/.env"
  else
    printf 'PARENT_HASH=troque-este-valor\n' >"$TARGET/.env"
  fi
  echo "Created $TARGET/.env. Edit PARENT_HASH before the first deploy."
else
  echo "Kept existing $TARGET/.env."
fi
