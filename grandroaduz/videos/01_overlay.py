"""Overlay kadrlarini (RGBA PNG) yaratadi: brend, katta raqamlar, so'zma-so'z subtitr."""
from PIL import Image, ImageDraw, ImageFont
import os, math

W, H, FPS = 1080, 1920, 30
DUR = 39.2
F = "/usr/share/fonts/truetype/google-fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
YEL, WHITE, NAVY = (255, 196, 0), (255, 255, 255), (10, 22, 42)

SEG = [  # (start, end, text) — ovozdagi pauzalar bo'yicha
 (0.00, 2.60, "Daryodan olti yuz metr balandda ko'prik bor."),
 (3.00, 5.04, "Lekin u yagona rekord emas."),
 (5.51, 7.47, "Norvegiyadagi Lerdal tunneli —"),
 (7.73, 9.40, "yigirma to'rt yarim kilometr."),
 (9.83, 13.27, "Haydovchi charchamasligi uchun ichida uchta ko'k g'or qurilgan."),
 (13.74, 15.56, "Fransiyadagi Millo viadugi —"),
 (15.90, 17.16, "uch yuz qirq uch metr."),
 (17.57, 19.18, "Eyfel minorasidan ham baland!"),
 (19.68, 22.03, "Xitoydagi Danyan-Kunshan ko'prigi —"),
 (22.31, 24.05, "bir yuz oltmish to'rt kilometr."),
 (24.39, 26.39, "Bu dunyodagi eng uzun ko'prik."),
 (26.90, 27.51, "Eng qizig'i —"),
 (27.88, 28.91, "Huajiang ko'prigi."),
 (29.28, 32.01, "Daryodan olti yuz yigirma besh metr balandda."),
 (32.34, 34.80, "Ikki soatlik yo'l endi ikki daqiqa!"),
 (35.25, 36.46, "Qaysi biriga borardingiz?"),
 (36.83, 38.79, "Izohda yozing va obuna bo'ling."),
]
KEY = {"olti", "yuz", "rekord", "Lerdal", "yigirma", "to'rt", "yarim", "kilometr.", "ko'k", "g'or",
       "Millo", "uch", "qirq", "metr.", "Eyfel", "Danyan-Kunshan", "bir", "oltmish", "uzun",
       "Huajiang", "yigirma", "besh", "ikki", "daqiqa!", "obuna"}

# Katta raqamlar: (boshlanish, tugash, raqam, izoh, rekord raqami)
BIG = [
 (5.5, 13.6, "24,5 km", "Lerdal tunneli · Norvegiya", "1/4"),
 (13.7, 19.5, "343 m", "Millo viadugi · Fransiya", "2/4"),
 (19.6, 26.7, "164 km", "Danyan–Kunshan · Xitoy", "3/4"),
 (26.8, 32.3, "625 m", "Huajiang ko'prigi · Xitoy", "4/4"),
 (32.3, 34.9, "2 soat » 2 daq.", "Kanyon ustidan yo'l", "4/4"),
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


def frame(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # yuqorida brend
    tag = "AVTOMOBIL YO'LLARI UZ"
    tw = d.textlength(tag, font=ftag)
    d.rounded_rectangle([(W - tw) / 2 - 28, 110, (W + tw) / 2 + 28, 170], radius=30, fill=NAVY + (220,))
    d.text(((W - tw) / 2, 116), tag, font=ftag, fill=YEL)
    # hook sarlavhasi
    if t < 5.3:
        a = min(1, t / 0.4)
        text_center(d, 330, "DUNYO REKORDLARI", font("Poppins-Bold.ttf", 84), (255, 255, 255, int(255 * a)), 7)
        text_center(d, 440, "yo'l · ko'prik · tunnel", flab, (255, 196, 0, int(255 * a)), 5)
    # katta raqam (pop animatsiya)
    for s, e, num, lab, idx in BIG:
        if s <= t < e:
            x = (t - s) / 0.35
            sc = ease_pop(x)
            f = fbig if len(num) <= 7 else fmid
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
            rt = "REKORD " + idx
            rw = d.textlength(rt, font=ftag)
            d.rounded_rectangle([(W - rw) / 2 - 26, 200, (W + rw) / 2 + 26, 258], radius=29, fill=YEL)
            d.text(((W - rw) / 2, 204), rt, font=ftag, fill=NAVY)
    # CTA
    if t >= 34.9:
        a = min(1, (t - 34.9) / 0.4)
        sc = ease_pop(min(1, (t - 34.9) / 0.35))
        txt = "@yol_muhandis"
        f = font("Poppins-Bold.ttf", int(92 * sc))
        w = d.textlength(txt, font=f)
        d.rounded_rectangle([(W - w) / 2 - 40, 640, (W + w) / 2 + 40, 640 + 150 * sc], radius=60, fill=YEL + (int(255 * a),))
        d.text(((W - w) / 2, 655), txt, font=f, fill=NAVY + (int(255 * a),))
        text_center(d, 830, "Obuna bo'ling 🔔".replace(" 🔔", ""), font("Poppins-Bold.ttf", 64), (255, 255, 255, int(255 * a)), 6)
    # kichik izoh (kliplar illyustrativ)
    d.text((60, H - 330), "Kadrlar: Pexels (illyustrativ)", font=fsm, fill=(255, 255, 255, 150))
    subtitle(d, t)
    return im


if os.environ.get("TEST"):
    for t in [1.5, 6.0, 11.0, 14.0, 18.0, 23.0, 30.0, 33.0, 37.0]:
        frame(t).save(f"test_{t}.png")
    raise SystemExit
os.makedirs("ov", exist_ok=True)
n = int(DUR * FPS)
prev = None
for i in range(n):
    t = i / FPS
    frame(t).save(f"ov/{i:05d}.png", compress_level=1)
print("frames", n)
