#!/usr/bin/env python3
"""Revision r2 builder for news-image-20261205.

Architecture follows the live top-10 pattern (see ../study-top10-r2.md):
navy masthead with giant date, UTC strip, numbers strip, 3 hero cards +
8 cards with drawn scenes and WHY IT MATTERS, map + briefs, DATE CHECK
excluded footer. All stories dated Saturday 5 December 2026 and verified
(see verified-stories-r2.md + the original sources-notes).

Renders 5 candidates to work/candidates-r2/, then the refined winner to
../entry.png. Deterministic: same inputs, same bytes.
"""
from PIL import Image, ImageDraw, ImageFont
import os, math

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "candidates-r2")
os.makedirs(OUT, exist_ok=True)

FD = "/usr/share/fonts/truetype"
SERIF_B = f"{FD}/liberation/LiberationSerif-Bold.ttf"
SERIF = f"{FD}/liberation/LiberationSerif-Regular.ttf"
SERIF_I = f"{FD}/liberation/LiberationSerif-Italic.ttf"
SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"
NOTO_SERIF_BLACK = f"{FD}/noto/NotoSerif-Black.ttf"
NOTO_SANS_BLACK = f"{FD}/noto/NotoSans-Black.ttf"

def F(p, s):
    return ImageFont.truetype(p, s)

INK = (28, 25, 18)
SUB = (96, 88, 72)
PAPER = (247, 243, 232)
NAVY = (13, 27, 52)
MAROON = (74, 18, 32)
RED = (190, 30, 30)
GOLD = (201, 162, 39)
CARD_BG = (255, 253, 247)
CARD_LINE = (205, 195, 170)
WHY_BG = (250, 243, 226)

def status_color(st):
    return {
        "CONFIRMED": (27, 120, 60),
        "OFFICIAL": (29, 78, 216),
        "TODAY": (124, 58, 237),
        "CLAIM": (180, 83, 9),
        "REPORTED": (194, 65, 12),
        "DATA": (8, 145, 178),
    }.get(st, (90, 90, 90))

# ---------------------------------------------------------------- stories
# id, region, headline, summary, why, sources, status, scene key, lon, lat
CARDS = [
    dict(id=1, region="THE GAMBIA · ELECTION", head="Gambians vote by marble as Barrow seeks a third term",
         summ="1.15 million voters choose among seven candidates at 1,773 stations; polls 08:00–17:00 GMT, results due Sunday night.",
         why="Only the second vote since Jammeh's 2017 ouster — a live test of West African term limits.",
         src="REUTERS · AP · AFP", status="TODAY", scene="gambia", lon=-15.5, lat=13.4, tag="1.15M VOTERS"),
    dict(id=2, region="UKRAINE · WAR & ENERGY", head="Russian barrage hits Kyiv and the Kaniv dam; power cut all day",
         summ="Ukraine says 25 cruise missiles downed, 123 drones launched; strikes hit Kyiv and Kaniv, at least 12 killed. Ukrenergo cuts power round the clock.",
         why="The grid, not the front, decides how Ukrainians live this winter; Kyiv renews its Patriot appeal.",
         src="REUTERS · UKRENERGO", status="CONFIRMED", scene="ukraine", lon=30.5, lat=50.4, tag="148+ INBOUND"),
    dict(id=3, region="PAKISTAN · BALOCHISTAN", head="Militants storm Reko Diq mine camp, take hostages",
         summ="BLF fighters stormed Barrick's copper-gold camp in Chagai: five killed, 950+ brought to safety, about two dozen still held.",
         why="One of the world's largest undeveloped copper deposits, hit at the heart of the Baloch insurgency.",
         src="REUTERS · BBC", status="CONFIRMED", scene="reko", lon=61.6, lat=29.1, tag="5 DEAD · ~24 HELD"),
    dict(id=4, region="STRAIT OF HORMUZ · US–IRAN", head="Drone boat rescues downed F-16 pilot",
         summ="Jet fell near Hormuz Friday; CENTCOM confirmed Saturday's rescue. Cause disputed: SAM or friendly fire.",
         why="A second US jet lost in the Iran war raises the stakes at Doha.",
         src="CENTCOM · CBS · REUTERS", status="CLAIM", scene="f16", lon=56.5, lat=26.5, tag="PILOT SAFE"),
    dict(id=5, region="CHINA · FUJIAN", head="Tunnel truck fire kills 26 in Fujian",
         summ="A burning truck trapped a bus of about 40 in Fuding's Jikeng tunnel. Driver detained.",
         why="The bus behind the truck could not turn back — 22 died at the scene, four in hospital.",
         src="REUTERS · AFP · CCTV", status="CONFIRMED", scene="fujian", lon=120.2, lat=27.3, tag="26 DEAD"),
    dict(id=6, region="SAUDI ARABIA · DEFENCE", head="Houthi missile and drone downed over Riyadh",
         summ="Defences downed a missile and drone aimed at Riyadh early Saturday; Farasan pier hit. Third night running.",
         why="The Iran war's spillover reaches the Saudi capital again.",
         src="SPA · REUTERS", status="CONFIRMED", scene="riyadh", lon=46.7, lat=24.6, tag="3RD NIGHT"),
    dict(id=7, region="UNITED STATES · JUSTICE", head="Fort Hood gunman faces firing squad at 1 p.m.",
         summ="Supreme Court refused a halt Friday; Hasan faces a firing squad for the 2009 shooting that killed 13.",
         why="First US court-martial execution since 1961, before some 70 witnesses.",
         src="AP", status="TODAY", scene="forthood", lon=-97.8, lat=31.1, tag="FIRST IN 65 YRS"),
    dict(id=8, region="MARKETS · CRYPTO", head="Bitcoin crash deepens to about $41,500",
         summ="Bitcoin fell to $41,679 early Saturday, down about 20% in 24 hours on AI-encryption fears.",
         why="Google and Mozilla are ditching P-256; the coin is 65% below its October 2025 record.",
         src="REUTERS · COINBASE DATA", status="DATA", scene="bitcoin", lon=-74.0, lat=40.7, tag="$41,679 · −20%"),
    dict(id=9, region="QATAR · DOHA FORUM", head="MI6 chief warns AI risks could be catastrophic",
         summ="Opening the Doha Forum, MI6's chief urged West–China AI cooperation and pre-release testing.",
         why="The forum's theme is 'Redefining Global Trust' — intelligence chiefs now headline it.",
         src="REUTERS · QNA", status="CONFIRMED", scene="doha", lon=51.5, lat=25.3, tag="24TH DOHA"),
    dict(id=10, region="GAZA · HUMANITARIAN", head="Storms flood 12 Gaza camps; WHO warns of meningitis",
         summ="Storms flooded 12 camps, hitting 4,000+ people; WHO warns of meningitis as fuel runs short.",
         why="570 meningitis cases logged; flooded tents drive the outbreak risk.",
         src="WHO · AL JAZEERA", status="CONFIRMED", scene="gaza", lon=34.3, lat=31.4, tag="12 CAMPS FLOODED"),
    dict(id=11, region="AUSTRALIA · WEATHER", head="Total fire bans grip Sydney in 40°C heat",
         summ="Sydney peaked above 40°C; total fire bans cover the city and Blue Mountains.",
         why="Libraries opened as cooling hubs while the south-east sweltered.",
         src="REUTERS · AFP", status="CONFIRMED", scene="sydney", lon=151.2, lat=-33.9, tag="40°C · FIRE BAN"),
]

BRIEFS = [
    ("INDIA", "SpiceJet halts scheduled flights for six days", "REUTERS"),
    ("VENEZUELA", "González and Machado rally at Coromoto", "EFE · AP"),
    ("UKRAINE", "IAEA truce lets Zaporizhzhia repair 330 kV line", "IAEA"),
    ("EUROPE", "Eight deciders settle 2027 Women's World Cup places", "UEFA"),
    ("SPACE", "SpaceX due to launch NROL-132 tonight", "LAUNCH LIB."),
    ("CONGO", "Ebola tops 12,500 cases; Nigeria nears all-clear", "AFRICA CDC"),
    ("UAE", "Tanker hit off Fujairah; fire put out, crew safe", "UKMTO"),
    ("INDIA", "Putin–Modi Delhi pacts reported Saturday", "REUTERS"),
    ("F1 · ABU DHABI", "Hadjar takes maiden pole", "F1.COM"),
    ("AUSTRALIA", "Sixers win WBBL final off the last over", "ESPN"),
    ("ENGLAND", "Chelsea beat Liverpool 3–0 at Stamford Bridge", "EPL"),
    ("CHESS", "Sindarov leads Gukesh 5½–3½; Geneva rests", "FIDE"),
    ("PACIFIC", "M6.4 quake east of Fiji; no damage reported", "USGS"),
    ("S. AFRICA", "Winkelspruit lighthouse collapses; 4–6 m waves", "SAWS"),
    ("S. KOREA", "Rare winter downpour: 120 mm+ forecast", "KMA"),
    ("FAITH", "Hanukkah second-night candles at sundown", "HEBCAL"),
]

NUMBERS = [
    ("1.15M", "Gambian voters,\n7 on the ballot", 1),
    ("148+", "drones + missiles\nfired at Ukraine", 2),
    ("26", "dead in the Fujian\ntunnel fire", 5),
    ("~24", "still held at the\nReko Diq mine", 3),
    ("65 yrs", "since the last US\nmilitary execution", 7),
    ("40°C", "Sydney heat and\ntotal fire bans", 11),
]

UTC_STRIP = "00:29 Riyadh missile downed · 04:56 tanker hit off Fujairah · 08:00 Gambia polls open · 12:30 Chelsea–Liverpool · 17:00 Gambia polls close · 19:00 Fort Hood (1 p.m. CT) · 19:48 SpaceX NROL-132"

EXCLUDED = "US payrolls −6,000 (4 Dec) · Bolton jailed (4 Dec) · Yoon cut to 23 yrs (4 Dec) · Cuba leaflets (4 Dec) · Sarov blast (3–4 Dec) · Tunisia boat (4 Dec) · Huang transcript (4 Dec)"

# ---------------------------------------------------------------- map data
LAND = {
    0: [(8, 18), (33, 40), (60, 99)], 1: [(5, 22), (32, 42), (55, 99)],
    2: [(3, 26), (31, 43), (50, 99)], 3: [(3, 30), (30, 43), (48, 99)],
    4: [(3, 32), (33, 41), (48, 99)], 5: [(4, 33), (34, 40), (40, 42), (47, 99)],
    6: [(5, 33), (48, 98)], 7: [(6, 33), (46, 97)], 8: [(7, 32), (46, 48), (49, 96)],
    9: [(8, 31), (46, 95)], 10: [(9, 31), (46, 94)], 11: [(10, 31), (45, 93)],
    12: [(11, 31), (45, 92)], 13: [(12, 30), (45, 91)], 14: [(13, 29), (44, 63), (63, 90)],
    15: [(14, 28), (43, 89)], 16: [(15, 27), (42, 88)], 17: [(16, 26), (42, 87)],
    18: [(17, 26), (43, 62), (63, 86)], 19: [(18, 25), (43, 62), (64, 85)],
    20: [(19, 25), (43, 61), (66, 84)], 21: [(20, 25), (43, 60), (68, 73), (75, 82)],
    22: [(21, 25), (27, 35), (43, 63), (69, 72), (75, 82)],
    23: [(22, 24), (27, 36), (43, 62), (70, 72), (75, 82)],
    24: [(27, 37), (44, 61), (71, 72), (76, 82)],
    25: [(27, 38), (44, 60), (76, 82), (85, 89)],
    26: [(27, 39), (45, 60), (77, 82), (85, 89)],
    27: [(27, 39), (46, 60), (78, 82), (86, 89)],
    28: [(27, 40), (47, 60), (81, 93)], 29: [(27, 40), (48, 60), (81, 93)],
    30: [(27, 40), (49, 60), (81, 93)], 31: [(28, 39), (50, 60), (82, 93)],
    32: [(28, 38), (51, 60), (82, 92)], 33: [(28, 37), (52, 59), (83, 92)],
    34: [(29, 36), (53, 59), (84, 91)], 35: [(29, 35), (54, 58), (85, 90), (96, 97)],
    36: [(29, 34), (55, 57), (86, 89), (96, 97)], 37: [(29, 33), (96, 97)],
    38: [(29, 32), (95, 96)], 39: [(29, 31), (95, 96)], 40: [(29, 31)], 41: [(29, 30)], 42: [(29, 30)],
}

def lonlat_xy(lon, lat, x0, y0, w, h):
    return x0 + (lon + 180.0) / 360.0 * w, y0 + (78.0 - lat) / 133.0 * h

def draw_map(d, x0, y0, w, h, cards):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 233, 240))
    cw, ch = w / 100.0, h / 46.0
    for r, spans in LAND.items():
        for a, b in spans:
            for c in range(a, b + 1):
                x, y = x0 + c * cw, y0 + r * ch
                d.rectangle([x, y, x + cw + 0.6, y + ch + 0.6], fill=(178, 168, 140))
    f = F(SANS_B, 10)
    placed = []
    for s in cards:
        x, y = lonlat_xy(s["lon"], s["lat"], x0, y0, w, h)
        # nudge overlapping pins apart deterministically
        for _ in range(6):
            clash = [p for p in placed if abs(p[0] - x) < 17 and abs(p[1] - y) < 17]
            if not clash:
                break
            x += 9; y += 7
        placed.append((x, y))
        r = 9
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=1)
        t = str(s["id"])
        d.text((x - d.textlength(t, font=f) / 2, y - 6), t, font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------- helpers
def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for w_ in text.split():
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

def chip(d, x, y, text, font, bg):
    tw = d.textlength(text, font=font)
    d.rounded_rectangle([x, y, x + tw + 12, y + font.size + 5], radius=4, fill=bg)
    d.text((x + 6, y + 2), text, font=font, fill=(255, 255, 255))
    return x + tw + 12

def num_badge(d, x, y, n, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 13)
    t = str(n)
    d.text((x + r - d.textlength(t, font=f) / 2, y + r - 8), t, font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------- scenes
def scene(d, key, x, y, w, h):
    """Draw a specific editorial scene strip inside (x,y,w,h)."""
    if key == "gambia":
        d.rectangle([x, y, x + w, y + h], fill=(250, 246, 235))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(226, 216, 190))
        cols = [(27, 120, 60), (201, 162, 39), (190, 30, 30)]
        for i, c in enumerate(cols):
            cx = x + 22 + i * (w // 3)
            d.rounded_rectangle([cx, y + 18, cx + 42, y + h - 12], radius=5, fill=c)
            d.rectangle([cx + 8, y + 24, cx + 34, y + 44], fill=(255, 255, 255))
            d.ellipse([cx + 16, y + 27, cx + 26, y + 37], fill=(70, 58, 44))
            d.rectangle([cx + 12, y + 39, cx + 30, y + 42], fill=(160, 150, 130))
            d.line([(cx + 10, y + 18), (cx + 32, y + 18)], fill=(30, 26, 20), width=3)
        d.ellipse([x + 22 + (w // 3) + 16, y + 4, x + 22 + (w // 3) + 26, y + 14], fill=(245, 245, 245), outline=(120, 110, 90), width=1)
        for i in range(4):
            px = x + w - 66 + i * 15
            d.ellipse([px, y + h - 30, px + 9, y + h - 21], fill=(40, 36, 30))
            d.rectangle([px + 1, y + h - 21, px + 8, y + h - 12], fill=(40, 36, 30))
    elif key == "ukraine":
        d.rectangle([x, y, x + w, y + h], fill=(16, 26, 48))
        # dam
        d.rectangle([x + 8, y + h - 30, x + w - 8, y + h - 12], fill=(150, 160, 175))
        for i in range(7):
            px = x + 16 + i * ((w - 32) // 6)
            d.rectangle([px, y + h - 30, px + 8, y + h - 12], fill=(110, 120, 140))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 80, 130))
        # dark city, few lit windows
        for i in range(5):
            bx = x + 14 + i * (w // 5)
            d.rectangle([bx, y + 18, bx + 26, y + h - 30], fill=(28, 40, 66))
            d.rectangle([bx + 5, y + 26, bx + 10, y + 31], fill=(240, 200, 90))
        # pylon silhouette (power cuts)
        px = x + w // 2 - 8
        d.line([(px - 12, y + h - 30), (px, y + 12)], fill=(200, 205, 215), width=3)
        d.line([(px + 12, y + h - 30), (px, y + 12)], fill=(200, 205, 215), width=3)
        d.line([(px - 16, y + 18), (px + 16, y + 18)], fill=(200, 205, 215), width=3)
        d.line([(px - 9, y + h - 40), (px + 9, y + h - 40)], fill=(200, 205, 215), width=2)
        # missile arc + burst
        d.arc([x + w - 90, y - 10, x + w - 6, y + 50], start=200, end=320, fill=(240, 220, 160), width=3)
        cx, cy = x + w - 30, y + 18
        for a in range(0, 360, 45):
            d.line([(cx, cy), (cx + 13 * math.cos(math.radians(a)), cy + 13 * math.sin(math.radians(a)))], fill=(245, 180, 60), width=3)
    elif key == "reko":
        d.rectangle([x, y, x + w, y + h], fill=(238, 224, 198))
        d.polygon([(x, y + h), (x + w * 0.35, y + 10), (x + w * 0.6, y + h)], fill=(150, 120, 90))
        d.polygon([(x + w * 0.4, y + h), (x + w * 0.72, y + 16), (x + w, y + h)], fill=(120, 96, 72))
        # headframe
        hx = x + w // 2
        d.line([(hx - 16, y + h - 8), (hx, y + 14)], fill=(60, 50, 40), width=4)
        d.line([(hx + 16, y + h - 8), (hx, y + 14)], fill=(60, 50, 40), width=4)
        d.line([(hx - 10, y + h - 22), (hx + 10, y + h - 22)], fill=(60, 50, 40), width=3)
        d.ellipse([hx - 5, y + 10, hx + 5, y + 20], fill=(60, 50, 40))
        for i in range(3):
            tx = x + 16 + i * 34
            d.polygon([(tx, y + h - 8), (tx + 12, y + h - 24), (tx + 24, y + h - 8)], fill=(200, 180, 140), outline=(120, 100, 70))
    elif key == "f16":
        d.rectangle([x, y, x + w, y + h], fill=(14, 24, 48))
        d.ellipse([x + w - 34, y + 6, x + w - 16, y + 24], fill=(245, 230, 170))
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(24, 70, 120))
        for i in range(6):
            wx = x + 10 + i * (w // 6)
            d.arc([wx, y + h - 14, wx + 22, y + h - 4], start=180, end=360, fill=(140, 190, 230), width=2)
        # jet silhouette
        jx, jy = x + w // 3, y + 16
        d.polygon([(jx - 26, jy + 6), (jx + 4, jy - 2), (jx + 26, jy + 2), (jx + 8, jy + 8), (jx - 8, jy + 12)], fill=(200, 210, 225))
        d.polygon([(jx - 4, jy + 6), (jx - 14, jy + 16), (jx + 2, jy + 12)], fill=(200, 210, 225))
        # drone boat
        bx = x + w // 2
        d.polygon([(bx - 20, y + h - 16), (bx + 20, y + h - 16), (bx + 12, y + h - 8), (bx - 12, y + h - 8)], fill=(220, 220, 220))
        d.rectangle([bx - 3, y + h - 24, bx + 3, y + h - 16], fill=(220, 220, 220))
        d.ellipse([bx - 4, y + h - 28, bx + 4, y + h - 20], fill=RED)
        # parachute
        d.arc([bx - 12, y + 8, bx + 12, y + 28], start=180, end=360, fill=(245, 180, 60), width=3)
        d.line([(bx, y + 18), (bx, y + h - 26)], fill=(245, 180, 60), width=2)
    elif key == "fujian":
        d.rectangle([x, y, x + w, y + h], fill=(60, 62, 66))
        d.pieslice([x + 14, y + 4, x + w - 14, y + h + 30], start=180, end=360, fill=(20, 20, 22))
        d.rectangle([x + 14, y + h // 2, x + w - 14, y + h], fill=(20, 20, 22))
        # flames
        fx = x + w // 2
        for dx, fh, c in [(-16, 26, (220, 90, 20)), (0, 36, (240, 140, 30)), (16, 24, (250, 190, 60))]:
            d.polygon([(fx + dx - 9, y + h - 8), (fx + dx, y + h - 8 - fh), (fx + dx + 9, y + h - 8)], fill=c)
        # bus silhouette left
        d.rounded_rectangle([x + 18, y + h - 26, x + 58, y + h - 10], radius=3, fill=(150, 160, 175))
        for i in range(3):
            d.rectangle([x + 23 + i * 12, y + h - 23, x + 31 + i * 12, y + h - 17], fill=(30, 34, 44))
    elif key == "riyadh":
        d.rectangle([x, y, x + w, y + h], fill=(12, 20, 44))
        for i in range(6):
            bx = x + 10 + i * (w // 6)
            bh = 22 + (i * 7) % 20
            d.rectangle([bx, y + h - bh, bx + 22, y + h], fill=(30, 44, 74))
            d.rectangle([bx + 4, y + h - bh + 5, bx + 9, y + h - bh + 10], fill=(245, 210, 110))
            d.rectangle([bx + 13, y + h - bh + 12, bx + 18, y + h - bh + 17], fill=(245, 210, 110))
        d.arc([x + 8, y - 16, x + w - 30, y + 44], start=210, end=330, fill=(240, 220, 160), width=3)
        cx, cy = x + w - 42, y + 16
        for a in range(0, 360, 40):
            d.line([(cx, cy), (cx + 12 * math.cos(math.radians(a)), cy + 12 * math.sin(math.radians(a)))], fill=(245, 180, 60), width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 240, 200))
    elif key == "forthood":
        d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224))
        # courthouse
        cx = x + w // 2
        d.polygon([(cx - 52, y + 22), (cx, y + 8), (cx + 52, y + 22)], fill=(120, 110, 92))
        for i in range(4):
            px = cx - 42 + i * 24
            d.rectangle([px, y + 24, px + 8, y + h - 16], fill=(170, 160, 140))
        d.rectangle([cx - 56, y + h - 16, cx + 56, y + h - 10], fill=(120, 110, 92))
        # clock
        d.ellipse([cx - 9, y + 26, cx + 9, y + 44], fill=(255, 255, 255), outline=(90, 80, 64), width=2)
        d.line([(cx, y + 35), (cx, y + 29)], fill=INK, width=2)
        d.line([(cx, y + 35), (cx + 5, y + 38)], fill=INK, width=2)
        d.rectangle([x + 8, y + 8, x + 44, y + 20], fill=(30, 60, 130))
        d.rectangle([x + 8, y + 8, x + 20, y + 14], fill=(255, 255, 255))
        d.rectangle([x + w - 44, y + 8, x + w - 8, y + 20], fill=(190, 30, 30))
        d.rectangle([x + w - 44, y + 14, x + w - 8, y + 20], fill=(255, 255, 255))
    elif key == "bitcoin":
        d.rectangle([x, y, x + w, y + h], fill=(22, 22, 30))
        # falling chart
        pts = [(x + 10, y + 12), (x + w * 0.3, y + 18), (x + w * 0.5, y + 12), (x + w * 0.7, y + h - 22), (x + w - 12, y + h - 12)]
        d.line(pts, fill=(240, 80, 60), width=4)
        d.polygon([(x + w - 12, y + h - 12), (x + w - 24, y + h - 14), (x + w - 16, y + h - 24)], fill=(240, 80, 60))
        for i in range(4):
            gx = x + 12 + i * (w // 4)
            d.line([(gx, y + 6), (gx, y + h - 6)], fill=(52, 52, 64), width=1)
        # coin
        cx, cy = x + w - 34, y + 20
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(245, 180, 40), outline=(180, 130, 20), width=2)
        f = F(SANS_B, 16)
        d.text((cx - d.textlength("B", font=f) / 2, cy - 9), "B", font=f, fill=(120, 80, 10))
    elif key == "doha":
        d.rectangle([x, y, x + w, y + h], fill=(245, 238, 220))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(210, 198, 168))
        cx = x + w // 2
        d.pieslice([cx - 30, y + 2, cx + 30, y + 42], start=180, end=360, fill=(150, 130, 95))
        d.rectangle([cx - 3, y + 0, cx + 3, y + 8], fill=(150, 130, 95))
        d.rectangle([cx - 46, y + 22, cx + 46, y + h - 12], fill=(190, 172, 135))
        for i in range(5):
            px = cx - 38 + i * 17
            d.rectangle([px, y + 28, px + 8, y + h - 16], fill=(120, 105, 78))
        # warning chip sign
        d.rounded_rectangle([x + 10, y + 8, x + 52, y + 30], radius=3, fill=(30, 34, 44))
        d.polygon([(x + 31, y + 12), (x + 24, y + 26), (x + 38, y + 26)], fill=(245, 180, 40))
        d.text((x + 29, y + 18), "!", font=F(SANS_B, 11), fill=(30, 34, 44))
    elif key == "gaza":
        d.rectangle([x, y, x + w, y + h], fill=(170, 185, 205))
        for i in range(10):
            rx = x + 8 + i * (w // 10)
            d.line([(rx, y + 4), (rx - 5, y + 18)], fill=(220, 232, 245), width=2)
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(70, 110, 160))
        for i in range(4):
            tx = x + 14 + i * ((w - 28) // 4)
            d.polygon([(tx, y + h - 14), (tx + 16, y + h - 34), (tx + 32, y + h - 14)], fill=(225, 218, 200), outline=(120, 115, 100))
        for i in range(5):
            wx = x + 10 + i * (w // 5)
            d.arc([wx, y + h - 12, wx + 24, y + h - 4], start=180, end=360, fill=(190, 220, 245), width=2)
    elif key == "sydney":
        d.rectangle([x, y, x + w, y + h], fill=(250, 225, 180))
        d.ellipse([x + 14, y + 6, x + 44, y + 36], fill=(245, 170, 40))
        for a in range(0, 360, 30):
            cx, cy = x + 29, y + 21
            d.line([(cx + 17 * math.cos(math.radians(a)), cy + 17 * math.sin(math.radians(a))),
                    (cx + 23 * math.cos(math.radians(a)), cy + 23 * math.sin(math.radians(a)))], fill=(245, 170, 40), width=3)
        # thermometer
        tx = x + w - 34
        d.rounded_rectangle([tx, y + 6, tx + 10, y + h - 18], radius=5, fill=(255, 255, 255), outline=(120, 110, 90))
        d.rectangle([tx + 3, y + 14, tx + 7, y + h - 20], fill=RED)
        d.ellipse([tx - 3, y + h - 22, tx + 13, y + h - 6], fill=RED)
        f = F(NOT0 := NOTO_SANS_BLACK, 17)
        d.text((x + 58, y + 12), "40°C", font=f, fill=(150, 40, 20))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(200, 140, 80))
    else:
        d.rectangle([x, y, x + w, y + h], fill=(230, 225, 210))

# ---------------------------------------------------------------- cards
def draw_card(d, s, x, y, w, h, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=CARD_BG, outline=CARD_LINE, width=1)
    sh = 78 if hero else 48
    # scene clipped to card top (drawn, then badge/tag over it)
    scene(d, s["scene"], x + 2, y + 2, w - 4, sh)
    num_badge(d, x + 6, y + 6, s["id"], r=11 if hero else 9)
    # tag chip on scene bottom-right
    ftag = F(SANS_B, 10)
    tw = d.textlength(s["tag"], font=ftag)
    d.rectangle([x + w - tw - 16, y + sh - 16, x + w - 4, y + sh + 2], fill=RED)
    d.text((x + w - tw - 10, y + sh - 13), s["tag"], font=ftag, fill=(255, 255, 255))
    cy = y + sh + 6
    fk = F(SANS_B, 10 if hero else 9)
    d.text((x + 10, cy), s["region"], font=fk, fill=RED)
    cy += 14
    fh = F(SERIF_B, 19 if hero else 15)
    cy = draw_wrapped(d, s["head"], x + 10, cy, fh, INK, w - 20, 22 if hero else 18, max_lines=2 if hero else 2)
    fs = F(SERIF, 12 if hero else 10)
    cy = draw_wrapped(d, s["summ"], x + 10, cy + 2, fs, (60, 55, 45), w - 20, 15 if hero else 13, max_lines=3 if hero else 3)
    if hero:
        wy = cy + 5
        d.rectangle([x + 10, wy, x + w - 10, y + h - 30], fill=WHY_BG)
        d.rectangle([x + 10, wy, x + 13, y + h - 30], fill=RED)
        fw = F(SERIF, 11)
        d.text((x + 18, wy + 3), "WHY IT MATTERS", font=F(SANS_B, 9), fill=RED)
        lines = wrap(d, s["why"], fw, w - 32)
        ly = wy + 16
        for ln in lines[:2]:
            d.text((x + 18, ly), ln, font=fw, fill=(80, 60, 40))
            ly += 13
    # source + status at card bottom
    fsrc = F(SANS, 9)
    d.text((x + 10, y + h - 20), s["src"], font=fsrc, fill=SUB)
    fst = F(SANS_B, 9)
    tw = d.textlength(s["status"], font=fst)
    chip(d, x + w - tw - 22, y + h - 23, s["status"], fst, status_color(s["status"]))

# ---------------------------------------------------------------- page
def render(masthead=NAVY, hero_ids=(1, 2, 3), cards13=False, numbers_first=True, subhead=None):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    heroes = [s for s in CARDS if s["id"] in hero_ids]
    heroes.sort(key=lambda s: hero_ids.index(s["id"]))
    rest = [s for s in CARDS if s["id"] not in hero_ids]
    # masthead
    d.rectangle([0, 0, W, 118], fill=masthead)
    d.text((24, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=GOLD)
    rt = f"{len(CARDS) + len(BRIEFS)} SOURCED STORIES · 6 CONTINENTS · ALL 5 DEC 2026 · UTC"
    d.text((W - 24 - d.textlength(rt, font=F(SANS_B, 12)), 10), rt, font=F(SANS_B, 12), fill=(230, 225, 210))
    d.text((24, 26), "Saturday 5 December 2026", font=F(NOTO_SERIF_BLACK, 58), fill=(255, 255, 255))
    sh = subhead or "Gambia votes by marble · Russian barrage hits Kyiv and Kaniv · Hostages at Reko Diq · F-16 pilot rescued — all dated 5 Dec"
    d.text((24, 92), sh, font=F(SANS, 13), fill=(215, 220, 235))
    d.rectangle([0, 118, W, 122], fill=RED)
    # UTC strip
    d.rectangle([0, 122, W, 142], fill=(250, 246, 235))
    d.text((24, 126), "THE DAY IN UTC", font=F(SANS_B, 10), fill=RED)
    d.text((118, 126), UTC_STRIP, font=F(SANS, 10), fill=(70, 62, 48))
    # numbers strip
    ny = 146
    d.text((24, ny + 4), "SATURDAY\nIN NUMBERS", font=F(SANS_B, 11), fill=RED)
    nx = 118
    nw = (W - nx - 24) // 6
    for i, (big, label, sid) in enumerate(NUMBERS):
        x = nx + i * nw
        if i:
            d.line([(x - 8, ny), (x - 8, ny + 52)], fill=CARD_LINE, width=1)
        d.text((x, ny), big, font=F(NOTO_SERIF_BLACK, 26), fill=INK)
        bw = d.textlength(big, font=F(NOTO_SERIF_BLACK, 26))
        d.text((x + bw + 3, ny), str(sid), font=F(SANS_B, 11), fill=RED)
        ly = ny + 32
        for ln in label.split("\n"):
            d.text((x, ly), ln, font=F(SANS, 10), fill=SUB)
            ly += 12
    # hero row
    hy = 202
    hh = 256
    hw = (W - 48 - 16) // 3
    for i, s in enumerate(heroes):
        draw_card(d, s, 24 + i * (hw + 8), hy, hw, hh, hero=True)
    # card rows
    ry = hy + hh + 8
    rh = 164
    per = 4
    rows = [rest[i:i + per] for i in range(0, len(rest), per)]
    cw = (W - 48 - 24) // 4
    for r, row in enumerate(rows):
        for i, s in enumerate(row):
            draw_card(d, s, 24 + i * (cw + 8), ry + r * (rh + 8), cw, rh, hero=False)
    by = ry + len(rows) * (rh + 8)
    # bottom: map + briefs
    bh = 952 - by
    mw = 330
    d.text((24, by + 2), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=INK)
    d.text((24 + mw - 70, by + 2), "PINS 1–11", font=F(SANS, 10), fill=SUB)
    draw_map(d, 24, by + 20, mw, bh - 40, CARDS)
    d.text((24, by + bh - 16), "All 6 inhabited continents · pins match stories 1–11", font=F(SERIF_I, 10), fill=SUB)
    bx = 24 + mw + 14
    bw2 = W - bx - 24
    d.text((bx, by + 2), "ALSO ON SATURDAY 5 DECEMBER", font=F(SANS_B, 11), fill=INK)
    rt2 = f"{len(BRIEFS)} MORE · ALL DATED 5 DEC · SOURCED"
    d.text((W - 24 - d.textlength(rt2, font=F(SANS, 10)), by + 2), rt2, font=F(SANS, 10), fill=SUB)
    d.rectangle([bx, by + 18, bx + bw2, by + bh - 2], outline=CARD_LINE, width=1)
    half = (len(BRIEFS) + 1) // 2
    colw = bw2 // 2
    fb = F(SANS, 10)
    fr = F(SANS_B, 9)
    fsrc2 = F(SANS, 8)
    for i, (reg, head, src_) in enumerate(BRIEFS):
        cx = bx + 8 + (i // half) * colw
        cy = by + 24 + (i % half) * 15
        d.text((cx, cy), reg, font=fr, fill=RED)
        hw3 = d.textlength(reg, font=fr)
        sw = d.textlength(src_, font=fsrc2)
        avail = colw - 20 - hw3 - 6 - sw - 10
        txt = head
        while d.textlength(txt, font=fb) > avail and len(txt) > 10:
            txt = txt[:-2]
        if txt != head:
            txt = txt.rstrip() + "…"
        d.text((cx + hw3 + 6, cy - 1), txt, font=fb, fill=INK)
        d.text((cx + colw - 20 - sw, cy), src_, font=fsrc2, fill=(150, 142, 125))
    # footer
    fy = 956
    d.rectangle([0, fy, W, fy + 26], fill=masthead)
    d.text((24, fy + 3), "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:", font=F(SANS_B, 10), fill=(255, 255, 255))
    d.text((24, fy + 15), EXCLUDED, font=F(SANS, 8.5 if False else 8), fill=(215, 220, 235))
    ly = fy + 30
    for st, desc in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "court / agency / data"), ("TODAY", "scheduled 5 Dec"), ("CLAIM", "one side, unverified"), ("REPORTED", "one outlet")]:
        x = chip(d, 24 + ["CONFIRMED", "OFFICIAL", "TODAY", "CLAIM", "REPORTED"].index(st) * 150, ly, st, F(SANS_B, 8), status_color(st))
        d.text((x + 4, ly + 2), desc, font=F(SANS, 9), fill=SUB)
    d.text((24, ly + 20), "Every story happened or was first reported Sat 5 Dec 2026 (any time zone). Scenes are drawn illustrations, not photos.", font=F(SANS, 9), fill=SUB)
    return img

CANDIDATES = {
    "cand-A": dict(masthead=NAVY, hero_ids=(1, 2, 3)),
    "cand-B": dict(masthead=MAROON, hero_ids=(2, 1, 8),
                   subhead="Missiles hit Kyiv and Kaniv · Gambia votes by marble · Bitcoin crashes to $41,500 · Tanker hit off the UAE — all dated 5 Dec"),
    "cand-C": dict(masthead=NAVY, hero_ids=(4, 1, 6),
                   subhead="F-16 down off Iran · Gambia votes · Riyadh missile shot down · Bitcoin under $50k · Doha Forum opens — all dated 5 Dec"),
    "cand-D": dict(masthead=NAVY, hero_ids=(2, 3, 1),
                   subhead="Russian barrage hits Kyiv and Kaniv · Hostages at Pakistan's Reko Diq mine · Gambia votes by marble — all dated 5 Dec"),
    "cand-E": dict(masthead=MAROON, hero_ids=(1, 2, 7),
                   subhead="Gambia votes on Barrow's third term · Ukraine power cuts all day · Fort Hood execution set — all dated 5 Dec"),
}

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "final":
        img = render(**CANDIDATES[sys.argv[2]])
        img.save(os.path.join(HERE, "..", "entry.png"), optimize=True)
        print("wrote entry.png from", sys.argv[2])
    else:
        for name, kw in CANDIDATES.items():
            img = render(**kw)
            p = os.path.join(OUT, name + ".png")
            img.save(p, optimize=True)
            print(name, os.path.getsize(p))
