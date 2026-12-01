"""ShNQ 2.05.02-23 «Avtomobil yöllari» — animatsiya."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kit import *
import qrcode

AC = Y
URL = "https://avtomobil-yollari.github.io/#/kutubxona/shnq-2-05-02-23"

def s_title(dr, t, d):
    a = fin(t, 0.2, 0.8)
    # hujjat muqovasi
    x0, y0 = 300 + 60 * (1 - a), 430
    for j in range(3):
        o = (2 - j) * 26
        rrect(dr, (x0 + o, y0 - o, x0 + o + 480, y0 - o + 620), 22, fill=CARD if j < 2 else (238, 234, 222), outline=LINE, width=2, a=a)
    bg = (238, 234, 222)
    text(dr, (x0 + 240, y0 + 90), "ShNQ", 40, (60, 70, 90), "mm", a, "Black", bg=bg if a >= 1 else NAVY)
    text(dr, (x0 + 240, y0 + 180), "2.05.02-23", 62, INK, "mm", a, "Black", bg=bg if a >= 1 else NAVY)
    rrect(dr, (x0 + 60, y0 + 240, x0 + 420, y0 + 248), 4, fill=AC, a=a)
    text(dr, (x0 + 240, y0 + 300), "Avtomobil yöllari", 34, (40, 46, 60), "mm", a, "Bold", bg=bg if a >= 1 else NAVY)
    for k in range(6):
        line(dr, [(x0 + 70, y0 + 380 + k * 34), (x0 + (410 if k % 3 else 330), y0 + 380 + k * 34)], (190, 186, 176), 8, a)
    b = fin(t, 1.2)
    chip(dr, 60, 150, "NORMATIV HUJJAT", AC, b, 24)
    text(dr, (60, 1170), "Loyihalaşning asosiy hujjati", 50, WHITE, "la", fin(t, 1.6), "Black")
    text(dr, (60, 1235), "Özbekistonda avtomobil yöllari uçun", 34, MUTED, "la", fin(t, 1.9), "SemiBold")

def s_inside(dr, t, d):
    chip(dr, 60, 150, "IÇIDA NIMA BOR", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "6 ta asosiy böl", 64, WHITE, "la", fin(t, 0.3), "Black")
    items = [("Yöl toifalari", "Ia · Ib · II · III · IV · V"), ("Hisobiy tezliklar", "150 dan 30 km/h gaça"),
             ("Kengliklar", "harakat qismi, yöl yoqasi"), ("Böylama qiyaliklar", "‰ da, tezlikka boğliq"),
             ("Egri radiuslari", "rejada va böylama kesimda"), ("Kesişmalar", "tutaşmalar, tasmalar")]
    for j, (h, s) in enumerate(items):
        a = fin(t, 0.8 + j * 0.45)
        x = 60 + (j % 2) * 490; y = 400 + (j // 2) * 270
        rrect(dr, (x, y + 30 * (1 - a), x + 470, y + 240 + 30 * (1 - a)), 26, fill=CARD, outline=mix(LINE, AC, 0.5), width=2, a=a)
        text(dr, (x + 34, y + 60 + 30 * (1 - a)), f"0{j + 1}", 30, AC, "la", a, "Black")
        text(dr, (x + 34, y + 120 + 30 * (1 - a)), h, 36, WHITE, "la", a, "Black")
        text(dr, (x + 34, y + 175 + 30 * (1 - a)), s, 26, MUTED, "la", a, "SemiBold")

def s_speed(dr, t, d):
    chip(dr, 60, 150, "5-JADVAL", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Hisobiy tezlik, km/h", 64, WHITE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 330), "asosiy qiymatlar, yöl toifasi böyiça", 32, MUTED, "la", fin(t, 0.5), "SemiBold")
    rows = [("Ia", 150), ("Ib", 120), ("II", 120), ("III", 100), ("IV", 80), ("V", 60)]
    for j, (c, v) in enumerate(rows):
        a = fin(t, 0.9 + j * 0.35)
        y = 440 + j * 125
        text(dr, (110, y + 45), c, 44, WHITE, "mm", a, "Black")
        rrect(dr, (180, y, 960, y + 90), 20, fill=CARD, a=a)
        p = ease((t - 1.0 - j * 0.35) / 1.2)
        col = mix(AC, ORANGE, j / 5)
        if p > 0.02: rrect(dr, (180, y, 180 + 780 * v / 150 * p, y + 90), 20, fill=col)
        text(dr, (180 + 780 * v / 150 * p + (-24 if p > 0.3 else 20), y + 45), f"{int(v * p)}", 40, WHITE if p < 0.3 else INK, "rm" if p > 0.3 else "lm", a, "Black",
             bg=col if p > 0.3 else NAVY)
    text(dr, (540, 1230), "Toğli joylarda — kamroq (jadvalda alohida)", 30, MUTED, "mm", fin(t, 4), "SemiBold")

def s_rule(dr, t, d):
    chip(dr, 60, 150, "56-BAND", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Qöşni qismlarda", 64, WHITE, "la", fin(t, 0.3), "Black")
    text(dr, (60, 330), "tezlik keskin özgarmasin", 64, AC, "la", fin(t, 0.5), "Black")
    a = fin(t, 1.0)
    y = 640
    rrect(dr, (60, y, 1020, y + 160), 24, fill=(46, 44, 42), a=a)
    for x in range(80, 1000, 70): line(dr, [(x, y + 80), (x + 34, y + 80)], Y, 5, a)
    line(dr, [(540, y - 20), (540, y + 180)], WHITE, 3, a)
    for x, v, col in ((300, "100 km/h", GREEN), (780, "80 km/h", Y)):
        rrect(dr, (x - 120, y - 110, x + 120, y - 40), 35, fill=col, a=fin(t, 1.4))
        text(dr, (x, y - 75), v, 34, INK, "mm", fin(t, 1.4), "Black", bg=col)
    b = fin(t, 2.4)
    text(dr, (540, 960), "farq ≤ 20 %", 110, AC, "mm", b, "Black")
    text(dr, (540, 1070), "aks holda haydovçi uçun xavfli «sakraş» böladi", 32, MUTED, "mm", fin(t, 3), "SemiBold")

def s_who(dr, t, d):
    chip(dr, 60, 150, "KIMGA KERAK", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Har kuni işlatiladi", 64, WHITE, "la", fin(t, 0.3), "Black")
    items = [("Loyihaçilar", "trassa, profil, kesimlar", BLUE), ("Texnik nazorat", "qurilişni tekşiriş", GREEN), ("Talabalar", "kurs va diplom işlari", ORANGE)]
    for j, (h, s, col) in enumerate(items):
        a = fin(t, 0.8 + j * 0.5)
        y = 420 + j * 250
        rrect(dr, (60 + 40 * (1 - a), y, 1020, y + 210), 28, fill=CARD, a=a)
        dr.ellipse(B(110, y + 55, 210, y + 155), fill=mix(NAVY, col, a))
        text(dr, (160, y + 105), str(j + 1), 46, INK, "mm", a, "Black", bg=col if a >= 1 else NAVY)
        text(dr, (250, y + 80), h, 44, WHITE, "lm", a, "Black")
        text(dr, (250, y + 140), s, 30, MUTED, "lm", a, "SemiBold")

_qr = None
def s_site(dr, t, d):
    global _qr
    chip(dr, 60, 150, "TÖLIQ MATN", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), "Saytimizda bepul", 64, WHITE, "la", fin(t, 0.3), "Black")
    a = fin(t, 0.8)
    if _qr is None:
        q = qrcode.QRCode(border=2, box_size=10); q.add_data(URL); q.make()
        _qr = q.make_image(fill_color="black", back_color="white").convert("RGB").resize((440 * S, 440 * S), Image.NEAREST)
    rrect(dr, (300, 400, 780, 880), 30, fill=(255, 255, 255), a=a)
    if a > 0.95: dr._image.paste(_qr, (320 * S, 420 * S))
    text(dr, (540, 960), "avtomobil-yollari.github.io", 44, AC, "mm", fin(t, 1.3), "Black")
    text(dr, (540, 1030), "Kutubxona → ShNQ 2.05.02-23", 34, MUTED, "mm", fin(t, 1.6), "SemiBold")
    text(dr, (540, 1150), "Havola post ostida ham bor", 32, WHITE, "mm", fin(t, 2.2), "SemiBold")

def s_outro(dr, t, d):
    text(dr, (540, 470), "Qaysi normativni", 66, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 560), "keyingi tahlil qilaylik?", 66, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 690, 780, 790), 50, fill=AC, a=b)
    text(dr, (540, 740), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

V = Video([(7, s_title), (10, s_inside), (12, s_speed), (9, s_rule), (8.5, s_who), (8, s_site), (5.5, s_outro)], accent=AC)
if __name__ == "__main__":
    V.main()
