"""Short, dry prop sounds synthesized at the animation's contact frames."""
import numpy as np
from scipy.signal import butter, sosfilt

from .scenes import FPS, FRAMES

RATE = 48000


def sound_track(episode):
    prop = episode["prop"]
    layout = episode.get("layout", "duo")
    if layout not in ("duo", "cover"):
        prop = "none"
    rng = np.random.default_rng(480)
    mix = np.zeros(FRAMES * RATE // FPS)

    def add(frame, signal, gain):
        start = round(frame * RATE / FPS)
        signal = signal / max(1e-6, np.max(np.abs(signal)))
        mix[start:start + len(signal)] += signal * gain

    def pop(frame, pitch, gain, length=.13, sweep=1.7):
        t = np.arange(round(length * RATE)) / RATE
        phase = 2 * np.pi * pitch * (t + sweep * .021 * (1 - np.exp(-t/.021)))
        level = np.exp(-t * 6 / length) * (1 - np.exp(-t * 1200))
        add(frame, level * (np.sin(phase) + .21 * np.sin(2.08 * phase)), gain)

    def rustle(frame, length, gain, band):
        t = np.arange(round(length * RATE)) / RATE
        noise = sosfilt(butter(2, band, fs=RATE, btype="bandpass", output="sos"), rng.normal(size=len(t)))
        add(frame, noise * np.sin(t * np.pi / length)**1.4 * (.8+.2*np.cos(137*t)), gain)

    def metallic(frame, gain):
        t = np.arange(round(.42 * RATE)) / RATE
        ring = sum(np.sin(2*np.pi*hz*t)*np.exp(-decay*t)
                   for hz, decay in [(1417,17),(2240,28),(3609,38)])
        add(frame, ring * (1-np.exp(-1500*t)), gain)

    rustle(3,.26,.18,(1300,4900))
    if prop == "wallet":
        pop(20,142,.27)
        pop(26,385,.46,.16,-.65)
        metallic(27,.27)
        metallic(58,.29)
        pop(63,178,.35)
    elif prop == "print":
        pop(14,242,.35)
        for n in [16,26,37]:
            rustle(n,.2,.22,(550,2600))
            pop(n,157,.17,.16,.2)
        pop(43,464,.32,.16,-.68)
    elif prop == "sum":
        for n in [13,26,39,52]:
            pop(n,236,.38,.08)
            rustle(n,.033,.28,(900,4500))
            pop(n+1.5,405,.18,.05)
    if layout in ("cover", "result", "dialogue"):
        if layout != "cover":
            pop(74, 316, .29, .12, -.44)
        if layout == "result":
            metallic(78, .27)
        return mix.astype("float32")
    rustle(72,.31,.31,(420,3300))
    pop(78,155,.27)
    for n in [90,119]:
        pop(n,316,.29,.12,-.44)
        rustle(n,.085,.15,(1200,4300))
    rustle(148,.25,.24,(900,4700))
    metallic(153,.32)
    pop(153,274,.30,.16,-.56)
    if "cry" in (episode.get("bap"), episode.get("bong")) or ("bap" not in episode and prop == "sum"):
        for n in [177,186,195]:
            pop(n,194,.29,.17,.91)
    else:
        pop(176,384,.30,.2,-.66)
        pop(185,145,.21)
    return mix.astype("float32")
