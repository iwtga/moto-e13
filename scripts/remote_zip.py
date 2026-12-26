"""List or extract members of a remote zip using HTTP range requests."""
import io, sys, urllib.request, zipfile, concurrent.futures as cf, os
URL=sys.argv[1]
def rng(a,b):
    r=urllib.request.Request(URL,headers={"Range":f"bytes={a}-{b}","User-Agent":"curl/8"})
    with urllib.request.urlopen(r,timeout=60) as f:
        if f.status!=206: raise SystemExit("server ignored Range")
        return f.read()
class R(io.RawIOBase):
    def __init__(s):
        with urllib.request.urlopen(urllib.request.Request(URL,method="HEAD",headers={"User-Agent":"curl/8"}),timeout=30) as f: s.n=int(f.headers["Content-Length"])
        s.p=0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else (s.p if w==1 else s.n)+o; return s.p
    def readinto(s,b):
        if s.p>=s.n: return 0
        d=rng(s.p,min(s.p+len(b),s.n)-1); b[:len(d)]=d; s.p+=len(d); return len(d)
z=lambda: zipfile.ZipFile(io.BufferedReader(R(),4<<20))
if len(sys.argv)==2:
    for i in z().infolist(): print(i.file_size,i.compress_size,i.filename)
else:
    out=sys.argv[2]
    def get(n):
        with z() as a, a.open(n) as s, open(os.path.join(out,os.path.basename(n)),"wb") as d:  # zipfile checks CRC
            while c:=s.read(4<<20): d.write(c)
        return n
    with cf.ThreadPoolExecutor(4) as ex:
        for n in ex.map(get,sys.argv[3:]): print("ok",n)
