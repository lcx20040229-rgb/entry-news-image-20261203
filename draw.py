#!/usr/bin/env python3
"""news-image-20261203 v5: one-page newspaper front page for Thursday 3 Dec 2026.
Draws entry.png (1024x1024) with PIL only. Deterministic: no timestamps, no
randomness, fixed layout. Run: python3 draw.py  (writes entry.png next to this file)
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (26, 58, 107)
GREY = (90, 86, 76)
LIGHT = (233, 227, 210)
RULE = (120, 114, 98)

# ---------------------------------------------------------------- fonts
def _font(name, size):
    for p in (
        "/usr/share/fonts/truetype/dejavu/%s.ttf" % name,
        "/usr/share/fonts/TTF/%s.ttf" % name,
        "/usr/share/fonts/%s.ttf" % name,
    ):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def fb(size):
    return _font("DejaVuSans-Bold", size)


def fr(size):
    return _font("DejaVuSans", size)


# ---------------------------------------------------------------- helpers
def wrap(text, font, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_bold(draw, text, size, max_w, min_size=10):
    f = fb(size)
    while draw.textlength(text, font=f) > max_w and size > min_size:
        size -= 1
        f = fb(size)
    return f


# ---------------------------------------------------------------- content
LEAD_KICKER = "LEAD  \u2014  UKRAINE"
LEAD_HEAD = "KYIV COUNTS 24 DEAD IN A DAY OF STRIKES"
LEAD_DECK = (
    "Russian drones and missiles killed at least 24 people and wounded 90 in "
    "daytime raids on Wednesday, 10 of them in Kyiv and six at a bus station "
    "in Kharkiv. The blasts damaged the German embassy and the capital's "
    "125-year-old National Opera, where an orchestra musician was killed."
)
LEAD_FACTS = [
    "10 killed in the Kyiv region; 59 wounded in the capital",
    "6 killed at Kharkiv's main bus station, Zelensky calls it horrific",
    "Opera suspends shows after its theatre is damaged",
]
LEAD_SOURCE = "Sources: Al Jazeera / AFP / Kyiv Independent  \u2014  CONFIRMED"

# (num, field, headline, deck, source)
MAIN = [
    ("01", "WAR", "Kyiv mall hit again: 4 killed, 26 hurt",
     "Thursday strike on Obolon mall kills 4, wounds 26, a day after the raids.",
     "Kyiv Independent"),
    ("02", "CLIMATE", "November: first month ever past 2\u00b0C",
     "Copernicus: November averaged 2.05\u00b0C above 1850\u20131900, a record month.",
     "Copernicus / AFP"),
    ("03", "MIGRATION", "224 dead as migrant boat sinks off Mauritania",
     "Boat carried 395 from Senegal; 171 survived. Toll confirmed 2 Dec.",
     "BBC"),
    ("04", "US POLITICS", "Congress sends second Epstein bill to Trump",
     "Senate passes Epstein Files Transparency Act II; House 419\u20134.",
     "CNN / AP"),
    ("05", "DIPLOMACY", "Kim ends first state visit to China",
     "Three-day visit ends in Tianjin; Xi and Kim pledge deeper ties.",
     "Xinhua / Yonhap"),
    ("06", "JUSTICE", "Top court keeps ex-first lady's 5-year term",
     "Supreme Court upholds term for gifts-for-favours; total now 9 years.",
     "Yonhap"),
    ("07", "SPACE", "Clipper swings past Earth tonight",
     "Closest at 20:14 UTC, 3,140 km up, on the way to Jupiter.",
     "NASA"),
    ("08", "MARKETS", "Tributes pour in for Buffett, 96",
     "Berkshire said Buffett died peacefully on 1 Dec, aged 96.",
     "Berkshire Hathaway"),
    ("09", "SECURITY", "Rubio warns Ukraine war could spread",
     "At NATO, US warns of 'almost unimaginable' spillover dangers.",
     "Reuters"),
    ("10", "HEALTH", "First Bundibugyo Ebola vaccine on trial",
     "First jabs in Bunia; outbreak has killed 6,025 of 12,254 cases.",
     "AFP"),
]

BRIEFS = [
    "UKRAINE \u2014 Russia says 918 drones shot down overnight",
    "UKRAINE \u2014 Opera halts shows; musician, 80, killed",
    "UKRAINE \u2014 Zelensky calls bus-station strike horrific",
    "EU \u2014 Naval force boards ship in shadow-fleet sweep",
    "EU \u2014 Eight groups agree in Paris to win AI race",
    "MIDEAST \u2014 UN report (1 Dec): war crimes in Lebanon",
    "MIDEAST \u2014 UAE quits US-led Sudan peace group",
    "INDONESIA \u2014 Rare-earth reserves worth $260bn found",
    "INDONESIA \u2014 Worst fire season in a decade; 82m in haze",
    "PAPUA \u2014 Riots toll rises to 10; Prabowo urges calm",
    "DR CONGO \u2014 Gavi buys 1.5m Ebola vaccine doses",
    "EL SALVADOR \u2014 Bukele launches third-term re-election bid",
    "EL SALVADOR \u2014 Mass trial of 563 Barrio 18 members opens",
    "S. AFRICA \u2014 Ramaphosa: return what was stolen",
    "S. AFRICA \u2014 S&P restores investment-grade rating",
    "INDIA \u2014 MPs vote to expand parliament to fit 1.4bn",
    "INDIA \u2014 Top court panel rejects 100-m Aravalli rule",
    "INDIA \u2014 Gukesh draws with Sindarov in title race",
    "INDIA \u2014 Women's Champions Trophy opens vs England",
    "JAPAN \u2014 Services growth slows to six-month low",
    "JAPAN \u2014 Tokyo stays alert as China flies air patrols",
    "CHINA \u2014 Beijing curbs vulgar AI microdramas",
    "N. KOREA \u2014 Taekwondo joins UNESCO heritage list",
    "S. KOREA \u2014 Police raid man who threatened AI chatbot",
    "USA \u2014 Supreme Court split over assault-weapons ban",
    "USA \u2014 Court clears firing-squad execution of Hasan",
    "USA \u2014 BBC loses appeal in Trump $10bn lawsuit",
    "USA \u2014 OpenAI, Anthropic, Microsoft urge new encryption",
    "USA \u2014 Nvidia's Huang defends China chip sales",
    "USA \u2014 Tesla scraps AI4.5 chip, report says",
    "USA \u2014 Bad Bunny tops Spotify 2026 with 20bn streams",
    "USA \u2014 Actor Chi McBride dies, aged 65",
    "UK \u2014 Nurses begin industrial action over pay",
    "UK \u2014 Lightning strikes may rise 140% as Earth heats",
]

REGIONS = ["UKRAINE", "USA", "CHINA", "N. KOREA", "S. KOREA", "UK", "EU",
           "MIDEAST", "INDONESIA", "PAPUA", "DR CONGO", "EL SALVADOR",
           "S. AFRICA", "INDIA", "JAPAN"]

TIMELINE = ("05:31 UTC  Kyiv toll first reported  \u00b7  06:50 UTC  Mall strike in Kyiv  "
            "\u00b7  08:00 UTC  Kim's China visit ends  \u00b7  12:00 UTC  November 2.05\u00b0C confirmed  "
            "\u00b7  20:14 UTC  Clipper flies by")

DATE_CHECK = ("DATE CHECK \u2014 Counted as 3 Dec news: Ukraine strikes happened 2 Dec, first reported "
              "3 Dec morning \u00b7 November 2.05\u00b0C data reported 2\u20133 Dec \u00b7 Mauritania boat sank "
              "1 Dec, toll of 224 confirmed 2 Dec \u00b7 Buffett died 1 Dec, tributes 3 Dec \u00b7 UN Lebanon "
              "report out 1 Dec \u00b7 Ebola first jabs 30 Nov, reported 1 Dec.")
LEGEND = ("HOW TO READ \u2014 CONFIRMED: two or more major outlets  \u00b7  OFFICIAL: government, agency or "
          "company statement  \u00b7  REPORTED: single source or still developing")
SOURCES = ("SOURCES \u2014 AFP \u00b7 Al Jazeera \u00b7 BBC \u00b7 CNN \u00b7 Reuters \u00b7 Yonhap \u00b7 Xinhua \u00b7 "
           "Kyiv Independent \u00b7 Copernicus \u00b7 NASA \u00b7 Berkshire Hathaway")
FIELDS = ("FIELDS \u2014 War \u00b7 Diplomacy \u00b7 Climate \u00b7 Migration \u00b7 Space \u00b7 Justice \u00b7 "
          "US Pol. \u00b7 Markets \u00b7 Health \u00b7 Tech & AI \u00b7 Energy \u00b7 Culture \u00b7 Sport \u00b7 "
          "Environment \u00b7 Rights \u00b7 Education \u00b7 Trade \u00b7 Media \u00b7 Science \u00b7 Law")

# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x0, y0, x1, y1):
    """Kyiv street after the strikes: opera house, embassy, burning car, fire crew."""
    d.rectangle([x0, y0, x1, y1], fill=(58, 74, 96))
    d.rectangle([x0, y0, x1, y0 + 60], fill=(84, 96, 118))
    d.ellipse([x0 + 300, y0 + 14, x0 + 340, y0 + 54], fill=(232, 222, 190))
    for bx, bw, bh in ((0, 70, 90), (80, 55, 120), (300, 60, 100), (330, 45, 80)):
        d.rectangle([x0 + bx, y1 - 150 - bh, x0 + bx + bw, y1 - 150], fill=(44, 54, 72))
    ox0, oy0, ox1 = x0 + 88, y0 + 78, x0 + 268
    oy1 = y1 - 96
    d.polygon([(ox0 - 6, oy0), (ox0 + 90, oy0 - 34), (ox1 + 6, oy0)], fill=(214, 200, 168))
    d.rectangle([ox0, oy0, ox1, oy1], fill=(226, 214, 184))
    for cx in range(ox0 + 12, ox1 - 8, 26):
        d.rectangle([cx, oy0 + 8, cx + 12, oy1], fill=(196, 180, 146))
    d.rectangle([ox0, oy0 + 8, ox1, oy0 + 14], fill=(180, 164, 128))
    d.polygon([(ox1 - 34, oy0 + 20), (ox1, oy0 + 20), (ox1, oy0 + 78), (ox1 - 52, oy0 + 60)],
              fill=(52, 44, 38))
    d.rectangle([ox0 + 18, oy0 + 34, ox0 + 46, oy0 + 62], fill=(70, 84, 96))
    d.rectangle([ox0 + 58, oy0 + 34, ox0 + 86, oy0 + 62], fill=(70, 84, 96))
    d.rectangle([ox0 + 98, oy0 + 34, ox0 + 126, oy0 + 62], fill=(70, 84, 96))
    ex0, ey0, ex1 = x0 + 292, y0 + 108, x1 - 8
    ey1 = y1 - 96
    d.rectangle([ex0, ey0, ex1, ey1], fill=(168, 152, 122))
    d.rectangle([ex0 + 10, ey0 + 16, ex0 + 34, ey0 + 34], fill=(96, 96, 96))
    d.rectangle([ex0 + 44, ey0 + 16, ex0 + 68, ey0 + 34], fill=(96, 96, 96))
    d.rectangle([ex0 + 10, ey0 + 44, ex0 + 68, ey0 + 50], fill=(0, 0, 0))
    d.rectangle([ex0 + 10, ey0 + 50, ex0 + 68, ey0 + 56], fill=(200, 16, 16))
    d.rectangle([ex0 + 10, ey0 + 56, ex0 + 68, ey0 + 62], fill=(255, 206, 0))
    for sx, sw in ((x0 + 210, 26), (x0 + 250, 18), (x0 + 120, 14)):
        d.ellipse([sx, y0 + 30, sx + sw, y0 + 62], fill=(120, 118, 110))
        d.ellipse([sx + 6, y0 + 8, sx + sw + 10, y0 + 40], fill=(140, 138, 130))
    d.rectangle([x0, y1 - 96, x1, y1 - 30], fill=(64, 62, 58))
    d.rectangle([x0, y1 - 96, x1, y1 - 90], fill=(200, 196, 180))
    cx0, cy = x0 + 40, y1 - 92
    d.rectangle([cx0, cy, cx0 + 74, cy + 22], fill=(30, 30, 34))
    d.polygon([(cx0 + 12, cy), (cx0 + 26, cy - 16), (cx0 + 52, cy - 16), (cx0 + 62, cy)],
              fill=(52, 52, 58))
    d.polygon([(cx0 + 20, cy - 16), (cx0 + 30, cy - 40), (cx0 + 40, cy - 30), (cx0 + 46, cy - 44),
               (cx0 + 56, cy - 22), (cx0 + 62, cy - 16)], fill=(232, 110, 20))
    d.polygon([(cx0 + 28, cy - 14), (cx0 + 36, cy - 30), (cx0 + 44, cy - 14)], fill=(250, 200, 40))
    d.ellipse([cx0 + 12, cy + 18, cx0 + 26, cy + 32], fill=(10, 10, 10))
    d.ellipse([cx0 + 50, cy + 18, cx0 + 64, cy + 32], fill=(10, 10, 10))
    tx0, ty = x0 + 250, y1 - 96
    d.rectangle([tx0, ty, tx0 + 104, ty + 30], fill=(178, 24, 24))
    d.rectangle([tx0 + 70, ty - 16, tx0 + 104, ty], fill=(150, 18, 18))
    d.rectangle([tx0 + 74, ty - 12, tx0 + 100, ty - 2], fill=(180, 220, 235))
    d.ellipse([tx0 + 12, ty + 26, tx0 + 28, ty + 40], fill=(10, 10, 10))
    d.ellipse([tx0 + 78, ty + 26, tx0 + 94, ty + 40], fill=(10, 10, 10))
    d.ellipse([x0 + 150, y1 - 78, x0 + 166, y1 - 62], fill=(232, 196, 150))
    d.rectangle([x0 + 148, y1 - 62, x0 + 168, y1 - 30], fill=(30, 60, 120))
    d.rectangle([x0 + 148, y1 - 30, x0 + 156, y1 - 8], fill=(30, 30, 30))
    d.rectangle([x0 + 160, y1 - 30, x0 + 168, y1 - 8], fill=(30, 30, 30))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(17, 17, 17))
    d.text((x0 + 8, y1 - 25), "KYIV \u2014 Opera and embassy after the strikes. (Illustration)",
           font=fr(10), fill=(240, 236, 224))


def scene_boat(d, x0, y0, x1, y1):
    """Capsized migrant boat at sea, rescue boat alongside."""
    d.rectangle([x0, y0, x1, y1], fill=(16, 48, 84))
    d.rectangle([x0, y0, x1, y0 + 12], fill=(52, 96, 140))
    for wx in range(x0 + 4, x1 - 4, 22):
        d.arc([wx, y0 + 18, wx + 18, y0 + 30], start=0, end=180, fill=(140, 190, 220), width=2)
        d.arc([wx + 8, y0 + 34, wx + 26, y0 + 46], start=0, end=180, fill=(110, 160, 200), width=2)
    d.pieslice([x0 + 8, y0 + 22, x0 + 62, y0 + 52], start=180, end=360, fill=(120, 72, 32))
    d.rectangle([x0 + 8, y0 + 36, x0 + 62, y0 + 40], fill=(90, 54, 24))
    d.ellipse([x0 + 70, y0 + 30, x0 + 82, y0 + 42], outline=(255, 120, 40), width=3)
    d.ellipse([x0 + 88, y0 + 36, x0 + 94, y0 + 42], fill=(232, 196, 150))
    d.polygon([(x0 + 66, y0 + 40), (x0 + 106, y0 + 40), (x0 + 100, y0 + 50), (x0 + 72, y0 + 50)],
              fill=(220, 80, 20))
    d.rectangle([x0 + 78, y0 + 30, x0 + 94, y0 + 40], fill=(240, 240, 235))


def scene_clipper(d, x0, y0, x1, y1):
    """Europa Clipper over Earth's limb."""
    d.rectangle([x0, y0, x1, y1], fill=(8, 10, 24))
    for sx, sy in ((6, 6), (30, 12), (70, 4), (96, 14), (18, 20), (52, 22), (84, 26)):
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2], fill=(255, 255, 255))
    d.ellipse([x0 - 30, y1 - 26, x1 + 30, y1 + 60], fill=(30, 90, 180))
    d.ellipse([x0 - 30, y1 - 26, x1 + 30, y1 + 34], fill=(52, 120, 200))
    d.ellipse([x0 + 30, y1 - 14, x0 + 70, y1 - 4], fill=(235, 240, 245))
    d.ellipse([x0 + 74, y1 - 18, x0 + 100, y1 - 10], fill=(220, 230, 240))
    cx, cy = x0 + 54, y0 + 22
    d.rectangle([x0 + 6, cy - 2, x0 + 34, cy + 2], fill=(200, 160, 60))
    d.rectangle([x0 + 76, cy - 2, x0 + 104, cy + 2], fill=(200, 160, 60))
    d.rectangle([cx - 12, cy - 8, cx + 12, cy + 8], fill=(220, 190, 90))
    d.rectangle([cx - 12, cy - 8, cx + 12, cy - 2], fill=(240, 210, 120))
    d.polygon([(cx + 12, cy - 6), (cx + 22, cy), (cx + 12, cy + 6)], fill=(180, 140, 50))


def paste_scene(img, fn, x0, y0, x1, y1):
    """Draw a scene onto its own layer and paste it: anything outside the
    box is clipped instead of spilling over neighbouring cells."""
    w, h = x1 - x0, y1 - y0
    layer = Image.new("RGB", (w, h), (0, 0, 0))
    ld = ImageDraw.Draw(layer)
    fn(ld, 0, 0, w, h)
    img.paste(layer, (x0, y0))


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    warnings = []

    # masthead
    d.rectangle([0, 0, W, 6], fill=INK)
    d.text((14, 12), "THE WORLD TODAY", font=fb(46), fill=INK)
    d.text((W - 14, 22), "ONE DAY \u00b7 ONE PAGE", font=fb(13), fill=RED, anchor="ra")
    d.text((W - 14, 42), "No. 337 \u2014 Free", font=fr(12), fill=GREY, anchor="ra")
    d.line([14, 70, W - 14, 70], fill=INK, width=2)

    # dateline
    d.text((14, 78), "THURSDAY 3 DECEMBER 2026", font=fb(26), fill=INK)
    d.text((W - 14, 84), "45 STORIES  \u00b7  15 REGIONS  \u00b7  20 FIELDS", font=fb(12),
           fill=BLUE, anchor="ra")
    d.line([14, 106, W - 14, 106], fill=RULE, width=1)

    # UTC timeline
    d.text((14, 112), "THE DAY IN UTC", font=fb(11), fill=RED)
    tf = fr(11)
    while d.textlength(TIMELINE, font=tf) > W - 14 - 130 and tf.size > 9:
        tf = fr(tf.size - 1)
    d.text((130, 112), TIMELINE, font=tf, fill=INK)
    d.line([14, 128, W - 14, 128], fill=INK, width=2)

    # ---- LEAD
    lx0, lx1 = 14, 600
    ly = 138
    d.text((lx0, ly), LEAD_KICKER, font=fb(12), fill=RED)
    ly += 20
    head_lines = wrap(LEAD_HEAD, fb(33), lx1 - lx0, d)
    for ln in head_lines:
        d.text((lx0, ly), ln, font=fb(33), fill=INK)
        ly += 38
    ly += 2
    for ln in wrap(LEAD_DECK, fr(13), lx1 - lx0, d):
        d.text((lx0, ly), ln, font=fr(13), fill=INK)
        ly += 17
    ly += 6
    for f in LEAD_FACTS:
        d.text((lx0, ly), "\u2022  " + f, font=fr(12), fill=INK)
        ly += 16
    ly += 6
    d.line([lx0, ly, lx1, ly], fill=RULE, width=1)
    ly += 5
    d.text((lx0, ly), LEAD_SOURCE, font=fb(11), fill=BLUE)

    paste_scene(img, scene_kyiv, 614, 138, 1010, 396)
    d.line([14, 402, W - 14, 402], fill=INK, width=2)

    # ---- MAIN
    d.text((14, 410), "THE DAY IN TEN", font=fb(14), fill=INK)
    d.text((W - 14, 412), "Each story dated \u00b7 sources named", font=fr(11), fill=GREY, anchor="ra")
    row_y, row_h = 430, 58
    col_w = 490
    for i, (num, field, head, deck, src) in enumerate(MAIN):
        col = i % 2
        row = i // 2
        x0 = 14 + col * 506
        y0 = row_y + row * row_h
        scene = "boat" if num == "03" else ("clipper" if num == "07" else None)
        text_w = col_w - 40 if scene is None else col_w - 40 - 116
        d.text((x0, y0), num, font=fb(16), fill=RED)
        d.text((x0 + 34, y0 + 2), field, font=fb(10), fill=BLUE)
        src_x = x0 + col_w - 122 if scene is not None else x0 + col_w - 6
        d.text((src_x, y0 + 2), src, font=fr(9), fill=GREY, anchor="ra")
        hf = fit_bold(d, head, 15, text_w)
        hl = wrap(head, hf, text_w, d)
        hy = y0 + 18
        for ln in hl[:2]:
            d.text((x0 + 34, hy), ln, font=hf, fill=INK)
            hy += 17
        df = fr(11)
        while d.textlength(deck, font=df) > text_w and df.size > 9:
            df = fr(df.size - 1)
        if d.textlength(deck, font=df) > text_w:
            warnings.append("MAIN %s deck still wide" % num)
        d.text((x0 + 34, hy), deck, font=df, fill=(40, 40, 40))
        if scene == "boat":
            paste_scene(img, scene_boat, x0 + col_w - 116, y0 + 4, x0 + col_w - 8, y0 + 54)
        elif scene == "clipper":
            paste_scene(img, scene_clipper, x0 + col_w - 116, y0 + 4, x0 + col_w - 8, y0 + 54)
        if row < 4:
            d.line([x0, y0 + row_h - 4, x0 + col_w, y0 + row_h - 4], fill=LIGHT, width=1)
    d.line([14, 722, W - 14, 722], fill=INK, width=2)

    # ---- regions strip
    d.text((14, 730), "AROUND THE WORLD", font=fb(12), fill=INK)
    rx = 168
    chip_w = (W - 14 - rx) // 15
    for i, r in enumerate(REGIONS):
        x0 = rx + i * chip_w
        d.rectangle([x0 + 1, 730, x0 + chip_w - 1, 748], outline=RULE, fill=LIGHT)
        rf = fb(9)
        while d.textlength(r, font=rf) > chip_w - 6 and rf.size > 7:
            rf = fb(rf.size - 1)
        d.text((x0 + chip_w // 2, 733), r, font=rf, fill=INK, anchor="ma")
    d.line([14, 754, W - 14, 754], fill=RULE, width=1)

    # ---- BRIEFS
    d.text((14, 760), "BRIEFS \u2014 34 MORE STORIES FROM THE DAY", font=fb(13), fill=INK)
    d.text((W - 14, 762), "One line each", font=fr(11), fill=GREY, anchor="ra")
    col_x = [14, 356, 698]
    col_wb = 326
    row_hb = 15
    for i, b in enumerate(BRIEFS):
        col = i // 12
        row = i % 12
        x0 = col_x[col]
        y0 = 782 + row * row_hb
        bf = fr(11)
        while d.textlength(b, font=bf) > col_wb and bf.size > 9:
            bf = fr(bf.size - 1)
        if d.textlength(b, font=bf) > col_wb:
            warnings.append("BRIEF %d still wide: %s" % (i + 1, b))
        d.text((x0, y0), b, font=bf, fill=INK)

    # ---- footer
    d.line([14, 964, W - 14, 964], fill=INK, width=2)
    fy = 968
    for txt in (DATE_CHECK, LEGEND, SOURCES):
        for ln in wrap(txt, fr(9), W - 28, d):
            d.text((14, fy), ln, font=fr(9), fill=(60, 58, 50))
            fy += 10
    ff = fr(9)
    while d.textlength(FIELDS, font=ff) > W - 28 and ff.size > 7:
        ff = fr(ff.size - 1)
    d.text((14, fy), FIELDS, font=ff, fill=(60, 58, 50))
    fy += 10
    if fy > H - 2:
        warnings.append("footer overflows: fy=%d" % fy)

    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("WROTE %s %d bytes sha256=%s" % (OUT, len(data), hashlib.sha256(data).hexdigest()))
    print("COUNTS stories=%d regions=%d fields=20 scenes=3" % (1 + len(MAIN) + len(BRIEFS), len(REGIONS)))
    for w in warnings:
        print("WARNING " + w)
    if warnings:
        sys.exit(2)
    return 0


if __name__ == "__main__":
    sys.exit(build())
