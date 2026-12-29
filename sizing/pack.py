"""Repack the clean no-client baseline and verify the full rootfs after adding one executable."""
import sys, hashlib, os, runpy, shutil, struct, subprocess as sp, tempfile, zlib
from pathlib import Path
ac=runpy.run_path("tools/RT-AC1200GU.py")
check,inventory,unpack=map(ac.get,("check","inventory","unpack"))
compare="--keep" in sys.argv
image=Path("released.trx").read_bytes() if compare else next(Path("baseline").glob("*.trx")).read_bytes()
assert hashlib.sha256(image).hexdigest()==("3665a1f6bb49f914e3bfc1897011215ed3d135d864870b092a794505251c4eeb" if compare else "8dfbd3e6131b96dcd6ea23d7889cc6ec5a7fb01da03c72d03beec7dcaf685de2")
fs=check(image)
off=len(image)-len(fs)
limit=ac["LIMIT"]
dest=Path("keep" if compare else "result")
dest.mkdir(exist_ok=True)
report=[]
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    (d/"fs").write_bytes(fs)
    root=d/"root"
    unpack(d/"fs",root)
    original=inventory(root)
    for suffix in ("/aria2c","/transmission-daemon"):
        assert any(n.endswith(suffix) for n in original)==compare
    assert "usr/bin/rqbit" not in original
    app=root/"usr/bin/rqbit"
    stamp=struct.unpack_from("<I",fs,8)[0]
    for v in ("base","cli","mini"):
        if v!="base":
            assert hashlib.sha256((Path(v)/"rqbit").read_bytes()).hexdigest()=={"cli":"3df85374f13773a7568b9bf07cf35f25e45d8fd5e14564ae7425983b6d966cfe","mini":"4b9e7819d1b3bd408fd248eab6573c8560a8ffb9fb5c2b98138387d5be521f25"}[v]
            shutil.copyfile(Path(v)/"rqbit",app)
            os.utime(app.parent,(original["usr/bin"][1],)*2)
            app.chmod(0o755)
            os.utime(app,(stamp,stamp))
        out=d/(v+".sq")
        sp.run(["mksquashfs",root,out,"-comp","xz","-b","262144","-noI","-noappend","-all-root","-no-exports","-no-xattrs","-nopad","-no-progress","-processors","2","-mkfs-time",str(stamp)],check=True)
        data=bytearray(image[:off])+out.read_bytes()
        if v=="base": assert len(data)==len(image)
        report.append(f"{v}: {len(data)} bytes, added {len(data)-len(image)}, headroom {limit-len(data)}")
        if len(data)>limit: continue
        struct.pack_into(">I",data,12,len(data)-64)
        struct.pack_into(">I",data,24,zlib.crc32(data[64:]))
        data[4:8]=bytes(4)
        struct.pack_into(">I",data,4,zlib.crc32(data[:64]))
        assert data[64:off]==image[64:off] and check(data)==out.read_bytes()
        unpack(out,d/v)
        actual=inventory(d/v)
        if v!="base":
            entry=actual.pop("usr/bin/rqbit")
            assert entry[2]==hashlib.sha256(app.read_bytes()).hexdigest() and entry[0]&0o111
        assert actual==original
        if v!="base" and not compare:
            (dest/f"RT-AC1200GU_cb4e232_rqbit-9.1.0-{v}-test.trx").write_bytes(data)
print(*report,sep="\n")
(dest/"sizes.txt").write_text("\n".join(report)+"\n")
