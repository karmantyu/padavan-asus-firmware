#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in RT-AC1200GU|RT-N56U) model=$1;; *) echo "Choose RT-AC1200GU or RT-N56U" >&2; exit 2;; esac
here=$(cd "$(dirname "$0")" && pwd)
repo=$(realpath "${2:?Padavan checkout required}")
tc=$(realpath "${3:?toolchain/out required}")
test -x "$tc/bin/mipsel-linux-uclibc-gcc"
rev=$(cat "$here/UPSTREAM")
run=$(mktemp -d "$HOME/asus-build-XXXXXX")
echo "Work directory $run"
git -C "$repo" worktree add --detach "$run/source" "$rev"
cd "$run/source"
if [[ ! -e toolchain/out ]]; then ln -s "$tc" toolchain/out; fi
test "$(realpath toolchain/out)" = "$tc"
if [[ $model == RT-AC1200GU ]]; then
    git apply "$here/ac/manager.patch"
    python3 "$here/ac/prepare.py"
    "$tc/bin/mipsel-linux-uclibc-gcc" -std=gnu99 -Os -s -o "$run/qbt-folder" "$here/ac/qbt-folder.c"
fi
cd trunk
cp "$here/configs/$model.config" .config
die(){ echo "$*" >&2; exit 1; }
if [[ $model == RT-N56U ]]; then
    export KBUILD_BUILD_USER=build KBUILD_BUILD_HOST=padavan-linux
    export PADAVAN_LZMA="$PWD/tools/lzma/lzma"
    bash "$here/tools/prepare-n56u.sh"
fi
web=user/www/n56u_ribbon_fixed
logo=user/www/logo/padavan.png
test -s "$logo" || die "Hiányzik a Padavan-logó."
cp "$logo" "$web/bootstrap/img/padavan_logo.png"
css="$web/bootstrap/css/main.css"
sed -i '/background-image: url("\/bootstrap\/img\/padavan_logo.png");/c\    background: url("/bootstrap/img/padavan_logo.png") center center no-repeat;' "$css"
grep -Fq 'url("/bootstrap/img/padavan_logo.png")' "$css" || die "Ismeretlen logóhivatkozás."
bash build_firmware.sh 2>&1 | tee "$run/build.log"
shopt -s nullglob
images=(images/"$model"_*.trx)
test "${#images[@]}" -eq 1
test -s linux-3.4.x/.config
if grep -qx 'CONFIG_RALINK_MT7621_PLL900=y' linux-3.4.x/.config; then exit 1; fi
unsquashfs -cat images/ramdisk www/bootstrap/img/padavan_logo.png | cmp - "$logo"
python3 "$here/tools/$model.py" "${images[0]}" "$run/$model.rebuilt.trx"
