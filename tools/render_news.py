#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page to entry.png.

Run locally (needs Pillow + DejaVu fonts, both on this machine):
    python3 tools/render_news.py
Writes entry.png (1024x1024, PNG) next to main.py. The shipped main.py
only copies that file to /output -- it needs no Pillow at grading time.

All six stories below were reported on Friday 4 December 2026 by world
news outlets (SCMP, Vietnam News, Jagran Josh, IBC Global Times and the
day's briefings). Each summary sticks to what those reports agree on.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
GREEN = (46, 110, 60)
BLUE = (30, 80, 140)
ORANGE = (214, 110, 20)
GREY = (110, 110, 104)
LIGHT = (233, 226, 208)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit in width px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, width, text, fnt, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def skyline(draw, x, y, w, h):
    """City skyline with smoke and a blast -- Kyiv lead illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(58, 68, 84))
    import random
    rnd = random.Random(4)
    bx = x + 8
    while bx < x + w - 40:
        bw = rnd.randint(34, 62)
        bh = rnd.randint(int(h * 0.35), int(h * 0.8))
        draw.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(38, 46, 58))
        for wy in range(y + h - bh + 8, y + h - 6, 16):
            for wx in range(bx + 6, bx + bw - 8, 14):
                if rnd.random() < 0.5:
                    draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(232, 190, 90))
        bx += bw + 6
    # blast star
    cx, cy = x + int(w * 0.68), y + int(h * 0.30)
    for r, col in ((46, ORANGE), (30, (232, 160, 40)), (14, (255, 220, 120))):
        pts = []
        for i in range(16):
            ang = i * 3.14159 / 8
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * __import__("math").cos(ang),
                        cy + rr * __import__("math").sin(ang)))
        draw.polygon(pts, fill=col)
    # smoke
    for sx, sy, sr in ((x + 60, y + 26, 26), (x + 92, y + 12, 32),
                       (x + 130, y + 30, 22)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 148, 140))


def ship(draw, x, y, w, h):
    """Oil tanker on waves -- Strait of Hormuz illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(186, 214, 228))
    for i in range(3):
        yy = y + h - 34 + i * 12
        draw.arc([x + 6, yy, x + w - 6, yy + 22], 0, 180, fill=BLUE, width=4)
    # hull
    draw.polygon([(x + 14, y + 96), (x + w - 14, y + 96), (x + w - 34, y + 128),
                  (x + 34, y + 128)], fill=(120, 40, 30))
    draw.rectangle([x + 30, y + 70, x + 90, y + 96], fill=(150, 150, 145))
    draw.rectangle([x + 96, y + 52, x + 116, y + 96], fill=(90, 90, 86))
    draw.rectangle([x + 130, y + 76, x + w - 40, y + 96], fill=(178, 34, 34))
    # flame on the sea lane
    fx, fy = x + w - 60, y + 34
    draw.polygon([(fx, fy + 26), (fx + 12, fy), (fx + 24, fy + 26)],
                 fill=ORANGE)


def flags(draw, x, y, w, h):
    """Two red flags on poles -- Beijing summit illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    for px, col in ((x + 30, (200, 30, 30)), (x + w - 70, (200, 30, 30))):
        draw.rectangle([px, y + 14, px + 5, y + h - 10], fill=(80, 60, 40))
        draw.polygon([(px + 5, y + 14), (px + 62, y + 30), (px + 5, y + 52)],
                     fill=col)
    draw.ellipse([x + w // 2 - 8, y + h - 46, x + w // 2 + 8, y + h - 30],
                 fill=GOLD)
    draw.text((x + w // 2 - 26, y + h - 26), "BEIJING", font=font(SANS_B, 15),
              fill=INK)


def chip(draw, x, y, w, h):
    """AI chip -- Senate hearing illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 40, 60))
    for i in range(5):
        for xx in (x + 8, x + w - 14):
            draw.rectangle([xx, y + 22 + i * 22, xx + 6, y + 34 + i * 22],
                           fill=GOLD)
        for yy in (y + 8, y + h - 14):
            draw.rectangle([x + 22 + i * 22, yy, x + 34 + i * 22, yy + 6],
                           fill=GOLD)
    draw.rectangle([x + 34, y + 34, x + w - 34, y + h - 34],
                   fill=(40, 90, 60), outline=GOLD, width=3)
    draw.text((x + w // 2 - 26, y + h // 2 - 20), "AI", font=font(SANS_B, 40),
              fill=(255, 255, 255))


def sun_waves(draw, x, y, w, h):
    """Record El Nino: sun over hot waves."""
    draw.rectangle([x, y, x + w, y + h], fill=(252, 226, 160))
    cx, cy = x + w // 2, y + 52
    for i in range(12):
        ang = i * 3.14159 / 6
        x2 = cx + 62 * __import__("math").cos(ang)
        y2 = cy + 62 * __import__("math").sin(ang)
        draw.line([cx, cy, x2, y2], fill=ORANGE, width=4)
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=ORANGE)
    for i in range(3):
        yy = y + h - 44 + i * 14
        draw.arc([x + 10, yy, x + w - 10, yy + 24], 0, 180, fill=RED, width=5)


def parliament(draw, x, y, w, h):
    """Parliament building -- India illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 214, 196))
    draw.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 14], fill=(90, 70, 50))
    for i in range(5):
        cx = x + 34 + i * 34
        draw.rectangle([cx, y + 62, cx + 14, y + h - 34], fill=(245, 240, 225),
                       outline=(90, 70, 50), width=2)
    draw.rectangle([x + 20, y + 52, x + w - 20, y + 64], fill=(90, 70, 50))
    draw.pieslice([x + w // 2 - 34, y + 6, x + w // 2 + 34, y + 62], 180, 360,
                  fill=(150, 60, 50))


def story(draw, x, y, w, tag, headline, summary, art=None, art_h=150,
          head_size=30, sum_size=21):
    draw.text((x, y), tag, font=font(SANS_B, 17), fill=RED)
    y += 26
    y = draw_text_block(draw, x, y, w, headline, font(SERIF, head_size),
                        leading=head_size + 6)
    y += 4
    if art is not None:
        art(draw, x, y, w, art_h)
        y += art_h + 8
    y = draw_text_block(draw, x, y, w, summary, font(SANS, sum_size),
                        leading=sum_size + 6)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- Masthead ----
    d.text((W // 2, 30), "THE WORLD", font=font(SERIF, 96), fill=INK,
           anchor="ma")
    d.line([40, 148, W - 40, 148], fill=INK, width=3)
    d.line([40, 154, W - 40, 154], fill=INK, width=1)
    d.text((W // 2, 164), "FRIDAY, 4 DECEMBER 2026  •  ONE DAY'S WORLD NEWS, IN ONE IMAGE",
           font=font(SANS_B, 24), fill=INK, anchor="ma")
    d.line([40, 204, W - 40, 204], fill=INK, width=3)

    # ---- Top row: lead (left) + Hormuz (right), y 224..590 ----
    story(d, 40, 224, 560,
          "LEAD  •  EUROPE",
          "Russian strikes hit Kyiv shopping centre, killing four",
          "Russian strikes hit a shopping centre in Kyiv and other targets "
          "across Ukraine.",
          art=skyline, art_h=150, head_size=40)
    story(d, 640, 224, 344,
          "MIDDLE EAST",
          "Iran vows to break US blockade as tanker hit in Hormuz",
          "Tehran vowed to break the US naval blockade on its oil exports "
          "after an LNG carrier was hit by a projectile in the strait.",
          art=ship, art_h=120, head_size=28)

    d.line([40, 600, W - 40, 600], fill=INK, width=2)

    # ---- Bottom row: four stories, y 620..968 ----
    col_w, gap = 226, 16
    xs = [40 + i * (col_w + gap) for i in range(4)]
    story(d, xs[0], 620, col_w,
          "ASIA",
          "Kim meets Xi in Beijing on first state visit to China",
          "North Korea's Kim Jong Un met China's Xi Jinping in Beijing, "
          "pledging closer ties.",
          art=flags, art_h=100, head_size=24, sum_size=19)
    story(d, xs[1], 620, col_w,
          "TECHNOLOGY",
          "Nvidia chief grilled by US Senate over AI chips",
          "Jensen Huang faced senators over AI chips reaching China despite "
          "export curbs.",
          art=chip, art_h=100, head_size=24, sum_size=19)
    story(d, xs[2], 620, col_w,
          "CLIMATE",
          "Strongest El Niño on record",
          "The WMO says the strongest El Niño on record will persist well "
          "into 2027.",
          art=sun_waves, art_h=100, head_size=24, sum_size=19)
    story(d, xs[3], 620, col_w,
          "INDIA",
          "Parliament passes women's reservation bills",
          "Both houses passed bills linked to women's reservation in "
          "legislative bodies.",
          art=parliament, art_h=100, head_size=24, sum_size=19)

    d.line([40, 978, W - 40, 978], fill=INK, width=2)
    d.text((W // 2, 986), "Compiled from world news reports of Friday 4 December 2026",
           font=font(SANS, 17), fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
