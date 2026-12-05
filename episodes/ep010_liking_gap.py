"""Episode 010 — Liking gap: orang lain lebih suka kamu daripada yang kamu kira.
Sumber utama: Boothby, E. J., Cooney, G., Sandstrom, G. M., & Clark, M. S. (2018). "The Liking Gap in
Conversations: Do People Like Us More Than We Think?" Psychological Science 29(11):1742-1756.
Abstrak: orang "systematically underestimated how much their conversation partners liked them and enjoyed their
company, an illusion we call the liking gap." Lima studi: orang asing di laboratorium, mahasiswa tahun pertama
dengan teman satu asrama (dorm/suite mates, Yale), dan peserta umum workshop pengembangan diri (UK). Gap "persisted
in conversations of varying lengths and even lasted for several months, as college dorm mates developed new
relationships." Penjelasan (Studi 2): orang "overly focused on the contents of their own thoughts, which are
largely critical of their own conversation performance."
Dicek di: (2) Yale News 4 Sep 2018 "At first meeting, people like you more than you think": orang "consistently
underestimate how much others like them after an initial conversation"; (3) BPS Research Digest (24 Sep 2018):
gap ada di semua titik waktu kecuali yang terakhir (Sep-Mei) -> narasi hanya bilang "berbulan-bulan".
Catatan: tidak menyebut angka skala agar tidak berlebihan; tips = jangan memutar ulang obrolan di kepala.
"""
from ke_lib import *

TITLE = "Abis Ngobrol, Ngerasa Dia Nggak Suka Kamu?"
YT_TITLE = "Liking Gap: Orang Lebih Suka Kamu dari yang Kamu Kira #shorts"
SLUG = "010-liking-gap"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Abis ngobrol sama orang baru, kamu ngerasa dia nggak suka sama kamu?",
 "Tenang, bisa jadi kamu salah.",
 "Tahun 2018, Boothby dan timnya meneliti orang asing yang baru pertama kali ngobrol.",
 "Hasilnya, lawan bicara lebih suka sama mereka, daripada yang mereka kira. Di teman satu asrama, ini bertahan berbulan-bulan.",
 "Namanya liking gap. Kita terlalu sibuk mengkritik obrolan kita sendiri.",
 "Jadi, stop memutar ulang obrolan di kepala. Bisa jadi, kesanmu lebih baik dari yang kamu kira.",
 "Kirim ke teman yang suka minder, dan follow kawan emosi. Nah, abis ngobrol sama orang baru,",
]
RATE = "+15%"
MIN_DUR = [3.8, 2.2, 4.6, 6.4, 4.2, 4.8, 4.4]
SEND_CTA = "Kirim ke teman yang suka minder!"

TEXTS = [
 [(0, ["Abis ngobrol, ngerasa", "dia *nggak* *suka* kamu?"])],
 [(0, ["Tenang..."]), (0.3, ["bisa jadi", "kamu *salah*"])],
 [(0, ["Riset *2018*", "*Boothby* dkk."]), (0.45, ["orang *asing*", "baru pertama *ngobrol*"])],
 [(0, ["Lawan bicara *lebih* *suka*", "dari yang *kamu* *kira*"]), (0.55, ["Teman *asrama*:", "bertahan *berbulan-bulan*"])],
 [(0, ["Namanya *liking* *gap*"]), (0.4, ["kita terlalu *kritis*", "ke obrolan *sendiri*"])],
 [(0, ["*Stop* putar ulang", "obrolan di kepala"]), (0.45, ["kesanmu bisa jadi", "*lebih* *baik*!"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, abis *ngobrol...*"])],
]
B2 = 0.0

CAPTION = """Abis ngobrol sama orang baru, kamu langsung kepikiran "dia nggak suka sama aku ya?" 🤔

Tenang, bisa jadi kamu salah. Tahun 2018, psikolog Erica Boothby, Gus Cooney, Gillian Sandstrom, dan Margaret Clark menerbitkan 5 studi di jurnal Psychological Science. Mereka meneliti orang asing yang baru kenalan di laboratorium, mahasiswa baru dengan teman satu asramanya, dan peserta umum sebuah workshop. Hasilnya konsisten: setelah ngobrol, orang meremehkan seberapa besar lawan bicaranya menyukai mereka dan menikmati obrolannya. Pada teman satu asrama, kesenjangan ini bahkan bertahan berbulan-bulan.

Para peneliti menyebutnya liking gap. Salah satu penyebabnya: kita terlalu fokus ke pikiran sendiri, yang kebanyakan isinya kritik soal cara kita ngobrol, padahal lawan bicara nggak melihat kita sekeras itu.

💡 Tips: stop memutar ulang obrolan di kepala. Ingat, kesanmu kemungkinan lebih baik dari yang kamu kira. Kalau obrolannya seru, berani ajak ngobrol lagi!

Kamu termasuk yang suka "replay" obrolan sebelum tidur? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #percayadiri #overthinking #selflove #pertemanan #likinggap"""

# ---------- karakter ----------
NARA = Person(SKIN[1], HAIR[1], "long", LILAC, pants="#2F3A5A")                    # tokoh utama
BIMA = Person(SKIN[2], HAIR[0], "short", MINT, pants="#3A3F6B")                   # kenalan baru
RINA = Person(SKIN[0], HAIR[0], "hijab", PEACH, pants="#3B3355", hijab=SKY)
DODI = Person(SKIN[3], HAIR[2], "curly", CORAL, pants="#2F3A5A")


def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def meter(ctx, x, y_base, h, col, label, a=1.0, hearts=0):
    rounded_rect(ctx, x - 95, y_base - h, 190, h + 1, 22); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    for k in range(hearts):
        heart(ctx, x, y_base - 50 - k * 80, 22, WHITE, 0.85 * a)
    label_pill(ctx, x, y_base + 66, label, col, a, size=34)

def gap_scene(ctx, gt, nara_mood="worried", worry=True):
    """kiri: kenalan baru senang (hati); kanan: Nara cemas dengan balon pikiran."""
    shadow(ctx, 270, 1185, 90, 0.3)
    draw_person(ctx, BIMA, 270, 1180, 56, gt, "happy", ("wave", "down"), look=0.4, phase=0.7)
    for k in range(3):
        heart(ctx, 200 + k * 70, 700 - 25 * ((gt * 0.8 + k * 0.33) % 1) * 3, 22, PINK, 0.9)
    shadow(ctx, 760, 1185, 110, 0.3)
    draw_person(ctx, NARA, 760, 1180, 64, gt, nara_mood, ("think", "down") if worry else ("chest", "down"),
                look=-0.4)
    if worry:
        text_bubble(ctx, 700, 560, "Dia ilfeel ya?", size=46, tail=1, thought=True)
        sweat(ctx, 840, 790 + 8 * ((gt * 1.5) % 1), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    gap_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    after = t >= B2
    gap_scene(ctx, gt, "calm" if after else "worried", worry=not after)
    if after:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k, (dx, dy) in enumerate(((-120, -40), (0, -110), (120, -40))):
            star4(ctx, 760 + dx * p, 640 + dy * p + 8 * math.sin(gt * 3 + k), 26 * min(1, p), 0.95, YELLOW, gt)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    rounded_rect(ctx, 100, 470, 880 * p + 1, 680, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9)); ctx.fill()
    label_pill(ctx, 540, 470, "RISET 2018 · 5 STUDI", LILAC, min(1, p))
    shadow(ctx, 330, 1125, 80, 0.3)
    draw_person(ctx, NARA, 330, 1120, 50, gt, "neutral", ("down", "down"), look=0.5,
                talk=(0.5 + 0.5 * math.sin(gt * 9)) if t < B2 else 0)
    shadow(ctx, 750, 1125, 80, 0.3)
    draw_person(ctx, BIMA, 750, 1120, 50, gt, "happy", ("down", "down"), look=-0.5, phase=1,
                talk=(0.5 + 0.5 * math.sin(gt * 9)) if t >= B2 else 0)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 330, 650, "Halo!", a=min(1, q), size=42, col=PEACH, tail=1)
        q2 = ease_back(prog(t, B2 + 0.4, B2 + 0.8))
        text_bubble(ctx, 750, 650, "Hai, salam kenal!", a=min(1, q2), size=40, col=MINT, tail=-1)

def s4(ctx, t, gt):
    yb = 1040
    if t < B2:
        p1 = ease_out(prog(t, 0.1, 0.9))
        meter(ctx, 330, yb, 500 * p1 + 1, PINK, "SEBENARNYA", hearts=int(4 * p1 + 0.01))
        p2 = ease_out(prog(t, 0.6, 1.4))
        meter(ctx, 750, yb, 380 * p2 + 1, SKY, "YANG DIKIRA", hearts=int(3 * p2 + 0.01))
        ctx.set_source_rgba(*hexc(WHITE, 0.6)); ctx.rectangle(160, yb, 760, 5); ctx.fill()
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        # tiga teman asrama + kalender berbulan-bulan
        for k, (x, who, ph) in enumerate(((250, RINA, 0), (540, NARA, 1), (830, DODI, 2))):
            shadow(ctx, x, 1185, 80, 0.3)
            draw_person(ctx, who, x, 1180, 46, gt, "happy", ("down", "down"), look=0.0, phase=ph)
        months = ["SEP", "OKT", "NOV", "DES", "JAN"]
        for k, m in enumerate(months):
            q = ease_back(prog(t, B2 + 0.15 * k, B2 + 0.15 * k + 0.4))
            x = 220 + k * 160
            rounded_rect(ctx, x - 62, 520, 124, 130 * min(1, q) + 1, 16)
            ctx.set_source_rgba(*hexc(WHITE, min(1, q))); ctx.fill()
            rounded_rect(ctx, x - 62, 520, 124, 44, 16); ctx.set_source_rgba(*hexc(CORAL, min(1, q))); ctx.fill()
            set_font(ctx, 30); e = ctx.text_extents(m)
            ctx.set_source_rgba(*hexc(WHITE, min(1, q))); ctx.move_to(x - e.x_advance / 2, 553); ctx.show_text(m)
            heart(ctx, x, 612, 20 * min(1, q), PINK, min(1, q))

def s5(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 450, "LIKING GAP", YELLOW, min(1, p), size=52)
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, NARA, 540, 1180, 62, gt, "worried", ("think", "down"), look=0.0)
    if t >= B2:
        # balon pikiran penuh tanda silang (kritik diri)
        q = ease_back(prog(t, B2, B2 + 0.4))
        bubble(ctx, 540, 600, 520 * min(1, q) + 1, 150, tail=(0.3, 1), thought=True)
        for k in range(4):
            r = prog(t, B2 + 0.2 + k * 0.2, B2 + 0.45 + k * 0.2)
            if r > 0:
                cx = 380 + k * 107; s = 26 * ease_back(r)
                ctx.set_source_rgba(*hexc(CORAL)); ctx.set_line_width(12); ctx.set_line_cap(1)
                ctx.move_to(cx - s, 600 - s); ctx.line_to(cx + s, 600 + s)
                ctx.move_to(cx + s, 600 - s); ctx.line_to(cx - s, 600 + s); ctx.stroke()

def s6(ctx, t, gt):
    after = t >= B2
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, NARA, 540, 1180, 64, gt, "happy" if after else "calm",
                ("up", "up") if after else ("chest", "down"), look=0.0)
    if not after:
        p = ease_back(prog(t, 0.0, 0.4))
        # tombol "putar ulang" dicoret
        x, y = 540, 640; r = 90 * min(1, p) + 1
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        ctx.set_source_rgba(*hexc(PLUM1)); ctx.set_line_width(12)
        ctx.arc(x, y, r * 0.5, 0.6, 2 * math.pi - 0.2); ctx.stroke()
        ctx.move_to(x + r * 0.55, y - r * 0.35); ctx.line_to(x + r * 0.5, y - r * 0.05); ctx.line_to(x + r * 0.2, y - r * 0.12)
        ctx.close_path(); ctx.fill()
        q = prog(t, 0.35, 0.7)
        ctx.set_source_rgba(*hexc(CORAL)); ctx.set_line_width(16); ctx.set_line_cap(1)
        ctx.move_to(x - r * 0.75, y - r * 0.75); ctx.line_to(x - r * 0.75 + 1.5 * r * q, y - r * 0.75 + 1.5 * r * q)
        ctx.stroke()
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k in range(5):
            heart(ctx, 340 + k * 100, 700 - 30 * ((gt + k * 0.3) % 1) * 3, 24 * min(1, p), PINK)
        for k, (dx, dy) in enumerate(((-260, -80), (250, -60))):
            star4(ctx, 540 + dx, 640 + dy + 8 * math.sin(gt * 3 + k), 28 * min(1, p), 0.95, YELLOW, gt)

def s7(ctx, t, gt):
    gap_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
