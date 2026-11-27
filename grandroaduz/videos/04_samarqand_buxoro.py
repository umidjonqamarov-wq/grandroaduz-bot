"""Yangilik: Samarqand — Buxoro pullik avtomagistrali (kun.uz, 04.11.2026). Animatsion video 1080x1350."""
import math, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import importlib
m = importlib.import_module("03_loyiha_6_bosqich")
from PIL import Image, ImageDraw
W, H, S, FPS = m.W, m.H, m.S, m.FPS
P, text, font, ease, back, mix, polyline = m.P, m.text, m.font, m.ease, m.back, m.mix, m.polyline
Y, WHITE, MUTED, NAVY, GREY, BLUE, GREEN = m.Y, m.WHITE, m.MUTED, m.NAVY, m.GREY, m.BLUE, m.GREEN
BG = m.BG

STARTS = [0.0, 3.15, 14.53, 22.41, 30.32, 38.59, 56.22, 61.34]
DUR = 65.8
SAM, BUX = (860, 820), (220, 980)

def tag(dr, a):
    dr.rounded_rectangle([P(60, 150), P(250, 200)], 25 * S, fill=mix(NAVY, (200, 60, 60), a))
    text(dr, (155, 175), "YANGILIK", font("Black", 26), WHITE, "mm", a)
    text(dr, (W - 60, 175), "04.11.2026", font("SemiBold", 26), MUTED, "rm", a)

def city(dr, xy, name, a, below=True):
    if a <= 0: return
    r = 16 * back(a * 1.4)
    dr.ellipse([P(xy[0] - r - 10, xy[1] - r - 10), P(xy[0] + r + 10, xy[1] + r + 10)], fill=mix(NAVY, (60, 50, 10), a))
    dr.ellipse([P(xy[0] - r, xy[1] - r), P(xy[0] + r, xy[1] + r)], fill=Y)
    text(dr, (xy[0], xy[1] + (52 if below else -52)), name, font("Bold", 38), WHITE, "mm", a)

def oldroad(t):
    pts = []
    for i in range(61):
        s = i / 60
        x = SAM[0] + (BUX[0] - SAM[0]) * s
        y = SAM[1] + (BUX[1] - SAM[1]) * s + 120 * math.sin(math.pi * s * 2) + 40 * math.sin(s * 17)
        pts.append((x, y))
    return pts

def scene_title(dr, k):
    tag(dr, ease(k * 4))
    text(dr, (540, 330), "Samarqand — Buxoro", font("Black", 76), WHITE, "mm", ease(k * 3))
    a = ease(k * 3 - 0.6)
    text(dr, (460, 520), "5 soat", font("Black", 92), MUTED, "rm", a)
    if a > 0:
        dr.line([P(170, 525), P(170 + 290 * ease(k * 3 - 1.2), 525)], fill=(220, 80, 70), width=10 * S)
    b = ease(k * 3 - 1.3)
    text(dr, (540, 520), "→", font("Black", 80), Y, "mm", b)
    text(dr, (620, 520), "1,5 soat", font("Black", 92), Y, "lm", b)
    city(dr, SAM, "Samarqand", ease(k * 2 - 0.5)); city(dr, BUX, "Buxoro", ease(k * 2 - 0.6))
    polyline(dr, [SAM, BUX], ease(k * 2 - 1.0), Y, 10)

def scene_map(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "Yangi pullik avtomagistral", font("Black", 58), WHITE, "la", ease(k * 4))
    text(dr, (60, 345), "Prezidentimiz topşiriği · Buxoro, 4-noyabr", font("SemiBold", 32), MUTED, "la", ease(k * 4 - 0.4))
    polyline(dr, oldroad(k), 1, (70, 85, 105), 8)
    text(dr, (540, 1180), "hozirgi yöl", font("Medium", 28), GREY, "mm", ease(k * 3))
    polyline(dr, [SAM, BUX], ease(k * 1.6 - 0.2), Y, 14)
    city(dr, SAM, "Samarqand", 1, False); city(dr, BUX, "Buxoro", 1)
    for j, (lbl, x) in enumerate([("pullik", 290), ("sement-beton", 560), ("magistral", 830)]):
        a = ease(k * 3 - 1.0 - j * 0.25)
        if a > 0:
            dr.rounded_rectangle([P(x - 125, 470), P(x + 125, 530)], 30 * S, outline=mix(NAVY, Y, a), width=3 * S)
            text(dr, (x, 500), lbl, font("Bold", 30), Y, "mm", a)

def scene_bars(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "Yöl vaqti", font("Black", 64), WHITE, "la", ease(k * 4))
    a = ease(k * 2.2)
    dr.rounded_rectangle([P(60, 480), P(60 + 900 * a, 600)], 20 * S, fill=(80, 90, 110))
    text(dr, (60, 440), "Hozir", font("Bold", 36), MUTED, "la", ease(k * 4))
    text(dr, (60 + 900 * a - 30, 540), f"~{5 * a:.1f} soat".replace(".", ","), font("Black", 54), WHITE, "rm", a)
    b = ease(k * 2.2 - 0.9)
    dr.rounded_rectangle([P(60, 760), P(60 + 270 * b, 880)], 20 * S, fill=Y) if b > 0.02 else None
    text(dr, (60, 720), "Yangi avtomagistral", font("Bold", 36), Y, "la", ease(k * 4 - 1.2))
    text(dr, (360, 820), "~1,5 soat", font("Black", 54), Y, "lm", b)
    c = ease(k * 3 - 2.2)
    text(dr, (540, 1060), "3,3 baravar tezroq", font("Black", 72), WHITE, "mm", c)

def scene_steps(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "Keyingi qadamlar", font("Black", 64), WHITE, "la", ease(k * 4))
    steps = [("1", "Bosh reja", "loyiha konsepsiyasi"), ("2", "Şeriklar bilan muzokara", "moliyalaştiriş"), ("3", "Quriliş", "muddati hali e’lon qilinmagan")]
    for j, (n, h1, h2) in enumerate(steps):
        a = ease(k * 3 - j * 0.55)
        if a <= 0: continue
        y = 460 + j * 220
        dr.ellipse([P(70, y), P(170, y + 100)], fill=mix(NAVY, Y, a))
        text(dr, (120, y + 52), n, font("Black", 56), NAVY, "mm", a)
        text(dr, (210, y + 30), h1, font("Black", 46), WHITE, "lm", a)
        text(dr, (210, y + 82), h2, font("Medium", 30), MUTED, "lm", a)
        if j < 2:
            dr.line([P(120, y + 110), P(120, y + 110 + 100 * ease(k * 3 - j * 0.55 - 0.4))], fill=mix(NAVY, Y, a * 0.6), width=4 * S)
    text(dr, (60, 1180), "Narx va muddat hali aytilmagan", font("SemiBold", 30), (230, 120, 100), "la", ease(k * 3 - 1.8))

def scene_rail(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "+ Tezyurar temir yöl", font("Black", 64), WHITE, "la", ease(k * 4))
    text(dr, (60, 345), "ikki şahar örtasida ham rejalaştirilgan", font("SemiBold", 34), MUTED, "la", ease(k * 4 - 0.4))
    city(dr, SAM, "Samarqand", 1, True); city(dr, BUX, "Buxoro", 1)
    polyline(dr, [SAM, BUX], 1, Y, 12)
    off = -80
    r1 = [(SAM[0] + 10, SAM[1] + off), (BUX[0] + 10, BUX[1] + off)]
    polyline(dr, r1, ease(k * 1.8), (170, 180, 200), 6)
    a = ease(k * 1.8)
    if a > 0:
        n = int(22 * a)
        for i in range(n + 1):
            s = i / 22; x = r1[0][0] + (r1[1][0] - r1[0][0]) * s; y = r1[0][1] + (r1[1][1] - r1[0][1]) * s
            dr.line([P(x - 6, y - 14), P(x + 6, y + 14)], fill=(170, 180, 200), width=3 * S)
        tx = r1[0][0] + (r1[1][0] - r1[0][0]) * a; ty = r1[0][1] + (r1[1][1] - r1[0][1]) * a
        dr.rounded_rectangle([P(tx - 40, ty - 22), P(tx + 40, ty + 22)], 12 * S, fill=BLUE)
    text(dr, (540, 1180), "avtomagistral  ·  temir yöl", font("Medium", 28), MUTED, "mm", ease(k * 3))

def scene_outro(dr, k):
    text(dr, (540, 420), "Siz bu yöldan", font("Black", 72), WHITE, "mm", ease(k * 4))
    text(dr, (540, 510), "foydalanarmidingiz?", font("Black", 72), Y, "mm", ease(k * 4 - 0.3))
    b = ease(k * 4 - 0.8)
    dr.rounded_rectangle([P(300, 640), P(780, 730)], 45 * S, fill=mix(NAVY, Y, b))
    text(dr, (540, 685), "Izohda yozing", font("Bold", 38), NAVY, "mm", b)
    text(dr, (540, 830), "@yol_muhandis", font("SemiBold", 32), MUTED, "mm", ease(k * 4 - 1.2))
    text(dr, (540, 1250), "Manba: kun.uz (04.11.2026), spot.uz, anhor.uz", font("Medium", 24), GREY, "mm", ease(k * 4 - 1.2))

def scene_concrete(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "Nega sement-beton?", font("Black", 64), WHITE, "la", ease(k * 4))
    # ikki qoplama kesimi
    for j, (name, col, top, life, c2) in enumerate([("Asfaltbeton", (45, 48, 56), 600, "odatda qisqaroq", MUTED),
                                                     ("Sement-beton", (175, 178, 182), 600, "odatda uzoqroq", Y)]):
        a = ease(k * 3 - j * 0.4)
        if a <= 0: continue
        x0 = 90 + j * 470
        dr.rounded_rectangle([P(x0, top), P(x0 + 420, top + 140 * a)], 16 * S, fill=col)
        dr.rectangle([P(x0, top + 140), P(x0 + 420, top + 140 + 120 * a)], fill=(120, 110, 95))
        text(dr, (x0 + 210, top - 50), name, font("Black", 42), WHITE, "mm", a)
        text(dr, (x0 + 210, top + 330), "xizmat muddati:", font("Medium", 28), MUTED, "mm", a)
        text(dr, (x0 + 210, top + 375), life, font("Bold", 34), c2, "mm", a)
    for j, lbl in enumerate(["oğir yuk maşinalari", "issiq iqlim", "kam ta’mir"]):
        b = ease(k * 3 - 1.2 - j * 0.3)
        if b > 0:
            y = 1080 + j * 62
            dr.ellipse([P(100, y - 14), P(128, y + 14)], fill=mix(NAVY, GREEN, b))
            text(dr, (150, y), lbl, font("Bold", 34), WHITE, "lm", b)

def scene_law(dr, k):
    tag(dr, 1)
    text(dr, (60, 270), "Pullik yöllar", font("Black", 64), WHITE, "la", ease(k * 4))
    rows = [("§", "Qonun: yonida bepul muqobil yöl — majburiy", Y),
            ("1", "Urganç — Xiva: birinçi pullik yöl", WHITE),
            ("2", "Toşkent — Andijon: tender 2027-yil martgaça", WHITE),
            ("3", "Samarqand — Buxoro: bosh reja tayyorlanmoqda", Y)]
    for j, (ic, t, c) in enumerate(rows):
        a = ease(k * 3.2 - j * 0.6)
        if a <= 0: continue
        y = 450 + j * 190
        dr.rounded_rectangle([P(60, y), P(1020, y + 150)], 26 * S, fill=mix(NAVY, (24, 38, 58), a))
        dr.ellipse([P(90, y + 35), P(170, y + 115)], fill=mix(NAVY, Y if c == Y else (70, 90, 120), a))
        text(dr, (130, y + 77), ic, font("Black", 40), NAVY if c == Y else WHITE, "mm", a)
        text(dr, (200, y + 75), t, font("Bold", 33), c, "lm", a)

SCENES = [scene_title, scene_map, scene_concrete, scene_bars, scene_steps, scene_law, scene_rail, scene_outro]

def frame(tt):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    text(dr, (60, 62), "AVTOMOBIL YÖLLARI UZ", font("Bold", 26), Y)
    text(dr, (W - 60, 62), "@yol_muhandis", font("SemiBold", 26), MUTED, "ra")
    i = max(j for j in range(len(STARTS)) if STARTS[j] <= tt)
    end = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    k = (tt - STARTS[i]) / (end - STARTS[i])
    layer = im.copy(); SCENES[i](ImageDraw.Draw(layer), k)
    al = 1 - ease((k - 0.94) * 16) if i + 1 < len(STARTS) else 1
    im = Image.blend(im, layer, al)
    return im.resize((W, H), Image.LANCZOS)

if __name__ == "__main__":
    OUT = sys.argv[1]
    if len(sys.argv) > 2:
        frame(float(sys.argv[2])).save(OUT); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                          "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print("tayyor", OUT)
