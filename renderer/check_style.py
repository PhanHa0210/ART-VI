"""Check a static SVG component against Bắp & Bông's drawing conventions."""
import argparse
import io
import math
from pathlib import Path

from lxml import etree as ET
from PIL import Image
import resvg_py

from doodle.ink import BOXES, COLORS, INK, STROKE, STYLE


def check(source, kind):
    """Return the ink bounds in double-resolution pixels or raise ValueError."""
    root = ET.fromstring(source, ET.XMLParser(resolve_entities=False, no_network=True))
    if root.tag != "{http://www.w3.org/2000/svg}svg" or root.getroottree().docinfo.doctype:
        raise ValueError("Cần một SVG độc lập")
    box = tuple(map(float, root.get("viewBox", "").replace(",", " ").split()))
    if len(box) != 4 or not all(map(math.isfinite, box)) or not all(0 < n <= 2048 for n in box[2:]):
        raise ValueError("viewBox không hợp lệ")
    if kind != "part":
        names = ("cardBase", "card", "cardMotion") if kind == "card" else (kind,)
        allowed = [BOXES[key] for key in names]
        if box not in allowed:
            raise ValueError(f"viewBox của {kind} cần thuộc nhóm {allowed}")
    if root.get("stroke-linecap") != STROKE["cap"] or root.get("stroke-linejoin") != STROKE["join"]:
        raise ValueError("Dùng đầu và góc nét tròn ở SVG gốc")
    colors = {*COLORS.values(), "none"}
    if kind == "prop":
        colors.update(STYLE["materials"].values())
    ink_widths = []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        name = ET.QName(el).localname
        if name not in {"svg","g","path","ellipse","rect","circle","line","polyline","polygon",
                        "clipPath","defs","title","desc"}:
            raise ValueError(f"Thành phần {name} nằm ngoài bộ nét vector tĩnh")
        if any(k in el.attrib for k in ("style","filter","class","mask")):
            raise ValueError("Dùng thuộc tính SVG trực tiếp, màu phẳng và nét mực")
        for attr, value in (("stroke-linecap", "round"), ("stroke-linejoin", "round")):
            if el.get(attr, value) != value:
                raise ValueError(f"Kiểm tra {attr}")
        for attr in ("fill","stroke"):
            if el.get(attr, "none").lower() not in colors:
                raise ValueError(f"Màu ngoài bảng ở {attr} = {el.get(attr)}")
        if el.get("stroke","").lower() == INK:
            ink_widths.append(float(el.get("stroke-width", 1)))
    if kind in ("card", "prop") and STYLE["outline"] not in ink_widths:
        raise ValueError("Thiếu nét bao chính của thẻ hoặc vật dụng")
    if kind == "icon" and not any(2.4 <= w <= 3.5 for w in ink_widths):
        raise ValueError("Kiểm tra độ dày nét biểu tượng")
    # Render a margin too. A tight crop alone can hide ink outside the viewBox.
    x,y,w,h = box
    root.set("viewBox", f"{x-8} {y-8} {w+16} {h+16}")
    root.set("width", str(round((w+16)*2)))
    root.set("height", str(round((h+16)*2)))
    pixels = resvg_py.svg_to_bytes(svg_string=ET.tostring(root, encoding="unicode"))
    with Image.open(io.BytesIO(bytes(pixels))) as image:
        bounds = image.convert("RGBA").getchannel("A").getbbox()
    if not bounds:
        raise ValueError("Hình trống")
    l,t,r,b = (coord-16 for coord in bounds)
    if not (0 < l < r < 2*w and 0 < t < b < 2*h):
        raise ValueError("Hình chạm mép hoặc tràn khung")
    if kind == "prop" and abs(y+b/2) > 3:
        raise ValueError("Đáy vật dụng lệch đường chân")
    return l,t,r,b


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("kind", choices=["icon", "part", "card", "prop"])
    cli.add_argument("svg", type=Path)
    args = cli.parse_args()
    try:
        check(args.svg.read_bytes(), args.kind)
    except (OSError, ValueError, ET.XMLSyntaxError) as exc:
        cli.error(str(exc))
    print("PASS", args.kind, args.svg.name)

