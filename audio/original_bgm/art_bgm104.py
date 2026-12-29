"""Original 16-second ART instrumental 'Bước nhỏ' (104 BPM).
Fully procedural original note sequence and oscillator/noise tones, no external source.
Stereo 48k; plucks, marimba-like gentle motif, soft chord pad, bass, tactile light percussion."""
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent;S=48000;D=16.0;N=round(D*S);BPM=104;B=60/BPM
rng=np.random.default_rng(861043)
mix=np.zeros((N,2),np.float64);events=[]
def add(start, dur, midi, gain, pan, kind):
 i=round(start*S);n=min(round(dur*S),N-i)
 if n<=0:return
 t=np.arange(n)/S;x=np.zeros(n);w=2*np.pi*440*2**((midi-69)/12)*t
 if kind=='pluck':
  # Plucked wooden strings modeled with independently decaying harmonic modes.
  for h in range(1,7):
   x+=np.sin(h*w+.07*h)*np.sin(.27*np.pi*h)/(h**1.45)*np.exp(-(3.4+h*2.2)*t)
  x+=.034*sosfilt(butter(2,[850,3850],btype='bandpass',fs=S,output='sos'),rng.normal(size=n))*np.exp(-65*t)
  env=np.minimum(1,t/.006)
 elif kind=='marimba':
  x=np.sin(w)*np.exp(-t/.21)+.17*np.sin(w*3.985+.2)*np.exp(-t/.054)+.04*np.sin(w*9.98)*np.exp(-t/.018)
  env=np.minimum(1,t/.009)
 elif kind=='pad':
  x=.78*np.sin(w)+.12*np.sin(w*1.0017+.25)+.09*np.sin(2*w+.2)
  env=np.minimum(1,t/.19)
 elif kind=='bass':
  x=(np.sin(w)+.19*np.sin(2*w+.16)*np.exp(-t/.23))*np.exp(-t/.32)
  env=np.minimum(1,t/.014)
 elif kind=='kick':
  x=np.sin(2*np.pi*(54*t+1.1*(1-np.exp(-40*t))))*np.exp(-t/.052);env=np.minimum(1,t/.005)
 elif kind=='wood':
  x=(.70*np.sin(2*np.pi*630*t)+.16*np.sin(2*np.pi*1090*t)+.13*rng.normal(size=n))*np.exp(-t/.026)
  env=np.minimum(1,t/.0035)
 elif kind=='brush':
  x=sosfilt(butter(2,[2100,6500],btype='bandpass',fs=S,output='sos'),rng.normal(size=n))*np.exp(-t/.021)
  env=np.minimum(1,t/.0045)
 else:raise ValueError(kind)
 release=.20 if kind=='pad' else .022
 env*=np.minimum(1,np.maximum(0,(dur-t)/release));x*=env*gain
 p=(pan+1)*np.pi/4
 mix[i:i+n,0]+=x*np.cos(p);mix[i:i+n,1]+=x*np.sin(p)
 events.append({'seconds':round(start,6),'kind':kind,'midi':midi,'gain':gain,'pan':pan,'duration_s':dur})
# Original two-phrase harmonic progression in F major.
# Sparse syncopated pluck rhythm with a short, airy five-note idea on marimba.
bars=[
 (41,[57,60,62,65],[69,72,74,72,67]), # F6
 (45,[55,60,64,69],[69,67,64,67,72]), # Am7
 (46,[57,62,65,69],[70,72,74,77,74]), # Bbmaj7
 (48,[55,60,62,67],[72,69,67,65,67]), # C add9
 (41,[57,60,65,67],[69,72,74,72,67]),
 (38,[57,60,65,69],[69,65,67,69,72]), # Dm7
 (46,[57,62,65,69],[70,74,72,69,67]),
 (48,[55,60,64,67],[67,69,65,64,65])
]
for k in range(7):
 root,ch,motif=bars[k];off=k*4*B
 # Harmonic warmth behind the rhythmic articulation, sustained but light.
 for j,nt in enumerate(ch):add(off+.02,4*B+.08,nt,.018 if j==0 else .012,(-.5+j/3), 'pad')
 for q,nt,vel in [(0,root,.105),(1.76,root+7,.046),(2.52,root+12,.064)]:
  add(off+q*B,.73,nt,vel,0,'bass')
 for q,loud in [(0,.85),(.79,.55),(1.52,.83),(2.67,.62),(3.35,.47)]:
  for j,nt in enumerate(ch[:3]):
   add(off+q*B+j*.012,.40,nt,.040*loud/(1+j*.15),-.32 if j%2==0 else -.11,'pluck')
 # Repeat motif on selected bars only; answer phrase softer.
 if k in [0,2,4,6]:
  for j,(q,nt) in enumerate(zip([.36,1.10,1.68,2.76,3.33],motif)):
   add(off+q*B,.52,nt,.055*(.75 if j==4 else 1),.34,'marimba')
 else:
  for q,nt in zip([1.41,3.18],motif[1:3]):add(off+q*B,.42,nt,.037,.27,'marimba')
 for q,vel in [(0,.060),(2,.042)]:add(off+q*B,.14,0,vel,0,'kick')
 for q,vel in [(1,.026),(3,.021)]:add(off+q*B,.105,0,vel,.18,'wood')
 for q,vel in [(.50,.016),(1.5,.011),(2.50,.017),(3.5,.012)]:add(off+q*B,.07,0,vel,-.14 if q<2 else .14,'brush')
# Very short room-like reflection from the generated material itself.
dry=mix.copy()
for d,g in [(.031,.072),(.089,.037)]:
 i=round(d*S);mix[i:,0]+=g*dry[:-i,1];mix[i:,1]+=g*dry[:-i,0]
mix=sosfilt(butter(2,[52,5800],fs=S,btype='bandpass',output='sos'),mix,axis=0)
f0=round(.035*S);f1=round(.55*S);mix[:f0]*=np.linspace(0,1,f0)[:,None];mix[-f1:]*=np.linspace(1,0,f1)[:,None]
# Conservative headroom for speech mixing; actual relative gain managed by editor.
rms=np.sqrt(np.mean(mix*mix));peak=np.max(abs(mix));mix*=min(10**(-19/20)/rms,10**(-3/20)/peak)
out=P/'ART-Buoc-Nho-104BPM-original.wav';wavfile.write(out,S,np.rint(np.clip(mix,-1,1)*32767).astype('<i2'))
meta={'title':'Bước nhỏ','bpm':BPM,'duration_seconds':D,'sample_rate':S,'channels':2,'source':'Original ART composition; all notes, waveforms and percussion synthesized locally; no imitation, borrowed sequence or outside recording','peak_dbfs':float(20*np.log10(max(abs(mix).max(),1e-9))),'rms_dbfs':float(20*np.log10(np.sqrt(np.mean(mix*mix)))),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'events':events}
(P/'ART-Buoc-Nho-104BPM-source.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print({k:v for k,v in meta.items() if k!='events'})
