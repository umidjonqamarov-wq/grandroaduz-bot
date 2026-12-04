"""Yangilik: Qoraqalpoğistonda A380 yangilanmoqda — animatsiya + diktor (Cruz)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = Y
NAR = [
    ["Qoraqalpog'istonda A380 magistrali yangilanmoqda."],
    ["Gazeta.uz yigirmanchi noyabrda xabar berishicha, Osiyo taraqqiyot banki loyihasi doirasida A380 yo'lining Qo'ng'irot tumanidan Qozog'iston chegarasigacha bo'lgan ikki yuz qirq kilometrlik qismi rekonstruksiya qilinmoqda."],
    ["Bundan tashqari, Beruniy va Qorao'zak oralig'idagi yigirma besh kilometr ham yangilanmoqda."],
    ["Ishlar ikki ming yigirma yettinchi yilda yakunlanishi kutilmoqda."],
    ["Eslatib o'tamiz, sentabr oyida Prezidentimiz ishtirokida A380 ning To'rtko'l, Ellikqal'a va Beruniy tumanlaridan o'tuvchi to'qson ikki kilometrlik qismida qurilish ishlari boshlangan edi."],
    ["Og'ir yuk mashinalari ko'p bo'lgani uchun bu yo'lning ko'p qismlarida sement-beton qoplama tanlanmoqda."],
    ["A380 — G'uzor, Buxoro, Nukus va Beyneuni bog'laydigan xalqaro yo'l.", "U Xitoyni Yevropa bilan bog'laydigan CAREC transport yo'lagining bir qismi."],
    ["Siz A380 yo'lidan tez-tez foydalanasizmi? Izohda yozing."],
]
LEAD = 2.5
STARTS = [0.0, 3.55, 12.48, 17.39, 20.52, 34.56, 41.2, 49.5]
VDUR = 53.76
TAIL = 4.0

def M(i, j):
    L = [len(s) for s in NAR[i]]; tot = sum(L)
    e = (STARTS[i + 1] if i + 1 < len(STARTS) else VDUR) - STARTS[i]
    return sum(L[:j]) / tot * e

def scene_durs():
    s = [st + (LEAD if k else 0) for k, st in enumerate(STARTS)] + [VDUR + LEAD + TAIL]
    return [s[k + 1] - s[k] for k in range(len(STARTS))]

# xarita (taxminiy koordinatalar, lon/lat)
CITY = {"Beyneu": (55.2, 45.3), "Qöngirot": (58.9, 43.05), "Nukus": (59.6, 42.46), "Qoraözak": (60.03, 43.02),
        "Beruniy": (60.75, 41.69), "Törtköl": (61.0, 41.55), "Ellikqal'a": (61.3, 41.9), "Buxoro": (64.4, 39.77), "Ğuzor": (66.25, 38.62)}
def XY(lon, lat): return (110 + (lon - 55.0) / 6.6 * 860, 500 + (45.5 - lat) / 4.2 * 600)
ROUTE = ["Beyneu", "Qöngirot", "Nukus", "Beruniy", "Törtköl"]
LBL = {"Beyneu": (18, -24, "la"), "Qöngirot": (-18, -26, "ra"), "Nukus": (-18, 0, "rm"), "Qoraözak": (18, -26, "la"), "Beruniy": (-18, 0, "rm"), "Törtköl": (18, 22, "la"), "Ellikqal'a": (18, -10, "lm")}

def base_map(dr, a, hl=None):
    # Qozoğiston çegarasi (şartli)
    bx = [XY(55.0, 44.2), XY(57.0, 44.3), XY(58.6, 45.2)]
    for k in range(len(bx) - 1):
        x0, y0 = bx[k]; x1, y1 = bx[k + 1]
        for f in range(0, 20, 2):
            line(dr, [(x0 + (x1 - x0) * f / 20, y0 + (y1 - y0) * f / 20), (x0 + (x1 - x0) * (f + 1) / 20, y0 + (y1 - y0) * (f + 1) / 20)], MUTED, 3, a * 0.7)
    text(dr, XY(56.6, 45.3), "QOZOĞISTON", 22, MUTED, "la", a * 0.8, "Bold")
    text(dr, XY(56.0, 42.0), "QORAQALPOĞISTON", 22, MUTED, "la", a * 0.8, "Bold")
    pts = [XY(*CITY[c]) for c in ROUTE]
    line(dr, pts, mix(LINE, WHITE, 0.25), 10, a)
    tx, ty = XY(*CITY["Törtköl"])
    line(dr, [(tx, ty), (tx + 90, ty + 90)], mix(LINE, WHITE, 0.25), 10, a)
    text(dr, (1015, ty + 125), "→ Buxoro · Ğuzor", 26, MUTED, "ra", a, "Bold")
    for c in ROUTE + ["Qoraözak", "Ellikqal'a"]:
        x, y = XY(*CITY[c])
        dr.ellipse(B(x - 10, y - 10, x + 10, y + 10), fill=mix(NAVY, WHITE, a))
        dx, dy, an = LBL[c]
        text(dr, (x + dx, y + dy), c, 28, WHITE, an, a, "Bold")
    if hl:
        for (c0, c1, p, col, w) in hl:
            P0, P1 = XY(*CITY[c0]) if isinstance(c0, str) else XY(*c0), XY(*CITY[c1]) if isinstance(c1, str) else XY(*c1)
            draw_path(dr, [P0, P1], p, col, w)

def s_title(dr, t, d):
    base_map(dr, fin(t, 0.6, 1.0), [("Beyneu", "Qöngirot", ease((t - 0.6) / 2), AC, 12)])
    chip(dr, 60, 150, "YANGILIK", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "A380 magistrali", 76, WHITE, "la", fin(t, 0.2), "Black")
    text(dr, (60, 345), "yangilanmoqda", 76, AC, "la", fin(t, 0.4), "Black")

def s_240(dr, t, d):
    base_map(dr, 1, [("Beyneu", "Qöngirot", 1, AC, 14)])
    chip(dr, 60, 150, "OTB LOYIHASI", AC, fin(t, 0.1), 24)
    v = int(counter(t, 1.0, 2.5, 0, 240))
    text(dr, (60, 250), f"{v} km", 96, AC, "la", fin(t, 0.4), "Black")
    text(dr, (60, 370), "Qöngirot tumani → Qozoğiston çegarasi", 34, WHITE, "la", fin(t, 1.2), "Bold")
    rrect(dr, (60, 1150, 1020, 1250), 24, fill=CARD, a=fin(t, 2.5))
    text(dr, (100, 1200), "Manba: Gazeta.uz, 20.11.2026", 30, MUTED, "lm", fin(t, 2.5), "SemiBold")

def s_25(dr, t, d):
    nk = CITY["Beruniy"]; qo = CITY["Qoraözak"]
    mid0 = (nk[0] + (qo[0] - nk[0]) * 0.40, nk[1] + (qo[1] - nk[1]) * 0.40)
    mid1 = (nk[0] + (qo[0] - nk[0]) * 0.55, nk[1] + (qo[1] - nk[1]) * 0.55)
    base_map(dr, 1, [("Beyneu", "Qöngirot", 1, mix(AC, NAVY, 0.4), 14), ("Beruniy", "Qoraözak", ease((t - 0.3) / 1.2), mix(LINE, WHITE, 0.5), 4),
                     (mid0, mid1, ease((t - 1.2) / 1.0), ORANGE, 16)])
    chip(dr, 60, 150, "YANA", ORANGE, fin(t, 0.1), 24)
    text(dr, (60, 250), "+25 km", 96, ORANGE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 370), "Beruniy — Qoraözak oraliği", 34, WHITE, "la", fin(t, 0.6), "Bold")

def s_2027(dr, t, d):
    text(dr, (540, 520), "Işlar yakunlanadi", 52, WHITE, "mm", fin(t, 0.1), "Black")
    v = int(counter(t, 0.3, 1.6, 2020, 2027))
    text(dr, (540, 700), str(v), 220, AC, "mm", fin(t, 0.2), "Black")
    rrect(dr, (240, 860, 840, 870), 5, fill=AC, a=fin(t, 1.2))
    text(dr, (540, 940), "kutilayotgan muddat", 34, MUTED, "mm", fin(t, 1.4), "SemiBold")

def s_92(dr, t, d):
    base_map(dr, 1, [("Beyneu", "Qöngirot", 1, mix(AC, NAVY, 0.4), 14), ("Beruniy", "Törtköl", ease((t - 0.8) / 1.5), GREEN, 18)])
    x, y = XY(*CITY["Ellikqal'a"]); line(dr, [(x, y), XY(60.9, 41.62)], GREEN, 4, fin(t, 1.5))
    chip(dr, 60, 150, "SENTABR, 2026", GREEN, fin(t, 0.1), 24)
    text(dr, (60, 250), "92 km — quriliş", 84, GREEN, "la", fin(t, 0.3), "Black")
    text(dr, (60, 360), "Törtköl · Ellikqal'a · Beruniy", 34, WHITE, "la", fin(t, 0.6), "Bold")
    text(dr, (60, 410), "Prezidentimiz iştirokida start berilgan", 30, MUTED, "la", fin(t, 1.0), "SemiBold")

def s_concrete(dr, t, d):
    chip(dr, 60, 150, "QOPLAMA", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Sement-beton", 80, WHITE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 350), "oğir yuk maşinalari köp bölgani uçun", 34, MUTED, "la", fin(t, 0.6), "SemiBold")
    a = fin(t, 1.0)
    y = 700
    for k in range(4):                                  # plitalar va çoklar
        rrect(dr, (60 + k * 240, y, 290 + k * 240, y + 120), 6, fill=(170, 172, 176), a=a)
    for k in range(1, 4):
        line(dr, [(60 + k * 240 - 5, y), (60 + k * 240 - 5, y + 120)], INK, 4, a)
    rrect(dr, (60, y + 126, 1020, y + 220), 6, fill=(96, 88, 76), a=a)
    text(dr, (1000, y + 60), "sement-beton plita", 26, INK, "rm", a, "Bold", bg=(170, 172, 176))
    text(dr, (1000, y + 173), "asos", 26, WHITE, "rm", a, "Bold", bg=(96, 88, 76))
    u = ease((t - 1.6) / (d - 2))
    for k in range(2):
        cx = 70 + (u * 700 + k * 420) % 700
        rrect(dr, (cx, y - 110, cx + 170, y - 10), 12, fill=AC if k == 0 else ORANGE, a=a)
        rrect(dr, (cx + 170, y - 90, cx + 230, y - 10), 10, fill=mix(AC if k == 0 else ORANGE, WHITE, 0.3), a=a)
    text(dr, (540, 1080), "Issiqda iz qolmaydi · uzoq xizmat qiladi", 32, WHITE, "mm", fin(t, 2.2), "Bold")

def s_carec(dr, t, d):
    chip(dr, 60, 150, "CAREC YÖLAGI", BLUE, fin(t, 0.1), 24)
    text(dr, (60, 250), "Xitoy ⟶ Yevropa", 76, WHITE, "la", fin(t, 0.3), "Black")
    a = fin(t, 0.6)
    pts = [(1000, 620), (820, 700), (640, 660), (460, 760), (280, 700), (90, 760)]
    labs = ["Xitoy", "", "Özbekiston", "", "Qozoğiston", "Yevropa"]
    draw_path(dr, pts, ease((t - 0.6) / 2.5), BLUE, 10)
    for k, ((x, y), l) in enumerate(zip(pts, labs)):
        if not l: continue
        b = fin(t, 0.8 + (5 - k) * 0.4)
        dr.ellipse(B(x - 16, y - 16, x + 16, y + 16), fill=mix(NAVY, AC if l == "Özbekiston" else BLUE, b))
        text(dr, (x, y + 50), l, 28, WHITE, "mm", b, "Bold")
    c = fin(t, M(6, 1))
    rrect(dr, (60, 950, 1020, 1120), 26, fill=CARD, outline=BLUE, width=3, a=c)
    text(dr, (100, 1005), "A380: Ğuzor — Buxoro — Nukus — Beyneu", 32, WHITE, "lm", c, "Black")
    text(dr, (100, 1065), "CAREC 2-yölagining qismi", 30, MUTED, "lm", c, "SemiBold")

def s_outro(dr, t, d):
    text(dr, (540, 450), "A380 dan tez-tez", 66, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 540), "foydalanasizmi?", 66, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 680, 780, 780), 50, fill=AC, a=b)
    text(dr, (540, 730), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

FNS = [s_title, s_240, s_25, s_2027, s_92, s_concrete, s_carec, s_outro]
V = Video(list(zip(scene_durs(), FNS)), accent=AC)
if __name__ == "__main__":
    V.main()
