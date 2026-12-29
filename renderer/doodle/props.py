"""Props and their contact poses. Origin at the center of the ground line."""
from math import cos, pi

from .ink import CORAL, GOLD, MINT, STAGE, STYLE, WHITE, glint, group, heart, oval, path, poses

MATERIALS = STYLE["materials"]


def contacts(left, right):
    """Convert two prop-local grip positions to the actors' mirrored arm spaces."""
    return (None if left is None else (STAGE["center"] + left[0] - STAGE["bap"], left[1]),
            None if right is None else (STAGE["bong"] - STAGE["center"] - right[0], right[1]))


def coin(frame):
    if not 26 <= frame < 58:
        return ""
    t = (frame - 26) / 32
    height = -83 - 142 * 4 * t * (1 - t)
    spin = max(.16, abs(cos(pi * 3 * t)))
    circle = oval(0, 0, 19, 20, GOLD, 3.8)
    circle += path("M-12 0 Q-8 -15 5 -12 M10 6 l-4 5", width=3, ink=MATERIALS["coinLight"])
    circle += path("M-3 -4 l4 -3 1 13 m-5 0 h9", width=2.8)
    shine = ""
    if 34 <= frame <= 50:
        shine = glint(-39, height - 9, .68) + glint(38, height + 12, .48)
    return shine + group(circle, 15 * (t - .5), height, -15 + 45 * t, spin, 1)


def purse(f):
    press = poses(f, [(0,0), (13,0), (20,1), (24,1), (27,-.35), (33,0), (56,0), (60,.65), (65,0)])
    opening = poses(f, [(0,0), (22,0), (26,1), (30,.85), (55,.85), (60,1), (64,0)])
    # The rear lining, falling coin, front lip and brass clasp occlude in that order.
    lip = -70 + press * 11 + opening * 12
    back = -70 + press * 11 - opening * 22
    art = path(f"M-49 {lip} Q-45 {back-14} 0 {back-11} Q50 {back-14} 49 {lip} L24 -14 H-31Z",
               MATERIALS["lining"])
    art += path(f"M-45 {lip} Q-48 {back-8} 29 {back-9} Q50 {back-8} 47 {lip}", width=6, ink=GOLD)
    art += oval(9, back - 12, 7, 7.5, GOLD, 3.5) + coin(f)
    art += path(f"M-45 {lip} C-78 -7 -53 0 -17 -2 Q18 0 41 -3 Q72 -9 46 {lip} Q0 {lip-14} -45 {lip}Z", CORAL)
    art += path(f"M-44 {lip+4} Q-4 {lip-6} 46 {lip+4} L47 {lip-4} Q0 {lip-15} -45 {lip-4}Z", GOLD, 3.6)
    art += oval(-6, lip - 12, 7, 7, GOLD, 3.5)
    art += heart(1, -28, .83, -7)
    art += path("M-41 -32 l-1 4 m1 8 l1 3 M41 -31 l1 4 M42 -21 l-1 3", width=2.8, ink=MATERIALS["seam"])
    return art, *contacts((-44, lip + 3), (46, lip + 4))


def printer(f):
    rise = poses(f, [(0,0), (16,0), (21,.31), (25,.31), (32,.68), (36,.68), (43,1), (48,.96)])
    photo = path("M-44 0 L-45 -85 Q-44 -92 -37 -92 L41 -91 Q45 -90 44 -83 L44 0Z", WHITE)
    photo += path("M-36 -82 L35 -81 L34 -19 L-35 -20Z", MATERIALS["photo"], 3.2)
    photo += path("M-23 -35 Q-1 -17 25 -36 L6 -72 Q-1 -76 -6 -72Z", MATERIALS["print"], 0)
    photo += heart(0,-46,1,-10)
    photo += path("M-29 -74 h8 M-29 -67 h4 M24 -28 h5", width=2, ink=WHITE)
    device = path("M-59 -50 Q-59 -67 -44 -68 L44 -68 Q58 -68 58 -48 L58 -12 Q57 -1 42 -2 L-42 -1 Q-60 -1 -59 -14Z", MINT)
    device += path("M-48 -55 Q-4 -57 48 -55", width=7)
    device += (f'<clipPath id="slot"><rect x="-64" y="-196" width="128" height="141"/></clipPath>'
               f'<g clip-path="url(#slot)">{group(photo,0,36-rise*91,-3*rise)}</g>')
    device += path("M-40 -24 h8 m8 0 h9 M-39 -17 h22", width=3.2)
    device += oval(34, -24, 9, 9, GOLD if rise == 0 else CORAL, 3.2)
    if 42 <= f < 67:
        device += glint(-65, -133, .68) + glint(56, -155, .84)
    press = 10 if 14 <= f <= 20 else 0
    return device, (65, -40), (70 + press, -34 + press)


def calculator(f):
    press = 0
    for k in (13, 26, 39, 52):
        if k <= f < k + 5:
            press = 1 if k in (13, 39) else 2
    art = path("M-56 -76 Q-54 -90 -41 -90 L43 -91 Q56 -90 56 -78 L58 -16 Q59 -3 43 -2 L-41 -1 Q-58 0 -58 -15Z", MATERIALS["calculator"])
    art += path("M-41 -75 Q-2 -77 40 -75 L41 -51 Q0 -49 -41 -51Z", MATERIALS["display"], 3)
    for i, key in enumerate([-33, -11, 11, 33]):
        for row in range(2):
            active = row == 0 and ((press == 1 and i == 0) or (press == 2 and i == 3))
            art += oval(key, -36 + row * 19 + 3 * active, 7, 5 if active else 6.4,
                        GOLD if i == 3 else WHITE, 2.8)
    for i, start in enumerate((13,26,39,52)):
        if f >= start:
            art += heart(-26 + i * 17, -63, .52)
    if 52 <= f < 75:
        art += glint(-43,-115,.71) + glint(42,-127,.88)
    return art, (85,-33) if press==1 else (69,-47), (85,-33) if press==2 else (69,-47)


PROPS = {"wallet": purse, "print": printer, "sum": calculator}
