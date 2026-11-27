#!/usr/bin/env python3
"""Generate entry.png (1024x1024, <=1 MiB) for make.fun news-image-20261126 v2.

A newspaper front page summing up Thursday 26 November 2026: 35 real stories
across 9 regions, all first reported on 26 Nov 2026 (UTC times shown).
Sources: Daily Summary Of world digest for 26 Nov 2026 (30 stories, 59 sources),
cross-checked against wire headlines. Every number on the page traces to a
story in STORIES below; the dossier (assets/dossier.json) cites each one.

Deterministic: fixed data, fixed fonts, fixed draw order, no timestamps.
Run twice -> byte-identical PNG.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT_PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "entry.png")
OUT_DOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "dossier.json")

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (176, 32, 32)
BLUE = (28, 54, 92)
GOLD = (176, 132, 24)
GREY = (105, 105, 100)
LIGHT = (238, 232, 216)
SKY = (168, 200, 224)
SEA = (140, 178, 205)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, width, text, font, fill=INK, leading=None, max_lines=None):
    """Draw wrapped paragraph; return y just below last line."""
    if leading is None:
        leading = int(font.size * 1.22)
    lines = wrap(d, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def centre(d, cx, y, text, font, fill=INK):
    d.text((cx, y), text, font=font, fill=fill, anchor="ma")


def tag(d, x, y, text, fill=RED):
    """Small caps label chip."""
    f = F(SANS_B, 11)
    w = int(d.textlength(text, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=fill)
    d.text((x + 6, y + 2), text, font=f, fill=WHITE)
    return w


# ---------------------------------------------------------------- stories
# fields: id, region, utc, headline, standfirst, source, label
STORIES = [
    # --- heroes (3)
    dict(id=1, region="Gulf", utc="19:21", headline="JAZAN REFINERY STRUCK",
         standfirst="Hostile projectile hits Saudi refinery; 1 worker killed, several hurt. Operations halted; coalition blames Houthis.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=2, region="Africa", utc="00:54", headline="CAIRO TANKER FIRE KILLS 31",
         standfirst="Fuel tanker overturns and burns on the Giza Ring Road; 31 dead, 21 hurt, 25+ vehicles destroyed. Driver detained.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=3, region="North America", utc="00:52", headline="MACY'S 100th PARADE MOVED TO SATURDAY",
         standfirst="First postponement ever: East Coast storm brings gusts of 97 km/h and 2.5-5 cm of rain. NBC airs the 2025 parade instead.",
         source="Daily Summary Of", label="OFFICIAL"),
    # --- headline strip (2)
    dict(id=4, region="Western Europe", utc="04:09", headline="ECB: DE COS CHOSEN AS NEXT PRESIDENT",
         standfirst="Eurozone leaders pick Spain's ex-central bank chief Pablo Hernandez de Cos; two more board posts filled.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=5, region="Western Europe", utc="00:23", headline="SPAIN HEADS TO SNAP VOTE ON SUNDAY",
         standfirst="Sanchez calls elections for 29 Nov, 8 months early, after housing-law defeat. Polls put the People's Party narrowly ahead.",
         source="Daily Summary Of", label="OFFICIAL"),
    # --- scene cards (6)
    dict(id=6, region="Gulf", utc="11:55", headline="TWO TANKERS HIT SEA MINES",
         standfirst="Two tankers explode and burn near Oman's Khasab in the Strait of Hormuz.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=7, region="Eastern Europe", utc="17:35", headline="NATO SENDS AWACS OVER POLAND",
         standfirst="Radar jet sent up after 3 Russian missiles crashed in Poland on 20 Nov.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=8, region="Levant", utc="15:45", headline="GAZA CEASEFIRE TALKS IN CAIRO",
         standfirst="Qatar's emir and Egypt's el-Sisi meet to hold the Gaza truce and push aid.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=9, region="Eastern Europe", utc="14:02", headline="STRIKES KILL 3 IN KHARKIV",
         standfirst="Missiles and 113 drones hit Kharkiv; Ukraine downs 87. Homes, a school hit.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=10, region="Western Europe", utc="13:46", headline="DEPARDIEU TO STAND TRIAL",
         standfirst="Paris court orders trial over alleged 2018 rape. Depardieu denies it.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=11, region="Southeast Asia", utc="10:25", headline="MYANMAR DEFIES GENOCIDE RULING",
         standfirst="Myanmar's leader refuses parts of the ICJ genocide ruling on the Rohingya.",
         source="Daily Summary Of", label="OFFICIAL"),
    # --- UTC timeline (10)
    dict(id=12, region="Gulf", utc="00:00", headline="BLAST HITS SANAA",
         standfirst="Blast in Sanaa as coalition intercepts missiles over Riyadh and drones in the east.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=13, region="Africa", utc="00:22", headline="ZAMBIA BANS TERM-LIMITS PROTEST",
         standfirst="March against removing presidential term limits banned over clash fears.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=14, region="Levant", utc="00:41", headline="ISIL ATTACK KILLS 2 IN HASAKAH",
         standfirst="Suicide attack on a checkpoint in NE Syria; 2 security staff dead, 5 hurt.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=15, region="North America", utc="01:00", headline="PUERTO RICO CANCELS LUMA DEAL 5-4",
         standfirst="Supreme Court voids the power contract; 1 year to find a successor.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=16, region="Eastern Europe", utc="01:39", headline="UKRAINE DAMAGES 5 JETS IN RUSSIA",
         standfirst="Strike on Savasleyka airbase hits 3 MiG-31s and 2 Su-34s, Kyiv says.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=17, region="East Asia", utc="02:03", headline="KIM: WIDEN TACTICAL NUKES",
         standfirst="Kim Jong Un orders nuclear weapons deployed across more domains.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=18, region="Gulf", utc="02:04", headline="UK SANCTIONS HOUTHIS",
         standfirst="Assets frozen, travel bans on the group and 4 leaders after Saudi port attacks.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=19, region="South America", utc="03:54", headline="BRAZIL, CHINA DENOUNCE TARIFFS",
         standfirst="US plans tariffs on 14 partners; China faces a 20% cap, stackable to 45%.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=20, region="Western Europe", utc="05:44", headline="EU LEADERS CLASH OVER BUDGET",
         standfirst="Brussels split on a Ukraine loan and the 2028-34 budget; Costa cuts 10% from the plan.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=21, region="Levant", utc="06:28", headline="IRAQ JAILS 8 FRENCH FOR LIFE",
         standfirst="Court sentences 8 French nationals to life for joining Islamic State.",
         source="Daily Summary Of", label="OFFICIAL"),
    # --- more in brief (14)
    dict(id=22, region="Southeast Asia", utc="07:31", headline="INDONESIA MINE FLOOD: 13 DEAD",
         standfirst="Rain floods an illegal gold mine in Bogor; 13 dead, 13 missing.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=23, region="Southeast Asia", utc="08:27", headline="BANGKOK DEPOT BLAST HURTS 7",
         standfirst="Explosion at the Bangchak oil depot; 4 critically hurt. 120,000 barrels a day.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=24, region="Eastern Europe", utc="10:02", headline="DRONE KILLS 5 IN ZAPORIZHIA",
         standfirst="Ukrainian drone hits a car park in occupied Zaporizhia; 5 dead, 3 hurt.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=25, region="Africa", utc="10:20", headline="KENYA BLOCKS EBOLA FACILITY",
         standfirst="Court: US-backed 50-bed quarantine site built without public input. Works halted.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=26, region="Western Europe", utc="11:27", headline="TANKER SINKS OFF IBIZA, 1 DEAD",
         standfirst="Malta-flagged Med Emre goes down with 7,000 tonnes of diesel; 1 of 17 crew dead.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=27, region="Levant", utc="12:28", headline="ISRAEL THREATENS TO MOVE 1M IN GAZA",
         standfirst="Katz: 1 million Palestinians to be displaced unless Hamas disarms.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=28, region="Gulf", utc="13:19", headline="KUWAIT: 2 ITALIANS KILLED",
         standfirst="Two Italian technicians die from shrapnel as Iranian drones are intercepted.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=29, region="Levant", utc="16:13", headline="KURDISH PROTESTS ERUPT IN IRAQ",
         standfirst="Baghdad takes over Kurdish-run oil and borders; Irbil streets fill.",
         source="Daily Summary Of", label="REPORTED"),
    dict(id=30, region="Africa", utc="18:07", headline="GUINEA-BISSAU VOTE DELAYED TO 2028",
         standfirst="Military rulers push elections from 6 Dec to 26 Nov 2028, 2 years on.",
         source="Daily Summary Of", label="OFFICIAL"),
    dict(id=31, region="Western Europe", utc="26 Nov", headline="FIFA CONFIRMS CYBERATTACK",
         standfirst="Hackers accessed personal and business information, FIFA says.",
         source="Wire reports", label="OFFICIAL"),
    dict(id=32, region="North America", utc="26 Nov", headline="SPACEX CLEARED FOR 1M SATELLITES",
         standfirst="US authorises 1 million satellites for AI data centres in space.",
         source="Wire reports", label="OFFICIAL"),
    dict(id=33, region="East Asia", utc="26 Nov", headline="NZ COALITION 1 SEAT SHORT",
         standfirst="Ruling coalition falls one seat short of a majority in knife-edge vote.",
         source="Wire reports", label="OFFICIAL"),
    dict(id=34, region="East Asia", utc="26 Nov", headline="HUAWEI CONVICTED IN US TRIAL",
         standfirst="Huawei found guilty in a wide US criminal case over its Iran operations.",
         source="Wire reports", label="OFFICIAL"),
    dict(id=35, region="East Asia", utc="26 Nov", headline="BANK OF KOREA RAISES KEY RATE",
         standfirst="Seoul lifts rates to fight rising prices.",
         source="Wire reports", label="OFFICIAL"),
]

REGIONS = ["Gulf", "Levant", "Western Europe", "Eastern Europe", "East Asia",
           "Southeast Asia", "Africa", "North America", "South America"]

PINS = [("JAZAN", 42.5, 16.9), ("CAIRO", 31.2, 30.0), ("NEW YORK", -74.0, 40.7),
        ("HORMUZ", 56.5, 26.5), ("WARSAW", 21.0, 52.2), ("GAZA", 34.5, 31.5),
        ("KHARKIV", 36.2, 50.0), ("PARIS", 2.35, 48.85), ("YANGON", 96.2, 16.8),
        ("JAKARTA", 106.8, -6.2), ("SAN JUAN", -66.1, 18.5), ("RIYADH", 46.7, 24.6)]


# ---------------------------------------------------------------- scenes
def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 40))
    d.rectangle([x, y, x + w, y + int(h * 0.45)], fill=(214, 138, 60))
    d.ellipse([x + w - 52, y + 8, x + w - 12, y + 48], fill=(255, 226, 150))
    for i, tx in enumerate([0.08, 0.30, 0.52]):
        bx = x + int(w * tx)
        d.rectangle([bx, y + h - 78, bx + 26, y + h - 18], fill=(30, 26, 24))
        d.rectangle([bx + 8, y + h - 108, bx + 18, y + h - 78], fill=(30, 26, 24))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(24, 20, 18))
    fx = x + int(w * 0.72)
    d.polygon([(fx, y + h - 18), (fx + 14, y + h - 62), (fx + 30, y + h - 18)], fill=(255, 120, 20))
    d.polygon([(fx + 7, y + h - 18), (fx + 15, y + h - 44), (fx + 24, y + h - 18)], fill=(255, 210, 60))
    for cx, cy, r in [(fx + 4, y + h - 78, 12), (fx + 18, y + h - 92, 15), (fx + 34, y + h - 76, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 84, 80))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 76, 84))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(40, 40, 44))
    d.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.62) + 5], fill=(240, 200, 60))
    tx, ty = x + int(w * 0.30), y + int(h * 0.30)
    d.rounded_rectangle([tx, ty, tx + 120, ty + 34], radius=14, fill=(200, 205, 210))
    d.rectangle([tx + 120, ty + 6, tx + 150, ty + 34], fill=(176, 32, 32))
    d.polygon([(tx + 22, ty), (tx + 34, ty - 34), (tx + 52, ty), ], fill=(255, 120, 20))
    d.polygon([(tx + 60, ty), (tx + 74, ty - 46), (tx + 92, ty)], fill=(255, 170, 30))
    d.polygon([(tx + 100, ty), (tx + 110, ty - 28), (tx + 122, ty)], fill=(255, 120, 20))
    for cx, cy, r in [(tx + 40, ty - 52, 11), (tx + 78, ty - 62, 14), (tx + 112, ty - 44, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 30, 32))
    ex, ey = x + int(w * 0.08), y + h - 34
    d.rectangle([ex, ey, ex + 64, ey + 20], fill=(200, 30, 30))
    d.rectangle([ex + 46, ey - 10, ex + 64, ey], fill=(200, 30, 30))
    d.ellipse([ex + 10, ey + 20, ex + 22, ey + 32], fill=(20, 20, 20))
    d.ellipse([ex + 42, ey + 20, ex + 54, ey + 32], fill=(20, 20, 20))
    d.arc([x + int(w * 0.45), y + h - 70, x + w - 6, y + h + 10], start=200, end=330, fill=(190, 220, 240), width=3)


def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 186, 224))
    for i, bx in enumerate([0, 0.22, 0.48, 0.74]):
        bw = int(w * 0.20)
        bh = int(h * (0.42 + 0.1 * (i % 2)))
        d.rectangle([x + int(w * bx), y + h - bh, x + int(w * bx) + bw, y + h], fill=(96, 110, 138))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([x + int(w * bx) + 6 + wx * 16, y + h - bh + 8 + wy * 16, x + int(w * bx) + 14 + wx * 16, y + h - bh + 16 + wy * 16], fill=(255, 230, 130))
    cx, cy, rx, ry = x + int(w * 0.5), y + int(h * 0.34), 62, 46
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(238, 90, 120))
    d.ellipse([cx - rx - 16, cy - 6, cx - rx + 14, cy + 26], fill=(238, 90, 120))
    d.ellipse([cx + rx - 14, cy - 6, cx + rx + 16, cy + 26], fill=(238, 90, 120))
    d.ellipse([cx - 26, cy - 16, cx - 10, cy + 0], fill=WHITE)
    d.ellipse([cx + 10, cy - 16, cx + 26, cy + 0], fill=WHITE)
    d.ellipse([cx - 21, cy - 11, cx - 15, cy - 5], fill=INK)
    d.ellipse([cx + 15, cy - 11, cx + 21, cy - 5], fill=INK)
    d.arc([cx - 18, cy + 2, cx + 18, cy + 26], start=10, end=170, fill=INK, width=3)
    for lx in (cx - 44, cx + 30):
        d.line([lx, cy + ry - 6, lx - 8, y + h - 26], fill=(60, 60, 60), width=2)
    for i in range(9):
        px = x + 12 + i * int((w - 24) / 9)
        d.ellipse([px, y + h - 16, px + 7, y + h - 9], fill=(30, 30, 40))
    d.ellipse([x + 6, y + 4, x + 66, y + 30], fill=(230, 230, 235))
    d.ellipse([x + 40, y + 12, x + 96, y + 34], fill=(230, 230, 235))
    for i in range(5):
        d.line([x + 14 + i * 16, y + 34, x + 10 + i * 16, y + 48], fill=(120, 140, 160), width=2)


def scene_mines(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(158, 196, 222))
    d.rectangle([x, y + int(h * 0.58), x + w, y + h], fill=(44, 92, 130))
    for wy in range(3):
        yy = y + int(h * 0.62) + wy * 12
        d.line([x + 6, yy, x + w - 6, yy], fill=(120, 170, 205), width=2)
    for sx, sw in [(0.06, 0.34), (0.52, 0.40)]:
        hx, hy = x + int(w * sx), y + int(h * 0.34)
        d.polygon([(hx, hy + 22), (hx + int(w * sw), hy + 22), (hx + int(w * sw) - 10, hy + 38), (hx + 10, hy + 38)], fill=(40, 40, 46))
        for i in range(3):
            d.rectangle([hx + 14 + i * 26, hy, hx + 34 + i * 26, hy + 22], fill=(176, 90, 30 + i * 20))
        d.rectangle([hx + 20, hy - 22, hx + 26, hy], fill=(40, 40, 46))
    mx, my = x + int(w * 0.78), y + int(h * 0.22)
    for ang in range(0, 360, 45):
        import math as _m
        ex = mx + int(20 * _m.cos(_m.radians(ang)))
        ey = my + int(20 * _m.sin(_m.radians(ang)))
        d.line([mx, my, ex, ey], fill=INK, width=3)
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=INK)
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=INK)
    d.polygon([(mx - 26, my + 26), (mx - 12, my - 2), (mx + 2, my + 26)], fill=(255, 150, 30))
    d.polygon([(mx + 6, my + 26), (mx + 18, my + 2), (mx + 30, my + 26)], fill=(255, 210, 60))


def scene_awacs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 188, 222))
    for cx, cy, r in [(0.16, 0.24, 26), (0.78, 0.16, 30), (0.62, 0.62, 22)]:
        px, py = x + int(w * cx), y + int(h * cy)
        d.ellipse([px - r, py - 10, px + r, py + 10], fill=WHITE)
    px, py = x + int(w * 0.14), y + int(h * 0.52)
    d.ellipse([px, py - 12, px + 150, py + 12], fill=(230, 232, 236))
    d.polygon([(px + 150, py - 8), (px + 178, py), (px + 150, py + 8)], fill=(200, 204, 210))
    d.polygon([(px + 18, py - 12), (px + 34, py - 34), (px + 48, py - 12)], fill=(200, 204, 210))
    d.ellipse([px + 62, py - 34, px + 96, py - 14], fill=(200, 204, 210))
    d.line([px + 79, py - 14, px + 79, py - 12], fill=(120, 124, 130), width=3)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(90, 120, 70))
    d.line([x + 10, y + h - 16, x + w - 10, y + h - 16], fill=(60, 80, 50), width=2)


def scene_talks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    d.polygon([(x + int(w * 0.18), y + h), (x + int(w * 0.5), y + int(h * 0.30)), (x + int(w * 0.82), y + h)], fill=(190, 170, 130))
    d.ellipse([x + int(w * 0.42), y + int(h * 0.16), x + int(w * 0.58), y + int(h * 0.34)], fill=(176, 132, 60))
    for fx, col in [(0.16, (128, 32, 64)), (0.78, (200, 30, 30))]:
        px = x + int(w * fx)
        d.line([px, y + 14, px, y + int(h * 0.62)], fill=INK, width=3)
        d.polygon([(px, y + 14), (px + 34, y + 24), (px, y + 36)], fill=col)
    d.rectangle([x + int(w * 0.30), y + int(h * 0.66), x + int(w * 0.70), y + int(h * 0.74)], fill=(120, 80, 40))
    d.rectangle([x + int(w * 0.34), y + int(h * 0.74), x + int(w * 0.38), y + h - 8], fill=(90, 60, 30))
    d.rectangle([x + int(w * 0.62), y + int(h * 0.74), x + int(w * 0.66), y + h - 8], fill=(90, 60, 30))
    d.rectangle([x + int(w * 0.44), y + int(h * 0.60), x + int(w * 0.56), y + int(h * 0.66)], fill=WHITE)


def scene_kharkiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 44, 52))
    for i, (bx, bw, bh) in enumerate([(0.04, 0.22, 0.55), (0.30, 0.26, 0.72), (0.60, 0.20, 0.48), (0.82, 0.16, 0.62)]):
        px = x + int(w * bx)
        d.rectangle([px, y + h - int(h * bh), px + int(w * bw), y + h - 12], fill=(24, 24, 30))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([px + 6 + wx * 16, y + h - int(h * bh) + 10 + wy * 18, px + 12 + wx * 16, y + h - int(h * bh) + 16 + wy * 18], fill=(255, 210, 90))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(20, 20, 24))
    fx = x + int(w * 0.62)
    d.polygon([(fx, y + h - 12), (fx + 12, y + h - 66), (fx + 26, y + h - 12)], fill=(255, 120, 20))
    d.polygon([(fx + 8, y + h - 12), (fx + 15, y + h - 44), (fx + 22, y + h - 12)], fill=(255, 210, 60))
    dx, dy = x + int(w * 0.72), y + int(h * 0.22)
    d.rectangle([dx - 16, dy - 5, dx + 16, dy + 5], fill=(200, 200, 205))
    for sx, sy in [(-22, -12), (22, -12), (-22, 12), (22, 12)]:
        d.ellipse([dx + sx - 7, dy + sy - 3, dx + sx + 7, dy + sy + 3], fill=(160, 160, 166))
        d.line([dx + sx - 4, dy + sy, dx, dy], fill=(120, 120, 126), width=2)
    d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)


def scene_trial(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 212, 190))
    d.polygon([(x + 12, y + 34), (x + int(w / 2), y + 6), (x + w - 12, y + 34)], fill=(120, 100, 70))
    d.rectangle([x + 12, y + 34, x + w - 12, y + 42], fill=(100, 84, 58))
    for i in range(4):
        cx = x + int(w * (0.16 + i * 0.23))
        d.rectangle([cx - 7, y + 42, cx + 7, y + h - 26], fill=(245, 240, 225))
        d.rectangle([cx - 10, y + 42, cx + 10, y + 48], fill=(220, 212, 190))
        d.rectangle([cx - 10, y + h - 32, cx + 10, y + h - 26], fill=(220, 212, 190))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(100, 84, 58))
    gx, gy = x + int(w * 0.72), y + int(h * 0.62)
    d.line([gx - 16, gy - 22, gx + 6, gy + 2], fill=(120, 80, 40), width=5)
    d.rectangle([gx - 2, gy - 6, gx + 26, gy + 6], fill=(90, 60, 30))
    d.rectangle([gx - 8, gy + 10, gx + 32, gy + 16], fill=(140, 110, 70))


def scene_myanmar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 164, 96))
    d.polygon([(x + int(w * 0.5), y + 10), (x + int(w * 0.72), y + int(h * 0.55)), (x + int(w * 0.28), y + int(h * 0.55))], fill=(140, 100, 50))
    d.rectangle([x + int(w * 0.30), y + int(h * 0.55), x + int(w * 0.70), y + h - 10], fill=(120, 84, 42))
    d.rectangle([x + int(w * 0.44), y + int(h * 0.66), x + int(w * 0.56), y + h - 10], fill=(60, 40, 20))
    sx, sy = x + int(w * 0.78), y + int(h * 0.62)
    d.line([sx, sy - 26, sx, sy + 12], fill=(40, 32, 24), width=3)
    d.line([sx - 18, sy - 22, sx + 18, sy - 22], fill=(40, 32, 24), width=3)
    d.polygon([(sx - 18, sy - 22), (sx - 26, sy - 6), (sx - 10, sy - 6)], fill=(230, 210, 160))
    d.polygon([(sx + 18, sy - 22), (sx + 10, sy - 6), (sx + 26, sy - 6)], fill=(230, 210, 160))
    d.rectangle([sx - 12, sy + 12, sx + 12, sy + 18], fill=(40, 32, 24))
    d.ellipse([x + int(w * 0.12), y + 10, x + int(w * 0.12) + 34, y + 44], fill=(255, 226, 150))


SCENES = {1: scene_refinery, 2: scene_tanker, 3: scene_parade, 6: scene_mines,
          7: scene_awacs, 8: scene_talks, 9: scene_kharkiv, 10: scene_trial, 11: scene_myanmar}

# ---------------------------------------------------------------- map
NA = [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-80, 73), (-75, 62), (-65, 60),
      (-55, 52), (-60, 45), (-70, 42), (-75, 35), (-80, 32), (-85, 30), (-90, 21),
      (-95, 19), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-145, 60), (-165, 60)]
SA = [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-65, -35), (-70, -50),
      (-65, -55), (-55, -35), (-40, -20), (-35, -8), (-45, 0), (-55, 5), (-65, 10)]
EU = [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
      (21, 55), (24, 58), (28, 60), (30, 62), (30, 70), (20, 70), (15, 68), (10, 64),
      (5, 60), (-5, 58), (-10, 55), (-10, 50)]
AF = [(-17, 15), (-15, 27), (-10, 31), (-5, 35), (10, 37), (20, 32), (30, 31), (35, 28),
      (40, 20), (43, 12), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (32, -28),
      (25, -33), (18, -35), (15, -27), (12, -18), (13, -10), (9, 4), (0, 6), (-8, 5), (-13, 8)]
AS = [(30, 70), (45, 72), (60, 73), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70),
      (160, 66), (162, 60), (158, 52), (142, 50), (140, 42), (130, 42), (127, 38), (122, 32),
      (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
      (75, 8), (70, 20), (60, 25), (55, 28), (50, 30), (45, 30), (40, 35), (35, 36), (30, 36)]
AU = [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38),
      (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
      (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)]
CONTINENTS = [NA, SA, EU, AF, AS, AU]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 238))
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)

    def proj(lon, lat):
        px = x + (lon + 180.0) / 360.0 * w
        py = y + (72.0 - lat) / 114.0 * h
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(120, 140, 110), outline=(80, 100, 80))
    for i, (name, lon, lat) in enumerate(PINS, start=1):
        px, py = proj(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=WHITE, width=2)


# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    CW = W - 2 * M  # 976

    # ---- masthead
    centre(d, W // 2, 6, "THE WORLD IN ONE DAY", F(SERIF_B, 60), INK)
    d.rectangle([M, 80, W - M, 84], fill=RED)
    centre(d, W // 2, 90, "THURSDAY 26 NOVEMBER 2026  •  35 STORIES  •  9 REGIONS  •  ALL TIMES UTC  •  FINAL EDITION",
           F(SANS_B, 16), INK)
    d.line([M, 112, W - M, 112], fill=INK, width=2)

    # ---- KPI strip
    kpis = [("31", "CAIRO TANKER FIRE DEAD"), ("2", "TANKERS HIT BY SEA MINES"),
            ("1M", "GAZA DISPLACEMENT THREAT"), ("20%", "US TARIFF CAP ON 14 PARTNERS"),
            ("100th", "MACY'S PARADE POSTPONED")]
    kw = CW // 5
    d.rectangle([M, 120, W - M, 184], outline=INK, width=1)
    for i, (num, lab) in enumerate(kpis):
        cx = M + i * kw + kw // 2
        d.text((cx, 126), num, font=F(SERIF_B, 38), fill=RED if i in (0, 4) else INK, anchor="ma")
        lines = wrap(d, lab, F(SANS_B, 11), kw - 16)
        yy = 166
        for ln in lines[:2]:
            centre(d, cx, yy, ln, F(SANS_B, 11), INK)
            yy += 12
        if i:
            d.line([M + i * kw, 126, M + i * kw, 178], fill=GREY, width=1)

    # ---- heroes
    heroes = [s for s in STORIES if s["id"] in (1, 2, 3)]
    hw, gap = 320, 8
    for i, s in enumerate(heroes):
        x = M + i * (hw + gap)
        y0 = 192
        d.rectangle([x, y0, x + hw, y0 + 132], outline=INK, width=1)
        SCENES[s["id"]](d, x + 1, y0 + 1, hw - 2, 130)
        tag(d, x + 8, y0 + 8, s["label"], RED if s["label"] == "REPORTED" else BLUE)
        yy = para(d, x, y0 + 140, hw, s["headline"], F(SERIF_B, 24), INK, leading=27, max_lines=2)
        yy = para(d, x, yy + 2, hw, s["standfirst"], F(SANS, 13), INK, leading=16, max_lines=3)
        d.text((x, 448), "%s UTC  •  %s  •  %s" % (s["utc"], s["source"], s["label"]),
               font=F(SANS, 11), fill=GREY)
        assert yy <= 448, "hero %d overflow %d" % (s["id"], yy)

    # ---- headline strip (stories 4-5)
    d.rectangle([M, 468, W - M, 522], fill=LIGHT, outline=INK, width=1)
    d.text((M + 12, 476), "ECB: DE COS CHOSEN AS NEXT PRESIDENT", font=F(SERIF_B, 20), fill=INK)
    d.text((M + 12, 500), "SPAIN HEADS TO SNAP VOTE ON SUNDAY 29 NOV", font=F(SERIF_B, 20), fill=INK)
    d.text((W - M - 12, 476), "EUROPE DECIDES", font=F(SANS_B, 11), fill=RED, anchor="ra")
    d.text((W - M - 12, 500), "2 HEADLINES", font=F(SANS_B, 11), fill=GREY, anchor="ra")

    # ---- scene cards (stories 6-11), 2 cols x 3 rows, picture left
    scenes = [s for s in STORIES if 6 <= s["id"] <= 11]
    cw2, ch2 = 316, 88
    for i, s in enumerate(scenes):
        col, row = i % 2, i // 2
        x = M + col * (cw2 + 8)
        y0 = 530 + row * (ch2 + 8)
        d.rectangle([x, y0, x + cw2, y0 + ch2], outline=INK, width=1)
        SCENES[s["id"]](d, x + 1, y0 + 1, 96, ch2 - 2)
        tx = x + 104
        yy = para(d, tx, y0 + 5, cw2 - 110, s["headline"], F(SERIF_B, 16), INK, leading=18, max_lines=2)
        para(d, tx, yy + 1, cw2 - 110, s["standfirst"], F(SANS, 11), INK, leading=13, max_lines=2)
        d.text((tx, y0 + ch2 - 14), "%s UTC" % s["utc"], font=F(SANS_B, 10), fill=GREY)

    # ---- right panel: map + region bars
    rx = 672
    d.text((rx, 530), "WHERE IT HAPPENED", font=F(SANS_B, 12), fill=INK)
    draw_map(d, rx, 548, 328, 120)
    counts = {}
    for s in STORIES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    order = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    d.text((rx, 676), "STORIES BY REGION", font=F(SANS_B, 12), fill=INK)
    by = 692
    for name, n in order:
        d.text((rx, by), name, font=F(SANS, 11), fill=INK)
        bx = rx + 118
        bw = int((328 - 118 - 24) * n / 7.0)
        d.rectangle([bx, by + 1, bx + bw, by + 10], fill=BLUE)
        d.text((bx + bw + 5, by), str(n), font=F(SANS_B, 11), fill=INK)
        by += 13
    assert by <= 812, "bars overflow %d" % by

    # ---- UTC timeline (stories 12-21)
    tl = [s for s in STORIES if 12 <= s["id"] <= 21]
    d.text((M, 820), "THE DAY IN UTC — FIRST REPORTED", font=F(SANS_B, 12), fill=INK)
    d.line([M, 840, W - M, 840], fill=INK, width=2)
    tw = CW // 10
    for i, s in enumerate(tl):
        cx = M + i * tw + tw // 2
        d.ellipse([cx - 4, 836, cx + 4, 844], fill=RED, outline=WHITE, width=1)
        d.text((cx, 848), s["utc"], font=F(SANS_B, 11), fill=RED, anchor="ma")
        lines = wrap(d, s["headline"], F(SANS_B, 10), tw - 8)
        yy = 860
        for ln in lines[:2]:
            centre(d, cx, yy, ln, F(SANS_B, 10), INK)
            yy += 11

    # ---- more in brief (stories 22-35), 2 cols x 7 rows
    brief = [s for s in STORIES if s["id"] >= 22]
    d.text((M, 898), "MORE IN BRIEF", font=F(SANS_B, 12), fill=INK)
    d.line([M, 912, W - M, 912], fill=INK, width=1)
    bf = F(SANS, 12)
    for i, s in enumerate(brief):
        col, row = i % 2, i // 2
        x = M + col * 492
        y0 = 918 + row * 12
        line = "%s — %s" % (s["headline"], s["standfirst"])
        while d.textlength(line, font=bf) > 484 and " " in line:
            line = line.rsplit(" ", 1)[0] + "…"
        d.text((x, y0), "•  " + line, font=bf, fill=INK)

    # ---- footer
    d.line([M, 1006, W - M, 1006], fill=INK, width=1)
    centre(d, W // 2, 1010,
           "DATE CHECK: every story above was first reported on Thursday 26 November 2026.  Sources: Daily Summary Of (30 stories, 59 sources) + wire reports.  Drawn 27 Nov 2026.",
           F(SANS, 10), GREY)
    return img


def main():
    assert len(STORIES) == 35, len(STORIES)
    assert len(REGIONS) == 9, len(REGIONS)
    assert len(set(s["id"] for s in STORIES)) == 35
    img = build()
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    img.save(OUT_PNG, format="PNG", optimize=True)
    import hashlib
    sha = hashlib.sha256(open(OUT_PNG, "rb").read()).hexdigest()
    size = os.path.getsize(OUT_PNG)
    print("entry.png sha256=%s size=%d" % (sha, size))
    assert img.size == (1024, 1024)
    assert size <= 1048576, "over 1 MiB: %d" % size
    counts = {}
    for s in STORIES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    dossier = {
        "title": "The World in One Day — Thursday 26 November 2026",
        "competition": "news-image-20261126",
        "stories_total": 35,
        "regions_total": 9,
        "regions": counts,
        "kpi": ["31 dead in Cairo tanker fire", "2 tankers hit sea mines near Hormuz",
                "1,000,000 Palestinians threatened with displacement in Gaza",
                "20% US tariff cap on 14 partners", "100th Macy's parade postponed"],
        "sources": ["https://dailysummaryof.com/world/2026-11-26",
                    "Wire headlines via news search, 26 Nov 2026"],
        "entry_png_sha256": sha,
        "entry_png_bytes": size,
        "stories": STORIES,
    }
    with open(OUT_DOS, "w") as f:
        json.dump(dossier, f, indent=2, sort_keys=True)
        f.write("\n")
    print("dossier.json stories=%d regions=%d" % (len(STORIES), len(counts)))


if __name__ == "__main__":
    main()
