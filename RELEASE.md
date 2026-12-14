# RT-N56U v1 · v1.1.0

For an existing ASUS RT-N56U v1 Padavan installation only. [Magyar telepítési útmutató](https://github.com/karmantyu/padavan-asus-firmware/blob/v1.1.0/TELEPITES.md)

- OpenSSL 3.5.10 replaces 1.1.1zh. Includes the OpenSSL CLI, AmneziaWG kernel module and wg utility.
- The 1 MiB XZ SquashFS image fits the 7,929,856-byte firmware partition with 86,780 bytes to spare.
- The maintainer installed and successfully ran the original build on RT-N56U. Individual services were not all tested. The repacked release received offline checks only.
- Removed host build paths and three NFS RPATH entries. The decompressed kernel differs only in two builder strings. Verified the header and data CRCs, filesystem inventory, modified ELF code sections and shared library dependencies.

**RT-N56U_Padavan_8c547f908_SSL3510_AWG.trx** · 7,843,076 bytes

SHA-256 `e23c55bf6f7bf5ee1b704a352a3a018ce08d4987d695627465ea8417e4e00660`

Back up settings and internal storage and keep a working recovery image before upgrading. For RT-AC1200GU see [v1.0.0](https://github.com/karmantyu/padavan-asus-firmware/releases/tag/v1.0.0).
