"""Fast data, rig, font and source checks. No model downloads or voice generation."""
import ast,json,hashlib,re
from pathlib import Path
from lxml import etree as E
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parents[1]
for p in root.rglob('*.py'):
    if not any(q in p.parts for q in ('build','.venv','private')):ast.parse(p.read_text(encoding='utf-8'))
skills=list((root/'skills').glob('*/SKILL.md'));assert len(skills)==7
for p in skills:
    s=p.read_text(encoding='utf-8');assert s.startswith('---\nname: ') and '\ndescription: ' in s
j=json.loads((root/'examples/prenatal-cost/costs-example.json').read_text(encoding='utf-8'))
assert all(r['unit_vnd']*r['quantity']==r['subtotal_vnd'] for r in j['rows'])
assert sum(r['subtotal_vnd'] for r in j['rows'])==j['total_vnd']==15740000
rig=E.parse(str(root/'assets/characters/mascot-v11.svg'),E.XMLParser(resolve_entities=False,no_network=True))
for k in ('hong','xanh-duong','xanh-la'):
    el=rig.xpath('//*[@id=$id]',id=k);assert len(el)==1
    assert el[0].get('data-pivot')=='51,217' and len(rig.xpath('//*[@id=$id]',id=k+'-petal-wheel'))==1
for name in ('Anton-Regular.ttf','Roboto-Bold-700.ttf'):
    f=TTFont(root/'assets/fonts'/name);glyphs=f.getBestCmap()
    assert all(ord(c) in glyphs for c in 'ĐỘ MỜ DA GÁY TRIỆU THÁNG')
mods=json.loads((root/'voice/model-manifest.json').read_text())
assert len(mods['files'])==13 and sum(bool(r['required']) for r in mods['files'])==9
assert all(re.fullmatch('[0-9a-f]{64}',r['sha256']) for r in mods['files'])
cues=json.loads((root/'examples/prenatal-cost/cues-template.json').read_text())
assert cues['approved'] is False and all(v is None for s in cues['scenes'] for v in s['events'].values())
print('PASS: seven skills, data arithmetic, V11 rig, Vietnamese glyphs, model manifest, unapproved cue template, Python syntax.')
