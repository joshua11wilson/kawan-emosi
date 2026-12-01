"""kawan.emosi — gambar Instagram Story (thumbnail) untuk satu episode.

Pemakaian:  python3 story.py episodes/epNNN_xxx.py
Hasil:      out/<SLUG>/story-<SLUG>.jpg  (1080x1920 JPEG, siap untuk create_story)

Isi gambar: badge "VIDEO BARU", visual adegan 1 episode (frame ke STORY_TIME detik, default 1.0),
teks hook adegan 1, dan pil ajakan "Tonton videonya di Reels". Area atas (<250 px) dan
bawah (>1680 px) dikosongkan karena tertutup UI Instagram Story.
"""
import sys, os, math, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ke_lib as L
import cairo
from PIL import Image

def load_ep(path):
    spec = importlib.util.spec_from_file_location("episode", path)
    ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
    return ep

def play_icon(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*L.hexc(col)); ctx.fill()
    ctx.move_to(x - r * 0.3, y - r * 0.45); ctx.line_to(x + r * 0.5, y); ctx.line_to(x - r * 0.3, y + r * 0.45); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def pill(ctx, text, cy, bg, fg, size, icon=None):
    L.set_font(ctx, size); tw = ctx.text_extents(text).x_advance
    pad_l = size * 1.9 if icon else size * 0.9
    w = tw + pad_l + size * 0.9; h = size * 2.0; x = (L.W - w) / 2
    L.rounded_rect(ctx, x, cy - h / 2, w, h, h / 2); ctx.set_source_rgba(*L.hexc(bg)); ctx.fill()
    if icon: icon(x + size * 1.05, cy)
    ctx.set_source_rgba(*L.hexc(fg)); ctx.move_to(x + pad_l, cy + size * 0.36); ctx.show_text(text)

def make_story(ep_path):
    ep = load_ep(ep_path)
    out = os.path.join(HERE, "out", ep.SLUG); os.makedirs(out, exist_ok=True)
    t = getattr(ep, "STORY_TIME", 1.0)
    ep.B2 = 1e9  # tampilkan kondisi awal adegan 1 (sebelum kalimat kedua)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, L.W, L.H); ctx = cairo.Context(surf)
    L.background(ctx, t)
    # visual adegan 1, sedikit diturunkan agar ada ruang untuk badge
    ctx.save(); ctx.translate(0, 70); ep.SCENES[0](ctx, t, t); ctx.restore()
    # badge atas
    pill(ctx, "VIDEO BARU!", 300, L.CORAL, L.PLUM1, 46,
         icon=lambda x, y: L.heart(ctx, x, y + 2, 20, L.PLUM1))
    # hook adegan 1 (teks besar)
    lines = getattr(ep, "STORY_TEXT", None) or ep.TEXTS[0][0][1]
    size = 76 if max(len(l.replace("*", "")) for l in lines) < 24 else 68
    L.rich_lines(ctx, lines, 1425, size, 10.0, -5.0)
    # ajakan tonton
    pill(ctx, "Tonton videonya di Reels", 1630, L.WHITE, L.PLUM1, 42,
         icon=lambda x, y: play_icon(ctx, x, y, 26, L.CORAL))
    png = f"{out}/_story.png"; surf.write_to_png(png)
    jpg = f"{out}/story-{ep.SLUG}.jpg"
    Image.open(png).convert("RGB").save(jpg, quality=92); os.remove(png)
    print("STORY:", jpg)
    return jpg

if __name__ == "__main__":
    make_story(os.path.abspath(sys.argv[1]))
