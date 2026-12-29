"""Read the same editable scenes saved by the offline template."""
import json
from pathlib import Path
import re
import unicodedata

from .cards import FIELDS, ICONS
from .characters import MOODS
from .ink import COLORS, FONT, ROOT, STYLE, shape_text
from .props import PROPS
from .motions import ACTIONS
from .layouts import LAYOUTS

DEFAULT = ROOT / "template/mau.json"
RESERVED = {"con", "prn", "aux", "nul", "bap-va-bong"}
RESERVED.update(f"{prefix}{n}" for prefix in ("com", "lpt") for n in range(1, 10))


def field(key, text):
    if not isinstance(text, str):
        raise ValueError(f"{key} cần là chuỗi")
    text = unicodedata.normalize("NFC", text.strip())
    if not text and key == "note":
        return ""
    if not text or len(text) > 100:
        raise ValueError(f"Kiểm tra nội dung ô {key}")
    _, left, right, _ = shape_text(text)
    width = FIELDS[key][3]
    if width * FONT["head"].unitsPerEm / (right - left) < STYLE["stage"]["minType"]:
        raise ValueError(f"Rút gọn ô {key} để đọc được trên điện thoại")
    return text


def validate(data):
    if not isinstance(data, dict):
        raise ValueError("Mỗi cảnh cần là một đối tượng JSON")
    name = data.get("name")
    if (not isinstance(name, str) or not re.fullmatch("[a-z0-9][a-z0-9_-]{0,63}", name)
            or name in RESERVED):
        raise ValueError("Tên tệp cần dùng chữ thường a-z, số, dấu - hoặc _ và không trùng tên hệ thống")
    for key, choices in (("accent", STYLE["accents"]), ("prop", (*PROPS, "none")),
                         ("bap", MOODS), ("bong", MOODS)):
        if not isinstance(data.get(key), str) or data[key] not in choices:
            raise ValueError(f"{key} cần thuộc nhóm {', '.join(choices)}")
    for key in ("title", "rows"):
        if not isinstance(data.get(key), list) or len(data[key]) != 2:
            raise ValueError(f"{key} cần đúng hai dòng")
    rows = []
    for i, row in enumerate(data["rows"], 1):
        if not isinstance(row, list) or len(row) != 3 or row[0] not in ICONS:
            raise ValueError(f"Dòng {i} cần mã biểu tượng, nhãn và giá trị")
        rows.append([row[0], field(f"left{i}", row[1]), field(f"right{i}", row[2])])
    layout = data.get("layout", "duo")
    if not isinstance(layout, str) or layout not in LAYOUTS:
        raise ValueError("Bố cục không hợp lệ")
    motions = {}
    for key in ("bapMotion", "bongMotion"):
        motion = data.get(key, "")
        if not isinstance(motion, str) or (motion and motion not in ACTIONS):
            raise ValueError(f"Cử động {key} không hợp lệ")
        motions[key] = motion
    if layout == "dialogue":
        field("ask", data["title"][0])
        field("reply", data["title"][1])
    return dict(name=name, layout=layout, **motions, prop=data["prop"], accent=data["accent"],
                bap=data["bap"], bong=data["bong"], rows=rows,
                title=[field("first", data["title"][0]), field("second", data["title"][1])],
                label=field("label", data.get("label")), amount=field("amount", data.get("amount")),
                note=field("note", data.get("note", "")))


def load_project(path=DEFAULT):
    obj = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict) or not isinstance(obj.get("scenes"), list) or not obj["scenes"]:
        raise ValueError("Tệp mẫu cần một danh sách scenes có ít nhất một cảnh")
    items = []
    names = set()
    for i, data in enumerate(obj["scenes"], 1):
        try:
            item = validate(data)
        except ValueError as error:
            raise ValueError(f"Cảnh {i} · {error}") from error
        if item["name"] in names:
            raise ValueError(f"Tên cảnh bị trùng: {item['name']}")
        names.add(item["name"])
        items.append(item)
    return items


def for_render(item):
    return dict(item, accent=COLORS[item["accent"]])
