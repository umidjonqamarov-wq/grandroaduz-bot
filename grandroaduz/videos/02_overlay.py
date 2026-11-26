"""Overlay kadrlarini (RGBA PNG) yaratadi: brend, katta raqamlar, so'zma-so'z subtitr."""
from PIL import Image, ImageDraw, ImageFont
import os, math

W, H, FPS = 1080, 1920, 30
DUR = 42.0
F = "/usr/share/fonts/truetype/google-fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
YEL, WHITE, NAVY = (255, 196, 0), (255, 255, 255), (10, 22, 42)

SEG = [
 (0.00, 3.27, "Asfalt yotqizilgan soniyadan ortga sanoq boshlanadi."),
 (3.74, 7.36, "U 140–160 daraja issiqlikda yotqiziladi."),
 (7.89, 10.61, "Katoklar uni sovib ulgurmasidan zichlashi kerak."),
 (11.19, 13.60, "Taxminan 80 darajada bitum qotadi."),
 (14.04, 17.01, "Shundan keyin hech qanday katok uni zichlay olmaydi."),
 (17.56, 20.94, "Yupqa qatlamda bu vaqt ba'zan 10 daqiqadan ham kam."),
 (21.57, 22.85, "Xatoning narxi katta:"),
 (23.35, 25.36, "havo bo'shlig'i 1% oshsa,"),
 (25.62, 28.16, "yo'l umri taxminan 10% qisqaradi."),
 (28.62, 29.23, "Eng qizig'i —"),
 (29.57, 31.16, "eski asfalt chiqindi emas."),
 (31.49, 36.92, "AQShda qirib olingan asfaltning 94% yangi yo'lga qaytadi."),
 (37.56, 40.52, "Sizning obyektingizda zichlik qanday tekshiriladi?"),
 (40.94, 41.80, "Izohda yozing."),
]
KEY = {"ortga", "sanoq", "140–160", "daraja", "zichlashi", "80", "qotadi.", "hech", "10", "daqiqadan",
       "narxi", "1%", "10%", "qisqaradi.", "chiqindi", "94%", "zichlik"}

BIG = [
 (3.74, 7.6, "140–160°C", "Yotqizish harorati"),
 (11.19, 17.2, "≈ 80°C", "Bitum qotadi — zichlash to'xtaydi"),
 (17.56, 21.3, "< 10 daq.", "Yupqa qatlamda zichlash oynasi"),
 (23.35, 28.5, "+1% » −10%", "Havo bo'shlig'i  »  yo'l xizmat muddati"),
 (29.57, 36.9, "94%", "Eski asfalt yangi yo'lga qaytadi · AQSh"),
]

# so'z vaqtlari: segment ichida harf soniga qarab
WORDS = []
for s, e, t in SEG:
    ws = t.split()
    tot = sum(len(w) + 2 for w in ws)
    c = s
    for w in ws:
        d = (e - s) * (len(w) + 2) / tot
        WORDS.append((c, c + d, w, s, e))
        c += d

fb = font("Poppins-Bold.ttf", 66)
fbig = font("Poppins-Bold.ttf", 200)
fmid = font("Poppins-Bold.ttf", 120)
flab = font("Poppins-Medium.ttf", 46)
fsm = font("Poppins-Medium.ttf", 30)
ftag = font("Poppins-Bold.ttf", 34)


def ease_pop(x):  # 0..1 -> masshtab
    if x >= 1: return 1.0
    return 0.6 + 0.55 * math.sin(x * math.pi * 0.75) if x < 0.66 else 1.0 + 0.1 * (1 - (x - 0.66) / 0.34)


def text_center(d, y, txt, f, fill, stroke=6):
    w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def subtitle(d, t):
    seg = next(((s, e, txt) for s, e, txt in SEG if s - 0.05 <= t <= e + 0.35), None)
    if not seg: return
    ws = [w for w in WORDS if w[3] == seg[0]]
    lines, cur = [], []
    for w in ws:
        test = " ".join(x[2] for x in cur + [w])
        if d.textlength(test, font=fb) > W - 160 and cur:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    lines.append(cur)
    y0 = 1330 - (len(lines) - 1) * 46
    for i, ln in enumerate(lines):
        tw = sum(d.textlength(x[2] + " ", font=fb) for x in ln) - d.textlength(" ", font=fb)
        x = (W - tw) / 2
        for ws_, we, w, _, _ in ln:
            active = ws_ <= t < we + 0.05
            col = YEL if (active or (w in KEY and t >= ws_)) else WHITE
            d.text((x, y0 + i * 92), w, font=fb, fill=col, stroke_width=7, stroke_fill=(0, 0, 0))
            x += d.textlength(w + " ", font=fb)


GRAD = Image.new("RGBA", (W, H), (0, 0, 0, 0))
_gd = ImageDraw.Draw(GRAD)
for y in range(H):
    a = 0
    if 450 < y < 1150: a = 70 * (1 - abs(y - 800) / 350)
    if y > 1100: a = max(a, min(150, (y - 1100) * 0.5))
    _gd.line([(0, y), (W, y)], fill=(0, 0, 0, int(a)))

def frame(t):
    im = GRAD.copy()
    d = ImageDraw.Draw(im)
    # yuqorida brend
    tag = "AVTOMOBIL YO'LLARI UZ"
    tw = d.textlength(tag, font=ftag)
    d.rounded_rectangle([(W - tw) / 2 - 28, 110, (W + tw) / 2 + 28, 170], radius=30, fill=NAVY + (220,))
    d.text(((W - tw) / 2, 116), tag, font=ftag, fill=YEL)
    # hook sarlavhasi
    if t < 3.6:
        a = min(1, t / 0.4)
        text_center(d, 560, "ASFALT", font("Poppins-Bold.ttf", 150), (255, 255, 255, int(255 * a)), 9)
        text_center(d, 760, "issiqlik bilan poyga", font("Poppins-Bold.ttf", 64), (255, 196, 0, int(255 * a)), 6)
    # harorat hisoblagichi
    if 3.74 <= t < 21.3:
        if t < 7.89: temp = 160
        elif t < 13.0: temp = 160 - (t - 7.89) / (13.0 - 7.89) * 80
        else: temp = 80
        col = (255, 196, 0) if temp > 100 else ((255, 140, 0) if temp > 85 else (235, 60, 50))
        lab = f"Qatlam: {int(round(temp))}°C"
        lw = d.textlength(lab, font=ftag)
        d.rounded_rectangle([(W - lw) / 2 - 26, 200, (W + lw) / 2 + 26, 258], radius=29, fill=col)
        d.text(((W - lw) / 2, 204), lab, font=ftag, fill=NAVY)
    # katta raqam (pop animatsiya)
    for s, e, num, lab in BIG:
        if s <= t < e:
            x = (t - s) / 0.35
            sc = ease_pop(x)
            f = fbig if len(num) <= 5 else fmid
            layer = Image.new("RGBA", (W, 330), (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            nw = ld.textlength(num, font=f)
            ld.text(((W - nw) / 2, 20), num, font=f, fill=YEL, stroke_width=10, stroke_fill=(0, 0, 0))
            if sc != 1:
                nwid, nh = int(W * sc), int(330 * sc)
                layer = layer.resize((nwid, nh), Image.LANCZOS)
            im.alpha_composite(layer, (int((W - layer.width) / 2), int(620 - (layer.height - 330) / 2)))
            # izoh
            lw = d.textlength(lab, font=flab)
            d.rounded_rectangle([(W - lw) / 2 - 30, 975, (W + lw) / 2 + 30, 1050], radius=37, fill=NAVY + (215,))
            d.text(((W - lw) / 2, 983), lab, font=flab, fill=WHITE)
            # rekord raqami
    # CTA
    if t >= 37.0:
        a = min(1, (t - 37.0) / 0.4)
        sc = ease_pop(min(1, (t - 37.0) / 0.35))
        txt = "@yol_muhandis"
        f = font("Poppins-Bold.ttf", int(92 * sc))
        w = d.textlength(txt, font=f)
        d.rounded_rectangle([(W - w) / 2 - 40, 640, (W + w) / 2 + 40, 640 + 150 * sc], radius=60, fill=YEL + (int(255 * a),))
        d.text(((W - w) / 2, 655), txt, font=f, fill=NAVY + (int(255 * a),))
        text_center(d, 830, "Izohda yozing", font("Poppins-Bold.ttf", 64), (255, 255, 255, int(255 * a)), 6)
    # kichik izoh (kliplar illyustrativ)
    d.text((60, H - 330), "Video: Pexels", font=fsm, fill=(255, 255, 255, 150))
    subtitle(d, t)
    return im


if os.environ.get("TEST"):
    for t in [1.5, 5.0, 9.0, 12.5, 19.0, 26.0, 33.0, 39.0]:
        frame(t).save(f"test_{t}.png")
    raise SystemExit
os.makedirs("ov", exist_ok=True)
n = int(DUR * FPS)
prev = None
for i in range(n):
    t = i / FPS
    frame(t).save(f"ov/{i:05d}.png", compress_level=1)
print("frames", n)
