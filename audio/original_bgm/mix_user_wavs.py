"""Local-only mix of explicitly supplied, authorized PCM WAVs. No third-party service."""
import argparse, math
from pathlib import Path
import numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile

def read(path, rate=48000):
    sr, a = wavfile.read(path)
    if a.ndim == 1:
        a = np.repeat(a[:, None], 2, axis=1)
    if a.ndim != 2 or a.shape[1] != 2:
        raise ValueError("Use a mono or stereo WAV")
    if np.issubdtype(a.dtype, np.unsignedinteger):
        half=(np.iinfo(a.dtype).max+1)/2
        a=(a.astype(np.float64)-half)/half
    elif np.issubdtype(a.dtype, np.signedinteger):
        a=a.astype(np.float64)/abs(np.iinfo(a.dtype).min)
    elif np.issubdtype(a.dtype, np.floating):
        a=a.astype(np.float64)
    else:
        raise ValueError("Unsupported sample format")
    if not np.isfinite(a).all() or len(a)==0:
        raise ValueError("Invalid WAV")
    if sr != rate:
        g=math.gcd(sr,rate)
        a=resample_poly(a,rate//g,sr//g,axis=0)
    return a

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--voice", type=Path, required=True, help="Caller-supplied authorized narration WAV")
    p.add_argument("--music", type=Path, required=True, help="Caller-supplied authorized BGM WAV")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--music-db", type=float, default=-19.5, help="Music RMS relative to active voice (dB)")
    p.add_argument("--fade-ms", type=float, default=300, help="Music fade-in/out length (ms)")
    a=p.parse_args()
    if not -45 <= a.music_db <= 0 or not 0 <= a.fade_ms <= 3000:
        p.error("Music level must be -45..0 dB and fade 0..3000 ms")
    if a.out.resolve() in {a.voice.resolve(),a.music.resolve()}:
        p.error("Output must differ from both input paths")
    if a.out.exists():
        p.error("Output exists; choose a new path")
    v,m=read(a.voice),read(a.music)
    # Keep supplied music intact; crop or silence-pad, do not reconstruct missing source.
    m=np.pad(m[:len(v)],((0,max(0,len(v)-len(m))),(0,0)))
    active=np.max(abs(v),axis=1)>.02
    if not np.any(active):
        raise ValueError("No active narration detected")
    vr=np.sqrt(np.mean(v[active]**2));mr=np.sqrt(np.mean(m[active]**2))
    if mr>1e-9:
        m*=vr/mr*10**(a.music_db/20)
    f=min(len(m)//2,round(a.fade_ms*48))
    if f:
        fade=np.linspace(0,1,f)[:,None]
        m[:f]*=fade
        m[-f:]*=fade[::-1]
    mix=v+m
    gain=min(1,10**(-1.5/20)/max(np.max(abs(mix)),1e-9))
    wavfile.write(a.out,48000,np.rint(np.clip(mix*gain,-1,1)*32767).astype("<i2"))
    print(f"Saved stereo 48 kHz, {len(mix)/48000:.3f}s, peak {20*np.log10(max(np.max(abs(mix*gain)),1e-9)):.2f} dBFS")

if __name__=="__main__":
    main()
