"""Offline, single-build HD300LP-V1.0 boot image generator. Never writes a device."""
import argparse
import struct as s
import hashlib as h
from pathlib import Path

if not __debug__:
    raise SystemExit("Run Python without -O. All validation checks must be enabled.")

EXPECTED = {'boot_720p.img': '130a2408ee5c54d9590e2488af87186a9cb93739e27d5c5e95f80ca164f3736d', 'boot_720p_adb_test.img': '1380c0bee9db5310bbaeb8b6f267173c57c5cba7bc6a84278d084da472de0325', 'boot_720p_uart_test.img': '6152ea83900441ed0779a7d5b3aefbbfd5f6ea4e467f17ad4078a6e55dc59896', 'boot_sgo_600p_backup.img': '6a8e7b087f51ed8afd8a407be4b11e44134491d29ff5ea6012dba045bab78dde'}
SIZE = 40 * 1024 * 1024

def digest_of(data):
    return h.sha256(data).hexdigest()

def save(name, data):
    if len(data) != SIZE or digest_of(data) != EXPECTED[name]:
        raise ValueError("Unexpected output: " + name)
    path = out / name
    with path.open('xb') as f:
        f.write(data)
    if path.read_bytes() != data:
        raise IOError("Read-back verification failed")
    print(EXPECTED[name], name)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="Reference 600p boot or matching raw user area")
parser.add_argument("output", type=Path, help="New directory, must not already exist")
args = parser.parse_args()
length = args.source.stat().st_size
if length not in (SIZE, 7818182656):
    parser.error("Unsupported input length")
with args.source.open("rb") as f:
    if length != SIZE:
        f.seek(0xc800 * 512)
    original = f.read(SIZE)
if digest_of(original) != EXPECTED["boot_sgo_600p_backup.img"]:
    parser.error("Unsupported boot SHA-256. No output written.")
out = args.output
out.mkdir(exist_ok=False)

def le(b,o):return s.unpack_from('<I',b,o)[0]
def be(b,o):return s.unpack_from('>I',b,o)[0]
def unpack(b):
 assert b[:8]==b'ANDROID!' and le(b,40)==2 and le(b,36)==2048
 pos=2048; digest=h.sha1();loc=[]
 for off in (8,16,24,1632,1648):
  l=le(b,off);loc.append(pos)
  digest.update(b[pos:pos+l]);digest.update(b[off:off+4])
  pos+=(l+2047)&~2047
 return loc,digest.digest()
def properties(x):
 magic,total,i,st,res,ver,compat,cpu,ns,sz=s.unpack_from('>10I',x)
 assert magic==0xd00dfeed and total==len(x)==st+ns and i+sz==st and ver==17
 path=[];data={}
 while i<st:
  t=be(x,i);i+=4
  if t==1:
   j=x.index(0,i);path.append(x[i:j].decode());i=(j+4)&~3
  elif t==2:path.pop()
  elif t==3:
   n=be(x,i);a=st+be(x,i+4);i+=8
   key=('/'.join(path),x[a:x.index(0,a)].decode())
   assert key not in data
   data[key]=(i,x[i:i+n]);i=(i+n+3)&~3
  elif t==9:
   assert not path and i==st
   return data
  else:assert t==4
 raise ValueError()
def entries(b,base):
 assert b[base:base+4]==b'RSCE'
 for j in range(le(b,base+12)):
  e=base+512*(j+1)
  assert b[e:e+4]==b'ENTR' and le(b,e+256)==20
  pos=base+512*le(b,e+260);size=le(b,e+264)
  assert h.sha1(b[pos:pos+size]).digest()==b[e+224:e+244]
  yield bytes(b[e+4:e+224]).split(b'\0')[0],e,pos,size

# The Rockchip resource and the Android boot v2 trailer contain identical DTBs.
loc, digest = unpack(original)
assert digest == original[576:596]
_, entry, resource, size = next(entries(original, loc[2]))
offsets = (resource, loc[4])
dtb = original[resource:resource+size]
assert dtb == original[loc[4]:loc[4]+size]
tree = properties(dtb)

def refresh(image):
    image[entry+224:entry+244] = h.sha1(image[resource:resource+size]).digest()
    image[576:596] = unpack(image)[1]

panel = bytearray(original)
for key, value in {"clock-frequency":1340*739*60, "hactive":1280, "vactive":720}.items():
    index, old = tree[("/panel/display-timings/timing0", key)]
    assert len(old) == 4
    for base in offsets:
        s.pack_into(">I", panel, base+index, value)
refresh(panel)
save("boot_720p.img", panel)

# Keep the diagnostic console on the reference board. External SD is unavailable.
uart = bytearray(panel)
index, old = tree[("/dwmmc@ff370000","status")]
assert old == b"okay\0"
for base in offsets:
    uart[base+index:base+index+4] = b"fail"
j = uart.index(0,64,576)
extra = b" keep_bootcon loglevel=7"
assert j+len(extra)<576 and not any(uart[j:576])
uart[j:j+len(extra)] = extra
refresh(uart)
save("boot_720p_uart_test.img", uart)

# Expand dr_mode in both copies and update the resource and boot headers.
orig = bytes(uart)
loc,digest=unpack(orig)
assert digest==orig[576:596]
rs=loc[2];tail=loc[4];resources=list(entries(orig,rs))
name,e,a,n=resources[0]
assert name==b'rk-kernel.dtb' and n==le(orig,1648)
x=orig[a:a+n];assert x==orig[tail:tail+n]
key=('/usb@ff300000','dr_mode')
p=properties(x);i,v=p[key];assert v==b'otg\0'
value=b'peripheral\0'
y=bytearray(x[:i]+value+b'\0'+x[i+4:])
for j in (4,12,36):s.pack_into('>I',y,j,be(x,j)+8)
s.pack_into('>I',y,i-8,len(value))
b=bytearray(orig)
assert a+len(y)<=resources[1][2] and tail+len(y)<=tail+((n+2047)&~2047)
for pos in (a,tail):
 assert not any(orig[pos+n:pos+len(y)])
 b[pos:pos+len(y)]=y
for off in (e+264,1648):s.pack_into('<I',b,off,len(y))
b[e+224:e+244]=h.sha1(y).digest()
b[576:596]=unpack(b)[1]
z=bytes(b)
assert len(z)==len(orig)==41943040 and unpack(z)==(loc,z[576:596])
assert list(entries(z,rs))[1:]==resources[1:]
assert z[a:a+len(y)]==z[tail:tail+len(y)]==y
q=properties(z[tail:tail+le(z,1648)])
assert p.keys()==q.keys() and [k for k in p if p[k][1]!=q[k][1]]==[key]
assert q[key][1]==value
assert z[2048:rs]==orig[2048:rs] and z[64:576]==orig[64:576]
save("boot_720p_adb_test.img", z)
