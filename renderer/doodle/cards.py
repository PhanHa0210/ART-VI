"""Hand-drawn title, amount rows and result slip."""
from .ink import (COLORS, CORAL, GOLD, INK, MOTION, STAGE, STROKE, WHITE,
                  group, heart, lettering, oval, path, poses, progress)

ICONS = ("coin", "calendar", "photo", "heart")

# The offline editor and the video renderer share these text boxes.
# Each box uses the baseline-independent ink center of a Vietnamese label.
FIELDS = {
    "first": (360, 450, 78, 518, "center", 1.2, INK),
    "second": (360, 545, 79, 505, "center", 1.3, INK),
    "label": (360, 349, 57, 368, "center", 1.1, INK),
    "left1": (207, 442, 43, 143, "left", .65, INK),
    "right1": (551, 442, 50, 190, "right", 1, INK),
    "left2": (207, 511, 43, 143, "left", .65, INK),
    "right2": (551, 511, 50, 190, "right", 1, INK),
    "amount": (360, 586, 76, 348, "center", 1.7, INK),
    "note": (360, 696, 35, 414, "center", .65, COLORS["caption"]),
}


def small_icon(name):
    if name == "heart":
        return heart(0, 0, 1.25)
    if name == "calendar":
        return (path("M-16 -10 Q-17 -15 -9 -14 L12 -14 Q17 -14 16 -8 L16 12 Q15 17 8 16 L-12 16 Q-17 15 -16 9Z", WHITE, 3)
                + path("M-16 -5 L-16 -11 Q-15 -15 -10 -14 L12 -14 Q17 -14 16 -5Z", CORAL, 2.7)
                + path("M-8 -18 v8 M8 -18 v8", width=3.2) + heart(0,6,.57))
    if name == "photo":
        return (path("M-17 -16 L16 -17 L17 16 L-16 16Z", WHITE, 3)
                + path("M-11 -10 H11 V7 H-11Z", INK, 2) + heart(0,-1,.62))
    if name == "coin":
        return (oval(0,0,16,16,GOLD,STROKE["icon"]) + path("M-10 -2 Q-8 -11 1 -10", width=STROKE["detail"], ink=WHITE)
                + path("M-3 -3 l4 -3 v12 M-3 6 h8", width=2.9))
    raise ValueError(f"Unknown icon: {name}")


def dash(y):
    return "".join(path(f"M{x} {y + (i % 3) * .5} l9 -.3",width=STROKE["divider"],ink=COLORS["divider"])
                   for i,x in enumerate(range(163,554,19)))


def underline(accent):
    return path("M-121 2 Q-53 -9 58 -6 Q108 -5 122 -2 Q47 -3 -95 9Z", accent, 0)


def highlight(accent):
    return path("M-168 -9 Q-59 -19 157 -12 L169 9 Q11 6 -164 17Z", accent, 0)


def headline(episode, f):
    first, second = episode["title"]
    opacity = 1 - progress(f, 65, 7)
    top = lettering(first, *FIELDS["first"])
    bottom = lettering(second, *FIELDS["second"])
    top += group(underline(episode["accent"]), 360, 608, -1, progress(f,3,9), 1)
    return group(top + group(bottom,0,8*(1-progress(f,0,5))), opacity=opacity)


def tape(accent):
    body = path("M-58 -15 L57 -14 L53 -8 L58 -4 L53 0 L58 5 L54 10 L57 16 "
                "Q-8 14 -58 16 L-54 11 L-58 5 L-54 1 L-58 -4 L-54 -9Z", accent, 2.7)
    return body + "".join(path(f"M{x} 6 l7 -12",width=3,ink=WHITE) for x in range(-45,48,17))


def paper(accent):
    shape = path("M-223 -169 Q-220 -184 -202 -182 Q-58 -185 81 -181 "
                 "L207 -183 Q226 -182 225 -162 Q223 -75 227 13 L224 148 "
                 "L191 182 Q48 180 -43 183 Q-115 182 -210 183 "
                 "Q-227 181 -225 162 L-223 47 Q-226 -45 -223 -169Z", COLORS["card"])
    shape += path("M191 182 Q197 164 192 149 Q210 151 224 148", accent, STROKE["fold"])
    return shape + group(tape(accent), 0, -181, -4)


def card_base(accent, label=""):
    """Shared paper, title and rule. Coordinates are in the scene viewBox."""
    return (group(paper(accent), STAGE["center"], STAGE["cardY"])
            + lettering(label, *FIELDS["label"]) + dash(STAGE["dividerY"]))


def mount_card(layer, f):
    local = f - MOTION["cardIn"]
    if local < 0:
        return ""
    dy = poses(local, MOTION["cardOffsets"])
    return group(layer, 0, dy, opacity=progress(local, -1, MOTION["rowFrames"]))


def reveal(layer, f, start):
    if f < start:
        return ""
    q = progress(f, start, MOTION["rowFrames"])
    return group(layer, 0, MOTION["rowLift"] * (1-q), opacity=.2+.8*q)


def row(number, icon, label, value, f, start):
    if f < start:
        return ""
    left = FIELDS[f"left{number}"]
    shape = group(small_icon(icon), 175, left[1], -7)
    shape += lettering(label, *left)
    shape += lettering(value, *FIELDS[f"right{number}"])
    return reveal(shape, f, start)


def result_layer(amount, accent, f):
    at = MOTION["result"]
    if f < at:
        return ""
    return (group(highlight(accent), STAGE["center"],600,-1,progress(f,at-1,8),1)
            + group(lettering(amount, *FIELDS["amount"]), opacity=progress(f,at,5)))


def slip(episode, f):
    if f < MOTION["cardIn"]:
        return ""
    accent = episode["accent"]
    layer = card_base(accent, episode["label"])
    for i, start in enumerate(MOTION["rowStarts"]):
        layer += row(i+1, *episode["rows"][i], f, start)
    layer += result_layer(episode["amount"], accent, f)
    if 6 <= f - MOTION["result"] <= 22:
        layer += path("M550 562 l12 -11 M557 577 l16 -3 M168 563 l-11 -10 M164 579 l-16 -4",width=4)
    layer += lettering(episode.get("note", "Ví dụ minh họa"), *FIELDS["note"])
    return mount_card(layer, f)
