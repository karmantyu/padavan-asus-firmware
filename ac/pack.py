from pathlib import Path
import runpy, os, struct, subprocess as sp, zlib, hashlib, shutil
lib=runpy.run_path('tools/RT-AC1200GU.py')
inventory=lib['inventory']
image=next(Path('base').glob('*.trx')).read_bytes()
fs=lib['check'](image)
offset=len(image)-len(fs)
root=Path('optroot')
Path('in.sq').write_bytes(fs)
lib['unpack'](Path('in.sq'),root)
orig=inventory(root)
assert 'CONFIG_SQUASHFS_FRAGMENT_CACHE_SIZE=3' in Path('base/RT-AC1200GU.kernel.config').read_text()
assert b'/usr/bin/rq-manager.sh' in (root/'usr/sbin/httpd').read_bytes()
assert any(b'/usr/bin/rq-manager.sh' in p.read_bytes() for p in (root/'sbin').iterdir() if not p.is_symlink() and p.is_file())
assert not any(k.endswith(('/aria2c','/transmission-daemon','/transmission-remote')) for k in orig)
for name in ['bin/busybox','usr/bin/curl','usr/bin/openssl','etc_ro/ca-certificates.crt','sbin/mtd_storage.sh']:
    assert name in orig,name
print('Base bytes',len(image),'kernel offset',offset,'entries',len(orig),flush=True)
files={'usr/bin/rqbit':'client/rqbit','usr/bin/qbt-folder':'base/qbt-folder','usr/bin/rq-manager.sh':'ac/rq-manager.sh','usr/bin/drive-lib.sh':'ac/drive-lib.sh','www/storage3.js':'ac/storage.js','www/rq-manager.js':'ac/rq-manager.js'}
for dest,src in files.items():
    assert dest not in orig
    shutil.copyfile(src,root/dest)
    (root/dest).chmod(0o755 if dest.startswith('usr/bin/') else 0o644)
    stamp=orig[str(Path(dest).parent)][1]
    os.utime(root/dest,(stamp,stamp))
def add(p,i,data):
    b=p.read_bytes()
    p.write_bytes(b[:i]+data+b[i:])
www=root/'www'
a=www/'Advanced_AiDisk_others.asp'
b=a.read_bytes()
pos=b.rindex(b'<table',0,b.index(b'onclick="applyRule();'))
add(a,pos,Path('ac/panel.html').read_bytes())
needle=b'if(validForm()){'
assert a.read_bytes().count(needle)==1
add(a,a.read_bytes().index(needle)+len(needle),Path('ac/apply.js').read_bytes())
p=www/'Advanced_SettingBackup_Content.asp'
b=p.read_bytes()
add(p,b.rindex(b'<table',0,b.index(b'id="tbl_rwfs"')),Path('ac/storage.html').read_bytes())
for n in [a,p,www,root/'usr/bin']:
    stamp=orig[str(n.relative_to(root))][1]
    os.utime(n,(stamp,stamp))
new=inventory(root)
assert new.keys()-orig.keys()==files.keys() and not orig.keys()-new.keys()
assert {k for k in orig if new[k]!=orig[k]}=={'www/'+a.name,'www/'+p.name}
env=dict(os.environ,LD_PRELOAD=str(Path('xz-size.so').resolve()))
sp.run(['mksquashfs',root,'out.sq','-comp','xz','-b','1048576','-all-root','-noappend','-no-exports','-no-progress','-no-xattrs','-nopad','-processors','3','-mkfs-time',str(struct.unpack_from('<I',fs,8)[0])],env=env,check=True)
lib['unpack'](Path('out.sq'),Path('verify'))
assert inventory(Path('verify'))==new
raw=Path('out.sq').read_bytes()
assert struct.unpack_from('<I',raw,12)[0]==1048576 and struct.unpack_from('<H',raw,20)[0]==4
result=bytearray(image[:offset])+raw+bytes(-len(raw)%4)
struct.pack_into('>II',result,4,0,struct.unpack_from('>I',image,8)[0])
struct.pack_into('>I',result,12,len(result)-64)
struct.pack_into('>I',result,24,zlib.crc32(result[64:]))
struct.pack_into('>I',result,4,zlib.crc32(result[:64]))
print('Final bytes',len(result),'remaining',lib['LIMIT']-len(result),flush=True)
assert len(result)<=lib['LIMIT'] and image[64:offset]==result[64:offset]
assert zlib.crc32(result[:4]+bytes(4)+result[8:64])==struct.unpack_from('>I',result,4)[0]
assert zlib.crc32(result[64:])==struct.unpack_from('>I',result,24)[0]
Path('dist').mkdir()
Path('dist/RT-AC1200GU_Padavan_107_rqbit.trx').write_bytes(result)
Path('dist/manifest.txt').write_text(''.join(f'{v[2]}  {k}\n' for k,v in sorted(new.items()) if isinstance(v[2],str) and len(v[2])==64))
