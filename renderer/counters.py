"""Exact monotonically settling VND counter retained from V12/V13."""
from ui import *
from functools import lru_cache
RAMP=.90
# Six increasing intermediate values, then exact final. Same actual number
# controls the physical bar; no numeric jitter or fake settled value.
STEP=(0,.18,.34,.48,.61,.72,.82,.90)
@lru_cache(8192)
def money_vertices(k='r'):
 src={c:glyph(k,c) for c in '0123456789. đ'}
 numw=max(src[c][2] for c in '0123456789')
 width={'digit':numw,'dot':src['.'][2]*1.15,'space':src[' '][2],'đ':src['đ'][2]}
 lo=min(src[c][1][1] for c in '0123456789.đ');hi=max(src[c][1][3] for c in '0123456789.đ')
 return src,width,lo,hi
def money_fixed(n,x,y,w,h,ink,k='r',align='center'):
 n=max(0,int(n))
 val=f'{n:,}'.replace(',','.')
 # x geometry is fixed on all frames, including blanks before leading digits.
 # Build 7-digit VND pattern with identical widths and align each digit within.
 slots='00.000.000 đ'
 val=val.rjust(10)+' đ'
 src,width,lo,hi=money_vertices(k)
 sizes=[width['digit'] if c.isdigit() else width['dot' if c=='.' else 'space' if c==' ' else 'đ'] for c in slots]
 sumw=sum(sizes);z=min(w/sumw,h/(hi-lo))
 left=x+(w-sumw*z)*{'left':0,'center':.5,'right':1}[align];base=y+(h-(hi-lo)*z)*.5+hi*z
 out=[];pos=0
 for char,slot,adv in zip(val,slots,sizes):
  if char!=' ':
   path,bb,orig=src[char]
   if path:out.append(f'<path transform="translate({pos+(adv-(bb[2]-bb[0]))*.5-bb[0]:.3f} 0)" d="{path}"/>')
  pos+=adv
 return f'<g aria-label="{n:,} VND" fill="{ink}" transform="translate({left:.3f} {base:.3f}) scale({z:.5f} {-z:.5f})">'+''.join(out)+'</g>'
def counter(n,elapsed):
 if elapsed<0:return None
 if elapsed>=RAMP-.00001:return n
 p=max(v for v in STEP if v<=elapsed)
 # Fraction is tied to actual elapsed keyframe; monotonically rises then exact.
 return min(n-10000,max(0,round(n*(1-(1-p/RAMP)**2.4)/10000)*10000))
def money(n,x,y,w,h,ink,t,on,k='r',align='center'):
 v=counter(n,t-on)
 if v is None:return ''
 return money_fixed(v,x,y,w,h,ink,k,align)
