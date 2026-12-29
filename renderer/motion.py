"""ART card, title and icon motion retained from V10/V13."""
from ui import *
from actors import actor as source_actor
from lxml import etree as ET
import math
def calm_actor(t,role,x,a,speaking,floor=948,scale=1,events=()):
 # Preserve approved V11 artwork, only override the mouth visibility and neutral line.
 raw=source_actor(t,role,x,floor,scale,a,speaking,'calm',role,events=events)
 root=ET.fromstring(raw.encode())
 for g in root.xpath('.//*[@data-set="mieng"]'):
  state=int(g.get('data-state'));visible=3 if speaking and a>.24 else 0
  g.set('style','display:inline' if state==visible else 'display:none')
  if state==0:
   # Closed dash, NEVER smile or teeth. Fixed original pivot.
   for el in g:
    if el.tag.endswith('path'):el.set('d','M49 58.7 H55.5')
 return ET.tostring(root,encoding='unicode')
def pop(body,t,on,x,y,frames=8):
 if t<on:return ''
 q=min(1,(t-on)*30/frames)
 if q==1:return body
 scale=1-.035*(1-ease(q))+.016*math.sin(math.pi*q)
 return transform(body,0,0,scale,(x,y),min(1,.15+q*3))
def tag10(x,y,w,h,label,fill=K,ink=Y,fs='a',*,t,on,title=False):
 if t<on:return ''
 q=min(1,(t-on)*30/5);card=R(x,y,w,h,fill)
 # The title has no transform: all words reveal at exact fixed coordinates.
 words=print_text(label,x+14,y+10,w-28,h-20,ink,fs,'center',t=t,on=on+.02,frames=10,mode='word')
 return transform(card,0,0,1,(x,y),min(1,.25+q*3))+words if title else pop(card+words,t,on,x+w/2,y+h/2)
def chapter10(label,w,t,on=0):return tag10(97,220,w,83,label,K,Y,'a',t=t,on=on)
def amount10(label,x,y,w,h,ink,t,on,k='r',align='right'):
 if t<on:return ''
 f=(t-on)*30;z=min(1,f/8);pulse=1-.06*(1-ease(z))+.02*math.sin(math.pi*z)
 return transform(T(label,x,y,w,h,ink,k,align),0,0,pulse,(x+w/2,y+h/2),min(1,.16+z*4))
def row10(y,label,value,t,on):
 z=shadowcard(95,y,530,74,W)+print_text(label,113,y+18,257,35,K,'s','left',t=t,on=on+.03,frames=9,mode='word')
 z+=amount10(value,396,y+12,210,49,K,t,on+.07)
 return pop(z,t,on,360,y+37)
def total10(y,label,value,t,on,fill=K,ink=Y):
 z=R(106,y,508,138,fill)+print_text(label,123,y+12,474,30,ink,'r','center',t=t,on=on+.02,frames=8,mode='word')
 z+=amount10(value,123,y+52,474,66,ink,t,on+.08,'r','center')
 return pop(z,t,on,360,y+69)
def hook10(t,d,a,c):
 s=bg(Y);x=90;y=218
 for label,w,h,fill,ink,k,event in [('ĐI KHÁM',176,80,K,Y,'r','line1'),('CẢ THAI KỲ',351,92,K,Y,'r','line2'),('TỐN BAO NHIÊU TIỀN?',548,101,PINK,K,'a','line3')]:
  s+=tag10(x,y,w,h,label,fill,ink,k,t=t,on=c[event],title=True);y+=h+10
 return s+baseline()+calm_actor(t,'dad',187,a,True,events=(c['line2'],c['line3']))+calm_actor(t,'mom',533,a,False)+icon('wallet',t,(c['line2'],c['line3']))
