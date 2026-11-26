from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

F = "/usr/share/fonts/truetype/google-fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)

NAVY1, NAVY2 = (10, 22, 40), (24, 52, 92)
ASPH = (44, 50, 60)
YEL = (255, 196, 0)
WHITE = (245, 247, 250)
MUTED = (160, 176, 198)


def gradient(w, h, c1, c2):
    im = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im


def road(im, cx, horizon, bottom, half_bottom, half_top=6, dashes=9):
    """Perspektivli yo'l: asfalt, chet chiziqlari va sariq uzuq o'q chizig'i."""
    d = ImageDraw.Draw(im, "RGBA")
    d.polygon([(cx - half_top, horizon), (cx + half_top, horizon),
               (cx + half_bottom, bottom), (cx - half_bottom, bottom)], fill=ASPH)
    # chet chiziqlari
    for s in (-1, 1):
        d.line([(cx + s * half_top * 0.8, horizon), (cx + s * half_bottom * 0.9, bottom)], fill=WHITE, width=max(2, half_bottom // 40))
    # o'q chizig'i (perspektiva bo'yicha qisqarib boradi)
    H = bottom - horizon
    for i in range(dashes):
        t0 = (i / dashes) ** 2.2
        t1 = ((i + 0.55) / dashes) ** 2.2
        y0, y1 = horizon + H * t0, horizon + H * t1
        w0 = 1 + (half_bottom / 14) * t0
        w1 = 1 + (half_bottom / 14) * t1
        d.polygon([(cx - w0, y0), (cx + w0, y0), (cx + w1, y1), (cx - w1, y1)], fill=YEL)


def glow(im, xy, r, color):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r], fill=color + (210,))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.6))
    im.paste(g, (0, 0), g)


def hills(im, horizon, w):
    d = ImageDraw.Draw(im, "RGBA")
    pts = [(0, horizon)]
    for x in range(0, w + 1, 8):
        y = horizon - 28 - 22 * math.sin(x / w * math.pi * 2.3 + 0.6) - 12 * math.sin(x / w * math.pi * 7)
        pts.append((x, y))
    pts.append((w, horizon))
    d.polygon(pts, fill=(18, 38, 66, 255))


# ---------------- Avatar 640×640 ----------------
A = 640
av = gradient(A, A, NAVY1, NAVY2).convert("RGBA")
horizon = 330
glow(av, (A // 2, horizon - 10), 120, (255, 170, 40))
hills(av, horizon, A)
road(av.convert("RGB"), 0, 0, 0, 0)  # no-op, keep API simple
rgb = av.convert("RGB")
road(rgb, A // 2, horizon, A, 300, half_top=5, dashes=8)
d = ImageDraw.Draw(rgb)
t1 = font("Poppins-Bold.ttf", 66)
for txt, y in (("AVTOMOBIL", 118), ("YO'LLARI", 186)):
    w = d.textlength(txt, font=t1)
    d.text(((A - w) / 2, y), txt, font=t1, fill=WHITE)
uf = font("Poppins-Bold.ttf", 34)
uw = d.textlength("UZ", font=uf)
d.rounded_rectangle([(A - uw) / 2 - 22, 272, (A + uw) / 2 + 22, 318], radius=23, fill=YEL)
d.text(((A - uw) / 2, 272), "UZ", font=uf, fill=NAVY1)
rgb.save("/home/claude/design/avatar.png")

# ---------------- Birinchi post rasmi 1280×720 ----------------
W, H = 1280, 720
cv = gradient(W, H, NAVY1, NAVY2).convert("RGBA")
hz = 400
glow(cv, (980, hz - 20), 170, (255, 170, 40))
cvr = cv.convert("RGB")
hills(cvr, hz, W)
road(cvr, 980, hz, H, 420, half_top=6, dashes=9)
# chap tomonda matn uchun yarim shaffof panel
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
od.rounded_rectangle([50, 50, 740, 670], radius=28, fill=(8, 16, 30, 215))
cvr = Image.alpha_composite(cvr.convert("RGBA"), ov).convert("RGB")
d = ImageDraw.Draw(cvr)

bf = font("Poppins-Bold.ttf", 22)
bw = d.textlength("QAYTA ISHGA TUSHDI", font=bf)
d.rounded_rectangle([90, 92, 90 + bw + 44, 136], radius=22, fill=YEL)
d.text((112, 98), "QAYTA ISHGA TUSHDI", font=bf, fill=NAVY1)
d.text((88, 156), "KANAL YANGI", font=font("Poppins-Bold.ttf", 66), fill=WHITE)
d.text((88, 230), "FORMATDA", font=font("Poppins-Bold.ttf", 66), fill=YEL)
d.text((90, 318), "Avtomobil yo'llari · Ko'priklar · Tunnellar", font=font("Poppins-Medium.ttf", 26), fill=MUTED)

rows = [("3", "har kuni 3 ta post — 13:00 · 19:00 · 22:00"),
        ("N", "GOST va ShNQ normativlari"),
        ("K", "karyer yo'llari · geodeziya · AutoCAD"),
        ("T", "har yakshanba 19:00 — 10 ta test")]
fr = font("Poppins-Regular.ttf", 27)
fb = font("Poppins-Bold.ttf", 24)
y = 392
for icon, txt in rows:
    d.ellipse([92, y + 2, 132, y + 42], fill=YEL)
    iw = d.textlength(icon, font=fb)
    d.text((112 - iw / 2, y + 6), icon, font=fb, fill=NAVY1)
    d.text((150, y + 4), txt, font=fr, fill=WHITE)
    y += 58
d.text((92, 622), "@yol_muhandis  ·  Avtomobil Yo'llari UZ", font=font("Poppins-Bold.ttf", 26), fill=YEL)
cvr.save("/home/claude/design/2026-11-26_1300.png")
print("ok")
