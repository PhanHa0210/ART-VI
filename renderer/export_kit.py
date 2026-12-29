"""Build the offline ART-VI editor data and transparent vector / raster assets."""
import io
import json
from functools import lru_cache
import shutil
from zipfile import ZipFile, ZIP_DEFLATED

from PIL import Image
import resvg_py
from doodle.cards import FIELDS, ICONS, card_base, dash, highlight, small_icon, tape, underline
from doodle.characters import FLOOR, MOODS
from doodle.ink import BOXES, CMAP, COLORS, FONT, ROOT, STYLE, glyph, group, glint, heart, lettering, path, svg
from doodle.layouts import LAYOUTS, bubble, information, result_mark
from doodle.motions import ACTIONS, COUNT, RATE, action
from doodle.project import for_render, load_project
from doodle.props import PROPS
from doodle.scenes import cast, ground, reaction
from raster import draw

TEMPLATE = ROOT / "template"
BUILD = ROOT / "build"
KIT = BUILD / "bo-mau-bap-bong"
FILES = set()
POSE_BOX = BOXES["pose"]
PROP_BOX = BOXES["prop"]
VIEWS = {
    "cover": (0, 0, 720, 1280),
    "scene": (0, 0, 720, 1280),
    "card": BOXES["card"],
    "icon": BOXES["icon"],
    "pair": (63, 736, 594, 228),
    "bap": POSE_BOX,
    "bong": POSE_BOX,
    "prop": PROP_BOX,
    "line": (63, FLOOR - 12, 594, 24),
}


def vector_file(folder, name, content):
    source = ROOT / "assets" / folder
    source.mkdir(parents=True, exist_ok=True)
    target = KIT / folder
    target.mkdir(parents=True, exist_ok=True)
    vector = source / f"{name}.svg"
    vector.write_text(content, encoding="utf-8")
    shutil.copyfile(vector, target / vector.name)
    FILES.add(target / vector.name)


@lru_cache(maxsize=50)
def raster(body, box, density):
    x, y, w, h = box
    # raster.draw wraps its input in the project's 720 × 1280 viewBox.
    scale = max(w / 720, h / 1280)
    width = round(720 * scale * density)
    height = round(1280 * scale * density)
    layer = group(body, -x / scale, -y / scale, sx=1 / scale)
    wrapped = f'<g stroke-linejoin="round" stroke-linecap="round">{layer}</g>'
    pixels = draw(wrapped, width, height)
    image = Image.frombytes("RGBA", (width, height), pixels, "raw", "BGRA")
    return image.crop((0, 0, round(density*w), round(density*h)))


def save_asset(folder, name, body, box):
    layout = folder == "layouts"
    if layout:
        body = f'<rect width="720" height="1280" fill="{COLORS["paper"]}"/>' + body
    vector_file(folder, name, svg(body, box, 1.5 if layout else 1))
    output = KIT / folder / f"{name}.png"
    raster(body, box, 1.5 if layout else 3).save(output)
    FILES.add(output)


def write_loop(images, target):
    times = [round(1000 * i / RATE) for i in range(COUNT + 1)]
    images[0].save(target, save_all=True, append_images=images[1:],
                   duration=[b-a for a,b in zip(times,times[1:])], loop=0, lossless=True, method=2)
    FILES.add(target)


def motion_assets(actor, name):
    poses = [action(actor == "bong", name, i) for i in range(COUNT)]
    frames = ["".join(layers) for layers in poses]
    folder = f"motions/{actor}"
    duration = COUNT / RATE
    layers = []
    for i, body in enumerate(frames):
        # Discrete SVG visibility keeps line weight constant between poses.
        values = ";".join("1" if i == j else "0" for j in range(COUNT))
        layers.append(f'<g opacity="{int(i == 0)}"><animate attributeName="opacity" '
                      f'values="{values}" calcMode="discrete" dur="{duration}s" '
                      f'repeatCount="indefinite"/>{body}</g>')
    vector_file(folder, name, svg("".join(layers), POSE_BOX))
    images = [raster(body, POSE_BOX, 2) for body in frames]
    write_loop(images, KIT / folder / f"{name}.webp")
    frames_dir = KIT / "frames" / actor / name
    frames_dir.mkdir(parents=True, exist_ok=True)
    for i, image in enumerate(images, 1):
        target = frames_dir / f"{i:02}.png"
        image.save(target)
        FILES.add(target)
    return poses


def motion_board(motions, i):
    """Draw the two performers on a shared baseline for every action."""
    hero_frames = {"blink": 4, "nod": 4, "push": 5, "surprise": 5, "jump": 7}
    body = '<rect width="1480" height="720" fill="#fffdf8"/>'
    body += group(highlight(COLORS["yellow"]), 730, 88, -1, .97, 1)
    body += lettering("Bắp & Bông", 740, 66, 73, 352, weight=2)
    body += glint(536, 75, 1.12) + glint(566, 47, .7) + heart(931, 65, 1.5, 17)
    for j, (key, title) in enumerate(ACTIONS.items()):
        x, y = 176 + 282 * (j % 5), 316 + 275 * (j // 5)
        k = hero_frames.get(key, 6) if i is None else i
        scene = path("M-120 0 Q-45 -1 10 0 Q73 1 120 0", width=3.2)
        offset_x = 70 if key == "point" else 60
        for name, offset in (("bap", -offset_x), ("bong", offset_x)):
            pose = "".join(motions[name][key][k])
            scene += group(group(pose, 0, -FLOOR), offset, 0, sx=.62)
        color = COLORS[STYLE["accents"][j % 4]]
        scene += group(highlight(color), 0, 58, -2, .39, .55)
        scene += lettering(title, 0, 46, 37, 211, weight=.9)
        body += group(scene, x, y)
    source = svg(body, (0,0,1480,720))
    png = resvg_py.svg_to_bytes(svg_string=source)
    with Image.open(io.BytesIO(bytes(png))) as image:
        return image.convert("RGB")


def library():
    chars = {}
    motions = {}
    for name in ("bap", "bong"):
        chars[name] = {}
        for mood in MOODS:
            layers = reaction(name == "bong", mood, 0)
            chars[name][mood] = layers
            save_asset("characters", f"{name}-{mood}", "".join(layers), POSE_BOX)
        motions[name] = {key: motion_assets(name, key) for key in ACTIONS}
    write_loop([motion_board(motions, i) for i in range(COUNT)], KIT / "cu-dong.webp")
    motion_board(motions, None).save(KIT / "cu-dong.png")
    FILES.add(KIT / "cu-dong.png")
    shutil.copyfile(KIT / "cu-dong.webp", ROOT / "assets/cu-dong.webp")
    props = {name: fn(163)[0] for name, fn in PROPS.items()}
    for name, body in props.items():
        save_asset("props", name, body, PROP_BOX)
    icons = {name: small_icon(name) for name in ICONS}
    for name, body in icons.items():
        save_asset("ui", f"icon-{name}", body, BOXES["icon"])
    save_asset("ui", "line", ground(), VIEWS["line"])
    save_asset("ui", "glint", glint(0,0), (-18,-19,36,38))
    save_asset("ui", "heart", heart(0,0), (-18,-18,36,36))
    save_asset("ui", "ask", bubble(False, COLORS["mint"]), (75,335,424,183))
    save_asset("ui", "reply", bubble(True, COLORS["mint"]), (219,526,424,183))
    cards = {}
    for key in STYLE["accents"]:
        color = COLORS[key]
        background = card_base(color)
        marker = group(highlight(color), 360, 600, -1)
        cards[key] = {"base": background, "marker": marker, "line": group(underline(color),360,608,-1),
                      "tape": tape(color), "ask": bubble(False,color), "reply": bubble(True,color),
                      "result": result_mark(color)}
        save_asset("ui", "card-"+key, background+marker, BOXES["cardBase"])
    save_asset("ui", "tape", cards["yellow"]["tape"], (-65,-21,130,42))
    save_asset("ui", "marker", cards["yellow"]["marker"], (176,566,368,72))
    save_asset("ui", "underline", cards["yellow"]["line"], (229,588,262,40))
    save_asset("ui", "divider", dash(396), (150,386,420,20))
    covers = {key: cast({"prop": key}, 37 if key == "wallet" else 48)
              for key in (*PROPS, "none")}
    samples = load_project()
    examples = {item["layout"]: item for item in load_project(TEMPLATE / "bo-cuc.json")}
    for layout in LAYOUTS:
        sample = for_render(examples[layout])
        f = 37 if layout == "cover" else 220
        save_asset("layouts", layout, information(sample, f) + cast(sample, f), VIEWS["scene"])
    return dict(style=STYLE, boxes=VIEWS, fields=FIELDS, characters=chars,
                icons=icons, props=props, ground=ground(), cards=cards, covers=covers,
                actions=ACTIONS, motions=motions, rate=RATE, layouts=LAYOUTS,
                glint=glint(0,0), heart=heart(0,0), divider=dash(396),
                brand=lettering("Bắp & Bông", 100, 26, 44, 191, weight=1.4),
                units=FONT["head"].unitsPerEm, glyphs={chr(n): glyph(chr(n)) for n in CMAP},
                scenes=samples, examples=examples)


def main():
    FILES.clear()
    data = library()
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    script = "/* Generated by renderer/export_kit.py · Patrick Hand, OFL 1.1 */\nconst ART = " + payload + ";\n"
    (TEMPLATE / "art.js").write_text(script, encoding="utf-8")
    editor = (TEMPLATE / "index.html").read_text(encoding="utf-8")
    standalone = editor.replace('<script src="art.js"></script>', f"<script>{script}</script>")
    (KIT / "index.html").write_text(standalone, encoding="utf-8")
    FILES.add(KIT / "index.html")
    catalog = {
        "characters": {"bap": "Bắp", "bong": "Bông"},
        "poses": MOODS, "motions": ACTIONS, "layouts": LAYOUTS,
        "sequence": {"fps": RATE, "count": COUNT, "size": [440,480], "pivot": [220,452],
                     "path": "frames/{character}/{motion}/%02d.png", "first": 1},
        "art": sorted(p.relative_to(KIT).as_posix() for p in FILES if p.suffix == ".svg"),
    }
    catalog_path = KIT / "library.json"
    catalog_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    FILES.add(catalog_path)
    for source in (TEMPLATE / "mau.json", TEMPLATE / "bo-cuc.json", TEMPLATE / "HUONG-DAN.md",
                   ROOT / "NOTICE.md", ROOT / "assets/fonts/PatrickHand-OFL.txt"):
        shutil.copyfile(source, KIT / source.name)
        FILES.add(KIT / source.name)
    with ZipFile(BUILD / "bo-mau-bap-bong.zip","w",ZIP_DEFLATED) as archive:
        for file in sorted(FILES):
            archive.write(file,file.relative_to(KIT))
    print(KIT)


if __name__ == "__main__":
    main()
