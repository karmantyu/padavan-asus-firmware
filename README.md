# Padavan for ASUS RT-N56U v1 and RT-AC1200GU v1

[RT-N56U v1.1.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.1.0) · [RT-AC1200GU v1.0.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.0.0) · [SHA-256](SHA256SUMS) · [Magyar telepítési útmutató](TELEPITES.md) · [Build guide](BUILD.md) · [Sources and notices](NOTICES.md)

Community firmware based on Padavan-NG 8c547f908 with the Padavan logo. Choose **one** image for your hardware. RT-N56U v1.1.0 uses 1 MiB XZ blocks. The RT-AC1200GU image remains at v1.0.0 with 128 KiB blocks.

| Hardware | Release file | Bytes | Test status |
|---|---|---:|---|
| RT-N56U v1 | RT-N56U_Padavan_8c547f908_SSL3510_AWG.trx | 7,843,076 | Original build tested on RT-N56U v1. Sanitized image verified offline. |
| RT-AC1200GU v1 | RT-AC1200GU_Padavan_8c547f908.trx | 14,540,828 | Native build target |
| RT-AC57U v1, H/W A | Same RT-AC1200GU file | 14,540,828 | Installed and working on the maintainer's H/W A unit previously running the same Padavan target |

The RT-AC57U result applies to that hardware revision and upgrade path only. Other revisions are outside this release. Individual features have not all been tested.

## Services present in the images

| Component | RT-N56U | RT-AC1200GU |
|---|---|---|
| OpenVPN, Dropbear SSH, Samba, U2EC, Zapret2 | Yes | Yes |
| LPRng, Transmission, Aria2 | No | Yes |
| AmneziaWG | Yes | Yes |
| Shadowsocks local and redirect, original Zapret | No | Yes |
| OpenSSL reported by libcrypto | 3.5.10 | 3.5.9 |

Presence does not imply a service is running. Keep management interfaces on a trusted LAN.

## Upgrading an existing compatible Padavan installation

1. Confirm the label, hardware revision and installed target. This guide covers an existing matching Padavan installation only. Stop if your device runs factory firmware or the target differs.
2. Save NVRAM and internal storage separately. Keep your previous working image and a device-specific recovery method available offline.
3. Download the matching TRX from **Releases → Assets**. Compare its SHA-256 with [SHA256SUMS](SHA256SUMS) using PowerShell `Get-FileHash -Algorithm SHA256 .\filename.trx` or Linux `sha256sum filename.trx`.
4. Connect by wired LAN. Under **Administration → Firmware Upgrade**, select the verified TRX. Stop if the firmware check rejects the file. Maintain power until the router has restarted.
5. Check LAN, both wireless bands and the services you use. Keep the backup until you have verified normal operation.

See the [RT-N56U release notes](RELEASE.md) for the exact changes after hardware testing. The repository contains build profiles and packaging tools. Firmware downloads are under Releases.
