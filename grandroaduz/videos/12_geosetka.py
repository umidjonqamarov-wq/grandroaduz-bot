"""Geosetka nima va nima uçun kerak — animatsiya + diktor (Gemini, Cruz)."""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

AC = GREEN
NAR = [
    ["Geosetka nima va u yo'lda nima uchun kerak?"],
    ["Geosetka — polimer yoki shisha toladan to'qilgan mustahkam to'r.", "U yo'l qatlamlari orasiga yotqiziladi."],
    ["Birinchi vazifasi — asfaltdagi yoriqlarni to'xtatish.", "Eski qoplama ustidan yangi asfalt yotqizilsa, pastdagi yoriqlar vaqt o'tib yuqoriga chiqadi.",
     "Bu aks etgan yoriqlar deyiladi.", "Shisha tolali geosetka yoriq uchidagi kuchlanishni tarqatib, bu jarayonni sekinlashtiradi."],
    ["Ikkinchi vazifasi — chaqiq tosh asosni mustahkamlash.", "Toshlar to'r katakchalariga kirib qisiladi va yon tomonga siljimaydi.",
     "Natijada yuk kengroq maydonga tarqaladi."],
    ["Uchinchi foyda — bo'sh gruntlarda asos qalinligini kamaytirish mumkin,", "bu esa material va pulni tejaydi."],
    ["Lekin geosetka mo'jiza emas:", "to'g'ri turi tanlanishi va qatlamlar orasida yaxshi yopishtirilishi kerak,", "aks holda qatlamlar ajralib ketadi."],
    ["Sizning obyektingizda geosetka ishlatilganmi? Izohda yozing."],
]
LEAD = 2.5
STARTS = [0.0, 3.23, 9.69, 26.16, 36.3, 42.61, 50.07]
VDUR = 53.22

def M(i, j):
    """i-sahnadagi j-gapning sahna ičidagi boşlaniş vaqti (soniya)"""
    L = [len(s) for s in NAR[i]]; tot = sum(L)
    e = (STARTS[i + 1] if i + 1 < len(STARTS) else VDUR) - STARTS[i]
    return sum(L[:j]) / tot * e

def scene_durs():
    s = [st + (LEAD if k else 0) for k, st in enumerate(STARTS)] + [VDUR + LEAD + 4.6]
    return [s[k + 1] - s[k] for k in range(len(STARTS))]

def head(dr, t, n, kick, title, sub=None):
    chip(dr, 60, 150, f"{n}  {kick}", AC, fin(t, 0.1), 24)
    text(dr, (60, 250), title, 60, WHITE, "la", fin(t, 0.25), "Black")
    if sub: text(dr, (60, 325), sub, 34, MUTED, "la", fin(t, 0.45), "SemiBold")

def grid(dr, x0, y0, x1, y1, step, prog, col, w=4, a=1.0, persp=0.0):
    """to'r; persp>0 bo'lsa yuqori qismi torayadi (perspektiva)"""
    def X(x, y):
        k = (y - y0) / (y1 - y0); c = (x0 + x1) / 2
        return c + (x - c) * (1 - persp * (1 - k))
    n = int((x1 - x0) / step)
    for i in range(n + 1):
        x = x0 + i * step; p = clamp(prog * 2 - i / n)
        if p > 0: line(dr, [(X(x, y0), y0), (X(x, y0 + (y1 - y0) * p), y0 + (y1 - y0) * p)], col, w, a)
    m = int((y1 - y0) / step)
    for j in range(m + 1):
        y = y0 + j * step; p = clamp(prog * 2 - 1 + j / max(1, m) * 0)
        if p > 0: line(dr, [(X(x0, y), y), (X(x0 + (x1 - x0) * p, y), y)], col, w, a)

def layers(dr, y, items, a=1.0, x0=60, x1=1020):
    for name, h, col in items:
        rrect(dr, (x0, y, x1, y + h), 8, fill=col, a=a)
        text(dr, (x1 - 24, y + h / 2), name, 28, WHITE, "rm", a, "Bold", bg=col if a >= 1 else NAVY)
        y += h + 4
    return y

def s_title(dr, t, d):
    grid(dr, 140, 560, 940, 1120, 80, ease((t - 0.2) / 2.2), AC, 6, 1.0, persp=0.45)
    text(dr, (60, 220), "Geosetka", 104, WHITE, "la", fin(t, 0.1), "Black")
    text(dr, (60, 340), "nima va nima uçun kerak?", 50, AC, "la", fin(t, 0.4), "Black")

def s_what(dr, t, d):
    head(dr, t, "01", "NIMA BU", "Mustahkam tör", "polimer yoki şişa tola")
    grid(dr, 120, 430, 960, 760, 70, ease((t - 0.4) / 2.0), AC, 6)
    a = fin(t, M(1, 1))
    y = 830
    y = layers(dr, y, [("Asfaltbeton", 90, (52, 56, 64))], a)
    g = ease((t - M(1, 1) - 0.4) / 0.8)
    rrect(dr, (60, y, 60 + 960 * g, y + 22), 6, fill=AC)
    text(dr, (60 + 960 * g - 20, y + 11), "geosetka", 22, INK, "rm", g, "Black", bg=AC) if g > 0.3 else None
    y += 26
    layers(dr, y, [("Çaqiq toş asos", 110, (96, 88, 76)), ("Grunt", 90, (70, 58, 44))], a)

def s_crack(dr, t, d):
    head(dr, t, "02", "VAZIFA 1", "Yoriqlarni töxtatiş", "aks etgan yoriqlar")
    a = fin(t, 0.4)
    for k, (x0, has) in enumerate(((60, False), (560, True))):
        x1 = x0 + 460
        lab = "Geosetkasiz" if not has else "Geosetka bilan"
        col = RED if not has else AC
        b = fin(t, M(2, 1) - 0.3 + k * 0.4)
        text(dr, ((x0 + x1) / 2, 440), lab, 34, col, "mm", b, "Black")
        rrect(dr, (x0, 500, x1, 640), 10, fill=(58, 62, 70), a=b)
        text(dr, (x0 + 20, 530), "yangi asfalt", 24, MUTED, "la", b, "SemiBold", bg=(58, 62, 70) if b >= 1 else NAVY)
        if has: rrect(dr, (x0, 640, x1, 656), 4, fill=AC, a=b)
        rrect(dr, (x0, 660, x1, 820), 10, fill=(42, 44, 50), a=b)
        text(dr, (x0 + 20, 790), "eski qoplama", 24, MUTED, "la", b, "SemiBold", bg=(42, 44, 50) if b >= 1 else NAVY)
        cx = (x0 + x1) / 2
        # pastdagi yoriq
        line(dr, [(cx - 6, 820), (cx + 8, 760), (cx - 4, 700), (cx + 2, 660)], INK, 6, b)
        p = ease((t - M(2, 1) - 0.6) / 3.0)
        if not has:
            pts = [(cx + 2, 660), (cx - 8, 610), (cx + 10, 560), (cx - 2, 500)]
            draw_path(dr, pts, p, RED, 6, b)
        else:
            q = ease((t - M(2, 3)) / 1.5)
            for s_ in (-1, 1):
                line(dr, [(cx, 648), (cx + s_ * 160 * q, 648)], Y, 5, b)
            if q > 0: text(dr, (cx, 690), "kuçlaniş tarqaladi", 24, Y, "mm", q, "Bold", bg=(42, 44, 50))
    c = fin(t, M(2, 2))
    rrect(dr, (60, 900, 1020, 1080), 26, fill=CARD, outline=AC, width=3, a=c)
    text(dr, (100, 960), "Aks etgan yoriq — pastdagi yoriq", 34, WHITE, "lm", c)
    text(dr, (100, 1025), "yangi qatlamga «kötarilib» çiqadi", 34, WHITE, "lm", c)
    text(dr, (540, 1170), "Şişa tolali geosetka bu jarayonni sekinlaştiradi", 32, AC, "mm", fin(t, M(2, 3)), "Black")

def s_base(dr, t, d):
    head(dr, t, "03", "VAZIFA 2", "Çaqiq toş asos", "toşlar katakçalarda «qulflanadi»")
    a = fin(t, 0.4)
    rnd = random.Random(5)
    x0, y0 = 120, 460
    grid(dr, x0, y0, 960, 820, 120, 1.0, AC, 6, a)
    b = ease((t - M(3, 1)) / 1.5)
    for i in range(7):
        for j in range(3):
            cx = x0 + 60 + i * 120 + rnd.uniform(-10, 10); cy = y0 + 60 + j * 100 + rnd.uniform(-8, 8)
            yy = cy - 50 * (1 - b)
            r = 38
            if b > 0.02: dr.polygon([P(cx + r * math.cos(k * 1.1 + i), yy + r * 0.8 * math.sin(k * 1.1 + i)) for k in range(6)],
                       fill=mix(NAVY, mix((120, 112, 100), (170, 160, 146), rnd.random()), a * b))
    c = fin(t, M(3, 2))
    # yuk tarqaliş
    for k, (x, wdt, col, lab) in enumerate(((300, 120, RED, "törsiz"), (780, 260, AC, "tör bilan"))):
        top = 900; bot = 1170
        if c <= 0.02: continue
        dr.polygon([P(x - 30, top), P(x + 30, top), P(x + wdt, bot), P(x - wdt, bot)], fill=mix(NAVY, mix(NAVY, col, 0.45), c))
        dr.polygon([P(x, top - 10), P(x - 22, top - 50), P(x + 22, top - 50)], fill=mix(NAVY, WHITE, c))
        text(dr, (x, bot + 40), lab, 30, col, "mm", c, "Black")
    text(dr, (540, 860), "Yuk kengroq maydonga tarqaladi", 32, WHITE, "mm", c, "Bold")

def s_save(dr, t, d):
    head(dr, t, "04", "FOYDA", "Asos yupqaroq böladi", "böş gruntlarda")
    a = fin(t, 0.5)
    base = 1060
    for k, (x, h, lab, col) in enumerate(((300, 430, "geosetkasiz", MUTED), (760, 300, "geosetka bilan", AC))):
        b = ease((t - 0.6 - k * 0.6) / 1.2)
        rrect(dr, (x - 150, base - h * b, x + 150, base), 16, fill=(96, 88, 76), a=a)
        if k == 1 and b > 0.9: rrect(dr, (x - 150, base - 12, x + 150, base), 4, fill=AC)
        text(dr, (x, base + 45), lab, 32, col, "mm", a, "Black")
    vdim(dr, 950, base - 430, base - 300, "tejaş", Y, fin(t, 2.0), 30, right=False)
    c = fin(t, M(4, 1))
    rrect(dr, (60, 1150, 1020, 1250), 50, fill=CARD, outline=Y, width=3, a=c)
    text(dr, (540, 1200), "Kamroq material → kamroq xarajat", 36, Y, "mm", c, "Black")

def s_warn(dr, t, d):
    head(dr, t, "05", "DIQQAT", "Möjiza emas")
    a = fin(t, M(5, 1))
    items = [("Töğri turini tanlang", "asfalt uçun — şişa tola, asos uçun — polimer"), ("Yaxşi yopiştiring", "qatlamlar orasida bitum emulsiyasi")]
    for j, (h, s) in enumerate(items):
        b = fin(t, M(5, 1) + j * 0.8)
        y = 400 + j * 220
        rrect(dr, (60, y, 1020, y + 190), 26, fill=CARD, outline=AC, width=2, a=b)
        text(dr, (100, y + 70), h, 40, WHITE, "lm", b, "Black")
        text(dr, (100, y + 135), s, 28, MUTED, "lm", b, "SemiBold")
    c = ease((t - M(5, 2)) / 1.5)
    y0 = 900
    rrect(dr, (60, y0 - 40 * c, 1020, y0 + 90 - 40 * c), 10, fill=(58, 62, 70), a=fin(t, M(5, 2)))
    rrect(dr, (60, y0 + 100, 1020, y0 + 230), 10, fill=(42, 44, 50), a=fin(t, M(5, 2)))
    if c > 0.2: text(dr, (540, y0 + 95 - 20 * c), "qatlamlar ajraladi!", 34, RED, "mm", c, "Black")

def s_outro(dr, t, d):
    text(dr, (540, 450), "Sizning obyektingizda", 62, WHITE, "mm", fin(t, 0.1), "Black")
    text(dr, (540, 540), "geosetka işlatilganmi?", 62, AC, "mm", fin(t, 0.4), "Black")
    b = fin(t, 0.9)
    rrect(dr, (300, 680, 780, 780), 50, fill=AC, a=b)
    text(dr, (540, 730), "Izohda yozing", 38, INK, "mm", b, "Black", bg=AC if b >= 1 else NAVY)
    text(dr, (540, 1180), "Obuna böling: @yol_muhandis", 32, MUTED, "mm", b, "SemiBold")

FNS = [s_title, s_what, s_crack, s_base, s_save, s_warn, s_outro]
V = Video(list(zip(scene_durs(), FNS)), accent=AC)
if __name__ == "__main__":
    V.main()
