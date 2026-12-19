#!/usr/bin/env python3
# BHARAT SETU - Kagvadar peacock story renderer. Usage: build.py 916|169 part(A|C) [still_times...]
import sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FMT, PART = sys.argv[1], sys.argv[2]
STILLS = [float(x) for x in sys.argv[3:]]
V = FMT == "916"
W, H = (1080, 1920) if V else (1920, 1080)
FPS = 30
K = "/home/claude/kagvadar/"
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

PH = {i: load_photo(f"/mnt/user-data/uploads/{n}") for i, n in
      [(1, "6482d328-image.jpg"), (2, "2cd8f959-image.jpg"), (3, "11ff594b-image.jpg"), (4, "ff564b61-image.jpg")]}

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
    a = pill("કાગવદર", H700, 40 if V else 34, RED, WHITE, 18, 8, 6)
    b = pill("રાજુલા, અમરેલી", H600, 34 if V else 30, NAVY, WHITE, 16, 7, 6)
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

TICK = "ભારત સેતુ ન્યૂઝ  |  રાજુલાના કાગવદરમાં રાષ્ટ્રીય પક્ષી મોરનું મોત  |  ચાર મહિનામાં ચાર મોરના મોત  |  મૃત મોર પોસ્ટમોર્ટમ માટે બાબરકોટ એનિમલ કેર સેન્ટર ખસેડાયો  |  પોસ્ટમોર્ટમ રિપોર્ટ બાદ કારણ સ્પષ્ટ થશે  |  કંપની સામે કાર્યવાહીની માંગ  |  "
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
    k = mw / MAP.width; px, py = mx + int(727 * k), my + int(901 * k)
    lab1 = text_img("કાગવદર", F900, 64 if V else 70, RED)
    lab2 = text_img("તાલુકો રાજુલા, જિલ્લો અમરેલી", H600, 40 if V else 40, NAVY)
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
        tag = pill("કાગવદર", H700, 30, RED, WHITE, 12, 6, 8); s.tag = Spr(tag, s.px + 26, s.py - 22, t0 + 0.9, t1, "right")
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

def route_card(t0, t1):
    cw, ch = (960, 620) if V else (1300, 560)
    im, d = card_base(cw, ch)
    tt = text_img("ભટવદર બાદ હવે કાગવદર", F900, 60 if V else 66, NAVY); im.alpha_composite(tt, ((cw - tt.width) // 2, 50))
    sub = text_img("રાજુલા તાલુકો, અમરેલી", H600, 40, (90, 90, 90)); im.alpha_composite(sub, ((cw - sub.width) // 2, 60 + tt.height + 6))
    y = 380 if V else 360; xa, xb = 170, cw - 170
    for i in range(xa + 40, xb - 40, 34): d.line([i, y, i + 18, y], fill=RED, width=8)
    d.polygon([(xb - 46, y - 22), (xb - 46, y + 22), (xb - 14, y)], fill=RED)
    pn = pin_img(30)
    for x, lab in [(xa, "ભટવદર"), (xb, "કાગવદર")]:
        im.alpha_composite(pn, (x - 32, y - 32)); l = text_img(lab, H700, 50, RED if lab == "કાગવદર" else NAVY)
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
    a = text_img("અહેવાલ", H700, 40 if V else 38, RED); b = text_img("રસીદ સુમરા", F900, 64 if V else 62, NAVY)
    c = text_img("જાફરાબાદ – અમરેલી", H600, 38 if V else 36, (80, 80, 80))
    w = max(a.width, b.width, c.width) + 80; h = a.height + b.height + c.height + 60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=WHITE); d.rectangle([0, 0, 16, h], fill=RED)
    y = 20
    for t_ in (a, b, c): im.alpha_composite(t_, (44, y)); y += t_.height + 6
    return Spr(shadow(im, 10, 4, 90), 10, (1300 if V else 640), t0, t1, "left")

# ---------- timeline ----------
SFX = []  # (time, kind)
def S(t, k): SFX.append((t, k))

shots, sprs, specials = [], [], []
if PART == "A":
    DUR = 10.55
    shots = [Shot(0, 4.2, "photo", 3, z0=1.0, z1=1.18), Shot(4.2, 7.6, "vid", "c4.mp4", 0.5), Shot(7.6, DUR, "vid", "c4.mp4", 8.0)]
    sprs += headline("પવનચક્કીની લાઈન, મોરનો કાળ?", "ચોથું મોત… જવાબદાર કોણ?", 0.0, DUR)
    sprs += [chips(0, DUR), bar("કાગવદર", "પૂરો અહેવાલ જુઓ", 0.0, DUR, "none"), logo_spr(0, DUR)]
    S(0.0, "whoosh"); S(0.35, "ding"); S(4.2, "whoosh"); S(7.6, "whoosh")
else:
    # body times (seconds in part C)
    B1, B1E = 21.85, 39.13; G2 = 39.38; B2, B2E = 66.63, 81.15; G3 = 81.40; END = 92.80
    DUR = END
    s2 = lambda v: G2 + (v - 32.95)  # voice time -> part time, seg2
    s3 = lambda v: G3 + (v - 60.35)
    shots = [
        Shot(0, 3.2, "card", 3), Shot(3.2, 8.6, "vid", "c4.mp4", 0.0), Shot(8.6, 12.0, "photo", 3, 1.05, 1.2),
        Shot(12.0, 15.1, "card", 4), Shot(15.1, 17.6, "card", 3), Shot(17.6, B1, "vid", "c4.mp4", 8.0),
        Shot(B1, B1E, "vid", "c2.mp4", 53.14),
        Shot(G2, s2(36.55), "vid", "c1.mp4", 0.0), Shot(s2(36.55), s2(41.2), "photo", 2, 1.0, 1.12),
        Shot(s2(41.2), s2(44.45), "vid", "c1.mp4", 4.0), Shot(s2(44.45), s2(50.75), "photo", 1, 1.0, 1.15),
        Shot(s2(50.75), B2, "vid", "c4.mp4", 14.0),
        Shot(B2, B2E, "vid", "c3.mp4", 4.70),
        Shot(G3, s3(68.45), "photo", 4, 1.0, 1.15), Shot(s3(68.45), END, "vid", "c1.mp4", 7.3),
    ]
    specials.append(MapCard(0.1, 3.2)); S(0.1, "whoosh"); S(0.7, "ding")
    sprs.append(info_chip("વીણા એનર્જી કંપનીની પવનચક્કી વીજ લાઈન", 3.4, 8.6)); S(3.4, "whoosh")
    sprs.append(info_chip("⚡ વીજ કરંટની પ્રાથમિક આશંકા".replace("⚡ ", ""), 8.8, 12.0, big=True)); S(8.8, "whoosh")
    sprs += route_card(12.05, 15.1); S(12.05, "whoosh")
    ns, nt = number_card(15.1, 17.6); sprs += ns; [S(x, "ding") for x in nt[1:3]]; [S(x, "pop") for x in nt[3:]]; S(15.1, "whoosh")
    sprs.append(stamp("જવાબદારી: શૂન્ય", 18.7, B1)); S(18.7, "stamp")
    sprs.append(bite_tag("સ્થાનિક રહીશ", B1 + 0.3, B1E)); S(B1 + 0.3, "whoosh")
    sprs.append(info_chip("વન વિભાગની ટીમ ઘટના સ્થળે, તપાસ શરૂ", G2 + 0.2, s2(36.55))); S(G2 + 0.2, "whoosh")
    sprs.append(info_chip("પોસ્ટમોર્ટમ: બાબરકોટ એનિમલ કેર સેન્ટર", s2(36.7), s2(41.2))); S(s2(36.7), "whoosh")
    sprs.append(info_chip("રિપોર્ટ બાદ જ મોતનું કારણ સ્પષ્ટ થશે", s2(41.3), s2(44.45))); S(s2(41.3), "whoosh")
    sprs.append(question_card("વારંવાર મોત…", "કંપની સામે કાર્યવાહી કેમ નહીં?", s2(47.1), s2(50.75))); S(s2(47.1), "whoosh")
    # demand chips stack
    dy0 = 1000 if V else 470
    for i, (txt, vt) in enumerate([("કાયદેસર કાર્યવાહી", 51.0), ("જવાબદારોને દંડ", 54.2), ("પક્ષીઓ માટે કાયમી સુરક્ષા", 56.6)]):
        im = shadow(hstack([pill(str(i + 1), F900, 46, RED, WHITE, 20, 8, 10), pill(txt, H700, 46, WHITE, NAVY, 22, 10, 10)], 10), 10, 4, 90)
        sprs.append(Spr(im, W // 2, dy0 + i * 130, s2(vt), B2, "pop", 0.35, anchor="tc")); S(s2(vt), "pop")
    t_ = pill("માંગ", F900, 50, NAVY, WHITE, 26, 8, 10)
    sprs.append(Spr(shadow(t_, 8, 3, 80), W // 2, dy0 - 120, s2(50.9), B2, "pop", 0.3, anchor="tc"))
    sprs.append(bite_tag("કંપની પ્રતિનિધિ", B2 + 0.3, B2E)); S(B2 + 0.3, "whoosh")
    sprs.append(question_card("કાર્યવાહી થશે,", "કે ફાઈલ પવનમાં ઊડી જશે?", s3(60.6), s3(68.4))); S(s3(60.6), "whoosh")
    sprs.append(stamp("ફાઈલ ક્યાં?", s3(65.3), s3(68.4))); S(s3(65.3), "stamp")
    sprs.append(reporter_card(s3(68.6), END)); S(s3(68.6), "whoosh")
    sprs += [chips(0, END), logo_spr(0, END), bar("કાગવદર", "પવનચક્કીની વીજ લાઈનમાં મોરનું મોત", 0.0, END, "none")]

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
