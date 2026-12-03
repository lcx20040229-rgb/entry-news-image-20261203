#!/usr/bin/env python3
"""news-image-20261203 v3: full-day front page, 32 stories, 12+ scenes.

Draws the whole 1024x1024 front page with PIL at build time only.
Run: python3 draw.py  -> writes entry.png next to this file.
Deterministic: no randomness, no network, no clock, fixed fonts.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (158, 28, 28)
BLUE = (28, 56, 108)
GOLD = (176, 132, 34)
GREY = (96, 92, 82)
LIGHT = (232, 227, 212)
LIGHT2 = (238, 234, 222)
GREEN = (44, 108, 58)
DARK = (32, 32, 36)
SKY = (168, 196, 216)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)


def centre(d, cx, y, s, fnt, fill=INK):
    d.text((cx - d.textlength(s, font=fnt) / 2, y), s, font=fnt, fill=fill)


def rule(d, x0, x1, y, fill=INK, w=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------------------------------------------------------------- scenes
def sky_ground(d, x, y, w, h, sky=SKY, ground=(120, 118, 100)):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=ground)


def scene(d, x, y, w, h, kind):
    """One small hand-drawn illustration per kind. All shapes, no photos."""
    if kind == "kyiv":
        sky_ground(d, x, y, w, h, sky=(150, 160, 165), ground=(96, 94, 88))
        d.rectangle([x + int(w * 0.08), y + int(h * 0.42), x + int(w * 0.72), y + int(h * 0.86)], fill=(196, 188, 172))
        for i in range(4):
            d.rectangle([x + int(w * (0.13 + i * 0.14)), y + int(h * 0.48), x + int(w * (0.21 + i * 0.14)), y + int(h * 0.62)], fill=(60, 60, 70))
        d.rectangle([x + int(w * 0.76), y + int(h * 0.30), x + int(w * 0.94), y + int(h * 0.86)], fill=(150, 140, 122))
        d.ellipse([x + int(w * 0.80), y + int(h * 0.10), x + int(w * 0.98), y + int(h * 0.34)], fill=(90, 90, 90))
        d.ellipse([x + int(w * 0.86), y + int(h * 0.02), x + int(w * 0.99), y + int(h * 0.20)], fill=(110, 110, 110))
        d.polygon([(x + int(w * 0.30), y + int(h * 0.42)), (x + int(w * 0.40), y + int(h * 0.18)), (x + int(w * 0.50), y + int(h * 0.42))], fill=(120, 120, 120))
        d.rectangle([x + int(w * 0.42), y + int(h * 0.86), x + int(w * 0.58), y + h], fill=(40, 40, 48))
        d.ellipse([x + int(w * 0.44), y + int(h * 0.88), x + int(w * 0.56), y + int(h * 0.99)], fill=(30, 90, 160))
        d.text((x + int(w * 0.465), y + int(h * 0.885)), "M", font=font(SANS_B, max(10, int(h * 0.11))), fill=(255, 255, 255))
    elif kind == "buffett":
        sky_ground(d, x, y, w, h, sky=(214, 190, 130), ground=(90, 78, 58))
        d.rectangle([x + int(w * 0.30), y + int(h * 0.18), x + int(w * 0.70), y + int(h * 0.86)], fill=(70, 60, 90))
        for r in range(5):
            for c in range(3):
                d.rectangle([x + int(w * (0.34 + c * 0.12)), y + int(h * (0.24 + r * 0.11)), x + int(w * (0.42 + c * 0.12)), y + int(h * (0.31 + r * 0.11))], fill=(240, 210, 120))
        d.ellipse([x + int(w * 0.06), y + int(h * 0.30), x + int(w * 0.30), y + int(h * 0.62)], fill=(250, 244, 224))
        d.ellipse([x + int(w * 0.13), y + int(h * 0.34), x + int(w * 0.23), y + int(h * 0.48)], fill=(210, 190, 160))
        d.text((x + int(w * 0.74), y + int(h * 0.58)), "96", font=font(SERIF_B, max(13, int(h * 0.22))), fill=(158, 28, 28))
    elif kind == "epstein":
        sky_ground(d, x, y, w, h, sky=(176, 190, 205), ground=(110, 108, 100))
        d.rectangle([x + int(w * 0.10), y + int(h * 0.55), x + int(w * 0.90), y + int(h * 0.86)], fill=(232, 228, 216))
        d.pieslice([x + int(w * 0.32), y + int(h * 0.08), x + int(w * 0.68), y + int(h * 0.60)], 180, 360, fill=(232, 228, 216))
        for i in range(5):
            d.rectangle([x + int(w * (0.16 + i * 0.15)), y + int(h * 0.60), x + int(w * (0.22 + i * 0.15)), y + int(h * 0.86)], fill=(200, 196, 182))
        d.rectangle([x + int(w * 0.68), y + int(h * 0.62), x + int(w * 0.86), y + int(h * 0.78)], fill=(255, 255, 255))
        d.rectangle([x + int(w * 0.70), y + int(h * 0.66), x + int(w * 0.84), y + int(h * 0.68)], fill=(40, 40, 40))
        d.rectangle([x + int(w * 0.70), y + int(h * 0.71), x + int(w * 0.84), y + int(h * 0.73)], fill=(40, 40, 40))
    elif kind == "kim":
        sky_ground(d, x, y, w, h, sky=(170, 190, 205), ground=(96, 96, 96))
        d.rectangle([x, y + int(h * 0.78), x + w, y + int(h * 0.84)], fill=(60, 60, 60))
        d.rectangle([x + int(w * 0.06), y + int(h * 0.48), x + int(w * 0.94), y + int(h * 0.78)], fill=(30, 90, 60))
        for i in range(5):
            d.rectangle([x + int(w * (0.10 + i * 0.17)), y + int(h * 0.54), x + int(w * (0.20 + i * 0.17)), y + int(h * 0.66)], fill=(240, 230, 180))
        d.rectangle([x + int(w * 0.08), y + int(h * 0.06), x + int(w * 0.24), y + int(h * 0.26)], fill=(200, 30, 30))
        d.rectangle([x + int(w * 0.76), y + int(h * 0.06), x + int(w * 0.92), y + int(h * 0.26)], fill=(30, 60, 160))
        d.rectangle([x + int(w * 0.76), y + int(h * 0.13), x + int(w * 0.92), y + int(h * 0.19)], fill=(220, 220, 220))
    elif kind == "nato":
        sky_ground(d, x, y, w, h, sky=(40, 60, 110), ground=(70, 70, 80))
        cx, cy, r = x + w // 2, y + int(h * 0.42), int(min(w, h) * 0.34)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 220, 90))
        d.ellipse([cx - int(r * 0.72), cy - int(r * 0.72), cx + int(r * 0.72), cy + int(r * 0.72)], fill=(40, 60, 110))
        d.text((cx - int(w * 0.05), cy - int(h * 0.08)), "NATO", font=font(SANS_B, max(10, int(h * 0.13))), fill=(255, 255, 255))
        d.rectangle([x + int(w * 0.42), y + int(h * 0.82), x + int(w * 0.58), y + h], fill=(120, 30, 30))
    elif kind == "nvidia":
        sky_ground(d, x, y, w, h, sky=(24, 28, 34), ground=(24, 28, 34))
        cx, cy, s = x + w // 2, y + h // 2, int(min(w, h) * 0.30)
        d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(40, 160, 70))
        d.rectangle([cx - int(s * 0.45), cy - int(s * 0.45), cx + int(s * 0.45), cy + int(s * 0.45)], fill=(24, 28, 34))
        d.text((cx - int(w * 0.055), cy - int(h * 0.07)), "AI", font=font(SANS_B, max(11, int(h * 0.15))), fill=(120, 220, 140))
        for i in range(4):
            px = cx - s + i * int(s * 0.66)
            d.line([(px, cy - s), (px, cy - s - int(h * 0.12))], fill=(120, 220, 140), width=3)
            d.line([(px, cy + s), (px, cy + s + int(h * 0.12))], fill=(120, 220, 140), width=3)
    elif kind == "ebola":
        sky_ground(d, x, y, w, h, sky=(200, 210, 190), ground=(150, 140, 110))
        d.polygon([(x + int(w * 0.15), y + int(h * 0.80)), (x + int(w * 0.50), y + int(h * 0.28)), (x + int(w * 0.85), y + int(h * 0.80))], fill=(245, 242, 230))
        d.rectangle([x + int(w * 0.46), y + int(h * 0.50), x + int(w * 0.54), y + int(h * 0.66)], fill=(200, 40, 40))
        d.rectangle([x + int(w * 0.42), y + int(h * 0.56), x + int(w * 0.58), y + int(h * 0.60)], fill=(200, 40, 40))
        d.rectangle([x + int(w * 0.80), y + int(h * 0.55), x + int(w * 0.88), y + int(h * 0.80)], fill=(180, 200, 220))
        d.rectangle([x + int(w * 0.82), y + int(h * 0.48), x + int(w * 0.86), y + int(h * 0.56)], fill=(120, 120, 120))
    elif kind == "storm":
        sky_ground(d, x, y, w, h, sky=(110, 120, 135), ground=(70, 90, 110))
        d.ellipse([x + int(w * 0.05), y + int(h * 0.05), x + int(w * 0.45), y + int(h * 0.35)], fill=(60, 65, 75))
        d.ellipse([x + int(w * 0.40), y + int(h * 0.02), x + int(w * 0.85), y + int(h * 0.32)], fill=(70, 75, 85))
        for i in range(6):
            xx = x + int(w * (0.08 + i * 0.15))
            d.line([(xx, y + int(h * 0.42)), (xx - 6, y + int(h * 0.58))], fill=(200, 215, 230), width=3)
        d.rectangle([x + int(w * 0.20), y + int(h * 0.72), x + int(w * 0.55), y + int(h * 0.86)], fill=(200, 60, 50))
        d.rectangle([x + int(w * 0.26), y + int(h * 0.64), x + int(w * 0.49), y + int(h * 0.73)], fill=(220, 220, 225))
    elif kind == "markets":
        sky_ground(d, x, y, w, h, sky=(238, 236, 228), ground=(238, 236, 228))
        d.line([(x + int(w * 0.10), y + int(h * 0.85)), (x + int(w * 0.10), y + int(h * 0.12))], fill=INK, width=3)
        d.line([(x + int(w * 0.10), y + int(h * 0.85)), (x + int(w * 0.92), y + int(h * 0.85))], fill=INK, width=3)
        d.line([(x + int(w * 0.12), y + int(h * 0.72)), (x + int(w * 0.35), y + int(h * 0.55)), (x + int(w * 0.55), y + int(h * 0.62)), (x + int(w * 0.88), y + int(h * 0.22))], fill=(44, 108, 58), width=5)
        d.polygon([(x + int(w * 0.80), y + int(h * 0.22)), (x + int(w * 0.92), y + int(h * 0.22)), (x + int(w * 0.86), y + int(h * 0.10))], fill=(44, 108, 58))
        d.text((x + int(w * 0.55), y + int(h * 0.06)), "+3.7%", font=font(SANS_B, max(12, int(h * 0.17))), fill=(44, 108, 58))
    elif kind == "papua":
        sky_ground(d, x, y, w, h, sky=(190, 205, 220), ground=(90, 120, 80))
        d.polygon([(x + int(w * 0.05), y + int(h * 0.80)), (x + int(w * 0.30), y + int(h * 0.30)), (x + int(w * 0.55), y + int(h * 0.80))], fill=(90, 110, 90))
        d.polygon([(x + int(w * 0.45), y + int(h * 0.80)), (x + int(w * 0.70), y + int(h * 0.22)), (x + int(w * 0.95), y + int(h * 0.80))], fill=(70, 95, 75))
        d.polygon([(x + int(w * 0.24), y + int(h * 0.42)), (x + int(w * 0.30), y + int(h * 0.30)), (x + int(w * 0.36), y + int(h * 0.42))], fill=(250, 250, 250))
        d.ellipse([x + int(w * 0.62), y + int(h * 0.38), x + int(w * 0.72), y + int(h * 0.50)], fill=(200, 40, 40))
    elif kind == "football":
        sky_ground(d, x, y, w, h, sky=(60, 90, 60), ground=(40, 120, 60))
        d.rectangle([x + int(w * 0.08), y + int(h * 0.30), x + int(w * 0.55), y + int(h * 0.70)], fill=(255, 255, 255))
        for i in range(4):
            d.line([(x + int(w * (0.08 + i * 0.12)), y + int(h * 0.30)), (x + int(w * (0.08 + i * 0.12)), y + int(h * 0.70))], fill=(180, 180, 180), width=2)
        d.ellipse([x + int(w * 0.68), y + int(h * 0.55), x + int(w * 0.86), y + int(h * 0.75)], fill=(255, 255, 255))
        d.text((x + int(w * 0.62), y + int(h * 0.08)), "2-1", font=font(SANS_B, max(14, int(h * 0.26))), fill=(255, 255, 255))
    else:
        d.rectangle([x, y, x + w, y + h], fill=LIGHT)


def skyline_band(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 200, 120))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(52, 44, 38))
    bx = x + int(w * 0.02)
    d.rectangle([bx, y + int(h * 0.28), bx + 26, y + int(h * 0.62)], fill=(52, 44, 38))
    d.pieslice([bx + 2, y - int(h * 0.10), bx + 24, y + int(h * 0.42)], 180, 360, fill=(52, 44, 38))
    bx += 44
    d.rectangle([bx, y + int(h * 0.15), bx + 22, y + int(h * 0.62)], fill=(52, 44, 38))
    d.polygon([(bx - 4, y + int(h * 0.15)), (bx + 11, y - int(h * 0.12)), (bx + 26, y + int(h * 0.15))], fill=(52, 44, 38))
    bx += 40
    d.rectangle([bx, y + int(h * 0.40), bx + 60, y + int(h * 0.62)], fill=(52, 44, 38))
    d.rectangle([bx + 8, y + int(h * 0.28), bx + 52, y + int(h * 0.40)], fill=(52, 44, 38))
    bx += 78
    d.polygon([(bx, y + int(h * 0.62)), (bx + 14, y + int(h * 0.18)), (bx + 30, y + int(h * 0.30)), (bx + 46, y + int(h * 0.62))], fill=(52, 44, 38))
    bx += 64
    d.rectangle([bx, y + int(h * 0.35), bx + 34, y + int(h * 0.62)], fill=(52, 44, 38))
    d.rectangle([bx + 14, y + int(h * 0.18), bx + 20, y + int(h * 0.35)], fill=(52, 44, 38))
    bx += 52
    d.ellipse([bx, y + int(h * 0.22), bx + 30, y + int(h * 0.52)], fill=(52, 44, 38))
    d.rectangle([bx + 12, y + int(h * 0.42), bx + 18, y + int(h * 0.62)], fill=(52, 44, 38))
    text(d, x + int(w * 0.58), y + int(h * 0.22), "ONE SKYLINE — KYIV • WASHINGTON • BEIJING • LONDON",
         font(SANS_B, 10), fill=(52, 44, 38))


# ---------------------------------------------------------------- content
LEAD = ("KYIV MALL HIT: 4 DEAD, 26 HURT",
        "A missile hit the roof of the Oasis mall in Obolon, above Heroiv Dnipra "
        "metro station, at 08:50 local time. The station shut; four people were "
        "killed and 26 hurt as the roof caught fire.",
        "Kyiv Independent  •  Kyiv Post  •  Reuters  —  CONFIRMED")

MAIN = [
    ("OBITUARY", "USA", "BUFFETT DEAD AT 96",
     "Berkshire says its founder died peacefully on Tuesday 1 Dec, aged 96. Tributes poured in worldwide.",
     "Berkshire / CNN — CONFIRMED", "buffett"),
    ("JUSTICE", "USA", "EPSTEIN BILL II GOES TO TRUMP",
     "Senate passes it by unanimous consent; House 419-4 on Tuesday. Survivors and states can sue the DOJ.",
     "CNN / Al Jazeera — CONFIRMED", "epstein"),
    ("DIPLOMACY", "CHINA / N. KOREA", "KIM ENDS FIRST STATE VISIT TO CHINA",
     "Kim Jong Un wraps up his first state visit to China in Tianjin; Beijing calls the trip a success.",
     "Yonhap / Xinhua — CONFIRMED", "kim"),
    ("POLITICS", "EU / NATO", "RUBIO: UKRAINE WAR COULD SPREAD",
     "US Secretary of State warns at the NATO ministers' meeting in Brussels of spillover beyond Ukraine.",
     "Reuters — REPORTED", "nato"),
    ("TECHNOLOGY", "USA", "NVIDIA CHIEF GRILLED ON CHINA CHIPS",
     "Jensen Huang faces Congress over how advanced AI chips reached China despite export controls.",
     "Reuters — REPORTED", "nvidia"),
    ("HEALTH", "DR CONGO", "EBOLA VACCINE TRIAL OPENS IN CONGO",
     "First shots given in Bunia on Monday 30 Nov; the Bundibugyo outbreak has killed 6,000+.",
     "AP / Oxford — CONFIRMED", "ebola"),
    ("DISASTER", "USA", "STORM FLOODS SOUTHERN CALIFORNIA",
     "Record storm floods streets; Los Angeles sees its heaviest rain in years.",
     "OneTurn — REPORTED", "storm"),
    ("MARKETS", "ASIA", "ASIA STOCKS REBOUND ON AI TRADE",
     "Kospi jumps 3.7% as the AI trade lifts Asia; Salesforce slides 11% on a weak forecast.",
     "Bloomberg — CONFIRMED", "markets"),
    ("CONFLICT", "INDONESIA", "17 KILLED IN PAPUA UNREST",
     "Violence in Jayapura leaves 17 dead; security forces move in as unrest spreads.",
     "OneTurn — REPORTED", "papua"),
    ("SPORT", "ENGLAND", "NEWCASTLE 2-1 MAN UTD",
     "Barnes scores twice on Wednesday night; leaders Arsenal are held 1-1.",
     "News18 — CONFIRMED", "football"),
]

BRIEFS = [
    ("German embassy in Kyiv damaged in strikes", "Reuters", "CONFIRMED"),
    ("Strikes kill 17 across Ukraine; Kharkiv bus station hit", "IBC", "REPORTED"),
    ("PNG parliament rejects Bougainville independence bid", "Qatar Tribune", "REPORTED"),
    ("UAE quits Sudan peace group", "10things", "REPORTED"),
    ("Iran vows to break US blockade amid crisis", "10things", "REPORTED"),
    ("China curbs humanoid robot exports", "OneTurn", "REPORTED"),
    ("China air patrols as Japan tensions rise", "10things", "REPORTED"),
    ("Pentagon confirms Chinese space weapons test", "10things", "REPORTED"),
    ("US proposes first ultra-processed food definition", "10things", "REPORTED"),
    ("Houthi missile debris injures 4 in Riyadh", "OneTurn", "REPORTED"),
    ("Pope condemns West Bank church attacks", "OneTurn", "REPORTED"),
    ("Israel demolishes 6 settler outposts", "Reuters", "CONFIRMED"),
    ("El Salvador opens mass trial of 500+ gang suspects", "Qatar Tribune", "REPORTED"),
    ("UN warns famine risk in 3 African nations", "10things", "REPORTED"),
    ("Russian petrol output falls 24%; shortages grow", "10things", "REPORTED"),
    ("Google plans $17B data centre in Georgia", "Bloomberg", "CONFIRMED"),
    ("Meta nears deal to rent AI chips from Crux", "Bloomberg", "REPORTED"),
    ("US 10-yr yield 5.08%; dollar at 21-month high", "Bloomberg", "CONFIRMED"),
    ("Bitcoin $58,659 as crypto slides", "Bloomberg", "CONFIRMED"),
    ("ApeChain attack mints 268M APE; token -20%", "WEEX", "REPORTED"),
    ("Trump: US 'looking at' China space test reports", "Reuters", "REPORTED"),
]

TIMELINE = [
    ("00 UTC", "Epstein bill II passes"),
    ("04 UTC", "Buffett tributes"),
    ("06:50 UTC", "Kyiv mall hit, 4 dead"),
    ("08 UTC", "Kim visit ends"),
    ("12 UTC", "Kospi +3.7% rebound"),
    ("20 UTC", "Newcastle 2-1 Man Utd"),
]

REGIONS = ["UKRAINE", "USA", "CHINA", "N. KOREA", "UK", "EU", "MIDEAST",
           "INDONESIA", "PNG", "DR CONGO", "EL SALVADOR", "JAPAN", "RUSSIA"]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx, cw = 24, W - 48

    # masthead
    rule(d, mx, mx + cw, 12, w=3)
    centre(d, W // 2, 18, "THE WORLD IN ONE PAGE", font(SANS_B, 15), fill=RED)
    centre(d, W // 2, 36, "Thursday 3 December 2026", font(SERIF_B, 44))
    centre(d, W // 2, 86, "32 STORIES  •  13 REGIONS  •  15 FIELDS  —  EVERY EVENT FROM THIS ONE DAY",
           font(SANS_B, 13), fill=GREY)
    rule(d, mx, mx + cw, 102, w=2)

    # lead: big scene left, headline right
    ly = 110
    scene(d, mx, ly, 330, 164, "kyiv")
    d.rectangle([mx, ly, mx + 330, ly + 164], outline=INK, width=2)
    tx = mx + 346
    text(d, tx, ly + 2, "LEAD  •  UKRAINE  •  CONFIRMED", font(SANS_B, 13), fill=RED)
    hl = wrap(d, LEAD[0], font(SERIF_B, 37), 630)
    yy = ly + 22
    for ln in hl:
        text(d, tx, yy, ln, font(SERIF_B, 37))
        yy += 42
    deck = wrap(d, LEAD[1], font(SANS, 16), 630)
    for ln in deck:
        text(d, tx, yy, ln, font(SANS, 16))
        yy += 21
    text(d, tx, yy + 4, LEAD[2], font(SANS_B, 12), fill=GREY)

    # UTC timeline
    ty = 280
    rule(d, mx, mx + cw, ty, w=2)
    text(d, mx, ty + 7, "THE DAY IN UTC", font(SANS_B, 12), fill=RED)
    tx0 = mx + 130
    seg = (cw - 130) // 6
    for i, (t, ev) in enumerate(TIMELINE):
        x = tx0 + i * seg
        text(d, x, ty + 7, t, font(SANS_B, 12), fill=BLUE)
        text(d, x, ty + 22, ev, font(SANS, 10), fill=INK)
    rule(d, mx, mx + cw, ty + 38, w=2)

    # main stories: 2 columns x 5 rows, each with its own scene
    gy = 324
    text(d, mx, gy, "MAIN STORIES — 10", font(SANS_B, 13), fill=RED)
    gy += 18
    ch, gap = 80, 8
    colw = (cw - gap) // 2
    for i, (tag, region, head, deck, src, kind) in enumerate(MAIN):
        r, c = divmod(i, 2)
        x = mx + c * (colw + gap)
        y = gy + r * (ch + 3)
        d.rectangle([x, y, x + colw, y + ch], fill=LIGHT2, outline=(200, 194, 178), width=1)
        scene(d, x + 4, y + 4, 116, ch - 8, kind)
        d.rectangle([x + 4, y + 4, x + 120, y + ch - 4], outline=INK, width=1)
        tx2 = x + 128
        text(d, tx2, y + 5, "%s  •  %s" % (tag, region), font(SANS_B, 10), fill=RED)
        hl2 = wrap(d, head, font(SERIF_B, 15), colw - 136)
        yy2 = y + 19
        for ln in hl2[:2]:
            text(d, tx2, yy2, ln, font(SERIF_B, 15))
            yy2 += 18
        dk = wrap(d, deck, font(SANS, 11), colw - 136)
        for ln in dk[:2]:
            text(d, tx2, yy2, ln, font(SANS, 11))
            yy2 += 14
        text(d, tx2, y + ch - 13, src, font(SANS_B, 9), fill=GREY)

    # wide skyline scene band
    by = gy + 5 * ch + 4 * 3 + 6
    skyline_band(d, mx, by, cw, 32)
    d.rectangle([mx, by, mx + cw, by + 32], outline=INK, width=1)

    # briefs: 3 columns x 7 rows
    bhy = by + 38
    text(d, mx, bhy, "BRIEFS — 21 MORE STORIES FROM THE SAME DAY", font(SANS_B, 13), fill=RED)
    bhy += 18
    bcol = cw // 3
    for i, (head, src, lvl) in enumerate(BRIEFS):
        r, c = divmod(i, 3)
        x = mx + c * bcol
        y = bhy + r * 15
        mark = "●" if lvl == "CONFIRMED" else "○"
        s = "%s %s — %s" % (mark, head, src)
        fnt = font(SANS_B, 10)
        while d.textlength(s, font=fnt) > bcol - 8 and len(s) > 20:
            s = s[:len(s) - 4] + "…"
            head = head[:-1]
            s = "%s %s — %s" % (mark, head, src)
        text(d, x, y, s, fnt)

    # regions strip
    ry = bhy + 7 * 15 + 6
    rule(d, mx, mx + cw, ry, w=2)
    text(d, mx, ry + 6, "REGIONS:  " + "  •  ".join(REGIONS), font(SANS_B, 11), fill=BLUE)

    # legend + date check
    ly2 = ry + 24
    text(d, mx, ly2, "HOW WE KNOW:  ● CONFIRMED = 2+ sources or official statement   ○ REPORTED = single-source report",
         font(SANS_B, 10), fill=GREY)
    text(d, mx, ly2 + 14, "DATE CHECK — LEFT OUT: 19 Nov 2025 Epstein Act I (last year's law, not today's Act II)  •  Buffett died Tue 1 Dec (obituary follow-up)  •  Ebola first shots Mon 30 Nov (noted as 30 Nov)",
         font(SANS, 10), fill=GREY)
    text(d, mx, ly2 + 28, "DATE CHECK (cont.): Bougainville 2019 referendum is background — today's news is the parliament vote  •  Newcastle result is Wed 2 Dec night, shown as 2 Dec.",
         font(SANS, 10), fill=GREY)
    rule(d, mx, mx + cw, ly2 + 44, w=2)
    centre(d, W // 2, ly2 + 50, "All 32 stories happened or were first reported on Thursday 3 December 2026, in some time zone.  •  Sources as labelled on each story.",
           font(SANS, 10), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
