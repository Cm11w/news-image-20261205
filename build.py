#!/usr/bin/env python3
"""Render the five candidate front pages for news-image-20261205.

The day is Saturday 5 December 2026. Every story below was verified against
reputable reporting gathered on 5 December 2026 (see sources-notes.md, kept
outside the repository). Stories that happened on 3 or 4 December but were
first reported or developed on 5 December carry an honest date chip.

Output: work/candidates/cand-A.png .. cand-E.png, each 1024x1024.
The winning candidate is refined into entry.png; main.ts then ships it.
"""

from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work", "candidates")
os.makedirs(OUT, exist_ok=True)

FD = "/usr/share/fonts/truetype"
SERIF_B = f"{FD}/liberation/LiberationSerif-Bold.ttf"
SERIF = f"{FD}/liberation/LiberationSerif-Regular.ttf"
SERIF_I = f"{FD}/liberation/LiberationSerif-Italic.ttf"
SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"
NOTO_SERIF_BLACK = f"{FD}/noto/NotoSerif-Black.ttf"
NOTO_SANS_BLACK = f"{FD}/noto/NotoSans-Black.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

# ---------------------------------------------------------------- stories
# tier 1 = lead, 2 = second tier, 3 = minor one-liner.
# lon/lat place the map pin. status: CONFIRMED / DEVELOPING / TODAY /
# SCHEDULED / FORECAST / DEC 4 / DEC 3.
STORIES = [
    dict(id=1, tier=1, region="HORMUZ", head="F-16 DOWN NEAR HORMUZ",
         label="Pilot ejected and was rescued by a drone boat. Cause disputed: CENTCOM investigating.",
         src="CENTCOM · CBS", status="DEVELOPING", lon=56.5, lat=26.5),
    dict(id=2, tier=1, region="UKRAINE", head="KYIV HIT IN OVERNIGHT BARRAGE",
         label="Ukraine says 25 cruise missiles downed, 123 drones launched; strikes hit Kyiv and the Kaniv dam. At least 12 killed.",
         src="REUTERS", status="DEVELOPING", lon=30.5, lat=50.4),
    dict(id=3, tier=1, region="GAMBIA", head="GAMBIA VOTES WITH MARBLES",
         label="Barrow seeks a third term against six challengers. 1.15M voters; results due Sunday night.",
         src="REUTERS · AP", status="VOTING TODAY", lon=-15.5, lat=13.4),
    dict(id=4, tier=1, region="SAUDI ARABIA", head="MISSILE AND DRONE DOWNED OVER RIYADH",
         label="Saudi defences intercepted both; a missile hit Farasan port pier. Third night of attacks.",
         src="SPA · REUTERS", status="CONFIRMED", lon=46.7, lat=24.6),
    dict(id=5, tier=1, region="CHINA", head="26 DEAD IN FUJIAN TUNNEL FIRE",
         label="Truck fire trapped a bus carrying about 40 people. Driver detained.",
         src="REUTERS · AFP", status="CONFIRMED", lon=120.2, lat=27.3),
    dict(id=6, tier=1, region="THE AI THREAD", head="AI WARNINGS SHAKE MARKETS",
         label="MI6: potentially catastrophic AI risks. Google, Mozilla ditch P-256 after NSA alert. Bitcoin $41,679.",
         src="REUTERS", status="CONFIRMED", lon=51.5, lat=25.3),
    dict(id=7, tier=2, region="UKRAINE", head="TRUCE TO FIX NUCLEAR PLANT LINE",
         label="IAEA truce begins after 28th loss of external power.",
         src="IAEA", status="CONFIRMED", lon=34.6, lat=47.5),
    dict(id=8, tier=2, region="UNITED STATES", head="FIRING SQUAD SET AT FORT HOOD",
         label="For the 2009 killings of 13; first in 65 years.",
         src="AP", status="SCHEDULED", lon=-97.8, lat=31.1),
    dict(id=9, tier=2, region="CONGO", head="EBOLA TOPS 12,500 CASES",
         label="12,515 cases, 6,166 deaths; Nigeria nears all-clear.",
         src="AFRICA CDC", status="CONFIRMED", lon=23.0, lat=-2.5),
    dict(id=10, tier=2, region="PAKISTAN", head="MINE CAMP ATTACKED AT REKO DIQ",
         label="Five killed; about 24 hostages held, 950 brought to safety.",
         src="REUTERS", status="DEVELOPING", lon=61.6, lat=29.1),
    dict(id=11, tier=2, region="UNITED STATES", head="US JOBS SHOCK: PAYROLLS FALL",
         label="Payrolls −6,000 vs +86,000 expected; Nasdaq −2.37%.",
         src="BLS · REUTERS", status="CONFIRMED", lon=-74.0, lat=40.7),
    dict(id=12, tier=2, region="UNITED STATES", head="WALTZ TO TAKE WHITE HOUSE PODIUM",
         label="UN ambassador takes podium 1 Jan; vacancy ends.",
         src="REUTERS", status="CONFIRMED", lon=-77.0, lat=38.9),
    dict(id=13, tier=2, region="GAZA", head="GAZA HOSPITALS RATION FUEL",
         label="WHO diesel stopped 2 Dec; 26 facilities at risk.",
         src="OCHA · WHO", status="DEVELOPING", lon=34.3, lat=31.4),
    dict(id=14, tier=2, region="SOUTH KOREA", head="YOON SENTENCE CUT TO 23 YEARS",
         label="30-year term trimmed; ruling party protests cut.",
         src="REUTERS · YONHAP", status="CONFIRMED", lon=127.0, lat=37.5),
    dict(id=15, tier=2, region="VENEZUELA", head="OPPOSITION RALLIES AT COROMOTO",
         label="González joins Machado at today's Guanare rally.",
         src="EFE · AP", status="TODAY", lon=-69.8, lat=9.0),
    dict(id=16, tier=2, region="AUSTRALIA", head="SYDNEY SWELTERS AT 40°C",
         label="Fire bans citywide after record-hot nights.",
         src="REUTERS · AFP", status="CONFIRMED", lon=151.2, lat=-33.9),
    dict(id=17, tier=3, region="UNITED STATES", head="Bolton gets 6 months for classified diary leak",
         label="", src="AP", status="DEC 4", lon=-76.8, lat=39.0),
    dict(id=18, tier=3, region="INDIA", head="SpiceJet halts scheduled flights for six days",
         label="", src="REUTERS", status="TODAY", lon=77.1, lat=28.6),
    dict(id=19, tier=3, region="SPACE", head="SpaceX due to launch spy satellites tonight",
         label="", src="LAUNCH LIBRARY", status="SCHEDULED", lon=-120.6, lat=34.6),
    dict(id=20, tier=3, region="EUROPE", head="Eight deciders settle Europe's World Cup places",
         label="", src="UEFA", status="TODAY", lon=8.0, lat=50.0),
    dict(id=21, tier=3, region="TUNISIA", head="23 migrants dead as boat sinks off Tunisia",
         label="", src="REUTERS", status="DEC 4", lon=11.0, lat=35.2),
    dict(id=22, tier=3, region="RUSSIA", head="Russia says Sarov blast killed 5, no radiation leak",
         label="", src="AP", status="DEC 4", lon=43.3, lat=54.9),
    dict(id=23, tier=3, region="CUBA", head="Pilot drops free-election leaflets over Havana",
         label="", src="AP", status="DEC 4", lon=-82.4, lat=23.1),
    dict(id=24, tier=3, region="HAITI", head="Haitian and Salvadoran troops retake Carrefour base",
         label="", src="REUTERS", status="DEC 3", lon=-72.4, lat=18.5),
    dict(id=25, tier=3, region="UNITED STATES", head="Tornado threat tonight from Dallas to Arkansas",
         label="", src="SPC", status="FORECAST", lon=-96.8, lat=32.8),
    dict(id=26, tier=3, region="SWITZERLAND", head="Lagarde chosen to chair World Economic Forum",
         label="", src="REUTERS", status="DEC 4", lon=6.1, lat=46.2),
    dict(id=27, tier=3, region="GERMANY", head="German chief: Poland incursion was a clear signal",
         label="", src="REUTERS", status="DEC 4", lon=13.4, lat=52.5),
    dict(id=28, tier=3, region="ARGENTINA", head="OECD cuts Argentina 2026 growth to 0.8%",
         label="", src="OECD", status="DEC 4", lon=-58.4, lat=-34.6),
    dict(id=29, tier=3, region="NORWAY", head="Nobel committee chair denied second term, a first",
         label="", src="AP", status="DEC 4", lon=10.7, lat=59.9),
    dict(id=30, tier=3, region="UAE", head="Tanker hit by projectile off Fujairah, fire put out",
         label="", src="UKMTO", status="TODAY", lon=56.3, lat=25.1),
]

DATE_LINE = "Saturday 5 December 2026"
DATE_CHECK = ("DATE CHECK · Saturday 5 December 2026 · day 339 of 2026 · "
              "stories happened or were first reported today; older items carry their date chip")

# ---------------------------------------------------------------- world map
# Coarse land spans per grid row. Grid: 100 cols (lon -180..180), 46 rows
# (lat 78 down to about -55). Each span is (first_col, last_col) inclusive.
LAND = {
    0: [(8, 18), (33, 40), (60, 99)],
    1: [(5, 22), (32, 42), (55, 99)],
    2: [(3, 26), (31, 43), (50, 99)],
    3: [(3, 30), (30, 43), (48, 99)],
    4: [(3, 32), (33, 41), (48, 99)],
    5: [(4, 33), (34, 40), (40, 42), (47, 99)],
    6: [(5, 33), (48, 98)],
    7: [(6, 33), (46, 97)],
    8: [(7, 32), (46, 48), (49, 96)],
    9: [(8, 31), (46, 95)],
    10: [(9, 31), (46, 94)],
    11: [(10, 31), (45, 93)],
    12: [(11, 31), (45, 92)],
    13: [(12, 30), (45, 91)],
    14: [(13, 29), (44, 63), (63, 90)],
    15: [(14, 28), (43, 89)],
    16: [(15, 27), (42, 88)],
    17: [(16, 26), (42, 87)],
    18: [(17, 26), (43, 62), (63, 86)],
    19: [(18, 25), (43, 62), (64, 85)],
    20: [(19, 25), (43, 61), (66, 84)],
    21: [(20, 25), (43, 60), (68, 73), (75, 82)],
    22: [(21, 25), (27, 35), (43, 63), (69, 72), (75, 82)],
    23: [(22, 24), (27, 36), (43, 62), (70, 72), (75, 82)],
    24: [(27, 37), (44, 61), (71, 72), (76, 82)],
    25: [(27, 38), (44, 60), (76, 82), (85, 89)],
    26: [(27, 39), (45, 60), (77, 82), (85, 89)],
    27: [(27, 39), (46, 60), (78, 82), (86, 89)],
    28: [(27, 40), (47, 60), (81, 93)],
    29: [(27, 40), (48, 60), (81, 93)],
    30: [(27, 40), (49, 60), (81, 93)],
    31: [(28, 39), (50, 60), (82, 93)],
    32: [(28, 38), (51, 60), (82, 92)],
    33: [(28, 37), (52, 59), (83, 92)],
    34: [(29, 36), (53, 59), (84, 91)],
    35: [(29, 35), (54, 58), (85, 90), (96, 97)],
    36: [(29, 34), (55, 57), (86, 89), (96, 97)],
    37: [(29, 33), (96, 97)],
    38: [(29, 32), (95, 96)],
    39: [(29, 31), (95, 96)],
    40: [(29, 31)],
    41: [(29, 30)],
    42: [(29, 30)],
}

def lonlat_xy(lon, lat, x0, y0, w, h):
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (78.0 - lat) / 133.0 * h
    return x, y

def draw_map(d, x0, y0, w, h, land_color, pin_color, pin_text, stories=None,
             dot_gap=1, pin_r=9, numbered=True):
    cw = w / 100.0
    ch = h / 46.0
    for r, spans in LAND.items():
        for a, b in spans:
            for c in range(a, b + 1):
                x = x0 + c * cw
                y = y0 + r * ch
                d.ellipse([x + dot_gap, y + dot_gap, x + cw - dot_gap, y + ch - dot_gap],
                          fill=land_color)
    if stories:
        f = F(SANS_B, max(9, int(pin_r * 1.15)))
        for s in stories:
            x, y = lonlat_xy(s["lon"], s["lat"], x0, y0, w, h)
            d.ellipse([x - pin_r, y - pin_r, x + pin_r, y + pin_r], fill=pin_color)
            if numbered:
                t = str(s["id"])
                tw = d.textlength(t, font=f)
                d.text((x - tw / 2, y - pin_r * 0.62), t, font=f, fill=pin_text)

# ---------------------------------------------------------------- helpers
def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(d, text, x, y, font, fill, max_w, leading, max_lines=None):
    lines = wrap(d, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def chip(d, x, y, text, font, bg, fg, pad_x=6, pad_y=2):
    tw = d.textlength(text, font=font)
    th = font.size
    d.rounded_rectangle([x, y, x + tw + pad_x * 2, y + th + pad_y * 2], radius=4, fill=bg)
    d.text((x + pad_x, y + pad_y - 1), text, font=font, fill=fg)
    return x + tw + pad_x * 2

def status_color(status):
    return {
        "CONFIRMED": (31, 122, 62),
        "DEVELOPING": (194, 65, 12),
        "VOTING TODAY": (29, 78, 216),
        "TODAY": (29, 78, 216),
        "SCHEDULED": (109, 40, 217),
        "FORECAST": (180, 83, 9),
        "DEC 4": (100, 100, 100),
        "DEC 3": (100, 100, 100),
    }.get(status, (80, 80, 80))

def story_block(d, s, x, y, w, ink, sub, head_font, label_font, meta_font,
                head_leading, label_leading, show_label=True, num_bg=None):
    """Draw one story: number+region line, headline, label, source/status chips.
    Returns the y just below the block."""
    if num_bg is not None:
        fnum = F(SANS_B, meta_font.size + 1)
        d.ellipse([x, y, x + 20, y + 20], fill=num_bg)
        t = str(s["id"])
        tw = d.textlength(t, font=fnum)
        d.text((x + 10 - tw / 2, y + 3), t, font=fnum, fill=(255, 255, 255))
        d.text((x + 26, y + 4), s["region"], font=meta_font, fill=sub)
        y += 24
    else:
        d.text((x, y), f"{s['id']:02d} · {s['region']}", font=meta_font, fill=sub)
        y += meta_font.size + 5
    y = draw_wrapped(d, s["head"], x, y, head_font, ink, w, head_leading, max_lines=3)
    if show_label and s["label"]:
        y = draw_wrapped(d, s["label"], x, y + 1, label_font, sub, w, label_leading, max_lines=4)
    y += 3
    cx = chip(d, x, y, s["status"], meta_font, status_color(s["status"]), (255, 255, 255))
    d.text((cx + 8, y + 2), s["src"], font=meta_font, fill=sub)
    return y + meta_font.size + 8

# ---------------------------------------------------------------- candidate A
def cand_a():
    """Classic broadsheet: cream paper, serif masthead, map band, 3 columns."""
    img = Image.new("RGB", (W, H), (247, 242, 231))
    d = ImageDraw.Draw(img)
    ink = (26, 23, 16); sub = (90, 82, 68); red = (185, 28, 28)
    d.line([(28, 26), (996, 26)], fill=ink, width=2)
    t = "THE WORLD IN ONE DAY"
    f = F(NOTO_SERIF_BLACK, 56)
    d.text(((W - d.textlength(t, font=f)) / 2, 34), t, font=f, fill=ink)
    t2 = "Saturday 5 December 2026  ·  30 stories  ·  6 continents  ·  one front page"
    f2 = F(SANS_B, 17)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 100), t2, font=f2, fill=red)
    d.line([(28, 130), (996, 130)], fill=red, width=3)
    # map band
    d.rounded_rectangle([28, 142, 996, 318], radius=8, outline=(180, 168, 140), width=1)
    pins = [s for s in STORIES if s["tier"] <= 2]
    draw_map(d, 40, 150, 944, 160, (196, 178, 140), red, (255, 255, 255),
             stories=pins, pin_r=9)
    d.text((40, 320), "Numbered pins mark the sixteen lead stories. Full index in the columns below.",
           font=F(SERIF_I, 12), fill=sub)
    # columns
    cols_x = [28, 356, 684]
    col_w = 312
    leads = [s for s in STORIES if s["tier"] == 1]
    second = [s for s in STORIES if s["tier"] == 2]
    minor = [s for s in STORIES if s["tier"] == 3]
    plan = [
        leads[0:2] + second[0:4] + minor[0:5],
        leads[2:4] + second[4:7] + minor[5:10],
        leads[4:6] + second[7:10] + minor[10:14],
    ]
    for ci, items in enumerate(plan):
        x = cols_x[ci]; y = 346
        if ci > 0:
            d.line([(x - 16, 346), (x - 16, 972)], fill=(210, 198, 168), width=1)
        for s in items:
            if s["tier"] == 1:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 19), F(SERIF, 13),
                                F(SANS_B, 10), 22, 16, num_bg=red)
            elif s["tier"] == 2:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 15), F(SERIF, 12),
                                F(SANS_B, 9), 18, 15, num_bg=(60, 52, 40))
            else:
                y = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", x, y, F(SANS_B, 12), ink, col_w, 15, max_lines=2)
                y = draw_wrapped(d, f"{s['src']} · {s['status']}", x, y, F(SANS, 10), sub, col_w, 13, max_lines=1)
                y += 4
            y += 6
    d.line([(28, 982), (996, 982)], fill=ink, width=2)
    d.text((28, 990), DATE_CHECK, font=F(SANS_B, 11), fill=sub)
    return img

# ---------------------------------------------------------------- candidate B
def cand_b():
    """Map-centric: deep navy, big pinned map, compact two-column index."""
    img = Image.new("RGB", (W, H), (11, 30, 58))
    d = ImageDraw.Draw(img)
    ink = (240, 244, 250); sub = (160, 180, 205); cyan = (56, 189, 248)
    t = "THE WORLD IN ONE DAY"
    f = F(NOTO_SANS_BLACK, 44)
    d.text((28, 22), t, font=f, fill=ink)
    d.text((30, 76), "Saturday 5 December 2026 · 30 stories · 6 continents",
           font=F(SANS_B, 17), fill=cyan)
    # map
    d.rounded_rectangle([28, 112, 996, 512], radius=10, outline=(40, 80, 130), width=1)
    pins = [s for s in STORIES if s["tier"] <= 2]
    draw_map(d, 40, 122, 944, 380, (52, 96, 148), (248, 113, 113), (11, 30, 58),
             stories=pins, pin_r=11)
    for s in STORIES:
        if s["tier"] == 3:
            x, y = lonlat_xy(s["lon"], s["lat"], 40, 122, 944, 380)
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=cyan)
    d.text((40, 518), "Red pins: sixteen lead stories. Cyan dots: fourteen more in the index.",
           font=F(SANS, 12), fill=sub)
    # index rows, two columns
    cols = [(28, STORIES[:15]), (524, STORIES[15:])]
    for x0, items in cols:
        y = 548
        for s in items:
            head = s["head"] if s["tier"] < 3 else s["head"]
            fnum = F(SANS_B, 12)
            d.ellipse([x0, y, x0 + 22, y + 22], fill=(248, 113, 113) if s["tier"] <= 2 else (40, 80, 130))
            tt = str(s["id"]); tw = d.textlength(tt, font=fnum)
            d.text((x0 + 11 - tw / 2, y + 4), tt, font=fnum, fill=(255, 255, 255))
            y = draw_wrapped(d, head, x0 + 30, y - 1, F(SANS_B, 13), ink, 330, 16, max_lines=2)
            chip(d, x0 + 30, y + 1, s["status"], F(SANS_B, 9), status_color(s["status"]), (255, 255, 255))
            d.text((x0 + 30 + 92, y + 3), s["src"], font=F(SANS, 10), fill=sub)
            y += 22
    d.line([(28, 986), (996, 986)], fill=cyan, width=2)
    d.text((28, 994), DATE_CHECK, font=F(SANS_B, 11), fill=sub)
    return img

# ---------------------------------------------------------------- candidate C
def _scene(d, kind, x, y, w, h):
    """Small flat scene drawings for candidate C."""
    if kind == "jet":
        # fighter silhouette diving toward a rescue boat
        d.polygon([(x + 118, y + 26), (x + 96, y + 44), (x + 104, y + 46), (x + 88, y + 58),
                   (x + 78, y + 50), (x + 62, y + 62), (x + 70, y + 44), (x + 58, y + 38),
                   (x + 84, y + 36)], fill=(71, 85, 105))
        d.polygon([(x + 30, y + 78), (x + 130, y + 78), (x + 115, y + 95), (x + 45, y + 95)],
                  fill=(185, 28, 28))
        d.line([(x + 20, y + 104), (x + 140, y + 104)], fill=(59, 130, 246), width=3)
    elif kind == "marble":
        d.rounded_rectangle([x + 30, y + 55, x + 130, y + 105], radius=6, fill=(120, 53, 15))
        d.rectangle([x + 55, y + 48, x + 105, y + 58], fill=(69, 26, 3))
        d.ellipse([x + 68, y + 18, x + 92, y + 42], fill=(22, 163, 74))
    elif kind == "shield":
        d.polygon([(x + 80, y + 12), (x + 122, y + 30), (x + 122, y + 70), (x + 80, y + 108),
                   (x + 38, y + 70), (x + 38, y + 30)], fill=(29, 78, 216))
        d.polygon([(x + 66, y + 58), (x + 94, y + 58), (x + 80, y + 36)], fill=(248, 250, 252))
        d.line([(x + 18, y + 20), (x + 55, y + 45)], fill=(220, 38, 38), width=4)
    elif kind == "tunnel":
        d.pieslice([x + 25, y + 25, x + 135, y + 115], 180, 360, fill=(87, 83, 78))
        d.rectangle([x + 25, y + 70, x + 135, y + 105], fill=(87, 83, 78))
        d.pieslice([x + 45, y + 45, x + 115, y + 115], 180, 360, fill=(28, 25, 23))
        d.polygon([(x + 80, y + 52), (x + 94, y + 82), (x + 80, y + 96), (x + 66, y + 82)],
                  fill=(249, 115, 22))
        d.polygon([(x + 80, y + 68), (x + 88, y + 86), (x + 80, y + 94), (x + 72, y + 86)],
                  fill=(250, 204, 21))
    elif kind == "virus":
        cx, cy = x + 80, y + 62
        for ang in range(0, 360, 30):
            import math
            ex = cx + 42 * math.cos(math.radians(ang)); ey = cy + 42 * math.sin(math.radians(ang))
            d.line([(cx, cy), (ex, ey)], fill=(190, 24, 93), width=4)
            d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(190, 24, 93))
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(219, 39, 119))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(249, 168, 212))
    elif kind == "rocket":
        d.polygon([(x + 80, y + 10), (x + 98, y + 55), (x + 98, y + 92), (x + 62, y + 92),
                   (x + 62, y + 55)], fill=(226, 232, 240))
        d.polygon([(x + 62, y + 92), (x + 46, y + 108), (x + 62, y + 108)], fill=(220, 38, 38))
        d.polygon([(x + 98, y + 92), (x + 114, y + 108), (x + 98, y + 108)], fill=(220, 38, 38))
        d.ellipse([x + 72, y + 42, x + 88, y + 58], fill=(59, 130, 246))
        d.polygon([(x + 72, y + 108), (x + 88, y + 108), (x + 80, y + 122)], fill=(249, 115, 22))

def cand_c():
    """Illustrated scenes: six drawn panels over a three-column front page."""
    img = Image.new("RGB", (W, H), (250, 246, 236))
    d = ImageDraw.Draw(img)
    ink = (28, 25, 23); sub = (100, 92, 78); red = (185, 28, 28)
    t = "THE WORLD IN ONE DAY"
    f = F(NOTO_SERIF_BLACK, 50)
    d.text(((W - d.textlength(t, font=f)) / 2, 26), t, font=f, fill=ink)
    t2 = "Saturday 5 December 2026 · 30 stories · 6 continents · six scenes from the day"
    f2 = F(SANS_B, 16)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 88), t2, font=f2, fill=red)
    d.line([(28, 118), (996, 118)], fill=ink, width=3)
    scenes = [("jet", "F-16 down, pilot rescued", (219, 234, 254)),
              ("marble", "Gambia votes with marbles", (220, 252, 231)),
              ("shield", "Riyadh defences hold", (219, 234, 254)),
              ("tunnel", "Fujian tunnel fire, 26 dead", (254, 226, 226)),
              ("virus", "Ebola tops 12,500 cases", (252, 231, 243)),
              ("rocket", "SpaceX launch due tonight", (237, 233, 254))]
    pw = 154
    for i, (kind, cap, bg) in enumerate(scenes):
        x = 28 + i * (pw + 9)
        d.rounded_rectangle([x, 132, x + pw, 286], radius=8, fill=bg, outline=(200, 190, 168))
        _scene(d, kind, x - 6, 140, pw, 110)
        draw_wrapped(d, cap, x + 8, 252, F(SANS_B, 12), ink, pw - 16, 15, max_lines=2)
    # map strip
    pins = [s for s in STORIES if s["tier"] <= 2]
    draw_map(d, 28, 300, 968, 120, (203, 186, 148), red, (255, 255, 255), stories=pins, pin_r=8)
    # columns: leads + second + minor
    cols_x = [28, 356, 684]; col_w = 312
    leads = [s for s in STORIES if s["tier"] == 1]
    second = [s for s in STORIES if s["tier"] == 2]
    minor = [s for s in STORIES if s["tier"] == 3]
    plan = [leads[0:2] + second[0:3] + minor[0:5],
            leads[2:4] + second[3:7] + minor[5:10],
            leads[4:6] + second[7:10] + minor[10:14]]
    for ci, items in enumerate(plan):
        x = cols_x[ci]; y = 436
        if ci > 0:
            d.line([(x - 16, 436), (x - 16, 972)], fill=(215, 205, 180), width=1)
        for s in items:
            if s["tier"] == 1:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 18), F(SERIF, 12),
                                F(SANS_B, 10), 21, 15, num_bg=red)
            elif s["tier"] == 2:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 14), F(SERIF, 11),
                                F(SANS_B, 9), 17, 14, num_bg=(70, 60, 45))
            else:
                y = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", x, y, F(SANS_B, 11), ink, col_w, 14, max_lines=2)
                y = draw_wrapped(d, f"{s['src']} · {s['status']}", x, y, F(SANS, 10), sub, col_w, 12, max_lines=1)
                y += 3
            y += 5
    d.line([(28, 982), (996, 982)], fill=ink, width=2)
    d.text((28, 990), DATE_CHECK, font=F(SANS_B, 11), fill=sub)
    return img

# ---------------------------------------------------------------- candidate D
def cand_d():
    """Ledger: white page, status chips everywhere, map band, number boxes."""
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    ink = (17, 17, 17); sub = (95, 95, 95); red = (200, 16, 46)
    d.rectangle([0, 0, W, 96], fill=ink)
    d.text((28, 16), "THE SATURDAY LEDGER", font=F(NOTO_SANS_BLACK, 40), fill=(255, 255, 255))
    d.text((30, 62), "Saturday 5 December 2026 · 30 verified stories · 6 continents · sources and status on every story",
           font=F(SANS_B, 14), fill=(252, 211, 77))
    # map band with pins
    pins = [s for s in STORIES if s["tier"] <= 2]
    draw_map(d, 28, 110, 700, 150, (209, 213, 219), red, (255, 255, 255), stories=pins, pin_r=8)
    # by-the-numbers box
    bx = 748
    d.rounded_rectangle([bx, 110, 996, 262], radius=8, outline=ink, width=2)
    d.text((bx + 12, 120), "THE DAY IN NUMBERS", font=F(SANS_B, 14), fill=red)
    nums = [("12,515", "Ebola cases (Africa CDC)"), ("$41,679", "Bitcoin low, since Jan 2024"),
            ("26", "dead in Fujian tunnel fire"), ("1.15M", "Gambian voters"),
            ("40°C", "Sydney heat, fire bans"), ("65 yrs", "since last US military execution")]
    ny = 146
    for n, lab in nums:
        d.text((bx + 12, ny), n, font=F(SANS_B, 15), fill=ink)
        d.text((bx + 96, ny + 2), lab, font=F(SANS, 11), fill=sub)
        ny += 19
    # leads: 2 cols x 3
    leads = [s for s in STORIES if s["tier"] == 1]
    second = [s for s in STORIES if s["tier"] == 2]
    minor = [s for s in STORIES if s["tier"] == 3]
    y = 278
    d.text((28, y), "LEAD STORIES", font=F(SANS_B, 15), fill=red); y += 24
    for ci in range(2):
        yy = y
        for s in leads[ci * 3:(ci + 1) * 3]:
            yy = story_block(d, s, 28 + ci * 496, yy, 472, ink, sub, F(SERIF_B, 18),
                             F(SANS, 12), F(SANS_B, 10), 21, 15, num_bg=red)
            yy += 4
    y += 3 * 86
    d.text((28, y), "AROUND THE WORLD", font=F(SANS_B, 15), fill=red); y += 24
    for ci in range(2):
        yy = y
        for s in second[ci * 5:(ci + 1) * 5]:
            yy = story_block(d, s, 28 + ci * 496, yy, 472, ink, sub, F(SERIF_B, 15),
                             F(SANS, 11), F(SANS_B, 9), 18, 14, num_bg=ink)
            yy += 2
    y += 5 * 62
    d.text((28, y), "ALSO TODAY", font=F(SANS_B, 15), fill=red); y += 24
    for ci in range(2):
        yy = y
        for s in minor[ci * 7:(ci + 1) * 7]:
            yy = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", 28 + ci * 496, yy,
                              F(SANS_B, 12), ink, 360, 15, max_lines=2)
            chip(d, 28 + ci * 496 + 368, yy - 15, s["status"], F(SANS_B, 9),
                 status_color(s["status"]), (255, 255, 255))
            yy += 4
    d.line([(28, 982), (996, 982)], fill=ink, width=2)
    d.text((28, 990), DATE_CHECK, font=F(SANS_B, 11), fill=sub)
    return img

# ---------------------------------------------------------------- candidate E
def cand_e():
    """Bold poster: black page, giant trio, map band, dense grid."""
    img = Image.new("RGB", (W, H), (17, 17, 20))
    d = ImageDraw.Draw(img)
    ink = (245, 245, 244); sub = (170, 170, 175); yel = (250, 204, 21); red = (248, 113, 113)
    d.text((28, 20), "SATURDAY 5 DECEMBER 2026", font=F(NOTO_SANS_BLACK, 40), fill=yel)
    d.text((30, 70), "THE WORLD IN ONE DAY · 30 STORIES · 6 CONTINENTS", font=F(SANS_B, 16), fill=ink)
    trio = [("F-16 DOWN NEAR HORMUZ", "Pilot rescued by drone boat; cause disputed", red),
            ("GAMBIA VOTES WITH MARBLES", "Barrow seeks third term; results Sunday night", yel),
            ("BITCOIN CRASHES TO $41,679", "Lowest since Jan 2024 as AI crypto fears spread", (74, 222, 128))]
    y = 108
    for head, lab, col in trio:
        d.rectangle([28, y, 36, y + 52], fill=col)
        d.text((48, y), head, font=F(NOTO_SANS_BLACK, 30), fill=ink)
        d.text((48, y + 38), lab, font=F(SANS, 14), fill=sub)
        y += 66
    pins = [s for s in STORIES if s["tier"] <= 2]
    draw_map(d, 28, y + 6, 968, 150, (75, 85, 99), red, (17, 17, 20), stories=pins, pin_r=9)
    y += 168
    rest = [s for s in STORIES if s["id"] not in (1, 3, 6)]
    cols_x = [28, 356, 684]; col_w = 312
    plan = [rest[0:9], rest[9:18], rest[18:27]]
    for ci, items in enumerate(plan):
        x = cols_x[ci]; yy = y
        for s in items:
            if s["tier"] <= 2:
                yy = story_block(d, s, x, yy, col_w, ink, sub, F(SANS_B, 14), F(SANS, 11),
                                 F(SANS_B, 9), 17, 14, num_bg=(60, 60, 66))
            else:
                yy = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", x, yy, F(SANS_B, 11), ink, col_w, 14, max_lines=2)
                yy = draw_wrapped(d, f"{s['src']} · {s['status']}", x, yy, F(SANS, 10), sub, col_w, 12, max_lines=1)
                yy += 3
            yy += 5
    d.line([(28, 982), (996, 982)], fill=yel, width=2)
    d.text((28, 990), DATE_CHECK, font=F(SANS_B, 11), fill=sub)
    return img

CANDIDATES = {"A": cand_a, "B": cand_b, "C": cand_c, "D": cand_d, "E": cand_e}

if __name__ == "__main__":
    for name, fn in CANDIDATES.items():
        img = fn()
        path = os.path.join(OUT, f"cand-{name}.png")
        img.save(path, optimize=True)
        print(name, path, os.path.getsize(path))

# ---------------------------------------------------------------- final page
# Refined winner: candidate C direction (illustrated broadsheet) with a
# square-cell map flanked by date-check and numbers boxes, nudged pins, and
# columns balanced by measured height so nothing overflows.

PIN_NUDGE = {2: (-9, -9), 7: (9, 9), 11: (10, -5), 12: (-10, 8), 4: (-11, 3),
             6: (0, 12), 1: (12, 9), 10: (14, -10), 13: (-9, -7), 5: (0, 7),
             14: (7, -7)}

def draw_map_final(d, x0, y0, w, stories, land_color, pin_color, pin_text):
    """Square-cell dotted map, grid rows 2..42. Returns map height."""
    row0, row1 = 2, 42
    cell = w / 100.0
    h = cell * (row1 - row0 + 1)
    for r in range(row0, row1 + 1):
        for a, b in LAND.get(r, []):
            for c in range(a, b + 1):
                x = x0 + c * cell
                y = y0 + (r - row0) * cell
                d.ellipse([x + 1, y + 1, x + cell - 1, y + cell - 1], fill=land_color)
    f = F(SANS_B, 11)
    for s in stories:
        px = x0 + (s["lon"] + 180.0) / 360.0 * w
        py = y0 + ((78.0 - s["lat"]) / 2.9 - row0) * cell
        dx, dy = PIN_NUDGE.get(s["id"], (0, 0))
        px += dx; py += dy
        r = 10
        d.ellipse([px - r, py - r, px + r, py + r], fill=pin_color,
                  outline=(255, 255, 255), width=1)
        t = str(s["id"]); tw = d.textlength(t, font=f)
        d.text((px - tw / 2, py - 6), t, font=f, fill=pin_text)
    return h

def measure_block(d, s, w, tier):
    """Height story_block will occupy, mirroring its layout math."""
    if tier == 1:
        hf, lf, mf, hl, ll = F(SERIF_B, 17), F(SERIF, 12), F(SANS_B, 10), 20, 15
    elif tier == 2:
        hf, lf, mf, hl, ll = F(SERIF_B, 14), F(SERIF, 11), F(SANS_B, 9), 17, 14
    else:
        hf, lf, mf, hl, ll = F(SANS_B, 11), F(SANS, 10), F(SANS_B, 9), 14, 12
    h = 24
    h += len(wrap(d, s["head"], hf, w)[:3]) * hl
    if s["label"]:
        h += 1 + len(wrap(d, s["label"], lf, w)[:4]) * ll
    h += 3 + mf.size + 8
    return h

def final_page():
    img = Image.new("RGB", (W, H), (250, 246, 236))
    d = ImageDraw.Draw(img)
    ink = (28, 25, 23); sub = (100, 92, 78); red = (185, 28, 28)
    # masthead
    t = "THE WORLD IN ONE DAY"
    f = F(NOTO_SERIF_BLACK, 48)
    d.text(((W - d.textlength(t, font=f)) / 2, 20), t, font=f, fill=ink)
    t2 = "Saturday 5 December 2026 · 30 stories · 6 continents · sources and status on every story"
    f2 = F(SANS_B, 15)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 80), t2, font=f2, fill=red)
    d.line([(28, 106), (996, 106)], fill=ink, width=3)
    # scene strip
    scenes = [("jet", "F-16 down, pilot rescued", (219, 234, 254)),
              ("marble", "Gambia votes with marbles", (220, 252, 231)),
              ("shield", "Riyadh defences hold", (219, 234, 254)),
              ("tunnel", "Fujian tunnel fire, 26 dead", (254, 226, 226)),
              ("virus", "Ebola tops 12,500 cases", (252, 231, 243)),
              ("rocket", "SpaceX launch due tonight", (237, 233, 254))]
    pw = 154
    for i, (kind, cap, bg) in enumerate(scenes):
        x = 28 + i * (pw + 9)
        d.rounded_rectangle([x, 118, x + pw, 242], radius=8, fill=bg, outline=(200, 190, 168))
        _scene(d, kind, x - 6, 120, pw, 84)
        draw_wrapped(d, cap, x + 8, 208, F(SANS_B, 11), ink, pw - 16, 14, max_lines=2)
    # map band: date check | map | numbers
    band_y = 256
    map_w = 560
    map_x = (W - map_w) // 2
    pins = [s for s in STORIES if s["tier"] <= 2]
    mh = draw_map_final(d, map_x, band_y, map_w, pins, (203, 186, 148), red, (255, 255, 255))
    # date check box (left)
    bx0, bx1 = 28, map_x - 16
    d.rounded_rectangle([bx0, band_y, bx1, band_y + mh], radius=8, outline=ink, width=2)
    d.text((bx0 + 12, band_y + 10), "DATE CHECK", font=F(SANS_B, 15), fill=red)
    lines = ["Saturday", "5 December 2026", "Day 339 of 2026", "20 days to Christmas", "",
             "Stories happened or were", "first reported today.", "Older items carry", "their date chip.", "",
             "Chips: DEVELOPING means", "still unfolding tonight."]
    ly = band_y + 36
    for ln in lines:
        d.text((bx0 + 12, ly), ln, font=F(SANS_B, 12) if ln in ("Saturday", "5 December 2026") else F(SANS, 11),
               fill=ink if ln in ("Saturday", "5 December 2026") else sub)
        ly += 17
    # numbers box (right)
    nx0, nx1 = map_x + map_w + 16, 996
    d.rounded_rectangle([nx0, band_y, nx1, band_y + mh], radius=8, outline=ink, width=2)
    d.text((nx0 + 12, band_y + 10), "THE DAY IN NUMBERS", font=F(SANS_B, 13), fill=red)
    nums = [("12,515", "Ebola cases, Africa CDC"), ("$41,679", "Bitcoin low since Jan 2024"),
            ("26", "dead in Fujian tunnel fire"), ("1.15M", "Gambian voters"),
            ("40°C", "Sydney heat and fire bans"), ("65 yrs", "since last US military execution"),
            ("−6,000", "US November payrolls")]
    ny = band_y + 38
    for n, lab in nums:
        d.text((nx0 + 12, ny), n, font=F(SANS_B, 14), fill=ink)
        d.text((nx0 + 12, ny + 16), lab, font=F(SANS, 10), fill=sub)
        ny += 30
    d.text((map_x, band_y + mh + 4), "Pins mark the sixteen lead stories; numbers match the columns below.",
           font=F(SERIF_I, 11), fill=sub)
    # columns balanced by measured height
    cols_x = [28, 356, 684]; col_w = 312
    top = band_y + mh + 24
    bottom = 970
    leads = [s for s in STORIES if s["tier"] == 1]
    second = [s for s in STORIES if s["tier"] == 2]
    minor = [s for s in STORIES if s["tier"] == 3]
    # fixed editorial plan, heights verified below
    plan = [leads[0:2] + second[0:3] + minor[0:5],
            leads[2:4] + second[3:7] + minor[5:10],
            leads[4:6] + second[7:10] + minor[10:14]]
    for ci, items in enumerate(plan):
        x = cols_x[ci]; y = top
        if ci > 0:
            d.line([(x - 16, top), (x - 16, bottom)], fill=(215, 205, 180), width=1)
        for s in items:
            if s["tier"] == 1:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 17), F(SERIF, 12),
                                F(SANS_B, 10), 20, 15, num_bg=red)
            elif s["tier"] == 2:
                y = story_block(d, s, x, y, col_w, ink, sub, F(SERIF_B, 14), F(SERIF, 11),
                                F(SANS_B, 9), 17, 14, num_bg=(70, 60, 45))
            else:
                y = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", x, y, F(SANS_B, 11), ink, col_w, 14, max_lines=2)
                y = draw_wrapped(d, f"{s['src']} · {s['status']}", x, y, F(SANS, 10), sub, col_w, 12, max_lines=1)
                y += 2
            y += 5
        print(f"column {ci + 1} ends at y={y} (limit {bottom})")
        assert y <= bottom + 6, f"column {ci + 1} overflows: {y}"
    d.line([(28, 980), (996, 980)], fill=ink, width=2)
    d.text((28, 988), "Sources: Reuters · AP · AFP · IAEA · Africa CDC · BLS · OCHA · UEFA · UKMTO · SPC",
           font=F(SANS_B, 11), fill=sub)
    return img

if __name__ == "__main__" and os.environ.get("FINAL"):
    img = final_page()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "work", "final-v1.png")
    img.save(path, optimize=True)
    print("final-v1", path, os.path.getsize(path))

# ---------------------------------------------------------------- final v2
def _lead_block(d, s, x, y, w, ink, sub, red):
    d.ellipse([x, y, x + 17, y + 17], fill=red)
    fnum = F(SANS_B, 10)
    t = str(s["id"]); tw = d.textlength(t, font=fnum)
    d.text((x + 8.5 - tw / 2, y + 3), t, font=fnum, fill=(255, 255, 255))
    d.text((x + 23, y + 3), s["region"], font=F(SANS_B, 10), fill=sub)
    y += 21
    y = draw_wrapped(d, s["head"], x, y, F(SERIF_B, 17), ink, w, 18, max_lines=2)
    y = draw_wrapped(d, s["label"], x, y + 1, F(SERIF, 12), sub, w, 13, max_lines=3)
    y += 3
    cx = chip(d, x, y, s["status"], F(SANS_B, 10), status_color(s["status"]), (255, 255, 255))
    d.text((cx + 8, y + 2), s["src"], font=F(SANS_B, 10), fill=sub)
    return y + 18

def _second_block(d, s, x, y, w, ink, sub):
    d.ellipse([x, y, x + 15, y + 15], fill=(70, 60, 45))
    fnum = F(SANS_B, 9)
    t = str(s["id"]); tw = d.textlength(t, font=fnum)
    d.text((x + 7.5 - tw / 2, y + 2), t, font=fnum, fill=(255, 255, 255))
    meta = F(SANS_B, 9)
    mx = x + 20
    d.text((mx, y + 3), s["region"] + "  ·  ", font=meta, fill=sub)
    mx += d.textlength(s["region"] + "  ·  ", font=meta)
    d.text((mx, y + 3), s["status"], font=meta, fill=status_color(s["status"]))
    mx += d.textlength(s["status"], font=meta)
    d.text((mx, y + 3), "  ·  " + s["src"], font=meta, fill=sub)
    y += 18
    y = draw_wrapped(d, s["head"], x, y, F(SERIF_B, 14), ink, w, 17, max_lines=2)
    y = draw_wrapped(d, s["label"], x, y, F(SERIF, 11), sub, w, 14, max_lines=2)
    return y + 2

def _minor_block(d, s, x, y, w, ink, sub):
    y = draw_wrapped(d, f"{s['id']:02d}  {s['head']}", x, y, F(SANS_B, 11), ink, w, 13, max_lines=2)
    y = draw_wrapped(d, f"{s['src']} · {s['status']}", x, y, F(SANS, 10), sub, w, 11, max_lines=1)
    return y + 2

def final_page2():
    img = Image.new("RGB", (W, H), (250, 246, 236))
    d = ImageDraw.Draw(img)
    ink = (28, 25, 23); sub = (100, 92, 78); red = (185, 28, 28)
    # masthead
    t = "THE WORLD IN ONE DAY"
    f = F(NOTO_SERIF_BLACK, 46)
    d.text(((W - d.textlength(t, font=f)) / 2, 14), t, font=f, fill=ink)
    t2 = "Saturday 5 December 2026 · 30 stories · 6 continents · sources and status on every story"
    f2 = F(SANS_B, 15)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 70), t2, font=f2, fill=red)
    d.line([(28, 96), (996, 96)], fill=ink, width=3)
    # scene strip
    scenes = [("jet", "F-16 down, pilot rescued", (219, 234, 254)),
              ("marble", "Gambia votes with marbles", (220, 252, 231)),
              ("shield", "Riyadh defences hold", (219, 234, 254)),
              ("tunnel", "Fujian tunnel fire, 26 dead", (254, 226, 226)),
              ("virus", "Ebola tops 12,500 cases", (252, 231, 243)),
              ("rocket", "SpaceX launch due tonight", (237, 233, 254))]
    pw = 154
    for i, (kind, cap, bg) in enumerate(scenes):
        x = 28 + i * (pw + 9)
        d.rounded_rectangle([x, 106, x + pw, 230], radius=8, fill=bg, outline=(200, 190, 168))
        tmp = Image.new("RGB", (160, 124), bg)
        td = ImageDraw.Draw(tmp)
        _scene(td, kind, 0, 0, 160, 124)
        icon = tmp.crop((0, 8, 160, 108)).resize((142, 89))
        img.paste(icon, (x + 6, 110))
        draw_wrapped(d, cap, x + 8, 202, F(SANS_B, 11), ink, pw - 16, 13, max_lines=2)
    # map band
    band_y = 234
    map_w = 460
    map_x = (W - map_w) // 2
    pins = [s for s in STORIES if s["tier"] <= 2]
    mh = draw_map_final(d, map_x, band_y, map_w, pins, (203, 186, 148), red, (255, 255, 255))
    # date check box
    bx0, bx1 = 28, map_x - 16
    d.rounded_rectangle([bx0, band_y, bx1, band_y + mh], radius=8, outline=ink, width=2)
    d.text((bx0 + 12, band_y + 9), "DATE CHECK", font=F(SANS_B, 15), fill=red)
    ly = band_y + 34
    d.text((bx0 + 12, ly), "Saturday 5 December 2026", font=F(SANS_B, 12), fill=ink); ly += 18
    for ln in ["Day 339 of 2026", "20 days to Christmas"]:
        d.text((bx0 + 12, ly), ln, font=F(SANS, 11), fill=sub); ly += 16
    ly += 4
    ly = draw_wrapped(d, "Stories happened or were first reported today. Older items carry their date chip.",
                      bx0 + 12, ly, F(SANS, 11), sub, bx1 - bx0 - 24, 14, max_lines=4)
    ly += 4
    ly = draw_wrapped(d, "DEVELOPING means still unfolding tonight.",
                      bx0 + 12, ly, F(SANS, 11), sub, bx1 - bx0 - 24, 14, max_lines=2)
    ly += 4
    ly = draw_wrapped(d, "Tolls are as reported tonight and may rise.",
                      bx0 + 12, ly, F(SANS, 11), sub, bx1 - bx0 - 24, 14, max_lines=2)
    # numbers box
    nx0, nx1 = map_x + map_w + 16, 996
    d.rounded_rectangle([nx0, band_y, nx1, band_y + mh], radius=8, outline=ink, width=2)
    d.text((nx0 + 12, band_y + 9), "THE DAY IN NUMBERS", font=F(SANS_B, 13), fill=red)
    nums = [("12,515", "Ebola cases (Africa CDC)"), ("$41,679", "Bitcoin low since Jan 2024"),
            ("26", "dead in Fujian tunnel fire"), ("1.15M", "Gambian voters"),
            ("40°C", "Sydney heat and fire bans"), ("65 yrs", "since last US military execution")]
    ny = band_y + 36
    for n, lab in nums:
        d.text((nx0 + 12, ny), n, font=F(SANS_B, 14), fill=ink)
        draw_wrapped(d, lab, nx0 + 86, ny + 2, F(SANS, 10), sub, nx1 - nx0 - 98, 12, max_lines=2)
        ny += 26
    d.text((map_x, band_y + mh + 4), "Pins mark the sixteen lead stories; numbers match the columns below.",
           font=F(SERIF_I, 11), fill=sub)
    # columns
    cols_x = [28, 356, 684]; col_w = 312
    top = band_y + mh + 22
    bottom = 972
    by_id = {s["id"]: s for s in STORIES}
    plan_ids = [[1, 2, 7, 8, 17, 18, 19, 20, 21, 22, 25],
                [3, 4, 9, 10, 11, 12, 23, 24, 26],
                [5, 6, 13, 14, 15, 16, 27, 28, 29, 30]]
    for ci, ids in enumerate(plan_ids):
        x = cols_x[ci]; y = top
        if ci > 0:
            d.line([(x - 16, top), (x - 16, bottom)], fill=(215, 205, 180), width=1)
        for sid in ids:
            s = by_id[sid]
            if s["tier"] == 1:
                y = _lead_block(d, s, x, y, col_w, ink, sub, red)
            elif s["tier"] == 2:
                y = _second_block(d, s, x, y, col_w, ink, sub)
            else:
                y = _minor_block(d, s, x, y, col_w, ink, sub)
            y += 3
        print(f"column {ci + 1} ends at y={y:.0f} (limit {bottom})")
        assert y <= bottom + 4, f"column {ci + 1} overflows: {y}"
    d.line([(28, 980), (996, 980)], fill=ink, width=2)
    d.text((28, 988), "Sources: Reuters · AP · AFP · IAEA · Africa CDC · BLS · OCHA · UEFA · UKMTO · SPC",
           font=F(SANS_B, 11), fill=sub)
    return img

if __name__ == "__main__" and os.environ.get("FINAL2"):
    img = final_page2()
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.png")
    img.save(path, optimize=True)
    print("entry", path, os.path.getsize(path))
    thumb = img.resize((300, 300))
    tpath = os.path.join(here, "work", "thumb300.png")
    thumb.save(tpath, optimize=True)
    print("thumb", tpath, os.path.getsize(tpath))
