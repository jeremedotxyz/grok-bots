#!/usr/bin/env python3
"""Generate the grok-bots social preview card (1280 x 640).

Design: the official Grok logomark, giant on the right, with the guide
title on the left. The mark is xAI's trademark, used unaltered from the
official logo (docs/assets/grok-logo-official.svg, sourced from grok.com);
the PNG renders of it live in docs/assets/ as grok-mark-white.png and
grok-mark-black.png.

Outputs docs/assets/social-preview.png and docs/assets/social-preview.svg.
Only this optional artwork task requires Pillow.

Usage: python3 scripts/generate_social_preview.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets"
WIDTH, HEIGHT = 1280, 640

# The official Grok logomark paths, verbatim from grok-logo-official.svg
# (the two <path id="mark"> elements; viewBox 0 0 88 33, mark spans ~0-33.7 x 0.5-32.5).
MARK_PATHS = [
    "M13.2371 21.0407L24.3186 12.8506C24.8619 12.4491 25.6384 12.6057 25.8973 13.2294C27.2597 16.5185 26.651 20.4712 23.9403 23.1851C21.2297 25.8989 17.4581 26.4941 14.0108 25.1386L10.2449 26.8843C15.6463 30.5806 22.2053 29.6665 26.304 25.5601C29.5551 22.3051 30.562 17.8683 29.6205 13.8673L29.629 13.8758C28.2637 7.99809 29.9647 5.64871 33.449 0.844576C33.5314 0.730667 33.6139 0.616757 33.6964 0.5L29.1113 5.09055V5.07631L13.2343 21.0436",
    "M10.9503 23.0313C7.07343 19.3235 7.74185 13.5853 11.0498 10.2763C13.4959 7.82722 17.5036 6.82767 21.0021 8.2971L24.7595 6.55998C24.0826 6.07017 23.215 5.54334 22.2195 5.17313C17.7198 3.31926 12.3326 4.24192 8.67479 7.90126C5.15635 11.4239 4.0499 16.8403 5.94992 21.4622C7.36924 24.9165 5.04257 27.3598 2.69884 29.826C1.86829 30.7002 1.0349 31.5745 0.36364 32.5L10.9474 23.0341",
]

BLACK = (14, 14, 14)
WHITE = (245, 245, 245)
GREY = (150, 150, 150)
DIMGREY = (110, 110, 110)

TITLE = "grok bots"
SUBTITLE = "the ultimate guide to grok bots"
CHIPS = ["@grok  ·  grok bot  ·  the api  ·  grok build", "voice  ·  imagine  ·  builders"]
FOOTER = "jeremedotxyz  ·  dec 2026"


def _font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def make_png():
    img = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    draw = ImageDraw.Draw(img)
    mark = Image.open(ASSETS / "grok-mark-white.png").resize((600, 600), Image.LANCZOS)
    img.paste(mark, (740, 20), mark)
    draw.rectangle([64, 78, 164, 86], fill=WHITE)
    draw.text((64, 130), TITLE, font=_font(140), fill=WHITE)
    draw.text((66, 300), SUBTITLE, font=_font(44, bold=False), fill=GREY)
    draw.text((66, 380), CHIPS[0], font=_font(32, bold=False), fill=DIMGREY)
    draw.text((66, 428), CHIPS[1], font=_font(32, bold=False), fill=DIMGREY)
    draw.text((66, 552), FOOTER, font=_font(30, bold=False), fill=GREY)
    img.save(ASSETS / "social-preview.png")


def make_svg():
    mark = "".join(
        f'<path d="{d}" fill="#f5f5f5"/>' for d in MARK_PATHS
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640">
  <rect width="1280" height="640" fill="#0e0e0e"/>
  <g transform="translate(740,20) scale(17.8)">{mark}</g>
  <rect x="64" y="78" width="100" height="8" fill="#f5f5f5"/>
  <text x="64" y="250" font-family="DejaVu Sans, sans-serif" font-size="140" font-weight="bold" fill="#f5f5f5">grok bots</text>
  <text x="66" y="330" font-family="DejaVu Sans, sans-serif" font-size="44" fill="#969696">the ultimate guide to grok bots</text>
  <text x="66" y="406" font-family="DejaVu Sans, sans-serif" font-size="32" fill="#6e6e6e">@grok  ·  grok bot  ·  the api  ·  grok build</text>
  <text x="66" y="454" font-family="DejaVu Sans, sans-serif" font-size="32" fill="#6e6e6e">voice  ·  imagine  ·  builders</text>
  <text x="66" y="576" font-family="DejaVu Sans, sans-serif" font-size="30" fill="#969696">jeremedotxyz  ·  dec 2026</text>
</svg>
"""
    (ASSETS / "social-preview.svg").write_text(svg)


if __name__ == "__main__":
    make_png()
    make_svg()
    print("wrote docs/assets/social-preview.png and social-preview.svg")
