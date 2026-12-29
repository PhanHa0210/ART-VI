"""Original ART paper relief. Embossed curving fibres in the paper stock,
not temporal grain. Fixed monochrome relief under foreground only."""
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter
import numpy as np,io,re,base64,math
N=(1280,720);rng=np.random.default_rng(20261224)
def norm(a):
 return (a-a.mean())/max(a.std(),1e-8)
def field_layer(dy,dx):
 return norm(gaussian_filter(rng.normal(size=N),(dy,dx),mode='wrap'))
# Draw actual curving raised paper-fibre traces with tapered lengths and
# 2–3 subtly different directions, not isolated dots. Two displacement
# maps (highlight/ridge, shallow adjacent relief) provide fibre depth.
hi=Image.new('L',(N[1],N[0]),0);lo=Image.new('L',hi.size,0)
dh=ImageDraw.Draw(hi);dl=ImageDraw.Draw(lo)
for j in range(5600):
 x=float(rng.uniform(-15,hi.width+15));y=float(rng.uniform(-15,hi.height+15))
 length=float(rng.uniform(4,28) if j<4700 else rng.uniform(20,64))
 angle=float(rng.normal([.24,-.63,1.24][rng.integers(3)],.21))
 dx,dy=math.cos(angle),math.sin(angle);curv=float(rng.normal(0,.16))*length
 points=[]
 for q in np.linspace(0,1,8):
  u=length*q;w=curv*math.sin(math.pi*q)
  points.append((x+dx*u-dy*w,y+dy*u+dx*w))
 amp=int(rng.uniform(45,160));wid=int(rng.choice([1,2,3],p=[.25,.64,.11]))
 # Separate shaded flank barely one source pixel away. Soft blur removes
 # gritty extrema while preserving direction at 360px.
 dh.line([(round(a),round(b)) for a,b in points],fill=amp,width=wid)
 dl.line([(round(a-dy*1.5),round(b+dx*1.5)) for a,b in points],fill=int(amp*.65),width=wid)
H=np.asarray(hi.filter(ImageFilter.GaussianBlur(.78)),float)/255
L=np.asarray(lo.filter(ImageFilter.GaussianBlur(1.22)),float)/255
fib=H-L*.70
fib=np.clip(norm(fib),-1.4,3.6)
# Longer wisps and faint paper pulp variation, no pepper/noise particles.
# Relief is slightly biased bright so shadows never become dirt.
wisps=np.clip(.58*field_layer(3.4,12.0)+.42*field_layer(12.0,3.4),-1.8,1.8)
pulp=np.clip(.62*field_layer(28,49)+.38*field_layer(63,22),-1.7,1.7)
relief=np.clip(1.48*fib+1.22*wisps+1.45*pulp,-2.45,5.9)
relief=relief-relief.mean()
@lru_cache(maxsize=12)
def plate(color):
 rgb=np.frombuffer(bytes.fromhex(color[1:]),dtype=np.uint8).astype(float)
 bright=rgb.mean()>70
 # Black surface remains dark; subtle paper ridge with brighter fibres.
 delta=.5+relief*(1.12 if bright else .72)
 q=np.rint(np.clip(rgb+delta[:,:,None]*(.78+.22*rgb/255 if bright else 1),0,255)).astype('uint8')
 raw=io.BytesIO()
 Image.fromarray(q).convert('P',palette=Image.Palette.ADAPTIVE,colors=64).save(raw,'PNG',optimize=True)
 return '<image x="0" y="0" width="720" height="1280" preserveAspectRatio="none" xlink:href="data:image/png;base64,'+base64.b64encode(raw.getvalue()).decode()+'"/>'
def apply(s):
 k=s.index('/>')+2
 assert s.startswith('<rect x="0.00" y="0.00" width="720.00" height="1280.00"')
 color=re.search(r'fill="(#[0-9a-fA-F]{6})"',s[:k])[1]
 return plate(color)+s[k:]
