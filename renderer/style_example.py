"""A worked extension. Keep original actors, typography, timing and layering."""
from doodle.cards import (FIELDS, card_base, headline, mount_card, result_layer,
                          reveal, small_icon)
from doodle.ink import (COLORS, MINT, MOTION, STROKE, WHITE, YELLOW,
                        glint, group, heart, lettering, oval, path, poses)
from doodle.props import contacts
from doodle.scenes import cast, gesture

DROP = 42  # The coin clears the rim. Both the drawing and the actors use this cue.


def jar_icon():
    """At 48 units, retain only the lid, silhouette and heart."""
    return (path("M-12 -10 Q-18 -7 -16 9 Q-16 17 -8 17 L10 16 "
                 "Q17 16 16 7 Q18 -6 12 -10Z", WHITE, STROKE["icon"])
            + path("M-13 -17 L13 -18 Q17 -17 14 -10 L-14 -9 Q-16 -14 -13 -17Z",
                   MINT, STROKE["detail"]) + heart(0, 4, .7, -7))


def jar(f):
    """The moving coin passes behind the rim. Keep the base and grips still."""
    body = path("M-40 -92 Q-58 -85 -54 -65 L-53 -16 Q-53 -2 -37 -2 "
                "Q-3 0 39 -2 Q54 -3 54 -17 L55 -67 Q55 -84 39 -93Z", WHITE)
    for x, angle in [(-28,-13),(29,18)]:
        body += group(small_icon("coin"), x,-20,angle,.8)
    if f >= DROP:
        landing = poses(f-DROP, [(0,-43),(3,-20),(5,-25),(7,-20)])
        body += group(small_icon("coin"), 0,landing,12,.8)
    body += path("M-53 -68 Q-2 -64 54 -69 L54 -32 Q1 -29 -53 -31Z", MINT, STROKE["icon"])
    body += heart(0,-49,1.14,-8)
    body += path("M-41 -78 l-1 4 M40 -21 l-2 7", width=STROKE["detail"], ink=YELLOW)
    body += oval(0,-97,45,8,MINT,STROKE["icon"])
    # Hold, release, drop through slot, then two brief glints.
    if 14 <= f < DROP:
        height = poses(f, [(14,-74),(19,-135),(23,-157),(27,-165),(30,-165),(35,-146),(DROP,-75)])
        body = group(small_icon("coin"), 0, height, (f-25)*4, 1.05) + body
    body += path("M-45 -99 Q-4 -94 44 -99 Q51 -97 46 -84 Q2 -80 -46 -83 "
                 "Q-51 -97 -45 -99Z", MINT)
    body += path("M-17 -96 Q0 -94 18 -96", width=STROKE["detail"])
    if DROP <= f < DROP + 12:
        body += glint(-56,-121,.75) + glint(57,-110,.51)
    return body, *contacts((-49,-52), (49,-52))


def jar_gesture(prop, f, bunny):
    """Track the coin, then dip slightly on impact. Both grips stay anchored."""
    _, mood, blink, _, jump = gesture(prop, f, bunny)
    t = f - DROP - (2 if bunny else 0)
    glance = poses(t, [(-29,.65),(-20,-.7),(-13,-1),(-8,-.8),(2,.9),(10,.65)])
    squash = poses(t, [(-5,0),(3,.32),(7,-.08),(12,0)])
    return squash, "joy" if 3 <= t < 16 else mood, blink, glance, jump


def jar_scene(f, item=None):
    return cast(item or {"prop":"jar"}, f, prop_draw=jar, prop_gesture=jar_gesture)


def stamps(f, accent, completed=3):
    """A row of five hand-drawn boxes. One short stagger, then a still hold."""
    if completed not in range(6):
        raise ValueError("Cần từ 0 đến 5 dấu")
    start = MOTION["rowStarts"][1]
    row = ""
    for i in range(5):
        filled = i < completed and f >= start + 3*i
        tile = path("M-26 -14 Q-26 -23 -17 -22 L20 -21 Q27 -22 26 -12 L25 15 "
                    "Q24 22 15 22 L-19 21 Q-26 20 -26 13Z",
                    accent if filled else WHITE, STROKE["icon"])
        if filled:
            tile += heart(0, 1, .92)
        row += group(tile, 208+i*76, FIELDS["left2"][1], (-2,1,-1,2,-2)[i])
    return reveal(row, f, start)


def goal_card(f, accent=YELLOW, completed=3, daily=20000):
    if f < MOTION["cardIn"]:
        return ""
    layer = card_base(accent, "Mục tiêu 5 ngày")
    label = group(jar_icon(), 175, FIELDS["left1"][1], -7)
    label += lettering("Đã góp", *FIELDS["left1"])
    label += lettering(f"{completed} / 5 ngày", *FIELDS["right1"])
    layer += reveal(label, f, MOTION["rowStarts"][0])
    layer += stamps(f, accent, completed)
    total = f"{completed * daily:,}".replace(",", ".") + " đ"
    layer += result_layer(total, accent, f)
    note = "Đủ rồi!" if completed == 5 else f"Còn {5 - completed} ngày nữa thôi!"
    layer += lettering(note, *FIELDS["note"])
    return mount_card(layer, f)


def sample(f):
    # Audition a new drawing without changing any project or the shared cast.
    item = dict(layout="duo", prop="jar", bap="joy", bong="joy",
                bapMotion="cheer", bongMotion="nod", accent=COLORS["yellow"],
                title=["Mỗi ngày 20.000 đ", "được bao nhiêu rồi?"])
    return headline(item, f) + goal_card(f) + jar_scene(f, item)

