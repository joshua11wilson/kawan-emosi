"""Episode 007 — Rasio ajaib 5:1 Gottman: yang menentukan bukan seberapa sering berantem, tapi keseimbangannya.
Sumber utama: riset longitudinal John Gottman & Robert Levenson (sejak 1970-an; mis. Gottman & Levenson 1992,
"Marital processes predictive of later dissolution", J Pers Soc Psychol 63(2):221-233, 73 pasangan menikah, 1983 & 1987,
teori keseimbangan: pasangan "regulated" vs "nonregulated").
Dicek di: (1) The Gottman Institute, "The Magic Relationship Ratio, According to Science" (Kyle Benson):
"for every negative interaction during conflict, a stable and happy marriage has five (or more) positive interactions";
"If the positive-to-negative ratio during conflict is 1-to-1 or less, that's unhealthy"; contoh interaksi positif:
menunjukkan minat/mendengarkan, afeksi, apresiasi, empati & minta maaf, menerima sudut pandang, bercanda;
interaksi negatif juga terjadi di pernikahan sehat tapi cepat diperbaiki.
(2) Psychology Today, "Marriage Math" (Marano, 2004): "marriages fall into the danger zone for divorce when the ratio
of positive to negative interactions falls below five to one."
Batasan: diteliti pada pasangan menikah; untuk konflik wajar, bukan kekerasan.
"""
from ke_lib import *

TITLE = "Takut Hubungan Rusak Karena Sering Berantem?"
YT_TITLE = "Sering Berantem Sama Pasangan? Rasio Ajaib 5:1 Gottman #shorts"
SLUG = "007-rasio-5-banding-1"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Asmara & cinta"

LINES = [
 "Pernah nggak, takut hubunganmu rusak, cuma karena sering berantem?",
 "Tenang, berantem itu ternyata bukan masalah utamanya.",
 "Psikolog John Gottman, bertahun-tahun mengamati pasangan, saat mereka berdebat.",
 "Pasangan yang langgeng, punya lima atau lebih interaksi positif, untuk setiap satu yang negatif.",
 "Ini disebut rasio lima banding satu. Kalau cuma satu banding satu, hubungan jadi rawan.",
 "Saat berdebat, tetap dengarkan, akui perasaannya, minta maaf, dan selipkan candaan.",
 "Kirim ke pasanganmu, dan follow kawan emosi. Nah, pernah nggak,",
]
RATE = "+15%"
MIN_DUR = [3.6, 3.0, 4.4, 5.2, 5.0, 4.8, 4.2]
SEND_CTA = "Kirim ke pasangan kamu!"

TEXTS = [
 [(0, ["Takut hubungan *rusak*", "karena *sering* *berantem?*"])],
 [(0, ["Tenang..."]), (0.3, ["berantem *bukan*", "*masalah* *utamanya!*"])],
 [(0, ["Riset *John* *Gottman*"]), (0.45, ["mengamati pasangan", "saat *berdebat*"])],
 [(0, ["Pasangan *langgeng*:"]), (0.4, ["*5* *positif* untuk", "setiap *1* *negatif*"])],
 [(0, ["Rasio ajaib *5:1*"]), (0.5, ["Kalau cuma *1:1*,", "hubungan jadi *rawan*"])],
 [(0, ["*Dengarkan*, akui", "*perasaannya*"]), (0.5, ["*minta* *maaf*, selipkan", "*candaan* ringan"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *pernah* *nggak...*"])],
]
B2 = 0.0
STORY_TIME = 1.0
STORY_TEXT = ["Takut hubungan *rusak*", "karena *sering* *berantem?*"]

CAPTION = """Pernah takut hubunganmu bakal rusak, cuma karena kalian sering berantem? 😟

Ternyata berantem bukan masalah utamanya. Psikolog John Gottman dan Robert Levenson bertahun-tahun mengamati pasangan menikah saat mereka membahas konflik (salah satunya studi 1992 di Journal of Personality and Social Psychology). Temuan yang dikenal sebagai "rasio ajaib": saat berkonflik, pasangan yang stabil dan bahagia punya 5 (atau lebih) interaksi positif untuk setiap 1 interaksi negatif. Kalau perbandingannya cuma 1:1 atau kurang, hubungan masuk zona rawan. Interaksi negatif tetap terjadi di hubungan sehat, bedanya cepat diperbaiki.

💡 Tips: saat berdebat, tetap dengarkan, akui perasaannya ("masuk akal kamu ngerasa gitu"), minta maaf kalau salah, dan selipkan candaan ringan (bukan sindiran). Di luar konflik, tambah tabungan positif lewat perhatian kecil dan ucapan terima kasih.

Catatan: ini untuk konflik wajar. Kalau ada kekerasan, ancaman, atau kamu merasa takut pada pasangan, itu bukan soal rasio — cari bantuan orang tepercaya atau layanan profesional.

Kalau lagi beda pendapat, kamu dan pasangan biasanya gimana? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #tipsasmara #hubungansehat #pasangan #cinta #komunikasi"""

# ---------- karakter & properti ----------
BIMA = Person(SKIN[2], HAIR[0], "spiky", SKY, pants="#2F3A5A")
SARI = Person(SKIN[1], HAIR[1], "hijab", PEACH, pants="#3A3F6B", hijab=LILAC)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, h * 0.45); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    tx = x + tail * w * 0.22
    ctx.move_to(tx - 16, y + h / 2 - 4); ctx.line_to(tx + tail * 10, y + h / 2 + 34); ctx.line_to(tx + 16, y + h / 2 - 4)
    ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def cloud(ctx, x, y, s, a=1.0, col="#8E7BA8"):
    ctx.set_source_rgba(*hexc(col, a))
    for dx, dy, r in ((-0.6, 0.1, 0.45), (0, -0.15, 0.6), (0.6, 0.1, 0.45), (0, 0.25, 0.45)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.fill()

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def bolt(ctx, x, y, s, a=1.0, col=YELLOW):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (px, py) in ((0.1, -1), (-0.45, 0.1), (-0.02, 0.1), (-0.15, 1), (0.45, -0.15), (0.05, -0.15)):
        ctx.line_to(px, py)
    ctx.close_path(); ctx.restore(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def cracked_heart(ctx, x, y, r, split=0.0, a=1.0, col=PINK):
    """hati dengan garis retak zig-zag."""
    # versi sederhana: hati utuh + garis retak zig-zag
    heart(ctx, x, y, r, col, a)
    if split > 0:
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(max(3, r * 0.12)); ctx.set_line_join(0)
        ctx.move_to(x, y - 0.45 * r); ctx.line_to(x + 0.15 * r, y - 0.1 * r); ctx.line_to(x - 0.12 * r, y + 0.2 * r)
        ctx.line_to(x + 0.08 * r, y + 0.55 * r); ctx.line_to(x, y + 0.92 * r); ctx.stroke()

def scale_balance(ctx, cx, cy, tilt, gt, left_items, right_items, a=1.0):
    """timbangan: tilt>0 = sisi kiri turun."""
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.set_line_cap(1)
    # tiang & alas
    rounded_rect(ctx, cx - 12, cy, 24, 300, 10); ctx.fill()
    rounded_rect(ctx, cx - 120, cy + 290, 240, 30, 14); ctx.fill()
    ang = -tilt * 0.22
    L = 300
    lx, ly = cx - L * math.cos(ang), cy + L * math.sin(-ang)
    rx, ry = cx + L * math.cos(ang), cy - L * math.sin(-ang)
    ctx.set_line_width(16); ctx.move_to(lx, ly); ctx.line_to(rx, ry); ctx.stroke()
    ctx.arc(cx, cy, 22, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    for (px, py, items) in ((lx, ly, left_items), (rx, ry, right_items)):
        ctx.set_source_rgba(*hexc(WHITE, 0.8 * a)); ctx.set_line_width(5)
        ctx.move_to(px, py); ctx.line_to(px - 90, py + 110); ctx.stroke()
        ctx.move_to(px, py); ctx.line_to(px + 90, py + 110); ctx.stroke()
        ctx.save(); ctx.translate(px, py + 110); ctx.scale(1, 0.25)
        ctx.arc(0, 0, 110, 0, math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()
        items(ctx, px, py + 100)

# ---------- adegan ----------
def fight_scene(ctx, gt):
    """Bima dan Sari berdebat; petir di antara mereka, hati retak di atas."""
    shadow(ctx, 300, 1185, 110, 0.3); shadow(ctx, 790, 1185, 100, 0.3)
    draw_person(ctx, BIMA, 300, 1180, 68, gt, "angry", ("hip", "point"), look=0.3,
                talk=0.5 + 0.5 * math.sin(gt * 10))
    draw_person(ctx, SARI, 790, 1180, 64, gt, "angry", ("hip", "hip"), look=-0.3, phase=1.1,
                talk=0.5 + 0.5 * math.sin(gt * 9 + 1))
    for k, (x, y) in enumerate(((545, 640), (500, 760), (590, 820))):
        bolt(ctx, x, y + 6 * math.sin(gt * 6 + k), 46 + 8 * math.sin(gt * 8 + k), 0.95)
    cracked_heart(ctx, 545, 470 + 8 * math.sin(gt * 2.5), 85, split=1.0)
    sweat(ctx, 400, 700 + 10 * ((gt * 1.5) % 1), 20, 0.85)

def s1(ctx, t, gt):
    fight_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 360, 1185, 110, 0.3); shadow(ctx, 720, 1185, 100, 0.3)
    after = t >= B2
    if not after:
        cloud(ctx, 540, 520 + 8 * math.sin(gt * 2), 130)
        bolt(ctx, 540, 690, 40, 0.9)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        ctx.arc(540, 540, 110 * p + 1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, 0.95)); ctx.fill()
        for k in range(10):
            ang = k * math.pi / 5 + gt * 0.4
            ctx.move_to(540 + 135 * p * math.cos(ang), 540 + 135 * p * math.sin(ang))
            ctx.line_to(540 + 175 * p * math.cos(ang), 540 + 175 * p * math.sin(ang))
            ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
        heart(ctx, 540, 760 + 8 * math.sin(gt * 3), 40 * p, PINK)
    draw_person(ctx, BIMA, 360, 1180, 66, gt, "calm" if after else "worried",
                ("chest", "down") if after else ("think", "down"), look=0.3, breathe=0.5 + 0.5 * math.sin(gt * 2))
    draw_person(ctx, SARI, 720, 1180, 62, gt, "calm" if after else "sad",
                ("down", "chest") if after else ("down", "think"), look=-0.3, phase=1.1)

def s3(ctx, t, gt):
    # layar pengamatan: pasangan berdebat di "lab", peneliti mencatat
    p = ease_back(prog(t, 0.0, 0.4))
    cx, cy = 540, 600
    rounded_rect(ctx, cx - 330 * p, cy - 220 * p, 660 * p + 1, 400 * p + 1, 30)
    ctx.set_source_rgba(*hexc(WHITE, 0.95)); ctx.fill()
    rounded_rect(ctx, cx - 305 * p, cy - 195 * p, 610 * p + 1, 350 * p + 1, 22)
    ctx.set_source_rgba(*hexc("#3A2550")); ctx.fill()
    if p > 0.7:
        draw_bust(ctx, BIMA, cx - 140, cy + 150, 62, gt, "angry" if t < B2 else "calm",
                  talk=0.5 + 0.5 * math.sin(gt * 9), phase=0.2)
        draw_bust(ctx, SARI, cx + 140, cy + 150, 60, gt, "worried" if t < B2 else "happy",
                  talk=0.5 + 0.5 * math.sin(gt * 8 + 1), phase=1.0)
        # titik rekam
        ctx.arc(cx + 260, cy - 160, 14, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(CORAL, 0.5 + 0.5 * math.sin(gt * 6))); ctx.fill()
        set_font(ctx, 30); ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.move_to(cx + 160, cy - 150); ctx.show_text("REC")
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        # papan catatan dengan tanda + dan -
        bx, by = 540, 1010
        rounded_rect(ctx, bx - 260 * q, by - 90 * q, 520 * q + 1, 180 * q + 1, 22)
        ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        if q > 0.7:
            for k, sym in enumerate(["+", "+", "-", "+", "+", "+"]):
                r = ease_back(prog(t, B2 + 0.2 + 0.12 * k, B2 + 0.5 + 0.12 * k))
                if r <= 0.01: continue
                x = bx - 200 + k * 80
                ctx.arc(x, by, 30 * r, 0, 2 * math.pi)
                ctx.set_source_rgba(*hexc(MINT if sym == "+" else CORAL)); ctx.fill()
                set_font(ctx, 48); e = ctx.text_extents(sym); ctx.set_source_rgba(*hexc(PLUM1))
                ctx.move_to(x - e.x_advance / 2 - e.x_bearing * 0, by + 16); ctx.show_text(sym)

def hearts_pan(n, k_t):
    def f(ctx, x, y):
        pos = [(-50, 0), (0, 0), (50, 0), (-25, -45), (25, -45)]
        for j in range(n):
            q = ease_back(prog(k_t, 0.1 * j, 0.1 * j + 0.3))
            dx, dy = pos[j]
            heart(ctx, x + dx * 1.2, y + dy * 1.2 - 14, 32 * q + 0.1, PINK)
    return f

def bolts_pan(n):
    def f(ctx, x, y):
        for j in range(n):
            bolt(ctx, x + (j - (n - 1) / 2) * 55, y - 40, 44, 1.0, CORAL)
    return f

def s4(ctx, t, gt):
    # timbangan: kiri 5 hati (positif), kanan 1 petir (negatif)
    k = prog(t, 0.0, 0.6)
    tilt = ease_out(prog(t, 0.6, 1.4)) if t >= 0.6 else 0
    scale_balance(ctx, 540, 520, tilt + 0.04 * math.sin(gt * 3) * tilt, gt, hearts_pan(5, t), bolts_pan(1))
    tt = tilt + 0.04 * math.sin(gt * 3) * tilt
    dy = 300 * math.sin(0.22 * tt)
    label_pill(ctx, 540 - 300 * math.cos(0.22 * tt), 520 + dy + 190, "POSITIF", MINT)
    label_pill(ctx, 540 + 300 * math.cos(0.22 * tt), 520 - dy + 190, "NEGATIF", CORAL)
    # pasangan kecil bahagia di bawah
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        draw_bust(ctx, BIMA, 470, 1190, 44 * q + 0.1, gt, "happy", phase=0.2)
        draw_bust(ctx, SARI, 610, 1190, 42 * q + 0.1, gt, "love", phase=1.0)
        heart(ctx, 540, 1060 + 6 * math.sin(gt * 3), 24 * q, PINK)

def s5(ctx, t, gt):
    if t < B2:
        p = ease_back(prog(t, 0.0, 0.45))
        set_font(ctx, int(230 * p) + 1); txt = "5:1"; e = ctx.text_extents(txt)
        ctx.set_source_rgba(*hexc(YELLOW)); ctx.move_to(540 - e.x_advance / 2, 760); ctx.show_text(txt)
        for j in range(5):
            heart(ctx, 260 + j * 140, 920 + 10 * math.sin(gt * 3 + j), 34 * p, PINK)
        for j in range(3):
            star4(ctx, 230 + j * 310, 470 + 12 * math.sin(gt * 3 + j), 26, 0.85, WHITE, gt + j)
        shadow(ctx, 540, 1185, 90, 0.3)
        draw_bust(ctx, BIMA, 470, 1190, 44, gt, "happy", phase=0.2)
        draw_bust(ctx, SARI, 610, 1190, 42, gt, "love", phase=1.0)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        scale_balance(ctx, 540, 470, 0.03 * math.sin(gt * 5), gt, hearts_pan(1, 9), bolts_pan(1))
        label_pill(ctx, 540, 360, "1 : 1", CORAL, min(1, p), size=46)
        shadow(ctx, 300, 1185, 90, 0.3); shadow(ctx, 790, 1185, 90, 0.3)
        draw_person(ctx, BIMA, 300, 1180, 52, gt, "sad", ("down", "think"), look=0.3)
        draw_person(ctx, SARI, 790, 1180, 50, gt, "worried", ("think", "down"), look=-0.3, phase=1.1)
        cracked_heart(ctx, 545, 960 + 6 * math.sin(gt * 3), 60 * p + 0.1, split=1.0)

def s6(ctx, t, gt):
    shadow(ctx, 320, 1185, 110, 0.3); shadow(ctx, 780, 1185, 100, 0.3)
    if t < B2:
        draw_person(ctx, BIMA, 320, 1180, 64, gt, "calm", ("think", "down"), look=0.3)
        draw_person(ctx, SARI, 780, 1180, 62, gt, "sad", ("down", "chest"), look=-0.3, phase=1.1,
                    talk=0.5 + 0.5 * math.sin(gt * 8))
        text_bubble(ctx, 330, 470, "Aku dengerin, ya.", size=40, tail=-1)
        text_bubble(ctx, 740, 600, "Makasih...", size=40, tail=1)
        heart(ctx, 545, 780 + 8 * math.sin(gt * 3), 30, PINK, 0.9)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        draw_person(ctx, BIMA, 320, 1180, 64, gt, "blush", ("chest", "wave"), look=0.3,
                    talk=0.5 + 0.5 * math.sin(gt * 9))
        draw_person(ctx, SARI, 780, 1180, 62, gt, "happy", ("down", "hip"), look=-0.3, phase=1.1)
        text_bubble(ctx, 340, 460, "Maaf ya, tadi aku ketus.", a=min(1, p), size=38, tail=-1)
        text_bubble(ctx, 760, 590, "Haha, dimaafin!", a=min(1, prog(t, B2 + 0.5, B2 + 0.8)), size=38, tail=1)
        for j in range(3):
            heart(ctx, 470 + j * 75, 790 + 10 * math.sin(gt * 3 + j), 24 * p, PINK, 0.9)

def s7(ctx, t, gt):
    fight_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
