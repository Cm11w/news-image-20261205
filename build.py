#!/usr/bin/env python3
"""news-image-20261205 revision r4: THE WORLD IN ONE DAY, Saturday 5 December 2026.
34 stories: 3 heroes + 10 cards + 21 briefs. Built from verified story set:
r2 verified-stories research + CNSA Tianwen-2 + Radio Tamazuj/AFP Sudan.
Output: entry.png (1024x1024) beside this script."""
from PIL import Image, ImageDraw, ImageFont
import math, os

FD = "/usr/share/fonts/truetype"
SERIF_B = f"{FD}/liberation/LiberationSerif-Bold.ttf"
SERIF = f"{FD}/liberation/LiberationSerif-Regular.ttf"
SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"

W = H = 1024
NAVY = (16, 36, 63); NAVY2 = (22, 47, 79); CREAM = (247, 242, 231)
PAPER = (253, 251, 246); INK = (28, 26, 24); RED = (179, 35, 27)
GOLD = (217, 164, 65); GREY = (105, 100, 92); LINE = (216, 208, 192)
GREEN = (30, 125, 70); BLUE = (36, 86, 166); ORANGE = (199, 92, 20); PURPLE = (122, 59, 143)
CHIP = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": ORANGE, "CLAIM": PURPLE}

def F(p, s): return ImageFont.truetype(p, s)
def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def wrapped(d, text, x, y, font, fill, max_w, leading, max_lines=9):
    for ln in wrap(d, text, font, max_w)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y
def chip(d, x, y, text, font, bg, fg=(255, 255, 255)):
    tw = d.textlength(text, font=font)
    d.rounded_rectangle([x, y, x + tw + 12, y + font.size + 6], radius=4, fill=bg)
    d.text((x + 6, y + 2), text, font=font, fill=fg)
    return x + tw + 12
def num_badge(d, x, y, n):
    d.ellipse([x, y, x + 24, y + 24], fill=RED, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 14); t = str(n)
    d.text((x + 12 - d.textlength(t, font=f) / 2, y + 3), t, font=f, fill=(255, 255, 255))

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 116], fill=NAVY)
d.text((16, 8), "THE WORLD IN ONE DAY · EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026 · TIMES UTC",
       font=F(SANS_B, 11.5), fill=GOLD)
d.text((14, 26), "Saturday 5 December 2026", font=F(SERIF_B, 47), fill=(255, 255, 255))
d.text((16, 84), "Russian strikes kill 12 in Ukraine · Reko Diq siege ends · Fort Hood gunman executed · Gambia counts · Chelsea 3-0 Liverpool",
       font=F(SANS, 13.5), fill=(205, 216, 232))
d.rounded_rectangle([856, 14, 1008, 100], radius=8, outline=GOLD, width=2)
d.text((876, 20), "34", font=F(SERIF_B, 30), fill=GOLD)
d.text((920, 28), "STORIES", font=F(SANS_B, 13), fill=(255, 255, 255))
d.text((872, 56), "6 CONTINENTS + SPACE", font=F(SANS_B, 10), fill=(255, 255, 255))
d.text((872, 72), "12 FIELDS · ALL 5 DEC 2026", font=F(SANS, 9), fill=(205, 216, 232))

# ---------- timeline ----------
d.text((16, 124), "THE DAY", font=F(SANS_B, 10), fill=RED)
d.text((16, 137), "IN UTC", font=F(SANS_B, 10), fill=RED)
tl = [("03:59", "Tianwen-2 samples asteroid"), ("08:00", "Gambia polls open"),
      ("12:30", "Chelsea 3-0 Liverpool"), ("14:00", "Hadjar takes F1 pole"),
      ("17:00", "Gambia polls close"), ("19:17", "Hasan executed")]
x0, x1, ytl = 120, 1008, 140
d.line([x0, ytl, x1, ytl], fill=NAVY, width=2)
for i, (tm, lab) in enumerate(tl):
    x = x0 + (x1 - x0) * (i + 0.5) / len(tl)
    d.ellipse([x - 4, ytl - 4, x + 4, ytl + 4], fill=RED)
    f1, f2 = F(SANS_B, 10.5), F(SANS, 10)
    d.text((x - d.textlength(tm, font=f1) / 2, ytl - 18), tm, font=f1, fill=NAVY)
    d.text((x - d.textlength(lab, font=f2) / 2, ytl + 8), lab, font=f2, fill=INK)

# ---------- numbers strip ----------
d.line([14, 162, 1010, 162], fill=LINE, width=1)
d.text((16, 168), "SATURDAY", font=F(SANS_B, 10), fill=RED)
d.text((16, 181), "IN NUMBERS", font=F(SANS_B, 10), fill=RED)
nums = [("12", "killed in Russian\nstrikes on Ukraine"), ("8", "hostages dead at\nReko Diq mine"),
        ("570", "meningitis cases in\nGaza since Oct (WHO)"), ("1.14m", "Gambians\nregistered to vote"),
        ("1961", "previous US\nmilitary execution"), ("3-0", "Chelsea over\n10-man Liverpool")]
nx = 118
for big, cap in nums:
    d.text((nx, 164), big, font=F(SERIF_B, 25), fill=NAVY)
    yy = 196
    for ln in cap.split("\n"):
        d.text((nx, yy), ln, font=F(SANS, 9.5), fill=GREY); yy += 11
    nx += 150
d.line([14, 222, 1010, 222], fill=LINE, width=1)

# ---------- scenes (flat drawn illustrations) ----------
def sc_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 66))
    for i, bh in enumerate([30, 44, 26, 50, 34, 42, 28, 46]):
        bx = x + 6 + i * (w - 12) / 8
        d.rectangle([bx, y + h - bh, bx + (w - 12) / 8 - 3, y + h], fill=(10, 16, 30))
        for wy in range(int(y + h - bh) + 5, int(y + h) - 4, 9):
            d.rectangle([bx + 3, wy, bx + 6, wy + 3], fill=(240, 200, 90))
    px = x + w * 0.62
    d.line([px, y + h, px + 8, y + 10], fill=(200, 205, 215), width=2)
    d.line([px + 16, y + h, px + 8, y + 10], fill=(200, 205, 215), width=2)
    d.line([px - 8, y + 22, px + 24, y + 22], fill=(200, 205, 215), width=2)
    for k in range(3):
        sx, sy = x + 12 + k * 14, y + 6 + k * 3
        d.arc([sx, sy, sx + 70, sy + 44], 200, 330, fill=RED, width=2)
        d.ellipse([sx + 62, sy + 24, sx + 70, sy + 32], fill=RED)
def sc_reko(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 220, 180))
    d.ellipse([x + w - 52, y + 6, x + w - 26, y + 32], fill=(245, 180, 60))
    d.polygon([(x, y + h), (x + w * 0.34, y + 12), (x + w * 0.62, y + h)], fill=(196, 150, 96))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.74, y + 20), (x + w, y + h)], fill=(172, 126, 76))
    cx = x + w * 0.55
    d.line([cx - 12, y + h, cx, y + 16], fill=(60, 48, 36), width=3)
    d.line([cx + 12, y + h, cx, y + 16], fill=(60, 48, 36), width=3)
    d.line([cx - 8, y + h - 14, cx + 8, y + h - 14], fill=(60, 48, 36), width=2)
def sc_forthood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    d.rectangle([x + 14, y + 18, x + w - 14, y + h], fill=(150, 128, 104))
    d.rectangle([x + 14, y + 18, x + w - 14, y + 30], fill=(110, 92, 72))
    for i in range(6):
        wx = x + 24 + i * (w - 48) / 6
        d.rectangle([wx, y + 38, wx + 12, y + h - 8], fill=(70, 76, 88))
    fx = x + w - 44
    d.line([fx, y + h, fx, y + 8], fill=(60, 60, 60), width=2)
    for r in range(4):
        d.rectangle([fx + 1, y + 8 + r * 4, fx + 22, y + 12 + r * 4], fill=RED if r % 2 == 0 else (255, 255, 255))
    d.rectangle([fx + 1, y + 8, fx + 10, y + 16], fill=NAVY)
    f = F(SANS_B, 10); t = "FORT HOOD · TEXAS"
    d.text((x + 38, y + 20), t, font=f, fill=(255, 255, 255))
def sc_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 198, 214))
    for i in range(4):
        tx = x + 8 + i * (w - 16) / 4
        d.polygon([(tx, y + h - 6), (tx + (w - 16) / 8, y + 14), (tx + (w - 16) / 4, y + h - 6)], fill=(236, 232, 222), outline=(150, 150, 150))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(90, 130, 170))
    for i in range(16):
        rx = x + 6 + (i * 37) % int(w - 12)
        d.line([rx, y + 4 + (i * 13) % 10, rx - 3, y + 14 + (i * 13) % 10], fill=(70, 110, 160), width=1)
def sc_sudan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 214, 160))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(206, 164, 104))
    for i in range(3):
        hx = x + 12 + i * (w - 24) / 3
        d.rectangle([hx, y + h - 26, hx + 26, y + h - 12], fill=(176, 132, 84))
        d.polygon([(hx - 3, y + h - 26), (hx + 13, y + h - 36), (hx + 29, y + h - 26)], fill=(140, 102, 62))
    cx, cy = x + w * 0.72, y + 14
    d.line([cx - 10, cy, cx + 10, cy], fill=(50, 50, 55), width=2)
    d.line([cx, cy - 5, cx, cy + 5], fill=(50, 50, 55), width=2)
    for dx, dy in [(-12, -3), (12, -3), (-12, 3), (12, 3)]:
        d.ellipse([cx + dx - 3, cy + dy - 2, cx + dx + 3, cy + dy + 2], fill=(50, 50, 55))
    d.line([cx, cy + 6, cx - 8, cy + 22], fill=RED, width=1)
def sc_saudi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 30, 54))
    for i, bh in enumerate([22, 36, 28, 42, 24, 34]):
        bx = x + 8 + i * (w - 16) / 6
        d.rectangle([bx, y + h - bh, bx + (w - 16) / 6 - 4, y + h], fill=(12, 18, 34))
    d.arc([x + 8, y + 4, x + w * 0.7, y + h], 190, 320, fill=(245, 170, 60), width=2)
    cx, cy = x + w * 0.62, y + 16
    for a in range(0, 360, 45):
        d.line([cx, cy, cx + 10 * math.cos(math.radians(a)), cy + 10 * math.sin(math.radians(a))], fill=(255, 210, 90), width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 240, 200))
def sc_iran(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 186, 210))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(70, 120, 165))
    sx = x + 16
    d.polygon([(sx, y + h - 16), (sx + 14, y + h - 26), (sx + w - 46, y + h - 26), (sx + w - 34, y + h - 16)], fill=(52, 58, 66))
    d.rectangle([sx + w - 66, y + h - 38, sx + w - 48, y + h - 26], fill=(52, 58, 66))
    fx = sx + w * 0.4
    d.polygon([(fx, y + h - 26), (fx + 6, y + h - 44), (fx + 12, y + h - 26)], fill=(235, 110, 30))
    d.polygon([(fx + 3, y + h - 26), (fx + 6, y + h - 36), (fx + 9, y + h - 26)], fill=(250, 190, 60))
def sc_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    for i, col in enumerate([(36, 128, 70), (190, 50, 40), (36, 128, 70)]):
        bx = x + 16 + i * (w - 32) / 3
        d.rounded_rectangle([bx, y + 12, bx + 34, y + h - 8], radius=4, fill=col)
        d.ellipse([bx + 10, y + 20, bx + 24, y + 34], fill=(240, 220, 190))
        d.rectangle([bx + 4, y + 40, bx + 30, y + 45], fill=(255, 255, 255))
    d.ellipse([x + w * 0.44, y + 4, x + w * 0.44 + 9, y + 13], fill=(250, 190, 40), outline=(160, 120, 20))
def sc_venezuela(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 210, 222))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(96, 96, 100))
    tx = x + 18
    d.rectangle([tx, y + h - 30, tx + w - 70, y + h - 12], fill=(70, 92, 66))
    d.polygon([(tx + w - 70, y + h - 30), (tx + w - 48, y + h - 22), (tx + w - 48, y + h - 12), (tx + w - 70, y + h - 12)], fill=(70, 92, 66))
    d.rectangle([tx + w - 64, y + h - 27, tx + w - 52, y + h - 20], fill=(190, 215, 230))
    for wx in [tx + 14, tx + w - 84]:
        d.ellipse([wx, y + h - 16, wx + 12, y + h - 4], fill=(30, 30, 30))
    for i in range(6):
        sx = x + 26 + (i * 29) % int(w - 60); sy = y + 6 + (i * 11) % 12
        d.ellipse([sx, sy, sx + 5, sy + 5], fill=(120, 110, 100))
def sc_tianwen(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 30))
    for i in range(18):
        sx = x + (i * 53) % int(w); sy = y + (i * 29) % int(h)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 235, 250))
    ax, ay = x + w * 0.58, y + h * 0.58
    d.polygon([(ax - 26, ay + 8), (ax - 14, ay - 12), (ax + 8, ay - 16), (ax + 26, ay - 4), (ax + 20, ay + 12), (ax - 6, ay + 16)], fill=(168, 152, 130), outline=(120, 106, 88))
    d.ellipse([ax - 8, ay - 6, ax + 2, ay + 2], fill=(140, 124, 104))
    px, py = x + w * 0.3, y + 12
    d.rectangle([px - 26, py + 4, px - 8, py + 10], fill=(70, 110, 190))
    d.rectangle([px + 8, py + 4, px + 26, py + 10], fill=(70, 110, 190))
    d.rectangle([px - 7, py, px + 7, py + 14], fill=(205, 208, 214))
    d.line([px, py + 14, ax - 4, ay - 8], fill=(205, 208, 214), width=2)
def sc_chelsea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 138, 66))
    d.line([x + w / 2, y, x + w / 2, y + h], fill=(240, 245, 240), width=2)
    d.ellipse([x + w / 2 - 16, y + h / 2 - 12, x + w / 2 + 16, y + h / 2 + 12], outline=(240, 245, 240), width=2)
    bx, by = x + w * 0.68, y + h * 0.6
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(250, 250, 250), outline=(40, 40, 40))
    d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=(40, 40, 40))
def sc_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 32, 48))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(58, 60, 66))
    d.line([x, y + h - 14, x + w, y + h - 14], fill=(240, 240, 240), width=2)
    cx = x + w * 0.3; cy = y + h - 22
    d.polygon([(cx - 34, cy + 8), (cx - 10, cy - 4), (cx + 16, cy - 4), (cx + 40, cy + 8)], fill=(200, 40, 40))
    d.rectangle([cx - 6, cy - 12, cx + 10, cy - 3], fill=(200, 40, 40))
    d.rectangle([cx - 38, cy + 4, cx - 30, cy + 10], fill=(200, 40, 40))
    for wx in [cx - 26, cx + 22]:
        d.ellipse([wx - 6, cy + 2, wx + 6, cy + 14], fill=(18, 18, 18), outline=(200, 200, 200))
    fx = x + w - 30
    d.line([fx, y + h - 14, fx, y + 8], fill=(220, 220, 220), width=2)
    for r in range(3):
        for c in range(3):
            d.rectangle([fx + c * 5, y + 8 + r * 5, fx + c * 5 + 5, y + 13 + r * 5], fill=(20, 20, 20) if (r + c) % 2 == 0 else (245, 245, 245))
def sc_wbbl(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 160, 96))
    d.rectangle([x + w * 0.42, y + 6, x + w * 0.58, y + h - 6], fill=(222, 200, 150))
    sx = x + w * 0.47
    for i in range(3):
        d.rectangle([sx + i * 7, y + h - 26, sx + i * 7 + 3, y + h - 10], fill=(240, 220, 120))
    bx = x + w * 0.66
    d.polygon([(bx, y + h - 8), (bx + 8, y + 10), (bx + 15, y + 12), (bx + 7, y + h - 8)], fill=(232, 200, 140), outline=(160, 130, 80))
    d.ellipse([bx - 16, y + h - 16, bx - 8, y + h - 8], fill=(200, 40, 40))
    d.line([x + 16, y + h - 6, x + 16, y + 10], fill=(230, 230, 230), width=2)
    d.rectangle([x + 10, y + 4, x + 22, y + 11], fill=(250, 240, 180))

# ---------- cards ----------
def card(d, x, y, w, h, n, scene, tag, kick, head, body, src, status, why=None, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=PAPER, outline=LINE, width=1)
    sh = 54 if hero else 42
    scene(d, x + 1, y + 1, w - 2, sh)
    num_badge(d, x + 6, y + 5, n)
    tf = F(SANS_B, 9.5)
    tw = d.textlength(tag, font=tf)
    chip(d, x + w - tw - 18, y + 6, tag, tf, RED)
    cy = y + sh + 7
    d.text((x + 8, cy), kick, font=F(SANS_B, 9.5 if hero else 8.5), fill=RED); cy += 13 if hero else 12
    hf = F(SERIF_B, 17.5 if hero else 13.5)
    cy = wrapped(d, head, x + 8, cy, hf, INK, w - 16, 20 if hero else 16, 2)
    cy += 2
    cy = wrapped(d, body, x + 8, cy, F(SANS, 10.5 if hero else 9.3), (52, 50, 46), w - 16, 13 if hero else 11.5, 4 if hero else 4)
    if why:
        cy += 3
        d.text((x + 8, cy), "WHY IT MATTERS", font=F(SANS_B, 8.5), fill=RED); cy += 11
        cy = wrapped(d, why, x + 8, cy, F(SANS, 9.8), (52, 50, 46), w - 16, 12, 2)
    sf = F(SANS, 8)
    d.text((x + 8, y + h - 17), src, font=sf, fill=GREY)
    cf = F(SANS_B, 8); cw = d.textlength(status, font=cf)
    chip(d, x + w - cw - 20, y + h - 19, status, cf, CHIP[status])

heroes = [
 (1, sc_ukraine, "12 KILLED", "UKRAINE · WAR", "Russian strikes kill at least 12; power cut all day",
  "123 drones and 25 cruise missiles overnight; ballistic missiles hit Kyiv and Kaniv; deaths in Kyiv region, Zaporizhzhia, Balabyne, Rivne and Izium.",
  "Grid strikes leave millions facing winter blackouts; Zelensky renews his Patriot appeal.",
  "5 Dec · Reuters · Al Jazeera", "CONFIRMED"),
 (2, sc_reko, "8 HOSTAGES DEAD", "PAKISTAN · SECURITY", "Reko Diq mine siege ends: 8 hostages dead",
  "Troops end the BLF raid on Barrick's copper-gold camp in Chagai; all 7 gunmen killed, 1,251 evacuated. The dead include an Australian and two South Africans.",
  "One of the world's largest undeveloped copper-gold deposits; Barrick suspends operations.",
  "5 Dec · AP · BBC", "CONFIRMED"),
 (3, sc_forthood, "1ST SINCE 1961", "US · JUSTICE", "Fort Hood gunman executed by firing squad",
  "Nidal Hasan, who killed 13 on the base in 2009, was put to death at 1:15 p.m. CST; first US military execution since 1961.",
  "The Army's first execution in 65 years closes a 17-year case.",
  "5 Dec · AP · Reuters", "CONFIRMED"),
]
row2 = [
 (4, sc_gaza, "12 CAMPS", "GAZA · HUMANITARIAN", "Storms flood 12 Gaza camps; WHO warns of meningitis",
  "Overnight rain swamped 12 displacement camps, hitting more than 4,000 people; WHO counts 570 meningitis cases since October.",
  "5 Dec · Al Jazeera · WHO", "REPORTED"),
 (5, sc_sudan, "23–35 DEAD", "SUDAN · WAR", "Drone strikes kill civilians in West Kordofan",
  "Friday-evening strikes hit tea sellers and a family returning from a wedding. Officials put the toll at 35; a rights group says 23.",
  "5 Dec · Radio Tamazuj · AFP", "REPORTED"),
 (6, sc_saudi, "INTERCEPTED", "SAUDI ARABIA · YEMEN", "Saudis say Houthi missile downed over Riyadh",
  "The Saudi-led coalition says it downed a ballistic missile and a drone; a separate missile hit Farasan port pier. Third straight night.",
  "5 Dec · Reuters · SPA", "REPORTED"),
 (7, sc_iran, "5 TANKERS", "IRAN · GULF", "Iran says 5 tankers exploded at sea",
  "IRGC Navy claims ships caught fire during ship-to-ship transfers on 'unauthorized routes'; AP could not verify. Cause unclear.",
  "5 Dec · IRGC Navy · AP", "CLAIM"),
 (8, sc_gambia, "COUNTING", "GAMBIA · ELECTION", "Polls close; Gambia counts marble votes",
  "Barrow seeks a third term against six challengers; 1.14m voters dropped marbles in drums. Results due Sunday.",
  "5 Dec · IEC · Reuters", "OFFICIAL"),
]
row3 = [
 (9, sc_venezuela, "LEADER UNHURT", "VENEZUELA · POLITICS", "Stones thrown at Machado's convoy",
  "The opposition leader was unhurt heading to a Coromoto rally in Guanare with returned exile González.",
  "5 Dec · Reuters · AFP", "CONFIRMED"),
 (10, sc_tianwen, "03:59 UTC", "CHINA · SPACE", "Tianwen-2 collects asteroid samples",
  "At 03:59 UTC the probe touched Kamo'oalewa, an 18-metre quasi-moon, and lifted off with rock: China's first asteroid sample, the world's third.",
  "5 Dec · CNSA · EarthSky", "OFFICIAL"),
 (11, sc_chelsea, "3-0", "ENGLAND · FOOTBALL", "Chelsea beat 10-man Liverpool 3-0",
  "Caicedo headed the opener; Barcola was sent off on the hour; substitutes Emegha and Estêvão sealed the rout.",
  "5 Dec · Sky Sports · Guardian", "CONFIRMED"),
 (12, sc_f1, "POLE", "UAE · FORMULA 1", "Hadjar takes maiden F1 pole in Abu Dhabi",
  "Red Bull's Isack Hadjar outqualified Antonelli and Russell to start Sunday's season finale first.",
  "5 Dec · F1 · Reuters", "CONFIRMED"),
 (13, sc_wbbl, "1 WICKET", "AUSTRALIA · CRICKET", "Sixers win record third WBBL title",
  "Sydney Sixers chased 124/9 to beat Perth Scorchers by one wicket with a ball to spare; Gardner starred with 40 and 3-15.",
  "5 Dec · cricket.com.au", "CONFIRMED"),
]
mx, gap = 14, 8
hw = (W - 2 * mx - 2 * gap) / 3
for i, (n, sc, tag, kick, head, body, why, src, st) in enumerate(heroes):
    card(d, mx + i * (hw + gap), 228, hw, 210, n, sc, tag, kick, head, body, src, st, why=why, hero=True)
cw = (W - 2 * mx - 4 * gap) / 5
for i, (n, sc, tag, kick, head, body, src, st) in enumerate(row2):
    card(d, mx + i * (cw + gap), 444, cw, 164, n, sc, tag, kick, head, body, src, st)
for i, (n, sc, tag, kick, head, body, src, st) in enumerate(row3):
    card(d, mx + i * (cw + gap), 614, cw, 164, n, sc, tag, kick, head, body, src, st)

# ---------- map + also ----------
by = 784
d.rounded_rectangle([mx, by, mx + 428, by + 168], radius=6, fill=(240, 236, 224), outline=LINE, width=1)
d.text((mx + 10, by + 7), "WHERE IT HAPPENED — PINS 1–13 · 6 CONTINENTS + SPACE", font=F(SANS_B, 9.5), fill=NAVY)
# simplified continents in box (mx+8, by+26) size 412x118 ; lon -180..180, lat 75..-55
MBX, MBY, MBW, MBH = mx + 8, by + 26, 412, 118
def P(lon, lat): return (MBX + (lon + 180) / 360 * MBW, MBY + (75 - lat) / 130 * MBH)
conts = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-70,62),(-65,50),(-70,44),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-105,20),(-114,29),(-122,37),(-124,46),(-132,56),(-152,60),(-165,60)],
 [(-80,9),(-72,12),(-62,10),(-50,0),(-44,-3),(-35,-8),(-40,-20),(-48,-27),(-57,-35),(-65,-41),(-70,-50),(-74,-52),(-73,-40),(-70,-20),(-75,-15),(-80,-5)],
 [(-17,15),(-10,29),(0,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,12),(51,16),(44,29),(38,20),(40,15),(48,5),(51,-2),(40,-15),(36,-22),(28,-33),(18,-34),(12,-18),(9,-1),(-8,4),(-16,12)],
 [(-9,43),(-2,49),(0,51),(8,54),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(95,76),(115,73),(135,72),(155,70),(170,66),(178,65),(162,60),(156,52),(142,50),(140,40),(129,38),(122,31),(120,24),(108,12),(103,2),(98,8),(92,16),(88,22),(80,13),(76,10),(72,20),(66,25),(57,26),(50,29),(48,30),(43,12),(35,28),(30,36),(22,37),(12,44),(3,43),(-9,37)],
 [(113,-22),(114,-28),(115,-34),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-27),(153,-20),(146,-19),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
]
for c in conts:
    d.polygon([P(lon, lat) for lon, lat in c], fill=(214, 205, 182), outline=(170, 160, 138))
pins = {1:(31,49), 2:(63,29), 3:(-97,31), 4:(33,33), 5:(30,13), 6:(43,22), 7:(52,27),
        8:(-16,13), 9:(-69,9), 10:(104,35), 11:(-1,53), 12:(56,25), 13:(151,-34)}
for n, (lon, lat) in pins.items():
    px, py = P(lon, lat)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    f = F(SANS_B, 9); t = str(n)
    d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
d.text((mx + 10, by + 148), "Pins match stories 1–13 · 10 = China mission to asteroid Kamo'oalewa", font=F(SANS, 8.5), fill=GREY)

ax = mx + 436
d.rounded_rectangle([ax, by, 1010, by + 168], radius=6, fill=NAVY, outline=NAVY, width=1)
d.text((ax + 10, by + 7), "ALSO ON SATURDAY 5 DECEMBER — 21 MORE STORIES", font=F(SANS_B, 9.5), fill=(255, 255, 255))
d.text((1010 - 10 - d.textlength("ALL DATED 5 DEC · SOURCED", font=F(SANS_B, 8.5)), by + 8), "ALL DATED 5 DEC · SOURCED", font=F(SANS_B, 8.5), fill=GOLD)
also = [
 (14, "UKRAINE", "Kaniv dam damaged; traffic halted", "Governor"),
 (15, "UKRAINE", "Zaporizhzhia plant back on diesel", "Governor"),
 (16, "NIGERIA", "Plateau attacks reported Sat; at least 30 killed", "Reuters"),
 (17, "PAKISTAN", "1,000+ mine staff evacuated", "AP"),
 (18, "YEMEN", "Houthis target Riyadh a third night", "Al Jazeera"),
 (19, "QATAR", "Doha Forum opens; MI6 warns of AI risks", "QNA"),
 (20, "LEBANON", "Hezbollah chief vows indefinite campaign", "BBC"),
 (21, "INDIA", "Putin–Modi Delhi pacts reported Saturday", "ANI"),
 (22, "SERBIA", "Students: next gov't would halt arms to Israel", "Al Jazeera"),
 (23, "ITALY", "Pro-Palestine march in Rome", "Al Jazeera"),
 (24, "BRAZIL", "Court could cut Bolsonaro term", "Al Jazeera"),
 (25, "US", "Mangione asks for 25-year maximum sentence", "BBC"),
 (26, "GAMBIA", "1.14m voters registered; marbles used", "IEC"),
 (27, "INDONESIA", "Papua: 64 dead; 11,111 displaced", "Nat. Police"),
 (28, "SUDAN", "19m face acute hunger; Darfur famine alarm", "UN"),
 (29, "MARKETS", "Bitcoin falls through $42,000", "CoinDesk"),
 (30, "AUSTRALIA", "Sydney fire bans near 40°C", "BoM"),
 (31, "S. AFRICA", "Winkelspruit lighthouse collapses", "SAWS"),
 (32, "FIJI", "M6.4 quake 571 km deep; no damage reported", "USGS"),
 (33, "CHESS", "Sindarov leads Gukesh 5.5–3.5; rest day", "FIDE"),
 (34, "FAITH", "Hanukkah second-night candles lit at sundown", "Hebcal"),
]
colw = (1010 - ax - 20) / 2
for i, (n, reg, head, src) in enumerate(also):
    cx = ax + 10 + (i // 11) * colw
    cyy = by + 28 + (i % 11) * 12.6
    d.text((cx, cyy), str(n), font=F(SANS_B, 9), fill=GOLD)
    tx = cx + 22
    d.text((tx, cyy), reg, font=F(SANS_B, 8.5), fill=(150, 180, 220))
    rw = d.textlength(reg + " ", font=F(SANS_B, 8.5))
    d.text((tx + rw, cyy), head, font=F(SANS, 9), fill=(240, 242, 246))
    sw = d.textlength(src, font=F(SANS, 8))
    d.text((cx + colw - sw - 4, cyy + 1), src, font=F(SANS, 8), fill=(150, 160, 180))

# ---------- date check + footer ----------
fy = by + 176
d.rectangle([mx, fy, 1010, fy + 20], fill=(250, 240, 220), outline=LINE, width=1)
d.text((mx + 8, fy + 4), "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:  F-16 crash (4 Dec) · Fujian tunnel fire (4 Dec) · US payrolls −6,000 (4 Dec) · Bolton jailed (4 Dec) · Yoon sentence cut (4 Dec) · Tunisia boat sinking (4 Dec)",
       font=F(SANS_B, 9), fill=(140, 60, 20))
fy += 26
xx = mx
for st, desc in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "gov't / agency"), ("REPORTED", "single source"), ("CLAIM", "unverified")]:
    xx = chip(d, xx, fy, st, F(SANS_B, 8.5), CHIP[st]) + 5
    d.text((xx, fy + 2), desc, font=F(SANS, 9), fill=GREY)
    xx += d.textlength(desc, font=F(SANS, 9)) + 16
d.text((mx, fy + 22), "Every story happened or was first reported on Saturday 5 December 2026 (any time zone). A record, not a forecast: compiled 6 Dec 2026 from reports filed after 5 Dec ended in every time zone.",
       font=F(SANS, 9.3), fill=GREY)

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out_path)
print("saved", out_path)
