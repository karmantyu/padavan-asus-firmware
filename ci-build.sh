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
 curl --retry 3 -fLsS https://github.com/andro0045/padavan-ng/releases/download/release-2026.12.28_10.41.53/toolchain_uClibc-ng-1.0.61.tar.xz -o tc.xz
 digest=$(curl -fsSL --retry 4 https://api.github.com/repos/andro0045/padavan-ng/releases/tags/release-2026.12.28_10.41.53 | jq -er '.assets[]|select(.name=="toolchain_uClibc-ng-1.0.61.tar.xz")|.digest')
 echo "$digest"
 echo "${digest#sha256:}  tc.xz"|sha256sum -c -
 tar tJf "$base/trunk/libs/libav/ffmpeg-4.4.9.tar.xz" | sed -n '1p'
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
if [[ $variant == RT-AC1200GU ]]; then cp "$run/qbt-folder" dist/; fi
cp "$run/$variant.rebuilt.trx" "dist/${variant}_Padavan_e4f4800.trx"
cp "$run/source/trunk/.config" "dist/$variant.config"
cp "$run/source/trunk/linux-3.4.x/.config" "dist/$variant.kernel.config"
grep -x 'CONFIG_AMNEZIAWG=m' "dist/$variant.kernel.config"
(cd dist && sha256sum * > SHA256SUMS && sha256sum -c SHA256SUMS)
