import sys; sys.path.insert(0, "/root/kawan-emosi")
from ke_lib import *

def bg(ctx, w, h, cx, cy, rad):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgba(0, *hexc(PLUM2)); g.add_color_stop_rgba(1, *hexc(PLUM1)); ctx.set_source(g); ctx.paint()
    rg = cairo.RadialGradient(cx, cy, 10, cx, cy, rad)
    rg.add_color_stop_rgba(0, *hexc("#C05A93", 0.55)); rg.add_color_stop_rgba(1, *hexc("#C05A93", 0)); ctx.set_source(rg); ctx.paint()

def bokeh(ctx, w, h, n, seed, rmin, rmax):
    random.seed(seed)
    for _ in range(n):
        ctx.arc(random.uniform(0, w), random.uniform(0, h), random.uniform(rmin, rmax), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(random.choice([CORAL, LILAC, PEACH, MINT]), random.uniform(0.06, 0.14))); ctx.fill()

GIRL = Person(SKIN[0], HAIR[0], "long", CORAL)
BOY = Person(SKIN[2], HAIR[1], "short", MINT)
HIJ = Person(SKIN[1], HAIR[0], "hijab", PEACH, hijab=LILAC)
CUR = Person(SKIN[3], HAIR[2], "curly", SKY)
BUN = Person(SKIN[1], HAIR[3], "bun", YELLOW)

def text_c(ctx, txt, x, y, size, col, outline=None, bold=True):
    set_font(ctx, size, bold); e = ctx.text_extents(txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    if outline:
        ctx.set_source_rgba(*hexc(outline)); ctx.set_line_width(size * 0.16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    return e.x_advance

def logo_text(ctx, x, y, size):
    """'kawan.emosi' dengan titik berbentuk hati."""
    set_font(ctx, size)
    a = ctx.text_extents("kawan").x_advance; b = ctx.text_extents("emosi").x_advance
    gap = size * 0.42; tot = a + gap + b; x0 = x - tot / 2
    for txt, xx, col in (("kawan", x0, WHITE), ("emosi", x0 + a + gap, CORAL)):
        ctx.move_to(xx, y); ctx.text_path(txt)
        ctx.set_source_rgba(*hexc(PLUM1)); ctx.set_line_width(size * 0.14); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
        ctx.set_source_rgba(*hexc(col)); ctx.fill()
    heart(ctx, x0 + a + gap / 2, y - size * 0.09, size * 0.13, YELLOW)

# ---------- FOTO PROFIL 1080x1080 ----------
S = 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); ctx = cairo.Context(surf)
bg(ctx, S, S, S / 2, S * 0.45, 620); bokeh(ctx, S, S, 14, 3, 20, 60)
ctx.arc(S / 2, S / 2, 455, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
# dua sahabat (kawan) saling bersandar + hati di tengah atas
for p, x, lean, mood in ((GIRL, 355, 0.08, "happy"), (BOY, 725, -0.08, "happy")):
    ctx.save(); ctx.translate(x, 1190); ctx.rotate(lean); draw_bust(ctx, p, 0, 0, 145, 0.4, mood); ctx.restore()
heart(ctx, 540, 300, 92, PINK)
heart(ctx, 540, 300, 92 * 0.62, CORAL)
star4(ctx, 380, 265, 34, 1, YELLOW, 0.2); star4(ctx, 705, 240, 26, 1, YELLOW, -0.2)
surf.write_to_png("/home/claude/branding/kawan-emosi-foto-profil.png")

# pratinjau lingkaran kecil (seperti tampilan IG)
prev = cairo.ImageSurface(cairo.FORMAT_ARGB32, 220, 220); pc = cairo.Context(prev)
pc.set_source_rgb(1, 1, 1); pc.paint()
pc.arc(110, 110, 100, 0, 2 * math.pi); pc.clip(); pc.scale(200 / S, 200 / S); pc.translate(10 * S / 200, 10 * S / 200)
pc.set_source_surface(surf, 0, 0); pc.paint()
prev.write_to_png("/home/claude/branding/_preview_kecil.png")

# ---------- BANNER YOUTUBE 2560x1440 (area aman 1546x423 di tengah) ----------
BW, BH = 2560, 1440
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH); ctx = cairo.Context(surf)
bg(ctx, BW, BH, BW / 2, BH / 2, 1300); bokeh(ctx, BW, BH, 60, 9, 18, 70)
# lantai lembut
ctx.save(); ctx.translate(BW / 2, 1000); ctx.scale(1500, 120); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
# karakter di kiri & kanan area aman (tinggi area aman: y 508–931)
cast = [(GIRL, 380, "happy", ("down", "wave")), (HIJ, 600, "blush", ("chest", "chest")),
        (CUR, 1960, "happy", ("hug", "hug")), (BOY, 2180, "happy", ("wave", "down"))]
for i, (p, x, mood, arms) in enumerate(cast):
    shadow(ctx, x, 925, 70, 0.25)
    draw_person(ctx, p, x, 920, 58, 0.3 + i, mood, arms, bob=0)
heart(ctx, 600, 500, 26, PINK); heart(ctx, 1960, 505, 22, PINK)
star4(ctx, 360, 500, 22, 1, YELLOW); star4(ctx, 2200, 495, 24, 1, YELLOW)
logo_text(ctx, BW / 2, 705, 140)
text_c(ctx, "Psikologi sehari-hari, biar makin kenal diri sendiri", BW / 2, 800, 44, WHITE, PLUM1)
# pil jadwal
set_font(ctx, 36); lab = "VIDEO BARU SETIAP HARI  •  12.00 & 19.30 WIB"
e = ctx.text_extents(lab); pw = e.x_advance + 90
rounded_rect(ctx, BW / 2 - pw / 2, 845, pw, 66, 33); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(BW / 2 - e.x_advance / 2, 890); ctx.show_text(lab)
surf.write_to_png("/home/claude/branding/kawan-emosi-banner-youtube.png")

# pratinjau area aman (untuk dicek)
chk = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH); cc = cairo.Context(chk)
cc.set_source_surface(surf, 0, 0); cc.paint()
cc.rectangle((BW - 1546) / 2, (BH - 423) / 2, 1546, 423); cc.set_source_rgba(0, 1, 0, 1); cc.set_line_width(4); cc.stroke()
chk.write_to_png("/home/claude/branding/_cek_area_aman.png")
