import sys; sys.argv = ["x", "169", "A"]
exec(open("/home/claude/dhoraji/build.py").read().split("# ---------- media sources")[0])
import cv2
from PIL import ImageOps

def grab(f, t):
    c = cv2.VideoCapture(K + "src/" + f); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, im = c.read()
    return Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))

LOGO = Image.open(REPO + "assets/brand/bharat_setu_logo.png")
dump = grab("d1.mp4", 4.0)
person = grab("d3.mp4", 30.0)  # 832x464, man centred on a beige wall

def outlined(txt, size, col=RED, pad=(34, 14)):
    t = text_img(txt, F900, size, col)
    im = Image.new("RGBA", (t.width + 2 * pad[0], t.height + 2 * pad[1]), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, im.width - 4, im.height - 4], 26, fill=WHITE, outline=col, width=7)
    im.alpha_composite(t, pad); return im

def navy_tilt(txt, size):
    t = text_img(txt, F900, size, WHITE)
    im = Image.new("RGBA", (t.width + 60, t.height + 36), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 18, fill=NAVY, outline=WHITE, width=5)
    im.alpha_composite(t, (30, 18)); return shadow(im.rotate(4, expand=True, resample=Image.BICUBIC), 10, 4, 120)

def logo_box(w):
    lg = LOGO.resize((w, int(LOGO.height * w / LOGO.width)), Image.LANCZOS)
    im = Image.new("RGBA", (w + 40, lg.height + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 22, fill=WHITE, outline=RED, width=5)
    im.alpha_composite(lg, (20, 15)); return im

def make(W_, H_):
    V_ = H_ > W_
    im = Image.new("RGBA", (W_, H_), WHITE + (255,))
    # faded dump photo in the lower part
    bh = int(H_ * (0.55 if V_ else 0.62))
    bg = ImageOps.fit(dump, (W_, bh)).convert("RGBA")
    fade = Image.new("L", (W_, bh)); fd = ImageDraw.Draw(fade)
    for y in range(bh): fd.line([0, y, W_, y], fill=int(255 * min(1, y / (bh * 0.45))))
    white = Image.new("RGBA", (W_, bh), WHITE + (255,)); bg = Image.composite(bg, white, fade)
    bg = Image.blend(white, bg, 0.75)
    im.alpha_composite(bg, (0, H_ - bh))
    # person, beige wall faded into white at the edges
    ph = int(H_ * 0.52) if V_ else (H_ - 70 - 205); pw = int(ph * 0.78)
    p = ImageOps.fit(person, (pw, ph), centering=(0.5, 0.0)).convert("RGBA")
    m = Image.new("L", (pw, ph), 0); md = ImageDraw.Draw(m)
    for x in range(pw):
        e = min(x, pw - 1 - x) / (pw * 0.18); md.line([x, 0, x, ph], fill=int(255 * min(1, e)))
    p.putalpha(m)
    px = (W_ - pw) // 2 if V_ else W_ - pw - 70
    py = int(H_ * 0.40) if V_ else 205
    im.alpha_composite(p, (px, py))
    # texts
    s1 = 64 if V_ else 74
    t1 = text_img("ધોરાજીમાં કચરાના નામે", F900, s1, (45, 45, 45))
    o = outlined("₹32 લાખનો આક્ષેપ!", 84 if V_ else 92)
    if V_:
        lb = logo_box(260); im.alpha_composite(lb, ((W_ - lb.width) // 2, 30))
        y = 30 + lb.height + 30
        im.alpha_composite(t1, ((W_ - t1.width) // 2, y)); y += t1.height + 16
        o = o if o.width <= W_ - 40 else o.resize((W_ - 40, int(o.height * (W_ - 40) / o.width)), Image.LANCZOS)
        im.alpha_composite(o, ((W_ - o.width) // 2, y)); y += o.height + 10
        nt = navy_tilt("8,000 ટન કાગળ પર?", 58); im.alpha_composite(nt, (W_ - nt.width - 10, y))
    else:
        im.alpha_composite(t1, (60, 50))
        im.alpha_composite(o, (40, 60 + t1.height + 18))
        nt = navy_tilt("8,000 ટન કાગળ પર?", 70); im.alpha_composite(nt, (90, 60 + t1.height + o.height + 70))
        lb = logo_box(190); im.alpha_composite(lb, (W_ - lb.width - 30, 24))
    # bottom red bar
    bt = text_img("AAP નેતાનો આક્ષેપ, નગરપાલિકાનો પક્ષ બાકી", F900 if not V_ else H700, 50 if not V_ else 44, WHITE)
    bh2 = bt.height + 34; d = ImageDraw.Draw(im)
    d.rectangle([0, H_ - bh2, W_, H_], fill=RED); im.alpha_composite(bt, (40 if not V_ else (W_ - bt.width) // 2, H_ - bh2 + 17))
    # name tag on person
    nt2 = pill("ધાર્મિક માથુકિયા", H700, 40 if V_ else 34, NAVY, WHITE, 18, 8, 8)
    im.alpha_composite(nt2, (px + (pw - nt2.width) // 2, H_ - bh2 - nt2.height - 16))
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(110, 110, 110), width=8)
    return im.convert("RGB")

make(1280, 720).save(K + "work/thumb_16x9.jpg", quality=92)
make(1080, 1920).save(K + "work/cover_9x16.jpg", quality=92)
