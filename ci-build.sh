#!/usr/bin/env bash
set -euo pipefail
variant=${1:?RT-N56U or RT-AC1200GU}
case "$variant" in RT-N56U|RT-AC1200GU) ;; *) exit 2;; esac
project=$(cd "$(dirname "$0")" && pwd)
cd "$project"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
base=$work/padavan
git init -q "$base"
rev=$(cat UPSTREAM)
git -C "$base" fetch --depth=1 https://github.com/andro0045/padavan-ng.git "$rev"
git -C "$base" checkout -q --detach FETCH_HEAD
test "$(git -C "$base" rev-parse HEAD)" = "$rev"
(
 cd "$work"
 curl --retry 3 -fLsS https://github.com/andro0045/padavan-ng/releases/download/release-2026.12.13_18.05.24/toolchain_uClibc-ng-1.0.60.tar.xz -o tc.xz
 echo '18ad6512f046fa344c510a3878bf26e002d2da1f36ed10caa06097db72651933  tc.xz' | sha256sum -c -
 tar xJf tc.xz -C "$base"
)
export KBUILD_BUILD_USER=build KBUILD_BUILD_HOST=padavan-linux
if [[ $variant == RT-N56U ]]; then
    tar xzf "$base/trunk/tools/mksquashfs_xz/squashfs-4.7.5.tar.gz" -C "$work"
    sq="$work/squashfs-tools-4.7.5/squashfs-tools"
    make -C "$sq" -j2 GZIP_SUPPORT=0 LZ4_SUPPORT=0 LZO_SUPPORT=0 ZSTD_SUPPORT=0 COMP_DEFAULT=xz XZ_SUPPORT=1 XZ_EXTENDED_OPTIONS=1 mksquashfs unsquashfs
    export PATH="$sq:$PATH"
fi
bash build.sh "$variant" "$base" "$base/toolchain/out" 2>&1 | tee "$work/log"
run=$(sed -n 's/^Work directory //p' "$work/log")
test -s "$run/$variant.rebuilt.trx"
mkdir -p dist
cp "$run/$variant.rebuilt.trx" "dist/${variant}_Padavan_cb4e232.trx"
cp "$run/source/trunk/.config" "dist/$variant.config"
cp "$run/source/trunk/linux-3.4.x/.config" "dist/$variant.kernel.config"
grep -x 'CONFIG_AMNEZIAWG=m' "dist/$variant.kernel.config"
(cd dist && sha256sum *.trx *.config > SHA256SUMS && sha256sum -c SHA256SUMS)
