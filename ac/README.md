# RT-AC1200GU Padavan 107 · rqbit 9.1.0

Test image for the original RT-AC1200GU v1 and the RT-AC57U v1 H/W A already using this Padavan target. Never flash the intermediate base image or a Xiaomi image. Back up NVRAM, /etc/storage and USB data before upgrading. Keep a working recovery image. Stop Transmission and Aria2 before upgrading. They are omitted from this build.

Under USB Application → Common Setting save a private writable drive, browse and save the folder. Apply other changes while stopped. Start opens the service on the LAN address (default WebUI 3030, peer 4240, DHT UDP 23378). Keep the management port private. Temporary passwords change on restart. Optional LAN bypass must be restricted to trusted devices.

Administration → Settings shows the Storage partition capacity, profile length, USB usage and session size. Settings and a single backup in /etc/storage/rqbit-native can contain credentials. Changes commit the router storage archive. Use the Padavan storage backup to keep a separate copy. USB sessions and logs live under .padavan-rqbit on the selected drive. Keep this directory private. Entware detection is read-only on external drives.

Built with the original 107 kernel and a smaller fragment cache. The workflow verifies the MI-R3G Dual v1.0.0 image digest before extracting only the static MIPS rqbit executable. See [rqbit license](https://github.com/karmantyu/padavan-mi-r3g-qbittorrent/releases/download/dual-v1.0.0/rqbit-LICENSE.txt) and [sources](https://github.com/karmantyu/padavan-mi-r3g-qbittorrent/tree/dual-v1.0.0/dual). Configuration writes and USB mounts are simulated in QEMU tests. Hardware validation is required.
