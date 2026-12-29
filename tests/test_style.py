"""Exercise the standalone extension pack as well as the full repo."""
from pathlib import Path
import sys
import unittest
from xml.etree import ElementTree

from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "renderer"))

from check_style import check
from doodle.cards import card_base, mount_card
from doodle.ink import BOXES, COLORS, MOTION, STAGE, STYLE, svg
from doodle.motions import COUNT, RATE
from doodle.props import contacts
from doodle.scenes import FPS, FRAMES, cast
from style_example import DROP, goal_card, jar, jar_gesture, jar_icon, jar_scene, sample, stamps


class StyleTests(unittest.TestCase):
    def test_both_families(self):
        cases = {
            "icon": ("assets/ui/icon-coin.svg","docs/style/icon.svg"),
            "prop": ("assets/props/wallet.svg","docs/style/prop.svg"),
            "card": ("assets/ui/card-mint.svg","docs/style/card.svg"),
            "part": ("docs/style/stamps.svg",),
        }
        for role, files in cases.items():
            for filename in files:
                with self.subTest(filename=filename):
                    check((ROOT/filename).read_bytes(), role)
        for role, body in (("icon",jar_icon()),("prop",jar(180)[0]),("card",goal_card(220))):
            self.assertEqual((ROOT/f"docs/style/{role}.svg").read_text(encoding="utf-8"),
                             svg(body, BOXES[role]))

    def test_drift_is_detected(self):
        icon = svg(jar_icon(), BOXES["icon"])
        for bad in (icon.replace(COLORS["ink"],"#ff00ff"),
                    icon.replace('linejoin="round"', 'linejoin="miter"'),
                    icon.replace("<path ", '<path transform="translate(19 0)" ',1),
                    icon.replace("</svg>", "<linearGradient/></svg>")):
            with self.assertRaises(ValueError):
                check(bad.encode(), "icon")
        with self.assertRaises(ValueError):
            check(icon.encode(),"card")

    def test_card_and_motion(self):
        entry = MOTION["cardIn"]
        self.assertFalse(goal_card(entry-1))
        for offset, shift in MOTION["cardOffsets"]:
            layer = ElementTree.fromstring(mount_card(card_base(COLORS["mint"]),entry+offset))
            self.assertIn(f"translate(0 {shift})", layer.attrib["transform"])
        for key in STYLE["accents"]:
            color = COLORS[key]
            for n in (0,3,5):
                card = goal_card(FRAMES-1, color, n)
                self.assertIn(color, card)
                self.assertEqual(stamps(180,color,n).count('fill="'+COLORS["coral"]+'"'), n)
                check(svg(card,BOXES["card"]).encode(), "card")
        with self.assertRaisesRegex(ValueError, "tràn khung"):
            check(svg(goal_card(entry), BOXES["card"]).encode(), "card")
        for f in (*range(entry,entry+14), 94, 120, 149, 156, FRAMES-1):
            check(svg(goal_card(f), BOXES["cardMotion"]).encode(), "card")
        self.assertEqual(goal_card(160),goal_card(FRAMES-1))
        self.assertEqual(COUNT / RATE, 1.5)
        self.assertNotEqual(sample(165),sample(171))

    def test_prop_and_grips(self):
        self.assertEqual(contacts(None, None), (None, None))
        self.assertEqual(contacts((-49,-52), None), (jar(0)[1], None))
        self.assertEqual(contacts(None, (49,-52)), (None, jar(0)[2]))
        frames = set()
        for f in range(MOTION["cardIn"]):
            art, left, right = jar(f)
            frames.add(art)
            self.assertEqual(STAGE["bap"] + left[0], STAGE["center"]-49)
            self.assertEqual(STAGE["bong"] - right[0], STAGE["center"]+49)
            self.assertEqual(left[1],right[1])
            check(svg(art, BOXES["prop"]).encode(), "prop")
            self.assertIn(art, jar_scene(f))
        self.assertGreater(len(frames), 12)
        self.assertEqual(jar(54),jar(FRAMES-1))

    def test_action_and_response(self):
        for bunny in (False, True):
            self.assertLess(jar_gesture("jar", DROP-13, bunny)[3], 0)
            self.assertGreater(jar_gesture("jar", DROP+5, bunny)[3], 0)
            self.assertEqual(jar_gesture("jar", DROP+5, bunny)[1], "joy")
        for f in (MOTION["cardIn"], MOTION["reaction"], FRAMES-1):
            self.assertEqual(jar_scene(f), cast({"prop":"jar"}, f, prop_draw=jar))

    def test_preview(self):
        with Image.open(ROOT/"docs/style/motion.webp") as image:
            self.assertTrue(image.is_animated)
            duration = 0
            for frame in ImageSequence.Iterator(image):
                frame.load()
                duration += frame.info["duration"]
            self.assertEqual(duration, round(1000*FRAMES/FPS))


if __name__ == "__main__":
    unittest.main()

