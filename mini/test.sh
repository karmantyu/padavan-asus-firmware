#!/bin/bash
set -eu
cd out
qemu-mipsel ./rqbit --version
export HOME=$(mktemp -d)
mkdir "$HOME/download"
export RQBIT_HTTP_BASIC_AUTH_USERPASS="test:$(openssl rand -hex 12)"
qemu-mipsel ./rqbit "$HOME/download" > "$HOME/log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; tail -30 "$HOME/log"' EXIT
for n in {1..30}; do
  kill -0 "$pid"
  if curl -fsS -u "$RQBIT_HTTP_BASIC_AUTH_USERPASS" http://127.0.0.1:3030/web/ -o "$HOME/index"; then break; fi
  sleep 1
done
test "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:3030/torrents)" = 401
grep -i '<html' "$HOME/index"
curl -fsS -u "$RQBIT_HTTP_BASIC_AUTH_USERPASS" http://127.0.0.1:3030/web/assets/index.js -o "$HOME/index.js"
test -s "$HOME/index.js"
curl -fsS -u "$RQBIT_HTTP_BASIC_AUTH_USERPASS" http://127.0.0.1:3030/torrents
echo "QEMU WebUI OK" > smoke.txt
