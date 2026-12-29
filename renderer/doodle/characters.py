"""Bắp and Bông. Both local rigs look right, with feet anchored at (0, 0)."""
from math import cos, radians, sin

from .ink import CORAL, GOLD, MINT, PEACH, PINK, STYLE, WHITE, YELLOW, group, oval, path

FLOOR = STYLE["floor"]
MOODS = ("look", "joy", "oops", "push", "cry")


def eyes(mood, blink):
    if blink:
        return path("M-22 0 q5 4 10 0 M13 0 q5 4 10 0", width=3.7)
    if mood == "joy":
        return path("M-23 1 Q-18 -9 -12 0 M13 0 Q19 -9 24 1", width=3.9)
    if mood in ("push","cry"):
        return path("M-23 -5 l10 6 -10 4 M23 -5 l-9 6 9 4", width=3.8)
    if mood == "oops":
        return (oval(-18, 1, 3.6, 5) + oval(18, 0, 3.7, 4.8)
                + path("M-26 -13 q4 -5 9 -4 M17 -17 q6 0 9 4", width=3))
    return oval(-18, 0, 3.5, 4.2) + oval(18, -1, 3.35, 4.1)


def face(bunny, mood, blink, glance):
    pink = PINK if bunny else PEACH
    drawing = oval(-30, 8, 11.5, 8.5, pink) + oval(29, 7, 10, 8, pink)
    drawing += eyes(mood, blink)
    if bunny:
        if mood in ("oops", "push", "cry"):
            drawing += oval(0, 10, 4.2, 5.8, "#ed9e8e", 3)
        else:
            drawing += path("M-7 8 Q-5 15 0 9 Q6 14 7 7 M0 9 v-3", width=3.1)
    elif mood in ("joy", "oops"):
        drawing += path("M-8 8 Q-2 2 8 7 C8 22 -7 21 -8 8Z", CORAL, 3.4)
        drawing += path("M-9 8 Q-1 4 9 7 Q5 13 -4 12 Q-9 12 -9 8Z", GOLD, 3)
    else:
        drawing += path("M-9 8 C-5 2 4 5 8 6 Q12 11 1 13 Q-9 14 -9 8Z", GOLD, 3.3)
    return group(drawing, 13 + glance * 3, -86 + glance * 5, glance * 7)


def ears(fold):
    far = path("M-5 1 C-8 -19 2 -51 15 -50 C34 -49 22 -19 13 4", WHITE)
    far += path("M5 -8 Q6 -35 15 -39 Q23 -39 10 -5Z", PINK, 0)
    near = path("M7 3 C3 -36 -21 -52 -43 -32 C-63 -12 -38 -1 -27 -21 Q-22 -23 -17 9", WHITE)
    near += path("M-5 0 Q-10 -32 -27 -26 Q-9 -41 2 -3Z", PINK, 0)
    return group(far, 2, -128, 6 + 12 * fold) + group(near, -12, -124, -7 - 20 * fold)


def berry():
    fruit = path("M-12 -3 C-18 6 -1 20 4 16 C10 12 19 -2 10 -6 Q-3 -10 -12 -3Z", CORAL, 3.4)
    fruit += path("M0 -6 C-9 -17 -18 -9 -8 -5 Q-7 0 0 -4 Q13 0 8 -7 C16 -16 5 -15 0 -6Z", MINT, 2.9)
    fruit += path("M-6 2 l1 2 M4 2 l-1 2 M0 9 v1", width=2.4, ink=WHITE)
    return group(fruit, -39, -122, -17)


def scarf(flap):
    tails = path("M0 1 Q-18 -11 -30 -2 Q-21 13 -1 10 Q-16 13 -17 25 Q5 22 8 6Z", CORAL, 3.8)
    knot = path("M-54 -57 Q-57 -68 -43 -65 C-30 -63 -36 -48 -46 -49 Q-54 -48 -54 -57Z", CORAL, 3.5)
    band = path("M-44 -62 Q3 -50 54 -65 Q61 -62 56 -53 Q25 -42 13 -31 Q-8 -42 -45 -52Z", CORAL, 3.8)
    return group(tails, -48, -59, flap * 23) + band + knot


def torso(bunny, squash, mood, blink, glance, sway):
    if bunny:
        body = ears(sway)
        body += path("M-12 -133 C-40 -133 -62 -115 -62 -86 "
                     "C-68 -79 -67 -68 -60 -62 C-75 -33 -60 -10 -42 -5 "
                     "Q-27 0 -6 -2 Q31 2 46 -6 C63 -13 68 -39 58 -59 "
                     "C70 -64 68 -78 63 -83 C66 -117 36 -137 7 -134", WHITE)
        body += path("M-13 -133 Q-3 -135 8 -134", WHITE)
        body += berry()
    else:
        body = path("M-53 -67 C-61 -97 -44 -131 -7 -134 "
                    "C25 -140 55 -122 58 -97 Q70 -80 57 -62 "
                    "C75 -39 61 -10 41 -5 Q19 0 -17 -2 "
                    "Q-49 -1 -62 -14 Q-76 -23 -69 -42 "
                    "Q-85 -54 -72 -61 Q-62 -63 -53 -67Z", YELLOW)
        tuft = path("M-19 4 C-35 -10 -14 -21 -7 -6 C-2 -27 19 -16 6 -1 Q3 2 3 3", YELLOW, 3.8)
        body += group(tuft, -6, -135, 16 * sway)
        body += scarf(sway)
    body += face(bunny, mood, blink, glance)
    if mood == "cry":
        body += path("M-7 -78 q-9 7 -11 15 M35 -79 q8 6 9 13",width=8,ink="#9bcce8")
    # Compress the mass down toward fixed feet and tip it toward the prop.
    return group(body, squash * 6, 0, 5 * squash, 1 + squash * .065, 1 - squash * .135)


def scarf_join(x, y, nx, ny, width, squash):
    """Continue the inner wing contour just to the lower edge of Bắp's scarf."""
    angle = radians(5 * squash)
    c = cos(angle)
    s = sin(angle)
    sx, sy = 1 + .065 * squash, 1 - .135 * squash

    def hem(px):
        # Intersect a vertical line with the tilted quadratic from the scarf path.
        lo, hi = 0., 1.
        for _ in range(10):
            t = (lo + hi) / 2
            u = (56 - 62*t + 19*t*t) * sx
            v = (-53 + 22*t) * sy
            if c*u - s*v + 6*squash > px:
                lo = t
            else:
                hi = t
        return s*u + c*v

    sign = 1 if ny >= 0 else -1
    ax, ay = -sign * nx, -sign * ny
    # A slight overlap keeps the two round strokes continuous.
    overlap = .8
    gap = hem(x + ax) + overlap - (y + ay)
    if gap <= 0:
        return None
    bend = min(4, gap * .55)
    bx = ax - sign * bend
    by = hem(x + bx) + overlap - y
    return sign, bx, by, ax - ny * bend / width, ay + abs(nx) * bend / width


def arm(fill, x, y, end_x, end_y, width=12, *, scarf_squash=None):
    # The far endpoint is in stage coordinates relative to the character, not the shoulder.
    dx = end_x - x
    dy = end_y - y
    length = max(1, (dx * dx + dy * dy) ** .5)
    nx, ny = -dy / length * width, dx / length * width
    cap_x, cap_y = dx / length * width * 1.38, dy / length * width * 1.38
    start, end = f"M{-nx} {-ny}", ""
    if scarf_squash is not None:
        join = scarf_join(x, y, nx, ny, width, scarf_squash)
        if join:
            sign, bx, by, cx, cy = join
            if sign > 0:
                start = f"M{bx:g} {by:g} Q{cx:g} {cy:g} {-nx} {-ny}"
            else:
                end = f" Q{cx:g} {cy:g} {bx:g} {by:g}"
    outline = (f"{start} Q{dx * .5 - nx * 1.18} {dy * .5 - ny * 1.18} {dx - nx} {dy - ny} "
               f"C{dx - nx + cap_x} {dy - ny + cap_y} {dx + nx + cap_x} {dy + ny + cap_y} {dx + nx} {dy + ny} "
               f"Q{dx * .5 + nx * 1.14} {dy * .5 + ny * 1.14} {nx} {ny}{end}")
    return group(path(outline, fill, 3.9), x, y)


def character(bunny, x, squash, mood, blink, glance, sway, reach, lift, jump):
    """Return the main drawing and the arm that overlaps the prop in front."""
    fill = WHITE if bunny else YELLOW
    side = -1 if bunny else 1
    back = ""
    if bunny:
        back = path("M-51 -16 C-76 -7 -90 -26 -75 -33 Q-74 -44 -61 -40 Q-50 -38 -51 -16Z", WHITE)
    back += torso(bunny, squash, mood, blink, glance, sway)
    foot = path("M-15 -2 C-17 -15 -5 -20 5 -15 Q18 -11 16 -4 Q15 2 -3 1 Q-13 1 -15 -2Z",
                fill if bunny else "#ffbf78", 3.7)
    back += group(foot, -32, -1, -3 - jump * .32)
    back += group(foot, 33, -1, 4 + jump * .32)
    shoulder_y = -42 + 9 * squash
    if mood in ("oops","cry"):
        back += arm(fill, -40, shoulder_y, -25, -64 + squash * 8)
    elif mood == "joy":
        back += arm(fill, -44, shoulder_y, -67, -66 - lift)
    else:
        back += arm(fill, -42, shoulder_y, -23, -27 + squash * 5)
    front = arm(fill, 43 + 7 * squash, shoulder_y, *reach,
                scarf_squash=None if bunny else squash)
    return group(back, x, FLOOR - jump, sx=side), group(front, x, FLOOR - jump, sx=side)
