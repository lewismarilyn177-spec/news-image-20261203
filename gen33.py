# SPDX-License-Identifier: MIT
"""Render one 1024x1024 newspaper front page of Thursday 3 December 2026 news.
Writes /output/entry.png (path via MAKEFUN_OUTPUT_DIR). No network, deterministic.
"""
import os
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
FONTS = ROOT / "fonts"

PAPER = "#f5efe0"
NAVY = "#1a2340"
INK = "#2b2b2b"
RED = "#c0392b"
GREY = "#5a5a5a"

HEROES = [
    ("Kyiv, Ukraine", "RUSSIAN DRONES HIT HEART OF KYIV",
     "Daytime swarm damages German embassy and the National Opera House; at least 24 "
     "killed across Ukraine, 10 in Kyiv, 6 at a Kharkiv bus station."),
    ("Beijing, China", "KIM ENDS FIRST-EVER STATE VISIT TO CHINA",
     "Two-day summit (Dec 1-3) closes in Tianjin; Xi pledges China's 'firm support' as "
     "the first such visit by a North Korean leader since 1982."),
    ("Nouadhibou, Mauritania", "MIGRANT BOAT TRAGEDY: 224 MISSING",
     "Pirogue of 395 from Bargny, Senegal, ran out of food and water; more than 100 "
     "feared dead on the Atlantic route to the Canaries."),
]

GRID = [
    ("BEIRUT", "UN: Israel likely committed war crimes in Lebanon", "Rights chief Volker Turk urges action; Israel rejects the findings."),
    ("WASHINGTON", "Senate passes Epstein files bill, sent to Trump", "House voted 419-4; Justice Dept could be sued for redacting records."),
    ("WASHINGTON", "Pentagon says China tested a space weapon", "Beijing's test disclosed as the two powers push rival space agendas."),
    ("OMAHA", "Warren Buffett, investing legend, dies at 96", "Berkshire Hathaway builder kept his home and heart in Omaha."),
    ("BONN", "World crossed 2C warming threshold in November", "AFP analysis of record data; UN warns of catastrophic heatwaves."),
    ("BRUSSELS", "NATO ministers meet; Rubio fears war may spread", "US envoy sees 'alarming' signs the conflict could metastasise."),
]

ALSO = [
    ("HOUTHI DRONE KILLS 4 CHILDREN", "Displaced family's tent hit in Lahij, Yemen"),
    ("HOUTHI STRIKE KILLS 60 SOLDIERS", "Yemeni unit hit across the Saudi border"),
    ("MISSILE DEBRIS HITS RIYADH TOWER", "Coalition says office tower struck by wreckage"),
    ("FAMINE WARNINGS 'FLASHING RED'", "UN names Somalia, South Sudan, Sudan; $2.8bn gap"),
    ("HAITI TROOPS PUSH INTO CARREFOUR", "Salvadoran forces join anti-gang operation"),
    ("SIBERIAN COLD GRIPS BALKANS", "Temperatures plunge to -20C across region"),
    ("LAHORE AQI CROSSES 500", "World's most polluted major city on Wednesday"),
    ("CALIFORNIA FLOODS AND MUDSLIDES", "Extreme rainfall slams the southern coast"),
    ("LA WILDLIFE CROSSING OPENS", "Enormous overpass spans 101 freeway"),
    ("FORD RECALLS 704,000 VEHICLES", "US recall over cabin carbon-monoxide risk"),
    ("FORD ENDS COLOGNE OUTPUT", "German plant closure hits about 2,300 jobs"),
    ("TRUMP AUTHORIZES AID TO SYRIA", "Defence equipment flows as ties normalise"),
    ("US-AZERBAIJAN CHARTER SIGNED", "Trump and Aliyev end 34-year restrictions"),
    ("TURKEY TO GIVE UP S-400s", "Trump greenlights F-35 sale to Ankara"),
    ("SUPREME COURT WEIGHS AR-15 BANS", "Justices hear challenge to rifle prohibitions"),
    ("FORT HOOD EXECUTION PROCEEDS", "Appeals court allows Nidal Hasan death sentence"),
    ("DEMS MOVE TO BLOCK SAUDI NUKE DEAL", "Senators target Trump-Riyadh agreement"),
    ("POPE CALLS CHURCH ATTACKS RACIST", "Condemns settler strikes on West Bank churches"),
    ("EISENKOT CONFIDENT ON GOVERNMENT", "Israeli kingmaker seals coalition deals"),
    ("UAE QUITS SUDAN 'QUAD' TALKS", "Pulls out of mediation as war effort falters"),
    ("KENYA BEGINS CRUDE PRODUCTION", "First commercial oil output flows in Turkana"),
    ("GHANA INFLATION EASES TO 5.4%", "Reference rate falls to record 8.77%"),
    ("EGYPT PMI SLUMPS TO 46.4", "Non-oil sector contracts for a fifth month"),
    ("NIGERIA BREAKS GROUND ON FIBRE", "90,000 km network project gets under way"),
    ("AFRICAN STARTUPS RAISE $326.8M", "November funding tally across the continent"),
    ("GOLD CLIMBS TO $3,645", "Bullion rally lifts silver by 2.5%"),
    ("RUPIAH HITS RECORD LOW", "Indonesia's currency sags on energy costs"),
    ("VENEZUELA SIGNS 85 OIL DEALS", "Pacts with 44 firms; Delcy pardons protesters"),
    ("VACA MUERTA PROJECT APPROVED", "Argentina okays $1.07bn GeoPark shale plan"),
    ("INDIA VOTES TO EXPAND PARLIAMENT", "Lawmakers back enlarging both chambers"),
    ("HASINA DELAYS BANGLADESH RETURN", "Ex-PM postpones Dec 16 homecoming"),
    ("CAMBODIA SEIZED NK SHIPS", "Three vessels broke UN sanctions, US says"),
    ("MALAYSIA DRUG BUST: 22 HELD", "Military officers among those arrested"),
    ("AUSTRALIA SEAL T20 SERIES 3-2", "Marsh hits 105 to beat England in Canberra"),
    ("NEWCASTLE 2-1 MAN UNITED", "Pochettino loses first three league games"),
]

REGIONS = [
    ("North America", 40, -100), ("Latin America", -15, -60), ("Europe", 50, 15),
    ("Ukraine", 50, 31), ("West Africa", 12, -8), ("East Africa", 2, 38),
    ("Middle East", 25, 45), ("East Asia", 35, 115), ("South Asia", 22, 78),
    ("Southeast Asia", 10, 105), ("Oceania", -25, 135),
]

# Coarse continent outlines (lon, lat)
CONTINENTS = [
    # North America
    [(-168, 65), (-140, 70), (-125, 72), (-95, 74), (-80, 73), (-65, 62), (-55, 52),
     (-65, 45), (-75, 38), (-81, 25), (-97, 18), (-105, 22), (-115, 30), (-125, 40),
     (-135, 58), (-150, 60)],
    # Greenland
    [(-45, 60), (-30, 68), (-20, 75), (-30, 82), (-55, 82), (-58, 70)],
    # South America
    [(-77, 8), (-60, 10), (-50, 0), (-40, -8), (-40, -20), (-55, -35), (-70, -52),
     (-75, -40), (-72, -18), (-80, -5)],
    # Europe
    [(-10, 36), (0, 43), (10, 44), (20, 40), (28, 41), (40, 45), (55, 55), (60, 62),
     (40, 66), (30, 70), (20, 70), (5, 60), (-5, 58), (-8, 52), (-10, 48)],
    # Africa
    [(-17, 15), (-8, 5), (8, 4), (10, -5), (14, -18), (18, -34), (28, -33), (40, -20),
     (51, 10), (43, 12), (35, 20), (33, 30), (20, 32), (10, 34), (-6, 36), (-16, 28)],
    # Asia
    [(60, 62), (90, 70), (110, 75), (140, 72), (160, 68), (170, 66), (140, 55),
     (130, 42), (122, 30), (108, 18), (100, 8), (95, 15), (88, 22), (80, 10),
     (72, 20), (62, 25), (55, 25), (58, 40), (48, 42), (48, 55)],
    # Indonesia / SEA islands
    [(95, 5), (105, 0), (115, -3), (130, -3), (140, -6), (140, -10), (120, -9),
     (105, -7), (98, 0)],
    # Australia
    [(114, -22), (122, -18), (132, -12), (142, -11), (150, -22), (153, -28),
     (146, -39), (134, -33), (118, -35)],
    # Japan
    [(130, 32), (137, 35), (142, 40), (144, 44), (140, 42), (133, 34)],
    # UK
    [(-5, 50), (-2, 54), (-4, 58), (-6, 55)],
]


def inpoly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def load(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, width, color, lh):
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=color)
        y += lh
    return y


def draw_map(d, x0, y0, w, h):
    def proj(lon, lat):
        return x0 + (lon + 180) / 360 * w, y0 + (80 - lat) / 140 * h
    for poly in CONTINENTS:
        pts = [proj(lo, la) for lo, la in poly]
        for gx in range(0, w, 7):
            for gy in range(0, h, 7):
                if inpoly(gx + x0, gy + y0, pts):
                    d.ellipse([x0 + gx - 1, y0 + gy - 1, x0 + gx + 1, y0 + gy + 1], fill=GREY)
    for name, lat, lon in REGIONS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=PAPER)
    return proj


def draw_illo(d, x, y, w, h, kind):
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=2)
    cx, cy = x + w / 2, y + h / 2
    if kind == 0:  # drone over city
        for i, (bx, bh) in enumerate([(12, 30), (34, 48), (56, 22), (78, 40), (100, 26)]):
            d.rectangle([x + bx, y + h - bh - 8, x + bx + 16, y + h - 8], fill=GREY)
        d.rectangle([cx - 22, cy - 26, cx + 22, cy - 6], fill=NAVY)
        d.ellipse([cx - 30, cy - 32, cx - 22, cy - 24], outline=NAVY, width=3)
        d.ellipse([cx + 22, cy - 32, cx + 30, cy - 24], outline=NAVY, width=3)
        d.polygon([cx, cy + 6, cx - 5, cy + 22, cx + 5, cy + 22], fill=RED)
    elif kind == 1:  # train / handshake summit
        d.rectangle([x + 16, cy - 12, x + w - 16, cy + 14], fill=NAVY)
        for i in range(4):
            d.rectangle([x + 26 + i * 28, cy - 6, x + 44 + i * 28, cy + 8], fill=PAPER)
        d.ellipse([cx - 26, cy - 32, cx - 10, cy - 16], outline=RED, width=3)
        d.ellipse([cx + 10, cy - 32, cx + 26, cy - 16], outline=RED, width=3)
    elif kind == 2:  # capsized boat / lifebuoy
        d.rectangle([x + 10, y + h - 24, x + w - 10, y + h - 14], fill=NAVY)
        for i in range(8):
            d.arc([x + i * 20 - 8, y + h - 34, x + i * 20 + 16, y + h - 12], 180, 360, fill=GREY, width=2)
        d.ellipse([cx - 18, cy - 30, cx + 18, cy + 6], fill=RED)
        d.ellipse([cx - 8, cy - 20, cx + 8, cy - 4], fill=PAPER)
    elif kind == 3:  # scales of justice
        d.line([cx, y + 12, cx, y + h - 12], fill=NAVY, width=3)
        d.line([cx - 34, y + 20, cx + 34, y + 20], fill=NAVY, width=3)
        d.polygon([cx - 34, y + 20, cx - 44, y + 36, cx - 24, y + 36], outline=NAVY, width=2)
        d.polygon([cx + 34, y + 20, cx + 24, y + 36, cx + 44, y + 36], outline=NAVY, width=2)
    elif kind == 4:  # capitol
        bx0, bx1 = x + 10, x + w - 10
        d.rectangle([bx0, y + h - 26, bx1, y + h - 10], fill=NAVY)
        d.polygon([cx, y + 8, bx1, cy, bx0, cy], fill=NAVY)
        for i in range(4):
            d.rectangle([bx0 + 6 + i * (w - 12) // 5, cy, bx0 + 12 + i * (w - 12) // 5, y + h - 12], fill=NAVY)
    elif kind == 5:  # satellite
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=NAVY)
        d.rectangle([x + 2, cy - 8, max(x + 3, cx - 12), cy + 8], outline=NAVY, width=3)
        d.rectangle([min(x + w - 3, cx + 12), cy - 8, x + w - 2, cy + 8], outline=NAVY, width=3)
        d.arc([cx - 20, cy + 6, cx + 20, cy + 46], 20, 160, fill=RED, width=2)


def main():
    out = ROOT / "entry.png"

    W = H = 1024
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = load("DejaVuSerif-Bold.ttf", 46)
    f_date = load("DejaVuSans.ttf", 15)
    f_hero_h = load("DejaVuSerif-Bold.ttf", 17)
    f_hero_b = load("DejaVuSans.ttf", 11)
    f_kick = load("DejaVuSans-Bold.ttf", 9)
    f_card_h = load("DejaVuSerif-Bold.ttf", 12)
    f_card_b = load("DejaVuSans.ttf", 10)
    f_sec = load("DejaVuSerif-Bold.ttf", 19)
    f_leg = load("DejaVuSans.ttf", 11)
    f_also = load("DejaVuSans.ttf", 10)
    f_also_b = load("DejaVuSans-Bold.ttf", 10)
    f_num = load("DejaVuSans-Bold.ttf", 11)
    f_foot = load("DejaVuSans.ttf", 10)

    # ---- masthead ----
    d.rectangle([0, 0, W, 96], fill=PAPER)
    d.text((W / 2, 26), "THE GLOBAL CHRONICLE", font=f_mast, fill=NAVY, anchor="ma")
    d.text((W / 2, 78), "THURSDAY, 3 DECEMBER 2026  ·  THE WORLD IN ONE DAY  ·  44 DATED STORIES  ·  11 REGIONS",
           font=f_date, fill=INK, anchor="ma")
    d.line([16, 14, W - 16, 14], fill=NAVY, width=4)
    d.line([16, 98, W - 16, 98], fill=NAVY, width=2)
    d.line([16, 103, W - 16, 103], fill=NAVY, width=1)

    # ---- hero band ----
    hy, hh = 112, 196
    hw = (W - 64) // 3
    for i, (kick, head, body) in enumerate(HEROES):
        x = 16 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], outline=NAVY, width=2)
        ix, iw = x + 8, hw - 16
        draw_illo(d, ix, hy + 6, iw, 78, i)
        ty = hy + 92
        d.text((x + 8, ty), kick.upper(), font=f_kick, fill=RED)
        ty += 14
        for ln in wrap(d, head, f_hero_h, iw - 4)[:2]:
            d.text((x + 8, ty), ln, font=f_hero_h, fill=NAVY)
            ty += 20
        text_block(d, x + 8, ty + 2, body, f_hero_b, iw - 4, INK, 13)
    d.line([16, 318, W - 16, 318], fill=NAVY, width=2)

    # ---- numbered card grid (2 rows x 3 cols) ----
    gy0 = 322
    cw = (W - 56) // 3
    ch = 72
    n = 1
    for r in range(2):
        for c in range(3):
            lead, body = GRID[r * 3 + c][1], GRID[r * 3 + c][2]
            x, y = 16 + c * (cw + 4), gy0 + r * (ch + 6)
            d.rectangle([x, y, x + cw, y + ch], outline=NAVY, width=1)
            d.rectangle([x + 4, y + 4, x + 44, y + ch - 4], fill=PAPER, outline=NAVY)
            tile = Image.new("RGB", (38, ch - 10), PAPER)
            td = ImageDraw.Draw(tile)
            draw_illo(td, 0, 0, 38, ch - 10, 3 + (n % 3))
            img.paste(tile, (x + 5, y + 5))
            d.rectangle([x + 4, y + 4, x + 20, y + 18], fill=PAPER)
            d.text((x + 7, y + 5), str(n), font=f_num, fill=RED)
            ty = y + 7
            for ln in wrap(d, lead.upper(), f_card_h, cw - 58)[:2]:
                d.text((x + 52, ty), ln, font=f_card_h, fill=NAVY)
                ty += 13
            text_block(d, x + 52, ty + 4, body, f_card_b, cw - 60, INK, 11)
            n += 1

    # ---- world map ----
    my = gy0 + 2 * (ch + 6) + 4
    d.text((16, my), "THE DAY ACROSS 11 REGIONS", font=f_sec, fill=NAVY, anchor="la")
    my += 26
    mw, mh = 560, 188
    draw_map(d, 16, my, mw, mh)
    lx = 16 + mw + 18
    ly = my + 6
    for name, lat, lon in REGIONS:
        d.ellipse([lx, ly + 3, lx + 11, ly + 14], fill=RED)
        d.text((lx + 17, ly + 2), name, font=f_leg, fill=INK)
        ly += 19

    # ---- ALSO ON THURSDAY ----
    ay = my + mh + 14
    d.text((16, ay), "ALSO ON THURSDAY", font=f_sec, fill=NAVY, anchor="la")
    d.line([16, ay + 24, W - 16, ay + 24], fill=NAVY, width=2)
    ay += 30
    colw = (W - 60) // 2
    rows = (len(ALSO) + 1) // 2
    f_ch = 12
    for i, (lead, desc) in enumerate(ALSO):
        col, row = i // rows, i % rows
        x, y = 16 + col * (colw + 20), ay + row * f_ch
        d.text((x, y), str(i + 1), font=f_num, fill=RED)
        d.text((x + 18, y), lead, font=f_also_b, fill=INK)
        wlead = d.textlength(lead, font=f_also_b)
        rem = colw - 24 - wlead
        t = " — " + desc
        while d.textlength(t + "…", font=f_also) > rem and len(t) > 8:
            t = t[:-1]
        if d.textlength(t, font=f_also) > rem:
            t = t.rstrip() + "…"
        d.text((x + 20 + wlead, y), t, font=f_also, fill=GREY)

    # ---- footer ----
    d.line([16, H - 40, W - 16, H - 40], fill=NAVY, width=2)
    d.text((W / 2, H - 32),
           "Sources: DW · Reuters · AFP · AP · BBC · Euronews · Dawn · IANS · Newsbase · IOM — Thursday 3 December 2026",
           font=f_foot, fill=GREY, anchor="ma")
    d.line([16, H - 10, W - 16, H - 10], fill=NAVY, width=4)

    img.save(out, "PNG", optimize=True)
    size = out.stat().st_size
    print(f"entry.png rendered: {size} bytes")


if __name__ == "__main__":
    main()
