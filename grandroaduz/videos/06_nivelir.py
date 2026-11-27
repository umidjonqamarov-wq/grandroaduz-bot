"""Nivelir bilan işlaşda 5 ta xato. Animatsion video 1080x1350, ovoz: Gemini TTS (Cruz)."""
import math, subprocess, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
m = importlib.import_module("03_loyiha_6_bosqich")
from PIL import Image, ImageDraw
W, H, S, FPS = m.W, m.H, m.S, m.FPS
P, text, font, ease, mix, polyline = m.P, m.text, m.font, m.ease, m.mix, m.polyline
Y, WHITE, MUTED, NAVY, GREY, BLUE, GREEN, RED = m.Y, m.WHITE, m.MUTED, m.NAVY, m.GREY, m.BLUE, m.GREEN, m.RED
BG = m.BG
CARD = (24, 38, 58)
LEAD = 0.3                      # ovoz videodan shuncha keyin boşlanadi
STARTS = [0.0, 2.95, 16.43, 26.74, 38.75, 47.57, 59.34]
DUR = 62.22 + LEAD + 0.6
STARTS = [0.0] + [s + LEAD for s in STARTS[1:]]

# diktor matni (sahnalar ičida yozuvlar shu gaplar boşlanişiga moslanadi)
NAR = [
    ["Nivelir bilan ishlashda beshta keng tarqalgan xato."],
    ["Birinchi xato — asbobni tekshirmaslik.",
     "Agar ko'rish chizig'i gorizontal bo'lmasa, ya'ni i-burchak xatosi bo'lsa, har bir hisobda xato to'planib boradi.",
     "Ishni boshlashdan oldin asbobni ikki qoziq usulida tekshiring."],
    ["Ikkinchi xato — reyka tik turmaydi.",
     "Reyka oldinga yoki orqaga og'sa, hisob doim kattaroq chiqadi.",
     "Reykani doiraviy daraja bilan tik tuting yoki sekin tebratib, eng kichik hisobni yozing."],
    ["Uchinchi xato — orqa va old reykagacha masofa teng emas.",
     "Masofalar teng bo'lsa, i-burchak va yer egriligi xatolari o'zaro yo'qoladi.",
     "Masofani qadam bilan emas, dalnomer iplari bilan o'lchang."],
    ["To'rtinchi xato — yo'lni yopmaslik.",
     "Nivelir yo'li ma'lum reperda tugashi kerak.",
     "Shunda nevyazka chiqadi va uni ruxsat etilgan qiymat bilan solishtirasiz."],
    ["Beshinchi xato — daftarga shoshib yozish.",
     "Bitta raqam xatosi o'yma va ko'tarma hajmini o'zgartirib yuboradi.",
     "Har stansiyada reykaning qora va qizil tomonlari farqini tekshiring: farq besh millimetrdan oshmasin."],
    ["Siz qaysi xatoga ko'p duch kelgansiz? Izohda yozing."],
]

def marks(i):
    L = [len(s) for s in NAR[i]]; t = sum(L); out = [0.0]
    for x in L[:-1]: out.append(out[-1] + x / t)
    return out

CUR = {"i": 0, "tt": 0.0}

def at(j, dur=0.5):
    """j-gap boşlanganidan beri (0..1) çiqiş"""
    i = CUR["i"]; s0 = STARTS[i]; e0 = STARTS[i + 1] if i + 1 < len(STARTS) else DUR
    t0 = s0 + marks(i)[j] * (e0 - s0) - (0.15 if j else 0)
    return ease((CUR["tt"] - t0) / dur)

def head(dr, n, title):
    a = at(0)
    dr.rounded_rectangle([P(60, 180), P(250, 250)], 35 * S, fill=mix(NAVY, RED, a))
    text(dr, (155, 215), f"{n}-xato", font("Black", 34), WHITE, "mm", a)
    text(dr, (60, 300), title, font("Black", 56), WHITE, "la", a)

def note(dr, y, s, a, col=WHITE, sz=34):
    text(dr, (60, y), s, font("SemiBold", sz), col, "la", a)

def tip(dr, y, lines, a):
    if a <= 0: return
    h = 70 + 50 * (len(lines) - 1)
    dr.rounded_rectangle([P(60, y), P(1020, y + h)], 24 * S, fill=mix(NAVY, (22, 52, 40), a), outline=mix(NAVY, GREEN, a), width=3 * S)
    for k, s in enumerate(lines):
        text(dr, (95, y + 35 + 50 * k), ("✓  " if k == 0 else "    ") + s, font("Bold", 32), WHITE, "lm", a)

def level(dr, x, y, a, tilt=0.0):
    """nivelir: ştativ + korpus + truba"""
    c = mix(NAVY, (200, 205, 215), a)
    for dx in (-60, 0, 60):
        dr.line([P(x, y + 30), P(x + dx, y + 230)], fill=c, width=6 * S)
    dr.rounded_rectangle([P(x - 70, y - 10), P(x + 70, y + 35)], 10 * S, fill=mix(NAVY, Y, a))
    dx, dy = 90, 90 * math.tan(tilt)
    dr.line([P(x - dx, y - 30 + dy), P(x + dx, y - 30 - dy)], fill=c, width=26 * S)

def staff(dr, x, y0, h, a, ang=0.0, col=WHITE):
    """reyka: pastki nuqta (x,y0), balandlik h, oğiş burçagi"""
    x1, y1 = x + h * math.sin(ang), y0 - h * math.cos(ang)
    dr.line([P(x, y0), P(x1, y1)], fill=mix(NAVY, col, a), width=22 * S)
    for k in range(1, 10):
        f = k / 10; xx, yy = x + (x1 - x) * f, y0 + (y1 - y0) * f
        if k % 2: dr.line([P(xx - 11, yy), P(xx + 11, yy)], fill=mix(NAVY, RED, a), width=8 * S)
    return x1, y1

# ---------- sahnalar ----------
def s_title(dr, k):
    text(dr, (540, 300), "Nivelir bilan işlaşda", font("Black", 64), WHITE, "mm", ease(k * 3))
    text(dr, (540, 420), "5 ta xato", font("Black", 130), Y, "mm", ease(k * 3 - 0.3))
    a = ease(k * 3 - 0.6)
    level(dr, 400, 760, a)
    staff(dr, 800, 1050, 420, a)
    if a > 0:
        dr.line([P(490, 730), P(790, 730)], fill=mix(NAVY, Y, a), width=3 * S)
    text(dr, (540, 1150), "Geodeziyaçi daftaridan", font("SemiBold", 34), MUTED, "mm", a)

def s1(dr, k):
    head(dr, 1, "Asbobni tekşirmaslik")
    a = at(1)
    level(dr, 180, 720, a)
    if a > 0:
        dr.line([P(270, 690), P(1000, 690)], fill=mix(NAVY, GREEN, a), width=4 * S)
        polyline(dr, [(270, 690), (1000, 600)], a, mix(NAVY, RED, a), 5)
        for xx in (500, 750, 1000):
            yy = 690 - (xx - 270) * 90 / 730
            dr.line([P(xx, yy), P(xx, 690)], fill=mix(NAVY, RED, a), width=3 * S)
        text(dr, (1000, 560), "xato ösadi", font("Bold", 30), RED, "rm", a)
        text(dr, (330, 730), "gorizont", font("SemiBold", 26), GREEN, "la", a)
        text(dr, (330, 630), "i-burçak", font("Bold", 30), RED, "la", a)
    note(dr, 400, "Köriş çizigi gorizontal emas →", a, MUTED)
    note(dr, 450, "har bir hisobda xato töplanadi", a, MUTED)
    tip(dr, 1030, ["Işdan oldin: «ikki qoziq» usulida", "asbobni tekşiring"], at(2))

def s2(dr, k):
    head(dr, 2, "Reyka tik turmaydi")
    a = at(1)
    gy = 1000
    dr.line([P(80, gy), P(1000, gy)], fill=mix(NAVY, GREY, ease(k * 3)), width=4 * S)
    staff(dr, 330, gy, 480, ease(k * 3), 0.0, GREEN)
    text(dr, (330, gy + 40), "tik", font("Bold", 30), GREEN, "mm", ease(k * 3))
    if a > 0:
        staff(dr, 700, gy, 480, a, 0.28 * a, RED)
        text(dr, (700, gy + 40), "oğgan", font("Bold", 30), RED, "mm", a)
        dr.line([P(250, 700), P(980, 700)], fill=mix(NAVY, Y, a), width=3 * S)
        text(dr, (650, 660), "hisob kattaroq", font("Bold", 30), RED, "rm", a)
    note(dr, 400, "Reyka oğsa — hisob doim kattaroq çiqadi", a, MUTED)
    tip(dr, 1090, ["Doiraviy daraja bilan tik tuting yoki", "tebratib, eng kiçik hisobni yozing"], at(2))

def s3(dr, k):
    head(dr, 3, "Masofalar teng emas")
    a = ease(k * 3)
    gy = 930
    dr.line([P(60, gy), P(1020, gy)], fill=mix(NAVY, GREY, a), width=4 * S)
    eq = at(1)
    lx = 540 - 0 * eq
    ix = 380 + (540 - 380) * eq           # asbob örtaga suriladi
    level(dr, ix, gy - 230, a)
    staff(dr, 110, gy, 360, a)
    staff(dr, 970, gy, 360, a)
    col = mix(RED, GREEN, eq)
    for x0, x1, lab in ((110, ix, "orqa"), (ix, 970, "old")):
        dr.line([P(x0 + 20, gy + 50), P(x1 - 20, gy + 50)], fill=mix(NAVY, col, a), width=4 * S)
        text(dr, ((x0 + x1) / 2, gy + 85), f"{lab}: {abs(x1 - x0) / 10:.0f} m", font("Bold", 30), col, "mm", a)
    note(dr, 400, "Teng bölsa — i-burçak va Yer egriligi", eq, MUTED)
    note(dr, 450, "xatolari özaro yöqoladi", eq, MUTED)
    tip(dr, 1080, ["Masofani qadam bilan emas,", "dalnomer iplari bilan ölçang"], at(2))

def s4(dr, k):
    head(dr, 4, "Yölni yopmaslik")
    a = ease(k * 3)
    pts = [(140, 950), (330, 820), (520, 900), (710, 760), (900, 840)]
    polyline(dr, pts, a, mix(NAVY, Y, a), 5)
    for j, (x, y) in enumerate(pts[1:-1]):
        dr.ellipse([P(x - 12, y - 12), P(x + 12, y + 12)], fill=mix(NAVY, WHITE, ease(k * 3 - 0.3 - j * 0.2)))
    for (x, y), lab in ((pts[0], "Rp 1"), (pts[-1], "Rp 2")):
        b = at(1) if lab == "Rp 2" else a
        dr.polygon([P(x, y - 30), P(x - 26, y + 16), P(x + 26, y + 16)], fill=mix(NAVY, GREEN, b))
        text(dr, (x, y + 55), lab, font("Bold", 30), GREEN, "mm", b)
    note(dr, 400, "Yöl ma’lum reperda tugaşi kerak", at(1), MUTED)
    c = at(2)
    if c > 0:
        dr.rounded_rectangle([P(60, 1060), P(1020, 1200)], 24 * S, fill=mix(NAVY, CARD, c))
        text(dr, (540, 1105), "nevyazka  f  ≤  f ruxsat", font("Black", 44), Y, "mm", c)
        text(dr, (540, 1165), "texnik nivelirlaşda: f ruxsat = ±50 mm·√L (L — km)", font("SemiBold", 28), MUTED, "mm", c)

def s5(dr, k):
    head(dr, 5, "Daftarga şoşib yoziş")
    a = ease(k * 3)
    rows = [("St 1", "1425", "6112", "4687"), ("St 2", "0987", "5674", "4687"), ("St 3", "1530", "6271", "4741")]
    dr.rounded_rectangle([P(60, 400), P(1020, 760)], 20 * S, fill=mix(NAVY, (236, 232, 220), a))
    for j, h in enumerate(("Stansiya", "Qora", "Qizil", "Farq")):
        text(dr, (100 + j * 235, 440), h, font("Bold", 30), mix((236, 232, 220), (90, 90, 90), a), "la", a)
    bad = at(1)
    for r, row in enumerate(rows):
        y = 520 + r * 75
        for j, v in enumerate(row):
            colr = mix((40, 40, 40), RED, bad) if (r == 2 and j >= 2) else (40, 40, 40)
            text(dr, (100 + j * 235, y), v, font("Bold", 38), colr, "la", a)
    if bad > 0:
        text(dr, (540, 830), "Bitta raqam xatosi → öyma va kötarma hajmi özgaradi", font("Bold", 30), RED, "mm", bad)
    tip(dr, 1000, ["Har stansiyada qora–qizil farqini", "tekşiring: ±5 mm dan oşmasin"], at(2))

def s_outro(dr, k):
    text(dr, (540, 420), "Siz qaysi xatoga", font("Black", 72), WHITE, "mm", ease(k * 4))
    text(dr, (540, 510), "köp duç kelgansiz?", font("Black", 72), Y, "mm", ease(k * 4 - 0.3))
    b = ease(k * 4 - 0.8)
    dr.rounded_rectangle([P(330, 640), P(750, 730)], 45 * S, fill=mix(NAVY, Y, b))
    text(dr, (540, 685), "Izohda yozing", font("Bold", 36), NAVY, "mm", b)
    text(dr, (540, 1250), "Obuna böling: @yol_muhandis", font("SemiBold", 30), MUTED, "mm", b)

SCENES = [s_title, s1, s2, s3, s4, s5, s_outro]

def frame(tt):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    text(dr, (60, 62), "AVTOMOBIL YÖLLARI UZ", font("Bold", 26), Y)
    text(dr, (W - 60, 62), "@yol_muhandis", font("SemiBold", 26), MUTED, "ra")
    i = max(j for j in range(len(SCENES)) if STARTS[j] <= tt)
    end = STARTS[i + 1] if i + 1 < len(SCENES) else DUR
    CUR["i"], CUR["tt"] = i, tt
    k = min(1.0, (tt - STARTS[i]) / min(5.0, end - STARTS[i]))
    layer = im.copy(); SCENES[i](ImageDraw.Draw(layer), k)
    al = 1.0 if i + 1 == len(SCENES) else 1 - ease((tt - (end - 0.35)) / 0.35)
    im = Image.blend(im, layer, max(0.0, min(1.0, al)))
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
    p.stdin.close(); p.wait(); print("tayyor", OUT, DUR)
