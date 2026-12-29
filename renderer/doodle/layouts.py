"""A layout selects the information hierarchy and who stands on the line."""
from .cards import FIELDS, headline, highlight, slip
from .ink import COLORS, INK, group, lettering, path, progress

LAYOUTS = {
    "duo": "Thẻ đôi",
    "cover": "Trang bìa",
    "bap": "Bắp dẫn chuyện",
    "bong": "Bông dẫn chuyện",
    "dialogue": "Hỏi và đáp",
    "result": "Chốt kết quả",
}

EXTRA_FIELDS = {
    "ask": (287, 411, 46, 328, "center", .85, INK),
    "reply": (431, 602, 46, 330, "center", .85, INK),
    "subject": (360, 396, 62, 480, "center", 1, INK),
    "total": (360, 528, 96, 475, "center", 1.5, INK),
    "caption": (360, 638, 38, 455, "center", .65, COLORS["caption"]),
}
FIELDS.update(EXTRA_FIELDS)


def bubble(right, accent):
    body = path("M-137 -62 Q-207 -59 -201 3 Q-200 59 -142 62 "
                "L-102 62 Q-103 81 -115 92 Q-82 88 -67 62 "
                "Q29 66 144 61 C225 56 220 -60 144 -62 Q-4 -66 -137 -62Z",
                accent if right else COLORS["card"])
    if right:
        return group(body,431,602,-1,-1)
    return group(body,287,411,1)


def result_mark(accent):
    return group(highlight(accent), 360, 555, -1, 1.46, 1.24)


def information(item, f):
    layout = item.get("layout", "duo")
    if layout == "cover":
        return headline(item, min(f, 65))
    if layout == "dialogue":
        ask = bubble(False, item["accent"]) + lettering(item["title"][0], *FIELDS["ask"])
        reply = bubble(True, item["accent"]) + lettering(item["title"][1], *FIELDS["reply"])
        return ask + group(reply, opacity=progress(f, 72, 6))
    if layout == "result":
        amount = result_mark(item["accent"]) + lettering(item["amount"], *FIELDS["total"])
        return (lettering(item["label"], *FIELDS["subject"])
                + group(amount, opacity=progress(f, 72, 6))
                + group(lettering(item["note"], *FIELDS["caption"]), opacity=progress(f, 89, 6)))
    return headline(item, f) + slip(item, f)
