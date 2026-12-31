# Sources and component notices

This community build uses the [Padavan-NG source tree](https://github.com/andro0045/padavan-ng/tree/e4f4800a12eb670a75d42ff778671da9f91f885e) at the revision in UPSTREAM. [Download the upstream snapshot](https://github.com/andro0045/padavan-ng/archive/e4f4800a12eb670a75d42ff778671da9f91f885e.tar.gz). See trunk/user, trunk/libs, trunk/linux-3.4.x and toolchain for package sources, patches, build rules and notices. Additional components fetched by the upstream build retain their own terms.

This repository supplies the [profiles](configs), [logo and build steps](build.sh), [image processing scripts](tools) and [instructions](BUILD.md). The GitHub-generated source archives cover this repository only.

[Selected license texts](LICENSES) include the upstream Padavan, Linux, BusyBox, Samba, Dropbear, OpenVPN, Shadowsocks and LPRng notices. See also [OpenSSL](https://github.com/openssl/openssl) and [AmneziaWG](https://github.com/amnezia-vpn/amneziawg-linux-kernel). Refer to the versions packaged by the pinned tree for applicable licenses. OpenSSL 1.1.1 and 3.x have different terms.

Both images include [U2EC](https://github.com/andro0045/padavan-ng/tree/e4f4800a12eb670a75d42ff778671da9f91f885e/trunk/user/u2ec). Its testusb.c carries a GPL notice. The ASUSTeK copyright in usbsock.c does not identify a license for the whole component. Its redistribution terms remain unresolved. Vendor drivers and assets may have additional conditions. This index is not a full license audit.

## ASUS v1.3.0

The [OpenSSL 3.5.10 source](https://github.com/openssl/openssl/releases/download/openssl-3.5.10/openssl-3.5.10.tar.gz) is included in the pinned 3.5 recipe. See [Apache License 2.0](LICENSES/Apache-2.0) and the [source archive check](tools/prepare-n56u.sh). The AmneziaWG module and wg tool are selected by both profiles from the pinned Padavan tree. See the [build instructions](BUILD.md) for packaging changes.


The AC image includes [rqbit 9.1.0](https://github.com/ikatson/rqbit) from [Dual v1.0.0](https://github.com/karmantyu/padavan-mi-r3g-qbittorrent/tree/dual-v1.0.0/dual). [Client workflow and build flags](https://github.com/karmantyu/padavan-mi-r3g-qbittorrent/blob/dual-v1.0.0/.github/workflows/mi-rc7-client.yml) · [License](https://github.com/karmantyu/padavan-mi-r3g-qbittorrent/releases/download/dual-v1.0.0/rqbit-LICENSE.txt).
