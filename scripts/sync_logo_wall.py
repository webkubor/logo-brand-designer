#!/usr/bin/env python3
"""Publish local copies of verified artwork. Check all five galleries offline."""
import argparse
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets"
START = "<!-- logo-wall:start -->"
END = "<!-- logo-wall:end -->"
PROJECTS = ROOT / "references/current-logo-projects.json"
PAGES = ("README.md", "README.en.md", "SKILL.md", "docs/index.html", "docs/en/index.html")
DARK = {"wallpaper-generator", "scorecard", "muse-tv"}


def git(checkout, *args):
    return subprocess.check_output(["git", "-C", str(checkout), *args])


def validate_image(path, data):
    if path.suffix == ".svg":
        svg = ElementTree.fromstring(data)
        if svg.tag != "{http://www.w3.org/2000/svg}svg" or "viewBox" not in svg.attrib:
            raise ValueError(f"Invalid SVG: {path}")
    elif path.suffix != ".png" or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"Invalid image: {path}")


def load_marks(checkout=None):
    revision = git(checkout, "rev-parse", "origin/main").decode().strip() if checkout else None
    projects = json.loads(PROJECTS.read_text(encoding="utf-8"))
    marks, images, urls = [], {}, set()
    for key, project in projects.items():
        if not re.fullmatch(r"[a-z0-9-]+", key):
            raise ValueError(key)
        if "local" in project:
            file = project["local"]
        else:
            asset = project["asset"]
            file = f"gallery/{key}{Path(asset).suffix}"
        path = ASSETS / file
        if not path.resolve().is_relative_to(ASSETS.resolve()):
            raise ValueError(file)
        if revision and "local" not in project:
            details = json.loads(git(checkout, "show", f"{revision}:brand/{key}.json"))
            if details["status"] != "ready":
                raise ValueError(f"{key}: not ready in free-imgbed")
            data = git(checkout, "show", f"{revision}:{asset}")
        else:
            data = path.read_bytes()
        validate_image(path, data)
        images[path] = data
        if "darkAsset" in project:
            dark = path.with_name(key + "-dark.svg")
            variant = git(checkout, "show", f"{revision}:{project['darkAsset']}") if revision else dark.read_bytes()
            validate_image(dark, variant)
            images[dark] = variant
        url = project.get("url")
        if url:
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
                raise ValueError(f"{key}: expected public HTTPS URL")
            if url.rstrip("/") in urls:
                raise ValueError(f"{key}: duplicate project URL")
            urls.add(url.rstrip("/"))
        marks.append(dict(project, id=key, file=file))
    if not marks:
        raise ValueError("Empty gallery")
    return marks, images


def block(marks, page):
    website = page.endswith(".html")
    prefix = ("../assets/" if page.startswith("docs/en/") else "assets/") if website else "docs/assets/"
    tiles = []
    for mark in marks:
        label = escape(mark["label"])
        name = escape(mark.get("name", mark["label"]))
        asset = escape(prefix + mark["file"])
        url = escape(mark.get("url") or prefix + mark["file"])
        if website:
            tone = " logo-tile--dark" if mark["id"] in DARK else ""
            caption = label if len(name) > 16 else name
            tiles.append(
                f'    <a class="logo-tile{tone}" href="{url}" title="{name}" data-case="{name}">'
                f'<span class="logo-tile-mark"><img src="{asset}" width="120" height="120" loading="lazy" alt=""></span>'
                f'<span class="logo-tile-name">{caption}</span></a>')
            continue
        size = 54 if page == "SKILL.md" else 90
        image = f'<img src="{asset}" width="{size}" alt="{name}">'
        if "darkAsset" in mark:
            dark = asset.replace(".svg", "-dark.svg")
            image = f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}">{image}</picture>'
        if page == "SKILL.md":
            tiles.append(f'<a href="{url}">{image}</a>')
        else:
            tiles.append(f'    <td align="center" width="25%"><a href="{url}" title="{name}">'
                         f'{image}<br><sub>{label}</sub></a></td>')
    if website:
        return '<div class="logo-wall">\n' + "\n".join(tiles) + "\n</div>"
    if page == "SKILL.md":
        return '<p align="center">\n' + "\n".join(tiles) + "\n</p>"
    rows = ["  <tr>\n" + "\n".join(tiles[i:i + 4]) + "\n  </tr>" for i in range(0, len(tiles), 4)]
    return '<table width="100%">\n' + "\n".join(rows) + "\n</table>"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("imgbed", nargs="?", type=Path, help="Refresh from free-imgbed origin/main")
    parser.add_argument("--check", action="store_true", help="Check gallery files without writing")
    args = parser.parse_args()
    marks, contents = load_marks(args.imgbed)
    for page in PAGES:
        path = ROOT / page
        before, middle = path.read_text(encoding="utf-8").split(START)
        _, after = middle.split(END)
        contents[path] = (before + START + "\n" + block(marks, page) + "\n" + END + after).encode()
    for path, data in contents.items():
        if path.exists() and path.read_bytes() == data:
            continue
        if args.check:
            raise SystemExit(f"Out of date: {path.relative_to(ROOT)}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    print(f"{len(marks)} logos, {len(PAGES)} galleries")


if __name__ == "__main__":
    main()
