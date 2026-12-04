"""Animatsion videolar uçun umumiy dizayn to'plami (1080x1350, 30 fps).
Hammasi kod bilan çiziladi, musiqa ham kod bilan sintez qilinadi — litsenziya muammosi yo'q."""
import math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, S, FPS = 1080, 1350, 2, 30
F = "/usr/share/fonts/opentype/inter/"
_fc = {}
def font(w, sz):
    k = (w, sz)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + f"Inter-{w}.otf", int(sz * S))
    return _fc[k]

# ranglar
INK = (8, 14, 26); NAVY = (12, 22, 38); CARD = (20, 33, 54); LINE = (44, 62, 90)
WHITE = (242, 246, 252); MUTED = (148, 164, 188); Y = (255, 190, 30); ORANGE = (255, 128, 50)
GREEN = (60, 205, 130); RED = (240, 84, 84); BLUE = (70, 165, 255); CYAN = (60, 220, 230)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def inout(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = clamp(x); c = 1.6
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def mix(c1, c2, t): t = clamp(t); return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
def P(x, y): return (x * S, y * S)
def B(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
def fin(t, t0, d=0.6): return ease((t - t0) / d)

def text(dr, xy, s, size, col, anchor="la", a=1.0, w="Bold", bg=NAVY):
    if a <= 0.01: return
    dr.text(P(*xy), s, font=font(w, size), fill=mix(bg, col, a), anchor=anchor)

def tw(dr, s, size, w="Bold"): return dr.textlength(s, font=font(w, size)) / S

def rrect(dr, box, r, fill=None, outline=None, width=0, a=1.0, bg=NAVY):
    if a <= 0.02: return
    dr.rounded_rectangle(B(*box), int(r * S), fill=mix(bg, fill, a) if fill else None,
                         outline=mix(bg, outline, a) if outline else None, width=int(width * S))

def line(dr, pts, col, w, a=1.0, bg=NAVY):
    if a <= 0.02: return
    dr.line([P(*p) for p in pts], fill=mix(bg, col, a), width=int(w * S), joint="curve")

def draw_path(dr, pts, prog, col, w, a=1.0):
    """yo'lni boshidan prog (0..1) gacha çizadi"""
    if prog <= 0: return
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(L) * clamp(prog); out = [pts[0]]
    for i, l in enumerate(L):
        if tot >= l: out.append(pts[i + 1]); tot -= l
        else:
            f = tot / l if l else 0
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); break
    if len(out) > 1: line(dr, out, col, w, a)

def chip(dr, x, y, s, col, a=1.0, size=26, fg=INK):
    w_ = tw(dr, s, size) + 44
    rrect(dr, (x, y, x + w_, y + size + 26), (size + 26) / 2, fill=col, a=a)
    text(dr, (x + 22, y + (size + 26) / 2), s, size, fg, "lm", a, bg=col if a >= 1 else NAVY)
    return w_

def dim(dr, x0, x1, y, label, col, a=1.0, size=30, up=True):
    """o'lçam çizigi strelkalar bilan"""
    if a <= 0: return
    line(dr, [(x0, y), (x1, y)], col, 3, a)
    for x, d in ((x0, 1), (x1, -1)):
        line(dr, [(x, y - 16), (x, y + 16)], col, 3, a)
        dr.polygon([P(x, y), P(x + 18 * d, y - 9), P(x + 18 * d, y + 9)], fill=mix(NAVY, col, a))
    text(dr, ((x0 + x1) / 2, y - 26 if up else y + 30), label, size, col, "mm", a)

def vdim(dr, x, y0, y1, label, col, a=1.0, size=30, right=True):
    if a <= 0: return
    line(dr, [(x, y0), (x, y1)], col, 3, a)
    for y, d in ((y0, 1), (y1, -1)):
        line(dr, [(x - 16, y), (x + 16, y)], col, 3, a)
        dr.polygon([P(x, y), P(x - 9, y + 18 * d), P(x + 9, y + 18 * d)], fill=mix(NAVY, col, a))
    text(dr, (x + 24 if right else x - 24, (y0 + y1) / 2), label, size, col, "lm" if right else "rm", a)

def counter(t, t0, d, v0, v1): return v0 + (v1 - v0) * ease((t - t0) / d)

# ---------------- fon ----------------
def _bg(accent):
    big = Image.new("RGB", (W * S + 400 * S, H * S + 400 * S), INK)
    d = ImageDraw.Draw(big)
    hh = big.size[1]
    for y in range(0, hh, 4 * S):
        d.rectangle([0, y, big.size[0], y + 4 * S], fill=mix(INK, NAVY, y / hh))
    glow = Image.new("RGB", big.size, (0, 0, 0)); g = ImageDraw.Draw(glow)
    for (cx, cy, r, c) in ((260, 300, 520, accent), (1150, 1250, 600, BLUE)):
        g.ellipse(B(cx - r, cy - r, cx + r, cy + r), fill=tuple(int(v * 0.16) for v in c))
    glow = glow.filter(ImageFilter.GaussianBlur(160 * S))
    big = Image.fromarray(np.clip(np.asarray(big, np.int16) + np.asarray(glow, np.int16), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(big)
    for x in range(0, big.size[0], 60 * S): d.line([x, 0, x, hh], fill=mix(INK, LINE, 0.25), width=S)
    for y in range(0, hh, 60 * S): d.line([0, y, big.size[0], y], fill=mix(INK, LINE, 0.25), width=S)
    return big

class Video:
    def __init__(self, scenes, accent=Y, brand="AVTOMOBIL YÖLLARI UZ", handle="@yol_muhandis"):
        self.scenes = scenes                      # [(dur, fn), ...]
        self.starts = np.cumsum([0] + [d for d, _ in scenes])
        self.dur = float(self.starts[-1]); self.accent = accent
        self.bg = _bg(accent); self.brand, self.handle = brand, handle

    def frame(self, tt):
        ox = int((math.sin(tt * 0.15) * 0.5 + 0.5) * 200 * S); oy = int((math.cos(tt * 0.11) * 0.5 + 0.5) * 200 * S)
        im = self.bg.crop((ox, oy, ox + W * S, oy + H * S))
        i = int(np.searchsorted(self.starts, tt, side="right") - 1); i = min(i, len(self.scenes) - 1)
        t0, dur = self.starts[i], self.scenes[i][0]; t = tt - t0
        layer = im.copy(); dr = ImageDraw.Draw(layer)
        self.scenes[i][1](dr, t, dur)
        # öçiş (sahna oxirida) — keyingi sahna yangi fonda boshlanadi
        out = 1 - inout((t - (dur - 0.45)) / 0.45) if i < len(self.scenes) - 1 else 1
        inn = inout(t / 0.45) if i > 0 else 1
        a = clamp(min(out, inn))
        im = Image.blend(im, layer, a) if a < 1 else layer
        d = ImageDraw.Draw(im)
        text(d, (60, 70), self.brand, 24, self.accent, "lm", 1, "Black", INK)
        text(d, (W - 60, 70), self.handle, 24, MUTED, "rm", 1, "SemiBold", INK)
        # progress
        d.rectangle(B(60, H - 46, W - 60, H - 42), fill=mix(INK, LINE, 0.8))
        d.rectangle(B(60, H - 46, 60 + (W - 120) * tt / self.dur, H - 42), fill=self.accent)
        return im.resize((W, H), Image.LANCZOS)

    def render(self, out):
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                              "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for f in range(int(self.dur * FPS)):
            p.stdin.write(self.frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()

    def main(self):
        out = sys.argv[1]
        if len(sys.argv) > 2:
            self.frame(float(sys.argv[2])).save(out); return
        self.render(out); print("video", out, self.dur)

# ---------------- musiqa ----------------
def music(dur, out, prog=((57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)), bar=4.0, seed=1):
    """yumşoq kinematografik pad + past bas + sekin puls. prog — MIDI akkordlar"""
    sr = 44100; n = int((dur + 1) * sr); t = np.arange(n) / sr
    y = np.zeros(n)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    rng = np.random.default_rng(seed)
    for k in range(int(dur / bar) + 2):
        ch = prog[k % len(prog)]; s0 = int(k * bar * sr); s1 = min(n, int((k + 1) * bar * sr + 1.5 * sr))
        if s0 >= n: break
        tt = t[s0:s1] - t[s0]
        env = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - bar) / 0.6)
        for m in ch:
            for det in (-0.08, 0.0, 0.08):
                f = hz(m + 12) * 2 ** (det / 12)
                y[s0:s1] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        fb = hz(ch[0] - 12)
        y[s0:s1] += 0.16 * env * np.sin(2 * np.pi * fb * tt)
        for b in range(int(bar)):                       # puls (har zarba)
            p0 = s0 + int(b * sr)
            if p0 >= n: break
            pt = np.arange(min(int(0.5 * sr), n - p0)) / sr
            y[p0:p0 + len(pt)] += 0.10 * np.exp(-pt / 0.12) * np.sin(2 * np.pi * (55 * np.exp(-pt / 0.08) + 45) * pt)
        # yuqori «uçqun» notalar
        for j in range(2):
            p0 = s0 + int(rng.uniform(0.5, bar - 0.5) * sr)
            if p0 >= n: continue
            pt = np.arange(min(int(2.5 * sr), n - p0)) / sr
            y[p0:p0 + len(pt)] += 0.03 * np.exp(-pt / 0.9) * np.sin(2 * np.pi * hz(ch[j % 3] + 24) * pt)
    # oddiy reverb (kecikish)
    for dly, g in ((0.11, 0.35), (0.23, 0.25), (0.37, 0.18)):
        d = int(dly * sr); y[d:] += g * y[:-d]
    fade = np.minimum(1, t / 1.5) * np.minimum(1, (dur - t).clip(0) / 2.0)
    y = y * fade; y = y / (np.abs(y).max() + 1e-9) * 0.6
    st = np.stack([y, np.roll(y, 300)], 1)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())

def mux(video, wav, out, voice=None, lead=0.3):
    if voice:
        fc = f"[1:a]volume=0.22[m];[2:a]adelay={int(lead*1000)}|{int(lead*1000)},loudnorm=I=-15:TP=-1.5[v];[m][v]amix=inputs=2:duration=first:normalize=0[a]"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-i", voice, "-filter_complex", fc]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-filter_complex", "[1:a]loudnorm=I=-18:TP=-2[a]"]
    cmd += ["-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
