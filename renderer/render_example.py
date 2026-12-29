"""V13 production renderer. Requires actual approved NEW V13 WAVs and matching cues.
Static proof alone never creates MP4; no old narration/cue fallback."""
from pathlib import Path
import argparse,hashlib,json,subprocess as sp,sys,math,wave,concurrent.futures as ft
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent;D=P.parent/'build'/'prenatal-cost';PLAN=P.parent/'examples/prenatal-cost/script.json'
from raster import draw
from scenes_cost import frame,REQUIRED
SR=48000;FPS=30;SPF=1600;W=1080;H=1920
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pcm(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
def wav(p,data):
 with wave.open(str(p),'wb') as f:
  f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(data,-1,1)*32767).astype('<i2').tobytes())
def read16(p):
 with wave.open(str(p),'rb') as f:
  if (f.getnchannels(),f.getsampwidth(),f.getframerate())!=(1,2,SR):raise ValueError('frozen audio must be mono 48k 16-bit')
  return np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').copy()
def prepare(voice_dir,cue_path):
 plan=json.loads(PLAN.read_text(encoding="utf-8"));c=json.loads(cue_path.read_text(encoding="utf-8"))
 if c.get('script_sha256')!=sha(PLAN):raise ValueError('new V13 narration script hash not confirmed')
 if len(c['scenes'])!=10 or len(plan)!=10:raise ValueError('ten new scene cues required')
 paths=[];rows=[];counts=[];amps=[];tracks=[]
 # The frozen sound-master is authoritative; never create second music/voice/padding.
 voice_path=cue_path.parent/'voice-only.wav';mix_path=cue_path.parent/'mix.wav'
 voice=read16(voice_path);mix=read16(mix_path)
 for i,(script,s) in enumerate(zip(plan,c['scenes'])):
  if str(s['id'])!=script['id']:raise ValueError('cue order mismatch')
  p=next((j for j in (voice_dir/(script['id']+'.wav'),voice_dir/f'{i+1:02d}.wav') if j.is_file()),None)
  if p is None:raise ValueError('missing NEW WAV '+script['id'])
  paths.append(p);x=read16(p);d=len(x)/SR
  if d<=.5 or np.sqrt(np.mean((x.astype('f')/32768)**2))<.001:raise ValueError('silent/invalid speech '+str(p))
  ev={k:float(v.get('time_s',v.get('seconds')) if isinstance(v,dict) else v) for k,v in s['events'].items()}
  if any(k not in ev for k in REQUIRED[i]) or any(v<0 or v>=d+.02 for v in ev.values()):raise ValueError('missing/out-of-WAV event '+script['id'])
  n=int(s['frames'])
  if n*SPF<len(x):raise ValueError('authoritative scene frame count truncates speech')
  y=np.pad(x,(0,n*SPF-len(x)))
  en=np.sqrt(np.mean((y.reshape(n,SPF).astype('f')/32768)**2,axis=1));amps.append(np.clip((20*np.log10(en+1e-8)+47)/32,0,1))
  tracks.append(y);counts.append(n);rows.append(ev)
 hashes=[sha(p) for p in paths]
 declared=c.get('voice_sha256')
 if isinstance(declared,dict):declared=[declared.get(p.name,declared.get(s['id'])) for p,s in zip(paths,plan)]
 if hashes!=declared:raise ValueError('new V13 WAV hash mismatch')
 if not np.array_equal(np.concatenate(tracks),voice):raise ValueError('frozen voice-only differs from original PCM + declared scene tails')
 if len(mix)!=len(voice) or len(mix)!=sum(counts)*SPF or c.get('frames',sum(counts))!=sum(counts):raise ValueError('frozen mix/voice/frame length mismatch')
 if c.get('approved',False) is not True:raise ValueError('voice selection not approved')
 D.mkdir(parents=True,exist_ok=True);amp=np.concatenate(amps)
 np.save(D/'amp.npy',amp)
 cfg={'fps':30,'counts':counts,'events':rows,'voice_sha256':hashes,'script_sha256':c['script_sha256'],'cue_sha256':sha(cue_path),'voice_clean_sha256':sha(voice_path),'mix_sha256':sha(mix_path),'frames':sum(counts),'timing_status':c.get('timing_status','not specified')}
 (D/'timing.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2))
 return cfg,mix_path,amp
def render_one(i,cfg,amp):
 counts=cfg['counts'];n=counts[i];offset=sum(counts[:i]);d=n/FPS;c=cfg['events'][i]
 dst=D/f'scene-{i:02d}.mp4';tmp=D/f'scene-{i:02d}.partial.mp4'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size',f'{W}x{H}','-framerate','30','-i','-','-an','-vf','scale=in_range=full:out_range=limited:out_color_matrix=bt709,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-g','60','-movflags','+faststart',str(tmp)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 try:
  last_svg=None;last_bytes=None
  for f in range(n):
   svg=frame(i,f/30,d,float(amp[offset+f]),c)
   if svg!=last_svg:
    last_bytes=draw(svg,W,H);last_svg=svg
   p.stdin.write(last_bytes)
  p.stdin.close()
  if p.wait():raise RuntimeError('scene render fail')
 except BaseException:p.kill();p.wait();raise
 tmp.replace(dst)
 print('rendered',i,n,flush=True)
def proof():
 D.mkdir(parents=True,exist_ok=True);sheet=Image.new('RGB',(5*360,2*662),'white');label=ImageDraw.Draw(sheet)
 for i,keys in enumerate(REQUIRED):
  # Placeholder UI events ONLY to test static layout. Never used for render.
  cues={k:j*.24 for j,k in enumerate(keys)}
  s=frame(i,7,8,0,cues);im=Image.frombytes('RGBA',(360,640),draw(s,360,640),'raw','BGRA').convert('RGB')
  im.save(D/f'proof-{i+1:02d}.png');x=i%5*360;y=i//5*662;sheet.paste(im,(x,y));label.text((x+4,y+640+3),f'Scene {i+1} • static only',fill='black')
 sheet.save(D/'V13-static-phone.png',optimize=True);print(D/'V13-static-phone.png')
def main():
 a=argparse.ArgumentParser();a.add_argument('--proof',action='store_true');a.add_argument('--voice-dir',type=Path);a.add_argument('--cues',type=Path);a.add_argument('--jobs',type=int,default=2);v=a.parse_args()
 if v.proof:proof();return
 if not v.voice_dir or not v.cues:raise SystemExit('NEW V13 WAVs and V13 cue file required; no muted video')
 cfg,mix_path,amp=prepare(v.voice_dir,v.cues)
 with ft.ThreadPoolExecutor(max_workers=max(1,min(3,v.jobs))) as pool:list(pool.map(lambda i:render_one(i,cfg,amp),range(10)))
 ls=D/'concat.txt';ls.write_text(''.join(f"file 'scene-{i:02d}.mp4'\n" for i in range(10)))
 out=D/'prenatal-cost-example.mp4'
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(ls),'-i',str(mix_path),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',str(out)],check=True)
 d=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out)]));v=next(s for s in d['streams'] if s['codec_type']=='video');a=next(s for s in d['streams'] if s['codec_type']=='audio')
 assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1080,1920,'30/1',cfg['frames'])
 assert abs(float(a['duration'])-cfg['frames']/30)<.1
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
 (D/'qa.json').write_text(json.dumps({'technical_pass':True,'frames':cfg['frames'],'duration':cfg['frames']/30,'actual_voice_sha256':cfg['voice_sha256'],'script_sha256':cfg['script_sha256'],'cue_sha256':cfg['cue_sha256'],'manual_visual_and_audio':'PENDING'},indent=2));print(out)
if __name__=='__main__':main()
