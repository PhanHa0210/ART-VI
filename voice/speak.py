#!/usr/bin/env python3
"""Render local Vietnamese speech using CPU ONNX; optional consented reference."""
import argparse, functools, importlib.metadata, json, os, wave, sys
from offline_guard import restrict_network, verify_reference
from pathlib import Path
from models import verify
for k in ('HF_HUB_OFFLINE','TRANSFORMERS_OFFLINE','HF_HUB_DISABLE_TELEMETRY','DO_NOT_TRACK'):os.environ[k]='1'
def encode_consent_reference(tts,ort,np,reference):
    engine=tts.engine
    if engine.denoiser is None or engine._ensure_speaker_encoder() is None:
        raise RuntimeError('Local encoder/denoiser unavailable; refusing fallback')
    if engine._sess_codec_enc is None:
        engine._sess_codec_enc=ort.InferenceSession(engine._codec_enc_path,engine._so,providers=['CPUExecutionProvider'])
    e,c=tts.encode_reference(str(reference.resolve()),denoise=True)
    e=np.asarray(e,dtype=np.float32);c=np.asarray(c,dtype=np.int64)
    if e.size!=192 or not np.isfinite(e).all() or c.ndim!=2 or c.shape[1]!=16 or len(c)==0:
        raise RuntimeError('Unexpected local voice-code shape; refusing fallback')
    return {'speaker_emb':e,'codes':c}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--asset-root',required=True,type=Path);ap.add_argument('--voice',help='Exact SDK built-in preset name; choose explicitly');ap.add_argument('--text-file',type=Path,help='UTF-8 plain text; one paragraph per line');ap.add_argument('--plan',type=Path,help='UTF-8 JSON [{id,text,pause_ms}]; one semantic paragraph per WAV');ap.add_argument('--out',type=Path);ap.add_argument('--threads',type=int,default=3);ap.add_argument('--check',action='store_true');ap.add_argument('--reference',type=Path,help='Consented local mono PCM WAV, 3–8 seconds');ap.add_argument('--i-have-consent',action='store_true',help='Confirm explicit permission from the voice owner');ap.add_argument('--offline-confirmed',action='store_true',help='Non-Linux only: affirm network disconnected or process egress blocked');args=ap.parse_args()
    if args.reference and not args.i_have_consent:ap.error('--reference requires --i-have-consent')
    if args.i_have_consent and not args.reference:ap.error('--i-have-consent requires --reference')
    if not args.check:
        restrict_network(args.offline_confirmed)
        if args.reference:verify_reference(args.reference)
        elif not args.voice:ap.error('Choose an explicit --voice stock preset or a consented local --reference')
    root=args.asset_root.resolve();bad=verify(root,extended=bool(args.reference))
    if bad:raise SystemExit('Missing or invalid model file(s): '+', '.join(bad))
    if importlib.metadata.version('vieneu')!='3.9.0':raise SystemExit('Expected VieNeu SDK 3.9.0')
    import numpy as np, onnxruntime as ort
    ort.disable_telemetry_events()
    if 'CPUExecutionProvider' not in ort.get_available_providers():raise SystemExit('ONNX CPU provider unavailable')
    if args.check:print('Local model checksum and SDK CPU preflight OK');return 0
    if (args.text_file is None)==(args.plan is None) or args.out is None:ap.error('Exactly one of --text-file or --plan, plus --out, required')
    if args.out.exists():raise SystemExit('Choose a new empty output path')
    if args.plan:
        plan=json.loads(args.plan.read_text(encoding='utf-8'))
    else:
        plan=[{'id':str(i+1),'text':p.strip(),'pause_ms':300} for i,p in enumerate(args.text_file.read_text(encoding='utf-8').splitlines()) if p.strip()]
    if not isinstance(plan,list) or not plan:raise SystemExit('No text supplied')
    if any(not isinstance(r,dict) or not str(r.get('text','')).strip() or not 0<=int(r.get('pause_ms',300))<=2500 for r in plan):raise SystemExit('Invalid paragraph or pause')
    if args.reference and any(len(r['text'])>180 for r in plan):raise SystemExit('Split long reference-voice passages at semantic boundaries (<=180 characters).')
    from unittest.mock import patch
    from vieneu import Vieneu
    from vieneu._v3_turbo_engine import onnx_runtime_lite as rt
    # SDK 3.9.0 factory forwards model dir, not codec dir. Bind local codec path for initialization only.
    with patch.object(rt,'OnnxV3LiteEngine',functools.partial(rt.OnnxV3LiteEngine,codec_dir=str(root/'codec'))):
        tts=Vieneu(mode='v3turbo',backbone_repo=str(root/'model'),onnx_dir=str(root/'model/onnx_int8'),device='cpu',backend='onnx',precision='int8',threads=args.threads)
    if args.reference:
        voice=encode_consent_reference(tts,ort,np,args.reference)
    else:
        voice=args.voice
        if voice not in {row[1] for row in tts.list_preset_voices()}:raise SystemExit('Preset unavailable; no fallback selected')
    sr=int(tts.sample_rate);assert sr==48000;args.out.mkdir(parents=True);parts=[];cues=[];pos=0
    for i,row in enumerate(plan):
        p=row['text'].strip()
        x=np.asarray(tts.infer(p,voice=voice,**({"use_ref_codes":True,"temperature":.68,"top_k":15,"top_p":.9,"apply_watermark":True} if args.reference else {})),dtype=np.float32).squeeze()
        if x.ndim!=1 or len(x)<sr*.25 or not np.isfinite(x).all() or float(np.max(np.abs(x)))<1e-5:raise RuntimeError('Unusable speech segment: '+str(i+1))
        x=x*min(1,.85/float(np.max(np.abs(x))))
        pcm=np.clip(x*32767,-32768,32767).astype('<i2')
        with wave.open(str(args.out/f'{i+1:02d}.wav'),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(pcm.tobytes())
        cues.append({'id':str(row.get('id',i+1)),'text':p,'start_sample':pos,'end_sample':pos+len(pcm)});parts.append(pcm);pos+=len(pcm)
        if i+1<len(plan):gap=np.zeros(round(sr*int(row.get('pause_ms',300))/1000),dtype='<i2');parts.append(gap);pos+=len(gap)
    with wave.open(str(args.out/'voice-master.wav'),'wb') as w:w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes(np.concatenate(parts).tobytes())
    (args.out/'cues.json').write_text(json.dumps({'sample_rate':sr,'duration_s':pos/sr,'paragraphs':cues,'alignment':'paragraph timing only, listening QA required'},indent=2)+'\n')
    print('Rendered local speech:',args.out/'voice-master.wav');return 0
if __name__=='__main__':raise SystemExit(main())
