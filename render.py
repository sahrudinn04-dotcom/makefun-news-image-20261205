#!/usr/bin/env python3
"""Render the world-news front page for Saturday, 5 December 2026.

Reads stories.json next to this file (a lead story plus four grid panels)
and writes entry.png in the same directory: a 1024x1024 JPEG newspaper
front page — navy masthead, lead story with a skyline chart, a 2x2 grid of
panels, and a footer. Deterministic: same stories.json always renders the
same bytes (no timestamps, no randomness).

Usage: python3 render.py
"""

import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1024, 1024

PAPER = (247, 242, 231)      # warm cream
NAVY = (20, 34, 74)          # masthead + chart bars
GOLD = (201, 162, 39)        # rule + sun
RED = (154, 27, 32)          # kickers + numbers
INK = (24, 24, 24)           # body text
GREY = (96, 96, 96)          # source lines
SKY = (214, 228, 240)        # chart sky

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.load_default()


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_PLAIN = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"

MARGIN = 28
GUTTER = 24


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, width: int):
    """Greedy word wrap returning a list of lines that fit `width` pixels."""
    lines: list[str] = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = f"{current} {word}"
            if draw.textlength(trial, font=fnt) <= width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_panel(draw, box, number, story):
    """One grid panel: numbered circle, kicker, headline, summary, source."""
    x0, y0, x1, y1 = box
    draw.ellipse((x0, y0, x0 + 30, y0 + 30), fill=NAVY)
    num_font = font(SANS_BOLD, 17)
    tw = draw.textlength(str(number), font=num_font)
    draw.text((x0 + 15 - tw / 2, y0 + 5), str(number), font=num_font, fill=(255, 255, 255))
    kicker_font = font(SANS_BOLD, 17)
    draw.text((x0 + 40, y0 + 5), story["kicker"].upper(), font=kicker_font, fill=RED)

    head_font = font(SERIF, 27)
    y = draw_lines(draw, wrap(draw, story["headline"], head_font, x1 - x0),
                   x0, y0 + 42, head_font, INK, 33)

    body_font = font(SANS, 16)
    y = draw_lines(draw, wrap(draw, story["summary"], body_font, x1 - x0),
                   x0, y + 8, body_font, INK, 21)

    src_font = font(SANS, 13)
    draw.text((x0, y1 - 18), f"Source: {story['source']}", font=src_font, fill=GREY)


def draw_skyline(draw, box):
    """Simple city skyline: pale sky, navy bars, gold sun, grey street."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    bars = [0.42, 0.62, 0.48, 0.78, 0.55, 0.72, 0.46, 0.66]
    n = len(bars)
    bw = (x1 - x0) // n
    base = y1 - 14
    for i, frac in enumerate(bars):
        top = y0 + int((base - y0) * (1 - frac))
        draw.rectangle((x0 + i * bw + 3, top, x0 + (i + 1) * bw - 3, base), fill=NAVY)
    cx, cy, r = x1 - 55, y0 + 48, 30
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
    draw.rectangle((x0, base, x1, y1), fill=(128, 134, 150))


def main() -> None:
    stories = json.loads((HERE / "stories.json").read_text(encoding="utf-8"))
    lead = stories["lead"]
    panels = stories["panels"]

    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead ---
    draw.rectangle((0, 0, W, 128), fill=NAVY)
    title_font = font(SERIF, 58)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=title_font)
    draw.text(((W - tw) / 2, 18), title, font=title_font, fill=(255, 255, 255))
    draw.line((W / 2 - 190, 92, W / 2 + 190, 92), fill=GOLD, width=2)
    date_font = font(SANS_BOLD, 21)
    date = "SATURDAY  ·  5 DECEMBER 2026"
    tw = draw.textlength(date, font=date_font)
    draw.text(((W - tw) / 2, 103), date, font=date_font, fill=GOLD)
    draw.rectangle((0, 128, W, 134), fill=RED)

    # --- lead story: text left, skyline right ---
    lead_x0, lead_y0 = MARGIN, 156
    lead_w = 560
    chart = (lead_x0 + lead_w + GUTTER, lead_y0, W - MARGIN, lead_y0 + 205)
    draw_skyline(draw, chart)
    caption_font = font(SANS, 13)
    draw.text((chart[0], chart[3] + 8), "The world today — 5 December 2026",
              font=caption_font, fill=GREY)

    kicker_font = font(SANS_BOLD, 17)
    draw.text((lead_x0, lead_y0), lead["kicker"].upper(), font=kicker_font, fill=RED)
    head_font = font(SERIF, 40)
    y = draw_lines(draw, wrap(draw, lead["headline"], head_font, lead_w),
                   lead_x0, lead_y0 + 28, head_font, INK, 48)
    body_font = font(SANS, 17)
    y = draw_lines(draw, wrap(draw, lead["summary"], body_font, lead_w),
                   lead_x0, y + 10, body_font, INK, 23)
    src_font = font(SANS, 14)
    draw.text((lead_x0, y + 10), f"Source: {lead['source']}", font=src_font, fill=GREY)

    # --- divider + 2x2 grid ---
    grid_y = 448
    draw.line((MARGIN, grid_y - 14, W - MARGIN, grid_y - 14), fill=GREY, width=1)
    col_w = (W - 2 * MARGIN - GUTTER) // 2
    row_h = 236
    for i, story in enumerate(panels):
        col = i % 2
        row = i // 2
        x0 = MARGIN + col * (col_w + GUTTER)
        y0 = grid_y + row * row_h
        if col == 1:
            draw.line((x0 - GUTTER // 2, y0, x0 - GUTTER // 2, y0 + row_h - 28), fill=GREY, width=1)
        if row == 1:
            draw.line((MARGIN, y0 - 14, W - MARGIN, y0 - 14), fill=GREY, width=1)
        draw_panel(draw, (x0, y0, x0 + col_w, y0 + row_h - 28), i + 2, story)

    # --- footer ---
    footer_font = font(SERIF_PLAIN, 14)
    footer = "Five stories first published on 5 December 2026 — each checked on the live article page."
    tw = draw.textlength(footer, font=footer_font)
    draw.text(((W - tw) / 2, H - 34), footer, font=footer_font, fill=GREY)

    img.save(HERE / "entry.png", format="JPEG", quality=92)
    print(f"render.py: wrote entry.png ({(HERE / 'entry.png').stat().st_size} bytes)")


if __name__ == "__main__":
    main()
