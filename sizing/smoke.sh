#!/bin/bash
set -euo pipefail
export HOME=$(mktemp -d)
mkdir "$HOME/download"
export RQBIT_HTTP_BASIC_AUTH_USERPASS="probe:$(openssl rand -hex 16)"
url=http://127.0.0.1:3030
authcurl() { curl --max-time 10 -fsS -u "$RQBIT_HTTP_BASIC_AUTH_USERPASS" "$@"; }
python3 - "$HOME" <<'PY'
from pathlib import Path
import sys,hashlib
root=Path(sys.argv[1])
b=b'router test data'*1024
assert len(b)==16384
(root/'download/test.bin').write_bytes(b)
(root/'test.torrent').write_bytes(b'd4:infod6:lengthi16384e4:name8:test.bin12:piece lengthi16384e6:pieces20:'+hashlib.sha1(b).digest()+b'7:privatei1eee')
PY
case "$1" in
 cli) set -- cli --disable-dht --disable-lsd --disable-trackers --disable-upnp-port-forward --peer-limit 12 --concurrent-init-limit 1 --http-api-listen-addr 127.0.0.1:3030 server start ;;
 mini) set -- mini ;;
esac
variant=$1
shift
chmod +x "$variant/rqbit"
qemu-mipsel "$variant/rqbit" "$@" "$HOME/download" > "$HOME/log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; tail -30 "$HOME/log"' EXIT
for n in {1..30}; do
  kill -0 "$pid"
  if authcurl "$url/web/" -o "$HOME/index"; then break; fi
  sleep 1
done
grep -qi '<html' "$HOME/index"
test "$(curl -s -o /dev/null -w '%{http_code}' "$url/torrents")" = 401
authcurl --data-binary @"$HOME/test.torrent" "$url/torrents?overwrite=true" > "$HOME/response"
id=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["id"])' "$HOME/response")
authcurl "$url/torrents" | grep -q 'test.bin'
authcurl "$url/torrents/$id/stream/0" -o "$HOME/readback"
cmp "$HOME/readback" "$HOME/download/test.bin"
echo "$variant passed authenticated WebUI and local file roundtrip"
