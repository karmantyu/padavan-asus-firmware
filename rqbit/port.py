from pathlib import Path
import re
def edit(path, old, new):
    p=Path(path)
    s=p.read_text()
    assert old in s, (path, old)
    p.write_text(s.replace(old,new))
def dep(crate,line):
    if crate=='librqbit-utp-0.7.0':
        with open(crate+'/Cargo.toml','a') as f: f.write('\n[dependencies]\n'+line+'\n')
        return
    edit(crate+'/Cargo.toml','[dependencies]\n','[dependencies]\n'+line+'\n')
utp='librqbit-utp-0.7.0'
edit('Cargo.toml','librqbit-utp = "0.7"','librqbit-utp = { path = "'+utp+'" }')
for c in [utp,'crates/librqbit','crates/librqbit_lsd','crates/librqbit_core','crates/upnp-serve']:
    dep(c,'portable-atomic = { version = "1", features = ["fallback"] }')
    for f in Path(c,'src').rglob('*.rs'):
        s=f.read_text()
        if 'AtomicU64' not in s: continue
        s=s.replace('std::sync::atomic::AtomicU64','portable_atomic::AtomicU64')
        if 'AtomicU64,' in s and re.search(r'atomic::\{[^}]*AtomicU64,',s):
            s=re.sub(r'(atomic::\{[^}]*?)AtomicU64, ?',r'\1',s)
            s+='\nuse portable_atomic::AtomicU64;\n'
        f.write_text(s)
# Use the ring provider on architectures unsupported by AWS-LC.
edit('crates/sha1w/Cargo.toml','aws-lc-rs = { workspace = true','aws-lc-rs = { package = "ring", version = "0.17"')
edit('crates/librqbit/Cargo.toml','reqwest/rustls"', 'reqwest/rustls-no-provider"')
dep('crates/rqbit','rustls = { version = "0.23", default-features = false, features = ["ring","std","tls12"] }')
edit('crates/rqbit/src/main.rs','fn main() -> anyhow::Result<()> {','fn main() -> anyhow::Result<()> {\n    rustls::crypto::ring::default_provider().install_default().expect("TLS provider");')
