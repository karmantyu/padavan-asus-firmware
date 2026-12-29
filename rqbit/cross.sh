#!/bin/bash
set -euo pipefail
export STAGING_DIR=$(dirname "$(dirname "$(find "$PWD"/openwrt-toolchain-* -name mipsel-openwrt-linux-musl-gcc | head -1)")")
ls "$STAGING_DIR/bin" | head -20
export PATH="$STAGING_DIR/bin:$PATH"
export CC_mipsel_unknown_linux_musl=mipsel-openwrt-linux-musl-gcc
export AR_mipsel_unknown_linux_musl=mipsel-openwrt-linux-musl-ar
export CARGO_TARGET_MIPSEL_UNKNOWN_LINUX_MUSL_LINKER=$CC_mipsel_unknown_linux_musl
# Rust musl requests -lunwind. Use the MT7621 toolchain's static GCC unwinder.
mkdir -p "$PWD/links"
echo 'GROUP ( -lgcc_eh -lgcc -lc )' > links/libunwind.a
export CARGO_TARGET_MIPSEL_UNKNOWN_LINUX_MUSL_RUSTFLAGS="-L native=$PWD/links -C link-self-contained=no -C target-feature=+crt-static -C relocation-model=static -C link-arg=-static -C link-arg=-latomic -C link-arg=-lgcc -C link-arg=-lc"
export CARGO_PROFILE_RELEASE_OPT_LEVEL=z CARGO_PROFILE_RELEASE_LTO=fat CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1 CARGO_PROFILE_RELEASE_STRIP=symbols CARGO_PROFILE_RELEASE_PANIC=abort
export CARGO_PROFILE_RELEASE_BUILD_OVERRIDE_OPT_LEVEL=0
$CC_mipsel_unknown_linux_musl --version
mkdir -p out
cd upstream
cargo +nightly build -Zbuild-std=std,panic_abort --target mipsel-unknown-linux-musl --release -p rqbit --no-default-features --features webui,rust-tls
cp target/mipsel-unknown-linux-musl/release/rqbit Cargo.lock LICENSE ../out/
cd ../out
file rqbit
readelf -hA rqbit | head -55
if readelf -l rqbit |grep INTERP; then exit 1; fi
mksquashfs rqbit ../rq.sq -comp xz -b 262144 -noI -noappend -all-root -no-exports -no-xattrs -nopad -no-progress
stat -c '%n %s' rqbit ../rq.sq | tee sizes
sha256sum rqbit > SHA256SUMS
