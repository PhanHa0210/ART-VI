"""Freeze reviewed WAVs and scene cues for the historical cost example.
No automatic word alignment, no synthetic placeholder narration, no automatic music.
"""
import argparse,json,hashlib,math,wave
from pathlib import Path
import numpy as np
REQUIRED = [
    ("line1", "line2", "line3"),
    ("guideline", "example"),
    ("unit", "count", "total"),
    ("unit", "count", "total"),
    ("blood_label", "blood_total", "repeat_label", "repeat_total", "ogtt_label", "ogtt_total", "total"),
    ("unit", "count", "total"),
    ("monitor_label", "monitor_total", "gbs_label", "gbs_total"),
    ("unit", "count", "total"),
    ("nipt_label", "total"),
    ("base_label", "total", "exclude"),
]
ROOT=Path(__file__).resolve().parents[1]; PLAN=ROOT/'examples/prenatal-cost/script.json';SR=48000;FPS=30;SPF=1600
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read16(p):
    with wave.open(str(p),'rb') as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate())!=(1,2,SR):raise ValueError(f'Expected mono PCM16 48k: {p}')
        return np.frombuffer(w.readframes(w.getnframes()),'<i2').copy()
def write16(p,pcm):
    with wave.open(str(p),'wb') as w:w.setparams((1,2,SR,0,'NONE','not compressed'));w.writeframes(pcm.astype('<i2').tobytes())
def prepare(voice_dir,cues_path,out,mix_master=None):
    script=json.loads(PLAN.read_text(encoding='utf-8'));cue=json.loads(cues_path.read_text(encoding='utf-8'))
    if cue.get('approved') is not True:raise ValueError('Actual narration and cues must be manually reviewed and approved')
    if cue.get('timing_status') not in ('manually-reviewed','forced-alignment-reviewed'):raise ValueError('Provide reviewed cue status, not estimated times')
    rows=cue.get('scenes',[])
    if len(rows)!=len(script) or len(script)!=len(REQUIRED):raise ValueError('Ten reviewed scene rows required')
    parts=[];hashes=[];result=[];pos=0
    for i,(r,s,keys) in enumerate(zip(rows,script,REQUIRED)):
        if r.get('id')!=s['id']:raise ValueError(f'Id/order mismatch at {i+1}')
        p=voice_dir/f'{i+1:02}.wav';x=read16(p);duration=len(x)/SR
        if duration<.5 or np.sqrt(np.mean((x.astype(np.float64)/32768)**2))<.001:raise ValueError(f'Silent or invalid speech: {p}')
        ev=r.get('events',{})
        if any(k not in ev for k in keys) or any(not isinstance(v,(int,float)) or isinstance(v,bool) or not math.isfinite(v) or not 0<=v<duration for v in ev.values()):raise ValueError(f'Missing or out-of-bounds cue at {s["id"]}')
        if 'unit' in ev and 'count' in ev and 'total' in ev and ev['total']<max(ev['unit'],ev['count']):raise ValueError('Subtotal before its inputs')
        for label,value in [('blood_label','blood_total'),('repeat_label','repeat_total'),('ogtt_label','ogtt_total'),('monitor_label','monitor_total'),('gbs_label','gbs_total'),('nipt_label','total'),('base_label','total')]:
            if label in ev and value in ev and ev[value]<ev[label]:raise ValueError(f'Value before its label: {label}')
        hold=float(r.get('hold_seconds',s.get('pause_ms',300)/1000))
        if not math.isfinite(hold) or not 0<=hold<=12:raise ValueError('Invalid hold duration')
        end=max(duration+hold,max(ev.values())+1.45)
        if 'total' in ev and i==9:end=max(end,ev['total']+5.90)
        frames=math.ceil(end*FPS);n=frames*SPF
        parts.append(np.pad(x,(0,n-len(x))));hashes.append(sha(p));result.append({'id':s['id'],'events':ev,'frames':frames,'speech_seconds':duration,'start_sample':pos});pos+=n
    voice=np.concatenate(parts);mix=voice.copy() if mix_master is None else read16(mix_master)
    if len(mix)!=len(voice):raise ValueError('Mixed master must have exact frame-aligned length as voice-only; do not shorten/stretch speech')
    if np.max(np.abs(mix.astype(np.int32)))>=32767:raise ValueError('Clipped mix')
    if out.exists():raise ValueError('Choose a new output directory')
    out.mkdir(parents=True)
    write16(out/'voice-only.wav',voice);write16(out/'mix.wav',mix)
    data={'approved':True,'timing_status':cue['timing_status'],'script_sha256':sha(PLAN),'voice_sha256':hashes,'scenes':result,'frames':pos//SPF,'duration_s':pos/SR,'mix_status':'user-supplied reviewed master' if mix_master else 'dry narration only'}
    (out/'cues.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Frozen',len(result),'scenes;',data['duration_s'],'seconds; output',out)
    return data
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--voice-dir',type=Path,required=True);p.add_argument('--reviewed-cues',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--mix-master',type=Path);args=p.parse_args()
    prepare(args.voice_dir,args.reviewed_cues,args.out,args.mix_master)
if __name__=='__main__':main()
