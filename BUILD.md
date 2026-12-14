# Build and verify

Use a Linux build host with the [Padavan-NG sources](https://github.com/andro0045/padavan-ng/tree/8c547f908e68a2c9cd82f705966b0abc06b86136), upstream build dependencies, a compatible built Padavan mipsel-linux-uclibc toolchain, Bash, Python 3, binutils and XZ-enabled squashfs-tools. The checkout must contain the commit in UPSTREAM. Run as an ordinary user from this repository.

```bash
bash build.sh RT-N56U /path/to/padavan-ng /path/to/toolchain/out
bash build.sh RT-AC1200GU /path/to/padavan-ng /path/to/toolchain/out
```

Each invocation creates a separate detached worktree under the home directory, copies the selected config, installs the Padavan logo and applies the CSS edit. The original build used the upstream build_firmware.sh entry point. The wrapper retains the worktree and log for inspection. Use a neutral build and toolchain path. Inspect new outputs for host paths before sharing.

The Python tools target the two specific original layouts. They replace known build path prefixes, remove host-only RPATH entries, preserve the kernel payload, repack the root filesystem and verify header, CRC, size and unpacked contents. A different kernel size or ELF layout can fail validation. Review differences instead of bypassing these checks.

The tools reproduced both published images from the corresponding original TRX files. A fresh end-to-end build with this consolidated wrapper has not been verified. Timestamps, toolchains and paths can change the resulting hashes. Use SHA256SUMS only for the distributed files.
