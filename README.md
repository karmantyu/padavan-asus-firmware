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

[Release assets](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.2.0)

## Services present in the images


| Component | RT-N56U | RT-AC1200GU |
|---|---|---|
| OpenVPN, Dropbear SSH, Samba, U2EC, Zapret2 | Yes | Yes |
| LPRng, Transmission, Aria2 | No | Yes |
| AmneziaWG | Yes | Yes |
| Shadowsocks local and redirect, original Zapret | No | Yes |
| OpenSSL reported by libcrypto | 3.5.10 | 3.5.10 |

Presence does not imply a service is running. Keep management interfaces on a trusted LAN.

## Upgrading an existing compatible Padavan installation

1. Confirm the label, hardware revision and installed target. This guide covers an existing matching Padavan installation only. Stop if your device runs factory firmware or the target differs.
2. Save NVRAM and internal storage separately. Keep your previous working image and a device-specific recovery method available offline.
3. Download the matching TRX from **Releases → Assets**. Compare its SHA-256 with [SHA256SUMS](SHA256SUMS) using PowerShell `Get-FileHash -Algorithm SHA256 .\filename.trx` or Linux `sha256sum filename.trx`.
4. Connect by wired LAN. Under **Administration → Firmware Upgrade**, select the verified TRX. Stop if the firmware check rejects the file. Maintain power until the router has restarted.
5. Check LAN, both wireless bands and the services you use. Keep the backup until you have verified normal operation.

See the [RT-N56U release notes](RELEASE.md) for the exact changes after hardware testing. The repository contains build profiles and packaging tools. Firmware downloads are under Releases.
