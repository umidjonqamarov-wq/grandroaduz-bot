"""Yöl poyi va ziçlaş koeffitsienti — animatsiya + diktor (Cruz)."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = ORANGE
NAR = [
    ["Yo'l poyi va zichlash koeffitsienti."],
    ["Yo'l poyi — butun yo'l konstruksiyasi turadigan grunt asos.", "U yaxshi zichlanmasa, yillar o'tib yo'l cho'kadi va yoriladi."],
    ["Zichlash sifatini zichlash koeffitsienti ko'rsatadi.", "U gruntning joydagi quruq zichligini laboratoriyada standart zichlashda olingan maksimal zichlikka bo'lish orqali topiladi."],
    ["Masalan, joyda bir ming yetti yuz ellik, laboratoriyada bir ming sakkiz yuz kilogramm bo'lsa, koeffitsient nol butun to'qson yetti bo'ladi."],
    ["Yuqori qatlamlarda talab yuqoriroq — odatda nol butun to'qson sakkizdan birgacha.", "Pastki qatlamlarda esa taxminan nol butun to'qson besh.", "Aniq qiymat yo'l toifasi va normativ jadvaldan olinadi."],
    ["Grunt qatlamma-qatlam, yigirma-o'ttiz santimetrdan yotqiziladi va katok bilan zichlanadi."],
    ["Eng muhimi — namlik.", "Quruq grunt ham, juda ho'l grunt ham yaxshi zichlanmaydi.", "Eng yuqori zichlik optimal namlikda olinadi."],
    ["Siz obyektda zichlikni qanday tekshirasiz? Izohda yozing."],
]
LEAD = 1.5
STARTS = [0.0, 2.5, 10.23, 21.19, 29.96, 40.88, 46.25, 52.85]
VDUR = 56.4
TAIL = 2.3

def M(i, j):
    L = [len(s) for s in NAR[i]]; tot = sum(L)
    e = (STARTS[i + 1] if i + 1 < len(STARTS) else VDUR) - STARTS[i]
    return sum(L[:j]) / tot * e

def scene_durs():
    s = [st + (LEAD if k else 0) for k, st in enumerate(STARTS)] + [VDUR + LEAD + TAIL]
    return [s[k + 1] - s[k] for k in range(len(STARTS))]

SOIL = (120, 92, 62); SOIL2 = (98, 74, 50); ASPH = (52, 56, 64); BASE = (130, 122, 108)

def embank(dr, y0, a, sag=0.0, cracks=0.0):
    """ko'tarma kesimi: (y0 — yöl sathi)"""
    if a <= 0.02: return
    top_l, top_r, bot_l, bot_r = 300, 780, 80, 1000
    yb = y0 + 300
    def ys(x):  # çökiş
        u = (x - top_l) / (top_r - top_l)
        return y0 + sag * 60 * math.sin(math.pi * clamp(u))
    dr.polygon([P(bot_l, yb), P(top_l, ys(top_l) + 60), P(top_r, ys(top_r) + 60), P(bot_r, yb)], fill=mix(NAVY, SOIL, a))
    pts_top = [(x, ys(x)) for x in range(top_l, top_r + 1, 20)]
    dr.polygon([P(*p) for p in pts_top] + [P(top_r, ys(top_r) + 30), P(top_l, ys(top_l) + 30)][::1], fill=mix(NAVY, BASE, a))
    dr.polygon([P(x, y + 30) for x, y in pts_top] + [P(top_r, ys(top_r) + 60), P(top_l, ys(top_l) + 60)], fill=mix(NAVY, BASE, a))
    line(dr, pts_top, ASPH, 16, a)
    if cracks > 0:
        for cx in (440, 540, 640):
            cy = ys(cx)
            line(dr, [(cx, cy - 8), (cx + 8, cy + 6 + 20 * cracks), (cx - 4, cy + 16 + 30 * cracks)], RED, 4, cracks)
    rrect(dr, (0, yb, 1080, yb + 40), 0, fill=SOIL2, a=a)

def s_title(dr, t, d):
    embank(dr, 760, fin(t, 0.3, 1.0))
    text(dr, (60, 220), "Yöl poyi", 100, WHITE, "la", fin(t, 0.1), "Black")
    text(dr, (60, 335), "va ziçlaş koeffitsienti", 52, AC, "la", fin(t, 0.35), "Black")

def s_what(dr, t, d):
    chip(dr, 60, 150, "01  ASOS", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Hamma narsa grunt ustida", 56, WHITE, "la", fin(t, 0.25), "Black")
    j = M(1, 1)
    sag = ease((t - j - 0.5) / 2.0)
    embank(dr, 720, fin(t, 0.4), sag, ease((t - j - 1.5) / 1.5))
    text(dr, (540, 640), "yöl töşamasi", 28, WHITE, "mm", fin(t, 0.8) * (1 - sag), "Bold")
    text(dr, (540, 900), "yöl poyi (grunt)", 32, WHITE, "mm", fin(t, 1.2), "Black", bg=SOIL)
    b = fin(t, j)
    rrect(dr, (60, 1110, 1020, 1230), 26, fill=CARD, outline=RED, width=3, a=b)
    text(dr, (540, 1170), "Yomon ziçlansa → çökiş va yoriqlar", 38, RED, "mm", b, "Black")

def s_formula(dr, t, d):
    chip(dr, 60, 150, "02  KOEFFITSIENT", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Ziçlaş koeffitsienti", 60, WHITE, "la", fin(t, 0.25), "Black")
    a = fin(t, M(2, 1))
    text(dr, (190, 640), "K", 150, AC, "mm", a, "Black")
    text(dr, (250, 690), "y", 60, AC, "mm", a, "Black")
    text(dr, (330, 640), "=", 110, WHITE, "mm", a, "Black")
    rrect(dr, (400, 632, 1000, 642), 4, fill=WHITE, a=a)
    text(dr, (700, 560), "ρ joyda (quruq)", 52, WHITE, "mm", fin(t, M(2, 1) + 0.5), "Black")
    text(dr, (700, 725), "ρ max (laboratoriya)", 52, WHITE, "mm", fin(t, M(2, 1) + 1.3), "Black")
    c = fin(t, M(2, 1) + 2.5)
    for k, (h, s_) in enumerate((("joyda", "kesuvçi halqa / qum usuli"), ("laboratoriyada", "standart ziçlaş (Proktor)"))):
        y = 900 + k * 150
        rrect(dr, (60, y, 1020, y + 120), 24, fill=CARD, a=c)
        text(dr, (100, y + 60), h, 36, AC, "lm", c, "Black")
        text(dr, (980, y + 60), s_, 30, MUTED, "rm", c, "SemiBold")

def s_example(dr, t, d):
    chip(dr, 60, 150, "03  MISOL", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Hisoblaymiz", 60, WHITE, "la", fin(t, 0.25), "Black")
    a = fin(t, 0.6); b = fin(t, d * 0.25); c = fin(t, d * 0.5)
    rrect(dr, (60, 400, 1020, 560), 26, fill=CARD, a=a)
    text(dr, (100, 480), "Joyda:", 40, MUTED, "lm", a, "SemiBold")
    text(dr, (980, 480), "1 750 kg/m³", 56, WHITE, "rm", a, "Black")
    rrect(dr, (60, 600, 1020, 760), 26, fill=CARD, a=b)
    text(dr, (100, 680), "Laboratoriya:", 40, MUTED, "lm", b, "SemiBold")
    text(dr, (980, 680), "1 800 kg/m³", 56, WHITE, "rm", b, "Black")
    v = counter(t, d * 0.5, 1.6, 0, 0.972)
    text(dr, (540, 920), f"Ky = {v:.2f}".replace(".", ","), 130, AC, "mm", c, "Black")
    text(dr, (540, 1050), "1 750 ÷ 1 800", 40, MUTED, "mm", c, "SemiBold")

def s_norms(dr, t, d):
    chip(dr, 60, 150, "04  TALAB", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Çuqurlikka qarab", 60, WHITE, "la", fin(t, 0.25), "Black")
    rows = [("Yuqori qatlamlar", "0,98 – 1,0", Y, 0), ("Pastki qatlamlar", "≈ 0,95", BLUE, 1)]
    for k, (lab, v, col, j) in enumerate(rows):
        a = fin(t, M(4, j))
        y = 420 + k * 280
        h = 230 if k == 0 else 230
        rrect(dr, (60, y, 1020, y + h), 22, fill=SOIL if k == 0 else SOIL2, a=a)
        text(dr, (100, y + 80), lab, 40, WHITE, "lm", a, "Black", bg=(SOIL if k == 0 else SOIL2) if a >= 1 else NAVY)
        text(dr, (980, y + 150), "Ky " + v, 64, col, "rm", a, "Black", bg=(SOIL if k == 0 else SOIL2) if a >= 1 else NAVY)
    c = fin(t, M(4, 2))
    rrect(dr, (60, 1000, 1020, 1110), 26, fill=CARD, outline=AC, width=3, a=c)
    text(dr, (540, 1055), "Aniq qiymat — yöl toifasi va normativ jadvaldan", 32, WHITE, "mm", c, "Bold")

def s_layers(dr, t, d):
    chip(dr, 60, 150, "05  QATLAMMA-QATLAM", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "20–30 sm dan", 72, WHITE, "la", fin(t, 0.25), "Black")
    base = 1150
    n = 5
    for k in range(n):
        tk = 0.6 + k * (d - 1.5) / n
        a = fin(t, tk, 0.4)
        y1 = base - k * 110; y0 = y1 - 100
        rrect(dr, (80 + k * 40, y0, 1000 - k * 40, y1), 8, fill=mix(SOIL, SOIL2, k % 2), a=a)
        # katok
        u = clamp((t - tk - 0.3) / ((d - 1.5) / n - 0.4))
        if 0 < u < 1:
            x = 120 + k * 40 + (760 - k * 80) * u
            dr.ellipse(B(x - 55, y0 - 110, x + 55, y0), fill=mix(NAVY, Y, 1))
            rrect(dr, (x - 30, y0 - 190, x + 70, y0 - 100), 10, fill=Y)
    vdim(dr, 1040, base - 100, base, "20–30 sm", WHITE, fin(t, 1.0), 26, right=False)

def s_moist(dr, t, d):
    chip(dr, 60, 150, "06  NAMLIK", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Optimal namlik", 64, WHITE, "la", fin(t, 0.25), "Black")
    x0, y0, x1, y1 = 140, 480, 980, 1080
    a = fin(t, 0.5)
    line(dr, [(x0, y0), (x0, y1), (x1, y1)], MUTED, 4, a)
    text(dr, (x0 - 20, y0 - 30), "ziçlik", 28, MUTED, "la", a, "SemiBold")
    text(dr, (x1, y1 + 40), "namlik →", 28, MUTED, "ra", a, "SemiBold")
    pts = []
    for i in range(101):
        u = i / 100; x = x0 + 40 + (x1 - x0 - 80) * u
        y = y1 - 80 - 420 * math.exp(-((u - 0.5) / 0.22) ** 2)
        pts.append((x, y))
    draw_path(dr, pts, ease((t - M(6, 1)) / 2.0), AC, 8)
    b = fin(t, M(6, 1) + 0.3)
    text(dr, (pts[6][0], pts[6][1] + 60), "quruq", 30, RED, "la", b, "Black")
    text(dr, (pts[94][0], pts[94][1] + 60), "höl", 30, BLUE, "ra", b, "Black")
    c = fin(t, M(6, 2))
    px, py = pts[50]
    line(dr, [(px, py), (px, y1)], Y, 3, c)
    dr.ellipse(B(px - 14, py - 14, px + 14, py + 14), fill=mix(NAVY, Y, c))
    text(dr, (px, py - 50), "maksimal ziçlik", 30, Y, "mm", c, "Black")
    text(dr, (px, y1 + 40), "W opt", 32, Y, "mm", c, "Black")

def s_outro(dr, t, d):
    text(dr, (540, 450), "Obyektda ziçlikni", 64, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 540), "qanday tekşirasiz?", 64, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 680, 780, 780), 50, fill=AC, a=b)
    text(dr, (540, 730), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

FNS = [s_title, s_what, s_formula, s_example, s_norms, s_layers, s_moist, s_outro]
V = Video(list(zip(scene_durs(), FNS)), accent=AC)
if __name__ == "__main__":
    V.main()
