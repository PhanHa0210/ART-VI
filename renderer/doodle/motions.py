"""Reusable 1.5 s character actions. Frames are local to a fixed foot pivot."""
from .characters import character
from .ink import MOTION, poses

RATE = MOTION["actionFps"]
COUNT = MOTION["actionFrames"]
ACTIONS = {
    "blink": "Chớp mắt",
    "look": "Nhìn lên",
    "nod": "Gật đầu",
    "wave": "Vẫy tay",
    "point": "Chỉ tay",
    "push": "Ấn xuống",
    "surprise": "Giật mình",
    "cheer": "Reo vui",
    "jump": "Nhảy lên",
    "cry": "Khóc nhè",
}


def action(bunny, name, i, x=0):
    """Return the back and front arm layers so props can fit between them."""
    if name not in ACTIONS:
        raise ValueError(name)
    i %= COUNT
    blink = False
    mood = "look"
    lift = jump = sway = glance = squash = 0
    reach = (52, -29)
    amount = poses(i, [(0,0), (2,0), (5,1), (12,1), (16,0)])
    if name == "blink":
        blink = i in (4,5,10)
        squash = .09 if blink else 0
    elif name == "look":
        glance = -1.6 * amount
        squash = -.25 * amount
        sway = -.4 * amount
    elif name == "nod":
        squash = poses(i, [(0,0),(2,-.2),(4,.82),(7,0),(9,.76),(12,-.1),(15,0)])
        glance = 1.2 * squash
        sway = squash
        blink = i in (4,9)
    elif name == "wave":
        arc = poses(i, [(4,0),(6,1),(8,0),(10,1),(12,0)])
        reach = (52 + amount * (20 - 25 * arc), -29 - amount * (36 + 15 * arc))
        sway = .5 * arc
    elif name == "point":
        reach = (52 + amount * 39, -29 - amount * 29)
        glance = -.6 * amount
        squash = .38 * amount
    elif name == "push":
        press = poses(i, [(0,0),(3,0),(5,1),(8,.25),(10,1),(13,0)])
        reach = (52 + amount * 24, -29 - amount * 24 + press * 21)
        squash = press
        sway = .7 * press
        mood = "push" if press > .45 else "look"
    elif name == "surprise":
        mood = "oops" if 4 <= i <= 13 else "look"
        jump = poses(i, [(0,0),(3,0),(5,14),(7,0)])
        squash = poses(i, [(0,0),(3,.42),(5,-.22),(7,.3),(9,0)])
        reach = (52 - amount * 23, -29 - amount * 35)
    elif name in ("cheer", "jump"):
        mood = "joy" if 4 <= i <= 13 else "look"
        lift = poses(i, [(3,0),(6,10),(8,0),(10,10),(13,0)])
        reach = (52 + 14 * amount, -29 - 36 * amount - lift)
        if name == "jump":
            squash = poses(i, [(0,0),(3,1),(5,0),(10,0),(11,.8),(14,0)])
            jump = poses(i, [(4,0),(5,20),(6,31),(7,35),(8,31),(9,19),(10,0)])
        sway = lift / 11
    elif name == "cry":
        mood = "cry" if 4 <= i <= 13 else "look"
        squash = poses(i, [(2,0),(5,.7),(7,.22),(9,.72),(11,.21),(13,.63),(16,0)])
        reach = (52 - amount * 22, -29 - amount * 27)
        glance = .5 * amount
        sway = squash * .42
    return character(bunny, x, squash, mood, blink, glance, sway, reach, lift, jump)
