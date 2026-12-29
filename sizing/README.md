# rqbit 9.1.0 · AC57U v1 H/W A sizing experiment

For the RT-AC1200GU Padavan target only. The test images replace Transmission and Aria2 (including their UIs) with one executable at /usr/bin/rqbit. Manual launch only. No Padavan control panel or autostart. No physical router test yet.

| Component | GitHub Actions | Artifact folder for reproduction |
|---|---|---|
| Padavan cb4e232 without both clients | [baseline](https://github.com/karmantyu/padavan-asus-firmware/actions/runs/52416632682) | baseline |
| rqbit CLI + server | [CLI](https://github.com/karmantyu/padavan-asus-firmware/actions/runs/52417701443) | cli |
| Minimal server with the same WebUI | [mini](https://github.com/karmantyu/padavan-asus-firmware/actions/runs/52417701501) | mini |

Both builds target static MIPS32r2 LE soft float with musl. [Upstream](https://github.com/ikatson/rqbit/tree/4309d38769ef93f6ee4f01a1ab147009a197fa8f) is adapted for portable 64-bit counters, ring TLS and the GCC unwinder. No PostgreSQL or Prometheus. The smaller build uses our own entry point with JSON persistence, IPv4, TCP listener on 4240, 12 peers per torrent, one concurrent initialization, no DHT or LAN discovery. It requires a pre-existing absolute download directory. Use a private writable HOME and SSL_CERT_FILE=/etc/ca-certificates.crt if present. Treat the binary as experimental and test on external storage before installing firmware.

## Reproduce the measurements

Unpack the original artifacts in the folders above at the repository root. Verify each SHA256SUMS in its directory. Run python3 sizing/pack.py as a normal user with squashfs-tools 4.6.1. For the control measurement save the official [v1.2.0 image](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.2.0/RT-AC1200GU_Padavan_cb4e232.trx) as released.trx and run python3 sizing/pack.py --keep. Input hashes pin these measurements to the original build runs. New builds need their own validated hashes. No flash writes occur.

| Firmware | Size in bytes | Space remaining under 16,187,392 |
|---|---:|---:|
| Clean baseline | 12,356,806 | 3,830,586 |
| Clean + CLI | 14,743,527 | 1,443,865 |
| Clean + mini | 14,255,963 | 1,931,429 |
| v1.2.0 + CLI | 16,518,317 | −330,925 |
| v1.2.0 + mini | 16,030,753 | 156,639 |

With qemu-mipsel installed, bash sizing/smoke.sh cli and bash sizing/smoke.sh mini exercise authentication, a local test torrent and file streaming. This does not establish compatibility with the router's 3.4 kernel, memory under load, or network throughput.
