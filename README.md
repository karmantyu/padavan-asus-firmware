# ASUS RT-N56U and RT-AC1200GU with Padavan

[v1.3.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.3.0) · [Magyar telepítés](TELEPITES.md) · [Build guide](BUILD.md) · [Sources and notices](NOTICES.md)

**Padavan 3.4.4.0-107** · [e4f4800a1](https://github.com/andro0045/padavan-ng/tree/e4f4800a12eb670a75d42ff778671da9f91f885e) · OpenSSL 3.5.10

For routers already running Padavan with the matching target. Check the hardware revision before downloading.

| Hardware | Firmware | Bytes |
|---|---|---:|
| RT-N56U v1 | [RT-N56U_Padavan_107.trx](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/RT-N56U_Padavan_107.trx) | 7,870,972 |
| RT-AC1200GU v1 · RT-AC57U v1 H/W A¹ | [RT-AC1200GU_Padavan_107_rqbit.trx](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/RT-AC1200GU_Padavan_107_rqbit.trx) | 13,897,144 |

¹ Use the RT-AC1200GU file on **RT-AC57U v1 H/W A** only when it already runs the RT-AC1200GU Padavan target. Other revisions are outside this release.

The maintainer installed both images and reported normal operation. Individual services have not all been tested. Verify the selected file against [SHA256SUMS](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/SHA256SUMS) before flashing. Back up settings, internal storage and user data, and keep a recovery image available.

[Release notes](RELEASE.md) · [ASUS-Padavan-profiles.zip](https://github.com/karmantyu/padavan-asus-firmware/releases/download/v1.3.0/ASUS-Padavan-profiles.zip)

## Services present in the images

| Component | RT-N56U | RT-AC1200GU |
|---|---|---|
| OpenVPN, Dropbear SSH, Samba, U2EC, Zapret2 | Yes | Yes |
| LPRng, rqbit 9.1.0 | No | Yes |
| AmneziaWG | Yes | Yes |
| Shadowsocks local and redirect, original Zapret | No | Yes |
| OpenSSL reported by libcrypto | 3.5.10 | 3.5.10 |

Presence does not imply a service is running. Keep management interfaces on a trusted LAN.

## Upgrading an existing compatible Padavan installation

1. Stop Transmission and Aria2 on the AC model and back up USB data. Confirm the label, hardware revision and installed target. This guide covers an existing matching Padavan installation only. Stop if your device runs factory firmware or the target differs.
2. Save NVRAM and internal storage separately. Keep your previous working image and a device-specific recovery method available offline.
3. Download the matching TRX from **Releases → Assets**. Compare its SHA-256 with [SHA256SUMS](SHA256SUMS) using PowerShell `Get-FileHash -Algorithm SHA256 .\filename.trx` or Linux `sha256sum filename.trx`.
4. Connect by wired LAN. Under **Administration → Firmware Upgrade**, select the verified TRX. Stop if the firmware check rejects the file. Maintain power until the router has restarted.
5. Check LAN, both wireless bands and the services you use. Keep the backup until you have verified normal operation.

The AC firmware replaces Transmission and Aria2 with rqbit. [USB setup and storage](ac/README.md). Existing jobs require manual migration.
