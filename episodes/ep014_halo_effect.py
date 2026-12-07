"""Episode 014 — Halo effect: orang ramah kelihatan lebih menarik.
Sumber:
(1) Thorndike (1920), "A Constant Error in Psychological Ratings": komandan menilai bawahannya (kecerdasan,
    fisik, kepemimpinan, karakter); sifat-sifat yang tak berhubungan ikut terkorelasi — Britannica "halo effect".
(2) Nisbett & Wilson (1977, JPSP 35(4), 250-256), "The halo effect: Evidence for unconscious alteration of
    judgments": mahasiswa menonton video dosen YANG SAMA menjawab pertanyaan yang sama, versi hangat/ramah vs
    dingin/berjarak. Kelompok versi ramah menilai dia lebih menarik, gayanya (mannerisms) lebih disukai; mahasiswa
    tidak sadar/menyangkal penilaiannya dipengaruhi rasa suka. Dicek di Skepdic, IFLScience, PsyBlog (spring.org.uk),
    ringkasan Pacific University. (Klaim aksen sengaja TIDAK dipakai karena sumber berbeda pendapat.)
Tips: sadari kesan pertama, pisahkan dari fakta (perilaku nyata) sebelum menilai orang.
"""
from ke_lib import *

TITLE = "Orang Ramah Kelihatan Lebih Cakep?"
YT_TITLE = "Halo Effect: Kenapa Orang Ramah Terlihat Lebih Menarik #shorts"
SLUG = "014-halo-effect"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Kenapa orang yang ramah, kelihatan lebih cakep?",
 "Itu bukan cuma perasaanmu.",
 "Riset tahun 1977, mahasiswa menonton video dosen yang sama. Satu versi ramah, satu versi dingin.",
 "Versi ramah dinilai lebih menarik, gayanya lebih disukai. Dan mereka nggak sadar sudah terpengaruh.",
 "Namanya halo effect. Satu sifat baik, bikin kita menilai semuanya baik.",
 "Jadi, sebelum menilai orang, pisahkan kesan pertama dari fakta.",
 "Kirim ke teman paling ramah, dan follow kawan emosi. Jadi, kenapa orang ramah,",
]
RATE = "+15%"
MIN_DUR = [3.0, 2.2, 6.2, 6.4, 4.6, 4.0, 4.6]
SEND_CTA = "Kirim ke teman paling ramah!"

TEXTS = [
 [(0, ["Orang *ramah* kok", "kelihatan lebih *cakep*?"])],
 [(0, ["Bukan cuma", "*perasaanmu*"])],
 [(0, ["Riset *1977*", "Nisbett & Wilson"]), (0.4, ["dosen *yang sama*:", "versi *ramah* vs *dingin*"])],
 [(0, ["Versi *ramah* dinilai", "lebih *menarik*"]), (0.5, ["dan mereka *nggak sadar*", "sudah terpengaruh"])],
 [(0, ["*Halo* *effect*"]), (0.4, ["satu sifat *baik*", "= semua dinilai *baik*"])],
 [(0, ["Sebelum menilai orang..."]), (0.35, ["pisahkan *kesan pertama*", "dari *fakta*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, kenapa orang *ramah...*"])],
]
B2 = 0.0

CAPTION = """Kenapa orang yang ramah kok kelihatan lebih cakep? 😳

Itu bukan cuma perasaanmu. Dalam riset Nisbett & Wilson (1977), mahasiswa menonton video dosen yang sama, menjawab pertanyaan yang sama. Bedanya: satu versi ramah dan hangat, satu versi dingin dan berjarak. Mahasiswa yang menonton versi ramah menilai dosen itu lebih menarik dan gayanya lebih menyenangkan. Uniknya, mereka yakin penilaiannya objektif dan tidak terpengaruh rasa suka.

Inilah halo effect, yang pertama diteliti psikolog Edward Thorndike (1920): satu sifat yang menonjol (misalnya ramah atau rupawan) membuat kita ikut menilai sifat lain orang itu secara positif, padahal belum tentu berhubungan.

💡 Tips: sebelum menilai orang (teman baru, calon pasangan, rekan kerja), tanya dirimu: "Ini kesan pertama, atau fakta dari perilakunya?" Dan sisi baiknya: sikap ramahmu juga bikin orang melihatmu lebih positif.

Kamu pernah kena halo effect? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #haloeffect #biaskognitif #faktapsikologi #kesanpertama #percayadiri"""

# ---------- karakter ----------
NARA = Person(SKIN[0], HAIR[1], "long", LILAC, pants="#2F3A5A")      # tokoh utama
BIMA = Person(SKIN[3], HAIR[2], "short", SKY, pants="#3A3F6B")       # orang ramah / dosen


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def halo(ctx, x, y, w, a=1.0, gt=0.0):
    """cincin halo kuning bercahaya di atas kepala."""
    ctx.save(); ctx.translate(x, y + 5 * math.sin(gt * 3)); ctx.scale(1, 0.32)
    for k, (lw, al) in enumerate(((34, 0.18), (22, 0.35), (12, 1.0))):
        ctx.set_source_rgba(*hexc(YELLOW, al * a)); ctx.set_line_width(lw)
        ctx.arc(0, 0, w, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()

def stars_row(ctx, x, y, n, total=5, a=1.0, r=26, gt=0.0):
    for k in range(total):
        col = YELLOW if k < n else "#6A5080"
        star4(ctx, x + (k - (total - 1) / 2) * r * 2.3, y, r, a, col, 0.0)

def tv_frame(ctx, x, y, w, h, a=1.0):
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 28); ctx.set_source_rgba(*hexc("#3A2550", 0.92 * a)); ctx.fill()
    ctx.set_source_rgba(*hexc(WHITE, 0.25 * a)); ctx.set_line_width(5)
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 28); ctx.stroke()

def ice(ctx, x, y, r, a=1.0):
    """kepingan salju kecil (tanda 'dingin')."""
    ctx.set_source_rgba(*hexc("#CFEFFF", a)); ctx.set_line_width(r * 0.22); ctx.set_line_cap(1)
    for k in range(3):
        ang = k * math.pi / 3
        ctx.move_to(x - r * math.cos(ang), y - r * math.sin(ang)); ctx.line_to(x + r * math.cos(ang), y + r * math.sin(ang))
        ctx.stroke()

def hook_scene(ctx, gt, nara_mood="blush"):
    """kiri: Bima tersenyum ramah + halo; kanan: Nara terpesona."""
    shadow(ctx, 300, 1185, 100, 0.3)
    draw_person(ctx, BIMA, 300, 1180, 62, gt, "happy", ("wave", "down"), look=0.4, phase=0.7,
                talk=0.4 + 0.4 * math.sin(gt * 8))
    halo(ctx, 300, 1180 - 62 * 7.25, 70, 1.0, gt)
    text_bubble(ctx, 310, 600, "Hai, apa kabar?", size=40, col=MINT, tail=-1)
    for k, (dx, dy) in enumerate(((-150, -330), (150, -380), (-170, -560))):
        star4(ctx, 300 + dx, 1180 + dy + 8 * math.sin(gt * 3 + k), 20, 0.9, YELLOW, gt)
    shadow(ctx, 780, 1185, 110, 0.3)
    draw_person(ctx, NARA, 780, 1180, 64, gt, nara_mood, ("chest", "down"), look=-0.4, blush=0.8)
    text_bubble(ctx, 780, 700, "Kok makin cakep?", size=38, tail=1, thought=True)
    heart(ctx, 900, 820 + 10 * math.sin(gt * 4), 26, PINK)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, NARA, 540, 1180, 66, gt, "calm", ("hip", "hip"), look=0.0)
    p = ease_back(prog(t, 0.0, 0.5))
    for k, (dx, dy) in enumerate(((-230, -120), (0, -230), (230, -120))):
        star4(ctx, 540 + dx * p, 640 + dy * p + 8 * math.sin(gt * 3 + k), 28 * min(1, p), 0.95, YELLOW, gt)
    label_pill(ctx, 540, 450, "WAJAR KOK", MINT, min(1, p))

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 440, "RISET 1977", LILAC, min(1, p))
    q = ease_back(prog(t, 0.15, 0.55)); q1 = min(1, q)
    tv_frame(ctx, 300, 820, 420, 620, q1)
    label_pill(ctx, 300, 570, "RAMAH", MINT, q1, size=34)
    draw_person(ctx, BIMA, 300, 1090, 52, gt, "happy", ("wave", "down"), look=0.3, a=q1,
                talk=0.4 + 0.4 * math.sin(gt * 8))
    r = ease_back(prog(t, 0.45, 0.85)); r1 = min(1, r)
    tv_frame(ctx, 780, 820, 420, 620, r1)
    label_pill(ctx, 780, 570, "DINGIN", SKY, r1, size=34)
    draw_person(ctx, BIMA, 780, 1090, 52, gt, "neutral", ("hip", "hip"), look=-0.3, a=r1, blush=0.0)
    for k, (dx, dy) in enumerate(((-140, -330), (140, -300))):
        ice(ctx, 780 + dx, 1090 + dy + 6 * math.sin(gt * 2 + k), 22, r1)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        set_font(ctx, 72); e = ctx.text_extents("=")
        ctx.set_source_rgba(*hexc(YELLOW, c)); ctx.move_to(540 - e.x_advance / 2, 840); ctx.show_text("=")

def s4(ctx, t, gt):
    # dua layar di atas + rating bintang
    tv_frame(ctx, 300, 600, 400, 340)
    draw_person(ctx, BIMA, 300, 740, 28, gt, "happy", ("wave", "down"), look=0.3)
    tv_frame(ctx, 780, 600, 400, 340)
    draw_person(ctx, BIMA, 780, 740, 28, gt, "neutral", ("hip", "hip"), look=-0.3, blush=0.0)
    p = prog(t, 0.2, 1.2)
    stars_row(ctx, 300, 820, int(round(5 * p)), a=1.0, r=24)
    stars_row(ctx, 780, 820, int(round(2 * p)), a=1.0, r=24)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        shadow(ctx, 400, 1185, 90, 0.3 * q)
        draw_person(ctx, NARA, 400, 1180, 44, gt, "happy", ("hip", "point"), look=0.3, a=q)
        text_bubble(ctx, 720, 960, "Aku objektif kok!", a=q, size=40, tail=-1)

def s5(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 440, "HALO EFFECT", YELLOW, min(1, p), size=50)
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, BIMA, 540, 1180, 64, gt, "happy", ("up", "up"), look=0.0)
    h = min(1, ease_back(prog(t, 0.2, 0.6)))
    halo(ctx, 540, 1180 - 64 * 7.25 - 30 * (1 - h), 75, h, gt)
    if t >= B2:
        tags = [("ramah", MINT, -330, 650), ("pintar", SKY, 330, 650), ("baik", PEACH, -330, 900),
                ("menarik", PINK, 330, 900)]
        for k, (s, col, dx, y) in enumerate(tags):
            q = min(1, ease_back(prog(t, B2 + 0.15 * k, B2 + 0.15 * k + 0.4)))
            label_pill(ctx, 540 + dx, y + 6 * math.sin(gt * 3 + k), s, col, q, size=36)

def s6(ctx, t, gt):
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, NARA, 540, 1180, 64, gt, "calm" if t < B2 else "happy",
                ("think", "down") if t < B2 else ("point", "down"), look=0.0)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        rounded_rect(ctx, 90, 520, 300, 220, 28); ctx.set_source_rgba(*hexc(PEACH, q)); ctx.fill()
        rounded_rect(ctx, 690, 520, 300, 220, 28); ctx.set_source_rgba(*hexc(MINT, q)); ctx.fill()
        set_font(ctx, 40)
        for x, s in ((240, "KESAN"), (840, "FAKTA")):
            e = ctx.text_extents(s); ctx.set_source_rgba(*hexc(PLUM1, q)); ctx.move_to(x - e.x_advance / 2, 600)
            ctx.show_text(s)
        heart(ctx, 240, 670, 26, PINK, q)
        set_font(ctx, 30); s = "perilaku nyata"; e = ctx.text_extents(s)
        ctx.set_source_rgba(*hexc(PLUM1, q)); ctx.move_to(840 - e.x_advance / 2, 680); ctx.show_text(s)
        # garis pemisah
        ctx.set_source_rgba(*hexc(YELLOW, q)); ctx.set_line_width(8); ctx.set_dash([18, 14])
        ctx.move_to(540, 480); ctx.line_to(540, 520 + 230 * prog(t, B2 + 0.2, B2 + 0.8)); ctx.stroke(); ctx.set_dash([])

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
