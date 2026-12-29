"""V4 motion grammar: native V3 card geometry with real transform then glyph mask.
Every stroke/shadow and final pose is unchanged. Time local seconds @30fps.
"""
from pathlib import Path
import sys,math,re,unicodedata,zlib
from functools import lru_cache
from theme import T,R,C,line,group,glyph
from drawing import prop
K='#171717';W='#F1ECE8';Y='#F8DE01';PINK='#F167CF';BLUE='#2543AB';GREEN='#18BB64';WH='#FFFDFB';B='#2864C7'
def clip(x):return max(0,min(1,x))
def ease(x):return 1-(1-clip(x))**3
def bg(c):return R(0,0,720,1280,c)
def transform(body,x=0,y=0,s=1,anchor=(0,0),a=1):
 if a<=0:return ''
 ax,ay=anchor
 return f'<g transform="translate({x+ax:.3f} {y+ay:.3f}) scale({s:.5f}) translate({-ax:.3f} {-ay:.3f})" opacity="{clip(a):.4f}">{body}</g>'
def reveal(body,t,start,anchor=(95,329),kind='up',frames=9):
 f=(t-start)*30
 if f<0:return ''
 if f>=frames:return body
 q=clip(f/frames);p=ease(q)
 if kind=='pop':
  s=1-.08*(1-p)+.02*math.sin(math.pi*q)
  return transform(body,0,10*(1-p),s,anchor,min(1,.12+q*2))
 if kind=='slide':
  return transform(body,-24*(1-p),0,1,anchor,min(1,.1+q*2))
 return transform(body,0,15*(1-p),1,anchor,min(1,.1+q*2))

@lru_cache(3000)
def geometry(s,x,y,w,h,k,align):
 # Replicate theme.T's exact glyph bounds and advances. Grapheme boundaries
 # are computed on normalized source, not a resized substring.
 s=unicodedata.normalize('NFC',s);pos=0;bb=[];chars=[]
 for ch in s:
  _,b,a=glyph(k,ch)
  if b:bb.append((pos+b[0],b[1],pos+b[2],b[3]))
  chars.append((ch,pos,b,a));pos+=a
 if not bb:return 0,0,()
 l=min(q[0] for q in bb);r=max(q[2] for q in bb);b=min(q[1] for q in bb);a=max(q[3] for q in bb)
 z=min(w/(r-l),h/(a-b));dx=x+(w-(r-l)*z)*{'left':0,'center':.5,'right':1}[align]-l*z
 bounds=[];mx=l
 for ch,p,b,a in chars:
  mx=max(mx,p+(b[2] if b else a))
  # Combining accent stays with its base even if noncomposed source.
  if unicodedata.combining(ch) and bounds:bounds[-1]=dx+mx*z
  else:bounds.append(dx+mx*z)
 return dx+l*z,dx+r*z,tuple(bounds)
def print_text(s,x,y,w,h,c=K,k='r',align='left',*,t,on,frames=13,mode='grapheme'):
 """Mask fixed glyphs. During entrance, print 1–3 graphemes/frame
 (or discrete word groups). The full final string never rescales or shifts."""
 if t<on:return ''
 s=unicodedata.normalize('NFC',s);full=T(s,x,y,w,h,c,k,align)
 if not full:return ''
 f=(t-on)*30
 if f>=frames:return full
 left,right,ends=geometry(s,x,y,w,h,k,align)
 if not ends:return ''
 # Reveal several graphemes per frame for phone-sized text. For word mode,
 # close at a whole word boundary, preserving Vietnamese accents.
 if mode=='word':
  groups=list(re.finditer(r'\S+',s));j=min(len(groups)-1,int(f/frames*len(groups)))
  end=min(len(ends)-1,groups[j].end()-1)
 else:
  end=min(len(ends)-1,int((f+1)/max(frames,1)*len(ends)))
 edge=min(right+1,ends[end]+.8)
 uid='p4'+hex(zlib.crc32(f'{s}|{x}|{y}|{w}|{h}|{k}'.encode()))[2:]
 return f'<g><defs><clipPath id="{uid}"><rect x="{left-2:.3f}" y="{y-4}" width="{max(0,edge-left+2):.3f}" height="{h+8}"/></clipPath></defs><g clip-path="url(#{uid})">{full}</g></g>'
def shadowcard(x,y,w,h,fill=W):return R(x+4,y+4,w,h,K)+R(x,y,w,h,fill,K,3)
def _piece(t,on,anchor,shape,text,kind='up'):
 # Card translates independently of text mask. Text follows the SAME local
 # transform while printing rather than floating apart or warping.
 return reveal(shape+text,t,on,anchor,kind,9)
def tag(x,y,w,h,text,bg=K,fg=Y,fs='a',*,t,on,kind='slide'):
 s=R(x,y,w,h,bg)
 a=print_text(text,x+13,y+10,w-26,h-20,fg,fs,'center',t=t,on=on+.06,frames=13,mode='grapheme')
 return _piece(t,on,(x+w/2,y+h/2),s,a,kind)
def chapter(text,w=245,*,t,on):
 a=print_text(text,110,240,w-26,58,Y,'a','left',t=t,on=on+.05,frames=12)
 return _piece(t,on,(97,228),R(97,228,w,83,K),a,'slide')
def row(y,left,right='',fill=W,ink=K,*,t,on):
 s=shadowcard(95,y,530,66,fill)
 if not right:
  a=print_text(left,114,y+15,491,34,ink,'s','left',t=t,on=on+.05,frames=14)
 else:
  a=print_text(left,114,y+17,279,30,ink,'s','left',t=t,on=on+.05,frames=13)
  a+=print_text(right,421,y+11,187,42,ink,'r','right',t=t,on=on+.12,frames=10)
 return _piece(t,on,(95,y+33),s,a,'up')
def note_row(y,text,fill=W,*,t,on):
 a=print_text(text,113,y+14,494,39,K,'s','left',t=t,on=on+.04,frames=15,mode='word')
 return _piece(t,on,(360,y+34),shadowcard(95,y,530,68,fill),a,'up')
def result_card(label,value,bgfill=K,ink=Y,*,t,on,amount=None):
 # Price counter changes only illustrative money, not medical measurements.
 # Keep previous V3 final formatting. Label prints separately; counter takes
 # 12f, each ephemeral tick <=2 frames, then final exact amount.
 if t<on:return ''
 val=value
 if amount is not None:
  a,b,dp=amount;k=int(max(0,(t-on)*30));steps=(.52,.52,.68,.68,.77,.77,.86,.86,.95,.95,1,1)
  f=lambda z:f'{z:.{dp}f}'.replace('.',',') if dp else str(round(z))
  p=steps[min(k,11)];val=f(a*p)+'–'+f(b*p)+' TRIỆU'
 a=print_text(label,123,493,474,28,ink,'r','center',t=t,on=on+.025,frames=9)
 a+=T(val,123,533,474,66,ink,'r','center')
 return _piece(t,on,(360,561),R(106,481,508,138,bgfill),a,'pop')
def baseline(light=False):return line(79,948,641,948,W if light else K,4)
def icon(name,t,events=()):
 # Event-specific modest anticipation/bob + 1.5% squashless scale only;
 # icon remains in its original V3 envelope, no whole-scene motion.
 w={'wallet':149,'calendar':145,'ultrasound':162,'tube':143,'savings':139,'calculator':132}.get(name,140)
 dy=0;dx=0;scale=1
 for j,on in enumerate(events):
  f=(t-on)*30
  if 0<=f<=15:
   q=f/15;bump=math.sin(math.pi*q)
   dy-= (9 if j==0 else 6)*bump
   dx+=2*math.sin(2*math.pi*q)
   scale+=.015*bump
 return transform(prop(name,360-w*.5,931-w,w,t),dx,dy,scale,(360,931-w*.5))
