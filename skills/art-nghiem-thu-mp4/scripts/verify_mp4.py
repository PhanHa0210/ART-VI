#!/usr/bin/env python3
"""Technical evidence checker for final ART 2D MP4; manual review remains required."""
import argparse, json, re, subprocess, sys, math
from pathlib import Path
from fractions import Fraction

def run(a,allow=False):
    p=subprocess.run(a,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if p.returncode and not allow:raise RuntimeError(p.stderr[-1400:] or str(p.returncode))
    return p
def metric_duration(s, fallback):
    try:return float(s.get('duration',fallback))
    except (TypeError,ValueError):return float(fallback)
def main():
    pa=argparse.ArgumentParser(description=__doc__);pa.add_argument('video',type=Path);pa.add_argument('--out',type=Path,required=True);pa.add_argument('--duration',type=float);pa.add_argument('--fps',type=float);pa.add_argument('--silent',action='store_true');pa.add_argument('--captions',type=Path);pa.add_argument('--review',type=Path);a=pa.parse_args()
    a.out.mkdir(parents=True,exist_ok=True); p=a.video; errors=[]; warnings=[]; meters={}
    try:
        d=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-count_frames','-of','json',str(p)]).stdout)
        v=next(x for x in d['streams'] if x['codec_type']=='video'); aud=[x for x in d['streams'] if x['codec_type']=='audio']; dur=metric_duration(v,d['format']['duration']);fps=float(Fraction(v['avg_frame_rate'])); w,h=v['width'],v['height'];n=int(v.get('nb_read_frames',0))
        meters.update(width=w,height=h,fps=fps,frames_decoded=n,duration=dur,codec=v['codec_name'],audio_streams=len(aud))
        if p.suffix.lower()!='.mp4' or 'mp4' not in d['format']['format_name']:errors.append('output is not MP4')
        if (w*16!=h*9):errors.append('frame is not 9:16')
        if w<360 or h<640:errors.append('below phone proof floor 360×640')
        if w<720:warnings.append('preview-sized, not necessarily final production resolution')
        if v.get('sample_aspect_ratio') not in (None,'N/A','1:1'):errors.append('non-square sample aspect ratio')
        if n<=0 or fps<=0 or abs(n/fps-dur)>max(.12,2/fps):errors.append('frame count/duration mismatch, VFR or missing frames')
        if a.fps is not None and abs(fps-a.fps)>.1:errors.append('fps differs from brief')
        if a.duration is not None and abs(dur-a.duration)>max(.12,2/fps):errors.append('duration differs from brief')
        dec=run(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:v:0','-map','0:a?','-f','null','-'],allow=True)
        if dec.returncode:errors.append('full MP4 decode failed: '+dec.stderr[-500:])
        if not aud and not a.silent:errors.append('required audio missing')
        if aud:
            ad=metric_duration(aud[0],d['format']['duration']);meters['audio_duration']=ad;meters['audio_rate']=aud[0].get('sample_rate')
            if abs(ad-dur)>.2:errors.append('audio and video duration differ >0.2s')
            vol=run(['ffmpeg','-hide_banner','-i',str(p),'-map','0:a:0','-af','volumedetect','-vn','-f','null','-'],allow=True).stderr
            for name in ('mean_volume','max_volume'):
                m=re.search(rf'{name}:\s*([-\d.]+|-inf) dB',vol)
                if m:meters[name+'_dbfs']=float(m.group(1)) if m.group(1)!='-inf' else '-inf'
            peak=meters.get('max_volume_dbfs'); mean=meters.get('mean_volume_dbfs')
            if not a.silent and (mean=='-inf' or isinstance(mean,(int,float)) and mean<-65):errors.append('required audio effectively silent')
            if isinstance(peak,(int,float)) and peak>=-.1:warnings.append('peak near digital ceiling, listen for clipping')
            if a.silent and isinstance(mean,(int,float)) and mean>-55:errors.append('silent brief has audible audio')
        if a.captions:
            txt=a.captions.read_text(encoding='utf-8-sig');pat=r'(\d\d):(\d\d):(\d\d)[.,](\d{3})\s*-->\s*(\d\d):(\d\d):(\d\d)[.,](\d{3})'
            rows=re.findall(pat,txt);last=-1
            def sec(x):return int(x[0])*3600+int(x[1])*60+int(x[2])+int(x[3])/1000
            for r in rows:
                st,en=sec(r[:4]),sec(r[4:])
                if st<last-.005 or en<=st or en>dur+.10:errors.append('subtitle sequence/timing outside video or overlaps')
                last=en
            if not rows:errors.append('no parsed subtitle timings')
            meters['subtitle_cues']=len(rows)
            if '\ufffd' in txt:errors.append('subtitle contains replacement glyph')
        # Board sampled from real decode, each thumbnail exactly phone-size; pad last row as needed.
        count=min(12,max(1,math.ceil(dur/2))); grid=f'4x{math.ceil(count/4)}'; rate=count/dur
        filt=f'fps={rate:.9f},scale=360:640,tile={grid}:padding=4:margin=4:color=white:nb_frames={count}'
        board=a.out/'phone-board.jpg'
        rc=run(['ffmpeg','-v','error','-y','-i',str(p),'-vf',filt,'-frames:v','1','-q:v','3',str(board)],allow=True)
        if rc.returncode or not board.exists() or board.stat().st_size==0:errors.append('no phone-size evidence board')
        meters['phone_sample_count']=count
    except Exception as exc:errors.append(str(exc))
    review={}
    if a.review:
        try:review=json.loads(a.review.read_text(encoding='utf-8'))
        except Exception as exc:errors.append('review file invalid: '+str(exc))
    flags=['static','phone_visual','motion','audio_listened','caption_content','factual_and_brief']
    missing=[key for key in flags if review.get(key) is not True]
    if any(review.get(key) is False for key in flags):errors.append('manual reviewer recorded failure')
    if not review.get('reviewer') or not review.get('notes'):missing.append('reviewer/notes absent')
    state='FAIL' if errors else ('PENDING_MANUAL' if missing else 'PASS')
    result={'status':state,'technical_pass':not errors,'input':str(p),'measurements':meters,'errors':errors,'warnings':warnings,'manual_pending':missing,'review':review}
    (a.out/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2));return 1 if errors else (2 if missing else 0)
if __name__=='__main__': sys.exit(main())
