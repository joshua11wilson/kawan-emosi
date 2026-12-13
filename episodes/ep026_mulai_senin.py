"""Episode 026 — "Mulai Senin deh": fresh start effect (Dai, Milkman & Riis, 2014).
Sumber (dicek 13 Des 2026):
(1) Dai, Milkman & Riis (2014), "The Fresh Start Effect: Temporal Landmarks Motivate Aspirational Behavior",
    Management Science, doi 10.1287/mnsc.2014.1901 (PDF di faculty.wharton.upenn.edu) — abstrak: "gym visits
    (Study 2) ... all increase following temporal landmarks (e.g., the outset of a new week, month, year, or
    semester; a birthday; a holiday)"; landmark "relegate past imperfections to a previous period"; membuat orang
    "feel disconnected from their past imperfections".
(2) Knowledge at Wharton (6 Jan 2014), "Need a Fresh Start? Here's When to Begin": kunjungan gym "increased
    drastically" di awal semester, minggu, bulan, tahun, dan setelah ulang tahun; Milkman: "Fresh starts can create
    a sense of separation from our past selves and past failures"; Dai: ada banyak kesempatan, bukan cuma Tahun Baru;
    motivasi bisa hanya naik sebentar.
(3) Coglode "Fresh Start Effect": "11,912 members of a gym ... over 442 days"; peluang ke gym naik di awal minggu,
    bulan, dan semester. (4) The Daily Pennsylvanian (16 Jan 2014): mahasiswa lebih sering ke gym setelah ulang tahun
    dan awal semester.
Narasi hanya memakai: 2014, peneliti Wharton, hampir 12 ribu anggota gym, kunjungan naik di awal minggu/bulan/
semester & setelah ulang tahun, nama efek, rasa terpisah dari diri yang lama. Persentase tidak dipakai.
Topik "diet" dari studi 1 sengaja TIDAK disebut (aturan keamanan gangguan makan).
"""
from ke_lib import *

TITLE = "Mulai Senin Deh?"
YT_TITLE = "Kenapa Kita Suka Bilang Mulai Senin? Fresh Start Effect #shorts"
SLUG = "026-mulai-senin"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Pernah janji, mulai Senin aku berubah?",
 "Tenang, itu bukan cuma alasan. Ada penjelasan ilmiahnya.",
 "Tahun dua ribu empat belas, peneliti Wharton melacak hampir dua belas ribu anggota gym.",
 "Kunjungan gym naik di awal minggu, awal bulan, awal semester, dan setelah ulang tahun.",
 "Namanya fresh start effect. Tanggal baru bikin kita merasa terpisah, dari diri yang lama.",
 "Tipsnya, nggak usah nunggu tahun baru. Pilih Senin terdekat, dan siapkan satu rencana kecil.",
 "Kirim ke teman yang hobi mulai Senin, dan follow kawan emosi. Jadi, kamu juga mau mulai Senin?",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.8, 5.4, 5.4, 5.4, 5.6, 5.4]
SEND_CTA = "Kirim ke teman yang hobi mulai Senin!"

TEXTS = [
 [(0, ["Pernah janji", "mulai *Senin*?"])],
 [(0, ["Bukan cuma", "*alasan*"]), (0.4, ["Ada penjelasan", "*ilmiahnya*"])],
 [(0, ["Peneliti *Wharton*, *2014*"]), (0.45, ["hampir *12.000*", "anggota *gym*"])],
 [(0, ["Kunjungan gym *naik*"]), (0.35, ["awal *minggu*, *bulan*,", "*semester*, habis *ultah*"])],
 [(0, ["*Fresh* *start* *effect*"]), (0.4, ["terasa terpisah dari", "*diri* *yang* *lama*"])],
 [(0, ["Nggak usah nunggu", "*tahun* *baru*"]), (0.45, ["*Senin* terdekat +", "1 *rencana* *kecil*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Kamu juga mau", "mulai *Senin*?"])],
]
B2 = 0.0

CAPTION = """Pernah janji "mulai Senin deh, aku berubah"? Atau nunggu tahun baru buat mulai kebiasaan baru? 📅

Ternyata itu bukan cuma alasan. Tahun 2014, peneliti Wharton (Hengchen Dai, Katherine Milkman & Jason Riis, jurnal Management Science) melacak kunjungan hampir 12 ribu anggota gym kampus. Hasilnya, kunjungan gym naik di awal minggu, awal bulan, awal semester, dan setelah ulang tahun. Pola serupa juga terlihat di data lain, misalnya orang lebih sering membuat komitmen untuk mencapai tujuan di awal periode baru.

Namanya fresh start effect. Tanggal-tanggal "penanda waktu" bikin kita merasa terpisah dari diri yang lama beserta kegagalannya, jadi lebih semangat memulai. Tapi kata penelitinya, semangat ini bisa cuma naik sebentar, jadi manfaatkan dengan rencana.

💡 Tips:
1. Nggak perlu nunggu 1 Januari. Senin depan, tanggal 1, atau habis ulang tahun juga bisa jadi "awal baru".
2. Siapkan satu rencana kecil yang jelas, misalnya "Senin jam 7 jalan kaki 15 menit".
3. Kalau gagal sehari, nggak apa-apa. Minggu depan selalu ada awal baru lagi.

Kebiasaan apa yang mau kamu mulai Senin ini? Tulis di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #freshstart #motivasi #resolusi #faktapsikologi #kebiasaanbaik"""

# ---------- karakter ----------
DIMAS = Person(SKIN[2], HAIR[0], "short", MINT, pants="#2F3A5A")                    # tokoh utama
GYMMERS = [Person(SKIN[0], HAIR[1], "hijab", CORAL, hijab=SKY), Person(SKIN[3], HAIR[0], "curly", YELLOW),
           Person(SKIN[1], HAIR[2], "spiky", LILAC), Person(SKIN[2], HAIR[3], "long", PEACH)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def calendar(ctx, x, y, w, head, body, a=1.0, col=CORAL, circle=0.0, gt=0.0):
    """kalender sobek; (x,y) = tengah. circle 0..1 = lingkaran spidol."""
    h = w * 1.05
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 22); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6); ctx.stroke()
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h * 0.28, 22); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    for k in (-1, 1):
        ctx.new_path(); ctx.arc(x + k * w * 0.25, y - h / 2, w * 0.05, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    set_font(ctx, int(w * 0.14)); e = ctx.text_extents(head)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y - h / 2 + h * 0.19); ctx.show_text(head)
    set_font(ctx, int(w * 0.34)); e = ctx.text_extents(body)
    ctx.move_to(x - e.x_advance / 2, y + h * 0.27); ctx.show_text(body)
    if circle > 0:
        ctx.new_path(); ctx.set_line_width(9); ctx.set_source_rgba(*hexc(PINK, a))
        ctx.save(); ctx.translate(x, y + h * 0.14); ctx.scale(1.0, 0.7)
        ctx.arc(0, 0, w * 0.4, -1.8, -1.8 + 2 * math.pi * circle * 1.05); ctx.restore(); ctx.stroke()

def dumbbell(ctx, x, y, s, a=1.0, col=SKY, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rounded_rect(ctx, -s, -s * 0.1, s * 2, s * 0.2, s * 0.08); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    for k in (-1, 1):
        rounded_rect(ctx, k * s * 0.8 - s * 0.18, -s * 0.45, s * 0.36, s * 0.9, s * 0.1)
        ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def bar(ctx, x, base, w, h, col, a=1.0):
    rounded_rect(ctx, x - w / 2, base - h, w, h, 16); ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()

def small_label(ctx, x, y, text, size=32, col=WHITE, a=1.0):
    set_font(ctx, size); e = ctx.text_extents(text)
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y); ctx.show_text(text)

def hook_scene(ctx, gt):
    """Dimas menatap kalender, berjanji 'mulai Senin'."""
    shadow(ctx, 360, 1185, 115, 0.3)
    draw_person(ctx, DIMAS, 360, 1180, 68, gt, "worried", ("think", "down"), look=0.6)
    calendar(ctx, 790, 820, 300, "SENIN", "1", circle=1.0, gt=gt)
    text_bubble(ctx, 380, 470, "Mulai Senin deh...", size=46, thought=True, tail=-1)
    sweat(ctx, 270, 760 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 360, 1185, 115, 0.3)
    draw_person(ctx, DIMAS, 360, 1180, 66, gt, "happy" if t >= B2 else "calm",
                ("up" if t >= B2 else "down", "down"), look=0.5)
    if t < B2:
        q = min(1, ease_back(prog(t, 0.0, 0.35)))
        label_pill(ctx, 700, 520, "Bukan cuma alasan", PEACH, min(1, q), size=40)
        calendar(ctx, 800, 860, 240, "SENIN", "1", a=min(1, q), circle=1.0)
    else:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 640, 500, "ADA RISETNYA!", MINT, min(1, q), size=44)
        for k, (x, y) in enumerate([(640, 700), (880, 640), (960, 860), (760, 900)]):
            c = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35)))
            star4(ctx, x, y + 10 * math.sin(gt * 3 + k), 34 * c + 0.1, min(1, c), (YELLOW, MINT, PINK, SKY)[k], gt)

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "WHARTON, 2014", LILAC, p)
    for k, pp in enumerate(GYMMERS):
        x = (170, 390, 690, 910)[k]
        draw_bust(ctx, pp, x, 1200, 44, gt, "happy", phase=k * 1.3)
    for k in range(3):
        c = min(1, ease_back(prog(t, 0.15 + 0.12 * k, 0.5 + 0.12 * k)))
        dumbbell(ctx, 300 + 240 * k, 700 + 14 * math.sin(gt * 3 + k), 90 * c + 0.1, min(1, c),
                 (SKY, CORAL, MINT)[k], 0.2 * math.sin(gt * 2 + k))
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 540, 560, "± 12.000 ANGGOTA GYM", YELLOW, min(1, c), size=38)

def s4(ctx, t, gt):
    shadow(ctx, 170, 1185, 80, 0.3)
    draw_person(ctx, DIMAS, 170, 1180, 50, gt, "shock" if t < 1.2 else "happy", ("point", "down"), look=0.6)
    base = 1150
    cols = [CORAL, MINT, SKY, PINK]
    labs = ["Senin", "Tgl 1", "Semester", "Ultah"]
    for k in range(4):
        x = 400 + 170 * k
        bar(ctx, x, base, 110, 120, "#6A4A80")  # garis dasar biasa
        g = ease_out(prog(t, 0.3 + 0.35 * k, 1.0 + 0.35 * k))
        hh = 120 + (260 + 40 * (k % 2)) * g
        bar(ctx, x, base, 110, hh, cols[k])
        if g > 0.9:
            star4(ctx, x, base - hh - 40 + 6 * math.sin(gt * 4 + k), 22, 1.0, YELLOW, gt)
        small_label(ctx, x, base + 46, labs[k], 32)
    label_pill(ctx, 640, 470, "KUNJUNGAN GYM NAIK", YELLOW, min(1, ease_back(prog(t, 0, 0.35))), size=38)

def s5(ctx, t, gt):
    # diri lama (pudar, sedih) di kiri, diri baru (ceria) di kanan
    shadow(ctx, 250, 1185, 95, 0.25)
    draw_person(ctx, DIMAS, 250, 1180, 56, gt, "sad", ("down", "down"), look=0.3, a=0.45)
    small_label(ctx, 250, 1240, "diri lama", 30, a=0.7)
    shadow(ctx, 830, 1185, 105, 0.3)
    draw_person(ctx, DIMAS, 830, 1180, 64, gt, "happy", ("wave", "down"), look=-0.4)
    label_pill(ctx, 540, 450, "FRESH START EFFECT", CORAL, min(1, ease_back(prog(t, 0, 0.35))), size=42)
    if t >= B2:
        c = min(1, ease_out(prog(t, B2, B2 + 0.6)))
        ctx.set_source_rgba(*hexc(YELLOW, c)); ctx.set_line_width(8)
        ctx.set_dash([22, 16], -gt * 60)
        ctx.move_to(540, 560); ctx.line_to(540, 1150); ctx.stroke(); ctx.set_dash([])
        for k in range(3):
            star4(ctx, 760 + 70 * k, 560 + 20 * math.sin(gt * 3 + k), 22 * c + 0.1, c, YELLOW, gt)
    q = min(1, ease_back(prog(t, 0.1, 0.5)))
    calendar(ctx, 540, 760, 180 * q + 1, "BARU", "1", a=min(1, q), col=MINT)

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 110, 0.3)
    draw_person(ctx, DIMAS, 330, 1180, 64, gt, "calm" if t < B2 else "happy",
                ("down" if t < B2 else "point", "down"), look=0.6, talk=0.3 + 0.3 * math.sin(gt * 8))
    if t < B2:
        q = min(1, ease_back(prog(t, 0.05, 0.4)))
        calendar(ctx, 780, 760, 260, "1 JAN", "?", a=min(1, q), col=LILAC)
        c = min(1, ease_out(prog(t, 0.6, 1.0)))
        ctx.set_source_rgba(*hexc(PINK, c)); ctx.set_line_width(14)
        ctx.move_to(660, 640); ctx.line_to(900, 900); ctx.stroke()
    else:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        calendar(ctx, 780, 690, 230, "SENIN", "1", a=min(1, q), circle=min(1, prog(t, B2 + 0.3, B2 + 0.9)))
        q2 = min(1, ease_back(prog(t, B2 + 0.6, B2 + 1.0)))
        rounded_rect(ctx, 610, 900, 340, 150, 24); ctx.set_source_rgba(*hexc(WHITE, q2)); ctx.fill()
        ctx.set_source_rgba(*hexc(MINT, q2)); ctx.set_line_width(10)
        ctx.move_to(640, 975); ctx.line_to(670, 1005); ctx.line_to(720, 945); ctx.stroke()
        small_label(ctx, 835, 990, "jalan 15'", 40, col=PLUM1, a=q2)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
