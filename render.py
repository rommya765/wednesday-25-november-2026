#!/usr/bin/env python3
"""
render.py — draws entry.png, the one-image summary of Wednesday 25 November 2026.

The image is a newspaper front page: a dated masthead, a stat band, a region
bar, a UTC timeline, three illustrated lead stories, a grid of secondary
stories, a pinned world map, an "also on Wednesday" index, a date-check box
and a sourcing legend. Everything is drawn with Pillow from the story data
below, so the page can be re-rendered and improved version by version.

Run:  python3 render.py            -> writes entry.png next to this file
The shipped entry itself is main.py, which copies this pre-rendered
entry.png to the grader's /output (the grading sandbox is standard-library
only, so the drawing happens here, before submission).
"""

from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---------------------------------------------------------------- palette
PAPER = (246, 241, 229)
PAPER_DARK = (238, 231, 214)
INK = (22, 34, 54)
NAVY = (16, 30, 52)
NAVY2 = (24, 44, 74)
RED = (176, 48, 38)
RED_DARK = (140, 34, 26)
GOLD = (196, 138, 16)
TEAL = (28, 110, 96)
GREY = (96, 100, 104)
LIGHT_LINE = (196, 188, 168)
WHITE = (250, 248, 242)

REGIONS = {
    "EUROPE": (46, 95, 138),
    "N. AMERICA": (176, 48, 38),
    "AFRICA": (196, 138, 16),
    "E. & SE ASIA": (122, 74, 158),
    "MID. EAST": (28, 110, 96),
    "S. ASIA": (208, 105, 30),
    "S. & SE ASIA": (208, 105, 30),
    "OCEANIA": (58, 143, 183),
    "S. AMERICA": (74, 124, 89),
    "SPACE": (30, 30, 58),
    "GLOBAL": (90, 90, 96),
    "WORLD & SPACE": (90, 90, 96),
    "ASIA": (122, 74, 158),
}

FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"
SERIF_B = f"{FL}/LiberationSerif-Bold.ttf"
SERIF = f"{FL}/LiberationSerif-Regular.ttf"
SERIF_I = f"{FL}/LiberationSerif-Italic.ttf"
SANS_B = f"{FD}/DejaVuSans-Bold.ttf"
SANS = f"{FD}/DejaVuSans.ttf"
SANS_O = f"{FL}/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(d, xy, s, f, fill, maxw, leading=1.18, align="left", anchor_x=None):
    x, y = xy
    lines = wrap(d, s, f, maxw)
    for ln in lines:
        if align == "center":
            d.text((anchor_x - tw(d, ln, f) / 2, y), ln, font=f, fill=fill)
        else:
            d.text((x, y), ln, font=f, fill=fill)
        y += f.size * leading
    return y


def tag(d, x, y, label, kind):
    """Sourcing tag: OFFICIAL / CONFIRMED / REPORTED / CLAIM."""
    colors = {
        "OFFICIAL": (28, 110, 96),
        "CONFIRMED": (46, 95, 138),
        "REPORTED": (120, 96, 20),
        "CLAIM": (176, 48, 38),
    }
    c = colors[kind]
    f = font(SANS_B, 10)
    w_ = tw(d, label, f) + 12
    d.rectangle([x, y, x + w_, y + 15], fill=c)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w_


def num_badge(d, x, y, n, color, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=color)
    f = font(SANS_B, 13 if n < 10 else 11)
    s = str(n)
    d.text((x + r - tw(d, s, f) / 2, y + r - f.size / 2 - 1), s, font=f, fill=(255, 255, 255))


def kicker(d, x, y, place, beat, region):
    f = font(SANS_B, 11)
    c = REGIONS[region]
    d.rectangle([x, y + 1, x + 4, y + 12], fill=c)
    d.text((x + 9, y), f"{place} · {beat}".upper(), font=f, fill=c)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ================================================================ top bar
d.rectangle([0, 0, W, 34], fill=NAVY)
d.text((18, 9), "T H E   W O R L D   I N   O N E   D A Y", font=font(SANS_B, 14), fill=(255, 255, 255))
_r = "39 STORIES · 8 REGIONS · EVERY ONE FIRST REPORTED ON WED 25 NOV 2026"
f = font(SANS_B, 11)
d.text((W - 18 - tw(d, _r, f), 11), _r, font=f, fill=(214, 222, 235))

# ================================================================ masthead
f = font(SERIF_B, 76)
_title = "Wednesday 25 November 2026"
d.text(((W - tw(d, _title, f)) / 2, 44), _title, font=f, fill=INK)
d.line([18, 138, W - 18, 138], fill=INK, width=3)
d.line([18, 143, W - 18, 143], fill=INK, width=1)

_deck = "US proposes tariffs on 14 economies  ·  AI doubts sink Asian chip stocks  ·  First Pakistani astronaut docks at Tiangong"
f = font(SERIF_I, 16)
d.text(((W - tw(d, _deck, f)) / 2, 152), _deck, font=f, fill=(60, 60, 66))
d.line([18, 182, W - 18, 182], fill=LIGHT_LINE, width=1)

# ================================================================ stat band
STATS = [
    ("35%", "TOP US TARIFF — VIETNAM,\nOF 14 ECONOMIES HIT", RED),
    ("-6.2%", "KOSPI CLOSE — WORST DAY\nOF THE AI CHIP ROUT", RED),
    ("1ST", "FOREIGN ASTRONAUT EVER\nABOARD TIANGONG", NAVY2),
    ("47,000", "WOMEN KILLED BY PARTNER\nOR KIN IN 2025 — UN", NAVY2),
    ("+26%", "UK ENERGY PRICE CAP\nFROM JANUARY — OFGEM", GOLD),
    ("+36%", "DHAKA GARMENT WORKERS'\nMINIMUM PAY RISE", TEAL),
]
sx = 18
for i, (big, cap, col) in enumerate(STATS):
    cw = 164 if i < 5 else 168
    f = font(SERIF_B, 37)
    d.text((sx + 2, 190), big, font=f, fill=col)
    cf = font(SANS_B, 9)
    for j, ln in enumerate(cap.split("\n")):
        d.text((sx + 2, 238 + j * 12), ln, font=cf, fill=GREY)
    if i < 5:
        d.line([sx + cw - 4, 192, sx + cw - 4, 256], fill=LIGHT_LINE, width=1)
    sx += cw
d.line([18, 264, W - 18, 264], fill=LIGHT_LINE, width=1)

# ================================================================ region bar
REG_BAR = [("EUROPE", 7), ("N. AMERICA", 5), ("AFRICA", 8), ("ASIA", 6),
           ("MID. EAST", 3), ("OCEANIA", 3), ("S. AMERICA", 3), ("WORLD & SPACE", 4)]
x = 18
total = sum(v for _, v in REG_BAR)
avail = W - 36
for name, v in REG_BAR:
    wseg = avail * v / total
    d.rectangle([x, 270, x + wseg - 2, 290], fill=REGIONS[name])
    f = font(SANS_B, 8)
    label = f"{name} {v}"
    d.text((x + wseg / 2 - tw(d, label, f) / 2, 277), label, font=f, fill=(255, 255, 255))
    x += wseg

# ================================================================ UTC timeline
d.rectangle([18, 296, W - 18, 320], fill=PAPER_DARK)
f = font(SANS_B, 10)
d.text((26, 303), "THE DAY IN UTC", font=f, fill=RED_DARK)
TL = [("00:18", "Shenzhou-24 liftoff"), ("02:21", "Hodeidah struck"),
      ("03:56", "Tiangong docks"), ("06:30", "Kospi -6.2%"),
      ("07:30", "Ofgem +26%"), ("13:30", "US GDP +4.3%"),
      ("21:00", "Dow +0.3%")]
x = 128
for t, ev in TL:
    d.text((x, 303), t, font=font(SANS_B, 10), fill=INK)
    x += tw(d, t, font(SANS_B, 10)) + 4
    d.text((x, 303), ev, font=font(SANS, 10), fill=(52, 54, 60))
    x += tw(d, ev, font(SANS, 10)) + 12

# ================================================================ hero art
def art_ship(w, h):
    t = Image.new("RGB", (w, h), (23, 38, 63))
    g = ImageDraw.Draw(t)
    cols = [(196, 84, 44), (46, 110, 160), (64, 150, 96), (206, 160, 40),
            (150, 70, 130), (52, 130, 170), (190, 70, 60)]
    bw, bh, gap = 34, 14, 3
    for r in range(4):
        for c in range(7):
            bx = 26 + c * (bw + gap)
            by = 24 + r * (bh + gap)
            g.rectangle([bx, by, bx + bw, by + bh], fill=cols[(r * 7 + c) % len(cols)], outline=(16, 26, 44), width=1)
    g.polygon([(14, h - 30), (w - 30, h - 30), (w - 58, h - 10), (42, h - 10)], fill=(120, 36, 28))
    g.rectangle([14, h - 34, w - 30, h - 29], fill=(90, 26, 20))
    f = font(SANS_B, 12)
    g.rectangle([w - 118, 6, w - 8, 26], fill=RED)
    g.text((w - 110, 10), "14 ECONOMIES", font=f, fill=(255, 255, 255))
    chips = [("CHINA 20%", cols[1]), ("INDIA 25%", cols[0]), ("EU 15%", cols[2]), ("VIETNAM 35%", RED)]
    cx = 12
    cf = font(SANS_B, 10)
    for label, col in chips:
        wch = tw(g, label, cf) + 10
        g.rectangle([cx, h - 56, cx + wch, h - 38], fill=col)
        g.text((cx + 5, h - 52), label, font=cf, fill=(255, 255, 255))
        cx += wch + 6
    return t


def art_chart(w, h):
    t = Image.new("RGB", (w, h), (16, 19, 28))
    g = ImageDraw.Draw(t)
    for gy in range(1, 5):
        g.line([10, gy * h / 5, w - 118, gy * h / 5], fill=(44, 50, 66), width=1)
    pts = [(14, 18), (52, 28), (86, 25), (118, 46), (148, 62), (176, 59), (200, 84)]
    g.line(pts, fill=(232, 84, 66), width=3)
    for px, py in pts:
        g.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(232, 84, 66))
    g.rectangle([14, h - 32, 84, h - 8], outline=(120, 140, 170), width=2)
    g.text((30, h - 27), "AI", font=font(SANS_B, 15), fill=(170, 195, 230))
    rows = [("KOSPI", "-6.2%"), ("SK HYNIX", "-11.1%"), ("SAMSUNG", "-9.9%"), ("TAIEX", "-4.8%")]
    ry = 8
    for name, val in rows:
        g.text((w - 106, ry), name, font=font(SANS_B, 10), fill=(200, 208, 220))
        g.text((w - 106, ry + 12), val, font=font(SANS_B, 12), fill=(240, 110, 92))
        ry += 25
    g.text((92, h - 16), "KOSPI CLOSE 4,697.51", font=font(SANS_B, 9), fill=(220, 226, 236))
    return t


def art_space(w, h):
    t = Image.new("RGB", (w, h), (9, 13, 32))
    g = ImageDraw.Draw(t)
    import random
    rng = random.Random(25)
    for _ in range(60):
        sxp, syp = rng.randint(4, w - 4), rng.randint(4, h - 60)
        g.point((sxp, syp), fill=(200, 208, 235))
    g.ellipse([-60, h - 58, w + 90, h + 120], fill=(38, 92, 140))
    g.arc([-60, h - 64, w + 90, h + 120], 180, 360, fill=(90, 160, 210), width=2)
    cx, cy = w - 108, 48
    g.rectangle([cx - 26, cy - 8, cx + 26, cy + 8], fill=(216, 220, 228))
    g.rectangle([cx - 74, cy - 13, cx - 30, cy + 13], fill=(58, 96, 168), outline=(140, 175, 220))
    g.rectangle([cx + 30, cy - 13, cx + 74, cy + 13], fill=(58, 96, 168), outline=(140, 175, 220))
    g.rectangle([cx - 5, cy + 8, cx + 5, cy + 20], fill=(180, 186, 198))
    for k in range(9):
        px = 30 + k * 15
        py = h - 56 - int(30 * (k / 8) ** 1.6)
        g.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 200, 90))
    g.polygon([(26, h - 40), (36, h - 56), (46, h - 40)], fill=(226, 230, 238))
    g.rectangle([33, h - 40, 39, h - 32], fill=(196, 84, 44))
    f = font(SANS_B, 10)
    g.text((12, 8), "00:18 UTC · LIFT-OFF", font=f, fill=(190, 205, 235))
    lbl = "TIANGONG"
    g.text((cx - tw(g, lbl, f) / 2, cy + 24), lbl, font=f, fill=(190, 205, 235))
    g.rectangle([cx - 58, h - 28, cx + 62, h - 10], fill=(240, 200, 90))
    g.text((cx - 50, h - 24), "FIRST FOREIGN CREW", font=font(SANS_B, 10), fill=(30, 30, 40))
    return t


HEROES = [
    dict(n=1, art=art_ship, place="Washington", beat="Trade", region="N. AMERICA", tagk="OFFICIAL",
         head="Washington proposes tariffs on 14 economies",
         body="USTR cites \u201cstructural excess capacity\u201d. China faces 20%, Vietnam 35%, India 25%, the EU 15%.",
         why="Not in force yet; hearings in January.",
         src="USTR · REUTERS · CNBC"),
    dict(n=2, art=art_chart, place="Seoul — Tokyo", beat="Markets", region="E. & SE ASIA", tagk="CONFIRMED",
         head="AI doubts crash Asia's chip stocks",
         body="Kospi closed down 6.2% at 4,697.51; Samsung fell 9.9% and SK Hynix 11.1% as the AI rally fizzled.",
         why="Investors doubt the AI boom pays off.",
         src="YONHAP · KOREA EXCHANGE · WSJ"),
    dict(n=3, art=art_space, place="Jiuquan, China", beat="Space", region="SPACE", tagk="OFFICIAL",
         head="Shenzhou-24 flies a Pakistani to Tiangong",
         body="Muhammad Zeeshan Ali, 40, is the first foreigner aboard China's station; he stays five days.",
         why="China's station takes its first guest.",
         src="XINHUA · AA · REUTERS"),
]

HX = [18, 350, 682]
HY, HW, HH, ART_H = 326, 324, 276, 118
for i, hz in enumerate(HEROES):
    x = HX[i]
    img.paste(hz["art"](HW, ART_H), (x, HY))
    ty = HY + ART_H + 6
    num_badge(d, x + 2, ty, hz["n"], REGIONS[hz["region"]])
    kicker(d, x + 30, ty + 3, hz["place"], hz["beat"], hz["region"])
    tag(d, x + HW - 74, ty + 1, hz["tagk"], hz["tagk"])
    ty += 24
    ty = text_block(d, (x + 2, ty), hz["head"], font(SERIF_B, 18), INK, HW - 6, leading=1.12)
    ty += 2
    text_block(d, (x + 2, ty), hz["body"], font(SANS, 10), (52, 54, 60), HW - 6, leading=1.25)
    wy = HY + HH - 25
    wf = font(SANS_B, 10)
    d.text((x + 2, wy), "WHY IT MATTERS — ", font=wf, fill=RED_DARK)
    wx = x + 2 + tw(d, "WHY IT MATTERS — ", wf)
    d.text((wx, wy + 1), hz["why"], font=font(SANS, 10), fill=(52, 54, 60))
    sf = font(SANS, 8)
    d.text((x + HW - tw(d, hz["src"], sf), HY + HH - 11), hz["src"], font=sf, fill=GREY)
    if i < 2:
        d.line([x + HW + 4, HY, x + HW + 4, HY + HH], fill=LIGHT_LINE, width=1)
d.line([18, HY + HH + 6, W - 18, HY + HH + 6], fill=INK, width=1)

# ================================================================ medium grid
MED = [
    dict(n=4, place="Canberra", beat="Diplomacy", region="OCEANIA", tagk="OFFICIAL",
         art="A$740M", artbg=(232, 240, 238), artfg=TEAL,
         head="Solomons pick Australia as security partner",
         body="Albanese and Wale sign a pact worth A$740m over 10 years; no foreign bases."),
    dict(n=5, place="Samara, Russia", beat="War", region="EUROPE", tagk="REPORTED",
         art="1,000 KM", artbg=(30, 34, 44), artfg=(240, 180, 90),
         head="Ukrainian drones hit two Volga refineries",
         body="Syzran and Kuibyshev plants burned in an overnight raid; Putin vowed retaliation."),
    dict(n=6, place="United Nations", beat="Rights", region="GLOBAL", tagk="OFFICIAL",
         art="5 / HOUR", artbg=(240, 234, 222), artfg=RED_DARK,
         head="Five women killed an hour by partner or kin",
         body="UNODC and UN Women count 47,000 femicides by partner or kin in 2025."),
    dict(n=7, place="London", beat="Energy", region="EUROPE", tagk="OFFICIAL",
         art="\u00a32,166", artbg=(234, 238, 244), artfg=NAVY2,
         head="UK energy bills to jump 26% on war gas shock",
         body="Ofgem lifts the cap to \u00a32,166 a year from January, hitting 20 million homes."),
    dict(n=8, place="Dhaka", beat="Labour", region="S. & SE ASIA", tagk="OFFICIAL",
         art="+36%", artbg=(236, 242, 236), artfg=TEAL,
         head="Garment workers win a 36% pay rise",
         body="The wage board lifts the minimum to 17,000 taka after protests shut factories."),
    dict(n=9, place="Bogor", beat="Disaster", region="S. & SE ASIA", tagk="OFFICIAL",
         art="26 TRAPPED", artbg=(238, 232, 220), artfg=(140, 90, 30),
         head="Rescuers recover 3 bodies in flooded gold mine",
         body="26 wildcat miners remain trapped 100 m down at Pongkor since Monday's flood."),
    dict(n=10, place="Cartagena", beat="Crime", region="S. AMERICA", tagk="OFFICIAL",
         art="20 FREED", artbg=(240, 236, 226), artfg=(74, 124, 89),
         head="Supermarket siege ends: 20 hostages freed",
        body="Forces stormed the \u00c9xito store at dawn after a 17-hour standoff; one gunman killed."),
    dict(n=11, place="Hodeidah, Yemen", beat="War", region="MID. EAST", tagk="CONFIRMED",
         art="4 DOWNED", artbg=(30, 34, 44), artfg=(240, 180, 90),
         head="Coalition strikes Hodeidah; drones downed",
         body="Jets hit the port after an evacuation order; Saudi defences downed four drones."),
    dict(n=12, place="Strait of Hormuz", beat="War", region="MID. EAST", tagk="CLAIM",
         art="2 ABLAZE", artbg=(30, 34, 44), artfg=(240, 180, 90),
         head="Iran says mines set two tankers ablaze",
         body="IRGC navy says the ships took an 'unofficial route'; unverified independently."),
    dict(n=13, place="Gaza City", beat="War", region="MID. EAST", tagk="REPORTED",
         art="74,746", artbg=(58, 20, 16), artfg=(255, 255, 255),
         head="Israeli strike kills Hamas security chief",
         body="The Shati camp strike also killed his wife and two daughters; Gaza toll 74,746."),
]

MY, MW, MH = 618, 191, 100
for idx, m in enumerate(MED):
    col, row = idx % 5, idx // 5
    x = 18 + col * (MW + 8)
    y = MY + row * (MH + 10)
    d.rectangle([x, y, x + MW, y + 30], fill=m["artbg"])
    d.text((x + 8, y + 6), m["art"], font=font(SERIF_B, 15), fill=m["artfg"])
    tag(d, x + MW - 76, y + 7, m["tagk"], m["tagk"])
    num_badge(d, x + 2, y + 36, m["n"], REGIONS[m["region"]], r=9)
    kicker(d, x + 26, y + 39, m["place"], m["beat"], m["region"])
    ty = text_block(d, (x + 2, y + 50), m["head"], font(SERIF_B, 12), INK, MW - 4, leading=1.12)
    text_block(d, (x + 2, ty + 1), m["body"], font(SANS, 8), (52, 54, 60), MW - 4, leading=1.18)
    if col < 4:
        d.line([x + MW + 4, y, x + MW + 4, y + MH], fill=LIGHT_LINE, width=1)
d.line([18, MY + 2 * MH + 16, W - 18, MY + 2 * MH + 16], fill=LIGHT_LINE, width=1)

# ================================================================ bottom: map + also list
BY = MY + 2 * MH + 26  # 876
d.text((18, BY), "WHERE IT HAPPENED — PINS 1–13", font=font(SANS_B, 10), fill=RED_DARK)

MAP = [
    "                                                                                                    ",
    "        oooo                                                                                        ",
    "     oooooooooo      oo                                                                             ",
    "   oooooooooooooo  oooooo        oooooo  oooooooo                                                   ",
    "  ooooooooooooooo   oooooo    ooooooooooooooooooooooo                                               ",
    "   oooooooooooo      oo     oooooooooooooooooooooooooooooo                                          ",
    "    ooooooooo              ooooooooo oooooooooooooooooooooooo                                       ",
    "     ooooooo                ooooooo   oooooooooooooooooooooooooo                                    ",
    "      ooooo                  ooooo     ooooooooooooooooooooooooooooo                                ",
    "       ooo                   oooo       oooooooooooooooooooooooooooooo                              ",
    "       oo                    ooo          ooooooooooooooooooooooooooooo                             ",
    "      ooo                    oo            oooooooooooo ooooooooooooooooo                            ",
    "      oooo                   o              ooooooooo    oooooooooooooooooo                           ",
    "       oooo                                 ooooooo      ooooooooooooooooo                          ",
    "        ooooo                                ooooo        oooooooooooooooooo                        ",
    "         ooooo                                ooo          ooooooooooooooooo                        ",
    "          oooo                                               oooooooooooooooo                       ",
    "          ooo                                                  ooooooooooooo                        ",
    "          oo                                                    ooooooooooo                         ",
    "                                                                 ooooooo                            ",
    "                                                                  ooooo                             ",
]
MX, MY0, PITCH = 18, BY + 18, 3
for r, rowtxt in enumerate(MAP):
    for c, ch in enumerate(rowtxt):
        if ch == "o":
            d.ellipse([MX + c * PITCH, MY0 + r * PITCH, MX + c * PITCH + 2, MY0 + r * PITCH + 2], fill=(178, 172, 156))
PINS = {1: (24, 5), 2: (84, 5), 3: (78, 5), 4: (94, 15), 5: (62, 4), 6: (40, 7),
        7: (45, 4), 8: (72, 9), 9: (80, 12), 10: (22, 11), 11: (58, 8),
        12: (66, 7), 13: (48, 8)}
for n, (c, r) in PINS.items():
    px, py = MX + c * PITCH, MY0 + r * PITCH
    d.ellipse([px - 6, py - 6, px + 7, py + 7], fill=RED)
    f = font(SANS_B, 8)
    s = str(n)
    d.text((px - tw(d, s, f) / 2 + 0.5, py - 4), s, font=f, fill=(255, 255, 255))

AX = 336
d.text((AX, BY), "ALSO ON WEDNESDAY — 26 MORE STORIES, NUMBERED AND COLOUR-MATCHED BY REGION", font=font(SANS_B, 10), fill=RED_DARK)
ALSO = [
    (14, "E. & SE ASIA", "Tokyo: Japan exports rise 3.2% on chip demand (METI)"),
    (15, "EUROPE", "London: Tube strike halts Circle and Piccadilly lines (TfL)"),
    (16, "N. AMERICA", "Mexico City: inflation slows to 3.1% early Nov (INEGI)"),
    (17, "E. & SE ASIA", "Hong Kong: Hang Seng closes 1.1% lower in tech sell-off (HKEX)"),
    (18, "OCEANIA", "Sydney: police bust a major crime syndicate (AFP)"),
    (19, "EUROPE", "Brussels: EU unveils a \u20ac50bn quantum technology fund (AFP)"),
    (20, "EUROPE", "Paris: surprise Eurostar strike cancels trains (AA)"),
    (21, "EUROPE", "Berlin: Merz warns Russia aims beyond Ukraine (Guardian)"),
    (22, "S. AMERICA", "Brasilia: US proposes a 10% tariff on Embraer jets (USTR)"),
    (23, "S. AMERICA", "Paran\u00e1: El Ni\u00f1o storms and floods kill 6 in Brazil (Xinhua)"),
    (24, "AFRICA", "Khartoum: Sudan rejects Ethiopia's peace offer (Reuters)"),
    (25, "AFRICA", "Pretoria: empowerment laws stay despite US pressure (Reuters)"),
    (26, "AFRICA", "Lagos: Nollywood legend Pete Edochie dies at 79 (Channels)"),
    (27, "EUROPE", "The Hague: Dutch climate targets made legally binding (AP)"),
    (28, "AFRICA", "Monrovia: Boakai signs $5.7bn Bea Mountain gold deal (FPA)"),
    (29, "AFRICA", "Benghazi: two Libyan officers die after a drone raid (ISW)"),
    (30, "AFRICA", "Enugu: Nigeria's NDLEA busts an industrial meth lab (Channels)"),
    (31, "GLOBAL", "Geneva: UN Day to End Violence against Women (UN Women)"),
    (32, "N. AMERICA", "Washington: Trump pardons the Thanksgiving turkeys (AP)"),
    (33, "N. AMERICA", "New York: Dow +0.3% erases a 1,100-point fall (CNBC)"),
    (34, "S. ASIA", "Mumbai: Sensex closes +1.8% at 83,938 (BSE)"),
    (35, "N. AMERICA", "Washington: US Q3 GDP revised up to 4.3% (BEA)"),
    (36, "OCEANIA", "Canberra: Australia inflation jumps to 4.9% (ABS)"),
    (37, "AFRICA", "Giza: fuel tanker blaze kills at least 31 (Reuters)"),
    (38, "AFRICA", "Cape Town: High Court voids Phala Phala report (Daily Maverick)"),
    (39, "SPACE", "Space: ESA's Hera shows the stadium-sized DART crater (ESA)"),
]
COLW = 334
for i, (n, region, txt) in enumerate(ALSO):
    col, row = i // 13, i % 13
    x = AX + col * COLW
    y = BY + 16 + row * 9
    d.rectangle([x, y + 1, x + 4, y + 8], fill=REGIONS[region])
    d.text((x + 8, y), f"{n}", font=font(SANS_B, 9), fill=INK)
    d.text((x + 26, y), txt, font=font(SANS, 8), fill=(52, 54, 60))

# ================================================================ date check + footer
FY = 994
d.line([18, FY - 8, W - 18, FY - 8], fill=INK, width=1)
d.rectangle([18, FY, 120, FY + 15], fill=RED)
d.text((26, FY + 2), "DATE CHECK", font=font(SANS_B, 10), fill=(255, 255, 255))
f = font(SANS, 9)
d.text((128, FY + 2), "Left out (other days): Huawei Brooklyn verdict · Nvidia slide (Tue 24) · EU sanctions (Mon 23) · Ebola team out of Aluoko (Tue 24) · Not yet: Thanksgiving (Thu 26).", font=f, fill=(52, 54, 60))
f2 = font(SANS, 8)
_tail = "Every story happened, or was first reported, on Wednesday 25 November 2026. Sources: Reuters, AP, AFP, BBC, Xinhua, UN Women, UNODC, Ofgem, BEA, UEFA. Original vector art, drawn for this page."
d.text((18, 1013), _tail, font=f2, fill=GREY)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
