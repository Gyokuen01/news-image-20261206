#!/usr/bin/env python3
"""Render entry.png: one newspaper-style image summing up the world news of
Sunday 6 December 2026. Deterministic: same input -> same bytes (PNG with no
timestamps, fixed layout, fixed fonts). Run: python3 render.py -> entry.png
(1024x1024, well under the 1 MiB gate cap)."""

from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 30)
NAVY = (20, 50, 79)
GOLD = (201, 151, 0)
GREY = (90, 86, 76)
SLATE = (52, 68, 88)
SEA = (28, 96, 140)
ORANGE = (214, 110, 30)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    draw.text((x, y), text, font=font(SANS_B, 19), fill=color)
    return y + 26


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


# ---------------------------------------------------------------- icons
def icon_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 62))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.28), (x + w * 0.55, y + h)], fill=(74, 88, 104))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.18), (x + w, y + h)], fill=(58, 70, 86))
    d.polygon([(x + w * 0.28, y + h * 0.26), (x + w * 0.34, y + h * 0.26), (x + w * 0.31, y + h * 0.18)], fill=PAPER)
    d.pieslice([x + w * 0.60, y + h * 0.55, x + w * 0.86, y + h * 1.05], 180, 360, fill=(16, 20, 28))
    d.rectangle([x + w * 0.60, y + h * 0.80, x + w * 0.86, y + h], fill=(16, 20, 28))
    cx, cy = x + w * 0.82, y + h * 0.30
    d.polygon([(cx, cy - 26), (cx + 26, cy + 18), (cx - 26, cy + 18)], fill=RED)
    d.text((cx - 4, cy - 16), "!", font=font(SANS_B, 30), fill=(255, 255, 255))


def icon_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.ellipse([x + w * 0.68, y + h * 0.12, x + w * 0.92, y + h * 0.36], fill=(255, 214, 120))
    d.polygon([(x + w * 0.10, y + h * 0.50), (x + w * 0.55, y + h * 0.46), (x + w * 0.88, y + h * 0.50),
               (x + w * 0.55, y + h * 0.55)], fill=(240, 240, 235))
    d.polygon([(x + w * 0.18, y + h * 0.46), (x + w * 0.24, y + h * 0.28), (x + w * 0.34, y + h * 0.46)], fill=(240, 240, 235))
    d.polygon([(x + w * 0.30, y + h * 0.54), (x + w * 0.38, y + h * 0.66), (x + w * 0.46, y + h * 0.54)], fill=(220, 220, 215))
    d.polygon([(x + w * 0.10, y + h * 0.50), (x + w * 0.16, y + h * 0.38), (x + w * 0.22, y + h * 0.48)], fill=(220, 220, 215))
    for i, yy in enumerate((0.74, 0.82, 0.90)):
        d.arc([x + 8, y + h * yy - 8, x + w * 0.30, y + h * yy + 8], 200, 340, fill=(255, 255, 255), width=3)
        d.arc([x + w * 0.55, y + h * yy - 8, x + w - 8, y + h * yy + 8], 200, 340, fill=(255, 255, 255), width=3)


def icon_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 32, 44))
    d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.26, y + h], fill=(70, 74, 96))
    d.rectangle([x + w * 0.30, y + h * 0.28, x + w * 0.50, y + h], fill=(88, 92, 116))
    d.rectangle([x + w * 0.54, y + h * 0.52, x + w * 0.70, y + h], fill=(70, 74, 96))
    d.rectangle([x + w * 0.74, y + h * 0.38, x + w * 0.92, y + h], fill=(88, 92, 116))
    for bx, by, bw, bh in ((0.10, 0.50, 0.04, 0.05), (0.18, 0.50, 0.04, 0.05), (0.34, 0.34, 0.05, 0.06),
                           (0.42, 0.34, 0.05, 0.06), (0.58, 0.58, 0.04, 0.05), (0.78, 0.44, 0.04, 0.05),
                           (0.86, 0.44, 0.04, 0.05)):
        d.rectangle([x + w * bx, y + h * by, x + w * (bx + bw), y + h * (by + bh)], fill=(255, 214, 120))
    cx, cy = x + w * 0.62, y + h * 0.26
    pts = []
    for i in range(12):
        r = 30 if i % 2 == 0 else 13
        a = i * math.pi / 6
        pts.append((cx + r * __import__("math").cos(a), cy + r * __import__("math").sin(a)))
    d.polygon(pts, fill=(255, 170, 40))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 230, 150))


def icon_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx = x + w * 0.5
    d.rectangle([cx - 4, y + h * 0.18, cx + 4, y + h * 0.78], fill=(235, 225, 200))
    d.line([(cx - w * 0.32, y + h * 0.30), (cx + w * 0.32, y + h * 0.30)], fill=(235, 225, 200), width=6)
    d.ellipse([cx - 10, y + h * 0.12, cx + 10, y + h * 0.24], fill=(201, 151, 0))
    for s in (-1, 1):
        px = cx + s * w * 0.32
        d.line([(px, y + h * 0.30), (px - 22, y + h * 0.58)], fill=(235, 225, 200), width=3)
        d.line([(px, y + h * 0.30), (px + 22, y + h * 0.58)], fill=(235, 225, 200), width=3)
        d.pieslice([px - 26, y + h * 0.52, px + 26, y + h * 0.78], 0, 180, fill=(201, 151, 0))
    d.rectangle([cx - w * 0.22, y + h * 0.78, cx + w * 0.22, y + h * 0.86], fill=(235, 225, 200))


def icon_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(48, 40, 34))
    d.pieslice([x + w * 0.18, y + h * 0.12, x + w * 0.82, y + h * 1.15], 180, 360, fill=(16, 12, 10))
    d.arc([x + w * 0.18, y + h * 0.12, x + w * 0.82, y + h * 1.15], 180, 360, fill=(150, 140, 120), width=5)
    cx, cy = x + w * 0.5, y + h * 0.62
    d.polygon([(cx - 26, cy + 16), (cx - 12, cy - 8), (cx - 4, cy + 4), (cx + 2, cy - 26), (cx + 10, cy - 2),
               (cx + 22, cy + 2), (cx + 14, cy + 16)], fill=(255, 140, 30))
    d.polygon([(cx - 10, cy + 16), (cx - 4, cy + 2), (cx + 4, cy + 8), (cx + 10, cy + 16)], fill=(255, 210, 80))
    d.line([(x + w * 0.30, y + h * 0.92), (x + w * 0.70, y + h * 0.92)], fill=(255, 210, 80), width=4)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # margin

    # Masthead
    d.text((m, 30), "T H E   W O R L D   I N   O N E   P I C T U R E", font=font(SANS_B, 24), fill=RED)
    d.text((m, 62), "Sunday, 6 December 2026", font=font(SERIF_B, 56), fill=INK)
    d.text((m, 128), "Five stories that defined the day — from Pakistan to the Gulf, Kyiv, Texas and China.",
           font=font(SANS, 23), fill=GREY)
    rule(d, m, 164, W - 2 * m, INK, 3)
    rule(d, m, 170, W - 2 * m, INK, 1)

    # ---- Lead story: Reko Diq
    ly, lh = 186, 288
    icon_mine(d, m, ly, 360, lh)
    tx = m + 384
    kicker(d, tx, ly + 6, "PAKISTAN  ·  LEAD STORY", RED)
    y = para(d, tx, ly + 38, "Gunmen storm Reko Diq mine; hostages killed",
             font(SERIF_B, 40), INK, W - m - tx, 48)
    para(d, tx, y + 8,
         "Militants attacked the Reko Diq copper-gold mine in Balochistan, seizing "
         "hostages including Australians. Troops killed the attackers; several "
         "hostages died in the assault.",
         font(SANS, 24), (60, 58, 50), W - m - tx, 31)

    # ---- Grid of four
    gy, gh, gw, gap = 488, 228, 466, 14
    cells = [
        ("MIDDLE EAST", "US jet down near Hormuz",
         "An F-16 crashed by the Strait of Hormuz; the pilot was rescued. The US said it struck an Iranian mine-laying drone.",
         icon_jet),
        ("UKRAINE", "Russian strikes kill 25 in Ukraine",
         "Missiles battered Kyiv, damaging the German embassy. MI6 put Russian war dead past 600,000.",
         icon_kyiv),
        ("UNITED STATES", "US executes Fort Hood gunman",
         "Nidal Hasan died by firing squad — the first US military execution since 1961.",
         icon_scales),
        ("CHINA", "Tunnel truck fire kills 26",
         "A truck caught fire inside an expressway tunnel in south-east China, killing 26.",
         icon_tunnel),
    ]
    for i, (kick, head, body, icon) in enumerate(cells):
        cx = m + (i % 2) * (gw + gap)
        cy = gy + (i // 2) * (gh + gap)
        d.rectangle([cx, cy, cx + gw, cy + gh], outline=(180, 174, 158), width=2)
        icon(d, cx + 2, cy + 2, 140, gh - 4)
        tx2 = cx + 156
        kicker(d, tx2, cy + 12, kick, RED)
        y2 = para(d, tx2, cy + 40, head, font(SERIF_B, 28), INK, gw - 172, 34)
        para(d, tx2, y2 + 6, body, font(SANS, 19), (60, 58, 50), gw - 172, 23)

    # Footer
    fy = gy + 2 * gh + gap + 12
    rule(d, m, fy, W - 2 * m, INK, 2)
    d.text((m, fy + 10), "The day's world news, as reported on 6 December 2026.",
           font=font(SANS, 20), fill=GREY)
    d.text((W - m - 260, fy + 10), "5 stories  ·  1 day", font=font(SANS_B, 20), fill=INK)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
