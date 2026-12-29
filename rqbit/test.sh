#!/bin/bash
set -eu
cd out
qemu-mipsel ./rqbit --version
export HOME=$(mktemp -d)
mkdir "$HOME/download"
qemu-mipsel ./rqbit --http-api-listen-addr 127.0.0.1:3030 --global-peer-limit 80 --dht-port 23378 --dht-bootstrap-addrs 127.0.0.1:16881 --disable-upnp-port-forward --disable-lsd server start --fastresume "$HOME/download" > "$HOME/log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; tail -30 "$HOME/log"' EXIT
for n in {1..30}; do
  kill -0 "$pid"
  if curl -fsS http://127.0.0.1:3030/web/ -o "$HOME/index"; then break; fi
  sleep 1
done
grep -i '<html' "$HOME/index"
curl -fsS http://127.0.0.1:3030/web/assets/index.js -o "$HOME/index.js"
test -s "$HOME/index.js"
curl -fsS http://127.0.0.1:3030/torrents
curl -fsS http://127.0.0.1:3030/dht/stats
echo "QEMU WebUI OK" > smoke.txt
