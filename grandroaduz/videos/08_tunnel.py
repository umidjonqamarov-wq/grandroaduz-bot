"""Eng uzun avtomobil tunnellari TOP-3. Animatsion video 1080x1350, ovoz: Gemini TTS (Cruz)."""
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
STARTS = [0.0, 2.75, 17.24, 35.9, 55.51]
DUR = 58.62 + LEAD + 1.5
STARTS = [0.0] + [s + LEAD for s in STARTS[1:]]

# diktor matni (sahnalar ičida yozuvlar shu gaplar boşlanişiga moslanadi)
NAR = [
    ["Dunyodagi eng uzun avtomobil tunnellari. TOP-uch."],
    ["Uchinchi o'rin — Yamate, Yaponiya.", "O'n sakkiz kilometrdan ortiq.", "Bu tunnel Tokio shahri ostidan o'tadi va shahar tirbandligini kamaytiradi.", "U Tokio markaziy halqa yo'lining bir qismi bo'lib, ikki ming o'n beshinchi yilda to'liq ochilgan."],
    ["Ikkinchi o'rin — Tyanshan Shengli, Xitoy.", "Yigirma ikki kilometr.", "U ikki ming yigirma beshinchi yil dekabrida ochildi va dunyodagi eng uzun avtomagistral tunneli hisoblanadi.", "Tog' orqali bir necha soatlik yo'l endi yigirma daqiqa.", "Unda avtomobil tunnellari ichida eng chuqur vertikal shaxta ham bor."],
    ["Birinchi o'rin — Lerdal, Norvegiya.", "Yigirma to'rt yarim kilometr.", "U ikki ming yilda ochilgan va hamon dunyodagi eng uzun avtomobil tunneli.", "Tunnel Oslo va Bergen shaharlarini bog'laydigan E o'n olti yo'lida joylashgan.", "Haydovchi charchamasligi uchun tunnel ichida har olti kilometrda ko'k nur bilan yoritilgan katta g'or qilingan."],
    ["Siz qaysi tunneldan o'tishni xohlardingiz? Izohda yozing."],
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
GOLD, SILV, BRON = (245, 196, 40), (200, 205, 215), (205, 127, 50)
TUN = [("Yamate", "Yaponiya, Tokio", 18.2, BRON), ("Tyanşan Şengli", "Xitoy, Şinjon", 22.13, SILV), ("Lerdal", "Norvegiya", 24.5, GOLD)]

def tunnel_bar(dr, y, km, col, a, label=True):
    w = 900 * km / 25.0 * a
    dr.rounded_rectangle([P(90, y), P(90 + max(w, 30), y + 70)], 35 * S, fill=(14, 18, 26), outline=mix(NAVY, col, min(1, a * 2)), width=4 * S)
    # tunnel ičidagi yöl çizigi
    if w > 60:
        for xx in range(110, int(90 + w - 30), 40):
            dr.line([P(xx, y + 35), P(xx + 18, y + 35)], fill=mix(NAVY, Y, 0.7), width=4 * S)

def rank_scene(dr, k, n):
    name, cty, km, col = TUN[n]
    place = 3 - n
    a = at(0)
    dr.ellipse([P(60, 180), P(200, 320)], fill=mix(NAVY, col, a))
    text(dr, (130, 250), str(place), font("Black", 80), NAVY, "mm", a)
    text(dr, (230, 225), name, font("Black", 64), WHITE, "lm", a)
    text(dr, (230, 290), cty, font("SemiBold", 36), MUTED, "lm", a)
    b = at(1, 1.2)
    text(dr, (90, 450), {18.2: "18,2 km", 22.13: "22,1 km", 24.5: "24,5 km"}[km], font("Black", 110), col, "lm", min(1, b * 2))
    tunnel_bar(dr, 540, km, col, b)
    return a

def portal(dr, a, col):
    if a <= 0: return
    m = mix(NAVY, (40, 58, 84), a)
    dr.polygon([P(0, 1350), P(0, 1180), P(220, 1060), P(420, 1120), P(640, 1030), P(860, 1100), P(1080, 1060), P(1080, 1350)], fill=m)
    dr.chord([P(420, 1110), P(660, 1350)], 180, 360, fill=(10, 12, 18))
    dr.rectangle([P(420, 1230), P(660, 1350)], fill=(10, 12, 18))
    dr.arc([P(420, 1110), P(660, 1350)], 180, 360, fill=mix(NAVY, col, a), width=6 * S)
    for j in range(5):
        dr.ellipse([P(535 - 4, 1170 + j * 30), P(545 + 4, 1180 + j * 30)], fill=mix(NAVY, Y, a * 0.8))

def facts(dr, items, y=680):
    for j, s_ in items:
        b = at(j)
        if b <= 0: continue
        for line in s_:
            text(dr, (90, y), ("•  " if line == s_[0] else "    ") + line, font("SemiBold", 38), WHITE, "lm", b); y += 54
        y += 24

def s_title(dr, k):
    text(dr, (540, 280), "Eng uzun", font("Black", 90), WHITE, "mm", ease(k * 3))
    text(dr, (540, 390), "avtomobil tunnellari", font("Black", 72), WHITE, "mm", ease(k * 3 - 0.2))
    text(dr, (540, 520), "TOP-3", font("Black", 150), Y, "mm", ease(k * 3 - 0.4))
    for j, (name, cty, km, col) in enumerate(TUN):
        a = ease(k * 3 - 0.8 - j * 0.3)
        y = 720 + j * 150
        tunnel_bar(dr, y, km, col, a)
        text(dr, (90, y - 48), name, font("Bold", 32), col, "la", a)
        text(dr, (990, y - 48), {18.2: "18,2 km", 22.13: "22,1 km", 24.5: "24,5 km"}[km], font("Bold", 32), col, "ra", a)

def s3(dr, k):
    rank_scene(dr, k, 0)
    portal(dr, ease(k * 2), BRON)
    facts(dr, [(2, ["Tokio şahri ostidan ötadi,", "tirbandlikni kamaytiradi"]), (3, ["Tokio markaziy halqa yölining qismi,", "2015-yilda töliq oçilgan"])])

def s2(dr, k):
    rank_scene(dr, k, 1)
    portal(dr, ease(k * 2), SILV)
    facts(dr, [(2, ["2025-yil dekabrda oçildi — dunyodagi", "eng uzun avtomagistral tunneli"]), (3, ["Bir neça soatlik yöl → 20 daqiqa"]), (4, ["Avtomobil tunnellari içida eng", "çuqur vertikal şaxta"])])

def s1(dr, k):
    rank_scene(dr, k, 2)
    facts(dr, [(2, ["2000-yilda oçilgan — hamon eng", "uzun avtomobil tunneli"]), (3, ["Oslo — Bergen, E16 yöli"])], y=680)
    c = at(4)
    if c > 0:
        y0 = 1020
        dr.rounded_rectangle([P(90, y0), P(990, y0 + 90)], 45 * S, fill=(14, 18, 26), outline=mix(NAVY, GOLD, c), width=3 * S)
        for j in range(1, 4):
            x = 90 + 900 * j / 4
            r = 70 * c
            dr.ellipse([P(x - r, y0 + 45 - r * 0.75), P(x + r, y0 + 45 + r * 0.75)], fill=mix(NAVY, (40, 140, 255), c))
        text(dr, (540, y0 + 150), "har ~6 km da kök nurli «ğor» — haydovçi dam oladi", font("Bold", 32), (120, 190, 255), "mm", c)

def s_outro(dr, k):
    text(dr, (540, 420), "Siz qaysi tunneldan", font("Black", 72), WHITE, "mm", ease(k * 4))
    text(dr, (540, 510), "ötişni xohlardingiz?", font("Black", 72), Y, "mm", ease(k * 4 - 0.3))
    b = ease(k * 4 - 0.8)
    dr.rounded_rectangle([P(330, 640), P(750, 730)], 45 * S, fill=mix(NAVY, Y, b))
    text(dr, (540, 685), "Izohda yozing", font("Bold", 36), NAVY, "mm", b)
    text(dr, (540, 1250), "Manbalar: Xinhua, China Daily", font("SemiBold", 26), MUTED, "mm", b)

SCENES = [s_title, s3, s2, s1, s_outro]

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
