#!/usr/bin/env bash
# Run only in a clean pinned trunk, via build.sh.
set -euo pipefail
packer=$(command -v mksquashfs)
[[ $packer == /* && $packer != *[[:space:]]* ]]
probe=$(mktemp -d)
trap 'rm -rf -- "$probe"' EXIT
mkdir "$probe/test"
echo ok > "$probe/test/data"
options=(-comp xz -b 1048576 -all-root -no-exports -noappend -nopad -no-xattrs -no-progress -processors 2 -mem 128M -Xe -Xlc 1 -Xlp 2 -tailends)
"$packer" "$probe/test" "$probe/fs" "${options[@]}"
unsquashfs -cat "$probe/fs" data | cmp - "$probe/test/data"
python3 - "$packer" "${options[@]}" <<'PY'
from pathlib import Path
import sys
def edit(path, old, new):
    p = Path(path)
    text = p.read_text()
    if text.count(old) != 1:
        raise SystemExit("Unexpected source layout in " + path)
    p.write_text(text.replace(old, new))
edit('vendors/Mediatek/Makefile',
     '$(TOOLS_DIR)/mksquashfs_xz/mksquashfs $(ROMFSDIR) $(RAMDISK) -all-root -no-exports -noappend -nopad -noI -no-xattrs',
     sys.argv[1]+' $(ROMFSDIR) $(RAMDISK) '+' '.join(sys.argv[2:]))
edit('libs/libssl/3.5/Makefile','SRC_NAME = openssl-3.5.9','SRC_NAME = openssl-3.5.10')
PY
file=openssl-3.5.10.tar.gz
dest=libs/libssl/3.5/$file
if [[ ! -f $dest ]]; then
    curl -fsSL --retry 2 -o "$dest" "https://github.com/openssl/openssl/releases/download/openssl-3.5.10/$file"
fi
echo "809c73022dfbda5dc7c6c6908cb838d59cbbace61c02f4e6b5cbf0b3c456ca03  $dest" | sha256sum -c -
