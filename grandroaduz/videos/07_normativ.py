"""ShNQ, QMQ, GOST, SP — farqi. Animatsion video 1080x1350, ovoz: Gemini TTS (Cruz)."""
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
STARTS = [0.0, 7.28, 20.11, 31.04, 43.37, 51.74, 56.95]
DUR = 60.0 + LEAD + 1.2
STARTS = [0.0] + [s + LEAD for s in STARTS[1:]]

# diktor matni (sahnalar ičida yozuvlar shu gaplar boşlanişiga moslanadi)
NAR = [
    ["ShNQ, QMQ, GOST, SP. Muhandis har kuni shu qisqartmalarni ko'radi. Farqi nima?"],
    ["ShNQ — shaharsozlik normalari va qoidalari.", "Bu O'zbekistonda loyihalash va qurilishning asosiy talablari.", "Masalan, avtomobil yo'llari bo'yicha — ShNQ ikki, nol besh, nol ikki."],
    ["QMQ — qurilish me'yorlari va qoidalari.", "Bu oldingi O'zbekiston normalari, ularning ko'pi endi ShNQ bilan almashtirilgan.", "Eski loyihalarda QMQ ni ko'p uchratasiz."],
    ["GOST — davlatlararo standart.", "U materiallar, mahsulotlar va sinov usullariga talab qo'yadi: bitum, chaqiq tosh, asfaltbeton.", "O'zbekistonning o'z standarti esa — O'z DSt."],
    ["SP — Rossiyaning qoidalar to'plami, ya'ni yangilangan SNiP.", "U O'zbekistonda asosiy hujjat emas, lekin taqqoslash uchun foydali."],
    ["Oddiy qoida: loyihalashda — ShNQ, material va sinovlarda — GOST."],
    ["Sizga qaysi hujjat ko'proq kerak bo'ladi? Izohda yozing."],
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
def doc_icon(dr, x, y, col, a):
    for j in range(3):
        o = (2 - j) * 22
        dr.rounded_rectangle([P(x + o, y - o), P(x + o + 230, y - o + 300)], 16 * S, fill=mix(NAVY, (30, 46, 70) if j < 2 else (236, 232, 220), a), outline=mix(NAVY, col, a * 0.6), width=2 * S)
    for k in range(6):
        w = 170 if k % 3 else 120
        dr.line([P(x + 30, y + 50 + k * 38), P(x + 30 + w, y + 50 + k * 38)], fill=mix((236, 232, 220), (120, 120, 120), a), width=6 * S)

def card(dr, code, col, name, lines, ex=None):
    a = at(0)
    f = font("Black", 64)
    w = dr.textlength(code, font=f) / S
    dr.rounded_rectangle([P(60, 190), P(60 + w + 60, 300)], 30 * S, fill=mix(NAVY, col, a))
    text(dr, (90, 245), code, f, NAVY, "lm", a)
    text(dr, (60, 350), name[0], font("Black", 54), WHITE, "la", a)
    if len(name) > 1: text(dr, (60, 415), name[1], font("Black", 54), WHITE, "la", a)
    y = 530
    for j, (txt_, ln) in enumerate(lines):
        b = at(j)
        for s_ in txt_:
            text(dr, (60, y), s_, font("SemiBold", 40), MUTED if j == 0 else WHITE, "la", b); y += 56
        y += 30
    doc_icon(dr, 740, 935, col, a * 0.9)
    if ex:
        j, rows = ex; b = at(j)
        if b > 0:
            y += 20
            h = 40 + 56 * len(rows)
            dr.rounded_rectangle([P(60, y), P(1020, y + h)], 24 * S, fill=mix(NAVY, CARD, b), outline=mix(NAVY, col, b), width=3 * S)
            yy = y + 20
            for r in rows:
                text(dr, (95, yy + 28), r, font("Bold", 36), WHITE if col == GREY else col, "lm", b); yy += 56

def s_title(dr, k):
    for j, (c, col) in enumerate((("ShNQ", Y), ("QMQ", GREY), ("GOST", BLUE), ("SP", RED))):
        a = ease(k * 4 - j * 0.35)
        x, y = 90 + (j % 2) * 470, 330 + (j // 2) * 230
        dr.rounded_rectangle([P(x, y), P(x + 430, y + 190)], 30 * S, fill=mix(NAVY, CARD, a), outline=mix(NAVY, col, a), width=4 * S)
        text(dr, (x + 215, y + 95), c, font("Black", 84), col, "mm", a)
    b = ease(k * 3 - 1.6)
    text(dr, (540, 900), "Farqi nima?", font("Black", 90), WHITE, "mm", b)
    text(dr, (540, 1010), "Muhandis har kuni köradigan qisqartmalar", font("SemiBold", 34), MUTED, "mm", b)

def s_shnq(dr, k):
    card(dr, "ShNQ", Y, ["Şaharsozlik normalari", "va qoidalari"],
         [(["Özbekistonda loyihalaş va quriliş"], 0), (["Asosiy talablar — hozir amalda"], 1)],
         (2, ["ShNQ 2.05.02-23 — Avtomobil yöllari"]))

def s_qmq(dr, k):
    card(dr, "QMQ", GREY, ["Quriliş me’yorlari", "va qoidalari"],
         [(["Oldingi Özbekiston normalari"], 0), (["Köpi ShNQ bilan almaştirilgan"], 1)],
         (2, ["Eski loyihalarda köp uçraydi", "→ amaldagi tahririni tekşiring"]))

def s_gost(dr, k):
    card(dr, "GOST", BLUE, ["Davlatlararo standart"],
         [(["Materiallar, mahsulotlar,", "sinov usullari"], 0), (["Bitum · çaqiq tosh · asfaltbeton"], 1)],
         (2, ["Özbekiston standarti — O‘z DSt"]))

def s_sp(dr, k):
    card(dr, "SP", RED, ["Rossiya qoidalar töplami", "(yangilangan SNiP)"],
         [(["Rossiya hujjati"], 0), (["Özbekistonda asosiy hujjat emas,", "lekin taqqoslaş uçun foydali"], 1)])

def s_rule(dr, k):
    text(dr, (540, 260), "Oddiy qoida", font("Black", 72), WHITE, "mm", ease(k * 4))
    for j, (l, r, col) in enumerate((("Loyihalaşda", "ShNQ", Y), ("Material va sinovlarda", "GOST", BLUE))):
        a = ease(k * 4 - 0.5 - j * 0.6)
        y = 420 + j * 300
        dr.rounded_rectangle([P(60, y), P(1020, y + 240)], 30 * S, fill=mix(NAVY, CARD, a), outline=mix(NAVY, col, a), width=4 * S)
        text(dr, (110, y + 120), l, font("Bold", 44), WHITE, "lm", a)
        text(dr, (980, y + 120), r, font("Black", 90), col, "rm", a)

def s_outro(dr, k):
    text(dr, (540, 420), "Sizga qaysi hujjat", font("Black", 72), WHITE, "mm", ease(k * 4))
    text(dr, (540, 510), "köproq kerak?", font("Black", 72), Y, "mm", ease(k * 4 - 0.3))
    b = ease(k * 4 - 0.8)
    dr.rounded_rectangle([P(330, 640), P(750, 730)], 45 * S, fill=mix(NAVY, Y, b))
    text(dr, (540, 685), "Izohda yozing", font("Bold", 36), NAVY, "mm", b)
    text(dr, (540, 1250), "Normativlar kutubxonasi: avtomobil-yollari.github.io", font("SemiBold", 28), MUTED, "mm", b)

SCENES = [s_title, s_shnq, s_qmq, s_gost, s_sp, s_rule, s_outro]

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
