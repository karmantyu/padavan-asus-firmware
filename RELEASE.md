# ASUS Padavan cb4e232 · RT-N56U v1 and RT-AC1200GU v1 · v1.2.0

Padavan 3.4.4.0-106 from [cb4e2323a](https://github.com/andro0045/padavan-ng/tree/cb4e2323a50cdffd55db78d872bec49142e60dfb). The maintainer installed both images and reported normal operation. Individual services have not all been tested.

- **RT-N56U v1** uses the RT-N56U image with 1 MiB XZ blocks. Size 7,849,368 bytes.
- **RT-AC1200GU v1** uses the RT-AC1200GU image with 256 KiB XZ blocks. Size 14,131,612 bytes. Tested on **RT-AC57U v1 H/W A** already running the RT-AC1200GU target. Other AC57U revisions are excluded.
- Both include OpenSSL 3.5.10 and AmneziaWG. Compared with v1.0.0, the AC image retains all 346 program directory entries, 127 kernel modules and 122 ASP pages. Larger SquashFS blocks account for the smaller image.
- The AC image was packaged offline from the compiled GitHub Actions output after adapting the cleanup step to Transmission's CMake build.

Upgrade only a matching Padavan installation. Back up settings, internal storage and user data, keep a recovery image available and use wired LAN. Verify the selected TRX before flashing.

[Magyar telepítés](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.2.0/TELEPITES.md) · [Sources and notices](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.2.0/NOTICES.md) · [Build guide](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.2.0/BUILD.md)

## SHA-256

```text
3665a1f6bb49f914e3bfc1897011215ed3d135d864870b092a794505251c4eeb  RT-AC1200GU_Padavan_cb4e232.trx
1112ac7efe3fce2e49e362324f1d742bc623df435047a52d1b75175717d655ca  RT-N56U_Padavan_cb4e232.trx
```
