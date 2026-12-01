"""kawan.emosi — pustaka gambar & animasi (Cairo).
Dasar (easing, teks, pil ajakan kirim) diwarisi dari ke_base.py (salinan kf_lib kawan.fakta),
lalu latar, header, palet, dan KARAKTER MANUSIA 2D ditimpa/ditambah di sini.
"""
from ke_base import *
import ke_base as _B

# ---------- palet kawan.emosi (hangat, lembut) ----------
PLUM1 = "#1E1030"; PLUM2 = "#4A2560"
CORAL = "#FF8A80"; PEACH = "#FFB38A"; LILAC = "#C9A7FF"; MINT = "#7EE0C3"; SKY = "#7FC8FF"
YELLOW = "#FFD54A"; PINK = "#FF7AA2"; WHITE = "#FFFFFF"
NAVY1 = PLUM1; NAVY2 = PLUM2          # outline teks & pil ikut warna plum
_B.NAVY1 = PLUM1; _B.NAVY2 = PLUM2     # dipakai rich_lines / send_pill di ke_base

SKIN = ["#F6CFA8", "#E8B48A", "#C98D63", "#9A6342"]
HAIR = ["#2B1B17", "#4A2E22", "#1B1B2F", "#7A4A2A"]
SHIRT = [CORAL, MINT, SKY, LILAC, PEACH, "#FFD54A", "#F06292", "#81C784"]

LABEL = "PSIKOLOGI SEHARI-HARI"

random.seed(21)
BOKEH = [(random.uniform(0, W), random.uniform(0, H), random.uniform(14, 46), random.uniform(6, 22),
          random.uniform(0, 6.28), random.choice([CORAL, LILAC, PEACH, MINT])) for _ in range(26)]

def background(ctx, gt):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(PLUM2)); g.add_color_stop_rgba(1, *hexc(PLUM1))
    ctx.set_source(g); ctx.paint()
    rg = cairo.RadialGradient(W / 2, 760, 60, W / 2, 760, 820)
    rg.add_color_stop_rgba(0, *hexc("#B0508A", 0.30)); rg.add_color_stop_rgba(1, *hexc("#B0508A", 0))
    ctx.set_source(rg); ctx.paint()
    for (x, y, r, sp, ph, col) in BOKEH:
        yy = (y - gt * sp) % H
        ctx.set_source_rgba(*hexc(col, 0.07 + 0.04 * math.sin(gt * 1.5 + ph)))
        ctx.arc(x + 14 * math.sin(gt * 0.5 + ph), yy, r, 0, 2 * math.pi); ctx.fill()

def header(ctx, gt, total):
    set_font(ctx, 38)
    ext = ctx.text_extents(LABEL)
    pw = ext.x_advance + 120; px = (W - pw) / 2; py = 150
    rounded_rect(ctx, px, py, pw, 76, 38); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
    # ikon hati kecil di pil
    heart(ctx, px + 42, py + 40, 15, PLUM1, 1.0)
    ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(px + 72, py + 52); ctx.show_text(LABEL)
    bw = 520; bx = (W - bw) / 2; by = 258
    rounded_rect(ctx, bx, by, bw, 10, 5); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    rounded_rect(ctx, bx, by, max(10, bw * gt / total), 10, 5); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()

# ---------- bentuk dasar ----------
def heart(ctx, x, y, r, col=PINK, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(r, r)
    ctx.move_to(0, 0.95)
    ctx.curve_to(-1.25, 0.1, -1.0, -1.05, 0, -0.45)
    ctx.curve_to(1.0, -1.05, 1.25, 0.1, 0, 0.95); ctx.close_path()
    ctx.restore(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def star4(ctx, x, y, r, a=1.0, col=YELLOW, rot=0.0):
    """bintang 4 sudut (kilau)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    pts = []
    for k in range(8):
        ang = -math.pi / 2 + k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.28
        pts.append((rr * math.cos(ang), rr * math.sin(ang)))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def sweat(ctx, x, y, r, a=1.0):
    draw_drop(ctx, x, y, r, a, col=SKY)

def shadow(ctx, x, y, w, a=0.35):
    ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.18)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, a); ctx.fill()

def bubble(ctx, x, y, w, h, tail=(0, 1), a=1.0, col=WHITE, thought=False):
    """balon ucapan (tail = arah ekor relatif) atau balon pikiran (thought=True)."""
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, min(w, h) * 0.35)
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    tx, ty = tail
    if thought:
        for k, rr in enumerate((h * 0.13, h * 0.08)):
            ctx.arc(x + tx * (w * 0.25 + k * h * 0.22), y + ty * (h / 2 + h * 0.15 + k * h * 0.25), rr, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    else:
        bx = x + tx * w * 0.2
        ctx.move_to(bx - h * 0.14, y + ty * h * 0.4); ctx.line_to(bx + h * 0.14, y + ty * h * 0.4)
        ctx.line_to(bx + tx * h * 0.35, y + ty * (h / 2 + h * 0.3)); ctx.close_path()
        ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def spotlight(ctx, top_x, top_y, floor_x, floor_y, half_w, a=1.0, col="#FFF3C4"):
    """kerucut lampu sorot dari atas ke lantai."""
    g = cairo.LinearGradient(0, top_y, 0, floor_y)
    g.add_color_stop_rgba(0, *hexc(col, 0.55 * a)); g.add_color_stop_rgba(1, *hexc(col, 0.12 * a))
    ctx.move_to(top_x - 30, top_y); ctx.line_to(top_x + 30, top_y)
    ctx.line_to(floor_x + half_w, floor_y); ctx.line_to(floor_x - half_w, floor_y); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(floor_x, floor_y); ctx.scale(half_w, half_w * 0.2)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(col, 0.35 * a)); ctx.fill()
    # lampu
    rounded_rect(ctx, top_x - 55, top_y - 50, 110, 60, 18); ctx.set_source_rgba(*hexc("#3A2550", a)); ctx.fill()
    ctx.arc(top_x, top_y + 4, 34, 0, math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def phone(ctx, x, y, s, a=1.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -0.3, -0.5, 0.6, 1.0, 0.1); ctx.set_source_rgba(*hexc("#2E2440", a)); ctx.fill()
    rounded_rect(ctx, -0.24, -0.42, 0.48, 0.82, 0.06); ctx.set_source_rgba(*hexc(SKY, a * (0.7 + 0.3 * glow))); ctx.fill()
    ctx.restore()

# ---------- KARAKTER MANUSIA ----------
class Person:
    """Deskripsi tampilan satu karakter. hair_style: short | long | bun | curly | hijab | spiky"""
    def __init__(self, skin=SKIN[1], hair=HAIR[0], hair_style="short", shirt=CORAL, pants="#3B3355",
                 hijab=None, shirt_icon=None):
        self.skin = skin; self.hair = hair; self.hair_style = hair_style
        self.shirt = shirt; self.pants = pants; self.hijab = hijab or LILAC; self.shirt_icon = shirt_icon

def _darker(hexcol, k=0.78):
    r, g, b, _ = hexc(hexcol)
    return (r * k, g * k, b * k)

def draw_head(ctx, p, gt, mood="neutral", look=0.0, talk=0.0, blink=True, blush=0.4, a=1.0):
    """kepala di pusat (0,0), radius 1 (unit lokal)."""
    # rambut belakang / hijab
    if p.hair_style == "long":
        rounded_rect(ctx, -1.18, -1.15, 2.36, 2.55, 0.9); ctx.set_source_rgba(*hexc(p.hair, a)); ctx.fill()
    elif p.hair_style == "bun":
        ctx.arc(0, -1.25, 0.45, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(p.hair, a)); ctx.fill()
    elif p.hair_style == "hijab":
        ctx.arc(0, -0.05, 1.3, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(p.hijab, a)); ctx.fill()
        ctx.move_to(-1.3, 0.0); ctx.curve_to(-1.5, 1.4, -1.2, 1.9, 0, 2.0)
        ctx.curve_to(1.2, 1.9, 1.5, 1.4, 1.3, 0.0); ctx.close_path(); ctx.fill()
    # telinga
    if p.hair_style != "hijab":
        for ex in (-1, 1):
            ctx.arc(ex * 0.98, 0.1, 0.2, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(p.skin, a)); ctx.fill()
    # wajah
    fr = 0.9 if p.hair_style == "hijab" else 1.0
    ctx.save(); ctx.scale(1, 1.04); ctx.arc(0, 0.02, fr, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(p.skin, a)); ctx.fill()
    # rambut depan
    ctx.set_source_rgba(*hexc(p.hair, a))
    if p.hair_style in ("short", "long", "bun"):
        ctx.move_to(-1.08, 0.1)
        ctx.curve_to(-1.22, -1.52, 1.22, -1.52, 1.08, 0.1)
        ctx.curve_to(0.9, -0.35, 0.5, -0.55, 0.15, -0.42)
        ctx.curve_to(-0.3, -0.3, -0.75, -0.45, -1.04, 0.05)
        ctx.close_path(); ctx.fill()
    elif p.hair_style == "spiky":
        ctx.move_to(-1.05, 0.0)
        pts = [(-1.1, -0.7), (-0.75, -0.95), (-0.6, -1.3), (-0.25, -1.05), (0.0, -1.4), (0.3, -1.05), (0.65, -1.3), (0.8, -0.9), (1.12, -0.7), (1.05, 0.0)]
        for q in pts: ctx.line_to(*q)
        ctx.curve_to(0.8, -0.45, -0.8, -0.45, -1.05, 0.0); ctx.close_path(); ctx.fill()
    elif p.hair_style == "curly":
        for k in range(9):
            ang = math.pi + k * math.pi / 8
            ctx.arc(0.95 * math.cos(ang), -0.15 + 0.95 * math.sin(ang), 0.36, 0, 2 * math.pi); ctx.fill()
    elif p.hair_style == "hijab":
        ctx.set_source_rgba(*hexc(p.hijab, a))
        ctx.move_to(-0.97, 0.1); ctx.curve_to(-1.12, -1.4, 1.12, -1.4, 0.97, 0.1)
        ctx.curve_to(0.7, -0.5, -0.7, -0.5, -0.95, 0.05); ctx.close_path(); ctx.fill()
    # mata
    blink_now = blink and ((gt * 0.9) % 3.7) < 0.12
    ex_, ey = 0.36, 0.08
    lk = 0.09 * look
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ink = hexc("#2A1A2E", a)
    for sx in (-1, 1):
        x = sx * ex_
        ctx.set_source_rgba(*ink)
        if mood in ("happy", "blush", "love"):
            ctx.set_line_width(0.085)
            ctx.arc(x, ey + 0.05, 0.13, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        elif mood == "calm":
            ctx.set_line_width(0.075)
            ctx.arc(x, ey - 0.02, 0.13, math.pi * 0.15, math.pi * 0.85); ctx.stroke()
        elif mood == "shock":
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, ey, 0.2, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*ink); ctx.arc(x + lk, ey, 0.1, 0, 2 * math.pi); ctx.fill()
        elif blink_now:
            ctx.set_line_width(0.07); ctx.move_to(x - 0.11, ey); ctx.line_to(x + 0.11, ey); ctx.stroke()
        else:
            ctx.save(); ctx.translate(x + lk, ey); ctx.scale(0.11, 0.14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x + lk + 0.035, ey - 0.05, 0.035, 0, 2 * math.pi); ctx.fill()
        # alis
        ctx.set_source_rgba(*hexc(p.hair if p.hair_style != "hijab" else "#3A2A2A", a)); ctx.set_line_width(0.07)
        if mood in ("sad", "worried"):
            ctx.move_to(x - sx * 0.14, ey - 0.36); ctx.line_to(x + sx * 0.12, ey - 0.26); ctx.stroke()
        elif mood == "angry":
            ctx.move_to(x - sx * 0.14, ey - 0.25); ctx.line_to(x + sx * 0.12, ey - 0.36); ctx.stroke()
        elif mood == "shock":
            ctx.arc(x, ey - 0.2, 0.18, math.pi * 1.2, math.pi * 1.8); ctx.stroke()
        else:
            ctx.move_to(x - 0.13, ey - 0.3); ctx.line_to(x + 0.13, ey - 0.3); ctx.stroke()
    # pipi
    if blush > 0 or mood in ("blush", "love"):
        b = max(blush, 0.9 if mood in ("blush", "love") else 0)
        for sx in (-1, 1):
            ctx.save(); ctx.translate(sx * 0.55, 0.36); ctx.scale(0.17, 0.1); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(1, 0.45, 0.55, 0.45 * b * a); ctx.fill()
    # mulut
    ctx.set_source_rgba(*ink); ctx.set_line_width(0.07)
    my = 0.48
    if talk > 0.05 and mood not in ("shock",):
        ctx.save(); ctx.translate(0, my); ctx.scale(0.16, 0.05 + 0.12 * talk); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#7A2E3B", a)); ctx.fill()
    elif mood in ("happy", "blush", "love", "calm"):
        ctx.arc(0, my - 0.1, 0.2, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    elif mood in ("sad",):
        ctx.arc(0, my + 0.15, 0.17, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
    elif mood == "worried":
        ctx.move_to(-0.17, my + 0.02)
        ctx.curve_to(-0.08, my - 0.06, 0.0, my + 0.08, 0.08, my); ctx.curve_to(0.12, my - 0.04, 0.15, my, 0.18, my + 0.02); ctx.stroke()
    elif mood == "shock":
        ctx.save(); ctx.translate(0, my + 0.04); ctx.scale(0.12, 0.16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#7A2E3B", a)); ctx.fill()
    elif mood == "angry":
        ctx.move_to(-0.16, my + 0.04); ctx.line_to(0.16, my + 0.04); ctx.stroke()
    else:
        ctx.arc(0, my - 0.06, 0.13, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    if mood == "worried":
        sweat(ctx, 0.95, -0.35 + 0.05 * math.sin(gt * 4), 0.12, a)
    if mood == "love":
        for k in range(3):
            ph = (gt * 0.6 + k / 3) % 1
            heart(ctx, -0.9 + k * 0.9, -1.3 - ph * 0.8, 0.18, PINK, a * (1 - ph))

ARM = {  # (siku, tangan) untuk lengan KANAN; lengan kiri dicerminkan
    "down":  ((1.12, -3.35), (1.18, -2.45)),
    "wave":  ((1.55, -4.55), (1.75, -5.65)),
    "think": ((1.25, -3.45), (0.42, -4.95)),
    "cover": ((1.25, -4.1), (0.42, -5.45)),
    "hug":   ((1.05, -3.6), (-0.45, -3.95)),
    "point": ((1.5, -4.05), (2.3, -4.35)),
    "phone": ((1.1, -3.3), (0.45, -3.85)),
    "chest": ((1.05, -3.5), (0.3, -3.95)),
    "up":    ((1.45, -4.9), (1.6, -6.0)),
    "hip":   ((1.55, -3.55), (0.95, -3.0)),
}

def draw_person(ctx, p, x, y, s, gt, mood="neutral", arms=("down", "down"), look=0.0, talk=0.0,
                bob=1.0, breathe=0.0, lean=0.0, a=1.0, blush=0.35, phase=0.0, walk=0.0):
    """Gambar orang berdiri. (x,y) = titik kaki di lantai, s = piksel per unit (tinggi ±7 unit).
    walk: >0 animasi melangkah. breathe: 0..1 dada mengembang. lean: miring badan (radian)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    by = -0.06 * bob * abs(math.sin(gt * 2.2 + phase))
    # kaki
    for sx in (-1, 1):
        sw = walk * 0.35 * math.sin(gt * 8 + phase + (0 if sx < 0 else math.pi))
        ctx.save(); ctx.translate(sx * 0.42, -2.3 + by); ctx.rotate(sw)
        rounded_rect(ctx, -0.29, 0, 0.58, 2.2, 0.26); ctx.set_source_rgba(*hexc(p.pants, a)); ctx.fill()
        ctx.save(); ctx.translate(0.06 * sx, 2.22); ctx.scale(0.42, 0.2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc("#2A1A2E", a)); ctx.fill()
        ctx.restore()
    ctx.translate(0, by); ctx.rotate(lean)
    br = 1 + 0.06 * breathe
    # badan
    ctx.save(); ctx.translate(0, -2.1); ctx.scale(br, 1)
    ctx.move_to(-1.0, 0); ctx.line_to(-1.0, -1.9)
    ctx.curve_to(-1.0, -2.55, -0.55, -2.65, 0, -2.65)
    ctx.curve_to(0.55, -2.65, 1.0, -2.55, 1.0, -1.9); ctx.line_to(1.0, 0)
    ctx.curve_to(0.6, 0.12, -0.6, 0.12, -1.0, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(p.shirt, a)); ctx.fill()
    # kerah
    ctx.move_to(-0.35, -2.62); ctx.curve_to(-0.2, -2.25, 0.2, -2.25, 0.35, -2.62)
    ctx.set_source_rgba(*_darker(p.shirt), a); ctx.set_line_width(0.09); ctx.stroke()
    if p.shirt_icon:
        p.shirt_icon(ctx, 0, -1.25, gt, a)
    ctx.restore()
    # leher + kepala
    rounded_rect(ctx, -0.24, -5.0, 0.48, 0.5, 0.15); ctx.set_source_rgba(*hexc(p.skin, a)); ctx.fill()
    ctx.save(); ctx.translate(0, -5.85); ctx.rotate(0.05 * math.sin(gt * 1.3 + phase) + lean * 0.3)
    draw_head(ctx, p, gt + phase, mood, look, talk, True, blush, a)
    ctx.restore()
    # lengan
    for sx, pose in ((-1, arms[0]), (1, arms[1])):
        (ex, ey), (hx, hy) = ARM[pose]
        wob = 0.05 * math.sin(gt * 2 + phase + sx)
        if pose == "wave": hx += 0.25 * math.sin(gt * 9 + phase)
        if pose == "down": hx += walk * 0.3 * math.sin(gt * 8 + phase + (math.pi if sx < 0 else 0))
        sxp = 0.82 * sx * br
        ctx.move_to(sxp, -4.3)
        ctx.curve_to(sx * ex, ey + wob, sx * ex, ey + wob, sx * hx, hy + wob)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(0.5); ctx.set_source_rgba(*_darker(p.shirt, 0.9), a); ctx.stroke()
        ctx.arc(sx * hx, hy + wob, 0.27, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(p.skin, a)); ctx.fill()
        if pose == "phone" and sx == 1:
            phone(ctx, sx * hx - 0.05, hy + wob - 0.35, 1.0, a, 0.5 + 0.5 * math.sin(gt * 3))
    ctx.restore()

def draw_bust(ctx, p, x, y, s, gt, mood="neutral", look=0.0, talk=0.0, phase=0.0, a=1.0, turn=0.0):
    """orang dari bahu ke atas (untuk penonton / kerumunan). (x,y) = dasar bahu.
    turn: 0 = menghadap kamera, 1 = membelakangi (hanya rambut terlihat)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.translate(0, -0.05 * abs(math.sin(gt * 1.8 + phase)))
    ctx.move_to(-1.35, 0); ctx.curve_to(-1.35, -1.3, -0.8, -1.45, 0, -1.45)
    ctx.curve_to(0.8, -1.45, 1.35, -1.3, 1.35, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(p.shirt, a)); ctx.fill()
    rounded_rect(ctx, -0.24, -1.9, 0.48, 0.55, 0.15); ctx.set_source_rgba(*hexc(p.skin, a)); ctx.fill()
    ctx.save(); ctx.translate(0, -2.7)
    if turn > 0.5:
        col = p.hijab if p.hair_style == "hijab" else p.hair
        ctx.arc(0, 0, 1.06, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
        if p.hair_style == "bun":
            ctx.arc(0, -1.2, 0.45, 0, 2 * math.pi); ctx.fill()
    else:
        draw_head(ctx, p, gt + phase, mood, look, talk, True, 0.3, a)
    ctx.restore(); ctx.restore()

# ---------- ikon kecil ----------
def people_icon(ctx, x, y, s, col, a=1.0):
    ctx.arc(x, y - s * 1.15, s * 0.5, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.move_to(x - s * 0.85, y + s * 0.6); ctx.curve_to(x - s * 0.85, y - s * 0.6, x + s * 0.85, y - s * 0.6, x + s * 0.85, y + s * 0.6)
    ctx.close_path(); ctx.fill()

def breath_ring(ctx, x, y, r, k, a=1.0, col=MINT):
    """lingkaran napas: k 0..1 (mengembang)."""
    for i in range(3):
        rr = r * (0.6 + 0.4 * k) * (1 + i * 0.18)
        ctx.arc(x, y, rr, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(col, a * (0.35 - i * 0.1))); ctx.set_line_width(10 - i * 3); ctx.stroke()
