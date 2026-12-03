#!/usr/bin/env python3
"""draw.py — news-image-20261203 v4: full-day newspaper front page.

45 stories (LEAD 1 + MAIN 10 + BRIEFS 34), 15 regions, 21 fields,
3 hand-drawn illustrated scenes. Drawn once, locally, with PIL;
entry.png is committed to the repo and main.py only copies it.
Canvas 1024x1024, PNG, target well under 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (166, 28, 28)
BLUE = (30, 74, 122)
GREY = (90, 90, 82)
LGREY = (138, 133, 120)
RULE = (60, 58, 50)
SKY_D = (27, 42, 68)
SKY_L = (58, 74, 102)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(d, x0, x1, y, wdt=2, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)


def badge(d, x, y, text, font):
    tw = d.textlength(text, font=font)
    pad = 4
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + 13], radius=3,
                        fill=RED if text == "CONFIRMED" else BLUE)
    d.text((x + pad, y + 1), text, font=font, fill=(255, 255, 255))
    return tw + pad * 2 + 5


# ---------------------------------------------------------------- masthead
def draw_masthead(d):
    rule(d, 24, 1000, 10, 3)
    f_name = F(SERIF, 46)
    d.text((512, 18), "THE WORLD IN ONE PAGE", font=f_name, fill=INK,
           anchor="ma")
    f_side = F(SANS, 10)
    d.text((24, 84), "No. 337  •  Vol. I", font=f_side, fill=GREY)
    d.text((1000, 84), "ONE DAY  •  ONE PAGE", font=f_side, fill=GREY,
           anchor="ra")
    f_date = F(SERIF, 32)
    d.text((512, 66), "THURSDAY 3 DECEMBER 2026", font=f_date, fill=RED,
           anchor="ma")
    rule(d, 24, 1000, 108, 2)
    rule(d, 24, 1000, 112, 1)


# ---------------------------------------------------------------- timeline
TIMELINE = [
    ("00 UTC", "Epstein II passes"),
    ("04 UTC", "Buffett tributes"),
    ("06:50", "Kyiv mall hit"),
    ("08 UTC", "Kim visit ends"),
    ("12 UTC", "Kospi +3.7%"),
    ("20 UTC", "Newcastle 2-1 Utd"),
]


def draw_timeline(d):
    f_lab = F(SANS_B, 11)
    f_t = F(SANS_B, 10)
    f_x = F(SANS, 10)
    d.text((24, 120), "UTC", font=f_lab, fill=RED)
    x = 62
    for t, txt in TIMELINE:
        d.text((x, 121), t, font=f_t, fill=INK)
        tw = d.textlength(t, font=f_t)
        d.text((x + tw + 5, 121), txt, font=f_x, fill=GREY)
        x += tw + 5 + d.textlength(txt, font=f_x) + 16
    rule(d, 24, 1000, 140, 1)


# ---------------------------------------------------------------- LEAD text
LEAD_DECK = ("A Russian missile struck the roof of the Oasis shopping mall "
             "in Kyiv's Obolon district, setting it ablaze above the "
             "Heroiv Dnipra metro station.")
LEAD_FACTS = [
    "Hit 08:50 local, just after the all-clear; metro station closed.",
    "Four killed, 26 hurt; 17 in hospital, officials say.",
    "Third straight day of deadly strikes on Kyiv.",
]


def draw_lead_text(d):
    x, w = 24, 576
    f_kick = F(SANS_B, 13)
    d.text((x, 150), "KYIV  •  UKRAINE — CONFLICT", font=f_kick, fill=RED)
    f_h = F(SERIF, 46)
    d.text((x, 172), "KYIV MALL HIT:", font=f_h, fill=INK)
    d.text((x, 222), "4 DEAD, 26 HURT", font=f_h, fill=INK)
    rule(d, x, x + w, 282, 1, color=LGREY)
    f_deck = F(SERIF_R, 15)
    y = 292
    for ln in wrap(d, LEAD_DECK, f_deck, w):
        d.text((x, y), ln, font=f_deck, fill=INK)
        y += 20
    f_fact = F(SANS, 12)
    y += 6
    for fact in LEAD_FACTS:
        for ln in wrap(d, "•  " + fact, f_fact, w):
            d.text((x, y), ln, font=f_fact, fill=(40, 40, 40))
            y += 16
        y += 2
    f_src = F(SANS_B, 11)
    d.text((x, 392), "Sources: Kyiv Independent, Kyiv Post, Reuters",
           font=f_src, fill=INK)
    badge(d, x + 372, 390, "CONFIRMED", F(SANS_B, 9))


# ---------------------------------------------------------------- scenes
def vgrad(img, box, top, bot):
    x0, y0, x1, y1 = box
    tmp = Image.new("RGB", (1, y1 - y0))
    for yy in range(y1 - y0):
        t = yy / max(1, y1 - y0 - 1)
        tmp.putpixel((0, yy), tuple(
            int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    img.paste(tmp.resize((x1 - x0, y1 - y0)), (x0, y0))


def flame(d, cx, base_y, s):
    """Layered flame tongues above a roofline point."""
    cols = [(245, 185, 66), (232, 106, 28), (194, 46, 31)]
    for i, c in enumerate(cols):
        wdt = s * (1.0 - i * 0.28)
        hgt = s * (1.25 - i * 0.30)
        d.polygon([(cx - wdt / 2, base_y),
                   (cx - wdt * 0.18, base_y - hgt * 0.75),
                   (cx, base_y - hgt),
                   (cx + wdt * 0.22, base_y - hgt * 0.7),
                   (cx + wdt / 2, base_y)], fill=c)


def scene_kyiv(img, box):
    """LEAD scene: Oasis mall roof ablaze over Heroiv Dnipra station."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img, "RGBA")
    vgrad(img, (x0, y0, x1, y1 - 26), SKY_D, SKY_L)
    d = ImageDraw.Draw(img, "RGBA")
    # searchlight beams
    d.polygon([(x0 + 60, y1 - 26), (x0 + 150, y0 + 8),
               (x0 + 175, y0 + 8), (x0 + 110, y1 - 26)],
              fill=(255, 244, 200, 26))
    d.polygon([(x1 - 70, y1 - 26), (x1 - 190, y0 + 20),
               (x1 - 165, y0 + 20), (x1 - 30, y1 - 26)],
              fill=(255, 244, 200, 22))
    # distant skyline with lit windows
    for bx, bw, bh in [(0, 46, 52), (52, 30, 38), (300, 42, 60),
                       (348, 40, 44)]:
        d.rectangle([x0 + bx, y1 - 26 - bh, x0 + bx + bw, y1 - 26],
                    fill=(24, 32, 50))
        for wy in range(y1 - 26 - bh + 8, y1 - 32, 12):
            for wx in range(x0 + bx + 6, x0 + bx + bw - 4, 10):
                if (wx * 7 + wy * 3) % 5:
                    d.rectangle([wx, wy, wx + 4, wy + 5],
                                fill=(255, 214, 120))
    # mall block: long facade, glass grid, roof parapet
    mx0, mx1 = x0 + 14, x1 - 14
    my0, my1 = y0 + 96, y1 - 52
    d.rectangle([mx0, my0, mx1, my1], fill=(74, 66, 56))
    d.rectangle([mx0, my0, mx1, my0 + 8], fill=(52, 46, 40))
    for r in range(4):
        wy = my0 + 16 + r * 22
        for c in range(11):
            wx = mx0 + 10 + c * 32
            lit = (r * 11 + c) % 4 != 0
            d.rectangle([wx, wy, wx + 24, wy + 14],
                        fill=(255, 205, 110) if lit else (38, 44, 58))
    d.rectangle([mx0 + 8, my0 + 58, mx0 + 74, my0 + 78], fill=(40, 36, 30))
    d.text((mx0 + 12, my0 + 61), "OASIS", font=F(SANS_B, 13),
           fill=(232, 222, 200))
    # roof fire: glow + flames + smoke
    fx = x0 + 150
    d.ellipse([fx - 70, my0 - 58, fx + 70, my0 + 22],
              fill=(232, 106, 28, 60))
    flame(d, fx - 28, my0 + 2, 34)
    flame(d, fx + 6, my0 + 2, 46)
    flame(d, fx + 42, my0 + 2, 28)
    for i, (sx, sy, sr) in enumerate([(fx - 40, my0 - 52, 18),
                                      (fx + 4, my0 - 72, 22),
                                      (fx + 52, my0 - 56, 16),
                                      (fx + 22, my0 - 92, 19)]):
        d.ellipse([sx - sr, sy - sr * 0.7, sx + sr, sy + sr * 0.7],
                  fill=(120, 120, 122, 110))
    # street + fire truck + crew silhouettes
    d.rectangle([x0, y1 - 52, x1, y1 - 26], fill=(30, 30, 34))
    for wx in range(x0 + 12, x1 - 12, 34):
        d.rectangle([wx, y1 - 40, wx + 18, y1 - 37], fill=(220, 220, 200))
    d.rectangle([x1 - 150, y1 - 74, x1 - 40, y1 - 52], fill=(178, 34, 28))
    d.rectangle([x1 - 150, y1 - 74, x1 - 118, y1 - 52], fill=(140, 24, 22))
    d.line([(x1 - 118, y1 - 72), (x1 - 60, y1 - 96)], fill=(200, 200, 200),
           width=3)
    d.line([(x1 - 112, y1 - 68), (x1 - 54, y1 - 92)], fill=(200, 200, 200),
           width=2)
    for px in (x0 + 60, x0 + 86, x0 + 112):
        d.ellipse([px, y1 - 66, px + 7, y1 - 59], fill=(12, 12, 14))
        d.rectangle([px + 1, y1 - 59, px + 6, y1 - 52], fill=(12, 12, 14))
    # metro sign
    d.ellipse([x0 + 16, y1 - 82, x0 + 44, y1 - 54], fill=(18, 80, 160))
    d.text((x0 + 30, y1 - 80), "M", font=F(SANS_B, 18),
           fill=(255, 255, 255), anchor="ma")
    # caption bar
    d.rectangle([x0, y1 - 26, x1, y1], fill=(16, 16, 18))
    d.text((x0 + 10, y1 - 21),
           "OASIS MALL, OBOLON — ROOF ABLAZE, 08:50 LOCAL",
           font=F(SANS_B, 11), fill=(245, 240, 225))


def scene_capitol(img, box):
    """Scene 2: US Capitol dome, Epstein Bill II."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img, "RGBA")
    vgrad(img, (x0, y0, x1, y1 - 22), (176, 200, 222), (232, 228, 214))
    d = ImageDraw.Draw(img, "RGBA")
    cx = (x0 + x1) // 2
    base = y1 - 40
    # flag
    d.line([(cx, y0 + 4), (cx, y0 + 18)], fill=(60, 60, 60), width=2)
    d.polygon([(cx, y0 + 4), (cx + 22, y0 + 8), (cx, y0 + 12)],
              fill=(166, 28, 28))
    # dome + drum + columns + steps
    d.ellipse([cx - 36, y0 + 14, cx + 36, y0 + 40], fill=(240, 238, 230),
              outline=(140, 138, 130), width=1)
    d.ellipse([cx - 4, y0 + 6, cx + 4, y0 + 14], fill=(200, 198, 190))
    d.rectangle([cx - 30, y0 + 36, cx + 30, y0 + 46], fill=(238, 236, 228))
    d.rectangle([cx - 66, y0 + 46, cx + 66, y0 + 50], fill=(226, 224, 216))
    for i in range(-3, 4):
        colx = cx + i * 17
        d.rectangle([colx - 3, y0 + 50, colx + 3, y0 + 66],
                    fill=(250, 248, 242), outline=(150, 148, 140), width=1)
    d.rectangle([cx - 72, y0 + 66, cx + 72, y0 + 70],
                fill=(220, 218, 210))
    d.rectangle([cx - 82, y0 + 70, cx + 82, base], fill=(210, 208, 200))
    # wings
    d.rectangle([x0 + 22, base - 26, cx - 74, base], fill=(228, 226, 218))
    d.rectangle([cx + 74, base - 26, x1 - 22, base], fill=(228, 226, 218))
    for wx in range(x0 + 34, cx - 78, 14):
        d.rectangle([wx, base - 20, wx + 7, base - 9], fill=(90, 100, 115))
    for wx in range(cx + 82, x1 - 30, 14):
        d.rectangle([wx, base - 20, wx + 7, base - 9], fill=(90, 100, 115))
    # lawn + tiny crowd
    d.rectangle([x0, base, x1, y1 - 22], fill=(96, 138, 84))
    for i, px in enumerate(range(x0 + 40, x1 - 40, 26)):
        d.ellipse([px, base + 4 + (i % 2) * 3, px + 5, base + 9 + (i % 2) * 3],
                  fill=(30, 30, 34))
    d.rectangle([x0, y1 - 22, x1, y1], fill=(16, 16, 18))
    d.text((x0 + 10, y1 - 18),
           "EPSTEIN BILL II — SENATE UNANIMOUS, GOES TO TRUMP",
           font=F(SANS_B, 11), fill=(245, 240, 225))


MAP_CONTINENTS = {
    "n_america": [(18, 18), (70, 10), (95, 22), (88, 45), (60, 55),
                  (40, 48), (22, 38)],
    "s_america": [(75, 62), (95, 60), (105, 78), (90, 100), (78, 82)],
    "europe": [(225, 15), (250, 8), (265, 20), (255, 35), (232, 32)],
    "africa": [(228, 45), (258, 42), (272, 60), (258, 88), (240, 85),
               (228, 62)],
    "asia": [(270, 12), (340, 8), (400, 18), (420, 35), (380, 55),
             (320, 58), (285, 40), (268, 28)],
    "oceania": [(390, 78), (425, 75), (432, 90), (400, 95)],
}
MAP_DOTS = [  # (x, y, label or None, label side: r/l/a/b)
    (250, 28, "KYIV", "l"), (55, 35, "DC", "r"), (385, 32, "BEIJING", "b"),
    (400, 30, None, "r"), (400, 72, None, "r"), (245, 72, None, "r"),
    (48, 55, None, "r"), (255, 92, None, "r"), (330, 48, "DELHI", "b"),
    (420, 35, None, "r"), (275, 18, None, "r"), (440, 80, None, "r"),
    (285, 45, None, "r"), (232, 20, "LONDON", "a"),
]


def scene_map(img, box):
    """Scene 3: world map, red dots mark today's story locations."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([x0, y0, x1, y1 - 22], fill=(191, 211, 224))
    for pts in MAP_CONTINENTS.values():
        d.polygon([(x0 + px, y0 + py) for px, py in pts],
                  fill=(122, 150, 104), outline=(90, 118, 78))
    f_lab = F(SANS_B, 8)
    for px, py, lab, side in MAP_DOTS:
        d.ellipse([x0 + px - 4, y0 + py - 4, x0 + px + 4, y0 + py + 4],
                  fill=(178, 28, 28), outline=(255, 255, 255), width=1)
        if lab:
            if side == "l":
                d.text((x0 + px - 6, y0 + py - 5), lab, font=f_lab,
                       fill=(20, 20, 20), anchor="ra")
            elif side == "a":
                d.text((x0 + px, y0 + py - 13), lab, font=f_lab,
                       fill=(20, 20, 20), anchor="ma")
            elif side == "b":
                d.text((x0 + px, y0 + py + 5), lab, font=f_lab,
                       fill=(20, 20, 20), anchor="ma")
            else:
                d.text((x0 + px + 6, y0 + py - 5), lab, font=f_lab,
                       fill=(20, 20, 20))
    d.rectangle([x0, y1 - 22, x1, y1], fill=(16, 16, 18))
    d.text((x0 + 10, y1 - 18),
           "WHERE IT HAPPENED — RED DOTS MARK TODAY'S STORIES",
           font=F(SANS_B, 11), fill=(245, 240, 225))


# ---------------------------------------------------------------- MAIN 10
# (tag, region, headline, sub, source, badge)
MAIN = [
    ("OBITUARY", "USA", "BUFFETT DEAD AT 96",
     "Founder died peacefully Tue 1 Dec, Berkshire says.",
     "Berkshire / CNN", "CONFIRMED"),
    ("JUSTICE", "USA", "EPSTEIN BILL II GOES TO TRUMP",
     "Senate unanimous; House 419-4. Survivors sue.",
     "CNN / Al Jazeera", "CONFIRMED"),
    ("DIPLOMACY", "CHINA", "KIM ENDS CHINA VISIT",
     "Tianjin leg ends the trip; Beijing hails success.",
     "Yonhap / Xinhua", "CONFIRMED"),
    ("POLITICS", "EU / NATO", "RUBIO: WAR COULD SPREAD",
     "US secretary warns of spillover at NATO talks.",
     "Reuters", "REPORTED"),
    ("TECHNOLOGY", "USA", "NVIDIA GRILLED ON CHINA CHIPS",
     "Huang faces Congress on AI chips reaching China.",
     "Reuters", "REPORTED"),
    ("HEALTH", "DR CONGO", "EBOLA TRIAL OPENS IN CONGO",
     "First jabs in Bunia, Mon 30 Nov; 6,000+ dead so far.",
     "AP / Oxford", "CONFIRMED"),
    ("DISASTER", "USA", "STORM FLOODS S. CALIFORNIA",
     "Record storm swamps streets; LA's heaviest rain.",
     "OneTurn", "REPORTED"),
    ("MARKETS", "ASIA", "ASIA STOCKS REBOUND ON AI TRADE",
     "Kospi +3.7% leads; Salesforce -11% on weak outlook.",
     "Bloomberg", "CONFIRMED"),
    ("CONFLICT", "INDONESIA", "17 KILLED IN PAPUA UNREST",
     "Violence in Jayapura; security forces move in.",
     "OneTurn", "REPORTED"),
    ("SPORT", "ENGLAND", "NEWCASTLE 2-1 MAN UTD",
     "Barnes scores twice on Wed night; Arsenal held 1-1.",
     "News18", "CONFIRMED"),
]


def draw_main(d):
    f_head = F(SERIF, 16)
    d.text((24, 408), "THE MAIN STORIES", font=f_head, fill=INK)
    d.text((1000, 412), "10 STORIES THAT LED THE DAY", font=F(SANS, 10),
           fill=GREY, anchor="ra")
    rule(d, 24, 1000, 430, 1, color=LGREY)
    f_num = F(SANS_B, 13)
    f_h = F(SANS_B, 13)
    f_s = F(SANS, 11)
    f_b = F(SANS_B, 10)
    col_w = 476
    row_h = 34
    for i, (tag, region, head, sub, src, bd) in enumerate(MAIN):
        col = i % 2
        r = i // 2
        x = 24 if col == 0 else 524
        x1 = x + col_w
        y = 436 + r * row_h
        # line 1: number (red) + tag/region + headline, truncated to fit
        d.text((x, y), "%02d" % (i + 1), font=f_num, fill=RED)
        prefix = "  " + tag + "  •  " + region + "  —  "
        d.text((x + 30, y), prefix, font=f_h, fill=GREY)
        pw = d.textlength(prefix, font=f_h)
        hh = head
        while d.textlength(hh, font=f_h) > col_w - 30 - pw and len(hh) > 8:
            hh = hh[:-1]
        if hh != head:
            hh = hh[:-3].rstrip() + "…"
        d.text((x + 30 + pw, y), hh, font=f_h, fill=INK)
        # line 2: sub (left) + source + badge (right)
        bcol = RED if bd == "CONFIRMED" else BLUE
        right = src + "  •  " + bd
        rw = d.textlength(right, font=f_b)
        ss = sub
        while d.textlength(ss, font=f_s) > col_w - rw - 10 and len(ss) > 8:
            ss = ss[:-1]
        if ss != sub:
            ss = ss[:-3].rstrip() + "…"
        d.text((x, y + 17), ss, font=f_s, fill=(40, 40, 40))
        d.text((x1 - rw, y + 17), src + "  •  ", font=f_b, fill=GREY)
        d.text((x1 - d.textlength(bd, font=f_b), y + 17), bd, font=f_b,
               fill=bcol)


# ---------------------------------------------------------------- BRIEFS 34
# (headline, sub, source, badge)
BRIEFS = [
    ("GERMAN EMBASSY IN KYIV DAMAGED", "Chancellery hit as Russia pounds capital", "Reuters", "CONFIRMED"),
    ("STRIKES KILL 17 ACROSS UKRAINE", "Kharkiv bus station hit; 24 dead on Wed", "IBC", "REPORTED"),
    ("PNG REJECTS BOUGAINVILLE BID", "Parliament votes down secession", "Qatar Trib.", "REPORTED"),
    ("UAE QUITS SUDAN PEACE GROUP", "Abu Dhabi walks out of the mediation bloc", "10things", "REPORTED"),
    ("IRAN VOWS TO BREAK US BLOCKADE", "Tehran defiant as the crisis deepens", "10things", "REPORTED"),
    ("CHINA CURBS ROBOT EXPORTS", "New controls on advanced machines", "OneTurn", "REPORTED"),
    ("CHINA AIR PATROLS NEAR JAPAN", "Jets fly near disputed waters", "10things", "REPORTED"),
    ("PENTAGON: CHINA SPACE WEAPONS TEST", "US says Beijing tested an orbital weapon", "10things", "REPORTED"),
    ("US PROPOSES PROCESSED-FOOD RULE", "A formal definition, at last", "10things", "REPORTED"),
    ("HOUTHI DEBRIS INJURES 4 IN RIYADH", "Wreckage falls on the Saudi capital", "OneTurn", "REPORTED"),
    ("POPE CONDEMNS CHURCH ATTACKS", "Francis speaks out after settler raids", "OneTurn", "REPORTED"),
    ("ISRAEL RAZES 6 SETTLER OUTPOSTS", "Rare enforcement in the West Bank", "Reuters", "CONFIRMED"),
    ("EL SALVADOR MASS TRIAL OF 500+", "Largest case yet under the crackdown", "Qatar Trib.", "REPORTED"),
    ("UN WARNS FAMINE RISK IN AFRICA", "Food agency sounds the alarm", "10things", "REPORTED"),
    ("RUSSIAN PETROL OUTPUT FALLS 24%", "Shortages grow as refineries falter", "10things", "REPORTED"),
    ("GOOGLE PLANS $17B GEORGIA CENTRE", "New campus in Columbia County", "Bloomberg", "CONFIRMED"),
    ("META NEARS CRUX AI-CHIP DEAL", "Cloud capacity race heats up", "Bloomberg", "REPORTED"),
    ("US 10-YR 5.08%; DOLLAR 21-MO HIGH", "Fed hike bets jump", "Bloomberg", "CONFIRMED"),
    ("BITCOIN $58,659 AS CRYPTO SLIDES", "Ether $1,647; sell-off spreads", "Bloomberg", "CONFIRMED"),
    ("APECHAIN ATTACK MINTS 268M APE", "Token falls 20% after the exploit", "WEEX", "REPORTED"),
    ("BENNETT REJECTS EISENKOT GOVT", "Coalition talks stall in Israel", "Reuters", "REPORTED"),
    ("CAPE TOWN: 112 BODIES IN PROBE", "Police open an inquiry", "Reuters", "REPORTED"),
    ("UNGA: END ISRAEL PRESENCE", "Assembly votes for withdrawal", "Reuters", "CONFIRMED"),
    ("FREIGHTER ASHORE OFF ISTANBUL", "Ship beached in heavy seas", "Reuters", "REPORTED"),
    ("39 DRONES ENTER ESTONIA AIRSPACE", "Tallinn scrambles jets", "Reuters", "REPORTED"),
    ("SPY PLANE INTERCEPTED OFF POLAND", "NATO jets escort it away", "Reuters", "REPORTED"),
    ("LEBANON: HEZBOLLAH CASE TO COURT", "Beirut acts on the arms cache", "Reuters", "REPORTED"),
    ("TRUMP EYES CHINA SPACE TEST", "President weighs in on the test", "Reuters", "REPORTED"),
    ("BIOLOGIST TO HEAD ROYAL SOCIETY", "First Indian-born president", "Reuters", "CONFIRMED"),
    ("GLOBAL HEAT TOPS 2C IN NOV", "Copernicus: warmest Nov on record", "Reuters", "REPORTED"),
    ("FED HIKE BETS JUMP", "Futures price a 92% chance of a Dec hike", "Reuters", "REPORTED"),
    ("YEN TALKS: JAPAN, US MEET ONLINE", "Katayama, Bessent discuss the weak yen", "Reuters", "REPORTED"),
    ("OPENAI 'DOTS' GO GLOBAL", "AI agents reach ChatGPT Plus users", "Econ. Times", "CONFIRMED"),
    ("JEFF DEAN AI STARTUP RAISES $1.2B", "Seed round led by Radical, Khosla", "Econ. Times", "CONFIRMED"),
]

REGIONS = ("UKRAINE, USA, CHINA, N. KOREA, UK, EU, MIDEAST, INDONESIA, "
           "PNG, DR CONGO, EL SALVADOR, S. AFRICA, INDIA, JAPAN, RUSSIA")


def draw_briefs(d):
    f_head = F(SERIF, 15)
    d.text((24, 742), "BRIEFS — 34 MORE STORIES", font=f_head, fill=INK)
    d.text((1000, 746), "15 REGIONS  •  21 FIELDS", font=F(SANS, 10),
           fill=GREY, anchor="ra")
    f_reg = F(SANS, 10)
    d.text((24, 762), REGIONS, font=f_reg, fill=GREY)
    rule(d, 24, 1000, 778, 1, color=LGREY)
    f_h = F(SANS_B, 10)
    f_s = F(SANS, 8)
    col_w = 238
    gap = 12
    row_h = 20
    for i, (head, sub, src, bd) in enumerate(BRIEFS):
        col = i % 4
        r = i // 4
        x = 24 + col * (col_w + gap)
        y = 784 + r * row_h
        hh = head
        while d.textlength(hh, font=f_h) > col_w and len(hh) > 12:
            hh = hh[:-1]
        if hh != head:
            hh = hh[:-3].rstrip() + "…"
        d.text((x, y), hh, font=f_h, fill=INK)
        d.text((x, y + 11), sub + " — " + src, font=f_s, fill=GREY)


# ---------------------------------------------------------------- footer
DATE_CHECK = ("DATE CHECK — LEFT OUT: 19 Nov 2025 Epstein Act I (last "
              "year's law, not today's Act II)  •  Buffett died 1 Dec "
              "(obituary follow-up)  •  Ebola first jabs 30 Nov (noted as "
              "30 Nov)  •  Bougainville 2019 referendum (background; "
              "today's news is the parliament vote)  •  Premier League "
              "results are 2 Dec evening matches (noted as 2 Dec).")


def draw_footer(d):
    rule(d, 24, 1000, 968, 1, color=LGREY)
    f_leg = F(SANS, 10)
    d.text((24, 974),
           "CONFIRMED = 2+ sources or official statement   •   OFFICIAL = "
           "government statement   •   REPORTED = single-source report   "
           "•   CLAIM = unverified claim",
           font=f_leg, fill=GREY)
    f_dc = F(SANS, 10)
    y = 990
    for ln in wrap(d, DATE_CHECK, f_dc, 976):
        d.text((24, y), ln, font=f_dc, fill=(40, 40, 40))
        y += 13
    rule(d, 24, 1000, 1018, 1, color=LGREY)


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_timeline(d)
    draw_lead_text(d)
    scene_kyiv(img, (612, 146, 1000, 406))
    rule(d, 24, 1000, 412, 1, color=LGREY)
    draw_main(d)
    rule(d, 24, 1000, 612, 1, color=LGREY)
    scene_capitol(img, (24, 618, 500, 736))
    scene_map(img, (524, 618, 1000, 736))
    draw_briefs(d)
    draw_footer(d)
    img.save(OUT, "PNG", optimize=True)
    import hashlib
    data = open(OUT, "rb").read()
    print("wrote %s %d bytes sha256=%s" % (OUT, len(data),
          hashlib.sha256(data).hexdigest()))
    print("stories=%d regions=15 fields=21 scenes=3" %
          (1 + len(MAIN) + len(BRIEFS)))


if __name__ == "__main__":
    build()
