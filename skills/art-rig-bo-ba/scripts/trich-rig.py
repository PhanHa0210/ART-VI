"""Export one real ART V11 character and chosen facial controls on a transparent artboard."""
import argparse
import copy
from pathlib import Path
from lxml import etree as E
ROOT=Path(__file__).resolve().parents[3]
SRC=ROOT/'assets/characters/mascot-v11.svg'
COLORS={'xanh-la':'#16BD62','xanh-duong':'#2864C7','hong':'#F966D1'}
def render(who,eye=0,mouth=0,ring=0):
 t=E.parse(str(SRC)); actor=copy.deepcopy(t.xpath('//*[@id=$i]',i=who)[0])
 def by(s): return actor.xpath('.//*[@id=$i]',i=who+'-'+s)[0]
 wheel=by('petal-wheel');face=by('fixed-round-face')
 assert wheel.getparent()==face.getparent()
 assert len(wheel.xpath('.//*[@data-role="petal"]'))==6 and all(e.get('fill')==COLORS[who] for e in wheel.xpath('.//*[@data-role="petal"]'))
 assert by('torso')[0].get('fill')==COLORS[who]
 wheel.set('transform',f'rotate({ring:g} 51 39)')
 for key,v in [('mat',eye),('mieng',mouth)]:
  states=face.xpath('.//*[@data-set=$s]',s=key)
  assert {int(n.get('data-state')) for n in states}==set(range(3 if key=='mat' else 5))
  for n in states:n.set('style','display:inline' if n.get('data-state')==str(v) else 'display:none')
 svg=E.Element('{http://www.w3.org/2000/svg}svg',nsmap={None:'http://www.w3.org/2000/svg'},viewBox='-8 -7 119 230',width='238',height='460');svg.append(actor)
 return E.tostring(svg,encoding='utf-8',xml_declaration=True)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('who',choices=COLORS);p.add_argument('output',type=Path);p.add_argument('--eye',type=int,choices=range(3),default=0);p.add_argument('--mouth',type=int,choices=(0,3),default=0);p.add_argument('--ring',type=float,default=0);a=p.parse_args()
 if a.output.exists():p.error('Choose a fresh output path; source files are not overwritten.')
 a.output.write_bytes(render(a.who,a.eye,a.mouth,a.ring))
