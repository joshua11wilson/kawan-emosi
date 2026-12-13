"""Episode 025 — Pertanyaan lanjutan bikin kita lebih disukai (question-asking increases liking).
Sumber (dicek 13 Des 2026):
(1) Huang, Yeomans, Brooks, Minson & Gino (2017), "It doesn't hurt to ask: Question-asking increases liking",
    Journal of Personality and Social Psychology, doi 10.1037/pspi0000097 — abstrak (HKS Harvard): "people who ask
    more questions, particularly follow-up questions, are better liked by their conversation partners";
    penjelasan: dinilai lebih "responsive" (listening, understanding, validation, and care); speed daters yang
    bertanya lebih banyak follow-up lebih sering dapat second date; orang tidak mengantisipasi manfaat ini.
(2) HBS Working Knowledge (30 Okt 2017): chat online 15 menit, satu pihak disuruh bertanya "at least nine" vs
    "at most four"; "In all three studies, those who asked follow-up questions were better liked";
    Brooks: rentetan pertanyaan tanpa bercerita tentang diri sendiri bisa terasa tertutup/invasif.
(3) APS (psychologicalscience.org), "Asking Questions Increases Likability": 15 menit chat, 430 peserta studi 1,
    yang disuruh banyak bertanya "came across as more responsive, and therefore more likable".
Narasi hanya memakai: 2017, peneliti Harvard, ratusan orang chat online 15 menit, yang disuruh banyak bertanya
lebih disukai, terutama pertanyaan lanjutan, terlihat mendengarkan & peduli. Tips: tanya lanjutan, jangan interogasi.
"""
from ke_lib import *

TITLE = "Bingung Mau Ngobrol Apa?"
YT_TITLE = "Trik Ngobrol Biar Disukai: Pertanyaan Lanjutan #shorts"
SLUG = "025-pertanyaan-lanjutan"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Komunikasi"

LINES = [
 "Bingung mau ngobrol apa, pas baru kenalan?",
 "Tenang, nggak perlu jago ngelucu. Cukup, banyak bertanya.",
 "Tahun dua ribu tujuh belas, peneliti Harvard minta ratusan orang chatting online, lima belas menit.",
 "Yang disuruh banyak bertanya, lebih disukai lawan bicaranya. Terutama yang pakai pertanyaan lanjutan.",
 "Ternyata, pertanyaan lanjutan bikin kita terlihat benar-benar mendengarkan, dan peduli.",
 "Jadi, habis dia cerita, tanya lagi, terus gimana? Tapi jangan kayak interogasi, ya.",
 "Kirim ke teman yang suka mati gaya, dan follow kawan emosi. Jadi, masih bingung mau ngobrol apa?",
]
RATE = "+15%"
MIN_DUR = [3.2, 3.8, 5.4, 5.8, 4.8, 5.0, 5.2]
SEND_CTA = "Kirim ke teman yang suka mati gaya!"

TEXTS = [
 [(0, ["Bingung mau *ngobrol*", "*apa* pas kenalan?"])],
 [(0, ["Nggak perlu", "jago *ngelucu*"]), (0.4, ["Cukup", "banyak *bertanya*"])],
 [(0, ["Peneliti *Harvard*, *2017*"]), (0.4, ["*chatting* online", "*15* *menit*"])],
 [(0, ["Banyak bertanya =", "lebih *disukai*"]), (0.5, ["terutama *pertanyaan*", "*lanjutan*"])],
 [(0, ["Terlihat benar-benar", "*mendengarkan*"]), (0.5, ["dan *peduli*"])],
 [(0, ["Tanya lagi:", "\"terus *gimana*?\""]), (0.55, ["Tapi jangan kayak", "*interogasi*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Masih bingung", "mau ngobrol apa?"])],
]
B2 = 0.0

CAPTION = """Suka mati gaya pas baru kenalan sama orang, bingung mau ngomong apa? 😶

Kabar baiknya, kamu nggak harus lucu atau pintar ngomong. Tahun 2017, peneliti Harvard (Huang, Yeomans, Brooks, Minson & Gino, Journal of Personality and Social Psychology) meminta ratusan orang chatting online berpasangan selama 15 menit. Sebagian disuruh banyak bertanya, sebagian lagi disuruh sedikit bertanya. Hasilnya, yang banyak bertanya lebih disukai lawan bicaranya, terutama yang memakai pertanyaan lanjutan (follow-up question). Di studi speed dating, orang yang lebih banyak bertanya lanjutan juga lebih sering mendapat jawaban "ya" untuk kencan kedua.

Kenapa? Pertanyaan lanjutan menunjukkan kita benar-benar mendengarkan, memahami, dan peduli. Uniknya, kebanyakan orang tidak menyadari manfaat ini, jadi jarang bertanya.

💡 Tips:
1. Setelah dia cerita, tanya lebih dalam: "Terus gimana?", "Kok bisa?", "Rasanya gimana?"
2. Jangan cuma nanya beruntun kayak interogasi, ceritakan juga sedikit tentang dirimu.
3. Hindari pertanyaan yang terlalu pribadi di awal kenalan.

Kamu tipe yang suka nanya atau suka cerita? Tulis di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #komunikasi #tipsngobrol #percayadiri #faktapsikologi #pertemanan"""

# ---------- karakter ----------
SARI = Person(SKIN[1], HAIR[0], "hijab", PEACH, pants="#3A3F6B", hijab=LILAC)        # tokoh utama
BIMA = Person(SKIN[2], HAIR[2], "spiky", SKY, pants="#2F3A5A")                       # kenalan baru
CHATTERS = [Person(SKIN[0], HAIR[1], "bun", MINT), Person(SKIN[3], HAIR[0], "curly", CORAL),
            Person(SKIN[2], HAIR[3], "short", "#FFD54A"), Person(SKIN[1], HAIR[2], "long", LILAC)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def qmark(ctx, x, y, r, col=YELLOW, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(4); ctx.stroke()
    set_font(ctx, int(r * 1.3)); e = ctx.text_extents("?")
    ctx.move_to(x - e.x_advance / 2, y + r * 0.45); ctx.show_text("?"); ctx.new_path()

def laptop(ctx, x, y, s, a=1.0, gt=0.0, side=1):
    """laptop dengan jendela chat; (x,y) = tengah bawah."""
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -s, -s * 1.3, s * 2, s * 1.2, 14); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    rounded_rect(ctx, -s * 0.9, -s * 1.2, s * 1.8, s * 1.0, 8); ctx.set_source_rgba(*hexc("#FFF6EE", a)); ctx.fill()
    for k in range(3):
        left = (k + side) % 2 == 0
        w = s * (0.9 if k != 1 else 0.7) * (0.85 + 0.15 * math.sin(gt * 2 + k))
        bx = -s * 0.8 if left else s * 0.8 - w
        rounded_rect(ctx, bx, -s * 1.1 + k * s * 0.3, w, s * 0.22, 10)
        ctx.set_source_rgba(*hexc(MINT if left else SKY, a)); ctx.fill()
    rounded_rect(ctx, -s * 1.15, -s * 0.12, s * 2.3, s * 0.14, 6); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()
    ctx.restore()

def clock(ctx, x, y, r, gt, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6); ctx.stroke()
    ang = gt * 2.0
    ctx.move_to(x, y); ctx.line_to(x + r * 0.7 * math.sin(ang), y - r * 0.7 * math.cos(ang)); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x, y - r * 0.45); ctx.stroke()

def hook_scene(ctx, gt):
    """Sari dan Bima baru kenalan, hening canggung."""
    shadow(ctx, 330, 1185, 110, 0.3)
    draw_person(ctx, SARI, 330, 1180, 66, gt, "worried", ("think", "down"), look=0.5)
    shadow(ctx, 790, 1185, 110, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 64, gt, "neutral", ("down", "phone"), look=-0.3)
    phone(ctx, 740, 870, 0.9)
    text_bubble(ctx, 360, 470, "Ngomong apa ya...", size=44, thought=True, tail=-1)
    for k in range(3):
        ctx.new_path(); ctx.arc(520 + 40 * k, 640 + 6 * math.sin(gt * 4 + k), 9, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.fill()
    sweat(ctx, 250, 760 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 330, 1185, 110, 0.3)
    draw_person(ctx, SARI, 330, 1180, 64, gt, "happy" if t >= B2 else "calm", ("wave", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t >= B2 else 0.0)
    shadow(ctx, 790, 1185, 110, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 62, gt, "happy" if t >= B2 else "neutral", ("down", "down"), look=-0.5)
    if t < B2:
        q = min(1, ease_back(prog(t, 0.0, 0.35)))
        label_pill(ctx, 540, 460, "Nggak perlu ngelucu", PEACH, min(1, q), size=40)
    else:
        q = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        text_bubble(ctx, 380, 480, "Kamu suka apa?", size=42, a=min(1, q), tail=-1)
        for k, (x, y) in enumerate([(620, 620), (900, 520), (980, 700)]):
            c = min(1, ease_back(prog(t, B2 + 0.12 * k, B2 + 0.12 * k + 0.35)))
            qmark(ctx, x, y + 10 * math.sin(gt * 3 + k), 34 * c + 0.1, (YELLOW, MINT, PINK)[k], min(1, c))

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "HARVARD, 2017", LILAC, p)
    for k, pp in enumerate(CHATTERS):
        x = (150, 360, 720, 930)[k]
        draw_bust(ctx, pp, x, 1200, 42, gt, "happy", phase=k * 1.3)
    q = min(1, ease_back(prog(t, 0.1, 0.45)))
    laptop(ctx, 330, 980, 120 * q + 0.1, min(1, q), gt, side=0)
    laptop(ctx, 750, 980, 120 * q + 0.1, min(1, q), gt, side=1)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        clock(ctx, 540, 620, 70 * c + 0.1, gt, min(1, c))
        label_pill(ctx, 540, 740, "15 MENIT", YELLOW, min(1, c), size=36)

def s4(ctx, t, gt):
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, SARI, 300, 1180, 62, gt, "happy", ("point", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 62, gt, "love" if t >= B2 else "happy", ("chest", "down"), look=-0.5)
    for j in range(3):
        c = min(1, ease_back(prog(t, 0.1 * j, 0.1 * j + 0.35)))
        qmark(ctx, 250 + 90 * j, 560 - 14 * math.sin(gt * 3 + j), 30 * c + 0.1, YELLOW, min(1, c))
    for j in range(3):
        c = min(1, ease_back(prog(t, 0.4 + 0.1 * j, 0.75 + 0.1 * j)))
        heart(ctx, 700 + 80 * j, 600 - 12 * math.sin(gt * 3 + j), 32 * c + 0.1, PINK, min(1, c))
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 540, 440, "PERTANYAAN LANJUTAN", MINT, min(1, q), size=40)

def s5(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, SARI, 330, 1180, 62, gt, "calm" if t < B2 else "happy", ("chest" if t >= B2 else "down", "down"),
                look=0.5)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 62, gt, "happy", ("wave", "down"), look=-0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    text_bubble(ctx, 760, 480, "Terus aku...", size=40, tail=1)
    # gelombang "mendengarkan" menuju Sari
    for k in range(3):
        ph = (gt * 0.8 + k / 3) % 1
        ctx.new_path(); ctx.arc(330, 700, 60 + 120 * ph, -0.6, 0.6)
        ctx.set_source_rgba(*hexc(MINT, 0.8 * (1 - ph))); ctx.set_line_width(8); ctx.stroke()
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        heart(ctx, 330, 560 + 8 * math.sin(gt * 3), 48 * q + 0.1, CORAL, min(1, q))

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, SARI, 330, 1180, 62, gt, "happy" if t < B2 else "shock", ("wave" if t < B2 else "cover", "down"),
                look=0.5, talk=0.3 + 0.3 * math.sin(gt * 8) if t < B2 else 0.0)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 60, gt, "happy" if t < B2 else "worried", ("think", "down"), look=-0.5)
    if t < B2:
        q = min(1, ease_back(prog(t, 0.05, 0.4)))
        text_bubble(ctx, 420, 480, "Terus gimana?", size=44, a=min(1, q), tail=-1)
    else:
        for k in range(6):
            c = min(1, ease_back(prog(t, B2 + 0.06 * k, B2 + 0.06 * k + 0.3)))
            qmark(ctx, 180 + 150 * k, 520 + 70 * (k % 2) + 8 * math.sin(gt * 6 + k), 30 * c + 0.1, CORAL, min(1, c))
        q2 = min(1, ease_back(prog(t, B2 + 0.4, B2 + 0.8)))
        label_pill(ctx, 540, 720, "JANGAN INTEROGASI", YELLOW, min(1, q2), size=40)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
