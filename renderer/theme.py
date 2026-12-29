from pathlib import Path
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from html import escape
from math import sin,cos,pi
ROOT=Path(__file__).resolve().parents[1];FONT=ROOT/'assets/fonts'
F={'r':TTFont(str(FONT/'Roboto-Bold-700.ttf')),'a':TTFont(str(FONT/'Anton-Regular.ttf')),'s':TTFont(str(FONT/'Roboto-Bold-700.ttf')),'n':TTFont(str(FONT/'Roboto-Bold-700.ttf'))}
K='#161619';W='#FFFAEF';P='#F966D1';D='#263DAE';Y='#F7DF00';G='#38DB82';B='#2864C7'
def R(x,y,w,h,c,stroke=None,sw=0):return f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(0,w):.2f}" height="{max(0,h):.2f}" fill="{c}" stroke="{stroke or "none"}" stroke-width="{sw}"/>'
def C(x,y,r,c,stroke=None,sw=0):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}" stroke="{stroke or "none"}" stroke-width="{sw}"/>'
def line(x,y,x1,y1,c=K,sw=4):return f'<path d="M{x:.1f},{y:.1f}L{x1:.1f},{y1:.1f}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def group(s,x=0,y=0,scale=1,opacity=1):
 if opacity<=0:return ''
 return f'<g transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})" opacity="{max(0,min(1,opacity)):.3f}">{s}</g>'
@lru_cache(None)
def glyph(font,c):
 f=F[font]; gs=f.getGlyphSet();g=gs[f.getBestCmap()[ord(c)]];p=SVGPathPen(gs);g.draw(p);q=BoundsPen(gs);g.draw(q);return p.getCommands(),q.bounds,g.width
@lru_cache(4000)
def T(s,x,y,w,h,c=K,k='r',align='left'):
 pos=0;bb=[];paths=[]
 for ch in s:
  d,b,a=glyph(k,ch)
  if d:
   paths.append(f'<path transform="translate({pos} 0)" d="{d}"/>')
   if b:bb.append((pos+b[0],b[1],pos+b[2],b[3]))
  pos+=a
 if not bb:return ''
 l=min(q[0] for q in bb);r=max(q[2] for q in bb);b=min(q[1] for q in bb);a=max(q[3] for q in bb);z=min(w/(r-l),h/(a-b));dx=x+(w-(r-l)*z)*{'left':0,'center':.5,'right':1}[align]-l*z;dy=y+(h-(a-b)*z)*.5+a*z
 return f'<g aria-label="{escape(s,quote=True)}" fill="{c}" transform="translate({dx:.3f} {dy:.3f}) scale({z:.5f} {-z:.5f})">' + ''.join(paths)+'</g>'
def clamp(x):return max(0,min(1,x))
def ease(x):x=clamp(x);return 1-(1-x)**3
def appear(s,t,when,rise=14):
 if t<when:return ''
 p=ease((t-when)/.22);return group(s,0,rise*(1-p),1,p)
def box(x,y,w,h,fc,shadow=4):
 return (R(x+shadow,y+shadow,w,h,K) if shadow else '')+R(x,y,w,h,fc,K,3)
def label(s,w,fc=K,tc=W):
 return R(95,225,w,70,fc)+T(s,115,234,w-40,47,tc,'r')
def row(y,left,right='',bg=W):
 if not right:return box(95,y,530,64,bg)+T(left,115,y+12,487,39,K,'r')
 return box(95,y,530,65,bg)+T(left,115,y+13,246,35,K,'r')+line(374,y+13,374,y+52,'#B6B2A7',1.5)+T(right,392,y+12,212,38,K,'r','right')
def result(y,sub,value,bg=K,ink=Y):
 return R(95,y,530,116,bg)+T(sub,112,y+9,496,24,ink,'r','center')+T(value,111,y+43,498,59,ink,'a','center')
def base(c):return line(77,948,641,948,c,4)
def foot(a,b='',light=False):
 c=W if light else K;out=T(a,89,988,540,28,c,'s','center');return out+(T(b,90,1030,538,25,c,'n','center') if b else '')
def chip(x,y,w,s,bg,tc=K):
 return box(x,y,w,45,bg,2)+T(s,x+8,y+7,w-16,29,tc,'r','center')
def document(s,width=1080,height=1920):
 return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 720 1280">{s}</svg>'
