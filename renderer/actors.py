"""V3: original approved V11 identities, no generated/reconstructed body parts.

Every arm, leg, torso, head and petal path is unchanged from the approved SVG.
Only visibility of original expression alternatives and a tiny rotation of the
six-petal ring can be animated. Keep feet at y=948, scale uniformly.
"""
from pathlib import Path
from functools import lru_cache
from copy import deepcopy
from hashlib import blake2s
from math import sin, pi, isfinite
from lxml import etree as E

MASTER=Path(__file__).resolve().parents[1]/'assets/characters/mascot-v11.svg'
ROLES={'mom':'hong','dad':'xanh-duong','green':'xanh-la'}
INK='#201C20'
def _n(x):return f'{float(x):.4f}'.rstrip('0').rstrip('.')
def _lookup(root,i):return root.xpath('.//*[@id=$i]',i=i)[0]
@lru_cache(maxsize=1)
def _stock():
    root=E.parse(str(MASTER),E.XMLParser(resolve_entities=False,no_network=True))
    return {role:deepcopy(root.xpath('//*[@id=$i]',i=i)[0]) for role,i in ROLES.items()}
def actor(t,role='mom',x=360,floor=948,scale=1.,amp=0.,speaking=False,reaction='calm',slot='0',original=False,events=()):
    """Place one V11 actor, anchors exactly (51,217). No anatomy modification."""
    assert role in ROLES and scale>0 and isfinite(scale)
    g=deepcopy(_stock()[role]);base=ROLES[role]
    a=max(0.,min(1.,float(amp)));tt=float(t)
    if not original:
        # Discrete source visemes, deterministic and quiet unless speaking.
        blink=(tt+(0.48 if role=='dad' else 0.0))%3.9 < .11 and tt>.22
        eyes=1 if blink else (2 if reaction in ('worry','surprise') else 0)
        mouth=0
        if reaction=='happy': mouth=4
        if reaction=='surprise': mouth=3
        if speaking:
            mouth=3 if a>.24 else 0
        for kind,state in [('mat',eyes),('mieng',mouth)]:
            for el in g.xpath('.//*[@data-set=$k]',k=kind):
                el.set('style','display:inline' if int(el.get('data-state'))==state else 'display:none')
                if kind=='mieng' and int(el.get('data-state'))==0:
                    for path in el:
                        if path.tag.endswith('path'):path.set('d','M49 58.7 H55.5')

        # Cue-triggered shoulder gesture uses exact master paths and pivots.
        # One 0.55 s raise/settle, no stretching, feet remain fixed.
        weight=0.
        for on in events:
            z=(tt-float(on))/.55
            if 0<=z<=1:weight=max(weight,sin(pi*z))
        if weight:
            arm_id=base+('-rightarm' if role in ('dad','green') else '-leftarm')
            arm=_lookup(g,arm_id)
            px,py=arm.get('data-pivot').split(',')
            ang=(11 if role=='dad' else -8)*weight*(1 if speaking else .7)
            arm.set('transform',f'rotate({_n(ang)} {px} {py})')
        # Whole head does NOT rotate; only master flower wheel around its fixed
        # original pivot. Max 2.5 degrees, no sinusoidal body dance.
        phase=tt*2*pi*.42+(0.75 if role=='dad' else 0)
        ang=(.50 + (1.8*a if speaking else .1))*sin(phase)
        _lookup(g,base+'-petal-wheel').set('transform',f'rotate({_n(ang)} 51 39)')
    key=blake2s(f'{base}-{x}-{floor}-{scale}-{slot}'.encode(),digest_size=5).hexdigest()
    for el in g.iter():
        if el.get('id'):el.set('id','v4-'+key+'-'+el.get('id'))
    raw=E.tostring(g,encoding='unicode')
    return f'<g transform="translate({_n(x)} {_n(floor)}) scale({_n(scale)}) translate(-51 -217)">{raw}</g>'

def stage(t,amp,mode='intro',light=False,*,floor=948,scale=1.,mom_x=None,dad_x=None,line=True,speaking='dad',events=()):
    """Two or one native actors below the data zone. Full composition by caller.

    modes: intro/both/close/happy/surprise/reaction/quiet, single mom/dad,
    none (only optional baseline). Light means bright baseline for dark scenes.
    Positions are configurable but preserve uniform scale.
    """
    color='#F3EFE8' if light else INK
    s=f'<path d="M77 {floor+1}H643" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>' if line else ''
    mode=str(mode)
    if mode in ('none','chart'):return s
    reaction={'intro':'surprise','reaction':'worry','surprise':'surprise','close':'happy','happy':'happy'}.get(mode,'calm')
    if mode not in ('mom','dad'):
        # Dad's original raised hand faces mom's original raised hand, both
        # inward, separated by over 120px. No hands pin to a prop.
        dx=219 if dad_x is None else dad_x;mx=501 if mom_x is None else mom_x
        s+=actor(t,'dad',dx,floor,scale,amp,speaking=='dad',reaction,'dad',events=events)
        s+=actor(t,'mom',mx,floor,scale,amp,speaking=='mom',reaction,'mom',events=events)
    else:
        s+=actor(t,mode,(360 if mom_x is None else mom_x) if mode=='mom' else (360 if dad_x is None else dad_x),floor,scale,amp,speaking==mode,reaction,mode,events=events)
    return s

def actors(t,amp,scene=0,**kwargs):
    mode=kwargs.pop('mode', {0:'intro',1:'both',2:'both',3:'mom',4:'dad',5:'none',6:'mom',7:'close'}.get(scene,'both'))
    return stage(t,amp,mode=mode,**kwargs)
