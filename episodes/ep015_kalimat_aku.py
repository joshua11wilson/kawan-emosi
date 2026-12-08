"""Episode 015 — Kalimat "aku" vs kalimat "kamu" (I-statement) saat konflik.
Sumber:
(1) Rogers, Howieson & Neame (2018), PeerJ 6:e4831, "I understand you feel that way, but I feel this way: the
    benefits of I-language and communicating perspective during conflict" (Edith Cowan University, Australia).
    253 partisipan menilai kalimat pembuka dalam 6 skenario konflik. I-language dinilai lebih kecil kemungkinan
    memicu sikap defensif dibanding you-language (partial eta^2 = .59). Paling baik: mengakui sudut pandang orang
    lain + I-language ("I understand that you are very tired after work, but I feel..."). Dicek di PeerJ & PMC.
    Catatan: studi menilai kalimat hipotetis, bukan percakapan nyata -> narasi memakai kata "dinilai".
(2) Gottman: harsh startup (membuka konflik dengan kritik/serangan) -> defensif; Carrere & Gottman (1999), Family
    Process 38(3): 3 menit pertama diskusi konflik memprediksi perceraian 6 tahun kemudian; Gottman: cara memulai
    pembahasan masalah "absolutely critical" (gottman.com). Greater Good Berkeley (2024, wawancara Gottman): kalimat
    yang dimulai dengan "kamu" menciptakan defensif; bicarakan perasaan sendiri + kebutuhan positif.
    (Angka 96% sengaja TIDAK dipakai karena hanya pernyataan lisan, tidak ditemukan di sumber studi.)
Tips: akui sudut pandang dia + "aku merasa..." + kebutuhan positif ("kabari aku ya").
"""
from ke_lib import *

TITLE = "Bilang \"Kamu Selalu\", Malah Berantem?"
YT_TITLE = "I-Statement: Ganti Kamu Selalu Biar Nggak Berantem #shorts"
SLUG = "015-kalimat-aku"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips berkomunikasi"

LINES = [
 "Pernah bilang, kamu selalu telat! Terus malah berantem?",
 "Wajar. Kalimat yang diawali kamu, kedengaran kayak serangan.",
 "Riset tahun 2018 di Australia, ratusan orang menilai kalimat pembuka saat konflik.",
 "Kalimat aku, dinilai jauh lebih jarang bikin orang defensif, dibanding kalimat kamu.",
 "Kata peneliti hubungan John Gottman, tiga menit pertama obrolan, sangat menentukan arahnya.",
 "Jadi coba bilang: aku ngerti jalanan macet, tapi aku kesal nunggu lama. Kabari aku ya.",
 "Kirim ke teman yang suka bilang kamu selalu, dan follow kawan emosi. Jadi, pernah bilang,",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.2, 4.6, 4.6, 4.6, 5.2, 5.2]
SEND_CTA = "Kirim ke teman yang suka bilang ini!"

TEXTS = [
 [(0, ["Bilang *\"kamu selalu\"*", "malah jadi *berantem*?"])],
 [(0, ["Kalimat *\"kamu...\"*", "terdengar kayak *serangan*"])],
 [(0, ["Riset *2018*, Australia"]), (0.45, ["*253 orang* menilai", "kalimat pembuka konflik"])],
 [(0, ["Kalimat *\"aku\"*"]), (0.3, ["lebih jarang bikin", "orang *defensif*"])],
 [(0, ["John Gottman:"]), (0.35, ["*3 menit pertama*", "menentukan arah obrolan"])],
 [(0, ["\"Aku *ngerti* macet,", "tapi aku *kesal* nunggu\""]), (0.55, ["\"*Kabari aku* ya\""])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, pernah bilang..."])],
]
B2 = 0.0

CAPTION = """Pernah bilang "Kamu selalu telat!" terus malah jadi berantem? 😤

Wajar. Kalimat yang dibuka dengan "kamu..." gampang terdengar seperti serangan, jadi lawan bicara refleks membela diri. Dalam riset Rogers, Howieson & Neame (2018, PeerJ) di Australia, 253 orang menilai kalimat pembuka dalam berbagai situasi konflik. Hasilnya, kalimat "aku" (I-statement) dinilai jauh lebih kecil kemungkinannya bikin orang defensif dibanding kalimat "kamu". Yang paling baik: akui dulu sudut pandang dia, baru sampaikan perasaanmu.

Peneliti hubungan John Gottman juga menemukan bahwa cara memulai obrolan soal masalah sangat menentukan arahnya. Dalam studinya (Carrère & Gottman, 1999), tiga menit pertama diskusi konflik pasangan bisa memprediksi hubungan mereka bertahun-tahun kemudian.

💡 Tips: pakai rumus "Aku ngerti... + aku merasa... + aku butuh...". Contoh: "Aku ngerti jalanan macet, tapi aku kesal nunggu lama. Kabari aku ya kalau telat."

Kalimat "kamu selalu..." apa yang paling sering kamu dengar? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #komunikasi #tipskomunikasi #istatement #hubungansehat #konflik"""

# ---------- karakter ----------
SARI = Person(SKIN[1], HAIR[0], "hijab", CORAL, pants="#2F3A5A", hijab=MINT)   # tokoh utama
DIMAS = Person(SKIN[2], HAIR[2], "spiky", SKY, pants="#3A3F6B")                # teman yang telat


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def shield(ctx, x, y, s, a=1.0, col="#9AA6C8"):
    """perisai (tanda defensif)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -1); ctx.curve_to(0.5, -0.8, 0.8, -0.85, 0.9, -0.9); ctx.line_to(0.9, -0.1)
    ctx.curve_to(0.9, 0.5, 0.4, 0.85, 0, 1.05); ctx.curve_to(-0.4, 0.85, -0.9, 0.5, -0.9, -0.1)
    ctx.line_to(-0.9, -0.9); ctx.curve_to(-0.8, -0.85, -0.5, -0.8, 0, -1); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.1); ctx.stroke()
    ctx.move_to(0, -0.7); ctx.line_to(0, 0.75); ctx.move_to(-0.6, -0.1); ctx.line_to(0.6, -0.1)
    ctx.set_source_rgba(*hexc(WHITE, 0.7 * a)); ctx.set_line_width(0.12); ctx.stroke()
    ctx.restore()

def bolt(ctx, x, y, s, a=1.0, col=YELLOW):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0.2, -1); ctx.line_to(-0.45, 0.1); ctx.line_to(0.0, 0.1); ctx.line_to(-0.25, 1)
    ctx.line_to(0.45, -0.2); ctx.line_to(0.0, -0.2); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def clock(ctx, x, y, r, gt, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(10); ctx.stroke()
    # sektor 3 menit (kuning)
    ctx.move_to(x, y); ctx.arc(x, y, r * 0.86, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 3 / 60 * 4)
    ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW, 0.8 * a)); ctx.fill()
    ang = -math.pi / 2 + gt * 1.6
    ctx.move_to(x, y); ctx.line_to(x + r * 0.75 * math.cos(ang), y + r * 0.75 * math.sin(ang))
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(x, y, 12, 0, 2 * math.pi); ctx.fill()

def hook_scene(ctx, gt):
    """Sari menunjuk kesal 'Kamu selalu telat!', Dimas defensif dengan perisai."""
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, SARI, 300, 1180, 64, gt, "angry", ("hip", "point"), look=0.5,
                talk=0.4 + 0.4 * math.sin(gt * 9))
    text_bubble(ctx, 330, 560, "Kamu selalu telat!", size=44, col=CORAL, tail=-1)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, DIMAS, 790, 1180, 62, gt, "angry", ("cover", "hip"), look=-0.5, lean=0.06)
    shield(ctx, 650, 930 + 6 * math.sin(gt * 4), 70, 0.95)
    for k, dy in enumerate((-60, 60)):
        bolt(ctx, 540 + 10 * math.sin(gt * 12 + k), 760 + dy, 36, 0.9)
    text_bubble(ctx, 820, 700, "Kok nyalahin?!", size=38, tail=1, thought=True)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, SARI, 300, 1180, 62, gt, "worried", ("think", "down"), look=0.4)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, DIMAS, 790, 1180, 62, gt, "shock", ("cover", "cover"), look=-0.4)
    # kata "KAMU..." meluncur seperti anak panah
    p = prog(t, 0.1, 0.9); x = 360 + 280 * ease_back(p)
    label_pill(ctx, x, 620, "KAMU...", CORAL, min(1, p * 3), size=48)
    if p > 0.85:
        q = min(1, (p - 0.85) * 8)
        shield(ctx, 690, 900, 80 * (0.8 + 0.2 * q), q)
        for k in range(4):
            ang = k * math.pi / 2 + 0.6
            star4(ctx, 690 + 130 * math.cos(ang), 900 + 130 * math.sin(ang), 18, q, YELLOW, gt)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 440, "RISET 2018", LILAC, min(1, p))
    # kertas penilaian
    q = min(1, ease_back(prog(t, 0.1, 0.5)))
    rounded_rect(ctx, 600, 560, 330, 420, 24); ctx.set_source_rgba(*hexc(WHITE, q)); ctx.fill()
    rounded_rect(ctx, 700, 535, 130, 50, 14); ctx.set_source_rgba(*hexc(PEACH, q)); ctx.fill()
    for k in range(4):
        y = 640 + k * 85
        ctx.set_source_rgba(*hexc("#C9BFD9", q)); ctx.set_line_width(12); ctx.set_line_cap(1)
        ctx.move_to(640, y); ctx.line_to(800, y); ctx.stroke()
        for j in range(3):
            on = prog(t, 0.3 + 0.12 * k, 0.4 + 0.12 * k) > 0 and j == (k * 2) % 3
            ctx.arc(830 + j * 32, y, 11, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(CORAL if on else "#C9BFD9", q)); ctx.fill()
    shadow(ctx, 330, 1185, 100, 0.3)
    draw_person(ctx, SARI, 330, 1180, 62, gt, "neutral", ("think", "down"), look=0.4)
    if t >= B2:
        cols = [MINT, SKY, PEACH, PINK, LILAC, YELLOW]
        for k in range(12):
            c = min(1, ease_back(prog(t, B2 + 0.05 * k, B2 + 0.05 * k + 0.35)))
            x = 610 + (k % 6) * 66; y = 1060 + (k // 6) * 90 + 4 * math.sin(gt * 3 + k)
            people_icon(ctx, x, y, 28 * max(c, 0.01), cols[k % 6], min(1, c))

def bar_pair(ctx, t, gt, a=1.0):
    base = 1120; mh = 520
    for k, (lbl, col, val, x) in enumerate((("KAMU", CORAL, 0.9, 380), ("AKU", MINT, 0.35, 700))):
        h = mh * val * prog(t, 0.1 + 0.15 * k, 0.8 + 0.15 * k)
        rounded_rect(ctx, x - 90, base - h, 180, h + 1, 22); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
        label_pill(ctx, x, base + 60, lbl, col, a, size=40)
        if h > 60:
            shield(ctx, x, base - h - 70, 40 * val + 15, a * 0.9)

def s4(ctx, t, gt):
    label_pill(ctx, 540, 440, "RISIKO DEFENSIF", LILAC, 1.0, size=40)
    bar_pair(ctx, t, gt)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        heart(ctx, 860, 760 + 8 * math.sin(gt * 4), 34 * q, PINK)
        star4(ctx, 560, 820 + 6 * math.sin(gt * 3), 22 * q, q, YELLOW, gt)

def s5(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.45)))
    clock(ctx, 540, 690, 170 * p if p > 0.05 else 1, gt, p)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 540, 450, "3 MENIT PERTAMA", YELLOW, q, size=42)
    draw_bust(ctx, SARI, 250, 1170, 62, gt, "calm", look=0.4, talk=0.3 + 0.3 * math.sin(gt * 8))
    draw_bust(ctx, DIMAS, 830, 1170, 62, gt, "neutral", look=-0.4, phase=0.6)

def s6(ctx, t, gt):
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, SARI, 300, 1180, 64, gt, "calm", ("chest", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    calm = t >= B2
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, DIMAS, 790, 1180, 62, gt, "happy" if calm else "neutral",
                ("down", "wave") if calm else ("down", "down"), look=-0.5)
    steps = [("Aku ngerti...", PEACH), ("aku merasa...", LILAC), ("aku butuh...", MINT)]
    for k, (s, col) in enumerate(steps):
        q = min(1, ease_back(prog(t, 0.1 + 0.25 * k, 0.5 + 0.25 * k)))
        label_pill(ctx, 540, 470 + k * 95, s, col, q, size=38)
    if calm:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        heart(ctx, 545, 860 + 10 * math.sin(gt * 4), 40 * q, PINK)
        star4(ctx, 940, 760, 20 * q, q, YELLOW, gt)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
