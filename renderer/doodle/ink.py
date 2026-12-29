"""Hand lettering and drawing tools in the renderer's 720 × 1280 viewBox."""
from functools import lru_cache
import json
from pathlib import Path
import unicodedata

from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[2]
STYLE = json.loads((ROOT / "assets/ui/style-tokens.json").read_text(encoding="utf-8"))
COLORS = STYLE["colors"]
STAGE = STYLE["stage"]
MOTION = STYLE["motion"]
STROKE = STYLE["stroke"]
BOXES = {name: tuple(box) for name, box in STYLE["boxes"].items()}


def card_motion_box():
    """Keep a fixed crop for the whole entrance, including the overshoot."""
    x, y, w, h = BOXES["card"]
    shifts = [dy for _, dy in MOTION["cardOffsets"]]
    return x, y + min(shifts), w, h + max(shifts) - min(shifts)


BOXES["cardMotion"] = card_motion_box()
INK = COLORS["ink"]
WHITE = COLORS["white"]
YELLOW = COLORS["yellow"]
PEACH = COLORS["peach"]
CORAL = COLORS["coral"]
GOLD = COLORS["gold"]
MINT = COLORS["mint"]
PINK = COLORS["pink"]
FONT = TTFont(ROOT / "assets/fonts" / STYLE["font"])
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()


def svg(body, box, scale=1):
    x, y, w, h = box
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(w*scale)}" height="{round(h*scale)}" '
            f'viewBox="{x} {y} {w} {h}" stroke-linecap="{STROKE["cap"]}" stroke-linejoin="{STROKE["join"]}">'
            f'{body}</svg>')


def path(d, fill="none", width=STYLE["outline"], ink=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="{width}"/>'


def oval(x, y, rx, ry, fill=INK, width=0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" '
            f'fill="{fill}" stroke="{INK}" stroke-width="{width}"/>')


def group(body, x=0, y=0, angle=0, sx=1, sy=None, opacity=1):
    if not body or opacity <= 0:
        return ""
    if sy is None:
        sy = abs(sx)
    return (f'<g transform="translate({x:g} {y:g}) rotate({angle:g}) '
            f'scale({sx:g} {sy:g})" opacity="{opacity:g}">{body}</g>')


@lru_cache(maxsize=256)
def glyph(char):
    letter = GLYPHS[CMAP[ord(char)]]
    pen = SVGPathPen(GLYPHS)
    letter.draw(pen)
    bounds = BoundsPen(GLYPHS)
    letter.draw(bounds)
    return pen.getCommands(), bounds.bounds, letter.width


@lru_cache(maxsize=256)
def shape_text(label):
    parts, boxes = [], []
    cursor = 0
    for char in unicodedata.normalize("NFC", label):
        if ord(char) not in CMAP:
            raise ValueError(f"Patrick Hand thiếu ký tự {char!r}")
        d, bounds, advance = glyph(char)
        if bounds:
            left, bottom, right, top = bounds
            boxes.append((cursor + left, bottom, cursor + right, top))
            parts.append(f'<path transform="translate({cursor} 0)" d="{d}"/>')
        cursor += advance
    if not boxes:
        raise ValueError("Chữ cần có ít nhất một ký tự hiển thị")
    left = min(b[0] for b in boxes)
    right = max(b[2] for b in boxes)
    middle = (max(b[3] for b in boxes) + min(b[1] for b in boxes)) / 2
    return "".join(parts), left, right, middle


@lru_cache(maxsize=256)
def lettering(label, x, y, size, width, align="center", weight=0.65, color=INK):
    """Center on actual ink bounds, including Vietnamese stacked diacritics."""
    if not label:
        return ""
    body, left, right, middle = shape_text(label)
    scale = min(size / FONT["head"].unitsPerEm, width / (right - left))
    origin = {"left": left, "center": (left + right) / 2, "right": right}[align]
    return (f'<g fill="{color}" stroke="{color}" stroke-width="{weight / scale:g}" '
            f'transform="translate({x - origin * scale:g} {y + middle * scale:g}) '
            f'scale({scale:g} {-scale:g})">{body}</g>')


def heart(x, y, scale=1, angle=0):
    shape = path("M0 10 C-25 -3 -9 -18 0 -7 C10 -20 23 -4 0 10Z", CORAL, 2.9)
    return group(shape, x, y, angle, scale)


def glint(x, y, scale=1):
    star = path("M0 -15 Q2 -2 11 0 Q2 2 0 15 Q-2 3 -11 0 Q-3 -2 0 -15Z", GOLD, 2.8)
    return group(star, x, y, 9, scale)


def progress(frame, start, duration):
    return min(1, max(0, (frame - start) / duration))


def poses(frame, keys):
    """Held drawings with linear in-betweens at the caller's exposure rate."""
    if frame <= keys[0][0]:
        return keys[0][1]
    for (a, start), (b, stop) in zip(keys, keys[1:]):
        if frame <= b:
            return start + (stop - start) * (frame - a) / (b - a)
    return keys[-1][1]
