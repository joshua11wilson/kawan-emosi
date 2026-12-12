"""Episode 024 — Benjamin Franklin effect: minta tolong kecil bisa bikin orang makin suka.
Sumber (dicek 12 Des 2026):
(1) Jecker & Landy (1969), "Liking a person as a function of doing him a favour", Human Relations 22(4):371-378,
    doi 10.1177/001872676902200407 — ringkasan di Wikipedia "Ben Franklin effect": mahasiswa ikut kompetisi
    tanya-jawab berhadiah uang; sepertiga pemenang diminta langsung oleh peneliti mengembalikan uang (uang pribadinya
    menipis), sepertiga diminta sekretaris (uang departemen), sepertiga tidak diminta. Kelompok yang diminta
    langsung paling menyukai peneliti, kelompok sekretaris paling tidak.
(2) TIME, "The Benjamin Franklin Effect" (essay): 74 relawan; kutipan "when an individual performs a favor for
    another person, his liking for that person will increase"; kelompok sekretaris tidak menunjukkan efeknya;
    permintaan sosial (saran) lebih kuat daripada transaksional; Niiya (2015) mereplikasi, menekankan
    "affiliative motive" dari permintaan.
(3) The Decision Lab, "Benjamin Franklin effect": penjelasan disonansi kognitif / self-perception (Bem 1967) —
    otak menyimpulkan "aku pasti suka orang itu".
Narasi hanya memakai: 1969, Jecker & Landy, kuis berhadiah uang, sebagian pemenang dimintai tolong langsung oleh
peneliti untuk mengembalikan uang -> paling suka pada peneliti; nama efek; penjelasan disonansi (dengan "cenderung").
Tips (umum): minta tolong kecil yang tulus, mis. minta saran (TIME: permintaan sosial seperti saran lebih kuat).
Tidak menggambar tokoh nyata (Franklin hanya disebut sebagai nama efek).
"""
from ke_lib import *

TITLE = "Takut Minta Tolong karena Nggak Enak?"
YT_TITLE = "Benjamin Franklin Effect: Minta Tolong Bikin Disukai #shorts"
SLUG = "024-benjamin-franklin-effect"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Takut minta tolong, karena nggak mau ngerepotin?",
 "Tenang, minta tolong kecil justru bisa bikin orang makin suka sama kamu.",
 "Tahun sembilan belas enam puluh sembilan, Jecker dan Landy bikin kuis berhadiah uang untuk mahasiswa.",
 "Sebagian pemenang dimintai tolong langsung oleh peneliti, untuk mengembalikan uangnya. Mereka justru paling suka pada peneliti itu.",
 "Namanya Benjamin Franklin effect. Setelah menolong, kita cenderung merasa, aku pasti suka orang ini.",
 "Jadi, jangan ragu minta tolong kecil dengan tulus, misalnya minta saran.",
 "Kirim ke teman yang suka sungkan, dan follow kawan emosi. Jadi, masih takut minta tolong?",
]
RATE = "+15%"
MIN_DUR = [3.2, 3.8, 5.0, 6.4, 5.2, 4.2, 4.8]
SEND_CTA = "Kirim ke teman yang suka sungkan!"

TEXTS = [
 [(0, ["Takut *minta* *tolong*", "karena *nggak* *enak*?"])],
 [(0, ["Minta tolong *kecil*"]), (0.35, ["bisa bikin orang", "makin *suka* sama kamu"])],
 [(0, ["*Jecker* & *Landy*, *1969*"]), (0.45, ["kuis berhadiah *uang*", "untuk mahasiswa"])],
 [(0, ["Pemenang *dimintai* *tolong*", "kembalikan uangnya"]), (0.55, ["Hasilnya: paling *suka*", "pada si peneliti!"])],
 [(0, ["*Benjamin* *Franklin*", "*effect*"]), (0.35, ["Habis menolong:", "\"aku pasti *suka* dia\""])],
 [(0, ["Minta tolong *kecil*", "dengan *tulus*"]), (0.5, ["misalnya", "minta *saran*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Jadi, masih takut", "minta tolong?"])],
]
B2 = 0.0

CAPTION = """Suka nahan diri buat minta tolong karena takut ngerepotin dan nggak enak? 🙈

Ternyata minta tolong kecil nggak selalu bikin kamu jadi beban. Tahun 1969, psikolog Jecker dan Landy (jurnal Human Relations) mengadakan kuis berhadiah uang untuk mahasiswa. Setelahnya, sebagian pemenang dimintai tolong langsung oleh si peneliti untuk mengembalikan uangnya. Hasilnya, merekalah yang paling menyukai si peneliti, dibanding pemenang yang tidak dimintai apa-apa atau yang dimintai lewat sekretaris.

Fenomena ini dikenal sebagai Benjamin Franklin effect. Salah satu penjelasannya: setelah menolong, otak kita cenderung menyimpulkan "aku pasti suka orang ini", supaya tindakan dan perasaan kita selaras. Studi lanjutan (Niiya, 2015) menambahkan, permintaan tolong juga bisa terasa seperti ajakan untuk lebih dekat. Efeknya tentu tidak berlaku di semua situasi, dan permintaan yang berlebihan atau memaksa justru bisa bikin orang kesal.

💡 Tips:
1. Mulai dari permintaan kecil dan wajar, misalnya minta saran atau pinjam barang sebentar.
2. Minta dengan tulus dan beri ruang untuk menolak.
3. Ucapkan terima kasih, dan gantian bantu dia kalau ada kesempatan.

Kamu tipe yang gampang minta tolong atau sungkanan? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #benjaminfranklineffect #percayadiri #faktapsikologi #sosialisasi #pertemanan"""

# ---------- karakter ----------
NARA = Person(SKIN[1], HAIR[1], "long", CORAL, pants="#3A3F6B")                     # tokoh utama
DIMAS = Person(SKIN[2], HAIR[0], "short", MINT, pants="#2F3A5A")                     # teman
PENELITI = Person(SKIN[0], HAIR[3], "short", WHITE, pants="#4A4F7A")
PESERTA = [Person(SKIN[3], HAIR[0], "curly", SKY), Person(SKIN[2], HAIR[2], "hijab", LILAC, hijab=PEACH)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def box_stack(ctx, x, y, s, n=3, a=1.0, wob=0.0):
    """tumpukan kardus; (x,y) = tengah bawah."""
    cols = [PEACH, "#E8A46A", PEACH, "#E8A46A"]
    for k in range(n):
        ctx.save(); ctx.translate(x + wob * (k + 1) * 6, y - k * s * 0.9); ctx.rotate(wob * 0.03 * (k + 1))
        rounded_rect(ctx, -s * 0.6, -s * 0.9, s * 1.2, s * 0.9, 8)
        ctx.set_source_rgba(*hexc(cols[k % 4], a)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(-s * 0.1, -s * 0.9, s * 0.2, s * 0.9); ctx.set_source_rgba(*hexc(YELLOW, a * 0.8)); ctx.fill()
        ctx.restore()

def banknote(ctx, x, y, s, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rounded_rect(ctx, -1.0, -0.5, 2.0, 1.0, 0.12); ctx.set_source_rgba(*hexc("#81C784", a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.arc(0, 0, 0.28, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E8F5E9", a)); ctx.fill()
    ctx.set_source_rgba(*hexc("#4E9A55", a)); ctx.arc(0, 0, 0.14, 0, 2 * math.pi); ctx.fill()
    for sx in (-1, 1):
        ctx.arc(sx * 0.72, 0, 0.1, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

def trophy(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-0.6, -1.0); ctx.line_to(0.6, -1.0); ctx.curve_to(0.6, 0.0, 0.2, 0.2, 0.0, 0.2)
    ctx.curve_to(-0.2, 0.2, -0.6, 0.0, -0.6, -1.0); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.rectangle(-0.1, 0.2, 0.2, 0.4); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    rounded_rect(ctx, -0.4, 0.6, 0.8, 0.25, 0.06); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.stroke()
    for sx in (-1, 1):
        ctx.arc(sx * 0.68, -0.65, 0.22, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.08); ctx.stroke()
    ctx.restore()

def hook_scene(ctx, gt):
    """Nara kerepotan membawa tumpukan kardus, ragu minta tolong ke Dimas."""
    shadow(ctx, 820, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 820, 1180, 58, gt, "neutral", ("down", "phone"), look=0.3)
    phone(ctx, 770, 880, 0.9)
    shadow(ctx, 390, 1185, 120, 0.3)
    draw_person(ctx, NARA, 390, 1180, 66, gt, "worried", ("up", "up"), look=0.5)
    box_stack(ctx, 390, 705, 95, n=3, wob=math.sin(gt * 3))
    text_bubble(ctx, 700, 470, "Nggak enak ah...", size=44, thought=True, tail=-1)
    sweat(ctx, 300, 760 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 360, 1185, 110, 0.3)
    draw_person(ctx, NARA, 360, 1180, 64, gt, "happy" if t > B2 else "blush", ("wave", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t < B2 else 0.0)
    shadow(ctx, 760, 1185, 110, 0.3)
    q = min(1, ease_back(prog(t, 0.1, 0.5)))
    draw_person(ctx, DIMAS, 760, 1180, 60, gt, "happy", ("up", "up"), look=-0.4)
    box_stack(ctx, 760, 745, 90, n=2, a=min(1, q))
    text_bubble(ctx, 340, 470, "Tolong bantu ya?", size=42, a=min(1, ease_back(prog(t, 0.0, 0.3))), tail=-1)
    if t >= B2:
        for k, (x, y) in enumerate([(600, 560), (920, 520), (980, 720)]):
            c = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35)))
            heart(ctx, x, y + 10 * math.sin(gt * 3 + k), 40 * c + 0.1, (PINK, CORAL, PINK)[k], min(1, c))

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "JECKER & LANDY, 1969", LILAC, p)
    for k, pp in enumerate(PESERTA):
        x = (180, 900)[k]
        draw_bust(ctx, pp, x, 1200, 46, gt, "happy", phase=k * 1.5)
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, NARA, 540, 1180, 62, gt, "happy", ("up", "down"), look=0.0)
    q = min(1, ease_back(prog(t, 0.15, 0.5)))
    trophy(ctx, 540, 640 + 8 * math.sin(gt * 3), 70 * q + 0.1, min(1, q))
    if t >= B2:
        for k in range(4):
            c = min(1, ease_back(prog(t, B2 + 0.08 * k, B2 + 0.08 * k + 0.35)))
            x = (230, 360, 720, 850)[k]; y = (620, 780, 780, 620)[k]
            banknote(ctx, x, y + 12 * math.sin(gt * 3 + k), 52 * c + 0.1, min(1, c), rot=0.3 * math.sin(gt + k))

def s4(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, NARA, 330, 1180, 62, gt, "happy" if t >= B2 else "calm", ("point", "down"), look=0.5)
    shadow(ctx, 780, 1185, 105, 0.3)
    draw_person(ctx, PENELITI, 780, 1180, 62, gt, "happy" if t >= B2 else "worried", ("down", "point"), look=-0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t < B2 else 0.0)
    label_pill(ctx, 780, 1240, "PENELITI", PEACH, 1.0, size=34)
    k = prog(t, 0.3, 1.4)
    banknote(ctx, 440 + 220 * ease_in_out(k), 820 - 60 * math.sin(math.pi * k), 50, 1.0, rot=0.2)
    if t < B2:
        text_bubble(ctx, 720, 450, "Boleh minta tolong?", size=40, tail=1)
    else:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 540, 450, "PALING SUKA!", YELLOW, min(1, q), size=44)
        for j in range(3):
            c = min(1, ease_back(prog(t, B2 + 0.1 * j, B2 + 0.1 * j + 0.35)))
            heart(ctx, 420 + 70 * j, 600 - 14 * math.sin(gt * 3 + j), 30 * c + 0.1, PINK, min(1, c))

def s5(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.3)))
    label_pill(ctx, 540, 430, "BENJAMIN FRANKLIN EFFECT", PEACH, p, size=38)
    shadow(ctx, 360, 1185, 105, 0.3)
    draw_person(ctx, NARA, 360, 1180, 60, gt, "happy", ("chest", "down"), look=0.5)
    shadow(ctx, 760, 1185, 110, 0.3)
    draw_person(ctx, DIMAS, 760, 1180, 62, gt, "love" if t >= B2 else "happy", ("think" if t >= B2 else "hip", "down"),
                look=-0.4)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        text_bubble(ctx, 700, 580, "Aku suka dia, deh", size=40, a=min(1, q), thought=True, tail=1)
        heart(ctx, 560, 700 - 12 * math.sin(gt * 3), 30 * q + 0.1, PINK, min(1, q))

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, NARA, 330, 1180, 62, gt, "happy", ("wave", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, DIMAS, 790, 1180, 60, gt, "happy", ("think" if t >= B2 else "down", "down"), look=-0.5)
    if t < B2:
        q = min(1, ease_back(prog(t, 0.05, 0.4)))
        heart(ctx, 330, 560 + 8 * math.sin(gt * 3), 40 * q + 0.1, CORAL, min(1, q))
        label_pill(ctx, 330, 460, "Tulus", MINT, min(1, q), size=38)
    else:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        text_bubble(ctx, 460, 480, "Minta saranmu, boleh?", size=40, a=min(1, q2), tail=-1)
        for k in range(3):
            star4(ctx, 680 + 70 * k, 650 + 12 * math.sin(gt * 4 + k), 18 * q2, min(1, q2), YELLOW, gt)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
