from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class GalleryImages(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.variants = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images.append(dict(attrs)["src"])
        if tag == "source":
            self.variants.append(dict(attrs)["srcset"])


class LogoWallTests(unittest.TestCase):
    def test_galleries_are_current(self):
        subprocess.run([sys.executable, str(ROOT / "scripts/sync_logo_wall.py"), "--check"],
                       capture_output=True, check=True)

    def test_all_galleries_use_the_same_local_images(self):
        expected = None
        for name in ("README.md", "README.en.md", "SKILL.md", "docs/index.html", "docs/en/index.html"):
            page = ROOT / name
            wall = page.read_text(encoding="utf-8").split("<!-- logo-wall:start -->")[1].split("<!-- logo-wall:end -->")[0]
            parser = GalleryImages()
            parser.feed(wall)
            files = [(page.parent / src).resolve() for src in parser.images]
            self.assertGreaterEqual(len(files), 24)
            self.assertEqual(len(set(files)), len(files))
            for path in files + [(page.parent / src).resolve() for src in parser.variants]:
                self.assertTrue(path.is_relative_to(ROOT / "docs/assets") and path.is_file(), path)
            if expected is None:
                expected = files
            self.assertEqual(files, expected)
