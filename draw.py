#!/usr/bin/env python3
"""Draw the 3 Dec 2026 FULL-DAY edition front page (1024x1024 PNG).

v2 improvement over the morning edition: 45 stories (was 48), bigger
type and more white space so the page stays readable at 300px wide,
headline rewritten to name the day's top events, three illustrated
scenes (was one), full-day news replacing weak morning briefs, DATE
CHECK updated. Deterministic: no clock, no randomness, fixed palette
and layout. Run: python3 draw.py. Writes entry.png next to this file.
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


def fit_line(draw, text, fnt, width, min_size=9):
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
    f = font(9, bold=True)
    w = int(d.textlength(conf, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7,
                        fill=tag_color(conf))
    d.text((x + 6, y + 2), conf, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- data
# Submission title (headline field): names the day's top events.
TITLE_FIELD = ("KYIV MALL HIT AS KIM'S VISIT ENDS, EPSTEIN BILL GOES TO "
               "TRUMP - 45 stories, Thursday 3 December 2026")

HEADLINE = ("KYIV MALL HIT AS KIM'S VISIT ENDS, "
            "EPSTEIN BILL GOES TO TRUMP")
HEAD_DECK = ("Russian strike on a Kyiv shopping centre kills 4 and injures "
             "12. China confirms Kim Jong Un's first state visit is over. "
             "The US Senate passes the Epstein files bill unanimously.")
HEAD_SRC = "KYIV INDEPENDENT  •  YONHAP  •  AP  •  3 DEC 2026  •  CONFIRMED"

MAIN = [
    ("UKRAINE", "KYIV MALL HIT",
     "Russian strike on Kyiv shopping centre kills 4, injures 12",
     "Kyiv Independent", "CONFIRMED"),
    ("N. KOREA", "KIM'S VISIT ENDS",
     "China confirms Kim's first state visit over; Tianjin tour done",
     "Yonhap", "OFFICIAL"),
    ("USA", "EPSTEIN BILL TO TRUMP",
     "Senate passes Epstein files bill unanimously; House 419-4",
     "AP", "OFFICIAL"),
    ("UKRAINE", "DRONES STRIKE BACK",
     "Kyiv launches hundreds of drones; Russia says 918 shot down",
     "CNA", "REPORTED"),
    ("USA", "NVIDIA GRILLING",
     "Huang faces public Senate hearing; top lawyer contradicts him",
     "NBC", "REPORTED"),
    ("INDONESIA", "PAPUA RIOTS",
     "At least 11 dead in Papua riots; rights body urges restraint",
     "Arab News", "CONFIRMED"),
    ("USA", "CALIFORNIA STORM",
     "Record storm floods Southern California; 1 presumed dead",
     "AFP", "CONFIRMED"),
    ("NATO", "RUBIO WARNS NATO",
     "Rubio warns Ukraine war could spread; Poland wants shootdowns",
     "BBC", "REPORTED"),
    ("INDIA", "INDIA VOTES BIG",
     "Lok Sabha passes delimitation bill: 850 seats, 33% women quota",
     "AFP", "OFFICIAL"),
    ("W. AFRICA", "MAURITANIA BOAT",
     "220+ feared dead as migrant boat capsizes off Mauritania",
     "BBC", "CONFIRMED"),
]

BRIEFS = [
    ("Supreme Court divided over state bans on assault-style rifles", "BBC", "REPORTED"),
    ("Houthi missile debris injures four people in Riyadh", "Reuters", "REPORTED"),
    ("Pope condemns settler attacks on West Bank churches", "AP", "REPORTED"),
    ("Israel demolishes six settler outposts in rare West Bank move", "Reuters", "OFFICIAL"),
    ("El Salvador begins mass trial of 500+ Barrio 18 suspects", "OneTurn", "REPORTED"),
    ("Paraguay ex-first lady charged over bank collapse laundering", "AFP", "OFFICIAL"),
    ("Ford recalls 704,000+ vehicles over carbon monoxide leak risk", "AP", "OFFICIAL"),
    ("Trump proposes new school lunch rules on ultraprocessed food", "AP", "OFFICIAL"),
    ("Nobel Peace Prize body chief will not get a new term", "Reuters", "REPORTED"),
    ("Hezbollah supporters protest in Beirut for a second evening", "Reuters", "REPORTED"),
    ("UAE pulls out of US-led Sudan peace group", "Reuters", "REPORTED"),
    ("EU naval force boards vessel in Indian Ocean shadow-fleet swoop", "Times Now", "REPORTED"),
    ("Nepal flood death toll rises to 5,366, disaster body says", "OneTurn", "OFFICIAL"),
    ("41 elephants die of suspected thirst in Botswana", "AFP", "REPORTED"),
    ("Iranian cargo ship sinks in Caspian Sea; 11 crew missing", "Manila Times", "REPORTED"),
    ("UN migration agency to stop helping US deportees to Cameroon", "Manila Times", "REPORTED"),
    ("Enormous wildlife crossing opens over LA freeway", "Manila Times", "OFFICIAL"),
    ("Nick Reiner plans to sue psychiatrist in parents' deaths", "AP", "REPORTED"),
    ("S. Korea court upholds ex-first lady Kim's 5-year term", "Yonhap", "OFFICIAL"),
    ("Australia beat England by 33 runs; Marsh hits 105 in T20", "Times Now", "CONFIRMED"),
    ("Newcastle 2-1 Man Utd; Barnes double, Pochettino loses again", "AFP", "CONFIRMED"),
    ("Chelsea rally in stoppage time to beat Palace 2-1", "AFP", "CONFIRMED"),
    ("Liverpool edge Sunderland 2-1 on Barcola 95th-minute goal", "AFP", "CONFIRMED"),
    ("Man City beat Leeds 2-0; Haaland scores 100th home goal", "NewsWav", "CONFIRMED"),
    ("Arsenal held 1-1 at Brentford; title lead cut to four points", "AFP", "CONFIRMED"),
    ("Karachi CM approves Rs10m per victim; 17 officials suspended", "Dawn", "OFFICIAL"),
    ("Chile judge frees French athletes over geoglyph photos", "BBC", "OFFICIAL"),
    ("Haiti opens new public hospital in win over violent gangs", "AP", "OFFICIAL"),
    ("Thailand court upholds Thaksin lese-majeste acquittal", "AP", "OFFICIAL"),
    ("UK electric cars hit record 34.3% share; 55,104 BEVs in Nov", "Reuters", "OFFICIAL"),
    ("Spotify Wrapped 2026 out: Bad Bunny tops the global chart", "Spotify", "OFFICIAL"),
    ("Oxford names 'slopaganda' its Word of the Year 2026", "OUP", "OFFICIAL"),
    ("Chinese cuisine gains UNESCO heritage status", "BBC", "OFFICIAL"),
    ("Google to invest $17bn in data centre near Augusta, Georgia", "Bloomberg", "REPORTED"),
]

UTC_STRIP = [
    "01:42 Mauritania boat toll",
    "06:55 Kim heads home by train",
    "08:50 Kyiv mall strike",
    "10:39 Kyiv toll: 4 dead, 12 hurt",
    "12:14 China: Kim visit is over",
    "15:00 Nvidia lawyer contradicts Huang",
    "18:30 Papua toll reaches 11",
    "21:00 California storm rescues",
]

REGIONS = [
    ("USA", 11), ("UK", 5), ("INDIA", 4), ("UKRAINE", 3),
    ("MIDDLE EAST", 4), ("EUROPE", 3), ("ASIA-PACIFIC", 4), ("CHINA", 2),
    ("INDONESIA", 1), ("W. AFRICA", 1), ("S. AMERICA", 2), ("S. ASIA", 2),
    ("CARIBBEAN", 1), ("N. KOREA", 1), ("S. KOREA", 1),
]

EXCLUDED = [
    "Buffett dies aged 96 - 1 Dec; Caine dies aged 93 - 2 Dec; not 3 Dec news",
    "Karachi collapse itself - 25 Nov; Nvidia chief quits - 12 Nov",
    "Spain election, Zelensky offer, Iran Hormuz claim - all reported 29 Nov",
]


def draw_kyiv_scene(d, x, y, w, h):
    """Scene 1: Kyiv shopping centre, smoke over a grey city block."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 208, 198))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 96, 104))
    # buildings
    d.rectangle([x + 18, y + 34, x + 88, y + h - 26], fill=(120, 118, 112))
    d.rectangle([x + 100, y + 22, x + 190, y + h - 26], fill=(146, 142, 132))
    d.rectangle([x + 202, y + 44, x + 262, y + h - 26], fill=(120, 118, 112))
    d.rectangle([x + 272, y + 30, x + w - 14, y + h - 26], fill=(160, 156, 146))
    for bx in (x + 30, x + 112, x + 214, x + 284):
        for wy in (y + 44, y + 58):
            d.rectangle([bx, wy, bx + 14, wy + 10], fill=(250, 214, 120))
    # smoke + fire glow on the tall block
    d.ellipse([x + 118, y + 2, x + 158, y + 30], fill=(120, 120, 120))
    d.ellipse([x + 138, y - 6, x + 176, y + 20], fill=(150, 150, 150))
    d.polygon([(x + 128, y + 22), (x + 148, y + 8), (x + 168, y + 22)],
              fill=(230, 120, 40))
    d.text((x + 8, y + h - 13), "KYIV: MALL ROOF HIT, FIRE - 4 DEAD, 12 HURT",
           font=font(8, bold=True), fill=(255, 255, 255))


def draw_kim_scene(d, x, y, w, h):
    """Scene 2: Kim's train home - red flags, rail line, city skyline."""
    d.rectangle([x, y, x + w, y + h], fill=(198, 222, 238))
    d.ellipse([x + w - 56, y + 8, x + w - 20, y + 44], fill=(250, 214, 120))
    # skyline
    for i, bh in enumerate((34, 52, 40, 58, 30)):
        bx = x + 14 + i * 62
        d.rectangle([bx, y + h - 30 - bh, bx + 48, y + h - 30],
                    fill=(120, 140, 160))
    # flags
    for fx in (x + 40, x + 150, x + 260):
        d.line([fx, y + 14, fx, y + 44], fill=(60, 40, 20), width=3)
        d.polygon([(fx, y + 14), (fx + 34, y + 22), (fx, y + 30)],
                  fill=RED)
    # train
    d.rectangle([x + 20, y + h - 52, x + w - 20, y + h - 30],
                fill=(28, 52, 88))
    for wx in range(x + 34, x + w - 34, 26):
        d.rectangle([wx, y + h - 48, wx + 16, y + h - 38],
                    fill=(197, 214, 235))
    d.rectangle([x, y + h - 28, x + w, y + h - 24], fill=(60, 60, 60))
    d.text((x + 8, y + h - 13), "KIM HEADS HOME: STATE VISIT ENDS 3 DEC",
           font=font(8, bold=True), fill=(255, 255, 255))


def draw_capitol_scene(d, x, y, w, h):
    """Scene 3: US Capitol dome and a stack of files."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238))
    # dome
    d.ellipse([x + w // 2 - 52, y + 10, x + w // 2 + 52, y + 52],
              fill=(240, 240, 235))
    d.rectangle([x + w // 2 - 58, y + 44, x + w // 2 + 58, y + h - 30],
                fill=(240, 240, 235))
    d.rectangle([x + w // 2 - 4, y + 2, x + w // 2 + 4, y + 12],
                fill=NAVY)
    for cx in range(x + 30, x + w - 30, 34):
        d.rectangle([cx, y + h - 30, cx + 18, y + h - 14],
                    fill=(200, 200, 190))
    # file stack
    d.rectangle([x + 16, y + h - 40, x + 76, y + h - 26], fill=(255, 255, 255),
                outline=NAVY)
    d.rectangle([x + 22, y + h - 52, x + 82, y + h - 38], fill=(255, 255, 255),
                outline=NAVY)
    d.text((x + 26, y + h - 50), "FILES", font=font(8, bold=True), fill=RED)
    d.text((x + 8, y + h - 13), "SENATE SENDS EPSTEIN BILL TO TRUMP",
           font=font(8, bold=True), fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.text((16, 8), "T H E   W O R L D   I N   O N E   P A G E",
           font=font(15, bold=True), fill=(197, 214, 235))
    d.text((16, 28), "THURSDAY 3 DECEMBER 2026",
           font=font(42, bold=True, serif=True), fill=(255, 255, 255))
    d.text((16, 82),
           "FULL-DAY EDITION  •  45 STORIES  •  15 REGIONS  •  20 FIELDS  •  "
           "EVERY STORY FIRST REPORTED 3 DEC 2026",
           font=font(12, bold=True), fill=(255, 214, 90))

    # ---- UTC strip
    d.rectangle([0, 104, W, 142], fill=(226, 234, 242))
    d.line([0, 142, W, 142], fill=LINE, width=1)
    d.text((12, 108), "UTC TIMELINE - 3 DEC 2026",
           font=font(10, bold=True), fill=NAVY)
    f10 = font(10)
    d.text((12, 122), "  •  ".join(UTC_STRIP[:4]), font=f10, fill=INK)
    d.text((12, 134), "  •  ".join(UTC_STRIP[4:]), font=f10, fill=INK)

    # ---- headline (names the day's top events)
    d.text((12, 148), "HEADLINE  —  UKRAINE / N. KOREA / USA",
           font=font(11, bold=True), fill=RED)
    lines = wrap(HEADLINE, font(24, bold=True), 1000, d)
    yy = 164
    for ln in lines:
        d.text((12, yy), ln, font=font(24, bold=True), fill=INK)
        yy += 28
    deck = wrap(HEAD_DECK, font(12), 1000, d)
    for ln in deck:
        d.text((12, yy + 2), ln, font=font(12), fill=(50, 50, 50))
        yy += 15
    d.text((12, yy + 2), HEAD_SRC, font=font(10, bold=True), fill=NAVY)
    d.line([12, 252, W - 12, 252], fill=LINE, width=1)

    # ---- three illustrated scenes
    sy = 258
    sw, sh, sg = 326, 78, 11
    draw_kyiv_scene(d, 12, sy, sw, sh)
    draw_kim_scene(d, 12 + sw + sg, sy, sw, sh)
    draw_capitol_scene(d, 12 + 2 * (sw + sg), sy, sw, sh)

    # ---- main cards: 2 cols x 5 rows, larger type
    d.text((12, 342), "TOP STORIES", font=font(13, bold=True), fill=NAVY)
    d.text((760, 342), "SOURCE + STATUS ON EVERY STORY",
           font=font(9, bold=True), fill=GREY)
    cw, chh, gx, gy = 494, 54, 12, 6
    for i, (region, kick, title, src, conf) in enumerate(MAIN):
        cx = 12 + (i % 2) * (cw + gx)
        cy = 358 + (i // 2) * (chh + gy)
        d.rounded_rectangle([cx, cy, cx + cw, cy + chh], radius=4,
                            fill=(255, 255, 255), outline=LINE, width=1)
        d.text((cx + 10, cy + 4), kick, font=font(11, bold=True), fill=RED)
        tf, ttxt = fit_line(d, title, font(12, bold=True), cw - 20, 10)
        d.text((cx + 10, cy + 20), ttxt, font=tf, fill=INK)
        d.text((cx + 10, cy + chh - 13), src + "  •  " + region,
               font=font(10), fill=GREY)
        draw_tag(d, cx + cw - 96, cy + chh - 16, conf)

    # ---- briefs: 34 items, 2 cols x 17, larger type, more air
    d.text((12, 656), "IN BRIEF - 34 MORE STORIES FROM 3 DECEMBER",
           font=font(13, bold=True), fill=NAVY)
    d.line([12, 674, W - 12, 674], fill=LINE, width=1)
    cols = [BRIEFS[:17], BRIEFS[17:]]
    for ci, col in enumerate(cols):
        bx = 12 + ci * 504
        yy = 680
        for n, (title, src, conf) in enumerate(col):
            num = ci * 17 + n + 12
            label = "%d. %s" % (num, title)
            f, txt = fit_line(d, label, font(11), 392)
            d.text((bx, yy), txt, font=f, fill=INK)
            sw = d.textlength(src, font=font(10))
            d.text((bx + 396, yy), src, font=font(10), fill=GREY)
            dotc = tag_color(conf)
            dx = bx + 396 + int(sw) + 6
            d.ellipse([dx, yy + 3, dx + 9, yy + 12], fill=dotc)
            yy += 13
    d.text((12, 906),
           "Dots:  green CONFIRMED  •  blue OFFICIAL  •  amber REPORTED  •  "
           "dark red CLAIM  —  every brief carries its source (right) and status dot.",
           font=font(9), fill=GREY)

    # ---- regions grid: 15 chips, 2 rows
    d.text((12, 920), "REGIONS - 15  •  STORIES PER REGION",
           font=font(11, bold=True), fill=NAVY)
    for ri, (name, count) in enumerate(REGIONS):
        row, col = divmod(ri, 8)
        cx = 12 + col * 124
        cy = 938 + row * 20
        d.rounded_rectangle([cx, cy, cx + 116, cy + 17], radius=8,
                            fill=(255, 255, 255), outline=NAVY, width=1)
        d.text((cx + 8, cy + 3), "%s %d" % (name, count),
               font=font(9, bold=True), fill=NAVY)

    # ---- date check
    dy = 980
    d.line([12, dy - 4, W - 12, dy - 4], fill=LINE, width=1)
    d.text((12, dy), "DATE CHECK - WHAT WE LEFT OUT (NOT 3 DECEMBER NEWS)",
           font=font(10, bold=True), fill=RED)
    yy = dy + 15
    for item in EXCLUDED:
        d.text((12, yy), "X  " + item, font=font(9), fill=(90, 30, 30))
        yy += 10

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")
    print("stories:", 1 + len(MAIN) + len(BRIEFS),
          "regions:", len(REGIONS), "briefs:", len(BRIEFS))


if __name__ == "__main__":
    main()
