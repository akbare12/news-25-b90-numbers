# gen.py — render entry.png for news-image-20261125 (b90-numbers, RE-BUILD #2)
# Wednesday 25 November 2026. 50 stories: 3 heroes + 10 cards + 37 ALSO.
# FIX vs build #1: every numeric badge is measured from its text width and
# clamped INSIDE its card with >=4px inset; a programmatic assert verifies
# all badge rects before the PNG is written (0 violations required).
# Deterministic: no randomness, no timestamps in the image.
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)


BG = (247, 245, 239)
INK = (17, 17, 17)
NAVY = (11, 31, 58)
NAVY2 = (19, 48, 84)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (13, 110, 110)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (200, 196, 188)
MUT = (90, 88, 82)

# --- badge audit registry: (label, rect, container_rect) -------------------
CHECKS = []


def audit(label, rect, box):
    CHECKS.append((label, rect, box))


def tw(draw, text, font, maxw):
    """Greedy wrap; returns list of lines, never truncated with '...'."""
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, start, maxw, bold=False, minimum=8):
    """Largest font size <= start whose text fits maxw."""
    s = start
    while s > minimum and draw.textlength(text, font=f(s, bold)) > maxw:
        s -= 1
    return f(s, bold)


def badge(draw, text, box, y, font, fg, bg, align="left", pad_x=8, pad_y=4):
    """Draw a measured badge fully inside `box` (x0,y0,x1,y1) with >=4px inset.
    Returns the badge rect. `y` is the badge top; x is clamped so the badge
    never crosses the box's left/right edges."""
    twd = draw.textlength(text, font=font)
    bw = int(twd) + 2 * pad_x
    bh = font.size + 2 * pad_y
    if align == "left":
        bx = box[0] + 6
    elif align == "right":
        bx = box[2] - 6 - bw
    else:
        bx = box[0] + (box[2] - box[0] - bw) // 2
    # hard clamp: badge must sit >=4px inside the box on both sides
    bx = max(box[0] + 4, min(bx, box[2] - 4 - bw))
    by = max(box[1] + 4, min(y, box[3] - 4 - bh))
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=4, fill=bg)
    draw.text((bx + pad_x, by + pad_y - 1), text, font=font, fill=fg)
    rect = (bx, by, bx + bw, by + bh)
    audit(text, rect, box)
    return rect


def chip(draw, text, box, y, font, fg=(255, 255, 255), bg=NAVY2):
    return badge(draw, text, box, y, font, fg, bg, align="right", pad_x=6, pad_y=3)


def scene(draw, box, base, accent, motif):
    """Clipped mini-scene: diagonal bands + motif glyph, strictly in-box."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=base)
    # diagonal band, clipped by drawing only inside the box
    for i in range(0, (x1 - x0) + (y1 - y0), 14):
        draw.line([(x0 + i, y1), (x0 + i + (y1 - y0), y0)], fill=accent, width=5)
    draw.rectangle(box, outline=(0, 0, 0, 60), width=1)
    if motif:
        mf = f(30, True)
        mw = draw.textlength(motif, font=mf)
        draw.text((x0 + (x1 - x0 - mw) / 2, y0 + (y1 - y0) / 2 - 18),
                  motif, font=mf, fill=(255, 255, 255))


def header(draw):
    draw.rectangle([0, 0, W, 56], fill=NAVY)
    draw.rectangle([0, 56, W, 59], fill=GOLD)
    t = f(26, True)
    draw.text((12, 12), "THE WORLD IN ONE PAGE", font=t, fill=WHITE)
    r = f(15, True)
    rt = "50 STORIES  •  13 REGIONS"
    draw.text((W - 12 - draw.textlength(rt, font=r), 18), rt, font=r, fill=GOLD)
    s = f(11)
    draw.text((12, 40), "WEDNESDAY, NOVEMBER 25, 2026", font=s, fill=(200, 210, 225))


def datecheck(draw):
    y0, y1 = 59, 93
    draw.rectangle([0, y0, W, y1], fill=(255, 250, 220))
    draw.line([0, y1, W, y1], fill=LINE, width=1)
    l1 = "DATE CHECK — ALL STORIES BELOW HAPPENED OR DEVELOPED ON WEDNESDAY, NOVEMBER 25, 2026"
    l2 = ("LEFT OUT (NOT 25 NOV):  Huawei verdict 24 Nov  •  PIF Tower attack 24 Nov  •  "
          "Sudan strikes 24 Nov  •  Nvidia CEO reinstated 23 Nov")
    f1 = fit_font(draw, l1, 13, W - 24, bold=True)
    draw.text((12, y0 + 3), l1, font=f1, fill=RED)
    f2 = fit_font(draw, l2, 11, W - 24)
    draw.text((12, y0 + 19), l2, font=f2, fill=INK)


HEROES = [
    ("TARIFFS", "20%", NAVY2, (70, 110, 160), "$",
     "TRUMP HITS 14 TRADE PARTNERS WITH NEW TARIFFS",
     "WHY IT MATTERS: China 20%, EU 15% — the biggest US tariff move since "
     "the February court ruling; S&P 500 slips 0.25%."),
    ("AI SELLOFF", "-6.16%", RED, (120, 40, 40), "v",
     "KOSPI CRASHES 6.2% AS AI-CHIP FEARS SPREAD",
     "WHY IT MATTERS: Samsung -9.9%, SK Hynix -11.1%; circuit breaker trips; "
     "foreigners sell KRW 1.95tn in a day."),
    ("SPACE", "1ST FOREIGN", TEAL, (20, 90, 90), "^",
     "SHENZHOU-24: FIRST FOREIGN ASTRONAUT JOINS TIANGONG",
     "WHY IT MATTERS: Pakistan's Muhammad Zeeshan Ali, 40, boards China's "
     "station — a first for Tiangong and for Pakistan."),
]


def heroes(draw):
    y0, y1 = 97, 301
    cw, gap = 328, 8
    for i, (kick, bdg, col, base, motif, head, why) in enumerate(HEROES):
        x0 = 8 + i * (cw + gap)
        x1 = x0 + cw
        box = (x0, y0, x1, y1)
        draw.rectangle(box, fill=CARD, outline=LINE, width=1)
        sc = (x0 + 1, y0 + 1, x1 - 1, y0 + 96)
        scene(draw, sc, base, col, motif)
        badge(draw, bdg, sc, y0 + 96 - 30, f(17, True), WHITE, RED)
        chip(draw, "C", sc, y0 + 8, f(11, True))
        draw.text((x0 + 8, y0 + 100), kick, font=f(10, True), fill=RED)
        hl = tw(draw, head, f(14, True), cw - 16)
        yy = y0 + 116
        for ln in hl[:2]:
            draw.text((x0 + 8, yy), ln, font=f(14, True), fill=INK)
            yy += 17
        wl = tw(draw, why, f(9), cw - 16)
        yy = y1 - 6 - 11 * len(wl[:3])
        for ln in wl[:3]:
            draw.text((x0 + 8, yy), ln, font=f(9), fill=MUT)
            yy += 11


def strip(draw):
    y0, y1 = 305, 331
    items = ["20% CHINA TARIFF", "14 PARTNERS", "-6.16% KOSPI", "31 DEAD CAIRO",
             "76 FREED", "9 DEAD BOGOR", "$740M SOLOMONS", "9,500 LBS IOWA",
             "+4.3% US GDP", "100TH PARADE"]
    ft = None
    for sz in (11, 10, 9):
        ft = f(sz, True)
        widths = [draw.textlength(t, font=ft) + 16 for t in items]
        total = sum(widths) + 5 * (len(items) - 1)
        if total <= W - 16:
            break
    x = (W - total) // 2
    box = (0, y0, W, y1)
    for t, wd in zip(items, widths):
        draw.rounded_rectangle([x, y0 + 4, x + wd, y1 - 4], radius=9, fill=NAVY)
        draw.text((x + 8, y0 + 7), t, font=ft, fill=WHITE)
        audit("strip:" + t, (x, y0 + 4, x + wd, y1 - 4), box)
        x += wd + 5


CARDS = [
    ("GAZA", "4 DEAD", "C", RED, (90, 30, 30), "x",
     "ISRAEL KILLS HAMAS SECURITY CHIEF",
     "Col. Mohammad Abuelouf, 47, his wife and two daughters die in a Shati camp strike."),
    ("CAIRO", "31 DEAD", "C", RED, (120, 60, 20), "!",
     "FUEL TANKER FIRE KILLS 31 IN CAIRO",
     "Tanker overturns on the Ring Road in Giza; fire spreads to 27 vehicles, 21 hurt."),
    ("CARTAGENA", "76 FREED", "C", TEAL, (20, 80, 70), "o",
     "76 HOSTAGES FREED IN CARTAGENA",
     "Forces storm an Exito supermarket after an 18-hour siege; 1 captor killed, 4 held."),
    ("SOLOMON IS.", "$740M", "C", NAVY2, (30, 70, 110), "$",
     "AUSTRALIA SIGNS $740M SOLOMONS PACT",
     "10-year security treaty makes Canberra the 'defence partner of choice'."),
    ("IOWA", "9,500 LBS", "C", (110, 80, 20), (150, 100, 30), "*",
     "ARMY BLOWS UP 5 TONS OF EXPLOSIVE",
     "Entire US stockpile of lead azide detonated in Iowa; EPA detects no lead."),
    ("MADRID", "90 DAYS", "C", TEAL, (60, 40, 90), ">",
     "ABREGO GARCIA LANDS IN SPAIN",
     "Arrives in Madrid on a 90-day tourist visa: 'I am leaving with my freedom.'"),
    ("NEW YORK", "100TH", "C", NAVY2, (40, 40, 90), "#",
     "MACY'S PARADE DELAYED, 100 YEARS ON",
     "100th parade pushed to Saturday by a nor'easter; first weather delay ever."),
    ("BOGOR", "9 DEAD", "C", RED, (70, 90, 40), "v",
     "9 DEAD IN FLOODED BOGOR GOLD MINE",
     "17 still trapped in a 100-m shaft after a river bursts; 11 miners escaped."),
    ("US ECONOMY", "+4.3%", "C", TEAL, (20, 100, 60), "+",
     "US GDP JUMPS 4.3% IN Q3",
     "Growth revised sharply up; consumer confidence at a near two-year high."),
    ("SUDAN", "19 DEAD", "R", (130, 90, 30), (170, 120, 40), "!",
     "RSF DRONE STRIKES KILL 19 IN SUDAN",
     "Reported 25 Nov: 19 civilians dead in Blue Nile; dam and power sites hit."),
]


def cards(draw):
    y0 = 335
    cw, ch, gap = 196, 148, 8
    for i, (place, bdg, cert, col, base, motif, head, body) in enumerate(CARDS):
        r, c = divmod(i, 5)
        x0 = 8 + c * (cw + gap)
        x1 = x0 + cw
        yy0 = y0 + r * (ch + gap)
        yy1 = yy0 + ch
        box = (x0, yy0, x1, yy1)
        draw.rectangle(box, fill=CARD, outline=LINE, width=1)
        sc = (x0 + 1, yy0 + 1, x1 - 1, yy0 + 56)
        scene(draw, sc, base, col, motif)
        badge(draw, bdg, sc, yy0 + 56 - 27, f(13, True), WHITE, RED)
        chip(draw, cert, sc, yy0 + 6, f(10, True))
        draw.text((x0 + 6, yy0 + 60), place, font=f(9, True), fill=RED)
        hl = tw(draw, head, f(11, True), cw - 12)
        y = yy0 + 74
        for ln in hl[:2]:
            draw.text((x0 + 6, y), ln, font=f(11, True), fill=INK)
            y += 13
        bl = tw(draw, body, f(9), cw - 12)
        y = yy1 - 6 - 11 * len(bl[:3])
        for ln in bl[:3]:
            draw.text((x0 + 6, y), ln, font=f(9), fill=MUT)
            y += 11


PINS = [("1", "Washington", 0.10, 0.42), ("2", "Seoul", 0.82, 0.34),
        ("3", "Jiuquan", 0.74, 0.30), ("4", "Taipei", 0.84, 0.52),
        ("5", "Tokyo", 0.88, 0.36), ("6", "Gaza", 0.47, 0.50),
        ("7", "Cairo", 0.44, 0.54), ("8", "Cartagena", 0.17, 0.62),
        ("9", "New York", 0.14, 0.38), ("10", "Madrid", 0.38, 0.36),
        ("11", "Bogor", 0.78, 0.66), ("12", "Iowa", 0.20, 0.44),
        ("13", "Honiara", 0.92, 0.72)]


def worldmap(draw):
    y0, y1 = 647, 739
    draw.rectangle([8, y0, W - 8, y1], fill=(232, 238, 244), outline=LINE, width=1)
    draw.text((16, y0 + 5), "WHERE IT HAPPENED — 13 PINS", font=f(11, True), fill=NAVY)
    mx0, my0, mx1, my1 = 16, y0 + 22, 620, y1 - 6
    draw.rectangle([mx0, my0, mx1, my1], fill=(205, 222, 235))
    # abstract landmass bands (schematic, not geographic detail)
    for (lx0, ly0, lx1, ly1) in [(0.02, 0.15, 0.30, 0.75), (0.36, 0.10, 0.58, 0.55),
                                 (0.60, 0.08, 0.98, 0.85)]:
        draw.rectangle([mx0 + lx0 * (mx1 - mx0), my0 + ly0 * (my1 - my0),
                        mx0 + lx1 * (mx1 - mx0), my0 + ly1 * (my1 - my0)],
                       fill=(168, 196, 150))
    mbox = (mx0, my0, mx1, my1)
    for num, name, fx, fy in PINS:
        px = mx0 + fx * (mx1 - mx0)
        py = my0 + fy * (my1 - my0)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        nf = f(9, True)
        nw = draw.textlength(num, font=nf)
        draw.text((px - nw / 2, py - 7), num, font=nf, fill=WHITE)
        audit("pin:" + num, (px - 8, py - 8, px + 8, py + 8), mbox)
    # legend, two columns, measured to fit
    lx = 636
    lf = f(10)
    for i, (num, name, _fx, _fy) in enumerate(PINS):
        col, row = divmod(i, 7)
        lx0 = lx + col * 185
        ly = y0 + 24 + row * 10
        draw.ellipse([lx0, ly, lx0 + 9, ly + 9], fill=RED)
        nf = f(8, True)
        draw.text((lx0 + 1, ly), num, font=nf, fill=WHITE)
        draw.text((lx0 + 13, ly - 1), name, font=lf, fill=INK)
    draw.text((lx, y1 - 14), "C = CONFIRMED   R = REPORTED   CL = CLAIM",
              font=f(9, True), fill=NAVY)


ALSO = [
    ("C", "EU tariff capped at 15% in Trump plan"),
    ("C", "Vietnam 20% — 35% if talks fail"),
    ("C", "India 17% — 25% if talks fail"),
    ("C", "Indonesia, Malaysia, Thailand 18%"),
    ("C", "Singapore tariff set at 10%"),
    ("C", "Brazil Embraer jets face 10% tariff"),
    ("C", "USTR tariff hearing set for 25 Jan"),
    ("R", "62% of voters say tariffs hurt economy"),
    ("C", "S&P 500 ends down 0.25% on Wednesday"),
    ("C", "Taiex falls 4.8% in Asia sell-off"),
    ("C", "Nikkei drops 2.8% as chip fear spreads"),
    ("C", "Kospi circuit breaker trips at 09:08"),
    ("C", "Foreigners sell KRW 1.95tn of Kospi shares"),
    ("C", "Kospi lowest since 13 January"),
    ("C", "Shenzhou-24 docks at 11:56 Beijing time"),
    ("C", "Tang Hongbo on his 3rd Tiangong visit"),
    ("C", "Wu Yi flies to space for the first time"),
    ("C", "Ali stays 5–10 days, returns on Shenzhou-23"),
    ("C", "China's 18th crewed spaceflight"),
    ("C", "Cairo fire: 27 vehicles burned, 39 ambulances"),
    ("C", "Cartagena airport flights briefly diverted"),
    ("C", "Siege lasted 17–18 hours in Cartagena"),
    ("C", "Solomons: $670m grants + $70m loans"),
    ("C", "Solomons: no foreign military base allowed"),
    ("C", "2022 China pact will not be renewed"),
    ("C", "Iowa blast: 68 barrels, 5 tons total"),
    ("C", "EPA reads 0.0 lead after Iowa blast"),
    ("C", "Iowa residents in 20-mile zone sheltered"),
    ("C", "Abrego Garcia: 'leaving with my freedom'"),
    ("C", "Macy's winds gust 50–65 mph in NYC"),
    ("C", "Balloons grounded above 23 mph winds"),
    ("C", "Parade last halted 1942–44 for WWII"),
    ("R", "Sudan: 20 wounded, dam and power targeted"),
    ("C", "Core inflation 3.3%, still uncomfortably high"),
    ("C", "US confidence highest in nearly two years"),
    ("R", "Libya vows retaliation after officers' deaths"),
    ("C", "Shenzhou crew boards Tiangong 06:35 GMT"),
]


def also(draw):
    y0 = 745
    draw.text((12, y0), "ALSO ON NOVEMBER 25 — 37 MORE STORIES",
              font=f(12, True), fill=NAVY)
    draw.line([12, y0 + 18, W - 12, y0 + 18], fill=GOLD, width=2)
    colw = 328
    ft = f(10)
    cf = f(8, True)
    for i, (cert, text) in enumerate(ALSO):
        col, row = divmod(i, 13)
        x0 = 12 + col * (colw + 4)
        y = y0 + 24 + row * 12
        # fit text to the column at a word boundary (never mid-word chop)
        t = text
        while draw.textlength(t, font=ft) > colw - 26 and " " in t:
            t = t.rsplit(" ", 1)[0]
        draw.rectangle([x0, y, x0 + 15, y + 10], fill=NAVY2 if cert == "C" else RED)
        draw.text((x0 + 4, y), cert, font=cf, fill=WHITE)
        draw.text((x0 + 19, y - 1), t, font=ft, fill=INK)


def footer(draw):
    y = 992
    draw.rectangle([0, y - 6, W, H], fill=NAVY)
    s = "SOURCES: Reuters  •  AP  •  BBC  •  CNN  •  Xinhua  •  Korea Exchange  •  pm.gov.au"
    draw.text((12, y), s, font=f(10, True), fill=WHITE)
    r = "C = CONFIRMED  •  R = REPORTED  •  CL = CLAIM"
    draw.text((W - 12 - draw.textlength(r, font=f(10, True)), y), r,
              font=f(10, True), fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    header(draw)
    datecheck(draw)
    heroes(draw)
    strip(draw)
    cards(draw)
    worldmap(draw)
    also(draw)
    footer(draw)
    # --- programmatic badge audit: every badge must sit >=4px inside its box
    bad = []
    for label, (bx0, by0, bx1, by1), (cx0, cy0, cx1, cy1) in CHECKS:
        if not (bx0 >= cx0 + 4 and by0 >= cy0 + 4 and
                bx1 <= cx1 - 4 and by1 <= cy1 - 4):
            bad.append((label, (bx0, by0, bx1, by1), (cx0, cy0, cx1, cy1)))
    print("badge checks:", len(CHECKS), "violations:", len(bad))
    for b in bad:
        print("VIOLATION:", b)
    if bad:
        raise SystemExit("badge audit FAILED: %d violations" % len(bad))
    img.save(OUT, optimize=True)
    data = open(OUT, "rb").read()
    print("saved", OUT, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    print("stories:", 3 + len(CARDS) + len(ALSO), "heroes 3 cards",
          len(CARDS), "also", len(ALSO), "pins", len(PINS))


if __name__ == "__main__":
    main()
