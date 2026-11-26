from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random

F = "/usr/share/fonts/truetype/google-fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)

NAVY1, NAVY2 = (7, 15, 30), (22, 48, 88)
ASPH = (38, 43, 52)
YEL = (255, 196, 0)
WHITE = (245, 247, 250)
MUTED = (165, 180, 202)
W, H = 1280, 720


def gradient(w, h, c1, c2):
    im = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im


im = gradient(W, H, NAVY1, NAVY2).convert("RGBA")

# yulduzlar
rnd = random.Random(7)
st = ImageDraw.Draw(im)
for _ in range(140):
    x, y = rnd.randint(0, W), rnd.randint(0, 330)
    r = rnd.choice([1, 1, 1, 2])
    a = rnd.randint(90, 220)
    st.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, a))

# ufqdagi nur
HZ = 400
g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(g).ellipse([860 - 260, HZ - 170, 860 + 260, HZ + 90], fill=(255, 160, 40, 190))
im.alpha_composite(g.filter(ImageFilter.GaussianBlur(90)))

d = ImageDraw.Draw(im)
# tog'lar (ikki qatlam)
for col, amp, ph, off in (((16, 34, 62, 255), 46, 0.4, 34), ((11, 24, 44, 255), 26, 1.9, 8)):
    pts = [(0, HZ)]
    for x in range(0, W + 1, 6):
        pts.append((x, HZ - off - amp * (0.6 + 0.4 * math.sin(x / W * math.pi * 3.1 + ph)) * abs(math.sin(x / W * math.pi * 1.7 + ph))))
    pts.append((W, HZ))
    d.polygon(pts, fill=col)
d.rectangle([0, HZ, W, H], fill=(10, 20, 36, 255))

# yo'l (perspektiva)
cx, top, bot = 860, 6, 560
d.polygon([(cx - top, HZ), (cx + top, HZ), (cx + bot, H), (cx - bot, H)], fill=ASPH)
for s in (-1, 1):
    d.line([(cx + s * top * 0.7, HZ), (cx + s * bot * 0.92, H)], fill=WHITE, width=7)
n = 10
for i in range(n):
    t0, t1 = (i / n) ** 2.1, ((i + 0.5) / n) ** 2.1
    y0, y1 = HZ + (H - HZ) * t0, HZ + (H - HZ) * t1
    w0, w1 = 1 + 18 * t0, 1 + 18 * t1
    d.polygon([(cx - w0, y0), (cx + w0, y0), (cx + w1, y1), (cx - w1, y1)], fill=YEL)
# katafotlar (yo'l chetidagi nurqaytargichlar)
for i in range(1, 9):
    t = (i / 9) ** 2.1
    y = HZ + (H - HZ) * t
    for s in (-1, 1):
        x = cx + s * (top + (bot - top) * t) * 1.02
        r = 1.5 + 6 * t
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 120, 60) if s < 0 else (255, 230, 150))

# chap tomonda qorong'i gradient — matn o'qilishi uchun
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
for x in range(0, 820):
    a = int(235 * (1 - (x / 820) ** 1.8))
    sd.line([(x, 0), (x, H)], fill=(6, 12, 24, a))
im.alpha_composite(sh)
d = ImageDraw.Draw(im)

X = 78
d.text((X, 70), "YO'L MUHANDISLARI UCHUN", font=font("Poppins-Medium.ttf", 24), fill=YEL)
d.line([(X, 112), (X + 70, 112)], fill=YEL, width=4)
d.text((X - 4, 128), "AVTOMOBIL", font=font("Poppins-Bold.ttf", 84), fill=WHITE)
d.text((X - 4, 214), "YO'LLARI", font=font("Poppins-Bold.ttf", 84), fill=WHITE)
uf = font("Poppins-Bold.ttf", 46)
yw = d.textlength("YO'LLARI", font=font("Poppins-Bold.ttf", 84))
d.rounded_rectangle([X + yw + 12, 236, X + yw + 12 + d.textlength("UZ", font=uf) + 36, 300], radius=16, fill=YEL)
d.text((X + yw + 30, 238), "UZ", font=uf, fill=NAVY1)
d.text((X, 322), "Loyihalash · Qurish · Normativlar", font=font("Poppins-Regular.ttf", 30), fill=MUTED)

chips = ["GOST · ShNQ", "Ko'priklar", "Karyer yo'llari", "Geodeziya", "AutoCAD · Civil 3D", "Haftalik test"]
cf = font("Poppins-Medium.ttf", 23)
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)
x, y, boxes = X, 400, []
for c in chips:
    w = d.textlength(c, font=cf) + 40
    if x + w > 740:
        x, y = X, y + 62
    ld.rounded_rectangle([x, y, x + w, y + 46], radius=23, fill=(255, 255, 255, 22), outline=(255, 196, 0, 255), width=2)
    boxes.append((x, y, c))
    x += w + 14
im.alpha_composite(layer)
d = ImageDraw.Draw(im)
for x, y, c in boxes:
    d.text((x + 20, y + 8), c, font=cf, fill=WHITE)

d.rounded_rectangle([X, 590, X + 330, 650], radius=30, fill=YEL)
d.text((X + 28, 600), "@yol_muhandis", font=font("Poppins-Bold.ttf", 32), fill=NAVY1)
d.text((X + 352, 606), "obuna bo'ling  »", font=font("Poppins-Medium.ttf", 26), fill=WHITE)

im.convert("RGB").save("/home/claude/design/2026-11-26_1300.png")
print("ok")
