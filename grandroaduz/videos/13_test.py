"""Juma faollik: 5 savollik video-test (taymer bilan)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = BLUE
QS = [
    ("BND 60/90 markasidagi «60/90» nimani bildiradi?", ["Yumşaş harorati, °C", "Penetratsiya oraliği, 0,1 mm", "Ziçlik, kg/m³", "Qatlam qalinligi, mm"], 1),
    ("ShNQ böyiça Ia toifali yöl uçun asosiy hisobiy tezlik?", ["100 km/h", "120 km/h", "150 km/h", "180 km/h"], 2),
    ("Orqa va old reykagaça masofa teng bölsa, qaysi xato yöqoladi?", ["i-burçak xatosi", "Reyka oğişi", "Hisob yoziş xatosi", "Harorat xatosi"], 0),
    ("Karyer yölida xavfsizlik uyumi (berma) balandligi kamida…", ["0,5 m", "Ğildirak diametri", "Ğildirak diametrining yarmi", "Samosval balandligi"], 2),
    ("Dunyodagi eng uzun avtomobil tunneli?", ["Yamate (Yaponiya)", "Tyanşan Şengli (Xitoy)", "Gotard (Şveysariya)", "Lerdal (Norvegiya)"], 3),
]
QD = 11.0    # bir savol: 1 s kiriş + 6 s taymer + 4 s javob

def s_intro(dr, t, d):
    chip(dr, 60, 150, "JUMA TESTI", AC, fin(t, 0.1), 24)
    text(dr, (60, 300), "5 savol", 120, WHITE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 430), "har biriga 6 soniya", 50, AC, "la", fin(t, 0.6), "Black")
    text(dr, (60, 530), "Javob körsatilguncha toping", 36, MUTED, "la", fin(t, 1.0), "SemiBold")
    for k in range(5):
        a = fin(t, 1.3 + k * 0.15)
        rrect(dr, (60 + k * 192, 760, 60 + k * 192 + 170, 930), 26, fill=CARD, outline=AC, width=3, a=a)
        text(dr, (145 + k * 192, 845), str(k + 1), 70, AC, "mm", a, "Black")

def make_q(n):
    q, opts, ok = QS[n]
    def f(dr, t, d):
        chip(dr, 60, 150, f"SAVOL {n + 1}/5", AC, fin(t, 0.05), 24)
        # savol (2 qatorga bölinadi)
        words = q.split(); lines = [""]
        for w_ in words:
            if tw(dr, lines[-1] + " " + w_, 50, "Black") > 900: lines.append(w_)
            else: lines[-1] = (lines[-1] + " " + w_).strip()
        for k, s_ in enumerate(lines):
            text(dr, (60, 250 + k * 66), s_, 50, WHITE, "la", fin(t, 0.15), "Black")
        reveal = t > 7.0
        for j, o in enumerate(opts):
            a = fin(t, 0.4 + j * 0.15)
            y = 480 + j * 140
            good = reveal and j == ok
            bad = reveal and j != ok
            col = GREEN if good else (CARD if not bad else (24, 30, 44))
            rrect(dr, (60, y, 1020, y + 116), 24, fill=col, outline=GREEN if good else LINE, width=3, a=a)
            letter = "ABCD"[j]
            dr.ellipse(B(90, y + 28, 150, y + 88), fill=mix(NAVY, INK if good else AC, a))
            text(dr, (120, y + 58), letter, 32, WHITE, "mm", a, "Black", bg=INK if good else AC)
            text(dr, (180, y + 58), o, 38, INK if good else (MUTED if bad else WHITE), "lm", a, "Bold", bg=col if a >= 1 else NAVY)
            if good: text(dr, (980, y + 58), "✓", 50, INK, "rm", 1, "Black", bg=col)
        # taymer
        cx, cy, r = 540, 1150, 70
        rem = clamp((7.0 - t) / 6.0)
        if t < 7.0:
            dr.ellipse(B(cx - r, cy - r, cx + r, cy + r), outline=mix(NAVY, LINE, 1), width=10 * S)
            if rem > 0:
                dr.arc(B(cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * rem, fill=mix(RED, AC, rem), width=10 * S)
            text(dr, (cx, cy), str(max(1, math.ceil(6 * rem))) if t > 1 else "6", 56, WHITE, "mm", fin(t, 0.8), "Black")
        else:
            text(dr, (cx, cy), "Töğri javob: " + "ABCD"[ok], 50, GREEN, "mm", fin(t, 7.0, 0.3), "Black")
    return f

def s_outro(dr, t, d):
    text(dr, (540, 440), "Neçta töğri topdingiz?", 64, WHITE, "mm", fin(t, 0.1), "Black")
    for k in range(6):
        a = fin(t, 0.4 + k * 0.1)
        x = 105 + k * 174
        rrect(dr, (x - 70, 540, x + 70, 680), 24, fill=CARD, outline=AC, width=3, a=a)
        text(dr, (x, 610), f"{k}/5" if k < 5 else "5/5", 40, AC if k < 5 else Y, "mm", a, "Black")
    b = fin(t, 1.2)
    rrect(dr, (240, 780, 840, 880), 50, fill=AC, a=b)
    text(dr, (540, 830), "Natijangizni izohda yozing", 36, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

V = Video([(5.0, s_intro)] + [(QD, make_q(i)) for i in range(5)] + [(5.5, s_outro)], accent=AC)
if __name__ == "__main__":
    V.main()
