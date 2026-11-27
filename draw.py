#!/usr/bin/env python3
"""Draw the news-image-20261126 v3 front page (1024x1024) from scratch.

Every story below was verified against two live sources on 27 Nov 2026
(wire/primary with a 26 Nov timestamp + a second independent source).
Times are first-wire UTC. Prior-day stories live ONLY in the DATE CHECK box.
"""
import os
from collections import Counter
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
def font(bold, size):
    return ImageFont.truetype(os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)

INK = (20, 20, 20)
PAPER = (246, 241, 230)
NAVY = (22, 50, 79)
RED = (166, 28, 28)
TEAL = (15, 91, 77)
GOLD = (185, 138, 29)
RULE = (120, 110, 95)
LIGHT = (255, 253, 247)
GREY = (90, 85, 75)

# headline, deck, region, field, source, label, utc
STORIES = [
    # ---- 3 big leads ----
    ("100th Macy's parade put off by storm",
     "Thanksgiving parade in New York moved to Saturday, its first postponement in a century.",
     "N. AMERICA", "Culture", "AP", "CONFIRMED", "00:52"),
    ("Mumbai marks 18 years since 26/11",
     "Candles at the Gateway of India for the 166 killed in the 2008 attacks.",
     "S. ASIA", "Security", "ANI", "CONFIRMED", "03:30"),
    ("Gukesh-Sindarov: third draw in a row",
     "Game 3 ends after 60 moves in Geneva; the title match stands level at 1.5-1.5.",
     "GLOBAL", "Sport", "CHESS.COM", "OFFICIAL", "18:00"),
    # ---- panels 4-13 ----
    ("Bank of Korea lifts rate to 3.25%",
     "Third hike of 2026, on a 5-2 vote.",
     "E. ASIA", "Markets", "BOK", "OFFICIAL", "00:00"),
    ("Kim orders more tactical nukes",
     "Nukes to spread across more domains.",
     "E. ASIA", "Security", "KCNA", "OFFICIAL", "02:03"),
    ("Missiles hit Kyiv mall; 7 hurt",
     "Mall hit in Kyiv; ships struck off Odesa.",
     "EUROPE", "War", "REUTERS", "CONFIRMED", "02:00"),
    ("Gaza strikes kill 9",
     "Strikes hit Deir al-Balah, 9 killed.",
     "MIDDLE EAST", "War", "BBC", "CONFIRMED", "08:00"),
    ("Katz: displace 1m in Gaza",
     "Evacuation threatened over Hamas arms.",
     "MIDDLE EAST", "War", "REUTERS", "OFFICIAL", "12:28"),
    ("UK sanctions the Houthis",
     "Assets frozen, bans on four leaders.",
     "EUROPE", "Security", "REUTERS", "OFFICIAL", "02:04"),
    ("Two tankers hit mines off Khasab",
     "IRGC claims blasts; Brent jumps.",
     "MIDDLE EAST", "Energy", "REUTERS", "CLAIM", "11:55"),
    ("Ebola cases pass 12,000 in Congo",
     "Toll: 12,021 cases, 5,904 deaths.",
     "AFRICA", "Health", "AP", "CONFIRMED", "09:00"),
    ("UK net migration falls to 77,000",
     "Lowest since 1997 outside Covid.",
     "EUROPE", "Migration", "ONS", "OFFICIAL", "07:00"),
    ("Blast at Bangkok refinery, 9 hurt",
     "Fireball at Bangchak depot; 3 critical.",
     "SE ASIA", "Energy", "AP", "CONFIRMED", "07:45"),
    # ---- list 14-45 ----
    ("EU splits over Ukraine loan",
     "Leaders clash in Brussels over a new loan and the 2028-34 budget.",
     "EUROPE", "Politics", "REUTERS", "REPORTED", "05:44"),
    ("Drone strike kills 5 in Zaporizhzhia",
     "Parking lot hit in the Russian-held city; three wounded.",
     "EUROPE", "War", "REUTERS", "REPORTED", "10:02"),
    ("Kyiv claims 5 jets hit at Savasleyka",
     "Three MiG-31s and two Su-34s damaged, Ukraine says.",
     "EUROPE", "War", "REUTERS", "CLAIM", "01:39"),
    ("Spain heads for Sunday snap vote",
     "Polls put the PP narrowly ahead; Vox could enter government.",
     "EUROPE", "Politics", "AP", "REPORTED", "00:23"),
    ("Two held over synagogue plot",
     "Raids in Cologne and Heidelberg foil a planned March attack.",
     "EUROPE", "Justice", "AP", "CONFIRMED", "06:00"),
    ("Myanmar rejects parts of ICJ ruling",
     "Leader defies the genocide verdict's reparations orders.",
     "SE ASIA", "Justice", "AP", "OFFICIAL", "10:25"),
    ("Bangladesh lifts garment wage",
     "Pay rise for millions of factory workers is announced.",
     "S. ASIA", "Labour", "REUTERS", "REPORTED", "09:30"),
    ("Bogor mine flood: 13 dead, 13 missing",
     "Rescuers battle water to reach trapped illegal gold miners.",
     "SE ASIA", "Disaster", "AP", "CONFIRMED", "07:31"),
    ("Two Italians killed in Kuwait drone strike",
     "Rome blames an Iranian drone; Tehran denies any attack.",
     "MIDDLE EAST", "War", "REUTERS", "CLAIM", "13:19"),
    ("ISIL blast kills 2 in Hasakah",
     "Suicide attack hits a security checkpoint in north-east Syria.",
     "MIDDLE EAST", "War", "REUTERS", "CONFIRMED", "00:41"),
    ("Blast hits Sanaa; missiles intercepted",
     "Coalition stops missiles over Riyadh and drones in the east.",
     "MIDDLE EAST", "War", "REUTERS", "REPORTED", "00:00"),
    ("Anti-Netanyahu bloc agrees pact",
     "Opposition unites but stays 25 seats short of a majority.",
     "MIDDLE EAST", "Politics", "REUTERS", "REPORTED", "15:00"),
    ("WFP warns Sudan famine deepens",
     "19 killed in Blue Nile as aid runs short.",
     "AFRICA", "Humanitarian", "WFP", "REPORTED", "11:00"),
    ("Cairo tanker driver arrested",
     "Held over the ring-road fire; the toll rises to 31.",
     "AFRICA", "Disaster", "AP", "CONFIRMED", "08:00"),
    ("Shippers demand Hormuz passage",
     "Joint letter calls for freedom of navigation in the strait.",
     "MIDDLE EAST", "Politics", "SAFETY4SEA", "CONFIRMED", "10:38"),
    ("Kyiv admits Benghazi ship strikes",
     "Ukraine confirms its 22 Nov attacks off Libya.",
     "AFRICA", "War", "REUTERS", "CONFIRMED", "16:00"),
    ("Tanker sinks off Ibiza; 1 dead",
     "The Med Emre goes down with 7,000 tonnes of fuel aboard.",
     "EUROPE", "Disaster", "REUTERS", "CONFIRMED", "11:27"),
    ("47,000 women killed by family in 2025",
     "UN report counts intimate-partner and family killings.",
     "GLOBAL", "Humanitarian", "UN", "OFFICIAL", "12:00"),
    ("Memory prices triple on AI demand",
     "RAM costs soar as chip output is drained by AI.",
     "E. ASIA", "Technology", "TRADE PRESS", "REPORTED", "14:00"),
    ("Milei silent on Lula's win",
     "Argentina's president says nothing as Lula takes victory.",
     "S. AMERICA", "Politics", "WNBC", "REPORTED", "17:00"),
    ("Jamaica plans 300 MW of renewables",
     "Island sets a new clean-power target.",
     "CARIBBEAN", "Energy", "REUTERS", "REPORTED", "13:00"),
    ("Solomons hit out at Australia pact",
     "Opposition attacks the security treaty with Canberra.",
     "OCEANIA", "Politics", "REUTERS", "REPORTED", "05:00"),
    ("Nor'easter cuts power to 400,000+",
     "Thanksgiving storm batters the US east coast.",
     "N. AMERICA", "Weather", "AP", "CONFIRMED", "19:00"),
    ("De Cos to lead the ECB",
     "Ex-Spanish central bank chief chosen to succeed Lagarde.",
     "EUROPE", "Markets", "AP", "OFFICIAL", "17:00"),
    ("Guinea-Bissau vote delayed to 2028",
     "Military rulers extend the transition by two years.",
     "AFRICA", "Politics", "AP", "OFFICIAL", "18:07"),
    ("Kurdish protests erupt in Irbil",
     "Thousands march as Baghdad seizes oil and border posts.",
     "MIDDLE EAST", "Politics", "AP", "CONFIRMED", "11:00"),
    ("Jazan refinery hit; worker killed",
     "Projectile strike kills a Nepalese worker, halts operations.",
     "MIDDLE EAST", "Energy", "REUTERS", "CONFIRMED", "19:21"),
    ("Depardieu to stand trial for rape",
     "Paris court orders trial over the alleged 2018 assault.",
     "EUROPE", "Justice", "AP", "OFFICIAL", "13:46"),
    ("Kenya court halts Ebola facility",
     "US-backed quarantine site built without public input, judge rules.",
     "AFRICA", "Health", "AP", "OFFICIAL", "10:20"),
    ("Iraq jails 8 French IS members for life",
     "Two more get 15 years; ten verdicts postponed.",
     "MIDDLE EAST", "Justice", "AFP", "OFFICIAL", "06:28"),
    ("UK-EU treaty texts published",
     "Food deal carries a 10-year exit clause; bill goes to MPs.",
     "EUROPE", "Politics", "BBC", "OFFICIAL", "07:40"),
    ("Bears stun Lions 39-35",
     "Williams finds Odunze with 3 seconds left on Thanksgiving.",
     "N. AMERICA", "Sport", "AP", "CONFIRMED", "21:31"),
]

DATE_CHECK = [
    "Cairo ring-road fire, 31 killed - Wed 25 Nov",
    "USTR tariff plan, 14 economies - Wed 25 Nov",
    "SpaceX Starlink 1m-satellite clearance - Wed 25 Nov",
    "Houthi claim: Ras Tanura refinery hit - Wed 25 Nov",
    "COP31 collapse, Antalya - Sun 22 Nov",
    "Rams 26-13 Packers - Wed 25 Nov",
    "Puerto Rico court voids LUMA deal - Wed 25 Nov",
    "NATO AWACS order for Poland - Mon 23 Nov",
]

TIMELINE = [
    ("00:23", "SPAIN"), ("02:03", "KIM"), ("05:44", "EU LOAN"),
    ("07:31", "BOGOR"), ("11:55", "HORMUZ"), ("13:46", "DEPARDIEU"),
    ("17:00", "DE COS"), ("19:21", "JAZAN"), ("21:31", "BEARS"),
]

REGION_COLORS = {
    "N. AMERICA": (22, 50, 79), "CARIBBEAN": (15, 91, 77),
    "S. AMERICA": (185, 138, 29), "EUROPE": (90, 60, 140),
    "MIDDLE EAST": (166, 28, 28), "AFRICA": (200, 90, 20),
    "S. ASIA": (30, 120, 160), "E. ASIA": (160, 30, 90),
    "SE ASIA": (60, 140, 60), "OCEANIA": (20, 110, 130),
    "GLOBAL": (90, 85, 75),
}

def consistency_check():
    assert len(STORIES) == 45, f"stories: {len(STORIES)}"
    regions = Counter(s[2] for s in STORIES)
    fields = Counter(s[3] for s in STORIES)
    sources = Counter(s[4] for s in STORIES)
    assert len(regions) == 11, f"regions: {len(regions)} {regions}"
    assert len(fields) == 15, f"fields: {len(fields)} {fields}"
    assert sum(regions.values()) == 45
    # no headline may name a DATE CHECK item as 26 Nov news
    for dc in DATE_CHECK:
        key = dc.split(" - ")[0].lower()
        for s in STORIES:
            assert key not in s[0].lower(), f"DATE CHECK clash: {dc} vs {s[0]}"
    return regions, fields, sources

def wrap(d, text, fnt, max_w, max_lines):
    """Greedy wrap; raise (never silently truncate) if it cannot fit."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if not cur:
                raise ValueError(f"word too wide: {w!r}")
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise ValueError(f"overflow ({len(lines)}>{max_lines}): {text!r}")
    return lines

def draw_lines(d, lines, x, y, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def label_color(label):
    return {"OFFICIAL": TEAL, "CONFIRMED": NAVY, "REPORTED": (120, 80, 10),
            "CLAIM": RED, "ONGOING": (120, 80, 10)}[label]

def meta_line(d, x, y, story, fnt):
    head, deck, region, field, src, label, utc = story
    d.text((x, y), f"{region}  |  {src}  |  {utc} UTC", font=fnt, fill=GREY)
    w = d.textlength(f"{region}  |  {src}  |  {utc} UTC", font=fnt)
    d.text((x + w + 6, y), label, font=fnt, fill=label_color(label))

# ---------------- drawn scenes (PIL shapes only, no photos) ----------------
def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 68, 110))
    for bx, bw, bh, bc in [(0, 26, 60, (70, 90, 120)), (30, 22, 80, (55, 75, 105)),
                           (56, 28, 66, (80, 100, 130)), (88, 24, 78, (60, 80, 110))]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=bc)
        for wy in range(y + h - bh + 8, y + h - 4, 14):
            d.rectangle([x + bx + 5, wy, x + bx + bw - 5, wy + 7], fill=(255, 220, 90))
    d.ellipse([x + w * 0.42, y + 6, x + w * 0.78, y + h * 0.52], fill=(230, 60, 60), outline=(255, 255, 255))
    d.ellipse([x + w * 0.50, y + h * 0.52, x + w * 0.58, y + h * 0.62], fill=(230, 60, 60))
    d.line([x + w * 0.60, y + h * 0.52, x + w * 0.60, y + h * 0.78], fill=(255, 255, 255), width=2)
    for cx, cy in [(8, 12), (w - 14, 18), (14, h - 18), (w - 8, h - 10)]:
        d.ellipse([x + cx - 2, y + cy - 2, x + cx + 2, y + cy + 2], fill=(255, 220, 90))

def scene_candles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 34))
    d.polygon([(x + 8, y + h), (x + w * 0.5, y + h * 0.28), (x + w - 8, y + h)], fill=(60, 60, 78))
    d.arc([x + w * 0.38, y + h * 0.45, x + w * 0.62, y + h * 0.95], 180, 360, fill=(40, 40, 55), width=3)
    for i, cx in enumerate([0.22, 0.42, 0.62, 0.82]):
        px = x + w * cx
        d.rectangle([px - 3, y + h * 0.62, px + 3, y + h - 4], fill=(240, 235, 220))
        d.ellipse([px - 4, y + h * 0.52, px + 4, y + h * 0.62], fill=(255, 200, 60))
    d.text((x + 4, y + 2), "166", font=font(True, 11), fill=(255, 220, 90))

def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 50))
    cs = (h - 8) / 8
    ox, oy = x + 4, y + 4
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cs, oy + r * cs, ox + (c + 1) * cs, oy + (r + 1) * cs], fill=(240, 235, 220))
    for (r, c, col) in [(0, 4, (20, 20, 20)), (1, 3, (20, 20, 20)), (6, 5, (250, 250, 250)), (7, 3, (250, 250, 250))]:
        d.ellipse([ox + c * cs + 1, oy + r * cs + 1, ox + (c + 1) * cs - 1, oy + (r + 1) * cs - 1], fill=col, outline=RED)
    tx = x + 4 + cs * 8 + 10
    d.text((tx, y + 8), "GAME 3", font=font(True, 11), fill=(255, 220, 90))
    d.text((tx, y + 26), "1.5 - 1.5", font=font(True, 16), fill=(255, 255, 255))
    d.text((tx, y + 50), "GENEVA", font=font(False, 10), fill=(200, 215, 235))
    d.text((tx, y + 64), "60 MOVES", font=font(False, 10), fill=(200, 215, 235))

def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 50, 79))
    d.polygon([(x + w * 0.15, y + h * 0.30), (x + w * 0.5, y + h * 0.08), (x + w * 0.85, y + h * 0.30)], fill=(240, 235, 220))
    for i in range(4):
        cx = x + w * (0.22 + i * 0.19)
        d.rectangle([cx - 4, y + h * 0.32, cx + 4, y + h * 0.78], fill=(240, 235, 220))
    d.rectangle([x + w * 0.12, y + h * 0.78, x + w * 0.88, y + h * 0.86], fill=(240, 235, 220))
    d.text((x + w - 48, y + 4), "3.25%", font=font(True, 12), fill=(255, 220, 90))

def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 30, 45))
    d.polygon([(x + w * 0.45, y + h * 0.10), (x + w * 0.55, y + h * 0.10),
               (x + w * 0.62, y + h * 0.55), (x + w * 0.38, y + h * 0.55)], fill=(220, 220, 230))
    d.polygon([(x + w * 0.38, y + h * 0.55), (x + w * 0.30, y + h * 0.72), (x + w * 0.50, y + h * 0.62)], fill=(200, 40, 40))
    d.polygon([(x + w * 0.62, y + h * 0.55), (x + w * 0.70, y + h * 0.72), (x + w * 0.50, y + h * 0.62)], fill=(200, 40, 40))
    d.polygon([(x + w * 0.42, y + h * 0.72), (x + w * 0.50, y + h * 0.95), (x + w * 0.58, y + h * 0.72)], fill=(255, 180, 40))
    for sx, sy in [(0.15, 0.2), (0.85, 0.15), (0.8, 0.85), (0.12, 0.8)]:
        d.text((x + w * sx, y + h * sy), "*", font=font(True, 12), fill=(255, 220, 90))

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 80, 100))
    for bx, bw, bf in [(0, 30, 0.55), (34, 24, 0.75), (62, 30, 0.48), (96, 26, 0.65), (126, 30, 0.58)]:
        bh = h * bf
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(45, 50, 65))
        wy = y + h - bh + 6
        while wy < y + h - 4:
            d.rectangle([x + bx + 4, wy, x + bx + bw - 4, wy + 5], fill=(255, 220, 90))
            wy += 12
    d.line([x + w * 0.15, y + 4, x + w * 0.55, y + h * 0.55], fill=(255, 120, 40), width=3)
    d.ellipse([x + w * 0.55 - 8, y + h * 0.55 - 8, x + w * 0.55 + 8, y + h * 0.55 + 8], fill=(255, 120, 40))
    d.ellipse([x + w * 0.55 - 4, y + h * 0.55 - 4, x + w * 0.55 + 4, y + h * 0.55 + 4], fill=(255, 220, 90))

def scene_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 45, 40))
    for bx, bw, bf in [(0, 34, 0.50), (38, 28, 0.68), (70, 30, 0.44), (104, 28, 0.60)]:
        bh = h * bf
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(40, 32, 30))
    cx, cy = x + w * 0.5, y + h * 0.38
    for ang in range(0, 360, 30):
        import math
        r1, r2 = h * 0.28, h * 0.48
        a = math.radians(ang)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=(255, 160, 40), width=3)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 200, 60))

def scene_arrow(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 30, 30))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h * 0.42], fill=(240, 235, 220))
    d.text((x + 14, y + 12), "1M", font=font(True, 15), fill=RED)
    d.polygon([(x + w * 0.2, y + h * 0.55), (x + w * 0.8, y + h * 0.55),
               (x + w * 0.8, y + h * 0.68), (x + w * 0.92, y + h * 0.68),
               (x + w * 0.5, y + h * 0.95), (x + w * 0.08, y + h * 0.68),
               (x + w * 0.2, y + h * 0.68)], fill=(255, 220, 90))

def scene_sanction(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 220))
    d.rectangle([x + w * 0.18, y + h * 0.15, x + w * 0.82, y + h * 0.85], fill=(255, 255, 255), outline=NAVY, width=2)
    for i in range(4):
        d.line([x + w * 0.26, y + h * (0.28 + i * 0.14), x + w * 0.74, y + h * (0.28 + i * 0.14)], fill=GREY, width=2)
    d.ellipse([x + w * 0.55, y + h * 0.10, x + w * 0.95, y + h * 0.55], outline=RED, width=4)
    d.line([x + w * 0.60, y + h * 0.50, x + w * 0.90, y + h * 0.15], fill=RED, width=4)

def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(25, 70, 95))
    d.polygon([(x + w * 0.08, y + h * 0.55), (x + w * 0.92, y + h * 0.55),
               (x + w * 0.82, y + h * 0.78), (x + w * 0.18, y + h * 0.78)], fill=(120, 40, 30))
    d.rectangle([x + w * 0.60, y + h * 0.30, x + w * 0.78, y + h * 0.55], fill=(240, 235, 220))
    d.line([x, y + h * 0.82, x + w, y + h * 0.82], fill=(255, 255, 255), width=2)
    d.line([x + 8, y + h * 0.90, x + w - 8, y + h * 0.90], fill=(255, 255, 255), width=2)
    cx, cy = x + w * 0.22, y + h * 0.28
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([cx + 7 * math.cos(a), cy + 7 * math.sin(a), cx + 12 * math.cos(a), cy + 12 * math.sin(a)],
               fill=(30, 30, 30), width=2)

def scene_virus(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 70, 60))
    cx, cy = x + w * 0.38, y + h * 0.5
    r_in, r_out = h * 0.32, h * 0.42
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([cx + r_in * math.cos(a), cy + r_in * math.sin(a), cx + r_out * math.cos(a), cy + r_out * math.sin(a)],
               fill=(255, 200, 60), width=3)
        d.ellipse([cx + r_out * math.cos(a) - 3, cy + r_out * math.sin(a) - 3,
                   cx + r_out * math.cos(a) + 3, cy + r_out * math.sin(a) + 3], fill=(255, 200, 60))
    d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], fill=(200, 60, 60))
    d.text((x + w * 0.62, y + h * 0.30), "12,021", font=font(True, 13), fill=(255, 255, 255))
    d.text((x + w * 0.62, y + h * 0.58), "CASES", font=font(True, 9), fill=(255, 220, 90))

def scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    d.polygon([(x + w * 0.15, y + h * 0.45), (x + w * 0.75, y + h * 0.30),
               (x + w * 0.85, y + h * 0.38), (x + w * 0.55, y + h * 0.55),
               (x + w * 0.30, y + h * 0.58)], fill=(255, 255, 255), outline=NAVY)
    d.polygon([(x + w * 0.45, y + h * 0.30), (x + w * 0.55, y + h * 0.15), (x + w * 0.60, y + h * 0.32)], fill=(255, 255, 255), outline=NAVY)
    for i, bh in enumerate([18, 26, 34]):
        bx = x + w * (0.55 + i * 0.14)
        d.rectangle([bx, y + h - 8 - bh, bx + 10, y + h - 8], fill=TEAL)
    d.line([x + 6, y + h - 8, x + w - 6, y + h - 8], fill=NAVY, width=2)
    d.text((x + 6, y + 4), "77,000", font=font(True, 11), fill=NAVY)

def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(50, 45, 55))
    for bx, bw in [(8, 18), (30, 14), (48, 20), (72, 14), (90, 18)]:
        d.rectangle([x + bx, y + h * 0.30, x + bx + bw, y + h], fill=(90, 85, 95))
        d.polygon([(x + bx, y + h * 0.30), (x + bx + bw / 2, y + h * 0.18), (x + bx + bw, y + h * 0.30)], fill=(120, 115, 125))
    cx, cy = x + w * 0.78, y + h * 0.30
    d.polygon([(cx - 8, cy), (cx, cy - 16), (cx + 8, cy), (cx + 4, cy + 10), (cx - 4, cy + 10)], fill=(255, 160, 40))
    d.ellipse([cx - 14, cy - 22, cx + 14, cy + 2], fill=(120, 120, 130))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(255, 120, 40))

SCENES = [scene_parade, scene_candles, scene_chess, scene_bank, scene_missile,
          scene_kyiv, scene_blast, scene_arrow, scene_sanction, scene_tanker,
          scene_virus, scene_plane, scene_refinery]

def section_head(d, x, y, w, text):
    d.text((x, y), text, font=font(True, 11), fill=NAVY)
    d.line([x, y + 15, x + w, y + 15], fill=NAVY, width=2)

def build():
    regions, fields, sources = consistency_check()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    n_stories = len(STORIES)
    counts_line = (f"{n_stories} STORIES  |  {len(regions)} REGIONS  |  "
                   f"{len(fields)} FIELDS  |  {len(sources)} SOURCES  |  ALL TIMES UTC")

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.text((10, 8), "THE WORLD IN ONE DAY", font=font(True, 30), fill=(255, 255, 255))
    d.text((10, 46), "Thursday 26 November 2026", font=font(True, 15), fill=(255, 220, 90))
    tw = d.textlength(counts_line, font=font(True, 11))
    d.text((W - 10 - tw, 52), counts_line, font=font(True, 11), fill=(200, 215, 235))
    d.text((W - 10 - d.textlength("FREE EDITION", font=font(True, 11)), 10),
           "FREE EDITION", font=font(True, 11), fill=(255, 220, 90))
    d.rectangle([0, 80, W, 84], fill=RED)

    # ---------- 3 big leads ----------
    y0, lh = 90, 186
    colw = 324
    for i in range(3):
        x = 8 + i * (colw + 8)
        s = STORIES[i]
        d.rectangle([x, y0, x + colw, y0 + lh], fill=LIGHT, outline=RULE, width=1)
        d.rectangle([x, y0, x + 26, y0 + 22], fill=RED)
        d.text((x + 8, y0 + 3), str(i + 1), font=font(True, 13), fill=(255, 255, 255))
        d.text((x + 32, y0 + 4), s[2], font=font(True, 10), fill=RED)
        SCENES[i](d, x + 2, y0 + 24, colw - 4, 84)
        ty = y0 + 114
        lines = wrap(d, s[0], font(True, 15), colw - 12, 2)
        ty = draw_lines(d, lines, x + 6, ty, font(True, 15), INK, 17)
        lines = wrap(d, s[1], font(False, 10), colw - 12, 2)
        ty = draw_lines(d, lines, x + 6, ty + 2, font(False, 10), (40, 40, 40), 11)
        meta_line(d, x + 6, y0 + lh - 14, s, font(False, 8))

    # ---------- panels 4-13: 2 rows x 5 ----------
    py0 = 282
    pw, ph, gap = 196, 110, 6
    for r in range(2):
        for c in range(5):
            i = 3 + r * 5 + c
            x = 8 + c * (pw + gap)
            y = py0 + r * (ph + 4)
            s = STORIES[i]
            d.rectangle([x, y, x + pw, y + ph], fill=LIGHT, outline=RULE, width=1)
            SCENES[i](d, x + 2, y + 2, pw - 4, 44)
            d.rectangle([x, y + 46, x + 20, y + 62], fill=NAVY)
            d.text((x + 6, y + 48), str(i + 1), font=font(True, 10), fill=(255, 255, 255))
            lines = wrap(d, s[0], font(True, 10), pw - 10, 2)
            ty = draw_lines(d, lines, x + 5, y + 64, font(True, 10), INK, 12)
            lines = wrap(d, s[1], font(False, 8), pw - 10, 1)
            draw_lines(d, lines, x + 5, y + 88, font(False, 8), (40, 40, 40), 10)
            meta_line(d, x + 5, y + ph - 11, s, font(False, 7))

    # ---------- list 14-45: 2 columns x 16 rows ----------
    ly = 512
    section_head(d, 8, ly, 1008, "THE DAY IN BRIEF  —  STORIES 14-45")
    ly += 20
    row_h = 17
    for k in range(32):
        i = 13 + k
        col, row = divmod(k, 16)
        x = 8 + col * 508
        y = ly + row * row_h
        s = STORIES[i]
        num = f"{i + 1}."
        d.text((x, y), num, font=font(True, 9), fill=RED)
        nx = x + d.textlength(num + " ", font=font(True, 9))
        meta = f"  ({s[4]} - {s[5]} - {s[6]} UTC)"
        mw = d.textlength(meta, font=font(False, 8))
        avail = 496 - (nx - x) - mw
        head = wrap(d, s[0], font(True, 9), avail, 1)[0]
        hw = d.textlength(head, font=font(True, 9))
        d.text((nx, y), head, font=font(True, 9), fill=INK)
        # deck: fill remaining space on the same line after the headline
        rest = avail - hw - 6
        if rest > 40:
            deck_words, deck_txt = (" - " + s[1]).split(), ""
            for wd in deck_words:
                t = (deck_txt + " " + wd).strip()
                if d.textlength(t, font=font(False, 9)) <= rest:
                    deck_txt = t
                else:
                    break
            if deck_txt:
                d.text((nx + hw + 4, y), deck_txt, font=font(False, 9), fill=(40, 40, 40))
        d.text((x + 496 - mw, y), meta, font=font(False, 8), fill=GREY)
    list_bottom = ly + 16 * row_h
    return img, d, regions, fields, sources, list_bottom

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-158, 58)],
    [(-80, 10), (-60, 5), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30), (-60, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -45), (-80, -30), (-80, -15)],
    [(-10, 36), (-9, 43), (0, 44), (3, 43), (8, 44), (12, 45), (18, 55), (20, 60), (25, 65), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45), (25, 40), (20, 38), (12, 38), (8, 39), (0, 36)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 5)],
    [(40, 68), (50, 70), (60, 70), (70, 72), (90, 75), (110, 75), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 45), (140, 40), (130, 35), (127, 33), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 10), (75, 8), (70, 20), (65, 25), (60, 25), (55, 26), (50, 29), (48, 30), (45, 32), (42, 38), (40, 42), (40, 50), (40, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]

PINS = [(-74, 40.7), (72.8, 19.0), (6.1, 46.2), (127, 37.5), (125.8, 39),
        (30.5, 50.4), (34.5, 31.5), (38, 33), (-0.1, 51.5), (56.5, 26.5),
        (29, 0), (-3, 53), (100.5, 13.7)]

def finish(img, d, regions, fields, sources, list_bottom):
    y = list_bottom + 6
    # ---------- bottom band: map | timeline | date check ----------
    band_h = 116
    d.line([8, y, 1016, y], fill=RULE, width=1)
    # map
    mx, my, mw, mh = 8, y + 16, 328, band_h - 20
    d.text((mx, y + 2), "WHERE IT HAPPENED - STORIES 1-13", font=font(True, 10), fill=NAVY)
    d.rectangle([mx, my, mx + mw, my + mh], fill=(225, 235, 240), outline=RULE, width=1)
    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (80 - lat) / 140 * mh)
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(190, 200, 185), outline=(120, 125, 115))
    for i, (lo, la) in enumerate(PINS, start=1):
        px, py = proj(lo, la)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(i)
        tw = d.textlength(t, font=font(True, 7))
        d.text((px - tw / 2, py - 5), t, font=font(True, 7), fill=(255, 255, 255))
    # timeline
    tx, tw2 = 344, 336
    d.text((tx, y + 2), "THE DAY IN UTC", font=font(True, 10), fill=NAVY)
    line_y = y + 62
    d.line([tx, line_y, tx + tw2, line_y], fill=NAVY, width=2)
    for k, (t, tag) in enumerate(TIMELINE):
        hh, mm = int(t[:2]), int(t[3:])
        px = tx + ((hh * 60 + mm) / 1440) * tw2
        d.ellipse([px - 3, line_y - 3, px + 3, line_y + 3], fill=RED, outline=(255, 255, 255), width=1)
        above = (k % 2 == 0)
        t1, t2 = font(True, 7), font(False, 7)
        for txt, fnt, dy in [(t, t1, 0), (tag, t2, 9)]:
            wtxt = d.textlength(txt, font=fnt)
            lx = min(max(tx, px - wtxt / 2), tx + tw2 - wtxt)
            ly = line_y - 26 + dy if above else line_y + 8 + dy
            d.text((lx, ly), txt, font=fnt, fill=INK if fnt is t1 else GREY)
    # date check
    dx, dw = 688, 328
    d.rectangle([dx, y, dx + dw, y + band_h], outline=RED, width=2)
    d.rectangle([dx, y, dx + dw, y + 18], fill=RED)
    d.text((dx + 6, y + 3), "DATE CHECK - NOT 26 NOVEMBER", font=font(True, 10), fill=(255, 255, 255))
    cy = y + 22
    for item in DATE_CHECK:
        d.text((dx + 6, cy), "x  " + item, font=font(False, 8), fill=INK)
        cy += 11

    # ---------- region bar ----------
    by = y + band_h + 8
    total = sum(regions.values())
    bx = 8
    order = ["N. AMERICA", "CARIBBEAN", "S. AMERICA", "EUROPE", "MIDDLE EAST",
             "AFRICA", "S. ASIA", "E. ASIA", "SE ASIA", "OCEANIA", "GLOBAL"]
    for r in order:
        wseg = max(4, int(1008 * regions[r] / total))
        d.rectangle([bx, by, bx + wseg, by + 13], fill=REGION_COLORS[r])
        bx += wseg
    legend = "  -  ".join(f"{r} {regions[r]}" for r in order)
    d.text((8, by + 17), legend, font=font(False, 8), fill=INK)

    # ---------- markets ticker ----------
    ty = by + 34
    d.rectangle([0, ty, W, ty + 20], fill=(20, 20, 20))
    ticker = ("BRENT $96.57 - THURSDAY SETTLE, HIGHEST SINCE 6 NOV   |   "
              "US MARKETS CLOSED FOR THANKSGIVING   |   BANK OF KOREA 3.25%   |   "
              "ECB: DE COS TO SUCCEED LAGARDE")
    d.text((8, ty + 4), ticker, font=font(True, 9), fill=(255, 220, 90))

    # ---------- footer ----------
    fy = ty + 26
    d.text((8, fy), "THE WORLD IN ONE DAY  -  drawn scenes, no photographs  -  "
                    "sourcing: OFFICIAL / CONFIRMED / REPORTED / CLAIM  -  every story first reported 26 Nov 2026",
           font=font(False, 8), fill=GREY)
    d.text((8, fy + 12), "Sources: AP, Reuters, BBC, AFP, ANI, ONS, BOK, KCNA, Chess.com, WFP, UN, Safety4Sea, trade press, WNBC.",
           font=font(False, 8), fill=GREY)

def main():
    img, d, regions, fields, sources, list_bottom = build()
    finish(img, d, regions, fields, sources, list_bottom)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), img.size
    assert size <= 1048576, f"entry.png too big: {size}"
    print(f"entry.png: {img.size[0]}x{img.size[1]}, {size} bytes")
    print(f"stories={len(STORIES)} regions={len(regions)} {dict(regions)}")
    print(f"fields={len(fields)} sources={len(sources)}")

if __name__ == "__main__":
    main()
