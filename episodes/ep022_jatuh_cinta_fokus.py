"""Episode 022 — Jatuh cinta bikin susah fokus.
Sumber (dicek 11 Des 2026):
(1) van Steenbergen, Langeslag, Band & Hommel (2013/2014), "Reduced cognitive control in passionate lovers",
    Motivation and Emotion (DOI 10.1007/s11031-013-9380-3). Rilis Universitas Leiden via ScienceDaily (11 Nov 2013):
    "Forty-three participants who had been in a relationship for less than half a year"; "the more in love they were,
    the less able they were to ignore the irrelevant information"; "no difference between men and women";
    penjelasan dugaan: "you spend a large part of your cognitive resources on thinking of your beloved";
    arah sebab belum pasti ("people who have reduced cognitive control may experience more intense love feelings").
(2) IamExpat (9 Nov 2013), "Being in love reduces focus levels": "43 subjects, all of whom had been in a relationship
    for six months or less"; "those who felt higher degrees of love were less efficient at distinguishing and ignoring
    useless information"; berlaku untuk pria dan wanita; Leiden University & University of Maryland.
Narasi hanya memakai: Leiden 2013, 43 orang, pacaran < 6 bulan, makin besar rasa cinta -> makin susah mengabaikan
info yang nggak penting (hubungan, bukan sebab), dugaan peneliti = pikiran sibuk memikirkan si dia.
Tips umum (HP disimpan saat kerja, waktu khusus untuk chat). Tidak mengklaim efeknya "pasti hilang".
"""
from ke_lib import *

TITLE = "Jatuh Cinta Bikin Susah Fokus?"
YT_TITLE = "Jatuh Cinta Bikin Susah Fokus? Ini Kata Riset #shorts"
SLUG = "022-jatuh-cinta-susah-fokus"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips asmara & cinta"

LINES = [
 "Lagi jatuh cinta, tapi kok susah banget fokus?",
 "Tenang, kamu nggak sendirian.",
 "Riset Universitas Leiden, tahun dua ribu tiga belas, menguji empat puluh tiga orang yang baru pacaran kurang dari enam bulan.",
 "Hasilnya, makin besar rasa cintanya, makin susah mengabaikan hal yang nggak penting saat mengerjakan tugas.",
 "Dugaan peneliti, sebagian pikiran kita lagi sibuk memikirkan si dia.",
 "Coba, simpan HP saat belajar atau kerja, lalu sisihkan waktu khusus buat chat dia.",
 "Kirim ke temanmu yang lagi kasmaran, dan follow kawan emosi. Jadi, lagi jatuh cinta,",
]
RATE = "+15%"
MIN_DUR = [3.4, 2.6, 6.4, 6.0, 4.2, 5.2, 4.8]
SEND_CTA = "Kirim ke teman yang lagi kasmaran!"

TEXTS = [
 [(0, ["Lagi jatuh *cinta*,", "kok susah *fokus*?"])],
 [(0, ["Kamu *nggak* *sendirian*"])],
 [(0, ["*Universitas* *Leiden*, *2013*"]), (0.45, ["*43* orang, pacaran", "kurang dari *6* *bulan*"])],
 [(0, ["Makin *besar* rasa cinta"]), (0.4, ["makin susah *abaikan*", "hal yang *nggak* *penting*"])],
 [(0, ["Pikiran lagi *sibuk*", "memikirkan *si* *dia*"])],
 [(0, ["*Simpan* *HP* saat kerja"]), (0.45, ["sisihkan *waktu* *khusus*", "buat chat dia"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, lagi jatuh cinta..."])],
]
B2 = 0.0

CAPTION = """Lagi jatuh cinta, tapi tiap mau belajar atau kerja pikiran malah melayang ke si dia? 💘

Tenang, kamu nggak sendirian. Riset van Steenbergen dan tim dari Universitas Leiden (2013, jurnal Motivation and Emotion) menguji 43 orang yang baru pacaran kurang dari 6 bulan. Hasilnya: makin besar rasa cinta yang mereka rasakan, makin susah mereka mengabaikan informasi yang nggak penting saat mengerjakan tugas. Dugaan peneliti, sebagian "tenaga" pikiran sedang dipakai untuk memikirkan si dia.

Catatan: ini studi kecil dan temuannya berupa hubungan, bukan sebab-akibat. Peneliti juga menyebut kemungkinan sebaliknya: orang yang kontrol fokusnya lebih rendah mungkin merasakan cinta lebih intens.

💡 Coba tips ini:
1. Simpan HP di luar jangkauan saat belajar atau kerja.
2. Sisihkan waktu khusus buat chat dia, misalnya setelah tugas selesai.
3. Kerja dalam sesi pendek, lalu istirahat sebentar.

Kamu tipe yang makin semangat atau makin buyar kalau lagi jatuh cinta? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #tipsasmara #jatuhcinta #fokus #produktif #faktapsikologi"""

# ---------- karakter ----------
BIMA = Person(SKIN[2], HAIR[0], "short", SKY, pants="#2F3A5A")       # tokoh utama
TEMAN = Person(SKIN[1], HAIR[1], "hijab", MINT, pants="#3A3F6B", hijab=LILAC)


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def desk(ctx, x, y, w, a=1.0):
    rounded_rect(ctx, x - w / 2, y, w, 60, 18); ctx.set_source_rgba(*hexc("#B07A5A", a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 - 10, y - 14, w + 20, 32, 14); ctx.set_source_rgba(*hexc("#D9A07A", a)); ctx.fill()
    for sx in (-1, 1):
        rounded_rect(ctx, x + sx * (w / 2 - 60) - 18, y + 50, 36, 160, 10)
        ctx.set_source_rgba(*hexc("#8C5A40", a)); ctx.fill()

def laptop(ctx, x, y, a=1.0, glow=0.5):
    """laptop dilihat dari belakang-depan: layar menghadap tokoh (punggung layar terlihat)."""
    rounded_rect(ctx, x - 150, y - 190, 300, 190, 18); ctx.set_source_rgba(*hexc("#6E6488", a)); ctx.fill()
    ctx.arc(x, y - 95, 18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a * (0.5 + 0.3 * glow))); ctx.fill()
    rounded_rect(ctx, x - 175, y - 6, 350, 20, 8); ctx.set_source_rgba(*hexc("#8D83A8", a)); ctx.fill()

def books(ctx, x, y, a=1.0):
    for k, col in enumerate((CORAL, LILAC, MINT)):
        rounded_rect(ctx, x - 80 + 6 * k, y - 34 * (k + 1), 160 - 12 * k, 30, 6)
        ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def study_desk(ctx, gt, mood, look=0.0, talk=0.0, hearts=1.0, ph_glow=True):
    """Bima di meja belajar dengan laptop; hati-hati melayang dari kepalanya."""
    draw_bust(ctx, BIMA, 640, 1010, 92, gt, mood, look=look, talk=talk, phase=0.5)
    desk(ctx, 540, 1010, 860)
    laptop(ctx, 330, 1000, 1.0, 0.5 + 0.5 * math.sin(gt * 2))
    books(ctx, 880, 998)
    if ph_glow:
        phone(ctx, 900, 905, 80, 1.0, 0.5 + 0.5 * math.sin(gt * 6))
        if math.sin(gt * 6) > 0.3:
            heart(ctx, 900, 840, 16, PINK, 1.0)
    for k in range(6):
        ph = (gt * 0.35 + k / 6) % 1
        x = 640 + 200 * math.sin(k * 1.7 + gt * 0.6) * (0.4 + ph)
        y = 640 - 280 * ph
        heart(ctx, x, y, (18 + 10 * (k % 3)), (PINK, CORAL, PEACH)[k % 3], hearts * (1 - ph) * 0.95)

def hook_scene(ctx, gt):
    study_desk(ctx, gt, "love", look=0.3)
    # pikiran melayang: gelembung pikiran berisi hati
    bubble(ctx, 860, 450, 230, 150, tail=(-1, 1), a=1.0, col=WHITE, thought=True)
    heart(ctx, 860, 450 + 4 * math.sin(gt * 4), 40, PINK, 1.0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    # Bima lega, teman-teman lain juga sama (bust kecil dengan hati)
    shadow(ctx, 540, 1195, 100, 0.3)
    draw_person(ctx, BIMA, 540, 1190, 74, gt, "happy", ("down", "chest"), look=0.0)
    for k, (x, p, ph) in enumerate(((200, TEMAN, 0.3), (880, Person(SKIN[0], HAIR[3], "curly", PEACH), 1.4))):
        c = min(1, ease_back(prog(t, 0.1 + 0.15 * k, 0.45 + 0.15 * k)))
        draw_bust(ctx, p, x, 1100, 62 * c + 0.1, gt, "blush", look=(0.4 if k == 0 else -0.4), phase=ph, a=min(1, c))
        heart(ctx, x, 830 + 8 * math.sin(gt * 3 + k), 26 * c + 0.1, PINK, min(1, c))
    q = min(1, ease_back(prog(t, 0.05, 0.4)))
    label_pill(ctx, 540, 450, "Wajar kok!", MINT, min(1, q), size=44)

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.3)))
    label_pill(ctx, 540, 430, "UNIVERSITAS LEIDEN, 2013", LILAC, min(1, p), size=38)
    shadow(ctx, 870, 1195, 85, 0.3)
    draw_person(ctx, BIMA, 870, 1190, 56, gt, "neutral" if t < B2 else "happy", ("down", "point"), look=-0.5)
    # papan berisi 43 ikon orang
    q = min(1, ease_back(prog(t, 0.08, 0.4)))
    rounded_rect(ctx, 90, 540, 620, 560, 30); ctx.set_source_rgba(*hexc("#FFF8EC", min(1, q) * 0.95)); ctx.fill()
    if True:
        for k in range(43):
            c = min(1, ease_back(prog(t, 0.12 + 0.006 * k, 0.12 + 0.006 * k + 0.2)))
            col = (CORAL, MINT, SKY, PEACH, LILAC, PINK)[k % 6]
            people_icon(ctx, 145 + 72 * (k % 8), 620 + 92 * (k // 8) + 3 * math.sin(gt * 3 + k), 24 * c + 0.1, col, min(1, c))
        c = min(1, ease_back(prog(t, B2, B2 + 0.25))) if t >= B2 else 0.0
        label_pill(ctx, 870, 620, "< 6 bulan", PINK, min(1, c), size=40)
        heart(ctx, 870, 520 + 6 * math.sin(gt * 4), 34 * c + 0.1, PINK, min(1, c))

def gauge(ctx, x, y, w, frac, col, label, a=1.0):
    set_font(ctx, 34); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.move_to(x, y - 18); ctx.show_text(label)
    rounded_rect(ctx, x, y, w, 46, 23); ctx.set_source_rgba(*hexc(WHITE, a * 0.25)); ctx.fill()
    rounded_rect(ctx, x, y, max(46, w * frac), 46, 23); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def s4(ctx, t, gt):
    # dua meter: rasa cinta naik, fokus turun; gangguan melayang di sekitar tugas
    k = ease_in_out(prog(t, 0.1, 0.7))
    gauge(ctx, 110, 500, 520, 0.25 + 0.7 * k, PINK, "Rasa cinta")
    gauge(ctx, 110, 640, 520, 0.85 - 0.55 * k, MINT, "Abaikan gangguan")
    heart(ctx, 110 + 520 * (0.25 + 0.7 * k), 523, 22 + 4 * math.sin(gt * 6), WHITE, 0.9)
    # kertas tugas
    rounded_rect(ctx, 130, 780, 380, 330, 22); ctx.set_source_rgba(*hexc("#FFF8EC", 1)); ctx.fill()
    set_font(ctx, 38); ctx.set_source_rgba(*hexc(PLUM1, 1)); ctx.move_to(170, 845); ctx.show_text("TUGAS")
    for r in range(4):
        ctx.rectangle(170, 885 + 52 * r, 300 - 60 * (r % 2), 14); ctx.set_source_rgba(*hexc(LILAC, 1)); ctx.fill()
    # gangguan kecil berputar di sekitar kertas
    for j in range(5):
        a = gt * 1.4 + j * 2 * math.pi / 5
        gx, gy = 320 + 230 * math.cos(a), 945 + 170 * math.sin(a)
        c = prog(t, 0.2 + 0.08 * j, 0.45 + 0.08 * j)
        if j % 2 == 0:
            heart(ctx, gx, gy, 26 * c + 0.1, PINK, c)
        else:
            star4(ctx, gx, gy, 24 * c, c, YELLOW, gt)
    shadow(ctx, 850, 1195, 85, 0.3)
    draw_person(ctx, BIMA, 850, 1190, 56, gt, "worried" if t >= B2 else "blush", ("think", "down"), look=-0.4)
    if t >= B2:
        sweat(ctx, 905, 795, 18 * min(1, prog(t, B2, B2 + 0.2)), 0.9)

def brain(ctx, x, y, r, a=1.0, fill_love=0.4):
    # otak sederhana: gumpalan lilac + bagian merah muda "si dia"
    for dx, dy, rr in ((-0.45, -0.1, 0.62), (0.45, -0.1, 0.62), (-0.2, -0.5, 0.55), (0.25, -0.5, 0.55),
                       (-0.55, 0.3, 0.5), (0.55, 0.3, 0.5), (0, 0.25, 0.6)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()
    ctx.save(); ctx.rectangle(x - 1.2 * r, y - 1.2 * r, 2.4 * r * fill_love, 2.4 * r); ctx.clip()
    for dx, dy, rr in ((-0.45, -0.1, 0.62), (-0.2, -0.5, 0.55), (-0.55, 0.3, 0.5), (0, 0.25, 0.6)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.restore()
    ctx.move_to(x, y - 1.0 * r); ctx.curve_to(x - 0.15 * r, y - 0.4 * r, x + 0.15 * r, y + 0.1 * r, x, y + 0.75 * r)
    ctx.set_source_rgba(*hexc(PLUM2, a)); ctx.set_line_width(6); ctx.stroke()

def s5(ctx, t, gt):
    c = min(1, ease_back(prog(t, 0.0, 0.3)))
    fl = 0.25 + 0.3 * ease_in_out(prog(t, 0.15, 0.7))
    brain(ctx, 540, 650, 190 * c + 1, min(1, c), fl)
    heart(ctx, 540 - 120, 640 + 6 * math.sin(gt * 4), 40 * c + 0.1, WHITE, min(1, c) * 0.9)
    label_pill(ctx, 380, 920, "si dia", PINK, min(1, c), size=36)
    label_pill(ctx, 720, 920, "tugas", MINT, min(1, c), size=36)
    shadow(ctx, 540, 1195, 85, 0.3)
    draw_person(ctx, BIMA, 540, 1195, 34, gt, "blush", ("think", "down"), look=0.0)

def drawer(ctx, x, y, a=1.0):
    rounded_rect(ctx, x - 120, y, 240, 120, 16); ctx.set_source_rgba(*hexc("#B07A5A", a)); ctx.fill()
    rounded_rect(ctx, x - 40, y + 50, 80, 18, 9); ctx.set_source_rgba(*hexc("#8C5A40", a)); ctx.fill()

def clock(ctx, x, y, r, gt, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.set_line_width(10); ctx.stroke()
    for ang, ln in ((gt * 1.5, 0.7), (gt * 0.2, 0.45)):
        ctx.move_to(x, y); ctx.line_to(x + ln * r * math.sin(ang), y - ln * r * math.cos(ang))
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(8); ctx.stroke()

def s6(ctx, t, gt):
    focus = t > 0.3
    draw_bust(ctx, BIMA, 640, 1010, 92, gt, "calm" if not (t >= B2) else "happy", look=-0.1, phase=0.5)
    desk(ctx, 540, 1010, 860)
    laptop(ctx, 330, 1000, 1.0, 0.8)
    books(ctx, 880, 998)
    drawer(ctx, 200, 1040)
    # HP masuk laci
    c = prog(t, 0.05, 0.3)
    if c < 1:
        phone(ctx, 900 - 640 * ease_in_out(c), 905 + 160 * ease_in_out(c), 80, 1 - c, 0.5)
    if focus:
        q = min(1, ease_back(prog(t, 0.3, 0.5)))
        label_pill(ctx, 540, 470, "Mode fokus", MINT, min(1, q), size=40)
        for j in range(3):
            star4(ctx, 330 + 190 * j, 590 + 10 * math.sin(gt * 4 + j), 18 * q, min(1, q), YELLOW, gt)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.3)))
        clock(ctx, 850, 600, 75 * q + 1, gt, min(1, q))
        heart(ctx, 850, 720, 22 * q + 0.1, PINK, min(1, q))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
