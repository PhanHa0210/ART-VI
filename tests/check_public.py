"""Run from a checkout or after export_kit.py. Never downloads models or media."""
import ast
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from lxml import etree as ET
from PIL import Image, ImageChops, ImageSequence
import resvg_py

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
sys.path.insert(0, str(ROOT / "renderer"))

from check_style import check as check_style
from doodle import characters
from doodle.cards import ICONS
from doodle.characters import MOODS
from doodle.ink import CMAP, STYLE, shape_text
from doodle.layouts import LAYOUTS
from doodle.motions import ACTIONS, COUNT, RATE, action
from doodle.project import for_render, load_project, validate
from doodle.props import PROPS
from doodle.scenes import FRAMES, cost_examples, frame, reaction
from test_style import StyleTests


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_sources():
    for folder in ("audio", "renderer", "skills", "tests", "voice"):
        for path in (ROOT / folder).rglob("*.py"):
            if not set(path.parts).intersection({".venv", "private", ".voice-env", "node_modules"}):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    skills = list((ROOT / "skills").glob("*/SKILL.md"))
    assert len(skills) == 7
    for path in skills:
        text = path.read_text(encoding="utf-8")
        assert text.startswith(f"---\nname: {path.parent.name}\ndescription: "), path
    data = ROOT / "examples/prenatal-cost"
    costs = read(data / "costs-example.json")
    assert all(r["unit_vnd"] * r["quantity"] == r["subtotal_vnd"] for r in costs["rows"])
    assert sum(r["subtotal_vnd"] for r in costs["rows"]) == costs["total_vnd"] == 15740000
    assert len(cost_examples()) == 3
    mods = read(ROOT / "voice/model-manifest.json")["files"]
    assert len(mods) == 13 and sum(bool(r["required"]) for r in mods) == 9
    assert all(re.fullmatch("[0-9a-f]{64}", r["sha256"]) for r in mods)
    cues = read(data / "cues-template.json")
    assert cues["approved"] is False
    assert all(v is None for s in cues["scenes"] for v in s["events"].values())
    assert all(ord(c) in CMAP for c in "ĐỘ MỜ DA GÁY TRIỆU THÁNG Bắp Bông × đ")
    assert shape_text("Ba\u0306\u0301p") == shape_text("Bắp")


def check_projects():
    items = load_project()
    assert len(items) == 3 and len(LAYOUTS) == 6
    sample = items[0]
    for layout in LAYOUTS:
        episode = for_render(validate(dict(sample, layout=layout)))
        for n in (0, 37, 78, 100, 157, 181, 220, FRAMES - 1):
            svg = frame(episode, n)
            assert "NaN" not in svg
            ET.fromstring(f"<svg>{svg}</svg>".encode())
    for patch in ({"name": "../bad"}, {"name": "bap-va-bong"}, {"name": "com1"},
                  {"layout": "missing"}, {"bap": []}, {"bongMotion": "wrong"},
                  {"title": ["a"]}, {"rows": []}, {"amount": "W" * 50}, {"label": "🐣"}):
        try:
            validate(dict(sample, **patch))
        except ValueError:
            continue
        raise AssertionError(patch)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "test.json"
        path.write_text(json.dumps({"scenes": [sample, sample]}), encoding="utf-8")
        try:
            load_project(path)
        except ValueError as error:
            assert "trùng" in str(error)
        else:
            raise AssertionError("Duplicate output filename")


def check_library():
    source = (ROOT / "template/art.js").read_text(encoding="utf-8")
    data = json.loads(source.split("const ART = ", 1)[1].strip().removesuffix(";"))
    assert data["style"] == STYLE and data["scenes"] == load_project()
    assert data["layouts"] == LAYOUTS and data["actions"] == ACTIONS
    examples = load_project(ROOT / "template/bo-cuc.json")
    assert set(data["examples"]) == set(LAYOUTS) and len(examples) == len(LAYOUTS)
    assert all(data["examples"][e["layout"]] == e for e in examples)
    assert len(ACTIONS) == 10 and len(MOODS) == 5 and COUNT == 18 and RATE == 12
    assert set(data["characters"]) == {"bap", "bong"}
    assert {"wallet", "print", "sum"} <= set(PROPS) == set(data["props"])
    assert {"coin", "calendar", "photo", "heart"} <= set(ICONS) == set(data["icons"])
    ui = {"line", "glint", "heart", "ask", "reply", "tape", "marker", "underline", "divider"}
    ui.update("card-" + key for key in STYLE["accents"])
    ui.update("icon-" + key for key in ICONS)
    assert ui <= {p.stem for p in (ASSETS / "ui").glob("*.svg")}
    assert set(PROPS) == {p.stem for p in (ASSETS / "props").glob("*.svg")}
    parser = ET.XMLParser(resolve_entities=False, no_network=True)
    for group, count in {"characters": 10, "motions": 20, "props": len(PROPS), "layouts": 6, "ui": None}.items():
        files = list((ASSETS / group).rglob("*.svg"))
        if count is not None:
            assert len(files) == count, group
        for file in files:
            if group in ("ui", "props"):
                prefix = file.stem.split("-", 1)[0]
                kind = "prop" if group == "props" else prefix if prefix in {"icon", "card"} else "part"
                try:
                    check_style(file.read_bytes(), kind)
                except ValueError as error:
                    raise AssertionError(f"{file.name}: {error}") from error
            svg = ET.parse(str(file), parser).getroot()
            assert svg.tag == "{http://www.w3.org/2000/svg}svg"
            assert svg.find(".//{*}path") is not None
            assert svg.find(".//{*}image") is None and svg.find(".//{*}script") is None
            if group == "layouts":
                assert file.stem in LAYOUTS
                assert (svg.get("width"), svg.get("height")) == ("1080", "1920")
            if group == "motions":
                keys = svg.findall(".//{*}animate")
                assert len(keys) == COUNT
                for i, key in enumerate(keys):
                    assert key.get("dur") == "1.5s" and key.get("calcMode") == "discrete"
                    values = key.get("values").split(";")
                    assert len(values) == COUNT and values.count("1") == 1 and values[i] == "1"
    for actor in ("bap", "bong"):
        for mood in MOODS:
            layers = reaction(actor == "bong", mood, 0)
            assert list(layers) == data["characters"][actor][mood]
            assert "".join(layers) in (ASSETS / "characters" / f"{actor}-{mood}.svg").read_text()
        for key in ACTIONS:
            poses = [action(actor == "bong", key, n) for n in range(COUNT)]
            assert len(set(poses)) >= 2 and poses[0] == poses[-1], (actor, key)
            assert [list(p) for p in poses] == data["motions"][actor][key]
            vector = (ASSETS / "motions" / actor / f"{key}.svg").read_text()
            assert all("".join(layers) in vector for layers in poses)
    check_loop(ASSETS / "cu-dong.webp", (1480, 720))


def check_scarf_join():
    """Only the small inner edge of the front wing may change at the scarf."""
    def render(layers):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="480" '
               f'viewBox="-110 {characters.FLOOR - 226} 220 240" '
               'stroke-linecap="round" stroke-linejoin="round">'
               + "".join(layers) + '</svg>')
        with Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))) as image:
            return image.convert("RGBA")

    for key in ("wave", "cheer", "jump"):
        with patch.object(characters, "scarf_join", return_value=None):
            original = [action(False, key, i) for i in range(COUNT)]
        for i, before in enumerate(original):
            after = action(False, key, i)
            assert before[0] == after[0], (key, i, "knot or body changed")
            diff = ImageChops.difference(render(before), render(after))
            assert diff.getchannel("A").getbbox() is None, (key, i, "silhouette changed")
            bounds = diff.convert("RGB").getbbox()
            if i == 4:
                assert bounds, (key, "missing shoulder join")
            if bounds:
                x, y, right, bottom = bounds
                assert x > 260 and right < 350 and right-x <= 36 and bottom-y <= 36, (key, i, bounds)
    print("PASS  54 frames retain the original silhouette and knot side")


def check_loop(path, size):
    with Image.open(path) as image:
        assert image.size == size and image.is_animated and image.info["loop"] == 0
        duration = 0
        for item in ImageSequence.Iterator(image):
            item.load()
            duration += item.info["duration"]
        assert duration == 1500, path


def check_package():
    archive = ROOT / "build/bo-mau-bap-bong.zip"
    if not archive.is_file():
        return
    kit = archive.with_suffix("")
    with ZipFile(archive) as z:
        assert z.testzip() is None
        catalog = read(kit / "library.json")
        expected = {"index.html", "mau.json", "bo-cuc.json", "library.json", "NOTICE.md", "PatrickHand-OFL.txt",
                    "HUONG-DAN.md", "cu-dong.png", "cu-dong.webp"}
        for svg in ASSETS.rglob("*.svg"):
            name = svg.relative_to(ASSETS).as_posix()
            assert z.read(name) == svg.read_bytes()
            expected.add(name)
            if name.startswith("motions/"):
                expected.add(name[:-4] + ".webp")
                check_loop(kit / (name[:-4] + ".webp"), (440, 480))
                for n in range(1, COUNT + 1):
                    expected.add("frames/" + name[8:-4] + f"/{n:02d}.png")
            else:
                expected.add(name[:-4] + ".png")
        assert set(z.namelist()) == expected
        assert catalog["art"] == sorted(name for name in expected if name.endswith(".svg"))
        html = z.read("index.html").decode()
        assert '<script src="art.js">' not in html and "const ART = " in html
        for name in expected:
            assert z.read(name) == (kit / name).read_bytes(), name
            if name.endswith(".png") and "/" in name:
                with Image.open(kit / name) as im:
                    if name.startswith("layouts/"):
                        assert im.size == (1080, 1920)
                    else:
                        x, y, right, bottom = im.getchannel("A").getbbox()
                        assert 0 < x < right < im.width and 0 < y < bottom < im.height, name
                        if name.startswith("frames/"):
                            assert im.size == (440, 480)
    print("PASS  ZIP, 360 transparent frames, 20 WebP loops and standalone editor")


if __name__ == "__main__":
    check_sources()
    check_projects()
    check_library()
    check_scarf_join()
    check_package()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(StyleTests)
    if not unittest.TextTestRunner().run(suite).wasSuccessful():
        raise SystemExit(1)
    print("PASS  Sources, data, fonts, JSON, poses, motions, layouts and SVG library")
