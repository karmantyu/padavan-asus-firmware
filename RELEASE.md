# ASUS Padavan e4f4800 · RT-N56U v1 and RT-AC1200GU v1 · v1.3.0

Padavan 3.4.4.0-107 from [e4f4800a1](https://github.com/andro0045/padavan-ng/tree/e4f4800a12eb670a75d42ff778671da9f91f885e). The maintainer installed both images and reported normal operation. Individual services have not all been tested.

- **RT-N56U v1** uses the RT-N56U image with 1 MiB XZ blocks. Size 7,870,972 bytes.
- **RT-AC1200GU v1** uses the RT-AC1200GU image with 1 MiB XZ blocks. Size 13,897,144 bytes. Tested on **RT-AC57U v1 H/W A** already running the RT-AC1200GU target. Other AC57U revisions are excluded.
- Both include OpenSSL 3.5.10 and AmneziaWG. RT-N56U keeps its previous service profile.
- RT-AC1200GU replaces Transmission and Aria2 with rqbit 9.1.0 from MI-R3G Dual v1.0.0. Stop the old services and back up your USB data before upgrading. Existing jobs are not imported automatically.
- Under **USB Application → Common Setting**, save a writable drive and folder, apply the settings and start rqbit. The default LAN WebUI port is 3030. **Administration → Settings** provides storage usage and local settings backup. USB sessions and downloads need a separate backup.

Upgrade only a matching Padavan installation. Back up settings, internal storage and user data, keep a recovery image available and use wired LAN. Verify the selected TRX before flashing.

[Magyar telepítés](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.3.0/TELEPITES.md) · [Sources and notices](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.3.0/NOTICES.md) · [Build guide](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.3.0/BUILD.md)

## SHA-256

```text
fc2584eaf01a9d5cdc5bfb2bd113be0c1c1194d1deb96628207b1c7beaeff2c6  RT-AC1200GU_Padavan_107_rqbit.trx
2db4b1677163f9e7f1fc33172541db4a5f2709c1760ee32d9e89b4572cb054aa  RT-N56U_Padavan_107.trx
```
