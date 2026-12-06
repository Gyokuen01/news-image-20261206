#!/usr/bin/env python3
"""Render a one-page newspaper image summing up 6 December 2026 world news.

Deterministic: fixed layout, fixed text, no randomness, no timestamps.
Output: entry.png, 1024x1024, under 1 MiB.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (180, 175, 165)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=4):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def pict_mine(d, x, y, s):
    d.polygon([(x, y + s), (x + s * 0.35, y + s * 0.25), (x + s * 0.55, y + s * 0.6),
               (x + s * 0.75, y + s * 0.2), (x + s, y + s)], fill=(122, 94, 60))
    d.polygon([(x + s * 0.28, y + s * 0.32), (x + s * 0.35, y + s * 0.25),
               (x + s * 0.42, y + s * 0.32)], fill=(255, 255, 255))
    d.line([(x + s * 0.1, y + s * 0.15), (x + s * 0.5, y + s * 0.55)], fill=(60, 60, 60), width=5)
    d.line([(x + s * 0.5, y + s * 0.15), (x + s * 0.1, y + s * 0.55)], fill=(60, 60, 60), width=5)


def pict_jet(d, x, y, s):
    d.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.95, y + s * 0.4),
               (x + s * 0.55, y + s * 0.6), (x + s * 0.45, y + s * 0.75)],
              fill=(70, 110, 160))
    d.polygon([(x + s * 0.45, y + s * 0.6), (x + s * 0.6, y + s * 0.35),
               (x + s * 0.7, y + s * 0.55)], fill=(50, 85, 130))
    d.line([(x + s * 0.1, y + s * 0.85), (x + s * 0.9, y + s * 0.85)], fill=(120, 120, 120), width=3)


def pict_blast(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.42
    pts = []
    for i in range(16):
        ang = 3.14159 * 2 * i / 16
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang),
                    cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(230, 120, 30))
    d.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35],
              fill=(255, 200, 60))


def pict_gavel(d, x, y, s):
    d.rectangle([x + s * 0.15, y + s * 0.2, x + s * 0.85, y + s * 0.45], fill=(80, 60, 40))
    d.rectangle([x + s * 0.45, y + s * 0.45, x + s * 0.55, y + s * 0.85], fill=(60, 45, 30))
    d.rectangle([x + s * 0.2, y + s * 0.85, x + s * 0.8, y + s * 0.92], fill=(120, 120, 120))


def pict_flame(d, x, y, s):
    d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.85, y + s * 0.45),
               (x + s * 0.75, y + s * 0.75), (x + s * 0.5, y + s * 0.95),
               (x + s * 0.25, y + s * 0.75), (x + s * 0.15, y + s * 0.45)],
              fill=(235, 110, 20))
    d.polygon([(x + s * 0.5, y + s * 0.4), (x + s * 0.68, y + s * 0.62),
               (x + s * 0.6, y + s * 0.85), (x + s * 0.4, y + s * 0.85),
               (x + s * 0.32, y + s * 0.62)], fill=(255, 205, 60))


PICTS = {
    "mine": pict_mine,
    "jet": pict_jet,
    "blast": pict_blast,
    "gavel": pict_gavel,
    "flame": pict_flame,
}

LEAD = {
    "kicker": "LEAD STORY  ·  PAKISTAN",
    "headline": "Militants attack Reko Diq mine",
    "summary": ("Gunmen stormed the Reko Diq copper-gold mine in Balochistan "
                "and took workers hostage, including an Australian. Troops "
                "killed the attackers; several hostages died."),
    "pict": "mine",
}

STORIES = [
    {
        "kicker": "MIDDLE EAST",
        "headline": "US F-16 crashes near Hormuz",
        "summary": ("An American F-16 went down near the Strait of Hormuz "
                    "and the pilot was rescued, as the US said it struck "
                    "Iranian mine-laying drones."),
        "pict": "jet",
    },
    {
        "kicker": "UKRAINE",
        "headline": "Russian strikes kill 25",
        "summary": ("Missiles hit Kyiv and other cities, damaging the German "
                    "embassy. Britain's MI6 chief said Russian dead have "
                    "passed 600,000."),
        "pict": "blast",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Fort Hood shooter executed",
        "summary": ("Nidal Hasan was executed by firing squad — the first "
                    "US military execution since 1961."),
        "pict": "gavel",
    },
    {
        "kicker": "CHINA",
        "headline": "Tunnel truck fire kills 26",
        "summary": ("A truck caught fire inside a motorway tunnel in "
                    "south-east China, killing 26 people."),
        "pict": "flame",
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((32, 28), "THE WORLD TODAY", font=font(F_BOLD, 58), fill=(255, 255, 255))
    date = "6 DECEMBER 2026"
    dw = d.textlength(date, font=font(F_BOLD, 30))
    d.text((W - 32 - dw, 42), date, font=font(F_BOLD, 30), fill=(255, 205, 60))
    d.rectangle([0, 118, W, 124], fill=RED)

    # Lead story
    d.rectangle([32, 148, 300, 416], outline=RULE, width=2)
    PICTS[LEAD["pict"]](d, 62, 178, 208)
    tx = 330
    d.text((tx, 150), LEAD["kicker"], font=font(F_BOLD, 24), fill=RED)
    y = draw_wrapped(d, tx, 186, LEAD["headline"], font(F_BOLD, 40), 660, INK, spacing=6)
    draw_wrapped(d, tx, y + 10, LEAD["summary"], font(F_REG, 22), 660, (50, 50, 50), spacing=6)

    # Divider
    d.line([(32, 448), (W - 32, 448)], fill=RULE, width=2)

    # Grid of four stories
    cell_w, cell_h = 470, 232
    x0, y0 = 32, 472
    for i, st in enumerate(STORIES):
        cx = x0 + (i % 2) * (cell_w + 20)
        cy = y0 + (i // 2) * (cell_h + 16)
        d.rectangle([cx, cy, cx + 92, cy + 92], outline=RULE, width=2)
        PICTS[st["pict"]](d, cx + 8, cy + 8, 76)
        sx = cx + 110
        d.text((sx, cy + 2), st["kicker"], font=font(F_BOLD, 18), fill=RED)
        y = draw_wrapped(d, sx, cy + 30, st["headline"], font(F_BOLD, 25),
                         cell_w - 110, INK, spacing=4)
        draw_wrapped(d, sx, y + 6, st["summary"], font(F_REG, 18),
                     cell_w - 110, (50, 50, 50), spacing=4)

    # Footer
    foot = "One image summing up 6 December 2026 world news  ·  Built for make.fun"
    fw = d.textlength(foot, font=font(F_REG, 18))
    d.text(((W - fw) / 2, 984), foot, font=font(F_REG, 18), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
