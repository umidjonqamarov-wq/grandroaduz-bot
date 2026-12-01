"""Karyer yöli oddiy yöldan nimasi bilan farq qiladi — animatsiya."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = ORANGE

def head(dr, t, n, kick, title):
    a = fin(t, 0.1)
    chip(dr, 60, 150, f"{n}/5  {kick}", AC, a, 24)
    text(dr, (60, 250), title, 60, WHITE, "la", fin(t, 0.25), "Black")
    rrect(dr, (60, 340, 60 + 160 * ease((t - 0.5) / 0.7), 348), 4, fill=AC)

def truck(dr, x, y, s=1.0, col=Y, a=1.0, flip=False):
    """yon ko'rinişdagi karyer samosvali; (x,y) — g'ildiraklar ostidagi örta nuqta"""
    f = -1 if flip else 1
    X = lambda dx: x + f * dx * s
    body = [(X(-150), y - 150 * s), (X(80), y - 150 * s), (X(110), y - 95 * s), (X(-170), y - 95 * s)]
    dr.polygon([P(*p) for p in body], fill=mix(NAVY, col, a))
    dr.polygon([P(X(-170), y - 95 * s), P(X(-210), y - 170 * s), P(X(-150), y - 150 * s)], fill=mix(NAVY, col, a * 0.8))
    rr = [X(85), X(165)]
    dr.rectangle(B(min(rr), y - 140 * s, max(rr), y - 95 * s), fill=mix(NAVY, mix(col, WHITE, 0.3), a))
    dr.rectangle(B(min(X(-160), X(160)), y - 95 * s, max(X(-160), X(160)), y - 70 * s), fill=mix(NAVY, (40, 46, 56), a))
    for wx in (-110, 110):
        r = 48 * s
        dr.ellipse(B(X(wx) - r, y - 2 * r, X(wx) + r, y), fill=mix(NAVY, (28, 30, 36), a), outline=mix(NAVY, (90, 96, 110), a), width=int(5 * S * s))
        dr.ellipse(B(X(wx) - r * 0.35, y - r * 1.35, X(wx) + r * 0.35, y - r * 0.65), fill=mix(NAVY, MUTED, a))

def car(dr, x, y, s=1.0, col=BLUE, a=1.0):
    dr.rounded_rectangle(B(x - 60 * s, y - 38 * s, x + 60 * s, y - 14 * s), int(8 * S * s), fill=mix(NAVY, col, a))
    dr.rounded_rectangle(B(x - 32 * s, y - 58 * s, x + 30 * s, y - 34 * s), int(8 * S * s), fill=mix(NAVY, col, a * 0.8))
    for wx in (-36, 36):
        dr.ellipse(B(x + wx * s - 13 * s, y - 26 * s, x + wx * s + 13 * s, y), fill=mix(NAVY, (28, 30, 36), a))

# ---------------- sahnalar ----------------
def s_title(dr, t, d):
    cx, cy = 540, 930
    for k in range(6):                                       # karyer pog'onalari
        a = fin(t, 0.2 + k * 0.12)
        rx, ry = 470 - k * 70, 250 - k * 38
        dr.ellipse(B(cx - rx, cy - ry, cx + rx, cy + ry), outline=mix(NAVY, mix(AC, LINE, k / 6), a), width=int(4 * S))
    # spiral pandus bo'ylab samosval
    pts = []
    for i in range(200):
        u = i / 199; k = u * 5
        ang = -math.pi / 2 + u * 2 * math.pi * 1.6
        rx, ry = 470 - k * 70, 250 - k * 38
        pts.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))
    draw_path(dr, pts, ease((t - 0.8) / 2.5), Y, 6)
    u = clamp((t - 1.0) / (d - 1.5)); i = int(u * 199)
    x, y = pts[i]; dr.ellipse(B(x - 14, y - 14, x + 14, y + 14), fill=Y)
    text(dr, (60, 230), "Karyer yöli", 96, WHITE, "la", fin(t, 0.1), "Black")
    text(dr, (60, 345), "oddiy yöldan nimasi bilan", 50, MUTED, "la", fin(t, 0.35), "Bold")
    text(dr, (60, 410), "farq qiladi?", 50, AC, "la", fin(t, 0.55), "Black")

def s_load(dr, t, d):
    head(dr, t, 1, "YUK", "90–200 tonnalik samosvallar")
    a = fin(t, 0.6)
    car(dr, 230, 640, 1.4, BLUE, a)
    text(dr, (230, 690), "Yengil avtomobil", 30, MUTED, "mm", a, "SemiBold")
    text(dr, (230, 740), "~1,5 t", 54, BLUE, "mm", a, "Black")
    b = fin(t, 1.3, 0.9)
    truck(dr, 720, 660, 1.45 * (0.6 + 0.4 * b), AC, b)
    v = counter(t, 1.4, 2.5, 0, 200)
    text(dr, (720, 690), "Karyer samosvali", 30, MUTED, "mm", b, "SemiBold")
    text(dr, (720, 740), f"90–{int(v)} t" if v > 90 else f"{int(v)} t", 54, AC, "mm", b, "Black")
    c = fin(t, 3.8)
    rrect(dr, (60, 880, 1020, 1080), 28, fill=CARD, outline=AC, width=3, a=c)
    text(dr, (100, 940), "Yuk 60–130 baravar katta →", 38, WHITE, "lm", c)
    text(dr, (100, 1015), "yöl qoidalari ham butunlay boşqa", 38, AC, "lm", c, "Black")

def s_width(dr, t, d):
    head(dr, t, 2, "KENGLIK", "Ikki tomonlama harakat")
    a = fin(t, 0.5)
    y0, y1 = 560, 900
    rrect(dr, (90, y0, 990, y1), 20, fill=(48, 44, 40), a=a)
    for x in range(110, 990, 70): line(dr, [(x, (y0 + y1) / 2), (x + 34, (y0 + y1) / 2)], Y, 5, a)
    # ikki samosval (yuqoridan)
    m = ease((t - 0.8) / 2.2)
    for (yy, dirn, col) in ((y0 + 30, 1, AC), (y1 - 130, -1, Y)):
        x = 300 + dirn * 220 * m if dirn > 0 else 780 - 220 * m
        rrect(dr, (x - 140, yy, x + 140, yy + 100), 14, fill=col, a=a)
        rrect(dr, (x + (90 if dirn > 0 else -140), yy + 8, x + (140 if dirn > 0 else -90), yy + 92), 10, fill=mix(col, WHITE, 0.35), a=a)
    b = fin(t, 2.2)
    vdim(dr, 1040, y0 + 30, y0 + 130, "W", WHITE, b, 30, right=False)
    c = fin(t, 3.4)
    vdim(dr, 60, y0, y1, "", AC, c)
    text(dr, (540, 990), "Yöl kengligi ≈ 3,5 × W", 56, AC, "mm", c, "Black")
    text(dr, (540, 1065), "W — eng katta samosval kengligi", 32, MUTED, "mm", fin(t, 4.2), "SemiBold")

def s_grade(dr, t, d):
    head(dr, t, 3, "QIYALIK", "Uzoq kötarilişda 8–10 %")
    a = fin(t, 0.4)
    x0, y0, x1 = 100, 1020, 980
    g = 0.30 * ease((t - 0.6) / 1.5)                       # vizual (bo'rttirilgan) qiyalik
    y1 = y0 - (x1 - x0) * g
    dr.polygon([P(x0, y0), P(x1, y0), P(x1, y1)], fill=mix(NAVY, (40, 52, 70), a))
    line(dr, [(x0, y0), (x1, y1)], AC, 8, a)
    u = clamp((t - 1.6) / (d - 2.5))
    tx = x0 + 120 + (x1 - x0 - 300) * u; ty = y0 - (tx - x0) * g
    ang = math.atan(g)
    # samosval qiya tekislikda (oddiy belgi)
    dr.polygon([P(tx + dx * math.cos(ang) - dy * math.sin(ang), ty - dx * math.sin(ang) - dy * math.cos(ang))
                for dx, dy in ((-80, 0), (80, 0), (80, 70), (-80, 70))], fill=mix(NAVY, Y, a))
    v = counter(t, 0.6, 2.0, 0, 10)
    text(dr, (x1 - 20, y1 + 140), f"{v:.0f} %" if v < 10 else "8–10 %", 80, Y, "ra", a, "Black")
    b = fin(t, 3.2)
    rrect(dr, (60, 420, 1020, 560), 24, fill=CARD, outline=RED, width=3, a=b)
    text(dr, (100, 470), "Undan tik bölsa:", 32, MUTED, "lm", b, "SemiBold")
    text(dr, (100, 520), "dvigatel va tormoz tez işdan çiqadi", 38, RED, "lm", b, "Black")

def s_berm(dr, t, d):
    head(dr, t, 4, "XAVFSIZLIK", "Xavfsizlik uyumi — berma")
    a = fin(t, 0.4)
    gy = 900
    dr.polygon([P(60, gy), P(700, gy), P(700, gy + 40), P(60, gy + 40)], fill=mix(NAVY, (70, 64, 56), a))
    dr.polygon([P(700, gy + 40), P(1020, gy + 40), P(1020, 1260), P(860, 1260)], fill=mix(NAVY, INK, a))
    text(dr, (960, 1150), "jarlik", 30, MUTED, "rm", a, "SemiBold")
    b = ease((t - 1.0) / 1.0)
    bh = 150 * b
    dr.polygon([P(560, gy), P(640, gy - bh), P(700, gy)], fill=mix(NAVY, AC, a))
    # g'ildirak
    r = 150
    wx = 330
    dr.ellipse(B(wx - r, gy - 2 * r, wx + r, gy), fill=mix(NAVY, (30, 32, 38), a), outline=mix(NAVY, MUTED, a), width=8 * S)
    dr.ellipse(B(wx - 45, gy - r - 45, wx + 45, gy - r + 45), fill=mix(NAVY, MUTED, a))
    c = fin(t, 2.2)
    vdim(dr, 120, gy - 2 * r, gy, "D", WHITE, c, 34, right=False)
    vdim(dr, 760, gy - 150, gy, "h", AC, fin(t, 2.8), 34)
    e = fin(t, 3.6)
    text(dr, (540, 1130), "h ≥ D / 2", 80, AC, "mm", e, "Black")
    text(dr, (540, 1210), "ğildirak diametrining kamida yarmi", 32, MUTED, "mm", e, "SemiBold")

def s_surface(dr, t, d):
    head(dr, t, 5, "QOPLAMA", "Asfalt emas — çaqiq tosh")
    a = fin(t, 0.4)
    import random
    rnd = random.Random(3)
    y0 = 520
    rrect(dr, (60, y0, 1020, y0 + 230), 22, fill=(58, 56, 52), a=a)
    for _ in range(260):
        x = rnd.uniform(80, 1000); y = rnd.uniform(y0 + 15, y0 + 215); r = rnd.uniform(5, 15)
        dr.ellipse(B(x - r, y - r * 0.7, x + r, y + r * 0.7), fill=mix(NAVY, mix((110, 104, 96), (170, 160, 146), rnd.random()), a))
    text(dr, (540, y0 + 290), "zichlangan çaqiq tosh", 40, WHITE, "mm", a, "Black")
    b = fin(t, 1.8); c = fin(t, 2.6)
    rrect(dr, (60, 900, 525, 1180), 26, fill=CARD, outline=Y, width=3, a=b)
    # greyder belgisi
    line(dr, [(130, 1060), (330, 1060)], Y, 10, b); line(dr, [(200, 1060), (240, 1000), (300, 1000)], Y, 8, b)
    line(dr, [(180, 1095), (320, 1080)], MUTED, 6, b)
    text(dr, (292, 1130), "doimiy greyder", 34, WHITE, "mm", b)
    rrect(dr, (555, 900, 1020, 1180), 26, fill=CARD, outline=BLUE, width=3, a=c)
    for k in range(3):
        x = 700 + k * 80; yy = 1010 + (k % 2) * 30 + 20 * math.sin(t * 4 + k)
        dr.polygon([P(x, yy - 40), P(x - 24, yy), P(x + 24, yy)], fill=mix(NAVY, BLUE, c))
        dr.ellipse(B(x - 24, yy - 24, x + 24, yy + 24), fill=mix(NAVY, BLUE, c))
    text(dr, (788, 1130), "suv sepiş (çang)", 34, WHITE, "mm", c)

def s_exp(dr, t, d):
    text(dr, (60, 200), "Konda işlagan tajribamdan", 44, AC, "la", fin(t, 0.1), "Black")
    text(dr, (60, 290), "Yöl holati — bu pul:", 70, WHITE, "la", fin(t, 0.4), "Black")
    for j, (lab, col) in enumerate((("Yoqilği sarfi", Y), ("Şina eskirişi", RED), ("Remont va töxtaş", BLUE))):
        a = fin(t, 1.0 + j * 0.5)
        y = 460 + j * 220
        rrect(dr, (60, y, 1020, y + 180), 28, fill=CARD, a=a)
        text(dr, (110, y + 90), lab, 44, WHITE, "lm", a)
        h = 60 * ease((t - 1.3 - j * 0.5) / 0.8)
        dr.polygon([P(920, y + 120), P(980, y + 120), P(950, y + 120 - h)], fill=mix(NAVY, col, a))
        rrect(dr, (936, y + 120, 964, y + 150), 6, fill=col, a=a)
    text(dr, (540, 1180), "Yomon yöl — hammasi ↑", 42, AC, "mm", fin(t, 3.0), "Black")

def s_outro(dr, t, d):
    text(dr, (540, 470), "Karyerda işlaganmisiz?", 64, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 560), "Tajribangizni yozing", 64, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 690, 780, 790), 50, fill=AC, a=b)
    text(dr, (540, 740), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

V = Video([(6.5, s_title), (9.5, s_load), (10, s_width), (10, s_grade), (9.5, s_berm), (9, s_surface), (8, s_exp), (5, s_outro)], accent=AC)
if __name__ == "__main__":
    V.main()
