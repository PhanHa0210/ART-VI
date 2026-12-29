"""Three connected shorts, each 8 seconds at 30 fps."""
import json

from .layouts import information
from .motions import RATE as ACTION_RATE, COUNT as ACTION_COUNT, action
from .characters import FLOOR, character
from .ink import COLORS, MINT, MOTION, PEACH, ROOT, STAGE, STYLE, YELLOW, glint, group, heart, path, poses
from .props import PROPS

FPS = STYLE["export"]["fps"]
FRAMES = MOTION["sceneFrames"]


def money(number):
    return f"{number:,}".replace(",", ".") + " đ"


def cost_examples():
    source = ROOT / "examples/prenatal-cost/costs-example.json"
    rows = json.loads(source.read_text(encoding="utf8"))["rows"]
    visit, scan = (next(row for row in rows if row["group"] == name)
                   for name in ("Tiền khám", "Siêu âm"))
    for row in (visit, scan):
        if row["quantity"] * row["unit_vnd"] != row["subtotal_vnd"]:
            raise ValueError("Sai thành tiền trong ví dụ")
    first = money(visit["subtotal_vnd"])
    second = money(scan["subtotal_vnd"])
    return [
        dict(name="01-kham-thai", prop="wallet", accent=YELLOW,
             title=(f"Khám thai {visit['quantity']} lần", "hết bao nhiêu?"), label="Tiền khám thai",
             rows=[("coin", "Mỗi lần", money(visit["unit_vnd"])), ("calendar","Số lần",f"× {visit['quantity']}")],
             amount=first),
        dict(name="02-sieu-am", prop="print", accent=MINT,
             title=(f"{scan['quantity']} lần siêu âm", "thì sao nhỉ?"), label="Tiền siêu âm",
             rows=[("photo","Bình quân",money(scan["unit_vnd"])), ("calendar","Số lần",f"× {scan['quantity']}")],
             amount=second),
        dict(name="03-cong-hai-khoan", prop="sum", accent=PEACH,
             title=("Khám và siêu âm", "tổng bao nhiêu?"), label="Cộng hai khoản",
             rows=[("calendar","Khám",first), ("photo","Siêu âm",second)],
             amount=money(visit["subtotal_vnd"] + scan["subtotal_vnd"]))
    ]


def gesture(prop, f, bunny):
    local = f - (4 if bunny else 0)
    squash = 0
    glance = .65
    mood = "look"
    if prop == "wallet":
        squash = poses(local, [(0,0),(8,0),(18,1),(22,1),(27,-.35),(34,0),(54,0),(60,.52),(66,0)])
        glance = poses(f,[(0,.8),(26,.8),(34,-1),(47,-1),(58,1),(66,.5)])
        if 17 <= local < 26:
            mood = "push"
        if 28 <= local < 56:
            mood = "oops"
    elif prop == "print":
        squash = poses(local,[(0,0),(8,0),(15,.8),(20,.8),(24,0),(32,.25),(40,0),(46,-.25),(52,0)])
        glance = poses(f,[(0,1),(17,1),(38,-.65),(63,-.3)])
        if 18 <= local < 41:
            mood = "oops"
        if 42 <= local < 71:
            mood = "joy"
    elif prop == "sum":
        for hit in ((26,52) if bunny else (13,39)):
            if hit-6 <= f <= hit+9:
                squash = poses(f-hit,[(-6,0),(0,1),(4,.8),(6,-.12),(9,0)])
                mood = "push" if f >= hit else "look"
        if 60 <= local < 72:
            mood = "oops"
    if f >= 72:
        squash = poses(local,[(72,0),(79,-.23),(84,0),(145,0),(151,.33),(155,0),(192,0),(201,.14),(207,0)])
        glance = poses(local,[(71,0),(79,-1),(136,-1),(145,0),(161,-.8),(184,-.8),(192,.55)])
        if 149 <= local < 171:
            mood = "oops" if prop == "sum" else "joy"
        if 175 <= local < 203:
            mood = "joy"
    jump = poses(local,[(171,0),(175,0),(180,21),(184,0),(187,5),(190,0)])
    if prop == "print" and bunny:
        jump = poses(local, [(152,0),(158,19),(163,0),(166,5),(169,0)])
    if prop == "sum" and local >= 171:
        mood = "cry"
        squash = poses(local,[(171,0),(177,.9),(181,.36),(186,.9),(190,.36),(195,.9),(202,.48)])
        glance = .45
        jump = 0
    blink = any(start <= local <= start+2 for start in (6,66,109,140,207,231))
    return squash, mood, blink, glance, jump


def ground():
    line = path("M79 0 Q157 -1 246 0 Q331 1 396 0 Q515 -1.5 641 0", width=4)
    return group(line, 0, FLOOR)


def reaction(bunny, mood, x, blink=False, jump=0, squash=0):
    reach = (52, -29)
    if mood == "cry":
        reach = (33, -52)
    elif mood == "joy":
        reach = (65, -66 - jump * .55)
    return character(bunny, x, squash, mood, blink, -.8, jump / 28, reach, jump * .52, jump)


def cast(episode, f, *, prop_draw=None, prop_gesture=None):
    """Preview new artwork and acting with the library's contacts and layers."""
    layout = episode.get("layout", "duo")
    prop = episode["prop"] if layout in ("duo", "cover") else "none"
    # Draw on twos, alternating two and three output frames per exposure.
    pose = f // 5 * 5 + (2 if f % 5 >= 2 else 0)
    if prop == "none":
        object_art, left, right = "", None, None
    else:
        object_art, left, right = (prop_draw or PROPS[prop])(f)
    act = prop_gesture if prop_gesture and prop != "none" and f < MOTION["cardIn"] else gesture
    bodies, hands = "", ""
    for bunny, x, contact in [(False,STAGE["bap"],left),(True,STAGE["bong"],right)]:
        key = "bong" if bunny else "bap"
        if layout in ("bap", "bong"):
            if layout != key:
                continue
            x = STAGE["center"]
        squash, mood, blink, glance, jump = act(prop,pose,bunny)
        follow = act(prop,max(0,pose-3),bunny)[0]
        sway = squash - follow + jump / 28
        chosen = episode.get(key)
        motion = episode.get(key + "Motion")
        start = MOTION["earlyReaction" if layout in ("dialogue", "result", "cover") else "reaction"]
        action_frame = (f - start) * ACTION_RATE // FPS
        if motion and 0 <= action_frame < ACTION_COUNT:
            back, arm = action(bunny, motion, action_frame, x)
        elif chosen and f >= start:
            local = pose - (4 if bunny else 0)
            jump = poses(local, [(175,0),(180,21),(184,0),(187,5),(190,0)]) if chosen == "joy" else 0
            squash = poses(local, [(171,0),(177,.85),(182,.35),(188,.8),(198,0)]) if chosen == "cry" else 0
            back, arm = reaction(bunny, chosen, x, blink, jump, squash)
        else:
            reach = contact
            if mood == "cry":
                reach = (33,-52)
            elif f >= MOTION["cardIn"] or contact is None:
                reach = (52,-29) if mood != "joy" else (65,-66-jump*.55)
            back, arm = character(bunny,x,squash,mood,blink,glance,sway,reach,jump*.52,jump)
        bodies += back
        hands += arm
    return ground() + bodies + group(object_art,STAGE["center"],FLOOR) + hands


def accents(episode, f):
    if episode.get("layout","duo") not in ("duo", "cover"):
        return ""
    prop = episode["prop"]
    fallback = "cry" if prop == "sum" else "joy"
    moods = [episode.get(key, fallback) for key in ("bap", "bong")]
    marks = ""
    if 3 <= f < 14:
        marks += path("M150 817 l-14 -10 M144 832 l-19 -3",width=4)
    if 153 <= f < 171:
        marks += glint(140,806,.89) + glint(574,790,.64)
    if 175 <= f < 202:
        h = poses(f,[(175,0),(184,26),(201,41)])
        if moods[0] == "joy":
            marks += heart(154,789-h,1.05,-20)
        if moods[1] == "joy":
            marks += heart(563,768-h,.87,16)
    if prop == "sum" and 60 <= f < 70:
        marks += path("M567 800 l13 -12 M571 813 l21 -4",width=4)
    if "cry" in moods and f >= 174:
        for i in range(min(3, 1+(f-174)//5)):
            marks += path(f"M{327+12*i} 795 q-4 -7 -2 -20",width=4,ink="#6b6985")
    return marks


def frame(episode,f):
    return (f'<rect width="720" height="1280" fill="{COLORS["paper"]}"/>'
            '<g stroke-linecap="round" stroke-linejoin="round">'
            + information(episode,f) + cast(episode,f) + accents(episode,f) + '</g>')
