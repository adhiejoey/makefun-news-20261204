#!/usr/bin/env python3
"""Render the make.fun news-image entry for Friday 4 December 2026.

Build-time only (Pillow is fine here). Produces entry.png, 1024x1024,
white high-contrast newspaper front page: masthead, world map with 3 pins,
3 story panels with flat-vector illustrations, a time-zone timeline,
an ALSO REPORTED strip and a source footer.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FDIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = FDIR + "DejaVuSans-Bold.ttf"
REG = FDIR + "DejaVuSans.ttf"
SERIFB = FDIR + "DejaVuSerif-Bold.ttf"

BLACK = (15, 15, 15)
GREY = (90, 90, 90)
RED = (198, 12, 20)
DARKRED = (150, 8, 14)
LAND = (216, 227, 235)
LANDLINE = (130, 155, 175)
PANELBG = (247, 247, 245)
RULE = (200, 200, 200)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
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


def draw_center(draw, cx, y, text, fnt, fill=BLACK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def text_halo(draw, xy, text, fnt, fill=BLACK):
    x, y = xy
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1)):
        draw.text((x + dx, y + dy), text, font=fnt, fill=(255, 255, 255))
    draw.text((x, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- map
# Coarse continent outlines in (lon, lat); drawn equirectangular.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-80, 73), (-75, 62), (-70, 45), (-75, 35), (-80, 25), (-90, 21),
     (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 70), (-30, 76), (-50, 80), (-60, 76)],
    # South America
    [(-80, 10), (-75, 0), (-70, -10), (-70, -20), (-65, -35), (-70, -52),
     (-65, -55), (-60, -40), (-50, -30), (-40, -20), (-35, -8), (-45, 0),
     (-55, 5), (-65, 10), (-75, 10)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (10, 64), (5, 60), (5, 58), (-5, 58), (-10, 52), (-10, 43)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (51, 12), (45, 0), (40, -10), (35, -20), (32, -28),
     (25, -34), (18, -35), (15, -25), (12, -15), (9, 0), (9, 4), (-8, 5),
     (-13, 8), (-17, 12)],
    # Asia
    [(30, 62), (40, 68), (55, 70), (70, 73), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (130, 35), (127, 33), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (98, 15), (95, 20), (90, 22), (85, 20),
     (80, 15), (77, 8), (75, 12), (70, 20), (65, 25), (60, 25), (55, 26),
     (50, 29), (48, 30), (45, 30), (40, 32), (36, 36), (30, 36), (28, 40),
     (28, 45), (30, 50)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -19),
     (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
     (126, -14), (122, -17), (118, -20)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (142, 45), (140, 42), (137, 37), (133, 35)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
]

MAP_X0, MAP_X1 = 12, 1012
MAP_TOP, MAP_H = 140, 160


def project(lon, lat):
    x = MAP_X0 + (lon + 180) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_TOP + (75 - lat) / 135.0 * MAP_H
    return (x, y)


def draw_map(draw):
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LANDLINE, width=2)
    # equator hint
    _, eq_y = project(0, 0)
    draw.line([(MAP_X0, eq_y), (MAP_X1, eq_y)], fill=(225, 228, 232), width=1)


def draw_pin(draw, lon, lat, num, label, label_xy, anchor="left"):
    x, y = project(lon, lat)
    r = 13
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED,
                 outline=(255, 255, 255), width=3)
    f = font(BOLD, 15)
    tw = draw.textlength(str(num), font=f)
    draw.text((x - tw / 2, y - 10), str(num), font=f, fill=(255, 255, 255))
    lf = font(BOLD, 19)
    lx, ly = label_xy
    lw = draw.textlength(label, font=lf)
    if anchor == "right":
        lx -= lw
    text_halo(draw, (lx, ly), label, lf)
    # leader line from just below the label to the pin (never through text)
    start_x = min(max(x, lx), lx + lw)
    draw.line([(start_x, ly + 20), (x, y - r)], fill=RED, width=2)


# ------------------------------------------------------- illustrations
def ill_kyiv(draw, x0, y0, w, h):
    """Mourning Kyiv: dusk sky, skyline, Ukrainian flag at half-mast."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(43, 58, 85))
    # stars
    for sx, sy in [(30, 18), (90, 30), (160, 14), (230, 26), (270, 16),
                   (55, 48), (200, 44)]:
        draw.ellipse([x0 + sx - 2, y0 + sy - 2, x0 + sx + 2, y0 + sy + 2],
                     fill=(255, 235, 150))
    # skyline — lighter slate than the dusk sky so it reads at 300px
    base = y0 + h
    buildings = [(0, 70, 52, 110), (48, 55, 96, 110), (92, 78, 150, 110),
                 (146, 48, 196, 110), (192, 72, 250, 110), (246, 60, 300, 110)]
    for bx, by, bx2, _ in buildings:
        draw.rectangle([x0 + bx, y0 + by, x0 + bx2, base], fill=(58, 74, 106))
        for wy in range(by + 12, 104, 16):
            for wx in range(bx + 8, bx2 - 8, 16):
                if (wx + wy) % 32 == 0:
                    draw.rectangle([x0 + wx, y0 + wy, x0 + wx + 6, y0 + wy + 8],
                                   fill=(255, 205, 90))
    # flagpole at half-mast, centre-right
    px = x0 + 168
    draw.rectangle([px, y0 + 18, px + 4, base], fill=(220, 220, 220))
    # flag flown halfway down the pole (blue over yellow)
    fy = y0 + 52
    draw.rectangle([px + 4, fy, px + 44, fy + 11], fill=(0, 91, 187))
    draw.rectangle([px + 4, fy + 11, px + 44, fy + 22], fill=(255, 213, 0))
    # black mourning ribbon on the pole
    draw.rectangle([px - 2, y0 + 18, px + 10, y0 + 26], fill=(10, 10, 10))
    # three candles in front
    for cx in (x0 + 30, x0 + 52, x0 + 74):
        draw.rectangle([cx, base - 22, cx + 6, base - 8], fill=(240, 240, 230))
        draw.ellipse([cx - 1, base - 30, cx + 7, base - 20], fill=(255, 180, 40))


def ill_kim(draw, x0, y0, w, h):
    """Dawn return: rising sun, hills, red train crossing a bridge."""
    # dawn sky bands
    bands = [(255, 190, 110), (255, 205, 140), (255, 220, 170), (250, 235, 200)]
    bh = h // 4
    for i, c in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x0 + w, y0 + (i + 1) * bh], fill=c)
    # sun
    sx, sy = x0 + w - 70, y0 + 34
    draw.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill=(255, 140, 40))
    # hills
    draw.polygon([(x0, y0 + h), (x0, y0 + 88), (x0 + 110, y0 + 62),
                  (x0 + 200, y0 + 88), (x0 + w, y0 + 74), (x0 + w, y0 + h)],
                 fill=(90, 140, 90))
    draw.polygon([(x0, y0 + h), (x0, y0 + 100), (x0 + 130, y0 + 82),
                  (x0 + w, y0 + 96), (x0 + w, y0 + h)], fill=(60, 110, 70))
    # bridge
    by = y0 + 104
    draw.rectangle([x0, by, x0 + w, by + 6], fill=(120, 80, 50))
    for bx in range(10, w, 34):
        draw.line([(x0 + bx, by + 6), (x0 + bx, y0 + h)], fill=(120, 80, 50),
                  width=3)
    # red train
    tx, ty = x0 + 28, by - 30
    draw.rectangle([tx, ty, tx + 210, ty + 30], fill=(198, 12, 20))
    draw.rectangle([tx + 210, ty + 6, tx + 238, ty + 30], fill=(150, 8, 14))
    for wx in range(tx + 12, tx + 200, 34):
        draw.rectangle([wx, ty + 8, wx + 22, ty + 20], fill=(255, 240, 200))
    draw.ellipse([tx + 216, ty + 10, tx + 232, ty + 24], fill=(255, 240, 200))
    for cx in (tx + 20, tx + 120, tx + 200):
        draw.ellipse([cx - 8, ty + 30, cx + 8, ty + 46], fill=(30, 30, 30))
    # two small flags: China and North Korea, on the train roof
    fx = tx + 40
    draw.rectangle([fx, ty - 22, fx + 2, ty], fill=(60, 60, 60))
    draw.rectangle([fx + 2, ty - 22, fx + 26, ty - 10], fill=(222, 0, 0))
    fx = tx + 150
    draw.rectangle([fx, ty - 22, fx + 2, ty], fill=(60, 60, 60))
    draw.rectangle([fx + 2, ty - 22, fx + 26, ty - 16], fill=(0, 60, 160))
    draw.rectangle([fx + 2, ty - 16, fx + 26, ty - 10], fill=(222, 0, 0))


def ill_hague(draw, x0, y0, w, h):
    """The Hague court: classical courthouse, columns, scales of justice."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 233, 240))
    # pediment
    draw.polygon([(x0 + 40, y0 + 34), (x0 + w - 40, y0 + 34),
                  (x0 + w // 2, y0 + 8)], fill=(70, 95, 125))
    draw.ellipse([x0 + w // 2 - 9, y0 + 16, x0 + w // 2 + 9, y0 + 34],
                 fill=(255, 215, 90))
    # columns
    for cx in (x0 + 62, x0 + 122, x0 + 182, x0 + 242):
        draw.rectangle([cx - 11, y0 + 40, cx + 11, y0 + 108], fill=(245, 245, 240))
        draw.rectangle([cx - 15, y0 + 36, cx + 15, y0 + 42], fill=(210, 210, 200))
        draw.rectangle([cx - 15, y0 + 106, cx + 15, y0 + 112], fill=(210, 210, 200))
    # steps
    draw.rectangle([x0 + 20, y0 + 112, x0 + w - 20, y0 + 118], fill=(160, 170, 180))
    draw.rectangle([x0 + 8, y0 + 118, x0 + w - 8, y0 + 124], fill=(140, 150, 160))
    # scales of justice, small, bottom right
    sx, sy = x0 + w - 42, y0 + h - 34
    draw.line([(sx, sy - 26), (sx, sy + 8)], fill=(60, 60, 60), width=3)
    draw.line([(sx - 18, sy - 26), (sx + 18, sy - 26)], fill=(60, 60, 60), width=3)
    for dx in (-18, 18):
        draw.line([(sx + dx, sy - 26), (sx + dx, sy - 12)], fill=(60, 60, 60),
                  width=2)
        draw.arc([sx + dx - 10, sy - 14, sx + dx + 10, sy + 2],
                 start=0, end=180, fill=(60, 60, 60), width=2)
    draw.ellipse([sx - 4, sy - 30, sx + 4, sy - 22], fill=(255, 215, 90))
    # gavel, bottom left
    gx, gy = x0 + 26, y0 + h - 26
    draw.line([(gx, gy), (gx + 26, gy - 14)], fill=(120, 80, 40), width=4)
    draw.rectangle([gx + 20, gy - 22, gx + 38, gy - 8], fill=(90, 60, 30))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # top red rule
    d.rectangle([0, 0, W, 8], fill=RED)

    # ---- masthead
    y = 22
    y = draw_center(d, W // 2, y, "FRIDAY 4 DECEMBER 2026", font(SERIFB, 56))
    y += 2
    sub = "T H E   W O R L D   I N   O N E   D A Y"
    draw_center(d, W // 2, y, sub, font(BOLD, 24), fill=RED)
    y = 118
    d.line([(24, y), (W - 24, y)], fill=BLACK, width=3)
    d.line([(24, y + 5), (W - 24, y + 5)], fill=BLACK, width=1)

    # ---- world map with pins
    draw_map(d)
    draw_pin(d, 4.3, 52.1, 3, "THE HAGUE", (430, 146))
    draw_pin(d, 30.5, 50.4, 1, "KYIV", (612, 156))
    draw_pin(d, 125.7, 39.0, 2, "PYONGYANG", (848, 148), anchor="right")
    d.text((24, 304), "THREE STORIES SHAPE THE DAY  —  KYIV  ·  PYONGYANG  ·  THE HAGUE",
           font=font(BOLD, 15), fill=GREY)

    # ---- three story panels
    px0, py0 = 24, 322
    pw, ph = 312, 400
    gap = 20
    panels = [
        ("1  ·  KYIV, UKRAINE", "A CITY MOURNS",
         "13", "CIVILIANS KILLED",
         "Kyiv mourns 13 civilians killed in Russian strikes on 2\u20133 Dec. "
         "The Oasis mall in Obolon was hit; Germany summoned Russia\u2019s envoy "
         "after its embassy was damaged.",
         ill_kyiv),
        ("2  ·  PYONGYANG", "KIM COMES HOME",
         "44", "YEARS SINCE THE LAST VISIT",
         "Kim Jong Un returns home after the first state visit to China by a "
         "North Korean leader in 44 years. Kim called it a step to \u201ca new "
         "higher stage\u201d in ties.",
         ill_kim),
        ("3  ·  THE HAGUE", "DUTERTE ON TRIAL",
         "~100", "WITNESSES PLANNED",
         "The trial of ex-president Rodrigo Duterte resumes at the ICC. A second "
         "witness testifies after Nobel laureate Maria Ressa. A verdict is not "
         "expected before 2028.",
         ill_hague),
    ]
    for i, (kicker, head, big, biglab, body, ill) in enumerate(panels):
        x = px0 + i * (pw + gap)
        d.rectangle([x, py0, x + pw, py0 + ph], outline=(190, 190, 190), width=2)
        d.rectangle([x, py0, x + pw, py0 + 30], fill=BLACK)
        kf = font(BOLD, 16)
        d.text((x + 10, py0 + 6), kicker, font=kf, fill=(255, 255, 255))
        ill(d, x + 6, py0 + 36, pw - 12, 118)
        yy = py0 + 160
        yy = draw_center(d, x + pw // 2, yy, head, font(BOLD, 24))
        yy += 2
        yy = draw_center(d, x + pw // 2, yy, big, font(SERIFB, 38), fill=RED)
        yy += 14
        yy = draw_center(d, x + pw // 2, yy, biglab, font(BOLD, 14), fill=GREY)
        yy += 10
        bf = font(REG, 16)
        for ln in wrap(d, body, bf, pw - 28):
            d.text((x + 14, yy), ln, font=bf, fill=BLACK)
            yy += 20

    # ---- timeline
    ty = 740
    d.line([(24, ty), (W - 24, ty)], fill=BLACK, width=3)
    d.text((24, ty + 8), "THE DAY IN TIME", font=font(BOLD, 18), fill=RED)
    rows = [
        ("DAWN  ·  KST", "Kim crosses back into North Korea after his China visit"),
        ("10:00  ·  CET", "Duterte trial resumes in The Hague \u2014 second witness testifies"),
        ("ALL DAY", "Kyiv mourns \u2014 flags at half-mast, entertainment banned"),
    ]
    ry = ty + 34
    tf = font(BOLD, 17)
    df = font(REG, 17)
    for t, desc in rows:
        d.text((24, ry), t, font=tf, fill=BLACK)
        d.text((190, ry), desc, font=df, fill=BLACK)
        ry += 23

    # ---- also reported
    ay = 854
    d.line([(24, ay), (W - 24, ay)], fill=BLACK, width=2)
    d.text((24, ay + 8), "ALSO REPORTED", font=font(BOLD, 18), fill=RED)
    items = [
        ("3 Dec", "El Ni\u00f1o is the strongest since modern records began in 1950 \u2014 "
         "seas +3.7\u00b0C; 49 million more people at risk of acute hunger by end of 2027. (WMO)"),
        ("3 Dec", "M5.5 quake hits \u00c7orum, T\u00fcrkiye \u2014 felt as far as Ankara; "
         "no deaths reported. (AFAD)"),
    ]
    iy = ay + 34
    for tag, text in items:
        tagf = font(BOLD, 14)
        tw = d.textlength(tag, font=tagf) + 14
        d.rounded_rectangle([24, iy, 24 + tw, iy + 22], radius=4, fill=RED)
        d.text((24 + 7, iy + 3), tag, font=tagf, fill=(255, 255, 255))
        inf = font(REG, 15)
        for ln in wrap(d, text, inf, W - 24 - (24 + tw + 12) - 24):
            d.text((24 + tw + 12, iy + 2), ln, font=inf, fill=BLACK)
            iy += 19
        iy += 6

    # ---- footer
    fy = 972
    d.line([(24, fy), (W - 24, fy)], fill=RULE, width=1)
    draw_center(d, W // 2, fy + 8,
                "Sources: Reuters, KCNA, BBC, Al Jazeera, WMO, AFAD \u2014 as reported 4 December 2026",
                font(REG, 14), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
