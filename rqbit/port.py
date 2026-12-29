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


# USB Test 2. Configure once, before starting Tokio.
cli='crates/rqbit/src/main.rs'
lib='crates/librqbit/src/'
edit(cli, '    peer_limit: Option<usize>,', '''    peer_limit: Option<usize>,

    /// Total peer slots shared across torrents (incoming and outgoing).
    #[arg(long, default_value = "80")]
    global_peer_limit: std::num::NonZeroU16,

    /// UDP port for DHT. Omit to use the saved or automatic port.
    #[arg(long)]
    dht_port: Option<std::num::NonZeroU16>,

    /// Grow new download files to full length during initialization.
    #[arg(long)]
    preallocate: bool,''')
edit(cli, '    let opts = Opts::parse();', '''    let opts = Opts::parse();
    librqbit::configure_usb(opts.global_peer_limit.get(), opts.preallocate);''')
edit(cli,'            port: None,','            port: opts.dht_port.map(|p| p.get()),')
with open(lib+'lib.rs','a') as f:
    f.write("""
static USB_SLOTS: std::sync::OnceLock<std::sync::Arc<tokio::sync::Semaphore>> = std::sync::OnceLock::new();
static USB_PREALLOC: std::sync::OnceLock<bool> = std::sync::OnceLock::new();

pub fn configure_usb(limit: u16, preallocate: bool) {
    assert!(USB_SLOTS.set(std::sync::Arc::new(tokio::sync::Semaphore::new(limit as usize))).is_ok());
    assert!(USB_PREALLOC.set(preallocate).is_ok());
}
fn usb_slots() -> std::sync::Arc<tokio::sync::Semaphore> {
    USB_SLOTS.get_or_init(|| std::sync::Arc::new(tokio::sync::Semaphore::new(65535))).clone()
}
""")
edit(lib+'storage/filesystem/fs.rs','        Ok(f.lock_read()?.set_len(len)?)','''        let file = f.lock_read()?;
        // Never skip truncation of an oversized file. Preserve partial data.
        if !crate::USB_PREALLOC.get().copied().unwrap_or(true) && file.metadata()?.len() <= len {
            return Ok(());
        }
        Ok(file.set_len(len)?)''')
live=lib+'torrent_state/live/mod.rs'
edit(live,'permit: OwnedSemaphorePermit,','permit: (OwnedSemaphorePermit, OwnedSemaphorePermit),')
edit(live, '        let counters = match self.peers.states.entry(checked_peer.addr) {','''        let Ok(global) = crate::usb_slots().try_acquire_owned() else {
            return Ok(AddIncomingPeerResult::ConcurrencyLimitReached);
        };
        let permit = (permit, global);
        let counters = match self.peers.states.entry(checked_peer.addr) {''')
edit(live,'            let permit = state.peer_semaphore.clone().acquire_owned().await?;','''            let local = state.peer_semaphore.clone().acquire_owned().await?;
            let permit = (local, crate::usb_slots().acquire_owned().await?);''')
