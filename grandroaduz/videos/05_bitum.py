"""Yöl bitumlari va markalari. Animatsion video 1080x1350. Manbalar: GOST 22245-90, GOST 33133-2014, GOST 11955-82."""
import math, subprocess, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
m = importlib.import_module("03_loyiha_6_bosqich")
from PIL import Image, ImageDraw
W, H, S, FPS = m.W, m.H, m.S, m.FPS
P, text, font, ease, back, mix, polyline = m.P, m.text, m.font, m.ease, m.back, m.mix, m.polyline
Y, WHITE, MUTED, NAVY, GREY, BLUE, GREEN, RED = m.Y, m.WHITE, m.MUTED, m.NAVY, m.GREY, m.BLUE, m.GREEN, m.RED
BG = m.BG
STARTS = [0.0, 6, 12, 17, 26, 40, 52, 62, 72, 80]   # main() da ovozga moslab almashtiriladi
DUR = 90.0
BLK = (20, 20, 24)
FRAC = [0.0]   # joriy sahna ulushi (0..1)
SUB = {}       # sahna ichidagi vaqt belgilari (ulush)

def head(dr, title, sub, k):
    text(dr, (60, 230), title, font("Black", 62), WHITE, "la", ease(k * 4))
    if sub: text(dr, (60, 310), sub, font("SemiBold", 34), MUTED, "la", ease(k * 4 - 0.4))

def s_title(dr, k):
    text(dr, (540, 300), "Bitum —", font("Black", 96), WHITE, "mm", ease(k * 3))
    text(dr, (540, 410), "yölning yelimi", font("Black", 96), Y, "mm", ease(k * 3 - 0.3))
    # asfaltbeton tarkibi
    a = ease(k * 2 - 0.6)
    if a > 0:
        x0, y0, w, h = 140, 640, 800, 110
        dr.rounded_rectangle([P(x0, y0), P(x0 + w * a, y0 + h)], 20 * S, fill=(120, 115, 105))
        bw = w * 0.06 * ease(k * 2 - 1.2)
        if bw > 1: dr.rectangle([P(x0 + w * a - bw, y0), P(x0 + w * a, y0 + h)], fill=BLK)
        text(dr, (x0, y0 - 40), "Asfaltbeton tarkibi", font("Bold", 32), MUTED, "la", a)
        b = ease(k * 2 - 1.3)
        text(dr, (x0 + 20, y0 + 55), "çaqiq tosh + qum + mineral kukun", font("Bold", 30), WHITE, "lm", b)
        text(dr, (x0 + w, y0 + 170), "bitum ≈ 5–7%", font("Black", 54), Y, "rm", b)
        dr.line([P(x0 + w - 25, y0 + h + 5), P(x0 + w - 25, y0 + 135)], fill=mix(NAVY, Y, b), width=4 * S)

def s_why(dr, k):
    head(dr, "Bitum xato tanlansa", None, k)
    for j, (t, sub, col) in enumerate([("Yozda", "yumşab, iz (koleya) qoladi", RED), ("Qişda", "mörtlaşib, yoriq ketadi", BLUE)]):
        a = ease(k * 3 - j * 0.6)
        if a <= 0: continue
        x0 = 70 + j * 480
        dr.rounded_rectangle([P(x0, 420), P(x0 + 450, 1000)], 30 * S, fill=mix(NAVY, (24, 38, 58), a))
        text(dr, (x0 + 225, 480), t, font("Black", 56), col, "mm", a)
        # yöl kesimi
        dr.rectangle([P(x0 + 40, 700), P(x0 + 410, 760)], fill=mix(NAVY, (55, 58, 66), a))
        if j == 0:
            for c in (150, 300):
                dr.ellipse([P(x0 + c - 50, 680), P(x0 + c + 50, 735)], fill=mix(NAVY, (24, 38, 58), a))
        else:
            pts = [(x0 + 220, 700), (x0 + 205, 720), (x0 + 235, 735), (x0 + 215, 760)]
            dr.line([P(*p) for p in pts], fill=mix(NAVY, (24, 38, 58), a), width=6 * S)
        text(dr, (x0 + 225, 880), sub.replace("möртlaşib", "mörtlaşib"), font("Bold", 30), WHITE, "mm", a)

def s_types(dr, k):
    head(dr, "3 asosiy tur", None, k)
    items = [("1", "Yopişqoq yöl bitumlari", "BND · issiq asfaltbeton", Y),
             ("2", "Suyuq yöl bitumlari", "SG · MG · MGO · sovuq asfalt", BLUE),
             ("3", "Polimer-bitum bog‘lovçilar", "PBB · SBS polimer", GREEN)]
    for j, (n, t, sub, col) in enumerate(items):
        a = ease(k * 3 - j * 0.5)
        if a <= 0: continue
        y = 420 + j * 230
        on = FRAC[0] >= SUB.get("types_hl", 2)
        hl = on and j == 0
        dim = 0.35 if (on and j > 0) else 1.0
        a = a * dim
        dr.rounded_rectangle([P(60, y), P(1020, y + 190)], 28 * S, fill=mix(NAVY, (48, 44, 20) if hl else (24, 38, 58), a),
                             outline=mix(NAVY, Y, a) if hl else None, width=3 * S)
        dr.ellipse([P(95, y + 45), P(195, y + 145)], fill=mix(NAVY, col, a))
        text(dr, (145, y + 97), n, font("Black", 56), NAVY, "mm", a)
        text(dr, (230, y + 72), t.replace("bog‘lovçilar", "boğlovçilar"), font("Black", 44), WHITE, "lm", a)
        text(dr, (230, y + 130), sub, font("SemiBold", 30), MUTED, "lm", a)

def s_pen(dr, k):
    head(dr, "Penetratsiya", "+25 °C da igna necha 0,1 mm botadi", k)
    # idiş
    cx = 540
    dr.rounded_rectangle([P(cx - 260, 820), P(cx + 260, 1120)], 20 * S, fill=(60, 64, 72))
    dr.rectangle([P(cx - 240, 840), P(cx + 240, 1100)], fill=BLK)
    d = 120 * ease((k - 0.15) * 2)
    dr.line([P(cx, 520 + d), P(cx, 840 + d)], fill=(210, 215, 225), width=6 * S)
    dr.rounded_rectangle([P(cx - 50, 470 + d), P(cx + 50, 525 + d)], 10 * S, fill=GREY)
    text(dr, (cx + 90, 497 + d), "100 g · 5 s", font("Bold", 30), MUTED, "lm", ease(k * 3))
    if d > 5:
        dr.line([P(cx + 300, 840), P(cx + 300, 840 + d)], fill=Y, width=5 * S)
        val = int(round(d / 120 * 75))
        text(dr, (cx + 330, 840 + d / 2), f"{val} × 0,1 mm", font("Black", 40), Y, "lm", 1)
    b = ease(k * 3 - 1.8)
    text(dr, (540, 1220), "Raqam kiçik — bitum qattiqroq", font("Black", 44), WHITE, "mm", b)

def s_grades(dr, k):
    head(dr, "BND markalari", "GOST 22245-90 · penetratsiya, 0,1 mm", k)
    rows = [("BND 40/60", "40–60", "juda issiq · oğir yuk", RED),
            ("BND 60/90", "61–90", "Özbekiston uçun universal", Y),
            ("BND 90/130", "91–130", "moʼtadil · salqin", GREEN),
            ("BND 130/200", "131–200", "sovuq iqlim", BLUE),
            ("BND 200/300", "201–300", "keskin sovuq · yengil", (140, 160, 230))]
    for j, (mk, pen, use, col) in enumerate(rows):
        a = ease(k * 4 - j * 0.35)
        if a <= 0: continue
        y = 420 + j * 150
        f = FRAC[0]
        hl = (j == 1 and f < SUB.get("g1", 0.33)) or (j == 0 and SUB.get("g1", .33) <= f < SUB.get("g2", .66)) or (j >= 2 and f >= SUB.get("g2", .66))
        dr.rounded_rectangle([P(60, y), P(1020, y + 125)], 24 * S, fill=mix(NAVY, (48, 44, 20) if hl else (24, 38, 58), a),
                             outline=mix(NAVY, Y, a) if hl else None, width=3 * S)
        dr.rectangle([P(60, y + 20), P(72, y + 105)], fill=mix(NAVY, col, a))
        text(dr, (100, y + 62), mk, font("Black", 42), WHITE, "lm", a)
        text(dr, (470, y + 62), pen, font("Black", 40), col, "lm", a)
        text(dr, (640, y + 62), use, font("SemiBold", 25), WHITE if hl else MUTED, "lm", a)
    text(dr, (60, 1215), "GOST 33133-2014: BND 35/50 · 50/70 · 70/100 · 100/130 · 130/200", font("SemiBold", 28), MUTED, "la", ease(k * 3 - 2.2))

def s_liquid(dr, k):
    head(dr, "Suyuq yöl bitumlari", "GOST 11955-82 · sovuq asfalt, grunt mustahkamlaş", k)
    items = [("SG", "örtaça tezlikda quyuqlaşadi", "SG 40/70 · 70/130 · 130/200"),
             ("MG", "sekin quyuqlaşadi", "MG 40/70 · 70/130 · 130/200"),
             ("MGO", "neft qoldiqlaridan, sekin", "MGO 40/70 · 70/130 · 130/200")]
    for j, (n, t, sub) in enumerate(items):
        a = ease(k * 3 - j * 0.5)
        if a <= 0: continue
        y = 440 + j * 230
        dr.rounded_rectangle([P(60, y), P(1020, y + 190)], 28 * S, fill=mix(NAVY, (24, 38, 58), a))
        dr.rounded_rectangle([P(90, y + 45), P(250, y + 145)], 24 * S, fill=mix(NAVY, BLUE, a))
        text(dr, (170, y + 97), n, font("Black", 46), NAVY, "mm", a)
        text(dr, (285, y + 72), t, font("Bold", 38), WHITE, "lm", a)
        text(dr, (285, y + 130), sub, font("SemiBold", 28), MUTED, "lm", a)

def s_pbb(dr, k):
    head(dr, "Polimer-bitum (PBB)", "oddiy bitum + SBS polimer", k)
    a = ease(k * 3)
    # molekulalar
    import random
    rnd = random.Random(3)
    for i in range(40):
        x = 120 + rnd.random() * 840; y = 470 + rnd.random() * 380
        dr.ellipse([P(x - 9, y - 9), P(x + 9, y + 9)], fill=mix(NAVY, (90, 90, 95), a))
    b = ease(k * 2.5 - 0.5)
    pts = [(120 + i * 42, 660 + 120 * math.sin(i * 0.9)) for i in range(21)]
    polyline(dr, pts, b, GREEN, 8)
    pts2 = [(120 + i * 42, 560 + 90 * math.cos(i * 0.7)) for i in range(21)]
    polyline(dr, pts2, b, GREEN, 8)
    c = ease(k * 3 - 1.5)
    for j, t in enumerate(["issiq-sovuqqa çidamli", "yoriqlarga çidamli", "PBB 40 · 60 · 90 · 130"]):
        y = 960 + j * 75
        text(dr, (100, y), ("✓ " if j < 2 else "") + t, font("Bold", 38), GREEN if j < 2 else Y, "lm", ease(k * 3 - 1.5 - j * 0.3))

def s_rule(dr, k):
    head(dr, "Oddiy qoida", None, k)
    for j, (t, sub, col) in enumerate([("Issiq iqlim + oğir yuk", "qattiqroq bitum · BND 40/60", RED),
                                       ("Özbekiston, umumiy", "BND 60/90", Y),
                                       ("Sovuq iqlim", "yumşoqroq bitum · BND 90/130 va undan", BLUE)]):
        a = ease(k * 3 - j * 0.5)
        if a <= 0: continue
        y = 430 + j * 240
        dr.rounded_rectangle([P(60, y), P(1020, y + 200)], 28 * S, fill=mix(NAVY, (24, 38, 58), a))
        dr.rectangle([P(60, y + 30), P(74, y + 170)], fill=mix(NAVY, col, a))
        text(dr, (110, y + 70), t, font("Black", 44), WHITE, "lm", a)
        text(dr, (110, y + 135), sub, font("Bold", 34), col, "lm", a)

def s_outro(dr, k):
    text(dr, (540, 440), "Saqlab qöying,", font("Black", 72), WHITE, "mm", ease(k * 4))
    text(dr, (540, 530), "hamkasblarga ulaşing", font("Black", 64), Y, "mm", ease(k * 4 - 0.3))
    b = ease(k * 4 - 0.8)
    dr.rounded_rectangle([P(270, 660), P(810, 750)], 45 * S, fill=mix(NAVY, Y, b))
    text(dr, (540, 705), "Obuna böling: @yol_muhandis", font("Bold", 34), NAVY, "mm", b)
    text(dr, (540, 1250), "GOST 22245-90 · GOST 33133-2014 · GOST 11955-82", font("Medium", 24), GREY, "mm", ease(k * 4 - 1.2))

SCENES = [s_title, s_why, s_types, s_pen, s_grades, s_liquid, s_pbb, s_rule, s_outro]

def frame(tt):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    text(dr, (60, 62), "AVTOMOBIL YÖLLARI UZ", font("Bold", 26), Y)
    text(dr, (W - 60, 62), "@yol_muhandis", font("SemiBold", 26), MUTED, "ra")
    i = max(j for j in range(len(SCENES)) if STARTS[j] <= tt)
    end = STARTS[i + 1] if i + 1 < len(SCENES) else DUR
    el = tt - STARTS[i]
    k = min(1.0, el / min(6.0, end - STARTS[i]))     # animatsiya 6 s ichida
    kk = (tt - STARTS[i]) / (end - STARTS[i])
    FRAC[0] = kk
    layer = im.copy(); SCENES[i](ImageDraw.Draw(layer), k)
    al = 1 - ease((kk - 1 + 0.35 / (end - STARTS[i])) * (end - STARTS[i]) / 0.35) if i + 1 < len(SCENES) else 1
    im = Image.blend(im, layer, max(0.0, min(1.0, al)))
    return im.resize((W, H), Image.LANCZOS)

if __name__ == "__main__":
    OUT = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--starts":
        STARTS = [float(x) for x in sys.argv[3].split(",")]; DUR = float(sys.argv[4])
        if len(sys.argv) > 5:
            for kv in sys.argv[5].split(","):
                kx, vx = kv.split("="); SUB[kx] = float(vx)
    elif len(sys.argv) > 2:
        frame(float(sys.argv[2])).save(OUT); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                          "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print("tayyor", OUT)
