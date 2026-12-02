"""kawan.emosi — gambar post Instagram "Fun Fact Psikologi" (feed, 4:5).

Pemakaian:  python3 funfact.py funfacts/ffNNN_<slug>.py
Hasil:      out/funfact/funfact-<SLUG>.jpg  (1080x1350 JPEG, siap untuk create_image_post)

File fun fact (lihat PANDUAN.md bagian 9) berisi:
  SLUG     = "NNN-<slug>"
  DATE     = "YYYY-MM-DD"
  CATEGORY = "<kategori bagian 2 PANDUAN>"  # topik acak, beda dari semua Reels
  BIG      = "90%"                # opsional: angka/kata besar (≤6 karakter); None bila tidak ada
  BIG_SUB  = "yakin benar"        # opsional: keterangan kecil di bawah angka besar
  LINES    = ["baris *sorot*", ...]  # 2–5 baris, ≤26 karakter/baris, *kata* = disorot kuning
  SOURCE   = "Sumber: Kruger dkk. (2005), JPSP"
  ART(ctx, cx, cy)                # opsional: ilustrasi di area atas (±900x380 px, pusat cx,cy)
  CAPTION  = "..."
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ke_lib as L
import cairo
from PIL import Image

FW, FH = 1080, 1350

def load(path):
    spec = importlib.util.spec_from_file_location("funfact", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def bulb(ctx, cx, cy, r):
    """ilustrasi bawaan: bola lampu ide dengan sinar."""
    for k in range(10):
        a = k * 2 * math.pi / 10
        ctx.move_to(cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35)
        ctx.line_to(cx + math.cos(a) * r * 1.7, cy + math.sin(a) * r * 1.7)
        ctx.set_source_rgba(*L.hexc(L.YELLOW, 0.8)); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*L.hexc(L.YELLOW)); ctx.fill()
    L.rounded_rect(ctx, cx - r * 0.45, cy + r * 0.85, r * 0.9, r * 0.5, r * 0.12)
    ctx.set_source_rgba(*L.hexc(L.LILAC)); ctx.fill()
    L.heart(ctx, cx, cy, r * 0.35, L.CORAL)

def make(path):
    ff = load(os.path.abspath(path))
    out = os.path.join(HERE, "out", "funfact"); os.makedirs(out, exist_ok=True)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, FW, FH); ctx = cairo.Context(surf)
    L.background(ctx, 3.0)
    # pil judul
    label = "FUN FACT PSIKOLOGI"
    L.set_font(ctx, 40); tw = ctx.text_extents(label).x_advance
    pw = tw + 130; px = (FW - pw) / 2; py = 70
    L.rounded_rect(ctx, px, py, pw, 82, 41); ctx.set_source_rgba(*L.hexc(L.CORAL)); ctx.fill()
    L.star4(ctx, px + 46, py + 41, 20, 1.0, L.PLUM1)
    ctx.set_source_rgba(*L.hexc(L.PLUM1)); ctx.move_to(px + 82, py + 55); ctx.show_text(label)
    # ilustrasi
    big = getattr(ff, "BIG", None)
    art_cy = 370 if big else 420
    art = getattr(ff, "ART", None)
    ctx.save()
    if art: art(ctx, FW / 2, art_cy)
    else: bulb(ctx, FW / 2, art_cy - 20, 110)
    ctx.restore()
    y = 620 if big else 700
    if big:
        L.set_font(ctx, 170); e = ctx.text_extents(big)
        ctx.move_to((FW - e.x_advance) / 2, y + 120); ctx.text_path(big)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*L.hexc(L.PLUM1, 0.9)); ctx.set_line_width(18); ctx.stroke_preserve()
        ctx.set_source_rgba(*L.hexc(L.YELLOW)); ctx.fill()
        sub = getattr(ff, "BIG_SUB", "")
        if sub:
            L.set_font(ctx, 40); e = ctx.text_extents(sub)
            ctx.set_source_rgba(1, 1, 1, 0.85); ctx.move_to((FW - e.x_advance) / 2, y + 185); ctx.show_text(sub)
        y += 230
    # teks fakta
    n = len(ff.LINES)
    size = 58 if max(len(l.replace("*", "")) for l in ff.LINES) <= 26 else 52
    block_h = n * size * 1.28
    L.rich_lines(ctx, ff.LINES, y + block_h / 2 + 10, size, 10.0, -5.0)
    # sumber + akun
    L.set_font(ctx, 30, bold=False); e = ctx.text_extents(ff.SOURCE)
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.move_to((FW - e.x_advance) / 2, 1205); ctx.show_text(ff.SOURCE)
    handle = "@kawan.emosi"
    L.set_font(ctx, 38); e = ctx.text_extents(handle)
    hx = (FW - e.x_advance) / 2 + 22
    L.heart(ctx, hx - 36, 1268, 16, L.CORAL)
    ctx.set_source_rgba(*L.hexc(L.CORAL)); ctx.move_to(hx, 1282); ctx.show_text(handle)
    png = f"{out}/_ff.png"; surf.write_to_png(png)
    jpg = f"{out}/funfact-{ff.SLUG}.jpg"
    Image.open(png).convert("RGB").save(jpg, quality=92); os.remove(png)
    print("FUNFACT:", jpg)
    return jpg

if __name__ == "__main__":
    make(sys.argv[1])
