# Build and verify

## Build both profiles

Run [ASUS Padavan candidate builds](https://github.com/karmantyu/padavan-asus-firmware/actions/workflows/asus.yml) manually on main, or install the workflow dependencies on Ubuntu 24.04 and run the following commands as an ordinary user from the project root.

```bash
bash ci-build.sh RT-N56U
bash ci-build.sh RT-AC1200GU
(cd dist && sha256sum -c RT-N56U-SHA256SUMS && sha256sum -c RT-AC1200GU-SHA256SUMS)
```

Start with an empty dist directory. The AC profile also covers the tested RT-AC57U v1 H/W A upgrade path. The wrapper downloads the pinned source and toolchain and retains the compiled worktree under your home directory.

## Using an existing checkout

Use a Linux build host with the [Padavan-NG sources](https://github.com/andro0045/padavan-ng/tree/cb4e2323a50cdffd55db78d872bec49142e60dfb), upstream build dependencies, a compatible built Padavan mipsel-linux-uclibc toolchain, Bash, Python 3, binutils and XZ-enabled squashfs-tools. The checkout must contain the commit in UPSTREAM. Run as an ordinary user from this repository. For RT-N56U prepare the extended XZ tools below first.

```bash
bash build.sh RT-N56U /path/to/padavan-ng /path/to/toolchain/out
bash build.sh RT-AC1200GU /path/to/padavan-ng /path/to/toolchain/out
```

Each invocation creates a separate detached worktree under the home directory, copies the selected config, installs the Padavan logo and applies the CSS edit. The original build used the upstream build_firmware.sh entry point. The wrapper retains the worktree and log for inspection. Use a neutral build and toolchain path. Inspect new outputs for host paths before sharing.

## RT-N56U v1.2.0

Install curl, fakeroot, the liblzma development files and Python 3.9 or later. In a separate [squashfs-tools 4.7.5](https://github.com/plougher/squashfs-tools) source checkout, enable extended XZ options before running build.sh in the same shell.

```bash
make -C squashfs-tools -j2 GZIP_SUPPORT=0 LZ4_SUPPORT=0 LZO_SUPPORT=0 ZSTD_SUPPORT=0 COMP_DEFAULT=xz XZ_SUPPORT=1 XZ_EXTENDED_OPTIONS=1 mksquashfs unsquashfs
export PATH="$PWD/squashfs-tools:$PATH"
```

The [preparation script](tools/prepare-n56u.sh) tests the packer, uses the upstream OpenSSL 3.5.10 recipe, verifies the source archive and selects 1 MiB blocks with -Xe -Xlc 1 -Xlp 2 -tailends. Compare the resulting kernel configuration with [the reference](configs/RT-N56U.kernel.config). Check CONFIG_AMNEZIAWG=m and the presence of amneziawg.ko and wg.

The RT-N56U postprocessor removes known host paths and NFS RPATH entries. It expects a neutral kernel builder string or a matching fixed-width field. Repacking the latter requires PADAVAN_LZMA pointing to the matching LZMA encoder (26.06 for this release). It checks the original compressed bytes before changing the two builder strings. The AC tool retains its original kernel payload.

Both tools check firmware size, header, CRC and filesystem contents. Stop on unexpected layouts. The [RT-N56U job](https://github.com/karmantyu/padavan-asus-firmware/actions/runs/51416635526/job/158874254761) built and packaged the image successfully. Build times, paths and toolchain differences can change hashes. SHA256SUMS covers the distributed TRX files.

## RT-AC1200GU v1.2.0

The AC build uses upstream 256 KiB blocks. The v1.2.0 AC TRX was finalized with tools/RT-AC1200GU.py and squashfs-tools 4.6.1 after the original packaging step failed. The corrected script checks for remaining runtime search paths. The [publication run](https://github.com/karmantyu/padavan-asus-firmware/actions/runs/51514926674) verified both final hashes. See [ci-build.sh](ci-build.sh) for input verification.
