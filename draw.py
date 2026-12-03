#!/usr/bin/env python3
"""Draw the 3 Dec 2026 morning-edition front page (1024x1024 PNG).

Fresh hand-drawn build for news-image-20261203. Deterministic: no clock,
no randomness, fixed palette and layout. Run: python3 draw.py
Writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 232)
NAVY = (20, 36, 62)
NAVY2 = (28, 52, 88)
RED = (179, 39, 30)
INK = (26, 26, 26)
GREY = (90, 90, 88)
LINE = (200, 192, 172)
SKY = (174, 205, 226)
SEA = (38, 90, 130)
SAND = (226, 205, 160)
GREEN = (31, 122, 60)
BLUE = (24, 90, 165)
AMBER = (176, 118, 0)
CLAIMC = (140, 40, 40)

F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(size, bold=False, serif=False):
    path = F_SERIF if serif else (F_BOLD if bold else F_REG)
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width, draw):
    words = text.split()
    lines, cur = [], ""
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


def fit_line(draw, text, fnt, width, min_size=8):
    """Shrink font until the line fits; return (font, text)."""
    size = fnt.size
    f = fnt
    while draw.textlength(text, font=f) > width and size > min_size:
        size -= 1
        f = ImageFont.truetype(f.path, size)
    if draw.textlength(text, font=f) > width:
        while draw.textlength(text + "...", font=f) > width and len(text) > 10:
            text = text[:-1]
        text = text + "..."
    return f, text


def tag_color(conf):
    return {"CONFIRMED": GREEN, "OFFICIAL": BLUE,
            "REPORTED": AMBER, "CLAIM": CLAIMC}[conf]


def draw_tag(d, x, y, conf):
    f = font(8, bold=True)
    w = int(d.textlength(conf, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], radius=6,
                        fill=tag_color(conf))
    d.text((x + 5, y + 2), conf, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- data
HEADLINE = ("220+ FEARED DEAD AS MIGRANT BOAT "
            "CAPSIZES OFF MAURITANIA")
HEAD_DECK = ("A boat that left Bargny in Senegal with about 300 people "
             "aboard capsized off the Mauritanian coast. Officials say "
             "more than 220 migrants died; the IOM fears 100+ dead.")
HEAD_SRC = "BBC  •  01:42 UTC  •  CONFIRMED"

MAIN = [
    ("UKRAINE", "KYIV UNDER FIRE",
     "Russian strikes kill 24 across Ukraine; German embassy damaged",
     "BBC", "CONFIRMED"),
    ("N. KOREA", "KIM IN BEIJING",
     "China and N. Korea agree to tighten ties on Kim's first state visit",
     "AP", "OFFICIAL"),
    ("USA", "EPSTEIN FILES BILL",
     "Senate passes bill letting states and victims sue; goes to Trump",
     "AP", "OFFICIAL"),
    ("SYRIA", "AID TO SYRIA",
     "Trump authorizes US military aid to Syria",
     "AP", "OFFICIAL"),
    ("CHINA", "SPACE WEAPON TEST",
     "Pentagon: China recently tested a space-based weapon",
     "AP", "REPORTED"),
    ("INDIA", "INDIA VOTES BIG",
     "Lok Sabha passes delimitation bill: 850 seats, 33% women quota",
     "AFP", "OFFICIAL"),
    ("USA", "NEW JERSEY HORROR",
     "Man kills two children and a police officer, dies in gunfight",
     "AP", "CONFIRMED"),
    ("USA", "GUNS ON TRIAL",
     "Supreme Court divided over state bans on assault-style rifles",
     "BBC", "REPORTED"),
    ("UK", "EV RECORD",
     "UK electric cars hit record 34.3% share; 55,104 BEVs in Nov",
     "Reuters", "OFFICIAL"),
    ("WORLD", "WRAPPED 2026",
     "Spotify Wrapped out: Bad Bunny tops the global chart",
     "Speaks", "OFFICIAL"),
    ("UK", "UNITED SINK AGAIN",
     "Man Utd lose 2-1 at Newcastle, 7th defeat; Arsenal draw 1-1",
     "AFP", "CONFIRMED"),
    ("SPAIN", "CANARY RECORD",
     "Record 15,754 migrants reach Canary Islands in November",
     "Spain Govt", "OFFICIAL"),
]

BRIEFS = [
    ("Chile judge frees French athletes held over off-limits geoglyph photos", "BBC", "OFFICIAL"),
    ("Haiti opens new public hospital in win over violent gangs", "AP", "OFFICIAL"),
    ("Thailand court upholds Thaksin lese-majeste acquittal", "AP", "OFFICIAL"),
    ("Malaysia drug bust nets 22, incl. military officers", "AP", "CONFIRMED"),
    ("Asian stocks set for modest gains; oil rises; yen past 160", "Bloomberg", "REPORTED"),
    ("Nasdaq 100 -0.6% as investors rotate out of chips; Nvidia -3.2%", "Bloomberg", "REPORTED"),
    ("Salesforce sales forecast misses estimates", "Bloomberg", "REPORTED"),
    ("Meta nears deal to rent AI chips from Crux AI", "Bloomberg", "REPORTED"),
    ("Google to invest $17bn in data centre near Augusta, Georgia", "Bloomberg", "REPORTED"),
    ("CoreWeave speeds up $4.3bn loan sale after orders run 2x", "Bloomberg", "REPORTED"),
    ("US Nov jobs report due Fri; economists see payrolls +90,000", "Reuters", "REPORTED"),
    ("Bitcoin $58,976; Ether $1,649.87 in early Asia trade", "Bloomberg", "REPORTED"),
    ("Gold $3,658/oz; WTI crude $87.39 a barrel", "Bloomberg", "REPORTED"),
    ("Sensex -852 to 83,630; Nifty 25,670, 2nd straight fall", "Jagran Josh", "REPORTED"),
    ("Tata Sons approves Rs11,500 cr Air India cash infusion", "Jagran Josh", "OFFICIAL"),
    ("Brent crude tops $96 on Hormuz shipping fears", "Jagran Josh", "REPORTED"),
    ("India v NZ 2nd Test drawn after rain", "Jagran Josh", "CONFIRMED"),
    ("Oxford names 'slopaganda' its Word of the Year 2026", "OUP", "OFFICIAL"),
    ("Schumer survives leadership challenge; re-elected Senate leader", "Jagran Josh", "REPORTED"),
    ("Eisenkot close to forming coalition government as Israel PM", "Jagran Josh", "CLAIM"),
    ("Canada govt networks hit in suspected AI-enabled cyberattack", "Jagran Josh", "REPORTED"),
    ("LA warned of life-threatening flash floods as storm nears", "Jagran Josh", "OFFICIAL"),
    ("Trump condemns stripping John Wayne name from California airport", "BBC", "REPORTED"),
    ("Pope confirms excommunication of SSPX bishops", "AP", "OFFICIAL"),
    ("Chinese cuisine gains UNESCO heritage status", "BBC", "OFFICIAL"),
    ("UNESCO hosts 'AI and Creativity' campus in Paris today", "UNESCO", "OFFICIAL"),
    ("VinFuture Sci-Tech Week opens in Hanoi, runs to 8 Dec", "VinFuture", "OFFICIAL"),
    ("Germany plans $7bn space protection package", "Media reports", "REPORTED"),
    ("S. Africa police probe funeral parlour fraud; 122 bodies found", "BBC", "CONFIRMED"),
    ("Man City beat Leeds 2-0; Haaland scores 100th home goal", "NewsWav", "CONFIRMED"),
    ("Chelsea rally in stoppage time to beat Palace 2-1", "AFP", "CONFIRMED"),
    ("Liverpool edge Sunderland 2-1 on Barcola 95th-minute goal", "AFP", "CONFIRMED"),
    ("Taylor Swift is Philippines' most-streamed artist, 5th year", "GMA", "OFFICIAL"),
    ("SEBI widens tech-governance rules for market infra units", "Jagran Josh", "OFFICIAL"),
    ("India hikes commercial LPG prices, cuts aviation fuel", "Jagran Josh", "OFFICIAL"),
]

UTC_STRIP = [
    "00:03 UK EV sales record",
    "00:11 New Jersey killings",
    "00:20 Asia markets wrap",
    "00:57 Chile athletes freed",
    "01:15 Canary arrivals data",
    "01:42 Mauritania boat toll",
    "01:59 Trump on airport name",
    "02:41 Kyiv strikes, embassy hit",
]

REGIONS = [
    ("USA", 12), ("UK", 6), ("INDIA", 6), ("ASIA-PACIFIC", 5),
    ("SE ASIA", 3), ("MIDDLE EAST", 3), ("EUROPE", 3), ("CHINA", 2),
    ("W. AFRICA", 1), ("S. AFRICA", 1), ("S. AMERICA", 1), ("CARIBBEAN", 1),
    ("UKRAINE", 1), ("N. KOREA", 1), ("CANADA", 1), ("SPAIN", 1),
]

EXCLUDED = [
    "Warren Buffett dies aged 96 - first reported 1 Dec (tributes 2 Dec)",
    "Michael Caine dies aged 93 - first reported 2 Dec",
    "Nvidia chief Huang testifies to Congress - 1 Dec; quit as CEO 12 Nov",
    "French bank Bred Banque Populaire cyberattack - hit 1 Dec, told 2 Dec",
    "Fed to raise rates in Dec - Reuters poll of economists, published 2 Dec",
    "Spain's right wins 184 of 350 seats - election reported 29 Nov",
    "Zelensky ceasefire offer / Iran Hormuz claim - reported 29 Nov",
]

MAP_DOTS = [
    ("Washington", 0.20, 0.42), ("London", 0.47, 0.28),
    ("Kyiv", 0.55, 0.30), ("Mauritania", 0.44, 0.52),
    ("Delhi", 0.72, 0.45), ("Beijing", 0.82, 0.32),
    ("Manila", 0.86, 0.55), ("Canberra", 0.90, 0.78),
]


def draw_boat_scene(d, x, y, w, h):
    """Simple illustrated scene: dusk sea, rescue boat, waves."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 8, x + w - 18, y + 42], fill=(250, 214, 120))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=SEA)
    for i, wy in enumerate((h - 38, h - 26, h - 14)):
        yy = y + wy
        for k in range(4):
            xx = x + 12 + k * (w // 4)
            d.arc([xx, yy - 6, xx + 34, yy + 6], 180, 360, fill=(255, 255, 255))
    # boat hull + cabin + figures
    bx, by = x + w // 2 - 78, y + h - 78
    d.polygon([(bx, by + 22), (bx + 156, by + 22),
               (bx + 140, by + 44), (bx + 16, by + 44)], fill=(122, 62, 32))
    d.rectangle([bx + 52, by, bx + 104, by + 22], fill=(240, 240, 235))
    d.rectangle([bx + 60, by + 6, bx + 72, by + 16], fill=NAVY)
    d.rectangle([bx + 84, by + 6, bx + 96, by + 16], fill=NAVY)
    for fx in (bx + 30, bx + 58, bx + 118):
        d.ellipse([fx, by - 12, fx + 10, by - 2], fill=(232, 190, 150))
        d.rectangle([fx + 1, by - 2, fx + 9, by + 12], fill=(60, 60, 90))
    d.line([bx + 128, by + 22, bx + 128, by - 26], fill=(60, 40, 20), width=3)
    d.polygon([(bx + 128, by - 26), (bx + 158, by - 14), (bx + 128, by - 6)],
              fill=RED)
    d.text((x + 8, y + h - 13), "BOAT FROM BARGNY, SENEGAL - ABOUT 300 ABOARD",
           font=font(8, bold=True), fill=(255, 255, 255))


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238))
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)
    # rough continent blobs
    d.ellipse([x + 8, y + 22, x + 92, y + 62], fill=(196, 210, 178))   # N America
    d.ellipse([x + 62, y + 66, x + 104, y + 104], fill=(196, 210, 178))  # S America
    d.ellipse([x + 128, y + 18, x + 176, y + 58], fill=(196, 210, 178))  # Europe
    d.ellipse([x + 132, y + 56, x + 184, y + 106], fill=(196, 210, 178))  # Africa
    d.ellipse([x + 186, y + 16, x + 268, y + 74], fill=(196, 210, 178))  # Asia
    d.ellipse([x + 240, y + 82, x + 268, y + 102], fill=(196, 210, 178))  # Oceania
    for name, fx, fy in MAP_DOTS:
        px, py = x + int(fx * w), y + int(fy * h)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255))
    d.text((x + 6, y + 4), "WHERE IT HAPPENED", font=font(8, bold=True),
           fill=NAVY)
    d.text((x + 6, y + h - 12), "Red dots: main event sites",
           font=font(8), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((16, 10), "T H E   W O R L D   I N   O N E   P A G E",
           font=font(15, bold=True), fill=(197, 214, 235))
    d.text((16, 30), "THURSDAY 3 DECEMBER 2026",
           font=font(44, bold=True, serif=True), fill=(255, 255, 255))
    d.text((16, 88),
           "MORNING EDITION  •  48 STORIES  •  16 REGIONS  •  21 FIELDS  •  "
           "EVERY STORY FIRST REPORTED 3 DEC 2026",
           font=font(12, bold=True), fill=(255, 214, 90))

    # ---- UTC strip
    d.rectangle([0, 116, W, 160], fill=(226, 234, 242))
    d.line([0, 160, W, 160], fill=LINE, width=1)
    d.text((12, 120), "UTC TIMELINE - 3 DEC 2026",
           font=font(10, bold=True), fill=NAVY)
    f10 = font(10)
    row1 = "  •  ".join(UTC_STRIP[:4])
    row2 = "  •  ".join(UTC_STRIP[4:])
    d.text((12, 134), row1, font=f10, fill=INK)
    d.text((12, 147), row2, font=f10, fill=INK)

    # ---- headline
    d.rectangle([12, 168, 316, 292], fill=SKY)
    draw_boat_scene(d, 12, 168, 304, 124)
    d.text((332, 168), "HEADLINE  —  MIGRATION / WEST AFRICA",
           font=font(11, bold=True), fill=RED)
    lines = wrap(HEADLINE, font(21, bold=True), 660, d)
    yy = 186
    for ln in lines:
        d.text((332, yy), ln, font=font(21, bold=True), fill=INK)
        yy += 25
    deck = wrap(HEAD_DECK, font(12), 660, d)
    for ln in deck:
        d.text((332, yy + 2), ln, font=font(12), fill=(50, 50, 50))
        yy += 16
    d.text((332, 272), HEAD_SRC, font=font(10, bold=True), fill=NAVY)
    d.line([12, 300, W - 12, 300], fill=LINE, width=1)

    # ---- main cards: 3 cols x 4 rows
    d.text((12, 306), "TOP STORIES", font=font(12, bold=True), fill=NAVY)
    d.text((830, 306), "SOURCE + STATUS ON EVERY STORY",
           font=font(9, bold=True), fill=GREY)
    cw, chh, gx, gy = 326, 56, 10, 6
    for i, (region, kick, title, src, conf) in enumerate(MAIN):
        cx = 12 + (i % 3) * (cw + gx)
        cy = 322 + (i // 3) * (chh + gy)
        d.rounded_rectangle([cx, cy, cx + cw, cy + chh], radius=4,
                            fill=(255, 255, 255), outline=LINE, width=1)
        d.text((cx + 8, cy + 4), kick, font=font(10, bold=True), fill=RED)
        tlines = wrap(title, font(11, bold=True), cw - 16, d)[:2]
        ty = cy + 18
        for ln in tlines:
            d.text((cx + 8, ty), ln, font=font(11, bold=True), fill=INK)
            ty += 12
        d.text((cx + 8, cy + chh - 12), src + "  •  " + region,
               font=font(9), fill=GREY)
        draw_tag(d, cx + cw - 78, cy + chh - 14, conf)

    # ---- briefs
    d.text((12, 570), "IN BRIEF - 35 MORE STORIES FROM 3 DECEMBER",
           font=font(12, bold=True), fill=NAVY)
    d.line([12, 586, W - 12, 586], fill=LINE, width=1)
    cols = [BRIEFS[:18], BRIEFS[18:]]
    for ci, col in enumerate(cols):
        bx = 12 + ci * 504
        yy = 592
        for n, (title, src, conf) in enumerate(col):
            num = ci * 18 + n + 14
            label = "%d. %s" % (num, title)
            f, txt = fit_line(d, label, font(10), 396)
            d.text((bx, yy), txt, font=f, fill=INK)
            sw = d.textlength(src, font=font(9))
            d.text((bx + 400, yy), src, font=font(9), fill=GREY)
            dotc = tag_color(conf)
            dx = bx + 400 + int(sw) + 5
            d.ellipse([dx, yy + 3, dx + 8, yy + 11], fill=dotc)
            yy += 13
    # legend for brief dots
    d.text((12, 828),
           "Dots:  green CONFIRMED  •  blue OFFICIAL  •  amber REPORTED  •  "
           "dark red CLAIM  —  every brief carries its source (right) and status dot.",
           font=font(9), fill=GREY)

    # ---- regions grid
    ry = 842
    d.text((12, ry), "REGIONS - 16  •  STORIES PER REGION",
           font=font(11, bold=True), fill=NAVY)
    chip_y = ry + 18
    for ri, (name, count) in enumerate(REGIONS):
        row, col = divmod(ri, 8)
        cx = 12 + col * 124
        cy = chip_y + row * 22
        d.rounded_rectangle([cx, cy, cx + 116, cy + 18], radius=9,
                            fill=(255, 255, 255), outline=NAVY, width=1)
        d.text((cx + 8, cy + 3), "%s %d" % (name, count),
               font=font(9, bold=True), fill=NAVY)

    # ---- date check + map
    dy = 912
    d.line([12, dy - 6, W - 12, dy - 6], fill=LINE, width=1)
    d.text((12, dy), "DATE CHECK - WHAT WE LEFT OUT (NOT 3 DECEMBER NEWS)",
           font=font(11, bold=True), fill=RED)
    yy = dy + 18
    for item in EXCLUDED:
        d.text((12, yy), "X  " + item, font=font(9), fill=(90, 30, 30))
        yy += 11
    draw_map(d, 700, dy, 312, 92)
    d.text((12, 1012),
           "Sources: BBC, AP, AFP, Reuters, Bloomberg, UNESCO, OUP, GMA, "
           "NewsWav, Jagran Josh  •  Morning edition to 00:30 UTC  •  "
           "THE WORLD IN ONE PAGE  •  THURSDAY 3 DECEMBER 2026",
           font=font(9), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
