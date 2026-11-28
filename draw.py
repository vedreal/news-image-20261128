#!/usr/bin/env python3
"""Draw the news image for Saturday 28 November 2026.

Renders a newspaper front page (1024x1024) with PIL: the masthead and date,
the lead story (Taiwan's elections and nuclear referendum), six more stories
from across the world, an 'also today' line, and a markets strip. Every word
is drawn by code with DejaVu fonts, so the text is spelled exactly as written
here. All facts were checked against AP, Reuters, CNA and Taiwan CEC reports
of 28 November 2026. Deterministic: same input, same bytes.
"""
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (30, 42, 68)
RED = (176, 58, 46)
GOLD = (201, 162, 39)
GREY = (90, 88, 80)
WHITE = (255, 255, 255)
LIGHT = (238, 232, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width in pixels, word by word."""
    words, lines, cur = text.split(), [], ""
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


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=NAVY, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---- small icons, drawn with plain shapes -------------------------------

def icon_ballot(draw, x, y, s):
    draw.rectangle([x, y + s * 0.35, x + s, y + s], fill=NAVY)
    draw.rectangle([x + s * 0.15, y + s * 0.30, x + s * 0.85, y + s * 0.45],
                   fill=CREAM)
    draw.rectangle([x + s * 0.38, y, x + s * 0.62, y + s * 0.42], fill=WHITE,
                   outline=NAVY, width=2)
    draw.line([(x + s * 0.44, y + s * 0.14), (x + s * 0.50, y + s * 0.22),
               (x + s * 0.58, y + s * 0.06)], fill=RED, width=3)


def icon_burst(draw, x, y, s):
    cx, cy = x + s / 2, y + s / 2
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        r = s * 0.5 if i % 2 == 0 else s * 0.22
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=RED)
    draw.ellipse([cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14],
                 fill=GOLD)


def icon_drone(draw, x, y, s):
    draw.ellipse([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                 fill=NAVY)
    for dx, dy in [(0, 0), (s * 0.72, 0), (0, s * 0.72), (s * 0.72, s * 0.72)]:
        draw.ellipse([x + dx, y + dy, x + dx + s * 0.28, y + dy + s * 0.28],
                     outline=NAVY, width=3)
        draw.line([(x + dx + s * 0.14, y + dy + s * 0.14),
                   (x + s * 0.5, y + s * 0.5)], fill=NAVY, width=2)


def icon_flame(draw, x, y, s):
    pts = [(x + s * 0.5, y),
           (x + s * 0.78, y + s * 0.35),
           (x + s * 0.95, y + s * 0.62),
           (x + s * 0.72, y + s * 0.95),
           (x + s * 0.28, y + s * 0.95),
           (x + s * 0.05, y + s * 0.62),
           (x + s * 0.22, y + s * 0.35)]
    draw.polygon(pts, fill=RED)
    draw.ellipse([x + s * 0.38, y + s * 0.55, x + s * 0.62, y + s * 0.80],
                 fill=GOLD)


def icon_columns(draw, x, y, s):
    draw.polygon([(x, y + s * 0.28), (x + s * 0.5, y),
                  (x + s, y + s * 0.28)], fill=NAVY)
    for i in range(3):
        cx = x + s * (0.18 + 0.32 * i)
        draw.rectangle([cx - s * 0.06, y + s * 0.34, cx + s * 0.06,
                        y + s * 0.88], fill=NAVY)
    draw.rectangle([x, y + s * 0.88, x + s, y + s], fill=NAVY)


def icon_coin(draw, x, y, s):
    draw.ellipse([x, y, x + s, y + s], fill=GOLD, outline=NAVY, width=3)
    draw.text((x + s * 0.5, y + s * 0.5), "\u20ac",
              font=font(SANSB, int(s * 0.62)), fill=NAVY, anchor="mm")


def icon_gavel(draw, x, y, s):
    draw.line([(x + s * 0.10, y + s * 0.90), (x + s * 0.70, y + s * 0.30)],
              fill=NAVY, width=int(s * 0.11))
    draw.polygon([(x + s * 0.52, y + s * 0.02), (x + s * 0.98, y + s * 0.24),
                  (x + s * 0.82, y + s * 0.50), (x + s * 0.36, y + s * 0.28)],
                 fill=RED)
    draw.line([(x + s * 0.08, y + s * 0.97), (x + s * 0.92, y + s * 0.97)],
              fill=NAVY, width=int(s * 0.07))


# ---- page ----------------------------------------------------------------

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    mx = 30  # margin

    # Masthead
    title_f = font(SERIF, 56)
    d.text((W // 2, 34), "THE WORLD IN ONE PAGE", font=title_f, fill=NAVY,
           anchor="ma")
    rule(d, mx, W - mx, 104, NAVY, 3)
    date_f = font(SANSB, 32)
    d.text((W // 2, 116), "SATURDAY, 28 NOVEMBER 2026", font=date_f, fill=RED,
           anchor="ma")
    rule(d, mx, W - mx, 162, NAVY, 2)

    # Lead story: Taiwan
    ly = 174
    kick_f = font(SANSB, 19)
    d.text((mx, ly), "TAIWAN  ·  LEAD STORY", font=kick_f, fill=RED)
    head_f = font(SANSB, 37)
    lead_head = wrap(d, "Taiwan votes to bring back nuclear power",
                     head_f, 640)
    y = draw_lines(d, lead_head, mx, ly + 28, head_f, NAVY, 42)
    body_f = font(SANS, 20)
    lead_body = wrap(
        d,
        "Voters backed scrapping the \u201cnuclear-free homeland\u201d policy, "
        "7.43m to 4.56m (62% yes). The KMT won 11 of 22 mayoralties and the "
        "DPP 10, as China sent 33 warplanes and 8 warships around the "
        "island.",
        body_f, 640)
    draw_lines(d, lead_body, mx, y + 6, body_f, NAVY, 26)
    icon_ballot(d, 730, 200, 150)
    d.text((805, 356), "BALLOT BOX, TAIPEI", font=font(SANSB, 15), fill=GREY,
           anchor="ma")
    rule(d, mx, W - mx, 400, NAVY, 2)

    # Grid: six stories, two columns x three rows
    stories = [
        ("AFGHANISTAN", "Blast beside Afghan school kills 7 pupils",
         "An explosives depot blew up next to a middle school in Asadabad, "
         "Kunar, injuring nearly 100. Officials blame negligence.",
         icon_burst),
        ("UKRAINE", "Russia claims record drone shoot-down",
         "Moscow says it downed 1,246 Ukrainian drones overnight. Kyiv says "
         "141 of 162 Russian drones were stopped and offers a Black Sea "
         "ceasefire.", icon_drone),
        ("MIDDLE EAST", "Missile at Riyadh stopped; Gaza strike admitted",
         "Saudi defences downed a Houthi cruise missile aimed at Riyadh, "
         "the third attack in 72 hours. Israel said its strike killed two "
         "MSF staff in Gaza.", icon_flame),
        ("AUSTRALIA", "Victoria ends 12 years of Labor rule",
         "The Liberals won a landslide in the state election. Premier Ben "
         "Carroll conceded; Jess Wilson will be the state\u2019s first "
         "popularly elected female premier.", icon_columns),
        ("GERMANY", "Berlin passes record \u20ac556bn budget",
         "The Bundestag approved the 2027 budget, 317 to 260, with \u20ac210bn "
         "of new borrowing and \u20ac12bn of aid for Ukraine.", icon_coin),
        ("KENYA", "Cult leader guilty of 123 deaths",
         "Paul Mackenzie was convicted of the manslaughter of 123 followers "
         "he told to fast to death in the Shakahola forest.", icon_gavel),
    ]
    col_w = 470
    row_h = 148
    gx0, gy0 = mx, 412
    for i, (kick, head, body, icon) in enumerate(stories):
        cx = gx0 + (i % 2) * (col_w + 24)
        cy = gy0 + (i // 2) * row_h
        icon(d, cx, cy + 4, 56)
        tx = cx + 72
        d.text((tx, cy), kick, font=font(SANSB, 16), fill=RED)
        hl = wrap(d, head, font(SANSB, 22), col_w - 72)
        y = draw_lines(d, hl, tx, cy + 22, font(SANSB, 22), NAVY, 26)
        bl = wrap(d, body, font(SANS, 16), col_w - 72)
        draw_lines(d, bl, tx, y + 2, font(SANS, 16), NAVY, 20)
        if i % 2 == 0:
            d.line([(cx + col_w + 12, cy + 4), (cx + col_w + 12, cy + row_h - 12)],
                   fill=LIGHT, width=2)

    # Also today
    ay = gy0 + 3 * row_h + 8
    rule(d, mx, W - mx, ay, NAVY, 2)
    also_f = font(SANSB, 17)
    also = wrap(d, "ALSO TODAY:  Spain votes in a snap election on Sunday  ·  "
                "Uganda begins Africa\u2019s first trial of an mRNA Ebola "
                "vaccine  ·  Peru army helicopter crash kills 8",
                also_f, W - 2 * mx)
    draw_lines(d, also, mx, ay + 12, also_f, NAVY, 22)

    # Markets strip
    my = 924
    d.rectangle([0, my, W, my + 56], fill=NAVY)
    mkt = ("MARKETS (FRI CLOSE):  S&P 500 7,297 +1.6%   ·   Nasdaq 24,130 "
           "+2.3%   ·   Nikkei 58,711 +2.1%   ·   Brent $95.44   ·   "
           "Bitcoin ~$61,000")
    msize = 19
    while d.textlength(mkt, font=font(SANSB, msize)) > W - 40 and msize > 12:
        msize -= 1
    d.text((W // 2, my + 28), mkt, font=font(SANSB, msize), fill=WHITE,
           anchor="mm")

    # Footer
    foot = ("All stories happened or were first reported on Saturday "
            "28 November 2026  ·  Sources: AP, Reuters, CNA, Taiwan CEC")
    fsize = 15
    while d.textlength(foot, font=font(SANS, fsize)) > W - 40 and fsize > 10:
        fsize -= 1
    d.text((W // 2, 996), foot, font=font(SANS, fsize), fill=GREY,
           anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
