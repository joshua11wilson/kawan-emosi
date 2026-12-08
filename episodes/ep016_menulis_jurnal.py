"""Episode 016 — Kenapa menulis (jurnal/expressive writing) bikin lega.
Sumber:
(1) Pennebaker & Beall (1986), J. Abnormal Psychology: 46 mahasiswa sehat menulis tentang pengalaman berat/traumatis
    ATAU topik sepele, 15 menit, 4 hari berturut-turut. Selama 6 bulan sesudahnya, kelompok yang menulis pengalaman
    berat lebih jarang mengunjungi pusat kesehatan kampus. Dicek di Harvard Health ("Writing about emotions may ease
    stress and trauma") & VA Whole Health "Therapeutic Journaling" (15-20 menit, 4 hari berturut-turut; lebih sedikit
    kunjungan ke pusat kesehatan dalam 6 bulan). Catatan: sesaat setelah menulis, perasaan bisa sedikit lebih sedih
    (normal, biasanya beberapa menit/jam); VA: bila memicu emosi yang terlalu kuat, berhenti dulu.
(2) Lieberman et al. (2007), Psychological Science, "Putting feelings into words: affect labeling disrupts amygdala
    activity in response to affective stimuli" (UCLA; 30 partisipan). Menamai perasaan -> respons amigdala menurun,
    korteks prefrontal ventrolateral kanan lebih aktif. Dicek di judul PubMed 17576282 & rilis UCLA Health (2007).
    Efeknya "likely to be modest" -> narasi memakai "lebih tenang", bukan klaim besar.
Keamanan: tidak menjanjikan menyembuhkan; tips menyertakan "kalau terlalu berat, berhenti dulu"; caption mengajak ke
profesional bila perasaan berat bertahan lama.
"""
from ke_lib import *

TITLE = "Pikiran Ruwet, Ditulis Kok Lega?"
YT_TITLE = "Menulis Jurnal: Kenapa Pikiran Ruwet Jadi Lega? #shorts"
SLUG = "016-menulis-jurnal"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan mental sehari-hari"

LINES = [
 "Pernah pikiran ruwet banget, terus pas ditulis, kok jadi lega?",
 "Itu bukan perasaanmu doang. Ada risetnya.",
 "Psikolog James Pennebaker minta mahasiswa menulis soal pengalaman berat, lima belas menit, empat hari.",
 "Enam bulan kemudian, mereka lebih jarang ke klinik kampus, dibanding yang menulis hal biasa.",
 "Riset UCLA juga menemukan, menamai perasaan bikin amigdala, alarm emosi di otak, lebih tenang.",
 "Coba tulis bebas lima belas menit. Nggak usah rapi. Kalau terlalu berat, berhenti dulu.",
 "Kirim ke teman yang lagi banyak pikiran, dan follow kawan emosi. Jadi, pernah pikiran ruwet banget,",
]
RATE = "+15%"
MIN_DUR = [3.2, 2.8, 5.2, 4.8, 5.0, 5.0, 5.2]
SEND_CTA = "Kirim ke teman yang banyak pikiran!"

TEXTS = [
 [(0, ["Pikiran *ruwet*,", "ditulis kok *lega*?"])],
 [(0, ["Bukan perasaanmu doang,", "ada *risetnya*"])],
 [(0, ["Pennebaker (1986)"]), (0.4, ["Tulis pengalaman berat", "*15 menit* x *4 hari*"])],
 [(0, ["*6 bulan* kemudian"]), (0.3, ["lebih *jarang* ke", "klinik kampus"])],
 [(0, ["Riset UCLA (2007)"]), (0.35, ["*Menamai perasaan*", "bikin *amigdala* lebih tenang"])],
 [(0, ["Tulis bebas *15 menit*,", "nggak usah rapi"]), (0.55, ["Terlalu berat?", "*Berhenti dulu*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, pikiran ruwet..."])],
]
B2 = 0.0

CAPTION = """Pernah pikiran ruwet banget, terus pas ditulis kok jadi lega? 📝

Itu bukan perasaanmu doang. Psikolog James Pennebaker (Pennebaker & Beall, 1986) meminta mahasiswa menulis tentang pengalaman berat yang mereka alami selama 15 menit, 4 hari berturut-turut. Kelompok lain menulis hal-hal biasa. Selama 6 bulan sesudahnya, kelompok yang menulis perasaan terdalamnya lebih jarang berkunjung ke klinik kesehatan kampus.

Riset UCLA (Lieberman dkk., 2007) juga menemukan bahwa saat kita menamai perasaan ("aku sedih", "aku kesal"), respons amigdala, bagian otak yang jadi alarm emosi, menurun. Efeknya memang tidak besar, tapi menulis bisa jadi cara sederhana untuk menata isi kepala.

💡 Tips: tulis bebas 15 menit tentang apa yang kamu pikirkan dan rasakan. Nggak perlu rapi, nggak perlu dibaca orang lain. Wajar kalau sesaat setelahnya terasa agak sedih. Tapi kalau menulis malah bikin perasaan terlalu berat, berhenti dulu dan lakukan hal yang menenangkan.

Kalau perasaan berat itu bertahan lama dan mengganggu keseharian, jangan ragu cerita ke psikolog atau layanan kesehatan terdekat.

Kamu lebih suka nulis di buku atau di HP? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #jurnal #journaling #overthinking #selflove #selfcare"""

# ---------- karakter ----------
NARA = Person(SKIN[2], HAIR[1], "long", LILAC, pants="#2F3A5A")   # tokoh utama


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def scribble(ctx, x, y, r, gt, a=1.0, k=0.0, col=PLUM1):
    """benang kusut (pikiran ruwet). k 0..1 = makin terurai menjadi garis lurus."""
    ctx.set_line_width(9); ctx.set_line_cap(1); ctx.set_line_join(1)
    ctx.set_source_rgba(*hexc(col, a))
    n = 90
    for i in range(n):
        u = i / (n - 1)
        ang = u * 6 * math.pi + gt * 0.8
        rr = r * (0.35 + 0.6 * abs(math.sin(u * 7.3 + 1.1)))
        px = x + rr * math.cos(ang); py = y + rr * math.sin(ang * 1.3)
        lx = x - r + 2 * r * u; ly = y + (int(u * 4) - 1.5) * r * 0.35
        qx = px + (lx - px) * k; qy = py + (ly - py) * k
        if i == 0: ctx.move_to(qx, qy)
        else: ctx.line_to(qx, qy)
    ctx.stroke()

def notebook(ctx, x, y, s, a=1.0, lines=1.0, rot=0.0):
    """buku catatan terbuka dengan garis tulisan (lines 0..1 = seberapa terisi)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sx in (-1, 1):
        rounded_rect(ctx, -1.0 if sx < 0 else 0.0, -0.7, 1.0, 1.4, 0.08)
        ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PEACH, a)); ctx.rectangle(-0.03, -0.7, 0.06, 1.4); ctx.fill()
    ctx.set_line_cap(1)
    for sx in (-1, 1):
        for j in range(5):
            f = max(0.0, min(1.0, lines * 10 - (j + (0 if sx < 0 else 5))))
            if f <= 0: continue
            x0 = -0.88 if sx < 0 else 0.12
            yy = -0.45 + j * 0.24
            ctx.move_to(x0, yy); ctx.line_to(x0 + 0.72 * f, yy)
            ctx.set_source_rgba(*hexc(LILAC if j % 2 else "#9B86C9", a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.restore()

def pen(ctx, x, y, s, a=1.0, rot=-0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rounded_rect(ctx, -0.12, -1.0, 0.24, 1.6, 0.1); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.move_to(-0.12, 0.6); ctx.line_to(0.12, 0.6); ctx.line_to(0, 0.95); ctx.close_path()
    ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill()
    ctx.restore()

def clinic(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -1.2, -1.2, 2.4, 1.6, 0.1); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.move_to(-1.4, -1.15); ctx.line_to(0, -1.9); ctx.line_to(1.4, -1.15); ctx.close_path()
    ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(CORAL, a)); ctx.rectangle(-0.12, -0.95, 0.24, 0.62); ctx.fill()
    ctx.rectangle(-0.31, -0.76, 0.62, 0.24); ctx.fill()
    rounded_rect(ctx, -0.3, -0.2, 0.6, 0.6, 0.06); ctx.set_source_rgba(*hexc("#B9A6D8", a)); ctx.fill()
    ctx.restore()

def brain(ctx, x, y, s, gt, a=1.0, alarm=1.0):
    """otak sederhana + titik amigdala yang berdenyut (alarm 0..1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (cx, cy, r) in ((-0.55, -0.15, 0.62), (0.0, -0.45, 0.7), (0.55, -0.15, 0.62),
                        (-0.35, 0.35, 0.55), (0.35, 0.35, 0.55)):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.set_source_rgba(*hexc("#D9577F", a)); ctx.set_line_width(0.07); ctx.set_line_cap(1)
    ctx.move_to(0, -1.0); ctx.curve_to(-0.2, -0.5, 0.2, -0.1, 0, 0.6); ctx.stroke()
    ctx.move_to(-0.9, -0.2); ctx.curve_to(-0.6, -0.4, -0.4, 0.0, -0.2, -0.2); ctx.stroke()
    ctx.move_to(0.9, -0.2); ctx.curve_to(0.6, -0.4, 0.4, 0.0, 0.2, -0.2); ctx.stroke()
    pulse = 0.5 + 0.5 * math.sin(gt * 10)
    rr = 0.16 + 0.12 * alarm * pulse
    ctx.arc(0.25, 0.3, rr + 0.18 * alarm, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc("#FF3B3B", 0.35 * alarm * a)); ctx.fill()
    ctx.arc(0.25, 0.3, rr, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc("#FF3B3B" if alarm > 0.5 else MINT, a)); ctx.fill()
    ctx.restore()

def hook_scene(ctx, gt):
    """Nara pusing dengan benang kusut di kepala, buku catatan siap di samping."""
    bubble(ctx, 360, 600, 420, 300, tail=(0.3, 1), col=WHITE, thought=True)
    scribble(ctx, 360, 600, 140, gt, 1.0, 0.0)
    shadow(ctx, 380, 1185, 105, 0.3)
    draw_person(ctx, NARA, 380, 1180, 64, gt, "worried", ("think", "down"), look=0.4)
    sweat(ctx, 470, 760, 16, 0.9)
    notebook(ctx, 790, 960 + 8 * math.sin(gt * 2.5), 140, 1.0, 0.3, rot=-0.08)
    pen(ctx, 900, 870 + 8 * math.sin(gt * 2.5), 70)
    star4(ctx, 900, 720, 22, 0.9, YELLOW, gt)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    u = prog(t, 0.3, 2.0); k = u * u * (3 - 2 * u)
    bubble(ctx, 540, 560, 560, 300, tail=(-0.3, 1), col=WHITE, thought=True)
    scribble(ctx, 540, 560, 170, gt, 1.0, k, col=PLUM1 if k < 0.6 else "#6A4C93")
    shadow(ctx, 400, 1185, 105, 0.3)
    mood = "calm" if k > 0.7 else "neutral"
    draw_person(ctx, NARA, 400, 1180, 64, gt, mood, ("down", "hip"), look=0.3)
    notebook(ctx, 790, 1010, 120, 1.0, 0.3 + 0.7 * k, rot=-0.05)
    if k > 0.8:
        q = min(1, (k - 0.8) * 5)
        for j in range(3):
            star4(ctx, 680 + j * 120, 820 + 10 * math.sin(gt * 3 + j), 18 * q, q, YELLOW, gt)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 430, "15 MENIT x 4 HARI", YELLOW, min(1, p), size=44)
    # kalender 4 hari
    for d in range(4):
        x = 300 + d * 160; y = 560
        q = min(1, ease_back(prog(t, 0.3 + 0.35 * d, 0.7 + 0.35 * d)))
        rounded_rect(ctx, x - 62, y - 60, 124, 124, 18); ctx.set_source_rgba(*hexc(WHITE, max(q, 0.25))); ctx.fill()
        rounded_rect(ctx, x - 62, y - 60, 124, 34, 14); ctx.set_source_rgba(*hexc(CORAL, max(q, 0.25))); ctx.fill()
        set_font(ctx, 46); s = str(d + 1); e = ctx.text_extents(s)
        ctx.set_source_rgba(*hexc(PLUM1, max(q, 0.25))); ctx.move_to(x - e.x_advance / 2, y + 44); ctx.show_text(s)
        if q > 0.6:
            ctx.set_source_rgba(*hexc(MINT, q)); ctx.set_line_width(12); ctx.set_line_cap(1)
            ctx.move_to(x + 20, y + 20); ctx.line_to(x + 38, y + 40); ctx.line_to(x + 70, y - 2); ctx.stroke()
    shadow(ctx, 330, 1185, 100, 0.3)
    draw_person(ctx, NARA, 330, 1180, 62, gt, "calm", ("down", "point"), look=0.4)
    notebook(ctx, 740, 960, 140, 1.0, prog(t, 0.2, 4.5), rot=-0.05)
    pen(ctx, 690 + 160 * (0.5 + 0.5 * math.sin(gt * 3)), 900 + 4 * math.sin(gt * 18), 70)

def s4(ctx, t, gt):
    q = min(1, ease_back(prog(t, 0.0, 0.45)))
    label_pill(ctx, 540, 430, "6 BULAN KEMUDIAN", LILAC, q, size=42)
    clinic(ctx, 540, 720, 110 * max(q, 0.01), q)
    # dua batang perbandingan (kualitatif)
    base = 1150
    for k, (lbl, col, val, x) in enumerate((("NULIS PERASAAN", MINT, 0.35, 330), ("HAL BIASA", CORAL, 0.8, 750))):
        h = 260 * val * prog(t, B2, B2 + 0.8 + 0.2 * k) if t >= B2 else 0
        if h > 1:
            rounded_rect(ctx, x - 80, base - h, 160, h, 20); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        label_pill(ctx, x, base + 50, lbl, col, 1.0, size=32)
    draw_bust(ctx, NARA, 540, 1170, 46, gt, "happy" if t >= B2 else "neutral", look=0.0)

def s5(ctx, t, gt):
    lab = t >= B2
    calm = prog(t, B2 + 0.2, B2 + 1.2) if lab else 0.0
    p = min(1, ease_back(prog(t, 0.0, 0.45)))
    brain(ctx, 680, 680, 170 * max(p, 0.01), gt, p, 1.0 - calm)
    if lab:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 380, 460, "\"aku sedih\"", YELLOW, q, size=44)
    label_pill(ctx, 830, 910, "amigdala", "#FF9B9B" if calm < 0.5 else MINT, p, size=34)
    shadow(ctx, 290, 1185, 100, 0.3)
    draw_person(ctx, NARA, 290, 1180, 62, gt, "calm" if calm > 0.5 else "worried",
                ("chest", "down"), look=0.4, talk=0.3 + 0.3 * math.sin(gt * 8) if lab else 0.0,
                breathe=0.5 + 0.5 * math.sin(gt * 1.5))

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    stop = t >= B2
    draw_person(ctx, NARA, 330, 1180, 64, gt, "calm", ("down", "hip") if stop else ("down", "point"),
                look=0.4, breathe=0.5 + 0.5 * math.sin(gt * 1.5))
    notebook(ctx, 760, 900, 130, 1.0, prog(t, 0.2, 3.0), rot=-0.05)
    if not stop:
        pen(ctx, 690 + 140 * (0.5 + 0.5 * math.sin(gt * 3)), 840 + 4 * math.sin(gt * 18), 64)
    steps = [("tulis bebas", PEACH), ("nggak usah rapi", LILAC)]
    for k, (s, col) in enumerate(steps):
        q = min(1, ease_back(prog(t, 0.2 + 0.4 * k, 0.6 + 0.4 * k)))
        label_pill(ctx, 540, 450 + k * 95, s, col, q, size=40)
    if stop:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 760, 1080, "jeda dulu", MINT, q, size=38)
        ctx.new_path()
        breath_ring(ctx, 330, 880, 150, 0.5 + 0.5 * math.sin(gt * 1.5), q)
        heart(ctx, 900, 720 + 8 * math.sin(gt * 4), 30 * q, PINK)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
