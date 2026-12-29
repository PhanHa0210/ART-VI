# Original ART backing track: Bước nhỏ

This folder contains **source code only** for an original instrumental created for the ART video workflow. No recorded music, voice, samples, third-party sound effects or external soundtrack are included. Every note and sound in this piece is produced from its original score and seeded procedural synthesis (no external input or network access).

## Requirements
Python 3.12 and the following libraries, with the versions used for the original render.

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0
python art_bgm104.py
```

Output is written next to the script: a 16-second stereo WAV (48 kHz, signed 16-bit PCM) and a source metadata JSON. They are ignored by Git; do not commit generated audio.

## Creative controls
- `BPM=104` controls the beat duration; the original track is a fixed 16-second, seven-bar edit.
- `bars` stores the original harmony and short motif.
- `add` controls note starts, duration, MIDI pitch, gain, stereo position and instrument.
- Original seed 861043 fixes the procedural percussion.
- `S=48000`, `D=16.0`: sample rate and clip duration.
- Level normalization sets RMS to about -19 dBFS while respecting -3 dBFS peak headroom.
- Keep the original values to reproduce the prior ART version. Edits to tempo, duration or notes create a different render.

The optional mixer in this folder accepts narration and music WAVs supplied explicitly by the caller. It does not contain, include, access, or generate any personal voice data. Supply only audio you are authorized to use.
