#!/usr/bin/env python3
"""Generate 1200x630 social cards and favicon.ico (needs Pillow; run from the repo root).

    python3 scripts/social_images.py

Writes assets/img/social/<slug>.png for every page in build.PAGES that has no
explicit "image", plus assets/img/favicon.ico. Re-run after adding a page.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

OUT = ROOT / "assets" / "img" / "social"
FONT = "/System/Library/Fonts/Helvetica.ttc"
BG, BAR, BRAND, INK, SUB = "#eaf3f9", "#0b7a75", "#0b7a75", "#1a2a4a", "#44597a"


def font(size, bold=False):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


def card(title, subtitle, path):
    im = Image.new("RGB", (1200, 630), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 28, 630], fill=BAR)
    d.text((100, 118), build.SITE_NAME, font=font(36), fill=BRAND)
    size = 76
    while True:
        f = font(size, bold=True)
        lines = wrap(d, title, f, 1000)
        if len(lines) <= 2 or size <= 52:
            break
        size -= 6
    y = 300 - (len(lines) - 1) * (size + 8) // 2 - size // 2
    for line in lines:
        d.text((100, y), line, font=f, fill=INK)
        y += size + 12
    for line in wrap(d, subtitle, font(38), 1000)[:2]:
        d.text((100, y + 14), line, font=font(38), fill=SUB)
        y += 50
    im.save(path, optimize=True)


def favicon():
    big = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle([0, 0, 255, 255], radius=64, fill=BAR)
    f = font(150, bold=True)
    box = d.textbbox((0, 0), "P", font=f)
    d.text(((256 - box[2] - box[0]) / 2, (256 - box[3] - box[1]) / 2), "P", font=f, fill="#fff")
    big.save(ROOT / "assets" / "img" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for page in build.PAGES:
        if page.get("image"):
            continue
        name = (page["path"].strip("/").replace("/", "-") or "home") + ".png"
        parts = re.split(r"\s[–|]\s|:\s", page["title"], maxsplit=1)
        title = page.get("crumb") or build.SITE_ALT
        subtitle = parts[1].replace(" | " + build.SITE_NAME, "") if len(parts) > 1 else ""
        if not subtitle or subtitle == build.SITE_ALT or title.lower() in subtitle.lower():
            subtitle = "Peptide Calculator guide" if page.get("article") else "Free browser-based calculators and guides"
        card(title, subtitle, OUT / name)
        print("card", name, "|", title, "|", subtitle)
    favicon()


if __name__ == "__main__":
    main()
