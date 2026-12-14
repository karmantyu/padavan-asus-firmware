# Sources and component notices

This community build uses the [Padavan-NG source tree](https://github.com/andro0045/padavan-ng/tree/8c547f908e68a2c9cd82f705966b0abc06b86136) at the revision in UPSTREAM. [Download the upstream snapshot](https://github.com/andro0045/padavan-ng/archive/8c547f908e68a2c9cd82f705966b0abc06b86136.tar.gz). See trunk/user, trunk/libs, trunk/linux-3.4.x and toolchain for package sources, patches, build rules and notices. Additional components fetched by the upstream build retain their own terms.

This repository supplies the [profiles](configs), [logo and build steps](build.sh), [image processing scripts](tools) and [instructions](BUILD.md). The GitHub-generated source archives cover this repository only.

[Selected license texts](LICENSES) include the upstream Padavan, Linux, BusyBox, Samba, Dropbear, OpenVPN, Shadowsocks and LPRng notices. See also [Transmission](https://github.com/transmission/transmission), [aria2](https://github.com/aria2/aria2), [OpenSSL](https://github.com/openssl/openssl) and [AmneziaWG](https://github.com/amnezia-vpn/amneziawg-linux-kernel). Refer to the versions packaged by the pinned tree for applicable licenses. OpenSSL 1.1.1 and 3.x have different terms.

Both images include [U2EC](https://github.com/andro0045/padavan-ng/tree/8c547f908e68a2c9cd82f705966b0abc06b86136/trunk/user/u2ec). Its testusb.c carries a GPL notice. The ASUSTeK copyright in usbsock.c does not identify a license for the whole component. Its redistribution terms remain unresolved. Vendor drivers and assets may have additional conditions. This index is not a full license audit.

## RT-N56U v1.1.0

The [OpenSSL 3.5.10 source](https://github.com/openssl/openssl/releases/download/openssl-3.5.10/openssl-3.5.10.tar.gz) replaces the OpenSSL version in the pinned 3.5 recipe. See [Apache License 2.0](LICENSES/Apache-2.0) and the [version and checksum change](tools/prepare-n56u.sh). The AmneziaWG module and wg tool are selected by the RT-N56U profile from the pinned Padavan tree. See the [build instructions](BUILD.md) for packaging changes.
