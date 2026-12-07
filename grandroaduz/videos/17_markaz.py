"""Yangilik: yöl xöjaligi ilmiy-amaliyot markazi — animatsiya + diktor (Cruz)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = Y
NAR = [
    ["Prezidentimiz yo'l xo'jaligidagi yangi ilmiy-amaliyot markazini ko'zdan kechirdi."],
    ["Yigirma yettinchi noyabr kuni Prezidentimiz Avtomobil yo'llari qo'mitasining ilmiy-amaliyot markaziga tashrif buyurdi."],
    ["Majmuaning umumiy maydoni ikki butun o'ndan yetti gektar, bu yerda sakson ta doimiy ish o'rni yaratilgan."],
    ["O'quv poligonida yo'l konstruksiyalari haqiqiy o'lchamlarda qurilgan: birinchidan beshinchigacha texnik toifadagi yo'llar, sement-beton, issiq va sovuq asfaltbeton, shag'al va chaqiq tosh qoplamalar.",
     "Jami yetmish besh turdagi yo'l elementi jamlangan."],
    ["Markazning to'qqiz nafar operatori A-uch yuz yetmish uch yo'lining Qamchiq dovoni orqali o'tuvchi yuz kilometrlik qismini real vaqtda kuzatib bormoqda."],
    ["Bu yerda o'n besh nafar olim va besh nafar izlanuvchi ilmiy ish olib bormoqda."],
    ["Shu yerda Prezidentimiz transport-logistika sohasi investorlari bilan ham uchrashdi.",
     "Investorlarga loyihalar tayyor texnik-iqtisodiy asoslari bilan taqdim etiladi,", "ular yo'l bo'yida savdo va servis obyektlarini tashkil etish huquqiga ham ega bo'ladi."],
    ["Siz bunday poligonda amaliyot o'tashni xohlarmidingiz? Izohda yozing."],
]
LEAD = 1.0
STARTS = [0.0, 5.04, 10.26, 15.36, 30.48, 37.74, 42.66, 60.68]
VDUR = 65.28
TAIL = 1.8

def M(i, j):
    L = [len(s) for s in NAR[i]]; tot = sum(L)
    e = (STARTS[i + 1] if i + 1 < len(STARTS) else VDUR) - STARTS[i]
    return sum(L[:j]) / tot * e

def scene_durs():
    s = [st + (LEAD if k else 0) for k, st in enumerate(STARTS)] + [VDUR + LEAD + TAIL]
    return [s[k + 1] - s[k] for k in range(len(STARTS))]

def s_title(dr, t, d):
    chip(dr, 60, 150, "YANGILIK", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Yöl xöjaligida", 76, WHITE, "la", fin(t, 0.2), "Black")
    text(dr, (60, 340), "yangi ilmiy markaz", 76, AC, "la", fin(t, 0.4), "Black")
    # bino siluet
    a = fin(t, 0.7, 1.0)
    rrect(dr, (160, 700, 920, 1100), 20, fill=CARD, outline=AC, width=3, a=a)
    for r in range(3):
        for c in range(6):
            rrect(dr, (210 + c * 115, 760 + r * 105, 290 + c * 115, 830 + r * 105), 8, fill=mix(CARD, BLUE, 0.6), a=fin(t, 1.0 + (r * 6 + c) * 0.05))
    line(dr, [(60, 1100), (1020, 1100)], LINE, 4, a)

def s_date(dr, t, d):
    a = fin(t, 0.1)
    rrect(dr, (290, 380, 790, 880), 40, fill=CARD, outline=AC, width=4, a=a)
    rrect(dr, (290, 380, 790, 500), 40, fill=AC, a=a)
    text(dr, (540, 440), "NOYABR", 44, INK, "mm", a, "Black", bg=AC)
    text(dr, (540, 690), "27", 220, WHITE, "mm", fin(t, 0.4), "Black")
    text(dr, (540, 1000), "Prezidentimiz markazga taşrif buyurdi", 36, WHITE, "mm", fin(t, 0.8), "Bold")
    text(dr, (540, 1060), "Avtomobil yöllari qömitasi", 32, MUTED, "mm", fin(t, 1.0), "SemiBold")

def s_area(dr, t, d):
    chip(dr, 60, 150, "MAJMUA", AC, fin(t, 0.1), 24)
    for k, (v, u, lab, t0) in enumerate(((2.7, " ga", "umumiy maydon", 0.3), (80, " ta", "doimiy iş örni", d * 0.5))):
        a = fin(t, t0)
        y = 330 + k * 400
        rrect(dr, (60, y, 1020, y + 340), 34, fill=CARD, a=a)
        val = counter(t, t0, 1.4, 0, v)
        s_ = (f"{val:.1f}".replace(".", ",") if k == 0 else f"{int(val)}") + u
        text(dr, (110, y + 150), s_, 130, AC, "lm", a, "Black")
        text(dr, (110, y + 275), lab, 40, WHITE, "lm", a, "SemiBold")

def s_poly(dr, t, d):
    chip(dr, 60, 150, "ÖQUV POLIGONI", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Haqiqiy ölçamlarda", 60, WHITE, "la", fin(t, 0.25), "Black")
    text(dr, (60, 325), "I–V texnik toifadagi yöllar", 36, MUTED, "la", fin(t, 0.5), "SemiBold")
    tiles = [("Sement-beton", (170, 172, 176), INK), ("Issiq asfaltbeton", (46, 48, 54), WHITE), ("Sovuq asfaltbeton", (70, 72, 78), WHITE),
             ("Şağal", (150, 130, 100), INK), ("Çaqiq toş", (118, 110, 98), WHITE)]
    for k, (lab, col, fg) in enumerate(tiles):
        a = fin(t, 0.8 + k * (M(3, 1) - 0.8) / 5)
        y = 410 + k * 115
        rrect(dr, (60 + 30 * (1 - a), y, 1020, y + 100), 18, fill=col, a=a)
        text(dr, (100, y + 50), lab, 36, fg, "lm", a, "Black", bg=col if a >= 1 else NAVY)
    b = fin(t, M(3, 1))
    v = int(counter(t, M(3, 1), 1.5, 0, 75))
    text(dr, (540, 1100), f"{v} tur", 120, AC, "mm", b, "Black")
    text(dr, (540, 1200), "yöl elementlari jamlangan", 34, WHITE, "mm", b, "SemiBold")

def s_monitor(dr, t, d):
    chip(dr, 60, 150, "MONITORING", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "A-373 · Qamçiq dovoni", 60, WHITE, "la", fin(t, 0.25), "Black")
    a = fin(t, 0.6)
    rrect(dr, (60, 380, 1020, 900), 30, fill=(10, 16, 28), outline=LINE, width=3, a=a)
    # tog'lar
    dr.polygon([P(80, 860), P(260, 560), P(420, 760), P(600, 480), P(780, 720), P(1000, 540), P(1000, 860)], fill=mix(NAVY, (34, 48, 66), a))
    pts = [(100, 840), (230, 760), (300, 800), (420, 700), (500, 740), (620, 620), (720, 680), (860, 600), (990, 640)]
    draw_path(dr, pts, ease((t - 0.8) / 2.5), AC, 8)
    for k, (x, y) in enumerate(pts[1::2]):
        b = fin(t, 1.5 + k * 0.4)
        dr.ellipse(B(x - 16, y - 16, x + 16, y + 16), fill=mix(NAVY, GREEN, b))
        if b > 0.5 and int(t * 2 + k) % 2 == 0:
            dr.ellipse(B(x - 28, y - 28, x + 28, y + 28), outline=mix(NAVY, GREEN, 0.6), width=3 * S)
    text(dr, (100, 420), "● LIVE", 28, RED, "la", a, "Black", bg=(10, 16, 28))
    for k, (v, lab) in enumerate((("9", "operator"), ("100 km", "real vaqtda"))):
        c = fin(t, 2.0 + k * 0.5)
        x = 60 + k * 490
        rrect(dr, (x, 950, x + 470, 1170), 28, fill=CARD, a=c)
        text(dr, (x + 40, 1030), v, 72, AC, "lm", c, "Black")
        text(dr, (x + 40, 1120), lab, 34, WHITE, "lm", c, "SemiBold")

def s_sci(dr, t, d):
    chip(dr, 60, 150, "ILM", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Ilmiy jamoa", 64, WHITE, "la", fin(t, 0.25), "Black")
    for k, (n, lab, col) in enumerate(((15, "olim", AC), (5, "izlanuvçi", BLUE))):
        a = fin(t, 0.5 + k * 0.6)
        y = 420 + k * 360
        rrect(dr, (60, y, 1020, y + 300), 34, fill=CARD, a=a)
        text(dr, (110, y + 150), str(int(counter(t, 0.5 + k * 0.6, 1.2, 0, n))), 150, col, "lm", a, "Black")
        text(dr, (420, y + 150), lab, 56, WHITE, "lm", a, "Black")
        for j in range(n if n < 8 else 8):
            dr.ellipse(B(640 + j * 44, y + 210, 672 + j * 44, y + 242), fill=mix(NAVY, col, a))

def s_inv(dr, t, d):
    chip(dr, 60, 150, "INVESTORLAR BILAN", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Uçraşuv ham bölib ötdi", 60, WHITE, "la", fin(t, 0.25), "Black")
    items = [(1, "Tayyor loyihalar", "texnik-iqtisodiy asoslari bilan", GREEN), (2, "Yöl böyi biznesi", "savdo va servis obyektlari huquqi", AC)]
    for k, (j, h, s_, col) in enumerate(items):
        a = fin(t, M(6, j))
        y = 420 + k * 330
        rrect(dr, (60 + 40 * (1 - a), y, 1020, y + 280), 30, fill=CARD, outline=col, width=3, a=a)
        dr.ellipse(B(110, y + 80, 230, y + 200), fill=mix(NAVY, col, a))
        text(dr, (170, y + 140), "✓", 60, INK, "mm", a, "Black", bg=col if a >= 1 else NAVY)
        text(dr, (270, y + 110), h, 46, WHITE, "lm", a, "Black")
        text(dr, (270, y + 180), s_, 30, MUTED, "lm", a, "SemiBold")
    text(dr, (540, 1150), "Manba: president.uz, daryo.uz, spot.uz", 28, MUTED, "mm", fin(t, 1.0), "SemiBold")

def s_outro(dr, t, d):
    text(dr, (540, 450), "Bunday poligonda", 66, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 540), "amaliyot ötardingizmi?", 66, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 680, 780, 780), 50, fill=AC, a=b)
    text(dr, (540, 730), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

FNS = [s_title, s_date, s_area, s_poly, s_monitor, s_sci, s_inv, s_outro]
V = Video(list(zip(scene_durs(), FNS)), accent=AC)
if __name__ == "__main__":
    V.main()
