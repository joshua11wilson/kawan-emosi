"""Episode 017 — Mendengarkan aktif: kenapa curhat malah dinasihati terasa nggak enak.
Sumber:
(1) Weger, Castle Bell, Minei & Robinson (2014), International Journal of Listening 28(1):13-31,
    "The Relative Effectiveness of Active Listening in Initial Interactions". 115 partisipan (mahasiswa) bercerita
    (tentang kekecewaan terbesar mereka di kampus) kepada konfederat terlatih yang membalas dengan active listening,
    advice, atau simple acknowledgement. "participants who received active listening responses felt more understood
    than participants who received either advice or simple acknowledgements." (Kepuasan obrolan aktif = nasihat,
    jadi narasi HANYA mengklaim "paling merasa dipahami".) Dicek di abstrak UCF STARS, Florida Tech news #328,
    dan Greater Good in Action (Berkeley) "Active Listening".
(2) Itzchakov, DeMarree, Kluger & Turjeman-Levi (2018), PubMed 29347879: "The Listener Sets the Tone: High-Quality Listening Increases
    Attitude Clarity..." PSPB 2018, 5 eksperimen: high-quality listening "reduces speakers' social anxiety and leads
    them to delve deeper ... (greater self-awareness)", "increasing attitude clarity". Dicek juga di APA Speaking of
    Psychology ep. 386 (Guy Itzchakov): kecemasan pembicara turun, introspeksi lebih dalam.
    Narasi: "lebih tenang, dan lebih jernih memahami pikirannya" (tanpa angka).
Tips (Greater Good in Action, adaptasi Markman dkk. 1994): parafrase ("kedengarannya..."), tanya untuk klarifikasi,
hindari menghakimi & buru-buru memberi nasihat.
"""
from ke_lib import *

TITLE = "Curhat, Malah Dinasihati?"
YT_TITLE = "Mendengarkan Aktif: Curhat Kok Malah Dinasihati? #shorts"
SLUG = "017-mendengarkan-aktif"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips berkomunikasi"

LINES = [
 "Pernah curhat, terus malah langsung dikasih nasihat?",
 "Wajar kalau kesal. Kadang kita cuma pengin dipahami.",
 "Riset tahun 2014, seratus lima belas mahasiswa curhat, lalu dibalas nasihat, jawaban singkat, atau didengarkan aktif.",
 "Yang didengarkan secara aktif, paling merasa dipahami.",
 "Riset lain menemukan, didengarkan dengan baik bikin orang lebih tenang, dan lebih jernih memahami pikirannya.",
 "Coba ulangi pakai kata-katamu: kamu capek ya? Lalu tanya, dan tahan dulu nasihatnya.",
 "Kirim ke teman yang jago dengerin, dan follow kawan emosi. Jadi, pernah curhat,",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.0, 5.6, 3.4, 5.4, 5.2, 5.0]
SEND_CTA = "Kirim ke teman yang jago dengerin!"

TEXTS = [
 [(0, ["*Curhat*, malah", "langsung *dinasihati*?"])],
 [(0, ["Kadang kita cuma", "pengin *dipahami*"])],
 [(0, ["Riset *2014*"]), (0.35, ["*115 mahasiswa* curhat,", "dibalas *3 cara* beda"])],
 [(0, ["*Didengarkan aktif*"]), (0.35, ["paling merasa", "*dipahami*"])],
 [(0, ["Didengarkan dengan baik:"]), (0.4, ["lebih *tenang*,", "pikiran lebih *jernih*"])],
 [(0, ["Ulangi: \"Kamu *capek* ya?\""]), (0.5, ["Tanya dulu,", "*tahan* nasihatnya"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, pernah curhat..."])],
]
B2 = 0.0

CAPTION = """Pernah curhat, terus malah langsung dikasih nasihat? 😮‍💨

Wajar kalau rasanya kesal. Kadang yang kita butuhkan bukan solusi, tapi dipahami dulu. Dalam riset Weger dkk. (2014, International Journal of Listening), 115 mahasiswa bercerita tentang kekecewaan mereka, lalu lawan bicaranya membalas dengan salah satu dari tiga cara: memberi nasihat, menjawab singkat, atau mendengarkan aktif (mengulang inti cerita dan bertanya). Hasilnya, yang didengarkan secara aktif paling merasa dipahami.

Riset Itzchakov dkk. (2018, Personality and Social Psychology Bulletin) juga menemukan bahwa didengarkan dengan baik membuat orang yang bercerita lebih tidak cemas dan lebih jernih memahami pikirannya sendiri.

💡 Tips mendengarkan aktif:
1. Ulangi inti ceritanya pakai kata-katamu: "Kedengarannya kamu capek banget ya?"
2. Tanya untuk memahami: "Terus kamu ngerasa gimana?"
3. Tahan dulu nasihat dan penilaian. Kalau mau kasih saran, tanya dulu: "Mau didengerin aja, atau mau saran?"

Kamu tipe yang suka langsung kasih solusi, atau dengerin dulu? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #komunikasi #tipskomunikasi #mendengarkan #curhat #empati"""

# ---------- karakter ----------
RANI = Person(SKIN[2], HAIR[1], "long", LILAC, pants="#2F3A5A")              # tokoh utama (yang curhat)
BIMA = Person(SKIN[1], HAIR[0], "short", MINT, pants="#3A3F6B")              # teman


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def ear(ctx, x, y, s, a=1.0, col=PEACH):
    """telinga sederhana (simbol mendengarkan)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-0.1, 0.9); ctx.curve_to(-0.7, 0.8, -0.7, 0.1, -0.5, -0.3)
    ctx.curve_to(-0.3, -1.0, 0.7, -1.0, 0.7, -0.2); ctx.curve_to(0.7, 0.3, 0.2, 0.3, 0.2, 0.7)
    ctx.curve_to(0.2, 0.95, 0.05, 1.0, -0.1, 0.9); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.09); ctx.stroke()
    ctx.move_to(-0.2, 0.2); ctx.curve_to(-0.3, -0.4, 0.4, -0.6, 0.35, -0.1)
    ctx.set_line_width(0.08); ctx.stroke()
    ctx.restore()

def cloud(ctx, x, y, s, a=1.0, col="#8E86A8"):
    """awan mendung (rasa cemas)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for cx, cy, r in ((-0.6, 0.1, 0.45), (0, -0.2, 0.6), (0.6, 0.1, 0.45), (0, 0.25, 0.45)):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.new_sub_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def bulb(ctx, x, y, s, a=1.0, glow=0.0):
    """bohlam (pikiran jernih)."""
    if glow > 0:
        ctx.arc(x, y, s * 1.7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, 0.25 * glow * a)); ctx.fill()
    ctx.arc(x, y, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(8); ctx.stroke()
    rounded_rect(ctx, x - s * 0.45, y + s * 0.85, s * 0.9, s * 0.6, 8)
    ctx.set_source_rgba(*hexc("#B9B3CC", a)); ctx.fill()

def check(ctx, x, y, s, a=1.0, col=MINT):
    ctx.arc(x, y, s, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.move_to(x - s * 0.45, y); ctx.line_to(x - s * 0.1, y + s * 0.38); ctx.line_to(x + s * 0.5, y - s * 0.35)
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.set_line_width(s * 0.22); ctx.set_line_cap(1); ctx.stroke()

def hook_scene(ctx, gt):
    """Rani curhat sedih, Bima langsung menunjuk: 'Harusnya kamu...'."""
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, RANI, 300, 1180, 64, gt, "sad", ("chest", "down"), look=0.5,
                talk=0.2 + 0.2 * math.sin(gt * 7))
    text_bubble(ctx, 300, 560, "Aku capek banget...", size=40, tail=-1)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 62, gt, "neutral", ("hip", "point"), look=-0.5,
                talk=0.4 + 0.4 * math.sin(gt * 10))
    text_bubble(ctx, 780, 740, "Harusnya kamu...", size=40, col=CORAL, tail=1)
    sweat(ctx, 395, 690 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, RANI, 540, 1180, 68, gt, "sad", ("hug", "hug"), look=0.0)
    p = min(1, ease_back(prog(t, 0.15, 0.6)))
    text_bubble(ctx, 540, 520, "Aku cuma pengin didengar", size=40, a=p, thought=True, tail=0)
    for k in range(3):
        q = min(1, ease_back(prog(t, 0.4 + 0.12 * k, 0.7 + 0.12 * k)))
        heart(ctx, 330 + k * 210, 660 + 10 * math.sin(gt * 3 + k), 26 * q + 0.1, PINK, q)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 440, "RISET 2014", LILAC, min(1, p))
    shadow(ctx, 230, 1185, 90, 0.3)
    draw_person(ctx, RANI, 230, 1180, 58, gt, "worried", ("chest", "down"), look=0.5,
                talk=0.2 + 0.2 * math.sin(gt * 7))
    opts = [("Nasihat", CORAL), ("\"Oke...\"", SKY), ("Dengar aktif", MINT)]
    for k, (s, col) in enumerate(opts):
        q = min(1, ease_back(prog(t, 0.15 + 0.15 * k, 0.45 + 0.15 * k)))
        label_pill(ctx, 700, 580 + k * 110, s, col, q, size=40)
    if t >= B2:
        cols = [MINT, SKY, PEACH, PINK, LILAC, YELLOW]
        for k in range(10):
            c = min(1, ease_back(prog(t, B2 + 0.05 * k, B2 + 0.05 * k + 0.35)))
            x = 520 + (k % 5) * 80; y = 1000 + (k // 5) * 95 + 4 * math.sin(gt * 3 + k)
            people_icon(ctx, x, y, 28 * max(c, 0.01), cols[k % 6], min(1, c))

def s4(ctx, t, gt):
    label_pill(ctx, 540, 430, "MERASA DIPAHAMI", LILAC, 1.0, size=40)
    opts = [("Nasihat", CORAL, 330), ("\"Oke...\"", SKY, 450), ("Dengar aktif", MINT, 600)]
    for k, (s, col, y) in enumerate(opts):
        win = k == 2
        sc = 1.0 + (0.25 * min(1, ease_back(prog(t, 0.3, 0.7))) if win else 0)
        a = 1.0 if win else 1.0 - 0.45 * prog(t, 0.3, 0.6)
        label_pill(ctx, 540, 530 + k * 95, s, col, a, size=int(40 * sc))
    q = min(1, ease_back(prog(t, 0.35, 0.75)))
    check(ctx, 850, 720, 40 * q + 0.1, q)
    shadow(ctx, 540, 1185, 105, 0.3)
    draw_person(ctx, RANI, 540, 1190, 48, gt, "happy" if t > 0.4 else "neutral",
                ("chest", "wave") if t > 0.4 else ("down", "down"), look=0.0)
    for k in range(3):
        star4(ctx, 380 + k * 160, 900 + 8 * math.sin(gt * 3 + k), 18 * q, q, YELLOW, gt)

def s5(ctx, t, gt):
    shadow(ctx, 540, 1185, 115, 0.3)
    calm = t >= B2
    draw_person(ctx, RANI, 540, 1180, 66, gt, "calm" if calm else "worried",
                ("down", "down") if calm else ("think", "down"), look=0.0)
    shrink = 1 - prog(t, B2, B2 + 0.35) if calm else 1.0
    if shrink > 0.02:
        cloud(ctx, 540, 520 + 6 * math.sin(gt * 2), 130 * shrink, shrink)
        for k in range(3):
            ctx.move_to(470 + k * 70, 600); ctx.line_to(455 + k * 70, 650)
            ctx.set_source_rgba(*hexc(SKY, 0.8 * shrink)); ctx.set_line_width(8); ctx.stroke()
    if calm:
        q = min(1, ease_back(prog(t, B2 + 0.2, B2 + 0.55)))
        bulb(ctx, 540, 520, 70 * q + 0.1, q, glow=0.6 + 0.4 * math.sin(gt * 4))
        ear(ctx, 300, 640, 60 * q + 0.1, q)
        breath_ring(ctx, 780, 640, 50, 0.5 + 0.5 * math.sin(gt * 2), q)

def s6(ctx, t, gt):
    shadow(ctx, 300, 1185, 105, 0.3)
    draw_person(ctx, RANI, 300, 1180, 64, gt, "happy" if t >= B2 else "calm", ("chest", "down"), look=0.5,
                talk=0.2 + 0.2 * math.sin(gt * 7))
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 790, 1180, 62, gt, "calm", ("think", "down"), look=-0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t < B2 else 0.0)
    steps = [("Ulangi", PEACH), ("Tanya", LILAC), ("Tahan nasihat", MINT)]
    for k, (s, col) in enumerate(steps):
        q = min(1, ease_back(prog(t, 0.1 + 0.2 * k, 0.45 + 0.2 * k)))
        label_pill(ctx, 540, 470 + k * 95, s, col, q, size=38)
    q = min(1, ease_back(prog(t, 0.2, 0.5)))
    ear(ctx, 690, 800, 46 * q + 0.1, q)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        heart(ctx, 545, 830 + 10 * math.sin(gt * 4), 36 * q2 + 0.1, PINK, q2)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
