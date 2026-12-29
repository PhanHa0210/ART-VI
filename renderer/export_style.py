"""Render live references and package the style guide for other artists and AI tools."""
from zipfile import ZIP_DEFLATED, ZipFile
from io import BytesIO

from PIL import Image
import resvg_py
from doodle.cards import highlight, slip, small_icon
from doodle.ink import (BOXES, COLORS, INK, MINT, ROOT, STYLE, YELLOW,
                        glint, group, heart, lettering, oval, path, svg)
from doodle.motions import RATE
from doodle.props import printer, purse
from doodle.scenes import FPS, FRAMES
from style_example import goal_card, jar, jar_icon, jar_scene, sample, stamps

OUT = ROOT / "docs/style"


def text(value, x, y, size, width, align="center", tone=INK):
    return lettering(value, x, y, size, width, align, .8, tone)


def heading(label, x, y, accent):
    return (group(highlight(accent), x, y+11, -1, .59, .55)
            + text(label, x, y, 37, 380))


def board():
    body = f'<rect width="1560" height="768" fill="{COLORS["white"]}"/>'
    body += glint(48,72,1.22) + glint(72,45,.69)
    body += lettering("Bắp & Bông", 97,66,67,345,"left",1.6) + heart(445,70,1.2,13)
    for i, (key, label) in enumerate(zip(("ink", *STYLE["accents"]),
                                         ("Mực", "Vàng kem", "Bạc hà", "Đào", "Hồng"))):
        x = 586+i*198
        tone = COLORS[key]
        body += oval(x, 66, 21, 20, tone, 2.6)
        body += text(label, x+36,52,24,113,"left")
        body += text(tone,x+36,82,22,116,"left",COLORS["caption"])
    body += path("M36 128 Q340 130 702 127 T1524 128", width=2.5)
    body += heading("Thẻ số liệu", 265, 189, MINT)
    body += heading("Thẻ tiến độ", 780, 189, YELLOW)
    body += heading("Biểu tượng", 1295, 189, COLORS["pink"])
    original = dict(accent=MINT, label="Quỹ đi chơi", amount="60.000 đ",
                    rows=[("coin","Mỗi ngày","20.000 đ"), ("calendar","Số ngày","× 3")],
                    note="Mỗi ngày để dành một chút")
    body += group(slip(original,220), -95)
    body += group(goal_card(220), 420)
    for i, icon in enumerate([small_icon("coin"), small_icon("calendar"),
                             small_icon("photo"), jar_icon()]):
        body += group(icon, 1127+i*112, 274, (3,-5,4,-2)[i], 1.65)
    body += heading("Đạo cụ", 1295, 369, COLORS["peach"])
    for i, fn in enumerate((purse, printer, jar)):
        body += group(fn(180)[0], 1140+i*155, 526, sx=.8)
    body += group(jar_scene(29), 1007, 716-.8*STYLE["floor"], sx=.8)
    return svg(body,(0,0,1560,768))


def preview():
    # Use the same 30 fps event times, sampled at the character exposure rate.
    count = round(FRAMES * RATE / FPS)
    frames = []
    for i in range(count):
        f = i * FPS // RATE
        body = f'<rect width="720" height="1280" fill="{COLORS["paper"]}"/>' + sample(f)
        source = svg(body,(40,212,640,800),.8)
        with Image.open(BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=source)))) as image:
            frames.append(image.convert("RGB"))
    t = [round(1000 * i / RATE) for i in range(count + 1)]
    frames[0].save(OUT/"motion.webp", save_all=True, append_images=frames[1:], loop=0,
                   lossless=True, method=2, duration=[b-a for a,b in zip(t,t[1:])])


def references():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/"reference.png").write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=board())))
    samples = {
        "icon": (jar_icon(), BOXES["icon"]),
        "prop": (jar(180)[0], BOXES["prop"]),
        "card": (goal_card(220), BOXES["card"]),
        "stamps": (stamps(220, YELLOW), (165,478,390,68)),
    }
    for name,(body,box) in samples.items():
        (OUT/f"{name}.svg").write_text(svg(body,box),encoding="utf-8")
    preview()


def package():
    files = [
        "AGENTS.md", "DESIGN.md", "NOTICE.md", "skills/art-ui-va-chu/SKILL.md",
        "assets/ui/style-tokens.json", "assets/fonts/PatrickHand-Regular.ttf",
        "assets/fonts/PatrickHand-OFL.txt", "assets/cu-dong.webp",
        "assets/ui/card-mint.svg", "assets/ui/icon-coin.svg", "assets/ui/line.svg",
        "assets/characters/bap-joy.svg", "assets/characters/bong-joy.svg",
        "assets/layouts/duo.svg", "assets/props/wallet.svg",
        "renderer/requirements.txt", "renderer/style_example.py", "renderer/export_style.py",
        "renderer/check_style.py", "tests/test_style.py",
    ]
    files.extend("renderer/doodle/" + name + ".py" for name in
                 ("ink", "cards", "characters", "props", "layouts", "motions", "scenes", "project"))
    files.extend("docs/style/" + name for name in
                 ("reference.png", "motion.webp", "icon.svg", "card.svg", "prop.svg", "stamps.svg"))
    target = ROOT / "build/phong-cach-bap-bong.zip"
    target.parent.mkdir(exist_ok=True)
    with ZipFile(target, "w", ZIP_DEFLATED) as archive:
        for name in files:
            archive.write(ROOT/name, name)
    print(target)


if __name__ == "__main__":
    references()
    package()

