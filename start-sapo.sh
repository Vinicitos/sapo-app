#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -f .env ]; then
  umask 077
  password=$(openssl rand -hex 32)
  printf 'MARIADB_USER=sapo\nMARIADB_PASSWORD=%s\nMARIADB_DATABASE=sapo\nMARIADB_ROOT_PASSWORD=%s\nCOOKIE_SECURE=false\nSAPO_WEB_PORT=5173\nSAPO_API_PORT=8000\n' "$password" "$(openssl rand -hex 32)" > .env
fi
docker compose up --build -d --wait
printf 'SAPO: http://localhost:%s\n' "$(sed -n 's/^SAPO_WEB_PORT=//p' .env)"
