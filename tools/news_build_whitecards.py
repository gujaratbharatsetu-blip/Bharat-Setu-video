#!/usr/bin/env python3
# BHARAT SETU - Kagvadar peacock story renderer. Usage: build.py 916|169 part(A|C) [still_times...]
import sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FMT, PART = sys.argv[1], sys.argv[2]
STILLS = [float(x) for x in sys.argv[3:]]
V = FMT == "916"
W, H = (1080, 1920) if V else (1920, 1080)
FPS = 30
K = "/home/claude/dhoraji/"
REPO = "/home/claude/bharat-setu-video/"
F900, F700, H700, H600 = [K + "fonts/" + f for f in ["NotoGuj900.ttf", "NotoGuj700.ttf", "Hind700.ttf", "Hind600.ttf"]]
RED = (215, 25, 32); NAVY = (16, 36, 94); YEL = (255, 214, 0); WHITE = (255, 255, 255); SAFF = (255, 140, 0)

def font(p, s): return ImageFont.truetype(p, s)

# ---------- sprite helpers (RGBA PIL -> numpy) ----------
def text_img(txt, fp, size, fill, stroke=0, sfill=(0, 0, 0)):
    f = font(fp, size)
    b = f.getbbox(txt, stroke_width=stroke)
    im = Image.new("RGBA", (b[2] - b[0] + 8, b[3] - b[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - b[0], 4 - b[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return im

def pill(txt, fp, size, bg, fg, padx=22, pady=12, r=10):
    t = text_img(txt, fp, size, fg)
    im = Image.new("RGBA", (t.width + 2 * padx, t.height + 2 * pady), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=bg)
    im.alpha_composite(t, (padx, pady)); return im

def shadow(im, rad=14, off=6, op=110):
    a = im.split()[3].point(lambda v: op if v > 0 else 0)
    sh = Image.new("RGBA", (im.width + 4 * rad, im.height + 4 * rad), (0, 0, 0, 0))
    blk = Image.new("RGBA", im.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (2 * rad, 2 * rad + off)); sh = sh.filter(ImageFilter.GaussianBlur(rad))
    sh.alpha_composite(im, (2 * rad, 2 * rad)); return sh

def hstack(ims, gap=0):
    w = sum(i.width for i in ims) + gap * (len(ims) - 1); h = max(i.height for i in ims)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
    for i in ims: out.alpha_composite(i, (x, (h - i.height) // 2)); x += i.width + gap
    return out

def np_rgba(im): return np.array(im.convert("RGBA"))

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def back(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

class Spr:
    def __init__(s, im, x, y, t0, t1, anim="fade", dur=0.35, anchor="tl"):
        s.a = np_rgba(im) if isinstance(im, Image.Image) else im
        h, w = s.a.shape[:2]
        if anchor == "c": x, y = x - w // 2, y - h // 2
        if anchor == "tc": x = x - w // 2
        if anchor == "bc": x, y = x - w // 2, y - h
        s.x, s.y, s.t0, s.t1, s.anim, s.dur = int(x), int(y), t0, t1, anim, dur
        s.cache = {}

    def draw(s, fr, t):
        if t < s.t0 or t > s.t1: return
        pin = (t - s.t0) / s.dur; pout = (s.t1 - t) / 0.25
        op = min(1.0, ease(pin), ease(pout)) if s.anim != "none" else 1.0
        a = s.a; dx = dy = 0
        if s.anim == "up": dy = int(60 * (1 - ease(pin)))
        elif s.anim == "left": dx = int(-120 * (1 - ease(pin)))
        elif s.anim == "right": dx = int(120 * (1 - ease(pin)))
        elif s.anim in ("pop", "stamp"):
            k = back(pin) if s.anim == "pop" else (1 + 0.8 * (1 - ease(pin)))
            k = max(0.05, k)
            if abs(k - 1) > 0.01:
                key = round(k, 2)
                if key not in s.cache: s.cache[key] = cv2.resize(s.a, None, fx=key, fy=key, interpolation=cv2.INTER_LINEAR)
                a = s.cache[key]
                dx = (s.a.shape[1] - a.shape[1]) // 2; dy = (s.a.shape[0] - a.shape[0]) // 2
        blit(fr, a, s.x + dx, s.y + dy, op)

def blit(fr, a, x, y, op=1.0):
    h, w = a.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1: return
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x]
    al = sub[:, :, 3:4].astype(np.float32) * (op / 255.0)
    rgb = sub[:, :, 2::-1].astype(np.float32)  # RGBA->BGR
    roi = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (roi * (1 - al) + rgb * al).astype(np.uint8)

# ---------- media sources ----------
def cover(img, w, h):
    ih, iw = img.shape[:2]; k = max(w / iw, h / ih)
    r = cv2.resize(img, (int(iw * k + 1), int(ih * k + 1)), interpolation=cv2.INTER_AREA)
    y = (r.shape[0] - h) // 2; x = (r.shape[1] - w) // 2
    return r[y:y + h, x:x + w]

def blurbg(img):
    small = cover(img, W // 4, H // 4)
    small = cv2.GaussianBlur(small, (0, 0), 6)
    small = (small.astype(np.float32) * 0.45).astype(np.uint8)
    return cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)

BAND_Y = 560  # 9:16 media band top
def compose(img, zoom=1.0):
    """place a source frame on the canvas"""
    ih, iw = img.shape[:2]
    portrait = ih > iw
    if V and portrait or (not V and not portrait):
        out = cover(img, W, H)
        if zoom != 1.0: out = zoomc(out, zoom)
        return out
    bg = blurbg(img)
    if V:
        fh = int(W * ih / iw); fg = cv2.resize(img, (W, fh), interpolation=cv2.INTER_AREA)
        if zoom != 1.0: fg = zoomc(fg, zoom)
        bg[BAND_Y:BAND_Y + fh] = fg
    else:
        fw = int(H * iw / ih); fg = cv2.resize(img, (fw, H), interpolation=cv2.INTER_AREA)
        if zoom != 1.0: fg = zoomc(fg, zoom)
        x = (W - fw) // 2; bg[:, x:x + fw] = fg
    return bg

def zoomc(img, z):
    h, w = img.shape[:2]
    M = np.float32([[z, 0, w / 2 * (1 - z)], [0, z, h / 2 * (1 - z)]])
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR)

def load_photo(p):
    im = cv2.imread(p)
    return im[:int(im.shape[0] * 0.885)]  # drop the camera info strip

def grab(f, t):
    c = cv2.VideoCapture(K + "src/" + f); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, im = c.read(); return im
PH = {1: grab("d1.mp4", 4.0), 2: grab("d2.mp4", 8.0), 5: grab("d3.mp4", 30.0)}

class Vid:
    def __init__(s, path, off):
        s.cap = cv2.VideoCapture(path); s.fps = s.cap.get(cv2.CAP_PROP_FPS) or 30
        s.off = off; s.cap.set(cv2.CAP_PROP_POS_MSEC, off * 1000); s.idx = -1; s.last = None
    def at(s, lt):
        want = int(lt * s.fps)
        while s.idx < want:
            ok, f = s.cap.read()
            if not ok: break
            s.idx += 1; s.last = f
        return s.last

class Shot:
    def __init__(s, t0, t1, kind, src, off=0.0, z0=1.0, z1=1.12):
        s.t0, s.t1, s.kind, s.src, s.off, s.z0, s.z1 = t0, t1, kind, src, off, z0, z1
        s.v = None; s.bgc = None
    def frame(s, t):
        lt = t - s.t0; p = lt / max(0.01, s.t1 - s.t0); z = s.z0 + (s.z1 - s.z0) * p
        if s.kind == "photo":
            return compose(PH[s.src], z)
        if s.kind == "vid":
            if s.v is None: s.v = Vid(K + "src/" + s.src, s.off)
            return compose(s.v.at(lt), 1.0 + 0.04 * p)
        if s.kind == "card":  # blurred photo backdrop for graphic cards
            if s.bgc is None: s.bgc = blurbg(PH[s.src])
            return s.bgc.copy()

# ---------- graphics builders ----------
LOGO = Image.open(REPO + "assets/brand/bharat_setu_logo.png")
def logo_spr(t0, t1):
    lw = 250 if V else 230
    im = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
    return Spr(im, W - lw - 26, 22, t0, t1, "none")

def chips(t0, t1):
    a = pill("ધોરાજી", H700, 40 if V else 34, RED, WHITE, 18, 8, 6)
    b = pill("જિ. રાજકોટ", H600, 34 if V else 30, NAVY, WHITE, 16, 7, 6)
    im = Image.new("RGBA", (max(a.width, b.width), a.height + b.height + 10), (0, 0, 0, 0))
    im.alpha_composite(a, (0, 0)); im.alpha_composite(b, (0, a.height + 10))
    return Spr(im, 30, 40, t0, t1, "none")

def bar(tag, txt, t0, t1, anim="left"):
    s = 44 if V else 38
    a = pill(tag, H700, s, RED, WHITE, 18, 10, 0); b = pill(txt, H600, s, NAVY, WHITE, 20, 10, 0)
    b = b.resize((b.width, a.height)) if b.height != a.height else b
    im = hstack([a, b])
    if im.width > W - 40: im = im.resize((W - 40, int(im.height * (W - 40) / im.width)), Image.LANCZOS)
    y = 1660 if V else 950
    return Spr(im, 20, y, t0, t1, anim)

TICK = "ભારત સેતુ ન્યૂઝ  |  ધોરાજી નગરપાલિકામાં કચરાના નિકાલના નામે ₹32 લાખના ખર્ચ પર કથિત ગેરરીતિનો આક્ષેપ  |  આક્ષેપ: 8,000 ટન કચરો ફક્ત કાગળ પર?  |  વિજિલન્સ તપાસ અને કચરાના વજનની માંગ  |  નગરપાલિકાનો પક્ષ જાણવા મળ્યો નથી  |  "
class Ticker:
    def __init__(s):
        th = 62 if V else 48; s.th = th
        t = text_img(TICK, H600, int(th * 0.55), (20, 20, 20))
        strip = Image.new("RGBA", (t.width, th), SAFF + (255,)); strip.alpha_composite(t, (0, (th - t.height) // 2))
        s.strip = np.array(strip)[:, :, 2::-1].copy(); s.sw = strip.width
        tag = pill("ભારત સેતુ", H700, int(th * 0.55), RED, WHITE, 14, (th - text_img("ભ", H700, int(th * 0.55), WHITE).height) // 2, 0)
        s.tag = np_rgba(tag.resize((tag.width, th)))
    def draw(s, fr, t):
        y = H - s.th; off = int(t * 110) % s.sw
        row = np.concatenate([s.strip, s.strip], axis=1)[:, off:off + W]
        fr[y:y + s.th, :row.shape[1]] = row
        blit(fr, s.tag, 0, y)

def headline(l1, l2, t0, t1):
    s1, s2 = (74, 74) if V else (70, 66)
    a = text_img(l1, F900, s1, WHITE, 3, (0, 0, 0)); b = text_img(l2, F900, s2, YEL, 3, (0, 0, 0))
    gap = 18; w = max(a.width, b.width)
    if w > W - 60:
        k = (W - 60) / w; a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS); b = b.resize((int(b.width * k), int(b.height * k)), Image.LANCZOS)
    im = Image.new("RGBA", (W, a.height + b.height + gap + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, im.height], fill=(0, 0, 0, 150))
    im.alpha_composite(a, ((W - a.width) // 2, 24)); im.alpha_composite(b, ((W - b.width) // 2, 24 + a.height + gap))
    y = 1240 if V else 735
    return [Spr(im.crop((0, 0, W, 24 + a.height + gap // 2)), 0, y, t0, t1, "up"),
            Spr(im.crop((0, 24 + a.height + gap // 2, W, im.height)), 0, y + 24 + a.height + gap // 2, t0 + 0.35, t1, "up")]

def card_base(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=WHITE); d.rectangle([0, 0, w, 12], fill=RED)
    return im, d

MAP = Image.open(REPO + "assets/graphics/gujarat_map_navy.png").convert("RGBA")
def map_card():
    cw, ch = (960, 1060) if V else (1400, 720)
    im, d = card_base(cw, ch)
    mw = 840 if V else 700
    m = MAP.resize((mw, int(MAP.height * mw / MAP.width)), Image.LANCZOS)
    mx, my = (60, 60) if V else (50, 40)
    im.alpha_composite(m, (mx, my))
    k = mw / MAP.width; px, py = mx + int(513 * k), my + int(724 * k)
    lab1 = text_img("ધોરાજી", F900, 64 if V else 70, RED)
    lab2 = text_img("નગરપાલિકા, જિલ્લો રાજકોટ", H600, 40 if V else 40, NAVY)
    if V:
        y = my + m.height + 10
        im.alpha_composite(lab1, ((cw - lab1.width) // 2, y)); im.alpha_composite(lab2, ((cw - lab2.width) // 2, y + lab1.height + 6))
    else:
        x = mx + mw + 30; im.alpha_composite(lab1, (x, 250)); im.alpha_composite(lab2, (x, 250 + lab1.height + 14))
        d.rectangle([x, 270 + lab1.height + lab2.height + 30, x + 380, 276 + lab1.height + lab2.height + 30], fill=RED)
    return im, (px, py)

def pin_img(r):
    im = Image.new("RGBA", (r * 2 + 4, r * 2 + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([2, 2, 2 * r + 2, 2 * r + 2], fill=WHITE); d.ellipse([7, 7, 2 * r - 3, 2 * r - 3], fill=RED)
    d.ellipse([r - 5, r - 5, r + 9, r + 9], fill=WHITE); return im

class MapCard:
    def __init__(s, t0, t1):
        s.t0, s.t1 = t0, t1
        im, (px, py) = map_card(); s.card = Spr(shadow(im), 0, 0, t0, t1, "pop", 0.45)
        s.cx = (W - s.card.a.shape[1]) // 2; s.cy = (H - s.card.a.shape[0]) // 2 - (60 if V else 20)
        s.card.x, s.card.y = s.cx, s.cy
        s.pin = np_rgba(pin_img(18)); s.px, s.py = s.cx + 28 + px, s.cy + 28 + py
        tag = pill("ધોરાજી", H700, 30, RED, WHITE, 12, 6, 8); s.tag = Spr(tag, s.px + 26, s.py - 22, t0 + 0.9, t1, "right")
    def draw(s, fr, t):
        if not (s.t0 <= t <= s.t1): return
        s.card.draw(fr, t)
        if t > s.t0 + 0.6:
            ph = (t - s.t0 - 0.6) % 1.2; r = int(20 + 60 * ph / 1.2); op = max(0, 1 - ph / 1.2) * min(1, (s.t1 - t) / 0.25)
            ring = np.zeros((2 * r + 6, 2 * r + 6, 4), np.uint8); cv2.circle(ring, (r + 3, r + 3), r, (RED[0], RED[1], RED[2], 255), 5, cv2.LINE_AA)
            blit(fr, ring, s.px - r - 3, s.py - r - 3, op)
            blit(fr, s.pin, s.px - 20, s.py - 20, min(1, (t - s.t0 - 0.6) / 0.2, (s.t1 - t) / 0.25))
        s.tag.draw(fr, t)

def feather(sz):
    im = Image.new("RGBA", (sz, int(sz * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w, h = im.size
    d.line([w // 2, h * 0.55, w // 2, h - 2], fill=(120, 90, 40), width=max(3, sz // 18))
    d.ellipse([w * 0.08, 0, w * 0.92, h * 0.72], fill=(34, 139, 70))
    d.ellipse([w * 0.22, h * 0.12, w * 0.78, h * 0.58], fill=(212, 175, 55))
    d.ellipse([w * 0.3, h * 0.18, w * 0.7, h * 0.5], fill=(0, 105, 180))
    d.ellipse([w * 0.4, h * 0.25, w * 0.6, h * 0.42], fill=(10, 30, 70))
    return im

def number_card(t0, t1):
    cw, ch = (960, 900) if V else (1300, 640)
    im, d = card_base(cw, ch); sp = []
    tt = text_img("ભટવદર… કાગવદર… હજુ ક્યાં સુધી?", H700, 44 if V else 46, NAVY); im.alpha_composite(tt, ((cw - tt.width) // 2, 40))
    boxes = []
    for big, sm in [("૪", "મહિના"), ("૪", "મોરના મોત")]:
        b = Image.new("RGBA", (360 if V else 420, 300), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([0, 0, b.width - 1, b.height - 1], 22, fill=NAVY if sm == "મહિના" else RED)
        g = text_img(big, F900, 170, WHITE); b.alpha_composite(g, ((b.width - g.width) // 2, 10))
        s_ = text_img(sm, H700, 50, WHITE); b.alpha_composite(s_, ((b.width - s_.width) // 2, 220)); boxes.append(b)
    card = shadow(im); x0 = (W - card.width) // 2; y0 = (H - card.height) // 2 - (60 if V else 20)
    sp.append(Spr(card, x0, y0, t0, t1, "pop", 0.4))
    eq = text_img("=", F900, 120, NAVY)
    bw = boxes[0].width; gap = 50 if V else 90; tot = 2 * bw + gap
    bx = x0 + 28 + (cw - tot) // 2; by = y0 + 28 + 130
    sp.append(Spr(boxes[0], bx, by, t0 + 0.3, t1, "pop", 0.35)); sp.append(Spr(eq, bx + bw + gap // 2 - eq.width // 2, by + 80, t0 + 0.55, t1, "fade"))
    sp.append(Spr(boxes[1], bx + bw + gap, by, t0 + 0.7, t1, "pop", 0.35))
    fs = feather(90 if V else 70); fy = by + 340
    for i in range(4):
        sp.append(Spr(fs, x0 + 28 + cw // 2 + (i - 2) * (fs.width + 60) + 30, fy, t0 + 1.0 + 0.25 * i, t1, "pop", 0.3))
    return sp, [t0, t0 + 0.3, t0 + 0.7] + [t0 + 1.0 + 0.25 * i for i in range(4)]

def route_card(t0, t1, title="", subt="", A="", B=""):
    cw, ch = (960, 620) if V else (1300, 560)
    im, d = card_base(cw, ch)
    tt = text_img(title, F900, 60 if V else 66, NAVY); im.alpha_composite(tt, ((cw - tt.width) // 2, 50))
    sub = text_img(subt, H600, 40, (90, 90, 90)); im.alpha_composite(sub, ((cw - sub.width) // 2, 60 + tt.height + 6))
    y = 380 if V else 360; xa, xb = 170, cw - 170
    for i in range(xa + 40, xb - 40, 34): d.line([i, y, i + 18, y], fill=RED, width=8)
    d.polygon([(xb - 46, y - 22), (xb - 46, y + 22), (xb - 14, y)], fill=RED)
    pn = pin_img(30)
    for x, lab in [(xa, A), (xb, B)]:
        im.alpha_composite(pn, (x - 32, y - 32)); l = text_img(lab, H700, 50, RED if lab == B else NAVY)
        im.alpha_composite(l, (x - l.width // 2, y + 50))
    card = shadow(im); x0 = (W - card.width) // 2; y0 = (H - card.height) // 2 - (80 if V else 20)
    return [Spr(card, x0, y0, t0, t1, "pop", 0.4)]

def info_chip(txt, t0, t1, y=None, big=False):
    im = shadow(pill(txt, H700, (52 if V else 50) if big else (46 if V else 44), NAVY, WHITE, 26, 14, 12), 10, 4, 90)
    if im.width > W - 40: im = im.resize((W - 40, int(im.height * (W - 40) / im.width)), Image.LANCZOS)
    if y is None: y = 1190 if V else 800
    return Spr(im, W // 2, y, t0, t1, "up", anchor="tc")

def stamp(txt, t0, t1):
    t = text_img(txt, F900, 92 if V else 96, RED)
    im = Image.new("RGBA", (t.width + 60, t.height + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, im.width - 5, im.height - 5], 14, outline=RED, width=9, fill=(255, 255, 255, 215))
    im.alpha_composite(t, (30, 25)); im = im.rotate(-8, expand=True, resample=Image.BICUBIC)
    return Spr(im, W // 2, (1300 if V else 560), t0, t1, "stamp", 0.22, anchor="c")

def question_card(l1, l2, t0, t1):
    cw = 960 if V else 1240
    a = text_img(l1, H700, 50 if V else 52, NAVY); b = text_img(l2, H700, 50 if V else 52, NAVY)
    c = pill("💬 કોમેન્ટમાં લખજો" if False else "કોમેન્ટમાં લખજો", H700, 42, RED, WHITE, 26, 10, 22)
    ch = a.height + b.height + c.height + 110
    im = Image.new("RGBA", (cw, ch + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, cw - 1, ch], 30, fill=WHITE); d.polygon([(90, ch - 2), (150, ch - 2), (80, ch + 38)], fill=WHITE)
    y = 34
    for t_ in (a, b): im.alpha_composite(t_, ((cw - t_.width) // 2, y)); y += t_.height + 14
    im.alpha_composite(c, ((cw - c.width) // 2, y + 10))
    im = shadow(im)
    return Spr(im, W // 2, (1150 if V else 560), t0, t1, "pop", 0.45, anchor="tc" if V else "c")

def bite_tag(who, t0, t1):
    a = pill("બાઈટ", H700, 40 if V else 36, RED, WHITE, 16, 8, 0); b = pill(who, H600, 40 if V else 36, WHITE, NAVY, 18, 8, 0)
    im = hstack([a, b.resize((b.width, a.height))])
    return Spr(im, 20, (1580 if V else 870), t0, t1, "left")

def reporter_card(t0, t1):
    a = text_img("અહેવાલ", H700, 40 if V else 38, RED); b = text_img("નયન રાવરાણી", F900, 64 if V else 62, NAVY)
    c = text_img("ભારત સેતુ ન્યૂઝ", H600, 38 if V else 36, (80, 80, 80))
    w = max(a.width, b.width, c.width) + 80; h = a.height + b.height + c.height + 60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=WHITE); d.rectangle([0, 0, 16, h], fill=RED)
    y = 20
    for t_ in (a, b, c): im.alpha_composite(t_, (44, y)); y += t_.height + 6
    return Spr(shadow(im, 10, 4, 90), 10, (1300 if V else 640), t0, t1, "left")


def flag_img(w):
    h = int(w * 0.66); im = Image.new("RGBA", (w + 14, h + int(w * 0.9)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 9, im.height], fill=(110, 80, 40))
    for i, c in enumerate([(255, 153, 51), (255, 255, 255), (19, 136, 8)]): d.rectangle([10, i * h // 3, 10 + w, (i + 1) * h // 3], fill=c)
    r = h // 7; cx, cy = 10 + w // 2, h // 2; d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0, 0, 128), width=max(2, r // 4))
    for k in range(24):
        a = k * math.pi / 12; d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)], fill=(0, 0, 128), width=1)
    return im

def person_card(t0, t1, face, name, role, flag=True):
    R = 300 if V else 260
    ih, iw = face.shape[:2]
    f = Image.fromarray(cv2.cvtColor(face, cv2.COLOR_BGR2RGB)).resize((R, R), Image.LANCZOS)
    m = Image.new("L", (R, R), 0); ImageDraw.Draw(m).ellipse([0, 0, R - 1, R - 1], fill=255)
    a = text_img(name, F900, 62 if V else 60, NAVY); b = text_img(role, H700, 42 if V else 40, RED)
    if V:
        cw, ch = 900, R + a.height + b.height + 120
        im, d = card_base(cw, ch); d.ellipse([(cw - R) // 2 - 8, 32, (cw + R) // 2 + 8, 48 + R], fill=RED)
        im.paste(f, ((cw - R) // 2, 40), m); y = R + 70
        im.alpha_composite(a, ((cw - a.width) // 2, y)); im.alpha_composite(b, ((cw - b.width) // 2, y + a.height + 8))
    else:
        cw, ch = 1100, R + 80
        im, d = card_base(cw, ch); d.ellipse([32, 32, 48 + R, 48 + R], fill=RED); im.paste(f, (40, 40), m)
        x = R + 100; im.alpha_composite(a, (x, ch // 2 - a.height - 4)); im.alpha_composite(b, (x, ch // 2 + 10))
    if flag: fl = flag_img(110); im.alpha_composite(fl, (cw - fl.width - 30, 30))
    card = shadow(im)
    return Spr(card, W // 2, (990 if V else 560), t0, t1, "pop", 0.45, anchor="tc" if V else "c")

def icon_card(t0, t1, line1, line2, phone=True):
    a = text_img(line1, F900, 66 if V else 64, NAVY); b = text_img(line2, H700, 46 if V else 44, RED)
    cw = max(a.width, b.width) + 260; ch = a.height + b.height + 90
    im, d = card_base(cw, ch)
    if phone:
        d.rounded_rectangle([40, 30, 130, ch - 30], 16, fill=NAVY); d.rectangle([50, 50, 120, ch - 55], fill=(90, 160, 230))
        d.polygon([(72, ch // 2 - 22), (72, ch // 2 + 18), (104, ch // 2 - 2)], fill=WHITE)
    im.alpha_composite(a, (170, 36)); im.alpha_composite(b, (170, 46 + a.height))
    return Spr(shadow(im), W // 2, (1150 if V else 580), t0, t1, "pop", 0.4, anchor="tc" if V else "c")

GREEN = (22, 140, 60)
def tick_icon(sz, ok=True):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, sz - 1, sz - 1], fill=GREEN if ok else RED); w = max(3, sz // 8)
    if ok: d.line([(sz * .26, sz * .52), (sz * .44, sz * .70), (sz * .76, sz * .32)], fill=WHITE, width=w, joint="curve")
    else:
        d.line([(sz * .3, sz * .3), (sz * .7, sz * .7)], fill=WHITE, width=w); d.line([(sz * .7, sz * .3), (sz * .3, sz * .7)], fill=WHITE, width=w)
    return im

def list_card(header, hcol, items, ok, t0, t1, item_times, y=None):
    """white card, coloured header strip, items with tick/cross icons; items pop in at item_times"""
    cw = 960 if V else 1100; fs = 46 if V else 44
    rows = [text_img(t, H700, fs, (30, 30, 30)) for t in items]
    hd = text_img(header, F900, 48 if V else 46, WHITE)
    hh = hd.height + 30; rh = max(r.height for r in rows) + 34
    ch = hh + rh * len(rows) + 30
    base = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 22, fill=WHITE)
    d.rounded_rectangle([0, 0, cw - 1, hh + 20], 22, fill=hcol); d.rectangle([0, hh, cw, hh + 20], fill=WHITE)
    base.alpha_composite(hd, (36, 15))
    base = shadow(base, 12, 5, 100); pad = 24
    if y is None: y = (1060 if V else 560)
    x0 = (W - base.width) // 2; y0 = y if V else y - base.height // 2
    out = [Spr(base, x0, y0, t0, t1, "pop", 0.4)]
    ic = tick_icon(54 if V else 50, ok)
    for i, (r, ti) in enumerate(zip(rows, item_times)):
        row = hstack([ic, r], 18)
        ry = y0 + pad + hh + 15 + i * rh
        out.append(Spr(row, x0 + pad + 34, ry, ti, t1, "left", 0.3))
    return out

def calc_card(t0, t1, times):
    cw = 960 if V else 1100
    lab = [("કાગળ પર દાવો", "8,000 ટન"), ("દર (પ્રતિ ટન)", "₹400")]
    hd = text_img("આક્ષેપ મુજબ હિસાબ", F900, 48 if V else 46, WHITE); hh = hd.height + 30
    rh = 110; ch = hh + rh * 2 + 170
    base = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 22, fill=WHITE)
    d.rounded_rectangle([0, 0, cw - 1, hh + 20], 22, fill=NAVY); d.rectangle([0, hh, cw, hh + 20], fill=WHITE)
    base.alpha_composite(hd, (36, 15))
    for i in range(1, 3): d.line([36, hh + 20 + rh * i - 8, cw - 36, hh + 20 + rh * i - 8], fill=(225, 225, 225), width=2)
    d.rectangle([0, ch - 150, cw, ch - 20], fill=(253, 236, 236))
    base = shadow(base, 12, 5, 100); pad = 24
    x0 = (W - base.width) // 2; y0 = (1040 if V else 560 - base.height // 2)
    out = [Spr(base, x0, y0, t0, t1, "pop", 0.4)]
    for i, (a, b) in enumerate(lab):
        ia = text_img(a, H700, 44, (60, 60, 60)); ib = text_img(b, F900, 60, NAVY)
        ry = y0 + pad + hh + 30 + i * rh
        out.append(Spr(ia, x0 + pad + 40, ry + 8, times[i], t1, "left", 0.3))
        out.append(Spr(ib, x0 + pad + cw - 40 - ib.width, ry - 4, times[i], t1, "pop", 0.3))
    ta = text_img("કુલ માંગણી", F900, 50, RED); tb = text_img("₹32 લાખ", F900, 84, RED)
    ry = y0 + pad + ch - 140
    out.append(Spr(ta, x0 + pad + 40, ry + 30, times[2], t1, "left", 0.3))
    out.append(Spr(tb, x0 + pad + cw - 40 - tb.width, ry + 8, times[2], t1, "pop", 0.35))
    return out

def source_card(label, big, t0, t1, col=NAVY):
    a = text_img(label, H700, 42 if V else 40, (90, 90, 90)); b = text_img(big, F900, 66 if V else 64, col)
    w = max(a.width, b.width) + 100; h = a.height + b.height + 60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=WHITE); d.rectangle([0, 0, 14, h], fill=col)
    im.alpha_composite(a, (50, 22)); im.alpha_composite(b, (50, 30 + a.height))
    return Spr(shadow(im, 10, 4, 90), W // 2, (1180 if V else 600), t0, t1, "pop", 0.4, anchor="tc" if V else "c")

# ---------- timeline ----------
SFX = []  # (time, kind)
def S(t, k): SFX.append((t, k))

shots, sprs, specials = [], [], []
if PART == "A":
    DUR = 10.85
    shots = [Shot(0, 3.5, "vid", "d1.mp4", 0.0), Shot(3.5, 7.0, "vid", "d2.mp4", 3.0), Shot(7.0, DUR, "vid", "d1.mp4", 6.5)]
    sprs += headline("8,000 ટન કચરો… ફક્ત કાગળ પર?", "ધોરાજીમાં લાખોનો આક્ષેપ! કેટલા લાખ?", 0.0, DUR)
    sprs += [chips(0, DUR), bar("ધોરાજી", "પૂરો અહેવાલ જુઓ", 0.0, DUR, "none"), logo_spr(0, DUR)]
    S(0.0, "whoosh"); S(0.35, "ding"); S(3.5, "whoosh"); S(7.0, "whoosh")
else:
    B1, B1E = 30.85, 45.51; G2 = 45.76; END = 79.10
    DUR = END
    c1 = lambda v: v - 11.10
    s2 = lambda v: G2 + (v - 42.00)
    face = PH[5][30:270, 296:536]
    shots = [
        Shot(0, 2.3, "card", 1), Shot(2.3, 6.2, "vid", "d1.mp4", 0.0), Shot(6.2, 14.3, "vid", "d3.mp4", 40.0),
        Shot(14.3, 24.25, "card", 2), Shot(24.25, B1, "vid", "d2.mp4", 0.0),
        Shot(B1, B1E, "vid", "d3.mp4", 88.66),
        Shot(G2, s2(50.3), "vid", "d1.mp4", 2.0), Shot(s2(50.3), s2(56.6), "vid", "d2.mp4", 3.0),
        Shot(s2(56.6), s2(62.1), "vid", "d3.mp4", 120.0), Shot(s2(62.1), s2(66.5), "card", 1),
        Shot(s2(66.5), s2(72.4), "vid", "d1.mp4", 4.5), Shot(s2(72.4), END, "vid", "d2.mp4", 5.0),
    ]
    specials.append(MapCard(0.05, 2.3)); S(0.05, "whoosh"); S(0.6, "ding")
    sprs.append(info_chip("કચરાના નિકાલના નામે ₹32 લાખનો ખર્ચ", 2.4, 6.2, big=True)); S(2.4, "whoosh")
    sprs.append(person_card(6.3, 14.2, face, "ધાર્મિક માથુકિયા", "પ્રદેશ પ્રમુખ, ASAP (AAP વિદ્યાર્થી પાંખ)", flag=False)); S(6.3, "whoosh")
    sprs.append(info_chip("કથિત ગેરરીતિનો આક્ષેપ", 11.2, 14.2, y=(875 if V else 820))); S(11.2, "pop")
    sprs += calc_card(14.35, 24.25, [c1(27.6), c1(30.9), c1(33.3)]); S(14.35, "whoosh"); S(c1(27.6), "pop"); S(c1(30.9), "pop"); S(c1(33.3), "ding")
    sprs.append(stamp("કાગળ પર કે સ્થળ પર?", c1(36.0), B1)); S(c1(36.0), "stamp")
    sprs.append(bite_tag("ધાર્મિક માથુકિયા, પ્રદેશ પ્રમુખ, ASAP", B1 + 0.3, B1E)); S(B1 + 0.3, "whoosh")
    sprs += list_card("આક્ષેપ", RED, ["સ્થળ પર આટલો કચરો નથી", "કચરો સળગાવવાની આશંકા"], False, G2 + 0.1, s2(50.3), [s2(42.3), s2(46.6)])
    S(G2 + 0.1, "whoosh"); S(s2(42.3), "pop"); S(s2(46.6), "pop")
    sprs += list_card("માંગ", GREEN, ["વિજિલન્સ તપાસ", "કચરાનું વજન", "જવાબદારો સામે કાર્યવાહી"], True, s2(50.4), s2(56.6), [s2(51.0), s2(53.6), s2(54.9)])
    S(s2(50.4), "whoosh"); S(s2(51.0), "pop"); S(s2(53.6), "pop"); S(s2(54.9), "pop")
    sprs.append(info_chip("પોલીસ / કોર્ટ સમક્ષ પુરાવા રજૂ કરવાની તૈયારી", s2(56.8), s2(62.1))); S(s2(56.8), "whoosh")
    sprs.append(source_card("આક્ષેપો અંગે નગરપાલિકાનો પક્ષ", "જાણવા મળ્યો નથી", s2(62.2), s2(66.5))); S(s2(62.2), "whoosh")
    sprs.append(question_card("કચરાનું વજન થશે,", "કે મામલો ધુમાડામાં ઊડી જશે?", s2(66.6), s2(72.4))); S(s2(66.6), "whoosh")
    sprs.append(reporter_card(s2(72.5), END)); S(s2(72.5), "whoosh")
    sprs += [chips(0, END), logo_spr(0, END), bar("ધોરાજી", "કચરાના નામે ₹32 લાખ: કથિત ગેરરીતિનો આક્ષેપ", 0.0, END, "none")]

ticker = Ticker()

def render(t):
    sh = next((s for s in shots if s.t0 <= t < s.t1), None)
    fr = sh.frame(t) if sh else np.zeros((H, W, 3), np.uint8)
    if fr.shape[:2] != (H, W): fr = cv2.resize(fr, (W, H))
    fr = fr.copy()
    for s in specials: s.draw(fr, t)
    for s in sprs:
        if s.anim == "none": continue
        s.draw(fr, t)
    for s in sprs:
        if s.anim == "none": s.draw(fr, t)
    ticker.draw(fr, t)
    return fr

if STILLS:
    # still check: render needed shot sequentially to time (fast seek: reset video offsets)
    for st in STILLS:
        for s in shots: s.v = None
        sh = next((s for s in shots if s.t0 <= st < s.t1), None)
        if sh and sh.kind == "vid": sh.off += st - sh.t0; sh.t0 = st
        cv2.imwrite(f"{K}work/still_{FMT}_{PART}_{st:.1f}.jpg", render(st))
    sys.exit()

import json
json.dump(SFX, open(f"{K}work/sfx_{PART}.json", "w"))
N = int(round(DUR * FPS))
out = f"{K}work/{PART}_{FMT}.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(render(i / FPS).tobytes())
p.stdin.close(); p.wait()
import os; os.replace(out + ".tmp.mp4", out); print("done", out, N)
