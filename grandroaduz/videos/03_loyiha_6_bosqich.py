"""Avtomobil yöli qanday loyihalanadi — 6 bosqiç. Animatsion video (1080x1350, 30 fps).
Hammasi kod bilan çiziladi (litsenziya muammosi yöq)."""
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, S = 1080, 1350, 2           # S — supersampling
FPS = 30
# sahnalar diktor ovoziga moslangan (soniya)
STARTS = [0.0, 6.24, 18.99, 28.89, 37.79, 48.68, 59.14, 66.23]   # intro, 1..6, outro
DUR = 69.8
INTRO = STARTS[1]
OUT = sys.argv[1] if len(sys.argv) > 1 else "out.mp4"

F = "/usr/share/fonts/opentype/inter/"
def font(w, sz): return ImageFont.truetype(F + f"Inter-{w}.otf", int(sz * S))

Y = (245, 184, 0); WHITE = (240, 244, 250); MUTED = (150, 165, 185); NAVY = (11, 20, 34)
GREY = (90, 105, 125); GREEN = (70, 200, 120); RED = (230, 90, 80); BLUE = (80, 160, 240)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def mix(c1, c2, t): return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
def P(x, y): return (x * S, y * S)

# --- fon (bir marta) ---
BG = Image.new("RGB", (W * S, H * S), NAVY)
d = ImageDraw.Draw(BG)
for yy in range(H * S):
    d.line([(0, yy), (W * S, yy)], fill=mix((10, 18, 32), (16, 34, 56), yy / (H * S)))
for gx in range(0, W, 54):
    d.line([P(gx, 0), P(gx, H)], fill=(22, 36, 56), width=S)
for gy in range(0, H, 54):
    d.line([P(0, gy), P(W, gy)], fill=(22, 36, 56), width=S)

STAGES = [
    ("Izlanişlar", "Geodezik syomka, geologiya, gidrologiya"),
    ("Trassa tanlaş", "Bir neçta variant — eng arzon va xavfsizi"),
    ("Plan", "Töğri qismlar, egri çiziqlar, radiuslar"),
    ("Böylama profil", "Balandlik, qiyalik, öyma va kötarmalar"),
    ("Köndalang kesim", "Harakat qismi, yöl yoqasi, qatlamlar"),
    ("Smeta va ekspertiza", "Hajmlar, narx, davlat ekspertizasi"),
]

def text(dr, xy, s, f, fill, anchor="la", alpha=1.0):
    if alpha <= 0: return
    fill = mix(NAVY, fill, alpha) if alpha < 1 else fill
    dr.text(P(*xy), s, font=f, fill=fill, anchor=anchor)

def polyline(dr, pts, t, fill, w):
    """pts ni t (0..1) qismigacha çizadi"""
    if t <= 0 or len(pts) < 2: return
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(segs); left = total * clamp(t); out = [pts[0]]
    for i, sl in enumerate(segs):
        if left >= sl: out.append(pts[i + 1]); left -= sl
        else:
            a, b = pts[i], pts[i + 1]; k = left / sl if sl else 0
            out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); break
    dr.line([P(*p) for p in out], fill=fill, width=int(w * S), joint="curve")

def header(dr, t):
    text(dr, (60, 62), "AVTOMOBIL YÖLLARI UZ", font("Bold", 26), Y)
    text(dr, (W - 60, 62), "@yol_muhandis", font("SemiBold", 26), MUTED, "ra")

def dots(dr, cur, k):
    for i in range(6):
        x = W / 2 - 5 * 38 / 2 + i * 38; y = 125
        on = i < cur or (i == cur and k > 0)
        r = 9 if i == cur else 7
        dr.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=Y if on else (40, 56, 80))

# ---------- diagrammalar (maydon: x 90..990, y 640..1150) ----------
def d1(dr, t):  # relyef + gorizontallar + nivelir
    for j in range(5):
        pts = [(90 + i * 15, 1020 - j * 60 + 40 * math.sin(i / 9 + j) - 10 * j) for i in range(61)]
        polyline(dr, pts, ease((t - j * 0.12) * 1.6), mix((40, 70, 100), BLUE, j / 4), 3)
    a = ease((t - 0.45) * 2.5)
    if a > 0:
        cx, cy = 720, 760
        dr.line([P(cx, cy), P(cx - 50, cy + 170)], fill=mix(NAVY, WHITE, a), width=5 * S)
        dr.line([P(cx, cy), P(cx + 50, cy + 170)], fill=mix(NAVY, WHITE, a), width=5 * S)
        dr.line([P(cx, cy), P(cx, cy + 170)], fill=mix(NAVY, WHITE, a), width=5 * S)
        dr.rounded_rectangle([P(cx - 45, cy - 40), P(cx + 45, cy)], 8 * S, fill=mix(NAVY, Y, a))
        dr.line([P(cx + 45, cy - 20), P(cx + 260 * a, cy - 20)], fill=mix(NAVY, Y, a * 0.6), width=2 * S)
    for k, (lbl, col) in enumerate([("Geodeziya", BLUE), ("Geologiya", (200, 140, 80)), ("Gidrologiya", (90, 200, 220))]):
        b = ease((t - 0.55 - k * 0.1) * 3)
        if b > 0:
            x = 110 + k * 260
            dr.rounded_rectangle([P(x, 1100), P(x + 230, 1150)], 24 * S, outline=mix(NAVY, col, b), width=2 * S)
            text(dr, (x + 115, 1125), lbl, font("SemiBold", 26), col, "mm", b)

def d2(dr, t):  # 3 variant
    A, B = (140, 1050), (940, 720)
    dr.ellipse([P(A[0] - 14, A[1] - 14), P(A[0] + 14, A[1] + 14)], fill=WHITE)
    dr.ellipse([P(B[0] - 14, B[1] - 14), P(B[0] + 14, B[1] + 14)], fill=WHITE)
    text(dr, (A[0], A[1] + 40), "A", font("Bold", 32), WHITE, "mm")
    text(dr, (B[0], B[1] - 40), "B", font("Bold", 32), WHITE, "mm")
    variants = [(-260, "1-variant", "+18 km"), (180, "2-variant", "köprik ×3"), (-40, "3-variant ✓", "optimal")]
    for k, (bend, name, note) in enumerate(variants):
        pts = []
        for i in range(41):
            s = i / 40
            x = A[0] + (B[0] - A[0]) * s; y = A[1] + (B[1] - A[1]) * s + bend * math.sin(math.pi * s)
            pts.append((x, y))
        best = k == 2; fade = ease((t - 0.75) * 4)
        col = Y if best else mix(GREY, (45, 60, 80), fade)
        polyline(dr, pts, ease((t - k * 0.18) * 2.2), col, 9 if best else 5)
        mid = pts[20]; a = ease((t - 0.3 - k * 0.18) * 3)
        text(dr, (mid[0], mid[1] - 40), f"{name} · {note}", font("Bold", 30), Y if best else MUTED, "mm", a * (1 if best else 1 - 0.6 * fade))

def d3(dr, t):  # töğri - egri - töğri
    pts = [(110, 1060), (430, 1060)]
    cx, cy, R = 430, 760, 300
    for i in range(1, 31):
        ang = math.pi / 2 - (math.pi / 2) * 0.62 * i / 30
        pts.append((cx + R * math.cos(ang), cy + R * math.sin(ang)))
    last = pts[-1]; ang = math.pi / 2 - (math.pi / 2) * 0.62
    dx, dy = math.sin(ang), -math.cos(ang)
    pts.append((last[0] + dx * 360, last[1] + dy * 360))
    polyline(dr, pts, ease(t * 1.4), (60, 75, 95), 46)
    polyline(dr, pts, ease(t * 1.4), Y, 4)
    a = ease((t - 0.55) * 3)
    if a > 0:
        mid = pts[16]
        dr.line([P(cx, cy), P(*mid)], fill=mix(NAVY, WHITE, a), width=3 * S)
        dr.ellipse([P(cx - 8, cy - 8), P(cx + 8, cy + 8)], fill=mix(NAVY, WHITE, a))
        text(dr, ((cx + mid[0]) / 2 - 30, (cy + mid[1]) / 2), "R = 600 m", font("Bold", 34), WHITE, "rm", a)
        text(dr, (270, 1110), "töğri qism", font("Medium", 26), MUTED, "mm", a)
        text(dr, (pts[-1][0] - 170, pts[-1][1] + 30), "töğri qism", font("Medium", 26), MUTED, "mm", a)
        text(dr, (pts[22][0] + 120, pts[22][1] + 20), "egri qism", font("Medium", 26), Y, "mm", a)

def d4(dr, t):  # böylama profil
    xs = list(range(100, 981, 20))
    ground = [(x, 930 + 90 * math.sin(x / 95) + 40 * math.sin(x / 37)) for x in xs]
    design = [(x, 1000 - (x - 100) * 0.20) for x in xs]
    a = ease((t - 0.45) * 2.5)
    if a > 0:
        for (x, g), (_, dd) in zip(ground, design):
            col = mix(NAVY, RED if g < dd else GREEN, a * 0.45)  # g<dd: grunt yuqorida → kesma
            dr.line([P(x, min(g, dd)), P(x, max(g, dd))], fill=col, width=18 * S)
    polyline(dr, ground, ease(t * 1.8), (150, 120, 90), 5)
    polyline(dr, design, ease((t - 0.25) * 2), Y, 6)
    b = ease((t - 0.65) * 3)
    text(dr, (980, 760), "loyiha çiziği  i = 20‰", font("Bold", 28), Y, "ra", b)
    text(dr, (100, 1150), "■ öyma", font("SemiBold", 26), RED, "la", b)
    text(dr, (300, 1150), "■ kötarma", font("SemiBold", 26), GREEN, "la", b)
    text(dr, (980, 1150), "— yer sathi", font("SemiBold", 26), (150, 120, 90), "ra", b)

def d5(dr, t):  # köndalang kesim
    layers = [("Asfaltbeton", (40, 44, 52), 26), ("Çaqiq tosh asos", (120, 120, 125), 40),
              ("Qum-şağal qatlam", (190, 160, 110), 44), ("Yer tösami", (120, 90, 60), 70)]
    top = 820; half = 210; cx = 380; y = top
    for k, (name, col, h) in enumerate(layers):
        a = ease((t - k * 0.15) * 2.5)
        if a <= 0: y += h; continue
        w1 = half + (y - top) * 0.9; w2 = half + (y + h - top) * 0.9
        dr.polygon([P(cx - w1, y), P(cx + w1, y), P(cx + w2, y + h * a), P(cx - w2, y + h * a)], fill=col)
        ly = 800 + k * 75
        dr.line([P(cx + (w1 + w2) / 2 - 20, y + h / 2), P(700, ly)], fill=mix(NAVY, MUTED, a), width=2 * S)
        dr.rounded_rectangle([P(700, ly - 10), P(720, ly + 10)], 4 * S, fill=mix(NAVY, col, a))
        text(dr, (735, ly), name, font("SemiBold", 28), WHITE, "lm", a)
        y += h
    b = ease((t - 0.6) * 3)
    if b > 0:
        text(dr, (cx, top - 45), "2 × 3,75 m", font("Bold", 32), Y, "mm", b)

def d6(dr, t):  # smeta
    a = ease(t * 2)
    x0, y0 = 150, 700
    dr.rounded_rectangle([P(x0, y0 + 40 * (1 - a)), P(x0 + 360, y0 + 440)], 18 * S, fill=mix(NAVY, (235, 238, 245), a))
    for k in range(7):
        b = ease((t - 0.15 - k * 0.06) * 4)
        if b > 0:
            w = [260, 200, 240, 180, 250, 150, 220][k]
            dr.rounded_rectangle([P(x0 + 40, y0 + 60 + k * 50), P(x0 + 40 + w * b, y0 + 74 + k * 50)], 6 * S, fill=(170, 180, 195))
    rows = [("Hajmlar", "m³, m², t"), ("Narx", "smeta hisobi"), ("Ekspertiza", "davlat xulosasi")]
    for k, (h1, h2) in enumerate(rows):
        b = ease((t - 0.35 - k * 0.15) * 3)
        if b > 0:
            yy = 740 + k * 130
            dr.ellipse([P(600, yy), P(660, yy + 60)], fill=mix(NAVY, GREEN, b))
            dr.line([P(615, yy + 32), P(628, yy + 45), P(648, yy + 18)], fill=NAVY, width=6 * S)
            text(dr, (690, yy + 8), h1, font("Bold", 34), WHITE, "la", b)
            text(dr, (690, yy + 50), h2, font("Medium", 24), MUTED, "la", b)
    c = ease((t - 0.8) * 4)
    if c > 0:
        cx, cy = x0 + 300, y0 + 380
        r = 70 * back((t - 0.8) * 4)
        dr.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=RED, width=6 * S)
        text(dr, (cx, cy), "TASDIQ", font("Black", 26), RED, "mm", c)

DIAG = [d1, d2, d3, d4, d5, d6]
FACTS = ["Relyef · grunt namunasi · suv oqimi",
         "Uzunlik · köpriklar · yer işlari hajmi",
         "Radius katta — tezlik yuqori, xavf kam",
         "Öyma hajmi ≈ kötarma hajmi",
         "Asfaltbeton → çaqiq tosh → qum-şağal",
         "Ekspertizasiz quriliş boşlanmaydi"]

def frame(tt):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    header(dr, tt)
    if tt < INTRO:
        k = tt / INTRO
        dots(dr, -1, 0)
        # yöl perspektivasi
        a = ease(k * 1.8)
        dr.polygon([P(540 - 60 * a, 700), P(540 + 60 * a, 700), P(540 + 460 * a, 1350), P(540 - 460 * a, 1350)], fill=(30, 36, 46))
        for j in range(8):
            ph = (j / 8 + k * 0.8) % 1
            yy = 700 + 650 * ph ** 1.6; h = 10 + 60 * ph ** 1.6; w = 3 + 10 * ph
            if ph < a: dr.rectangle([P(540 - w, yy), P(540 + w, yy + h)], fill=Y)
        text(dr, (540, 330), "Avtomobil yöli", font("Black", 84), WHITE, "mm", ease(k * 3))
        text(dr, (540, 430), "qanday loyihalanadi?", font("Black", 74), Y, "mm", ease(k * 3 - 0.3))
        text(dr, (540, 560), "6 ta bosqiç", font("SemiBold", 38), MUTED, "mm", ease(k * 3 - 0.8))
    elif tt < STARTS[7]:
        i = max(j for j in range(1, 7) if STARTS[j] <= tt) - 1
        STAGE = STARTS[i + 2] - STARTS[i + 1]
        k = (tt - STARTS[i + 1]) / STAGE
        dots(dr, i, k)
        out = ease((k - 0.93) * 14)  # oxirida söniş
        al = 1 - out
        s = back(k * 5)
        r = 62 * s
        cx, cy = 140, 300
        if r > 0:
            dr.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=mix(NAVY, Y, al))
            text(dr, (cx, cy + 2), str(i + 1), font("Black", 64), NAVY, "mm", al)
        off = 40 * (1 - ease(k * 5))
        text(dr, (235 + off, 262), STAGES[i][0], font("Black", 64), WHITE, "la", ease(k * 5) * al)
        text(dr, (90, 420), STAGES[i][1], font("SemiBold", 36), MUTED, "la", ease(k * 5 - 0.5) * al)
        dr.line([P(90, 500), P(90 + 900 * ease(k * 3), 500)], fill=mix(NAVY, (40, 60, 90), al), width=2 * S)
        layer = Image.new("RGB", im.size, NAVY); ld = ImageDraw.Draw(layer)
        layer.paste(im)
        el = tt - STARTS[i + 1]
        DIAG[i](ld, min(1.0, el / 5.0))
        fa = ease((el - 5.5) / 0.8) * al
        if fa > 0:
            ld.rounded_rectangle([P(90, 1205), P(990, 1290)], 22 * S, fill=mix(NAVY, (28, 44, 66), fa))
            text(ld, (540, 1248), FACTS[i], font("Bold", 32), Y, "mm", fa)
        im = Image.blend(im, layer, al) if al < 1 else layer
        dr = ImageDraw.Draw(im)
    else:
        k = (tt - STARTS[7]) / (DUR - STARTS[7])
        dots(dr, 6, 1)
        text(dr, (540, 420), "Har bir bosqiçni", font("Black", 66), WHITE, "mm", ease(k * 4))
        text(dr, (540, 505), "alohida oçamiz", font("Black", 66), Y, "mm", ease(k * 4 - 0.3))
        b = ease(k * 4 - 0.8)
        dr.rounded_rectangle([P(240, 650), P(840, 740)], 45 * S, fill=mix(NAVY, Y, b))
        text(dr, (540, 695), "Obuna böling: @yol_muhandis", font("Bold", 34), NAVY, "mm", b)
        text(dr, (540, 830), "Normativlar: avtomobil-yollari.github.io", font("SemiBold", 32), MUTED, "mm", ease(k * 4 - 1.2))
    return im.resize((W, H), Image.LANCZOS)

if __name__ == "__main__":
    only = None
    if len(sys.argv) > 2:  # kadr tekşiruvi: python x.py out.png 12.5
        frame(float(sys.argv[2])).save(OUT); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for f in range(n):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("tayyor", OUT, DUR, "s")
