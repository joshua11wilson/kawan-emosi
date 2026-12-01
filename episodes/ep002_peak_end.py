"""Episode 002 — Peak-end rule: kita menilai pengalaman dari momen puncak dan akhirnya.
Sumber: Kahneman, Fredrickson, Schreiber & Redelmeier (1993), "When More Pain Is Preferred to Less:
Adding a Better End", Psychological Science 4(6):401-405 (32 peserta; 60 dtk air 14°C vs 60 dtk + 30 dtk
naik ke ±15°C; 22 dari 32 = 69% memilih mengulang yang lebih lama); Colby College CogBlog
"All's Well That Ends Well" (ringkasan eksperimen & definisi peak-end rule); Wikipedia "Peak-end rule".
"""
from ke_lib import *

TITLE = "Kenapa Liburan Capek Tetap Terasa Indah?"
YT_TITLE = "Peak-End Rule: Kenapa Liburan Capek Tetap Indah? #shorts"
SLUG = "002-peak-end-rule"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Pernah liburan capek banget, tapi yang diingat cuma serunya?",
 "Tenang, itu cara otak menyimpan kenangan.",
 "Dalam sebuah riset, orang mencelup tangan ke air dingin. Sekali singkat, sekali lebih lama, tapi ujungnya sedikit lebih hangat.",
 "Lalu disuruh pilih, mana yang mau diulang. Sekitar tujuh dari sepuluh, pilih yang lebih lama!",
 "Ini namanya peak end rule. Kita mengingat momen puncak, dan akhirnya.",
 "Jadi, tutup harimu dengan hal kecil yang menyenangkan.",
 "Kirim ke teman yang hobi liburan, dan follow kawan emosi. Nah, jujur deh,",
]
RATE = "+15%"
MIN_DUR = [3.8, 3.2, 5.0, 4.6, 4.4, 4.0, 4.4]
SEND_CTA = "Kirim ke teman yang hobi liburan!"

TEXTS = [
 [(0, ["Liburan *capek* banget,", "tapi *kenangannya* indah?"]), (0.62, ["kok bisa *gitu?*"])],
 [(0, ["*Tenang...*"]), (0.3, ["itu cara *otak*", "*menyimpan* *kenangan*"])],
 [(0, ["Eksperimen", "*air* *dingin*"]), (0.45, ["yang lama, ujungnya", "*sedikit* *lebih* *hangat*"])],
 [(0, ["Disuruh pilih,", "mana yang *diulang?*"]), (0.45, ["*±7* *dari* *10* pilih", "yang *lebih* *lama!*"])],
 [(0, ["*Peak-End* *Rule*"]), (0.35, ["yang diingat: *puncak*", "dan *akhirnya*"])],
 [(0, ["*Tutup* *harimu*"]), (0.4, ["dengan hal kecil", "yang *menyenangkan*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *jujur* *deh...*"])],
]
B2 = 0.0
STORY_TIME = 1.0

CAPTION = """Pernah liburan capek banget, tapi yang diingat cuma serunya? 🏖️
Ternyata itu cara otak menyimpan kenangan.

Dalam penelitian Kahneman dkk. (1993, jurnal Psychological Science), peserta mencelupkan tangan ke air dingin 14°C selama 60 detik, lalu di percobaan lain 60 detik ditambah 30 detik saat airnya naik sedikit menjadi sekitar 15°C. Saat disuruh memilih mana yang mau diulang, sekitar 7 dari 10 peserta (22 dari 32) justru memilih yang lebih lama! Fenomena ini disebut peak-end rule: kita menilai sebuah pengalaman terutama dari momen paling intens (puncak) dan bagian akhirnya, bukan dari lamanya.

💡 Tips: tutup harimu dengan hal kecil yang menyenangkan, dan usahakan obrolan atau pertemuan berakhir dengan baik. Akhir yang manis sering jadi bagian yang paling diingat.

Momen liburan apa yang paling kamu ingat sampai sekarang? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #peakendrule #faktapsikologi #liburan #kenangan #selflove #kawanemosi #edukasi"""

# ---------- karakter & properti ----------
def camera_icon(ctx, x, y, gt, a):
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -0.5, -0.32, 1.0, 0.68, 0.12); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    ctx.arc(0, 0.03, 0.22, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.arc(0.32, -0.18, 0.06, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.restore()

DIMAS = Person(SKIN[2], HAIR[0], "spiky", SKY, pants="#3B3355", shirt_icon=camera_icon)
FRIENDS = [Person(SKIN[1], HAIR[1], "hijab", PEACH, hijab=MINT), Person(SKIN[0], HAIR[2], "curly", LILAC),
           Person(SKIN[3], HAIR[3], "bun", CORAL), Person(SKIN[2], HAIR[0], "short", "#81C784")]

def beach(ctx, gt, a=1.0, sunset=0.0):
    # matahari, laut, pasir
    sy = 560 + 60 * sunset
    for k in range(3):
        ctx.arc(820, sy, 90 + 30 * k + 6 * math.sin(gt * 2 + k), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW, a * (0.18 - 0.05 * k))); ctx.fill()
    ctx.arc(820, sy, 80, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFC86B" if sunset < 0.5 else PEACH, a)); ctx.fill()
    ctx.rectangle(0, 760, W, 260); ctx.set_source_rgba(*hexc("#5B7BD6", a * 0.85)); ctx.fill()
    ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    for r in range(3):
        y = 800 + r * 70
        ctx.move_to(0, y)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, y + 10 * math.sin(x / 60 + gt * 2 + r))
        ctx.stroke()
    ctx.move_to(0, 1000); ctx.curve_to(300, 960, 700, 980, W, 950); ctx.line_to(W, 1250); ctx.line_to(0, 1250)
    ctx.close_path(); ctx.set_source_rgba(*hexc("#E9C58F", a)); ctx.fill()

def suitcase(ctx, x, y, s, a=1.0):
    rounded_rect(ctx, x - s * 0.5, y - s, s, s, s * 0.12); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.set_line_width(s * 0.08); ctx.set_source_rgba(*hexc(PLUM1, a))
    rounded_rect(ctx, x - s * 0.18, y - s * 1.22, s * 0.36, s * 0.26, s * 0.08); ctx.stroke()
    for dx in (-0.22, 0.22):
        ctx.move_to(x + dx * s, y - s * 0.9); ctx.line_to(x + dx * s, y - s * 0.1); ctx.stroke()
    star4(ctx, x, y - s * 0.5, s * 0.16, a, YELLOW)

def holiday(ctx, gt, mood, arms, stars=0.0, tired=0.0):
    beach(ctx, gt)
    suitcase(ctx, 300, 1120, 130)
    shadow(ctx, 560, 1130, 120, 0.3)
    draw_person(ctx, DIMAS, 560, 1125, 74, gt, mood, arms, look=0.1)
    if tired > 0:
        sweat(ctx, 640, 640, 20 * tired, 0.9 * tired)
        sweat(ctx, 480, 680, 15 * tired, 0.8 * tired)
    if stars > 0:
        for k, (dx, dy) in enumerate(((-200, -600), (200, -560), (260, -380))):
            star4(ctx, 560 + dx, 1125 + dy, 30 * stars, 0.95, YELLOW, gt + k)
        heart(ctx, 340, 640 + 10 * math.sin(gt * 3), 26 * stars, PINK, 0.9)

def polaroid(ctx, x, y, w, rot, kind, gt, a):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rounded_rect(ctx, -w / 2, -w / 2, w, w * 1.15, 10); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.rectangle(-w * 0.42, -w * 0.42, w * 0.84, w * 0.78); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    if kind == "sun":
        ctx.arc(w * 0.15, -w * 0.15, w * 0.14, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
        ctx.rectangle(-w * 0.42, w * 0.12, w * 0.84, w * 0.24); ctx.set_source_rgba(*hexc("#5B7BD6", a)); ctx.fill()
    elif kind == "heart":
        heart(ctx, 0, -w * 0.05, w * 0.2, PINK, a)
    elif kind == "star":
        star4(ctx, 0, -w * 0.05, w * 0.24, a, YELLOW, gt)
    ctx.restore()

def basin(ctx, x, y, w, col, a, gt, warm=0.0):
    ctx.move_to(x - w / 2, y - 120); ctx.line_to(x + w / 2, y - 120); ctx.line_to(x + w * 0.4, y); ctx.line_to(x - w * 0.4, y)
    ctx.close_path(); ctx.set_source_rgba(*hexc("#8B5E83", a)); ctx.fill()
    ctx.move_to(x - w * 0.47, y - 95); ctx.line_to(x + w * 0.47, y - 95); ctx.line_to(x + w * 0.4, y - 8); ctx.line_to(x - w * 0.4, y - 8)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col, a * 0.9)); ctx.fill()
    for k in range(3):
        snow = x - 60 + k * 60
        star4(ctx, snow, y - 55 + 6 * math.sin(gt * 3 + k), 12, a * 0.8 * (1 - warm), WHITE)

def timer(ctx, x, y, r, frac, label, col, a):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12 * a); ctx.fill()
    ctx.move_to(x, y); ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, 0.85 * a)); ctx.fill()
    set_font(ctx, 40); e = ctx.text_extents(label)
    ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(x - e.x_advance / 2, y + r + 55); ctx.show_text(label)

def therm(ctx, x, y, h, level, col, label, a):
    rounded_rect(ctx, x - 16, y - h, 32, h, 16); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.fill()
    ctx.arc(x, y + 8, 28, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    rounded_rect(ctx, x - 8, y - h * level, 16, h * level + 10, 8); ctx.fill()
    set_font(ctx, 38); e = ctx.text_extents(label)
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y - h - 20); ctx.show_text(label)

def bust_hand(ctx, x, y, gt, mood, phase):
    draw_bust(ctx, DIMAS, x, y, 46, gt, mood, look=0.0, phase=phase)

# ---------- adegan ----------
def s1(ctx, t, gt):
    # HOOK: Dimas capek di pantai (penuh di t=0), lalu tersenyum & bintang kenangan muncul
    if t < B2:
        holiday(ctx, gt, "worried", ("hip", "hip"), tired=1.0)
    else:
        holiday(ctx, gt, "happy", ("wave", "down"), stars=ease_back(prog(t, B2, B2 + 0.4)))

def s2(ctx, t, gt):
    shadow(ctx, 540, 1200, 110, 0.3)
    draw_person(ctx, DIMAS, 540, 1195, 60, gt, "neutral" if t < B2 else "happy", ("think", "down"), look=0.3)
    p = ease_back(prog(t, 0.1, 0.5))
    ctx.save(); ctx.translate(540, 500); ctx.scale(p, p)
    bubble(ctx, 0, 0, 640, 260, tail=(0.25, 1), thought=True)
    ctx.restore()
    kinds = ["sun", "heart", "star"]
    for k in range(3):
        pk = ease_back(prog(t, B2 + 0.15 * k, B2 + 0.15 * k + 0.4))
        if pk <= 0: continue
        ctx.save(); ctx.translate(360 + k * 180, 490); ctx.scale(pk, pk)
        polaroid(ctx, 0, 0, 140, (-0.15, 0.05, 0.18)[k], kinds[k], gt, 1.0)
        ctx.restore()
    if t < B2:
        set_font(ctx, 52); e = ctx.text_extents("capek?")
        ctx.set_source_rgba(*hexc(PLUM1, p)); ctx.move_to(540 - e.x_advance / 2, 515); ctx.show_text("capek?")

def s3(ctx, t, gt):
    pa = ease_back(prog(t, 0.0, 0.4))
    pb = ease_back(prog(t, 0.3, 0.7))
    # kiri: singkat 60 dtk, kanan: lama 90 dtk dengan ujung hangat
    warm = prog(t, B2, B2 + 1.2)
    ctx.save(); ctx.translate(290, 1060); ctx.scale(pa, pa); ctx.translate(-290, -1060)
    basin(ctx, 290, 1060, 330, SKY, 1.0, gt)
    therm(ctx, 290, 700, 200, 0.3, SKY, "14°C", 1.0)
    timer(ctx, 290, 860, 55, min(1, t / 2.0), "60 dtk", SKY, 1.0)
    ctx.restore()
    ctx.save(); ctx.translate(790, 1060); ctx.scale(pb, pb); ctx.translate(-790, -1060)
    col = SKY if warm < 0.5 else PEACH
    basin(ctx, 790, 1060, 330, SKY if warm < 0.01 else "#9FC0F0", 1.0, gt, warm=warm * 0.7)
    therm(ctx, 790, 700, 200, 0.3 + 0.12 * warm, col, "15°C" if warm > 0.5 else "14°C", 1.0)
    timer(ctx, 790, 860, 55, min(1, t / 3.0), "90 dtk", col, 1.0)
    ctx.restore()
    # tangan tokoh di atas tiap baskom
    bust_hand(ctx, 290, 1215, gt, "worried", 0.0)
    if t > B2:
        draw_bust(ctx, DIMAS, 790, 1215, 46, gt, "calm", phase=1.0)
        sweat(ctx, 330, 1100, 14, 0.9)
    else:
        draw_bust(ctx, DIMAS, 790, 1215, 46, gt, "worried", phase=1.0)

def s4(ctx, t, gt):
    rounded_rect(ctx, 90, 420, 900, 760, 40); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    set_font(ctx, 48)
    for x, lab, c in ((300, "SINGKAT", SKY), (780, "LEBIH LAMA", PEACH)):
        e = ctx.text_extents(lab); ctx.set_source_rgba(*hexc(c)); ctx.move_to(x - e.x_advance / 2, 510); ctx.show_text(lab)
    # 10 orang: 7 ke kanan (lebih lama), 3 ke kiri
    for i in range(10):
        go = ease_in_out(prog(t, B2 + 0.06 * i, B2 + 0.06 * i + 0.6))
        col_i, row_i = i % 5, i // 5
        x0, y0 = 170 + col_i * 185, 1000 + row_i * 0  # baris mulai di tengah bawah
        if i < 7:
            tx, ty = 630 + (i % 3) * 110, 640 + (i // 3) * 170
            c = PEACH
        else:
            tx, ty = 200 + ((i - 7) % 2) * 110, 640 + ((i - 7) // 2) * 170
            c = SKY
        sx = 140 + (i % 5) * 200; sy = 720 + (i // 5) * 260
        x = sx + (tx - sx) * go; y = sy + (ty - sy) * go
        pi = ease_back(prog(t, 0.05 * i, 0.05 * i + 0.35))
        ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 5 + i)); ctx.scale(pi, pi)
        people_icon(ctx, 0, 0, 40, c if go > 0.5 else "#B9A8D0", 1.0)
        ctx.restore()
    if t > B2 + 0.8:
        p = ease_back(prog(t, B2 + 0.8, B2 + 1.2))
        set_font(ctx, 110); e = ctx.text_extents("7/10")
        ctx.set_source_rgba(*hexc(YELLOW, p)); ctx.move_to(780 - e.x_advance / 2, 1130); ctx.show_text("7/10")

def s5(ctx, t, gt):
    # grafik perasaan sepanjang liburan, puncak & akhir disorot
    rounded_rect(ctx, 80, 420, 920, 600, 36); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    pts = [(130, 850), (230, 800), (320, 880), (420, 720), (520, 520), (610, 780), (700, 860), (800, 760), (930, 600)]
    d = ease_in_out(prog(t, 0.0, 1.4))
    n = max(2, int(1 + d * (len(pts) - 1)) + 1)
    ctx.set_line_width(12); ctx.set_line_cap(1); ctx.set_line_join(1)
    ctx.move_to(*pts[0])
    for p_ in pts[1:n]: ctx.line_to(*p_)
    ctx.set_source_rgba(*hexc(LILAC)); ctx.stroke()
    pk = ease_back(prog(t, B2, B2 + 0.4)); pe = ease_back(prog(t, B2 + 0.5, B2 + 0.9))
    set_font(ctx, 44)
    if pk > 0:
        star4(ctx, 520, 520, 44 * pk, 1.0, YELLOW, gt)
        ctx.set_source_rgba(*hexc(YELLOW, min(1, pk))); ctx.move_to(440, 470); ctx.show_text("PUNCAK")
    if pe > 0:
        heart(ctx, 930, 600, 36 * pe, PINK, 1.0)
        ctx.set_source_rgba(*hexc(PINK, min(1, pe))); ctx.move_to(800, 530); ctx.show_text("AKHIR")
    shadow(ctx, 230, 1215, 70, 0.3)
    draw_person(ctx, DIMAS, 230, 1210, 30, gt, "shock" if t < B2 else "happy", ("point", "down"))

def s6(ctx, t, gt):
    # malam: bulan, Dimas santai memegang mug hangat
    ctx.arc(820, 520, 70, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFF3C4", 0.95)); ctx.fill()
    ctx.arc(850, 500, 62, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM2, 0.0)); ctx.fill()
    for k, (x, y) in enumerate(((200, 480), (330, 600), (680, 420), (930, 700))):
        star4(ctx, x, y, 14 + 6 * math.sin(gt * 3 + k), 0.8, WHITE)
    # sofa
    rounded_rect(ctx, 260, 960, 560, 170, 50); ctx.set_source_rgba(*hexc("#8B5E83")); ctx.fill()
    rounded_rect(ctx, 230, 1040, 620, 110, 40); ctx.set_source_rgba(*hexc("#A06F96")); ctx.fill()
    shadow(ctx, 540, 1160, 140, 0.3)
    draw_person(ctx, DIMAS, 540, 1150, 68, gt, "calm" if t < B2 else "happy", ("chest", "chest"), breathe=0.5 + 0.5 * math.sin(gt * 2))
    # mug
    mx, my = 540, 870
    rounded_rect(ctx, mx - 36, my - 30, 72, 70, 14); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
    for k in range(2):
        ph = (gt * 0.6 + k * 0.5) % 1
        ctx.move_to(mx - 12 + k * 24, my - 40 - ph * 60)
        ctx.curve_to(mx - 30 + k * 24, my - 60 - ph * 60, mx + 6 + k * 24, my - 80 - ph * 60, mx - 12 + k * 24, my - 100 - ph * 60)
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - ph)); ctx.set_line_width(6); ctx.stroke()
    if t > B2:
        pp = ease_back(prog(t, B2, B2 + 0.4))
        heart(ctx, 360, 640 + 10 * math.sin(gt * 3), 26 * pp, PINK, 0.9)
        heart(ctx, 720, 680 + 10 * math.sin(gt * 3 + 1), 20 * pp, PINK, 0.9)

def s7(ctx, t, gt):
    # LOOP: komposisi sama dengan adegan 1
    if t < B2:
        holiday(ctx, gt, "happy", ("wave", "down"), stars=1.0)
    else:
        holiday(ctx, gt, "worried", ("hip", "hip"), tired=1.0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]
