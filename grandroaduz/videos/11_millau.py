"""Millo viadugi (Fransiya) — animatsiya."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = CYAN
X0, X1, DECK = 60, 1020, 560
PIERS = [X0 + (204 + k * 342) / 2460 * (X1 - X0) for k in range(7)]

def valley_y(x):
    u = (x - X0) / (X1 - X0)
    return DECK + 30 + 470 * math.sin(math.pi * clamp(u * 1.08 - 0.04)) ** 0.8

def draw_bridge(dr, p_valley, p_piers, p_deck, p_pyl, deck_from=None, a=1.0, y_off=0):
    # vodiy
    pts = [(x, valley_y(x) + y_off) for x in range(X0 - 60, X1 + 61, 12)]
    if p_valley > 0:
        poly = pts[: max(2, int(len(pts) * p_valley))]
        dr.polygon([P(x, y) for x, y in poly] + [P(poly[-1][0], 1300), P(poly[0][0], 1300)], fill=mix(NAVY, (24, 40, 46), a))
        draw_path(dr, pts, 1, mix(LINE, AC, 0.4), 3, a * min(1, p_valley * 2))
        # daryo
        if p_valley > 0.9: rrect(dr, (500, valley_y(540) + y_off - 6, 590, valley_y(540) + y_off + 6), 6, fill=BLUE, a=a)
    for k, x in enumerate(PIERS):
        q = ease(p_piers * 1.6 - k * 0.1)
        if q <= 0: continue
        yb = valley_y(x) + y_off; yt = DECK + y_off
        h = (yb - yt) * q
        dr.polygon([P(x - 14, yb), P(x + 14, yb), P(x + 7, yb - h), P(x - 7, yb - h)], fill=mix(NAVY, (205, 214, 226), a))
    if deck_from is not None:                    # surib o'tkaziş (ikki tomondan)
        l, r = deck_from
        rrect(dr, (X0 - 40, DECK - 14 + y_off, X0 + (X1 - X0) * l, DECK + 6 + y_off), 4, fill=WHITE, a=a)
        rrect(dr, (X1 - (X1 - X0) * r, DECK - 14 + y_off, X1 + 40, DECK + 6 + y_off), 4, fill=WHITE, a=a)
    elif p_deck > 0:
        rrect(dr, (X0 - 40, DECK - 14 + y_off, X0 - 40 + (X1 - X0 + 80) * p_deck, DECK + 6 + y_off), 4, fill=WHITE, a=a)
    for k, x in enumerate(PIERS):
        q = ease(p_pyl * 1.6 - k * 0.1)
        if q <= 0: continue
        top = DECK - 14 - 100 * q + y_off
        line(dr, [(x, DECK - 14 + y_off), (x, top)], WHITE, 6, a)
        for s_ in (-1, 1):
            for j in range(1, 6):
                line(dr, [(x, top + j * 9), (x + s_ * (20 + j * 22) * q, DECK - 14 + y_off)], mix(LINE, AC, 0.8), 2, a)

def s_title(dr, t, d):
    draw_bridge(dr, ease(t / 1.6), ease((t - 1.2) / 2.0), ease((t - 2.6) / 1.6), ease((t - 3.8) / 1.6), y_off=180)
    text(dr, (60, 200), "Millo viadugi", 92, WHITE, "la", fin(t, 0.1), "Black")
    text(dr, (60, 305), "Fransiya · 2004", 44, AC, "la", fin(t, 0.4), "Bold")
    text(dr, (60, 1240), "Dunyodagi eng baland köpriklardan biri", 34, MUTED, "la", fin(t, 5), "SemiBold")

def s_height(dr, t, d):
    chip(dr, 60, 150, "BALANDLIK", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "343 m — pilon uçigaça", 60, WHITE, "la", fin(t, 0.3), "Black")
    base = 1180; sc = 640 / 375
    items = [("Eyfel minorasi", 330, MUTED), ("Millo viadugi", 343, AC), ("Toşkent teleminorasi", 375, Y)]
    for j, (lab, h, col) in enumerate(items):
        a = fin(t, 0.8 + j * 0.6)
        p = ease((t - 0.9 - j * 0.6) / 1.4)
        x = 200 + j * 340
        hh = h * sc * p
        if j == 0:   # minora siluet
            dr.polygon([P(x - 70, base), P(x + 70, base), P(x + 8, base - hh), P(x - 8, base - hh)], fill=mix(NAVY, col, a))
        elif j == 1:
            dr.polygon([P(x - 18, base), P(x + 18, base), P(x + 8, base - hh * 0.75), P(x - 8, base - hh * 0.75)], fill=mix(NAVY, (205, 214, 226), a))
            rrect(dr, (x - 110, base - hh * 0.75 - 12, x + 110, base - hh * 0.75 + 4), 3, fill=WHITE, a=a)
            line(dr, [(x, base - hh * 0.75), (x, base - hh)], col, 6, a)
        else:
            rrect(dr, (x - 12, base - hh, x + 12, base), 6, fill=col, a=a)
            if p > 0.6: dr.ellipse(B(x - 40, base - hh * 0.72 - 30, x + 40, base - hh * 0.72 + 30), fill=mix(NAVY, col, a))
        text(dr, (x, base - hh - 50), f"{int(h * p)} m", 46, col, "mm", a, "Black")
        text(dr, (x, base + 45), lab, 26, WHITE, "mm", a, "SemiBold")
    line(dr, [(60, base), (1020, base)], LINE, 3)
    text(dr, (540, 420), "Eyfel minorasidan baland!", 40, AC, "mm", fin(t, 3.5), "Black")

def s_nums(dr, t, d):
    chip(dr, 60, 150, "RAQAMLARDA", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Ulkan inşoot", 64, WHITE, "la", fin(t, 0.3), "Black")
    items = [(2460, " m", "uzunlik"), (7, " ta", "tayanç"), (245, " m", "eng baland tayanç"), (270, " m", "yöl sathi daryodan ~")]
    for j, (v, u, lab) in enumerate(items):
        a = fin(t, 0.8 + j * 0.6)
        x = 60 + (j % 2) * 490; y = 400 + (j // 2) * 400
        rrect(dr, (x, y, x + 470, y + 350), 30, fill=CARD, outline=mix(LINE, AC, 0.5), width=2, a=a)
        val = int(counter(t, 0.9 + j * 0.6, 1.6, 0, v))
        s_ = f"{val:,}".replace(",", " ") + u
        text(dr, (x + 40, y + 150), s_, 76, AC, "lm", a, "Black")
        text(dr, (x + 40, y + 260), lab, 32, WHITE, "lm", a, "SemiBold")

def s_launch(dr, t, d):
    chip(dr, 60, 150, "QANDAY QURILGAN", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Yöl qismi surib", 60, WHITE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 325), "ötkazilgan", 60, AC, "la", fin(t, 0.45), "Black")
    u = ease((t - 1.2) / (d - 4.5))
    draw_bridge(dr, 1, 1, 0, 0, deck_from=(0.04 + 0.46 * u, 0.04 + 0.46 * u), y_off=170)
    # vaqtinçalik tayançlar
    for k in range(6):
        x = (PIERS[k] + PIERS[k + 1]) / 2
        yb = valley_y(x) + 170
        line(dr, [(x, yb), (x, DECK + 170)], mix(LINE, Y, 0.6), 4, fin(t, 0.8))
    for x in (X0 + (X1 - X0) * (0.04 + 0.46 * u), X1 - (X1 - X0) * (0.04 + 0.46 * u)):
        dr.polygon([P(x, DECK + 170 - 30), P(x - 16, DECK + 170 - 54), P(x + 16, DECK + 170 - 54)], fill=Y)
    text(dr, (60, 430), "Plato ustida yiğilib, gidravlik qurilmalar", 32, WHITE, "lm", fin(t, 1.5), "SemiBold")
    text(dr, (60, 475), "bilan ikki tomondan surildi", 32, WHITE, "lm", fin(t, 1.5), "SemiBold")
    text(dr, (60, 535), "2004-yil may — örtada tutaşdi", 36, AC, "lm", fin(t, d - 2.8), "Black")

def s_why(dr, t, d):
    chip(dr, 60, 150, "NEGA KERAK EDI", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "A75 avtomagistrali", 64, WHITE, "la", fin(t, 0.3), "Black")
    a = fin(t, 0.9)
    rrect(dr, (60, 400, 1020, 640), 28, fill=CARD, outline=RED, width=3, a=a)
    text(dr, (100, 470), "Avval:", 32, MUTED, "lm", a, "SemiBold")
    text(dr, (100, 545), "yozda Millo şahrida soatlab tirbandlik", 38, WHITE, "lm", a, "Black")
    b = fin(t, 2.2)
    rrect(dr, (60, 690, 1020, 930), 28, fill=CARD, outline=GREEN, width=3, a=b)
    text(dr, (100, 760), "Endi:", 32, MUTED, "lm", b, "SemiBold")
    text(dr, (100, 835), "Tarn vodiysi ustidan bir necha daqiqada", 38, WHITE, "lm", b, "Black")

def s_auth(dr, t, d):
    chip(dr, 60, 150, "MUALLIFLAR", AC, fin(t, 0.1), 24)
    for j, (n, r) in enumerate((("Mişel Virlojö", "muhandis-konstruktor"), ("Norman Foster", "arxitektor"))):
        a = fin(t, 0.5 + j * 0.7)
        y = 330 + j * 330
        rrect(dr, (60, y, 1020, y + 280), 30, fill=CARD, a=a)
        dr.ellipse(B(110, y + 70, 250, y + 210), fill=mix(NAVY, AC if j == 0 else Y, a))
        text(dr, (180, y + 140), n[0], 64, INK, "mm", a, "Black", bg=(AC if j == 0 else Y) if a >= 1 else NAVY)
        text(dr, (290, y + 115), n, 48, WHITE, "lm", a, "Black")
        text(dr, (290, y + 180), r, 32, MUTED, "lm", a, "SemiBold")
    text(dr, (540, 1100), "Muhandislik va dizayn birga işlaganda", 34, AC, "mm", fin(t, 2.4), "Black")

def s_outro(dr, t, d):
    text(dr, (540, 470), "Bu köprikdan ötişni", 66, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 560), "xohlarmidingiz?", 66, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 690, 780, 790), 50, fill=AC, a=b)
    text(dr, (540, 740), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

V = Video([(8, s_title), (11, s_height), (11.5, s_nums), (14, s_launch), (8, s_why), (7.5, s_auth), (5, s_outro)], accent=AC)
if __name__ == "__main__":
    V.main()
