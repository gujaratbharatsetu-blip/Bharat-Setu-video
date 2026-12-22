#!/usr/bin/env python3
# BHARAT SETU - Rajkot vehicle-text ban, High Court renderer. Usage: build.py 916|169 part(A|C) [still_times...]
import json, sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FMT, PART = sys.argv[1], sys.argv[2]
STILLS = [float(x) for x in sys.argv[3:]]
V = FMT == "916"
W, H = (1080, 1920) if V else (1920, 1080)
FPS = 30
K = "/home/claude/w/"
REPO = "/home/claude/w/repo/"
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
PH = {k: cv2.imread(K + "ph/" + k + ".jpg") for k in ("hornok", "truckgr", "bikesahm", "traffic", "gavel", "puddle")}

def photo(img, z, foc, p):
    ih, iw = img.shape[:2]; k = max(W / iw, H / ih) * z
    cx = min(max(foc[0] * iw, W / 2 / k), iw - W / 2 / k); cy = min(max(foc[1] * ih, H / 2 / k), ih - H / 2 / k)
    if k < 0.6: img = cv2.resize(img, None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA); k /= .7; cx *= .7; cy *= .7
    return cv2.warpAffine(img, np.float32([[k, 0, W / 2 - k * cx], [0, k, H / 2 - k * cy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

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
    def __init__(s, t0, t1, kind, src, off=0.0, z0=1.0, z1=1.12, pan=(.5, .5), fh=1400):
        s.t0, s.t1, s.kind, s.src, s.off, s.z0, s.z1 = t0, t1, kind, src, off, z0, z1
        s.v = None; s.bgc = None; s.pan = pan; s.fh = fh
    def frame(s, t):
        lt = t - s.t0; p = lt / max(0.01, s.t1 - s.t0); z = s.z0 + (s.z1 - s.z0) * p
        if s.kind == "photo":
            return photo(PH[s.src], z, s.pan, p)
        if s.kind == "vid":
            if s.v is None: s.v = Vid(K + "src/" + s.src, s.off)
            return compose(s.v.at(lt), 1.0 + 0.04 * p * (s.z1 != 1.0), s.pan[0] + (s.pan[1] - s.pan[0]) * p, s.fh)
        if s.kind == "card":  # blurred photo backdrop for graphic cards
            if s.bgc is None: s.bgc = blurbg(PH[s.src])
            return s.bgc.copy()

# ---------- graphics builders ----------
LOGO = Image.open(REPO + "assets/brand/bharat_setu_logo.png")
def logo_spr(t0, t1):
    lw = 250 if V else 230
    im = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
    return Spr(im, W - lw - 26, 185 if V else 22, t0, t1, "none")

def chips(t0, t1):
    a = pill("રાજકોટ", H700, 40 if V else 34, RED, WHITE, 18, 8, 6)
    b = pill("વાહનો પર લખાણ" if PART == "A" else "ગુજરાત હાઈકોર્ટ", H600, 34 if V else 30, NAVY, WHITE, 16, 7, 6)
    im = Image.new("RGBA", (max(a.width, b.width), a.height + b.height + 10), (0, 0, 0, 0))
    im.alpha_composite(a, (0, 0)); im.alpha_composite(b, (0, a.height + 10))
    return Spr(im, 30, 200 if V else 40, t0, t1, "none")

def bar(tag, txt, t0, t1, anim="left"):
    s = 44 if V else 38
    a = pill(tag, H700, s, RED, WHITE, 18, 10, 0); b = pill(txt, H600, s, NAVY, WHITE, 20, 10, 0)
    b = b.resize((b.width, a.height)) if b.height != a.height else b
    im = hstack([a, b])
    if im.width > W - 40: im = im.resize((W - 40, int(im.height * (W - 40) / im.width)), Image.LANCZOS)
    y = 1660 if V else 950
    return Spr(im, 20, y, t0, t1, anim)

TICK = "ભારત સેતુ ન્યૂઝ  |  પૂરો અહેવાલ જુઓ  |  " * 6 if PART == "A" else "ભારત સેતુ ન્યૂઝ  |  વાહનો પરના લખાણનો પ્રતિબંધ હાઈકોર્ટમાં પડકારાયો  |  રાજ્ય સરકારને નોટિસ  |  કેન્દ્રને પક્ષકાર બનાવવા નિર્દેશ  |  આગામી સુનાવણી 4 ફેબ્રુઆરી, 2027  |  અહેવાલ: ઇન્દ્રજીત સાયરીયા, રાજકોટ  |  "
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
    cw, ch = (960, 920) if V else (1400, 720)
    im, d = card_base(cw, ch)
    mw = 840 if V else 700
    m = MAP.resize((mw, int(MAP.height * mw / MAP.width)), Image.LANCZOS)
    mx, my = (60, 60) if V else (50, 40)
    im.alpha_composite(m, (mx, my))
    k = mw / MAP.width; px, py = mx + int(589 * k), my + int(593 * k)
    lab1 = text_img("રાજકોટ", F900, 64 if V else 70, RED)
    lab2 = text_img("અરજદારો અહીંના છે", H600, 40 if V else 40, NAVY)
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
        tag = pill("રાજકોટ", H700, 30, RED, WHITE, 12, 6, 8); s.tag = Spr(tag, s.px + 26, s.py - 22, t0 + 0.9, t1, "right")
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
    a = text_img("અહેવાલ", H700, 40 if V else 38, RED); b = text_img("ઇન્દ્રજીત સાયરીયા", F900, 64 if V else 62, NAVY)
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

# ---------- Visavadar layout: 16:9 puts the vertical clip left, cards right ----------
CX = W // 2 if V else 1375
GAM = np.array([min(255, 255 * (i / 255) ** 0.80) for i in range(256)], np.uint8)
VX = 0 #  # clip x in 16:9
_blur = {}
def sharp(x):
    g = cv2.GaussianBlur(x, (0, 0), 2.2); return cv2.addWeighted(x, 1.45, g, -0.45, 0)
def compose(img, zoom=1.0, px=.5, fh=1400):
    img = cv2.LUT(img, GAM); ih, iw = img.shape[:2]
    if not V: return sharp(zoomc(cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC), zoom))
    cw = min(iw, W * ih / fh); x0 = (iw - cw) * px; k = W / cw * zoom; oh = int(round(ih * W / cw))
    cx = x0 + cw / 2
    M = np.float32([[k, 0, W / 2 - k * cx], [0, k, oh / 2 - k * ih / 2]])
    fg = sharp(cv2.warpAffine(img, M, (W, oh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
    bg = blurbg(img); y = 0 if fh >= 1300 else 390; fg = fg[:H - y]; bg[y:y + fg.shape[0]] = fg
    return bg

def ico(kind, sz):
    z = 4; n = 100 * z; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda *a, **k: d.rounded_rectangle([v * z for v in a], k.pop("r", 6) * z, **k)
    P = lambda pts, **k: d.polygon([(x * z, y * z) for x, y in pts], **k)
    L = lambda pts, w, c: d.line([(x * z, y * z) for x, y in pts], fill=c, width=w * z, joint="curve")
    E = lambda *a, **k: d.ellipse([v * z for v in a], **k)
    G = (70, 78, 92); LG = (200, 206, 214)
    if kind == "road":
        P([(34, 6), (66, 6), (98, 94), (2, 94)], fill=(150, 104, 60)); 
        for q in [(30, 80, 12), (58, 66, 9), (40, 48, 8), (54, 30, 5), (72, 86, 9)]: E(q[0] - q[2], q[1] - q[2] * .5, q[0] + q[2], q[1] + q[2] * .5, fill=(84, 54, 28))
    elif kind == "drop":
        P([(50, 4), (80, 52), (20, 52)], fill=(30, 130, 225)); E(16, 34, 84, 98, fill=(30, 130, 225)); E(30, 56, 44, 80, fill=(170, 215, 250))
    elif kind == "light":
        R(20, 14, 29, 96, r=2, fill=G); L([(24, 16), (72, 16)], 7, G); R(56, 14, 92, 27, r=5, fill=(50, 56, 66)); P([(60, 28), (88, 28), (98, 74), (48, 74)], fill=(255, 214, 60))
    elif kind == "cal":
        R(8, 14, 92, 92, r=8, fill=WHITE, outline=NAVY, width=4 * z); R(8, 14, 92, 38, r=8, fill=RED); L([(28, 6), (28, 22)], 6, NAVY); L([(72, 6), (72, 22)], 6, NAVY)
        for yy in (50, 64, 78):
            for xx in (24, 42, 60, 78): E(xx - 4, yy - 4, xx + 4, yy + 4, fill=NAVY)
    elif kind == "neta":
        R(8, 60, 92, 99, r=16, fill=NAVY); P([(38, 58), (62, 58), (50, 84)], fill=WHITE); E(29, 16, 71, 62, fill=(190, 132, 88)); P([(27, 28), (36, 6), (68, 6), (73, 28)], fill=(225, 228, 234), outline=G)
    elif kind == "fuse":
        R(26, 8, 74, 92, fill=(236, 236, 230), outline=G, width=3 * z); R(38, 24, 62, 76, fill=(255, 255, 255), outline=G, width=2 * z)
        P([(54, 28), (40, 53), (49, 53), (45, 73), (60, 46), (51, 46)], fill=(245, 170, 0))
    elif kind == "door":
        R(22, 6, 78, 94, r=2, fill=(122, 66, 32), outline=(70, 36, 16), width=3 * z)
        P([(78, 26), (52, 34), (62, 44), (46, 54), (60, 62), (54, 76), (78, 80)], fill=(20, 20, 24)); E(28, 48, 37, 57, fill=(240, 200, 60))
    elif kind == "petrol":
        R(18, 28, 78, 94, r=8, fill=RED); L([(32, 28), (36, 14), (60, 14), (64, 28)], 7, RED); P([(70, 30), (90, 12), (96, 19), (80, 40)], fill=(60, 60, 60))
        L([(30, 42), (66, 80)], 5, (150, 10, 16)); L([(66, 42), (30, 80)], 5, (150, 10, 16))
    elif kind == "fire":
        P([(50, 2), (62, 24), (74, 20), (86, 56), (78, 84), (50, 97), (22, 84), (14, 56), (28, 34), (36, 44)], fill=(232, 72, 12))
        P([(51, 36), (64, 56), (68, 76), (50, 92), (32, 76), (36, 58), (45, 62)], fill=(255, 190, 20))
    elif kind == "pick":
        L([(28, 92), (60, 26)], 8, (140, 88, 40)); P([(16, 40), (34, 16), (62, 10), (92, 34), (66, 26), (40, 28)], fill=G)
    elif kind == "ac":
        R(6, 24, 94, 62, fill=(240, 244, 248), outline=G, width=3 * z); L([(14, 52), (86, 52)], 3, G)
        for x in (28, 50, 72): L([(x, 68), (x - 5, 78), (x + 3, 88)], 4, (90, 160, 230))
    elif kind == "pc":
        R(8, 14, 92, 70, fill=G); R(14, 20, 86, 64, r=2, fill=(90, 160, 230)); P([(42, 70), (58, 70), (62, 88), (38, 88)], fill=G); R(28, 86, 72, 92, r=2, fill=G)
    elif kind == "printer":
        R(28, 10, 72, 40, r=2, fill=WHITE, outline=G, width=3 * z); R(10, 36, 90, 74, fill=G); R(26, 58, 74, 92, r=2, fill=WHITE, outline=G, width=3 * z); E(76, 44, 83, 51, fill=(60, 200, 90))
    elif kind == "file":
        P([(6, 22), (38, 22), (46, 32), (94, 32), (94, 86), (6, 86)], fill=(245, 180, 40)); R(20, 40, 80, 78, r=2, fill=WHITE)
        for y in (50, 60, 70): L([(28, y), (72, y)], 3, LG)
    elif kind == "cctv":
        P([(8, 32), (78, 14), (88, 44), (18, 62)], fill=(238, 240, 244), outline=G); E(66, 20, 92, 46, fill=G); E(73, 27, 85, 39, fill=RED); L([(40, 58), (40, 84), (16, 84)], 7, G)
    elif kind == "police":
        P([(50, 4), (88, 18), (84, 62), (50, 96), (16, 62), (12, 18)], fill=NAVY); 
        pts = [(50 + (24 if i % 2 == 0 else 10) * math.sin(i * math.pi / 5), 48 - (24 if i % 2 == 0 else 10) * math.cos(i * math.pi / 5)) for i in range(10)]; P(pts, fill=YEL)
    elif kind == "search":
        E(10, 10, 66, 66, outline=NAVY, width=9 * z); L([(60, 60), (90, 90)], 12, NAVY)
    elif kind == "man":
        E(4, 4, 96, 96, fill=NAVY); E(34, 18, 66, 50, fill=WHITE); d.pieslice([20 * z, 54 * z, 80 * z, 120 * z], 180, 360, fill=WHITE)
    elif kind == "pin":
        P([(22, 48), (78, 48), (50, 96)], fill=RED); E(18, 6, 82, 70, fill=RED); E(36, 24, 64, 52, fill=WHITE)
    elif kind == "amb":
        R(4, 24, 74, 78, fill=WHITE, outline=G, width=3 * z); P([(74, 38), (88, 42), (96, 60), (96, 78), (74, 78)], fill=(90, 160, 230), outline=G)
        R(4, 62, 96, 70, r=1, fill=RED); R(33, 30, 43, 58, r=1, fill=RED); R(24, 39, 52, 49, r=1, fill=RED); R(30, 14, 50, 24, r=3, fill=(30, 90, 230)); E(14, 68, 36, 90, fill=(30, 30, 34)); E(66, 68, 88, 90, fill=(30, 30, 34))
    elif kind == "truck":
        R(2, 18, 62, 72, r=3, fill=(230, 120, 20)); P([(65, 32), (84, 32), (97, 52), (97, 74), (65, 74)], fill=NAVY); P([(71, 38), (82, 38), (90, 52), (71, 52)], fill=(170, 210, 245))
        for x in (10, 36, 72): E(x, 64, x + 22, 86, fill=(30, 30, 34)); E(x + 7, 71, x + 15, 79, fill=LG)
    elif kind == "tractor":
        R(44, 36, 90, 60, r=4, fill=RED); L([(18, 14), (52, 14)], 6, RED); L([(24, 14), (24, 46)], 4, G); L([(48, 14), (48, 40)], 4, G); L([(78, 36), (78, 18)], 5, G)
        E(4, 40, 54, 90, fill=(30, 30, 34)); E(19, 55, 39, 75, fill=YEL); E(66, 58, 96, 88, fill=(30, 30, 34)); E(75, 67, 87, 79, fill=YEL)
    elif kind == "car":
        P([(24, 44), (36, 24), (68, 24), (82, 44)], fill=(170, 210, 245), outline=G); R(4, 42, 96, 70, r=5, fill=(110, 116, 126)); R(88, 48, 96, 56, r=1, fill=YEL); R(4, 48, 10, 56, r=1, fill=RED); L([(52, 24), (52, 44)], 3, G)
        for x in (16, 64): E(x, 58, x + 22, 80, fill=(30, 30, 34)); E(x + 7, 65, x + 15, 73, fill=LG)
    elif kind == "man":
        E(34, 10, 66, 42, fill=NAVY); R(20, 48, 80, 94, r=10, fill=NAVY)
    elif kind == "woman":
        E(34, 10, 66, 42, fill=RED); P([(50, 44), (86, 94), (14, 94)], fill=RED)
    elif kind == "bike":
        for x in (4, 62): E(x, 50, x + 34, 84, outline=(30, 30, 34), width=6 * z)
        L([(21, 67), (40, 46), (64, 46), (79, 67)], 6, RED); L([(40, 46), (50, 68), (66, 46)], 6, RED); L([(14, 42), (44, 40)], 8, (30, 30, 34)); P([(42, 36), (66, 34), (68, 48), (46, 50)], fill=RED); L([(66, 46), (62, 24), (52, 22)], 5, G)
    elif kind == "hosp":
        R(10, 20, 90, 94, r=3, fill=WHITE, outline=G, width=3 * z); R(43, 28, 57, 62, r=1, fill=RED); R(33, 38, 67, 52, r=1, fill=RED); R(40, 72, 60, 94, r=1, fill=NAVY); R(17, 72, 31, 84, r=1, fill=(90, 160, 230)); R(69, 72, 83, 84, r=1, fill=(90, 160, 230))
    elif kind == "diya":
        P([(50, 4), (64, 34), (50, 54), (36, 34)], fill=(255, 150, 20)); P([(50, 20), (57, 36), (50, 48), (43, 36)], fill=(255, 225, 90))
        d.pieslice([8 * z, 18 * z, 92 * z, 94 * z], 0, 180, fill=(176, 84, 36)); R(6, 52, 94, 62, r=5, fill=(212, 112, 52)); R(34, 90, 66, 97, r=3, fill=(140, 62, 24))
    elif kind == "x":
        E(4, 4, 96, 96, fill=RED); L([(30, 30), (70, 70)], 12, WHITE); L([(70, 30), (30, 70)], 12, WHITE)
    elif kind == "q":
        E(4, 4, 96, 96, fill=RED); t = text_img("?", F900, 70 * z, WHITE); im.alpha_composite(t, ((n - t.width) // 2, (n - t.height) // 2))
    return im.resize((sz, sz), Image.LANCZOS)

def panel(header, hcol, rows, t0, t1, times, by=None):
    """white card with coloured header; rows (icon, text[, colour]) slide in; bottom-anchored in 9:16"""
    fs, iz = (52, 84) if V else (46, 76)
    rh = iz + 26; txt = [text_img(r[1], H700, fs, r[2] if len(r) > 2 else (30, 30, 30)) for r in rows]
    hd = text_img(header, F900, 48 if V else 44, WHITE); hh = hd.height + 30
    cw = 920 if V else 860; ch = hh + rh * len(rows) + 34
    base = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 22, fill=WHITE); d.rounded_rectangle([0, 0, cw - 1, hh + 20], 22, fill=hcol); d.rectangle([0, hh, cw, hh + 20], fill=WHITE)
    base.alpha_composite(hd, (34, 15)); base = shadow(base, 12, 5, 120); pad = 24
    x0 = CX - base.width // 2; y0 = (1640 - base.height) if V else 690 - base.height // 2
    out = [Spr(base, x0, y0, t0, t1, "pop", 0.35)]; S(t0, "whoosh")
    for i, (r, tx, ti) in enumerate(zip(rows, txt, times)):
        row = hstack([ico(r[0], iz), tx], 28)
        if row.width > cw - 60: row = row.resize((cw - 60, int(row.height * (cw - 60) / row.width)), Image.LANCZOS)
        ry = y0 + pad + hh + 20 + i * rh + (iz - row.height) // 2
        out.append(Spr(row, x0 + pad + 34, ry, ti, t1, "left", 0.28)); S(ti, "pop")
    return out

def big_text(l1, l2, t0, t1, cta=False):
    """hook headline: white line, yellow line"""
    mw = (W - 60) if V else 960; ims = []
    for l, c in ((l1, WHITE), (l2, YEL)):
        a = text_img(l, F900, 118 if V else 104, c, 6, (0, 0, 0))
        if a.width > mw: a = a.resize((mw, int(a.height * mw / a.width)), Image.LANCZOS)
        ims.append(a)
    h = sum(a.height for a in ims) + 60; y = 1225 if V else 580
    if V:
        g = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for i in range(700): gd.line([0, i, W, i], fill=(0, 0, 0, int(170 * min(1, i / 160))))
        out = [Spr(g, 0, 1140, t0, t1, "none2")]
    else: out = []
    out.append(Spr(ims[0], CX, y, t0 - 1, t1 + 1, "fade", anchor="tc")); out.append(Spr(ims[1], CX, y + ims[0].height + 26, t0 + 0.5, t1 + 1, "pop", anchor="tc"))
    return out

def person(t0, t1, face, name, role):
    R = 340 if V else 300; cw = 900 if V else 860
    f = Image.fromarray(cv2.cvtColor(face, cv2.COLOR_BGR2RGB)).resize((R, R), Image.LANCZOS)
    m = Image.new("L", (R * 3, R * 3), 0); ImageDraw.Draw(m).ellipse([0, 0, 3 * R - 1, 3 * R - 1], fill=255); m = m.resize((R, R), Image.LANCZOS)
    a = text_img(name, F900, 76 if V else 70, NAVY); b = text_img(role, H700, 42 if V else 40, RED); ch = R + a.height + b.height + 130
    im, d = card_base(cw, ch); d.ellipse([(cw - R) // 2 - 8, 32, (cw + R) // 2 + 8, 48 + R], fill=RED); im.paste(f, ((cw - R) // 2, 40), m)
    im.alpha_composite(a, ((cw - a.width) // 2, R + 66)); im.alpha_composite(b, ((cw - b.width) // 2, R + 84 + a.height))
    im = shadow(im); S(t0, "whoosh")
    return Spr(im, CX, 1640 - im.height if V else 640 - im.height // 2, t0, t1, "pop", 0.4, anchor="tc")

def stamp2(txt, t0, t1, y=None):
    t = text_img(txt, F900, 100 if V else 88, RED); mw = 900 if V else 800
    if t.width > mw: t = t.resize((mw, int(t.height * mw / t.width)), Image.LANCZOS)
    im = Image.new("RGBA", (t.width + 60, t.height + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, im.width - 5, im.height - 5], 14, outline=RED, width=9, fill=(255, 255, 255, 240)); im.alpha_composite(t, (30, 25))
    S(t0, "stamp"); return Spr(im.rotate(-6, expand=True, resample=Image.BICUBIC), CX, y or (1440 if V else 720), t0, t1, "stamp", 0.22, anchor="c")

def endcard():
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=RED); d.rectangle([0, H - 16, W, H], fill=NAVY); im = im.convert("RGBA")
    lw = 640 if V else 520; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS)
    y = 400 if V else 70; im.alpha_composite(lg, ((W - lw) // 2, y)); y += lg.height + (90 if V else 36)
    k = 1 if V else 0.9; out = [Spr(im, 0, 0, END, 999, "none2")]
    for i, el in enumerate([text_img("તમારા વિસ્તારના સ્થાનિક સમાચાર માટે", H700, int(56 * k), NAVY), pill("ફોલો કરો: ભારત સેતુ ન્યૂઝ", F900, int(64 * k), RED, WHITE, 44, 28, 40),
                            text_img("જાહેરાત માટે સંપર્ક કરો", H700, int(46 * k), (70, 70, 70)), text_img("9326358974", H700, int(84 * k), NAVY)]):
        out.append(Spr(el, W // 2, y, END + 0.15 + 0.3 * i, 999, "pop" if i == 1 else "up", anchor="tc")); y += el.height + ((70 if V else 34) if i != 2 else 22)
    S(END, "whoosh"); S(END + 0.45, "ding"); return out


def toll(t0, t1, ta, tb):
    out = []; bw, bh = (440, 330) if V else (400, 330); gap = 30
    for i, (n, l, col, t) in enumerate([("1", "મોત", RED, ta), ("2", "ઈજાગ્રસ્ત", NAVY, tb)]):
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 24, fill=WHITE); d.rounded_rectangle([0, bh - 110, bw - 1, bh - 1], 24, fill=col); d.rectangle([0, bh - 110, bw, bh - 80], fill=col)
        a = text_img(n, F900, 190, col); im.alpha_composite(a, ((bw - a.width) // 2, (bh - 110 - a.height) // 2)); b = text_img(l, F900, 62, WHITE); im.alpha_composite(b, ((bw - b.width) // 2, bh - 110 + (110 - b.height) // 2))
        im = shadow(im, 12, 5, 120); out.append(Spr(im, CX + (i * 2 - 1) * (bw + gap) // 2, 1430 if V else 700, t, t1, "pop", 0.35, anchor="c")); S(t, "stamp" if i == 0 else "ding")
    return out


def toll1(t0, t1):
    bw, bh = (560, 360) if V else (480, 330); im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, bw - 1, bh - 1], 24, fill=WHITE); d.rounded_rectangle([0, bh - 110, bw - 1, bh - 1], 24, fill=RED); d.rectangle([0, bh - 110, bw, bh - 80], fill=RED)
    a = text_img("2 મોત", F900, 150, RED); im.alpha_composite(a, ((bw - a.width) // 2, (bh - 110 - a.height) // 2)); b = text_img("ઘટના સ્થળે જ", F900, 60, WHITE); im.alpha_composite(b, ((bw - b.width) // 2, bh - 110 + (110 - b.height) // 2))
    S(t0, "stamp"); return [Spr(shadow(im, 12, 5, 120), CX, 1430 if V else 700, t0, t1, "pop", 0.35, anchor="c")]

SFX = []
def S(t, k): SFX.append((max(0, t), k))
shots, sprs, specials = [], [], []
sys.path.insert(0, K); from tm import f as F
def vp(a, b, f, o, pan=(.5, .5), fh=1560): return Shot(a, b, "vid", f + ".mp4", o, 1.0, 1.1, pan, fh)
def ps(a, b, k, foc=(.5, .5), z0=1.0, z1=1.12): return Shot(a, b, "photo", k, 0, z0, z1, foc)
def sym(t0, t1):
    return Spr(pill("પ્રતીકાત્મક તસવીર", H600, 28 if V else 24, (0, 0, 0, 150), WHITE, 12, 6, 6), 30, 352 if V else 158, t0, t1, "fade", .1)

def car_img(cw, body, text, tcol=WHITE):
    """rear view of an SUV; returns (car without text, text layer) at width cw"""
    z = 3; w, h = 900, 720; im = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda b, r, **k: d.rounded_rectangle([v * z for v in b], r * z, **k)
    P = lambda pts, **k: d.polygon([(x * z, y * z) for x, y in pts], **k)
    dk = tuple(int(c * .72) for c in body); lt = tuple(min(255, int(c * 1.12) + 10) for c in body)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([60 * z, 640 * z, 840 * z, 716 * z], fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * z)))
    d = ImageDraw.Draw(im)
    for x in (110, 660): R((x, 540, x + 130, 690), 26, fill=(24, 24, 28))
    R((34, 262, 100, 322), 18, fill=dk); R((800, 262, 866, 322), 18, fill=dk)
    P([(172, 44), (728, 44), (812, 318), (88, 318)], fill=body); R((160, 18, 740, 70), 26, fill=body); R((205, 6, 695, 20), 6, fill=(60, 62, 70))
    R((80, 296, 820, 600), 46, fill=body); R((80, 300, 820, 330), 14, fill=lt)
    P([(206, 72), (694, 72), (754, 286), (146, 286)], fill=(26, 34, 46)); P([(206, 72), (330, 72), (214, 286), (146, 286)], fill=(44, 56, 74))
    d.line([(450 * z, 286 * z), (330 * z, 262 * z)], fill=(10, 10, 12), width=7 * z)
    for x0, x1 in ((88, 168), (732, 812)):
        R((x0, 340, x1, 470), 16, fill=(150, 8, 14)); R((x0 + 10, 352, x1 - 10, 400), 10, fill=(236, 40, 40)); R((x0 + 10, 410, x1 - 10, 432), 8, fill=(255, 170, 60)); R((x0 + 10, 440, x1 - 10, 460), 8, fill=(240, 240, 240))
    R((196, 346, 704, 372), 10, fill=(196, 200, 208)); R((306, 398, 594, 474), 8, fill=WHITE, outline=(20, 20, 20), width=4 * z)
    R((60, 520, 840, 610), 30, fill=dk); R((230, 548, 670, 592), 14, fill=(34, 36, 42)); R((120, 545, 190, 566), 8, fill=(220, 40, 40)); R((710, 545, 780, 566), 8, fill=(220, 40, 40))
    n = text_img("GJ 03", H700, 56 * z, (20, 20, 20)); im.alpha_composite(n, (450 * z - n.width // 2, 436 * z - n.height // 2))
    t = text_img(text, F900, 92 * z, tcol); mw = 470 * z
    if t.width > mw: t = t.resize((mw, int(t.height * mw / t.width)), Image.LANCZOS)
    tl = Image.new("RGBA", im.size, (0, 0, 0, 0)); tl.alpha_composite(t, (450 * z - t.width // 2, 176 * z - t.height // 2))
    k = cw / w; sz = (cw, int(h * k)); return im.resize(sz, Image.LANCZOS), tl.resize(sz, Image.LANCZOS), k

class CarWipe:
    def __init__(s, t0, t1, w0, w1, text, body, tcol, cx, cy, cw):
        s.t0, s.t1, s.w0, s.w1 = t0, t1, w0, w1; a, b, s.k = car_img(cw, body, text, tcol)
        s.x, s.y = cx - a.width // 2, cy - a.height // 2; s.car = Spr(a, s.x, s.y, t0, t1, "up", .4); s.tx = np_rgba(b)
        e = Image.new("RGBA", (120, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(e); d.rounded_rectangle([10, 10, 110, 190], 18, fill=(235, 238, 242), outline=(90, 96, 110), width=4); d.rounded_rectangle([10, 10, 110, 74], 18, fill=RED); d.rectangle([10, 56, 110, 76], fill=RED)
        s.er = np_rgba(e.rotate(-12, expand=True, resample=Image.BICUBIC)); S(t0, "whoosh"); S(w0, "whoosh"); S(w1, "stamp")
    def draw(s, fr, t):
        if not (s.t0 <= t <= s.t1): return
        s.car.draw(fr, t)
        if t < s.t0 + .4: return
        p = max(0, min(1, (t - s.w0) / (s.w1 - s.w0))); xl, xr = int(200 * s.k), int(700 * s.k); cut = int(xl + (xr - xl) * p); op = min(1, (t - s.t0 - .4) / .15, (s.t1 - t) / .25)
        if p < 1:
            a = s.tx.copy()
            if p > 0: a[:, :cut] = 0
            blit(fr, a, s.x, s.y, op)
        if 0 < p < 1: blit(fr, s.er, s.x + cut - 60, int(s.y + 176 * s.k - 100 + 26 * math.sin(t * 22)), 1)

def scard(l, b, t0, t1, col=NAVY, snd="ding"):
    x = source_card(l, b, t0, t1, col); mw = W - 40 if V else 1000
    k = min(1.3, mw / x.a.shape[1]); x.a = cv2.resize(x.a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    x.x = CX - x.a.shape[1] // 2; x.x = min(x.x, W - x.a.shape[1] - 6); x.y = 1630 - x.a.shape[0] if V else 760 - x.a.shape[0] // 2; S(t0, snd); return x

if PART == "A":
    DUR = F(9.9)
    shots = [ps(0, F(2.35), "hornok", (.5, .46), 1.0, 1.15), Shot(F(2.35), F(4.75), "card", "bikesahm"), ps(F(4.75), F(6.55), "truckgr", (.5, .5), 1.0, 1.12), vp(F(6.55), F(8.35), "305408", 2.0, (.5, .5)), vp(F(8.35), DUR + 1, "305411", 2.0, (.5, .5))]
    for s in shots: S(s.t0, "whoosh")
    specials.append(CarWipe(F(2.35), F(4.75), F(3.6), F(4.6), "આરવ", (190, 30, 40), WHITE, W // 2 if V else 520, 830 if V else 530, 860 if V else 820))
    sprs += big_text("દીકરાનું નામ લખ્યું...", "તો ગુનો?", 0.0, DUR); S(0.5, "stamp"); S(F(8.5), "ding")
    sprs += [sym(0, F(2.35)), sym(F(4.75), F(6.55)), chips(0, DUR), bar("રાજકોટ", "પૂરો અહેવાલ જુઓ", 0, DUR, "none"), logo_spr(0, DUR)]
else:
    T = json.load(open(K + "work/cues.json")); B1, E1, B2, E2, END = (T[k] for k in ("B1", "E1", "B2", "E2", "END")); DUR = END + 5.3
    c = lambda v: F(v) - F(9.95); d = lambda v: F(v) - F(38.13) + E1; e = lambda v: F(v) - F(45.24) + E2
    shots = [Shot(0, c(13.0), "card", "bikesahm"), ps(c(13.0), c(15.5), "gavel", (.55, .5), 1.0, 1.15), vp(c(15.5), c(18.3), "305409", 1.0), vp(c(18.3), c(21.85), "305416", 1.0),
             ps(c(21.85), c(24.05), "truckgr", (.5, .5), 1.12, 1.0), ps(c(24.05), c(29.5), "traffic", (.32, .5)), (vp(c(29.5), c(34.9), "305406", 1.0, (.05, .12)) if V else vp(c(29.5), c(34.9), "305408", 3.0)), vp(c(34.9), B1, "305415", .8, (.85, .75)),
             Shot(B1, E1, "vid", "305407.mp4", 215.25, 1.0, 1.0, (.45, .45), 1560),
             vp(E1, d(39.95), "305418", 3.0, (.1, .8)), Shot(d(39.95), B2, "card", "traffic"),
             Shot(B2, E2, "vid", "305419.mp4", 222.15, 1.0, 1.0, (.5, .5), 1560),
             ps(E2, e(48.15), "gavel", (.6, .45), 1.15, 1.0), vp(e(48.15), e(50.95), "305410", 1.0, (.8, .75)), vp(e(50.95), e(54.4), "305406", 6.0, (.1, .9)), ps(e(54.4), e(58.4), "puddle", (.5, .5)), ps(e(58.4), e(61.8), "hornok", (.5, .46), 1.15, 1.0),
             vp(e(61.8), e(62.9), "305417", 4.5), vp(e(62.9), END, "305418", 6.5, (.1, .8)), Shot(END, DUR + 1, "card", "bikesahm")]
    for s in shots[1:-1]: S(s.t0, "whoosh")
    specials.append(MapCard(0.05, c(13.0))); S(0.05, "whoosh"); S(0.65, "ding")
    sprs.append(stamp2("મામલો હાઈકોર્ટમાં!", c(14.0), c(15.45)))
    sprs += [scard("અરજદાર", "ડૉ. નિદત્ત બારોટ", c(16.6), c(18.2)), scard("શહેર કોંગ્રેસ પ્રમુખ, અરજદાર", "ડૉ. રાજદીપસિંહ જાડેજા", c(18.8), c(21.8)), scard("મોટર વાહન નિયમમાં ફેરફાર", "નવેમ્બર 2026", c(22.5), c(24.0), RED)]
    sprs += panel("સરકાર કહે છે...", NAVY, [("car", "ખાનગી વાહનો પર"), ("file", "જાતિ ઓળખાવતાં લખાણ, ચિહ્નો"), ("x", "નહીં ચાલે!", RED)], c(24.3), c(29.45), [c(25.1), c(26.45), c(28.6)])
    sprs += panel("અરજદારો કહે છે, આ પણ ઝપટે?", RED, [("man", "સંતાનનું નામ"), ("diya", "ભગવાનનું નામ"), ("pin", "વતનનું નામ")], c(29.8), c(34.85), [c(31.4), c(32.2), c(33.05)])
    sprs.append(scard("અરજદારોનો દાવો", "ગેરબંધારણીય અને મનસ્વી", c(35.6), B1 - .05, RED, "stamp"))
    specials.append(CarWipe(d(39.95), B2, d(43.1), d(44.75), "ગુજરાત સરકાર", (232, 235, 240), (255, 230, 120), W // 2, 900 if V else 570, 960 if V else 780))
    hc = pill("અરજદારોની દલીલ", F900, 60 if V else 52, RED, WHITE, 34, 18, 14); sprs.append(Spr(shadow(hc), W // 2, 1340 if V else 120, d(38.3), B2, "pop", .3, anchor="c")); S(d(38.3), "pop")
    sprs.append(stamp2("રાજ્ય સરકારને નોટિસ", e(46.8), e(48.1)))
    sprs += [scard("કેન્દ્ર સરકારને પણ", "પક્ષકાર બનાવવા નિર્દેશ", e(48.7), e(50.9)), scard("આગામી સુનાવણી", "4 ફેબ્રુઆરી, 2027", e(51.6), e(54.35), RED)]
    sprs += panel("પહેલાં શું ભૂંસાશે?", NAVY, [("road", "રસ્તાના ખાડા?"), ("car", "કે ગાડી પાછળનાં નામ?", RED)], e(55.0), e(59.8), [e(56.3), e(58.5)])
    q = scard("તમારો જવાબ?", "તમારી ગાડી પાછળ શું લખ્યું છે?", e(59.95), e(61.75), RED); sprs.append(q)
    cm = pill("કોમેન્ટમાં લખજો!", F900, 84 if V else 76, RED, WHITE, 44, 26, 40); sprs.append(Spr(shadow(cm), CX, 1430 if V else 700, e(61.85), e(62.85), "pop", .25, anchor="c")); S(e(61.85), "ding")
    rc = reporter_card(e(62.95), END); k = 1.35; rc.a = cv2.resize(rc.a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); rc.x = CX - rc.a.shape[1] // 2; rc.y = (1630 - rc.a.shape[0]) if V else 700 - rc.a.shape[0] // 2
    sprs.append(rc); S(e(62.95), "ding")
    HB = ("રાજકોટ", "વાહનો પરના લખાણનો મામલો હાઈકોર્ટમાં"); R2 = e(48.15)
    sprs += [sym(s.t0, s.t1) for s in shots if s.kind == "photo"]
    sprs += [chips(0, END), logo_spr(0, END), bar(*HB, 0, B1, "none"), bar("બાઈટ", "ડૉ. નિદત્ત બારોટ, અરજદાર", B1, E1, "none"), bar(*HB, E1, B2, "none"), bar("જાડેજાનો આક્ષેપ", "પોલીસ કામગીરી પર નિશાન", B2, E2, "none"), bar("રિપોર્ટર", "ઇન્દ્રજીત સાયરીયા, ભારત સેતુ ન્યૂઝ", E2, R2, "none"), bar(*HB, R2, END, "none")]
    EC = endcard()
_blit_none = Spr.draw
def _draw(s, fr, t):
    if s.anim == "none2":
        if s.t0 <= t <= s.t1: blit(fr, s.a, s.x, s.y)
    else: _blit_none(s, fr, t)
Spr.draw = _draw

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
    if PART=="C" and t>=END:
        for s in EC: s.draw(fr, t)
        return fr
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
json.dump(SFX, open(f"{K}work/sfx_{PART}_{FMT}.json", "w"))
N = int(round(DUR * FPS))
out = f"{K}work/{PART}_{FMT}.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(render(i / FPS).tobytes())
p.stdin.close(); p.wait()
import os; os.replace(out + ".tmp.mp4", out); print("done", out, N)
