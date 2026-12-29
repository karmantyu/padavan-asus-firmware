use anyhow::{ensure, Context, Result};
use librqbit::{Api, ListenerOptions, Session, SessionOptions, SessionPersistenceConfig, http_api::{HttpApi, HttpApiOptions}};
use librqbit_dualstack_sockets::TcpListener;
use std::{env,net::SocketAddr,path::PathBuf};
fn main() -> Result<()> {
    rustls::crypto::ring::default_provider().install_default().expect("TLS provider");
    if env::args().nth(1).as_deref()==Some("--version") {
        println!("rqbit-router {}",librqbit::version()); return Ok(());
    }
    tokio::runtime::Builder::new_multi_thread().worker_threads(2).max_blocking_threads(6).enable_all().build()?.block_on(serve())
}
async fn serve() -> Result<()> {
    let dir=PathBuf::from(env::args_os().nth(1).context("usage: rqbit DOWNLOAD_DIR")?);
    ensure!(dir.is_absolute() && dir.is_dir(),"need an existing absolute directory");
    let addr: SocketAddr=env::var("RQBIT_WEB").unwrap_or_else(|_|"127.0.0.1:3030".into()).parse()?;
    let basic_auth=match env::var("RQBIT_HTTP_BASIC_AUTH_USERPASS") {
        Ok(pair) => {
            let (user,pass)=pair.split_once(':').context("expected user:password")?;
            ensure!(!user.is_empty() && !pass.is_empty(),"empty credentials");
            Some((user.to_owned(),pass.to_owned()))
        },
        Err(_) => { ensure!(addr.ip().is_loopback(),"set credentials before listening on LAN"); None }
    };
    let socket=TcpListener::bind_tcp(addr, Default::default())?;
    let session=Session::new_with_opts(dir,SessionOptions{
        persistence:Some(SessionPersistenceConfig::Json{folder:None}),
        dht:None,disable_local_service_discovery:true,ipv4_only:true,
        listen:Some(ListenerOptions{listen_addr:"0.0.0.0:4240".parse()?,ipv4_only:true,..Default::default()}),
        concurrent_init_limit:Some(1),peer_limit:Some(12),runtime_worker_threads:Some(6),
        ..Default::default()
    }).await?;
    let server=HttpApi::new(Api::new(session.clone(),None,None),Some(HttpApiOptions{basic_auth,..Default::default()}));
    let mut term=tokio::signal::unix::signal(tokio::signal::unix::SignalKind::terminate())?;
    let result=tokio::select!{
        result=server.make_http_api_and_run(socket,None)=>result,
        _=term.recv()=>Ok(()),
        _=tokio::signal::ctrl_c()=>Ok(()),
    };
    session.stop().await;
    result
}
