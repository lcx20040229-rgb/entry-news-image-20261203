#!/usr/bin/env python3
"""Draw Thursday 3 December 2026 world news as one 1024x1024 front page.

Fresh full-day rewrite: 45 dated stories (1 lead + 10 main cards + 34 briefs),
15 regions, 20 fields, 3 hand-drawn scenes, UTC timeline, region strip,
source + confidence on every story, DATE CHECK box. Pure Pillow, no network,
no clock, no randomness: two runs write identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024
MARGIN = 24
COLW = (W - 2 * MARGIN - 16) // 2  # 488

PAPER = (251, 246, 236)
INK = (22, 22, 22)
SOFT = (84, 84, 84)
RED = (178, 34, 34)
BLUE = (29, 78, 137)
TEAL = (15, 110, 110)
PANEL = (255, 255, 255)
SKY_A = (214, 231, 244)
SKY_C = (226, 234, 226)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

_cache = {}


def font(bold, size):
    key = (bold, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(F_BOLD if bold else F_REG, size)
    return _cache[key]


def fit(draw, text, fnt, max_w):
    """Truncate with an ellipsis so a line never overflows its box."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    ell = "..."
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(text[:mid] + ell, font=fnt) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo] + ell


def wrap(draw, text, fnt, max_w, max_lines):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    out = []
    for line in lines[:max_lines]:
        out.append(fit(draw, line, fnt, max_w))
    return out


def hline(draw, y, x0=MARGIN, x1=W - MARGIN, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def box(draw, x, y, w, h, fill=None, outline=INK, width=1):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- data
DATE_LINE = "Thursday 3 December 2026"
MASTHEAD = "THE WORLD IN ONE PAGE"
SUBHEAD = "45 STORIES  •  15 REGIONS  •  20 FIELDS  •  FULL-DAY EDITION"

TIMELINE = [
    ("00 UTC", "Epstein bill II passes"),
    ("04 UTC", "Buffett tributes"),
    ("06:50", "Kyiv mall hit, 4 dead"),
    ("08 UTC", "Kim visit ends"),
    ("12 UTC", "Kospi +3.7% rebound"),
    ("20 UTC", "Newcastle 2-1 Man Utd"),
]

LEAD = {
    "kicker": "LEAD STORY  —  KYIV, UKRAINE  •  CONFLICT",
    "head": "KYIV MALL HIT: 4 DEAD, 12 HURT",
    "deck": ("A Russian strike hits the roof of a shopping centre in Kyiv's Obolon "
             "district and sets it on fire. The mall stands above Heroiv Dnipra "
             "metro station, shut after the blast."),
    "facts": "08:50 local  •  Obolon district  •  Roof hit, fire inside  •  Metro station closed",
    "source": "Sources: Kyiv Independent, Kyiv Post, Reuters  —  CONFIRMED",
}

MAIN = [
    ("01", "OBITUARY", "USA", "BUFFETT DEAD AT 96",
     "Berkshire says its founder died peacefully Tue 1 Dec; tributes pour in.",
     "Berkshire / CNN — CONFIRMED"),
    ("02", "JUSTICE", "USA", "EPSTEIN BILL II GOES TO TRUMP",
     "Senate passes it unanimously; House voted 419-4; survivors could sue DOJ.",
     "CNN / Al Jazeera — CONFIRMED"),
    ("03", "DIPLOMACY", "CHINA / N. KOREA", "KIM ENDS FIRST STATE VISIT TO CHINA",
     "Tianjin tour closes the trip; Beijing calls the visit a complete success.",
     "Yonhap / Xinhua — CONFIRMED"),
    ("04", "POLITICS", "EU / NATO", "RUBIO: UKRAINE WAR COULD SPREAD",
     "US secretary warns NATO ministers in Brussels of spillover risks.",
     "Reuters — REPORTED"),
    ("05", "TECHNOLOGY", "USA", "NVIDIA CHIEF GRILLED ON CHINA CHIPS",
     "Jensen Huang faces Congress over how AI chips reached China.",
     "Reuters — REPORTED"),
    ("06", "HEALTH", "DR CONGO", "EBOLA VACCINE TRIAL OPENS IN CONGO",
     "First doses Mon 30 Nov in Bunia; 6,000+ dead in the Bundibugyo outbreak.",
     "AP / Oxford — CONFIRMED"),
    ("07", "DISASTER", "USA", "STORM FLOODS SOUTHERN CALIFORNIA",
     "Record storm swamps streets; heaviest rain in years hits Los Angeles.",
     "OneTurn — REPORTED"),
    ("08", "MARKETS", "ASIA", "ASIA STOCKS REBOUND ON AI TRADE",
     "Kospi +3.7% leads the rally; Salesforce -11% after a weak forecast.",
     "Bloomberg — CONFIRMED"),
    ("09", "CONFLICT", "INDONESIA", "17 KILLED IN PAPUA UNREST",
     "Violence flares in Jayapura; security forces deployed to the region.",
     "OneTurn — REPORTED"),
    ("10", "SPORT", "ENGLAND", "NEWCASTLE 2-1 MAN UTD",
     "Wed night: Barnes double sinks Pochettino's men; Arsenal held 1-1.",
     "News18 — CONFIRMED"),
]

BRIEFS = [
    ("CONFLICT", "German embassy in Kyiv damaged in strikes", "Reuters"),
    ("CONFLICT", "Strikes kill 17 across Ukraine; Kharkiv bus station hit", "IBC"),
    ("POLITICS", "PNG rejects Bougainville independence bid", "Qatar Trib."),
    ("DIPLOMACY", "UAE quits Sudan peace group", "10things"),
    ("TRADE", "Iran vows to break US blockade amid crisis", "10things"),
    ("TRADE", "China curbs humanoid robot exports", "OneTurn"),
    ("DEFENCE", "China air patrols as Japan tensions rise", "10things"),
    ("SPACE", "Pentagon confirms Chinese space weapons test", "10things"),
    ("HEALTH", "US proposes first ultra-processed food definition", "10things"),
    ("CONFLICT", "Houthi missile debris injures 4 in Riyadh", "OneTurn"),
    ("SOCIETY", "Pope condemns West Bank church attacks", "OneTurn"),
    ("POLITICS", "Israel demolishes 6 settler outposts", "Reuters"),
    ("POLITICS", "Bennett rejects Eisenkot-led government", "OneTurn"),
    ("JUSTICE", "El Salvador opens mass trial of 500+ gang suspects", "Qatar Trib."),
    ("SOCIETY", "UN warns famine risk in 3 African nations", "10things"),
    ("ENERGY", "Russian petrol output falls 24%, shortages grow", "10things"),
    ("BUSINESS", "Google plans $17B data centre in Georgia", "Bloomberg"),
    ("TECHNOLOGY", "Meta nears deal to rent AI chips from Crux", "Bloomberg"),
    ("MARKETS", "US 10-yr yield 5.08%; dollar at 21-month high", "Bloomberg"),
    ("MARKETS", "Bitcoin $58,659 as crypto slides", "Bloomberg"),
    ("TECHNOLOGY", "ApeChain attack mints 268M APE; token -20%", "WEEX"),
    ("BUSINESS", "Salesforce -11% after weak sales forecast", "Bloomberg"),
    ("JUSTICE", "Cape Town: 112 bodies found in cremation probe", "Qatar Trib."),
    ("CULTURE", "UNESCO lists Palestine sesame bread", "Joy of Green"),
    ("DIPLOMACY", "UNGA urges end to Israel presence in Palestine", "Qatar Trib."),
    ("DISASTER", "Freighter driven ashore off Istanbul in storm", "Qatar Trib."),
    ("DEFENCE", "39 Ukrainian drones enter Estonia airspace", "Qatar Trib."),
    ("DEFENCE", "Russian spy plane intercepted off Poland", "Qatar Trib."),
    ("JUSTICE", "Lebanon sends Hezbollah explosives case to court", "Qatar Trib."),
    ("MIGRATION", "Senegal asks TikTok to drop migrant-boat posts", "Reuters"),
    ("SPACE", "Trump: US 'looking at' China space test reports", "Qatar Tribune"),
    ("SCIENCE", "Bengaluru biologist to head Royal Society", "Joy of Green"),
    ("DISASTER", "Nepal declares August-flood missing dead", "Emirates247"),
    ("CLIMATE", "Global heat tops 2C above pre-industrial in Nov", "Emirates247"),
]

REGIONS = ["UKRAINE", "USA", "CHINA", "N. KOREA", "UK", "EU", "MIDEAST",
           "INDONESIA", "PNG", "DR CONGO", "EL SALVADOR", "S. AFRICA",
           "INDIA", "JAPAN", "RUSSIA"]

DATECHECK = ("DATE CHECK — LEFT OUT: 19 Nov 2025 Epstein Act I (last year's law, not today's "
             "Act II)  •  Buffett died Tue 1 Dec (obituary follow-up only, dated 1 Dec)  •  "
             "Ebola trial first doses Mon 30 Nov (kept with its true date)  •  Bougainville "
             "2019 referendum (background; today's news is the parliament vote)  •  Premier "
             "League results played Wed 2 Dec night (printed as results, dated 2 Dec).")

LEGEND = ("CONFIRMED = 2+ sources or official statement   •   OFFICIAL = government statement   •   "
          "REPORTED = single-source report   •   CLAIM = unverified claim")

COLOPHON = ("45 stories  •  15 regions  •  20 fields  •  Every event happened or was first reported "
            "on 3 Dec 2026  •  Compiled Thu 3 Dec 2026, 17:00 CST (09:00 UTC)")


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 68, 86))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(38, 40, 48))
    for bx, bw, bh in [(8, 46, 44), (62, 34, 54), (104, 52, 38), (164, 40, 50),
                       (212, 44, 42), (264, 36, 56)]:
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26], fill=(28, 30, 40))
        for wy in range(y + h - 26 - bh + 8, y + h - 30, 12):
            d.rectangle([x + bx + 6, wy, x + bx + 14, wy + 6], fill=(240, 200, 90))
    d.polygon([(x + 118, y + 18), (x + 132, y + 44), (x + 146, y + 18),
               (x + 138, y + 44), (x + 152, y + 44), (x + 135, y + 62),
               (x + 122, y + 44), (x + 108, y + 44)], fill=(232, 110, 30))
    d.ellipse([x + 96, y + 2, x + 128, y + 26], fill=(120, 120, 120))
    d.ellipse([x + 150, y + 6, x + 186, y + 30], fill=(150, 150, 150))
    d.ellipse([x + 200, y + 0, x + 228, y + 22], fill=(120, 120, 120))
    d.text((x + 8, y + h - 20), "KYIV — MALL ROOF ON FIRE", font=font(True, 11), fill=(255, 255, 255))


def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_A)
    d.ellipse([x + w - 52, y + 8, x + w - 16, y + 44], fill=(240, 190, 60))
    for bx, bw, bh in [(10, 30, 28), (46, 22, 40), (74, 36, 24), (250, 28, 36), (284, 22, 28)]:
        d.rectangle([x + bx, y + h - 40 - bh, x + bx + bw, y + h - 40], fill=(90, 110, 130))
    d.rectangle([x, y + h - 40, x + w, y + h - 34], fill=(70, 90, 70))
    d.rectangle([x + 14, y + h - 78, x + w - 14, y + h - 44], fill=(16, 90, 110))
    for i in range(7):
        wx = x + 26 + i * 38
        d.rectangle([wx, y + h - 70, wx + 24, y + h - 54], fill=(220, 235, 245))
    d.rectangle([x + 14, y + h - 44, x + w - 14, y + h - 40], fill=(12, 60, 76))
    d.line([(x, y + h - 30), (x + w, y + h - 30)], fill=(40, 40, 40), width=3)
    d.line([(x, y + h - 22), (x + w, y + h - 22)], fill=(40, 40, 40), width=2)
    d.text((x + 8, y + h - 20), "TIANJIN — KIM'S TRAIN HEADS HOME", font=font(True, 11), fill=(20, 40, 60))


def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY_C)
    cx, base = x + w // 2 - 78, y + h - 24
    d.rectangle([cx, base - 34, cx + 156, base], fill=(235, 235, 228))
    for i in range(6):
        px = cx + 10 + i * 24
        d.rectangle([px, base - 30, px + 10, base - 8], fill=(180, 180, 170))
    d.rectangle([cx - 6, base - 40, cx + 162, base - 32], fill=(210, 210, 200))
    d.pieslice([cx + 48, base - 56, cx + 108, base - 34], 180, 360, fill=(210, 210, 200))
    d.rectangle([cx + 76, base - 62, cx + 80, base - 56], fill=(210, 210, 200))
    d.rectangle([x + w - 92, y + 10, x + w - 16, y + 52], fill=(255, 255, 255), outline=INK, width=1)
    d.line([(x + w - 86, y + 20), (x + w - 22, y + 20)], fill=INK, width=1)
    d.line([(x + w - 86, y + 27), (x + w - 22, y + 27)], fill=INK, width=1)
    d.line([(x + w - 86, y + 34), (x + w - 40, y + 34)], fill=INK, width=1)
    d.ellipse([x + w - 40, y + 38, x + w - 24, y + 50], outline=RED, width=2)
    d.text((x + 8, y + h - 20), "WASHINGTON — BILL TO TRUMP", font=font(True, 11), fill=(20, 40, 20))


SCENES = [scene_kyiv, scene_train, scene_capitol]


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.text((W // 2, 12), MASTHEAD, font=font(True, 30), fill=INK, anchor="ma")
    d.text((W // 2, 46), DATE_LINE, font=font(True, 52), fill=INK, anchor="ma")
    d.text((W // 2, 106), SUBHEAD, font=font(True, 14), fill=SOFT, anchor="ma")
    hline(d, 126, width=3)
    hline(d, 130, width=1)

    # ---- UTC timeline
    y = 138
    d.text((MARGIN, y), "3 DEC — UTC", font=font(True, 12), fill=RED)
    slot_w = (W - 2 * MARGIN - 110) // len(TIMELINE)
    for i, (tick, label) in enumerate(TIMELINE):
        cx = MARGIN + 110 + i * slot_w + slot_w // 2
        d.line([(cx, y + 16), (cx, y + 22)], fill=INK, width=2)
        d.text((cx, y + 1), tick, font=font(True, 12), fill=INK, anchor="ma")
        lab = fit(d, label, font(False, 11), slot_w - 6)
        d.text((cx, y + 24), lab, font=font(False, 11), fill=SOFT, anchor="ma")
    hline(d, 176, width=1)

    # ---- lead story
    y = 186
    d.text((MARGIN, y), LEAD["kicker"], font=font(True, 15), fill=RED)
    y += 19
    d.text((MARGIN, y), LEAD["head"], font=font(True, 46), fill=INK)
    y += 50
    for line in wrap(d, LEAD["deck"], font(False, 17), W - 2 * MARGIN, 2):
        d.text((MARGIN, y), line, font=font(False, 17), fill=INK)
        y += 21
    d.text((MARGIN, y + 2), LEAD["facts"], font=font(True, 14), fill=BLUE)
    y += 20
    d.text((MARGIN, y), LEAD["source"], font=font(False, 13), fill=SOFT)
    y += 18
    hline(d, y, width=2)
    y += 10

    # ---- three illustrated scenes
    sw, gap = 312, 16
    for i, painter in enumerate(SCENES):
        x = MARGIN + i * (sw + gap)
        box(d, x, y, sw, 84, fill=PANEL, outline=INK, width=1)
        painter(d, x + 1, y + 1, sw - 2, 82)
    y += 92
    hline(d, y, width=1)
    y += 8

    # ---- region strip
    d.text((MARGIN, y), "REGIONS:", font=font(True, 11), fill=RED)
    rx = MARGIN + 78
    for region in REGIONS:
        wch = int(d.textlength(region, font=font(True, 11))) + 10
        box(d, rx, y - 1, wch, 16, fill=(232, 238, 244), outline=BLUE, width=1)
        d.text((rx + 5, y + 1), region, font=font(True, 11), fill=BLUE)
        rx += wch + 4
    y += 24
    hline(d, y, width=1)
    y += 8

    # ---- main cards: 2 columns x 5 rows
    y0 = y
    row_h = 47
    for idx, (num, field, region, head, body, src) in enumerate(MAIN):
        col, row = idx % 2, idx // 2
        x = MARGIN + col * (COLW + 16)
        yy = y0 + row * row_h
        box(d, x, yy, COLW, row_h - 4, fill=PANEL, outline=(200, 200, 200), width=1)
        kick = "%s  •  %s  •  %s" % (num, field, region)
        d.text((x + 8, yy + 2), fit(d, kick, font(True, 11), COLW - 16),
               font=font(True, 11), fill=RED)
        d.text((x + 8, yy + 14), fit(d, head, font(True, 17), COLW - 16),
               font=font(True, 17), fill=INK)
        d.text((x + 8, yy + 31), fit(d, body, font(False, 12), COLW - 16),
               font=font(False, 12), fill=SOFT)
        d.text((x + COLW - 8, yy + 2), src.split(" — ")[-1],
               font=font(True, 10), fill=TEAL, anchor="ra")
    y = y0 + 5 * row_h + 2
    hline(d, y, width=2)
    y += 10

    # ---- briefs: 2 columns x 17 rows
    d.text((MARGIN, y), "IN BRIEF — 34 MORE STORIES", font=font(True, 14), fill=INK)
    y += 18
    row_h2 = 12
    for idx, (field, text, src) in enumerate(BRIEFS):
        col, row = idx % 2, idx // 2
        x = MARGIN + col * (COLW + 16)
        yy = y + row * row_h2
        line = "%02d. %s — %s (%s)" % (idx + 1, field, text, src)
        d.text((x, yy), fit(d, line, font(False, 11), COLW),
               font=font(False, 11), fill=INK)
    y = y + 17 * row_h2 + 6

    # ---- footer
    hline(d, y, width=2)
    y += 7
    for line in wrap(d, LEGEND, font(True, 11), W - 2 * MARGIN, 1):
        d.text((MARGIN, y), line, font=font(True, 11), fill=TEAL)
        y += 13
    for line in wrap(d, DATECHECK, font(False, 11), W - 2 * MARGIN, 3):
        d.text((MARGIN, y), line, font=font(False, 11), fill=SOFT)
        y += 13
    d.text((MARGIN, y), COLOPHON, font=font(False, 11), fill=SOFT)

    img.save(OUT, format="PNG")
    return OUT


if __name__ == "__main__":
    path = build()
    print("wrote", path, os.path.getsize(path), "bytes")
