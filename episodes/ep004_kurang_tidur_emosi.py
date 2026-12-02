"""Episode 004 — Kurang tidur bikin emosi gampang meledak (amigdala lebih reaktif).
Sumber: Yoo, Gujar, Hu, Jolesz & Walker (2007), "The human emotional brain without sleep — a prefrontal amygdala
disconnect", Current Biology 17(20):R877-R878. 26 orang dewasa sehat; satu kelompok terjaga ±35 jam (semalaman),
lalu dipindai otaknya (fMRI) sambil melihat 100 gambar netral s.d. sangat negatif.
Dicek di: UC Berkeley News (22 Okt 2007: "over 60 percent more reactive", amigdala vs korteks prefrontal);
ScienceDaily (23 Okt 2007, rilis sama + referensi); Scientific American ("Can a lack of sleep cause psychiatric
disorders?": 35 jam, amigdala 60% lebih aktif, koneksi "rem" dari korteks prefrontal medial terputus/"severed").
"""
from ke_lib import *

TITLE = "Kenapa Habis Begadang Gampang Kesal?"
YT_TITLE = "Kurang Tidur Bikin Gampang Marah? Ini Kata Otak #shorts"
SLUG = "004-kurang-tidur-emosi"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan mental sehari-hari"

LINES = [
 "Habis begadang, kok hal sepele aja bikin kamu gampang kesal?",
 "Tenang, itu belum tentu karena kamu pemarah.",
 "Peneliti di Berkeley bikin orang begadang tiga puluh lima jam, lalu memindai otaknya.",
 "Hasilnya, pusat emosi di otak, amigdala, lebih dari enam puluh persen lebih reaktif!",
 "Ternyata, rem emosi di otak depan jadi kurang nyambung sama amigdala.",
 "Jadi, tidur cukup itu bukan malas. Lagi capek dan sensi? Tunda dulu obrolan berat.",
 "Kirim ke teman yang suka begadang, dan follow kawan emosi. Nah, jujur deh,",
]
RATE = "+15%"
MIN_DUR = [3.8, 3.0, 4.8, 4.8, 4.4, 4.8, 4.4]
SEND_CTA = "Kirim ke teman yang suka begadang!"

TEXTS = [
 [(0, ["Habis begadang,", "kok gampang *kesal?*"]), (0.6, ["padahal cuma", "hal *sepele...*"])],
 [(0, ["*Tenang...*"]), (0.3, ["belum tentu kamu", "*pemarah*"])],
 [(0, ["Eksperimen:", "*begadang* *35* *jam*"]), (0.55, ["lalu otaknya", "*dipindai*"])],
 [(0, ["Pusat emosi", "(*amigdala*)"]), (0.45, ["*>60%* lebih", "*reaktif!*"])],
 [(0, ["*Rem* *emosi*", "di otak depan"]), (0.5, ["jadi *kurang*", "*nyambung*"])],
 [(0, ["Tidur cukup", "itu *bukan* *malas*"]), (0.5, ["lagi *sensi?*", "*tunda* obrolan berat"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *jujur* *deh...*"])],
]
B2 = 0.0
STORY_TIME = 1.0

CAPTION = """Habis begadang, kok hal sepele aja bikin gampang kesal? 😤😴
Tenang, itu belum tentu karena kamu pemarah.

Dalam penelitian Yoo, Walker, dkk. (UC Berkeley, 2007, Current Biology), sebagian peserta dibuat begadang sekitar 35 jam, lalu otaknya dipindai sambil melihat gambar-gambar yang makin tidak menyenangkan. Hasilnya, amigdala (pusat emosi di otak) mereka lebih dari 60% lebih reaktif dibanding peserta yang tidur normal. Koneksi amigdala dengan korteks prefrontal, bagian otak depan yang biasanya jadi "rem" emosi, juga melemah.

💡 Tips: anggap tidur cukup sebagai bagian dari menjaga emosi, bukan kemalasan. Kalau lagi kurang tidur dan gampang sensi, tunda dulu obrolan atau keputusan yang berat sampai kamu sudah istirahat. Kalau susah tidur berlangsung lama dan mengganggu, coba konsultasi ke dokter atau psikolog.

Kamu paling gampang kesal soal apa kalau habis begadang? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #tidur #begadang #kurangtidur #emosi #faktapsikologi #kawanemosi #edukasi"""

# ---------- karakter & properti ----------
def moon_icon(ctx, x, y, gt, a):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, 0.42, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.arc(0.2, -0.12, 0.36, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.restore()

DIMAS = Person(SKIN[2], HAIR[0], "spiky", SKY, pants="#2F3A5A", shirt_icon=moon_icon)
RINA = Person(SKIN[1], HAIR[1], "hijab", PEACH, hijab=MINT)

def eye_bags(ctx, x, y, s, a=0.8):
    """kantung mata di wajah tokoh berdiri (x,y = kaki, s = skala)."""
    ctx.set_source_rgba(*hexc("#6E4E8A", a)); ctx.set_line_width(s * 0.09); ctx.set_line_cap(1)
    for sx in (-1, 1):
        cx = x + sx * 0.36 * s; cy = y - 5.62 * s
        ctx.arc(cx, cy, s * 0.2, 0.3, math.pi - 0.3); ctx.stroke()

def zzz(ctx, x, y, gt, a=1.0, size=52):
    for k in range(3):
        ph = (gt * 0.5 + k / 3) % 1
        set_font(ctx, size * (0.6 + 0.4 * ph)); ctx.set_source_rgba(*hexc(LILAC, a * (1 - ph)))
        ctx.move_to(x + ph * 90, y - ph * 150); ctx.show_text("z")

def clock(ctx, x, y, r, gt, a=1.0, fast=False):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(r * 0.1); ctx.stroke()
    ctx.set_line_cap(1)
    sp = 3.0 if fast else 0.3
    for ln, ang in ((0.5, gt * sp / 12), (0.78, gt * sp)):
        ctx.move_to(x, y); ctx.line_to(x + r * ln * math.sin(ang), y - r * ln * math.cos(ang))
        ctx.set_line_width(r * 0.09); ctx.stroke()

def mug(ctx, x, y, s, gt, a=1.0):
    rounded_rect(ctx, x - s * 0.5, y - s, s, s, s * 0.15); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(x + s * 0.55, y - s * 0.5, s * 0.22, -math.pi / 2, math.pi / 2)
    ctx.set_line_width(s * 0.12); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ctx.set_line_width(s * 0.07)
    for k in range(2):
        ctx.move_to(x - s * 0.15 + k * s * 0.3, y - s * 1.1)
        ctx.curve_to(x - s * 0.3 + k * s * 0.3, y - s * 1.35 + 5 * math.sin(gt * 4), x + k * s * 0.3, y - s * 1.5, x - s * 0.15 + k * s * 0.3, y - s * 1.75)
        ctx.stroke()

def anger_mark(ctx, x, y, r, a):
    ctx.set_line_width(r * 0.28); ctx.set_line_cap(1); ctx.set_source_rgba(*hexc(CORAL, a))
    for ang in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang + math.pi / 4)
        ctx.move_to(r * 0.3, -r * 0.3); ctx.curve_to(r * 0.6, -r * 0.3, r * 0.3, -r * 0.6, r * 0.3, -r * 0.9)
        ctx.stroke(); ctx.restore()

def brain(ctx, x, y, s, gt, amy=0.0, link=1.0, a=1.0):
    """otak tampak samping (depan = kiri). amy 0..1 = amigdala menyala; link 0..1 = koneksi 'rem'."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.25, 0.95); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#FFB3C7", a)); ctx.fill()
    ctx.set_source_rgba(*hexc("#E07FA0", a)); ctx.set_line_width(0.06); ctx.set_line_cap(1)
    for (x0, y0, x1, y1, x2, y2) in ((-0.9, -0.3, -0.5, -0.6, -0.2, -0.3), (0.0, -0.7, 0.3, -0.4, 0.6, -0.6),
                                     (0.3, 0.1, 0.6, -0.1, 0.95, 0.15), (-0.6, 0.3, -0.3, 0.1, 0.0, 0.35)):
        ctx.move_to(x0, y0); ctx.curve_to(x1, y1, x1, y1, x2, y2); ctx.stroke()
    # korteks prefrontal (depan, kiri)
    ctx.save()
    ctx.save(); ctx.scale(1.25, 0.95); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.clip()
    ctx.save(); ctx.translate(-0.85, -0.2); ctx.scale(0.5, 0.6); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(MINT, 0.85 * a)); ctx.fill()
    ctx.restore()
    # amigdala
    ax, ay = 0.05, 0.45
    glow = amy * (0.8 + 0.2 * math.sin(gt * 10))
    if amy > 0:
        for k in range(3):
            ctx.arc(ax, ay, 0.2 + 0.18 * k * glow, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(CORAL, a * 0.35 * glow / (k + 1))); ctx.fill()
    ctx.arc(ax, ay, 0.17 + 0.05 * glow, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    # koneksi "rem"
    if link > 0.02:
        ctx.set_source_rgba(*hexc(YELLOW, a * link)); ctx.set_line_width(0.09)
        ctx.set_dash([0.12, 0.1], -gt * 0.6)
        ctx.move_to(-0.7, -0.05); ctx.curve_to(-0.5, 0.35, -0.25, 0.5, -0.12, 0.47); ctx.stroke()
        ctx.set_dash([])
    else:
        ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(0.09)
        ctx.move_to(-0.7, -0.05); ctx.line_to(-0.58, 0.12); ctx.stroke()
        ctx.move_to(-0.3, 0.42); ctx.line_to(-0.12, 0.47); ctx.stroke()
    ctx.restore()

def ping_bubble(ctx, x, y, gt, a=1.0, scale=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    set_font(ctx, 44); e = ctx.text_extents("Pagi, Dim!")
    w = e.x_advance + 70
    rounded_rect(ctx, -w / 2, -46, w, 92, 40); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.move_to(w * 0.15, 40); ctx.line_to(w * 0.05, 80); ctx.line_to(w * 0.3, 40); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(-e.x_advance / 2, 15); ctx.show_text("Pagi, Dim!")
    ctx.restore()

def grumpy_scene(ctx, gt, shake=1.0):
    """Dimas kurang tidur: kantung mata, kesal, mug kopi; Rina menyapa santai."""
    shadow(ctx, 330, 1185, 120, 0.3); shadow(ctx, 820, 1185, 100, 0.3)
    jx = 4 * shake * math.sin(gt * 40)
    draw_person(ctx, DIMAS, 330 + jx, 1180, 70, gt, "angry", ("down", "phone"), look=0.25)
    eye_bags(ctx, 330 + jx, 1180, 70)
    draw_person(ctx, RINA, 820, 1180, 62, gt, "happy", ("down", "wave"), look=-0.3, phase=1.1, talk=0.5 + 0.5 * math.sin(gt * 9))
    ping_bubble(ctx, 800, 560 + 6 * math.sin(gt * 3), gt)
    anger_mark(ctx, 470, 620 + 6 * math.sin(gt * 5), 55, 0.95)
    # bulan & jam di pojok kiri atas (tanda begadang)
    moon_x, moon_y = 150, 470
    ctx.arc(moon_x, moon_y, 60, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, 0.95)); ctx.fill()
    ctx.arc(moon_x + 28, moon_y - 18, 52, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#4A2D66", 1)); ctx.fill()
    zzz(ctx, 220, 560, gt, 0.6, 44)

# ---------- adegan ----------
def s1(ctx, t, gt):
    # HOOK: penuh sejak t=0
    grumpy_scene(ctx, gt, shake=1.0)

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 120, 0.3)
    calm = t >= B2
    draw_person(ctx, DIMAS, 540, 1180, 72, gt, "calm" if calm else "worried", ("chest", "chest"),
                breathe=0.5 + 0.5 * math.sin(gt * 2))
    if calm:
        for k in range(3):
            r = 140 + 70 * ((gt * 0.6 + k / 3) % 1)
            ctx.arc(540, 800, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(MINT, 0.35 * (1 - (r - 140) / 70)))
            ctx.set_line_width(8); ctx.stroke()
        heart(ctx, 760, 560 + 10 * math.sin(gt * 3), 40 * ease_back(prog(t, B2, B2 + 0.4)), PINK, 0.95)
    else:
        sweat(ctx, 640, 700, 18, 0.9)

def s3(ctx, t, gt):
    if t < B2:
        # begadang: jam berputar cepat, kopi menumpuk
        p = ease_back(prog(t, 0.0, 0.35))
        clock(ctx, 760, 600, 130 * p, gt, 1.0, fast=True)
        set_font(ctx, 64); ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.move_to(670, 820); ctx.show_text("35 jam")
        for k in range(3):
            mug(ctx, 640 + k * 110, 1180, 70 * ease_back(prog(t, 0.2 + 0.15 * k, 0.5 + 0.15 * k)), gt)
        shadow(ctx, 280, 1185, 110, 0.3)
        draw_person(ctx, DIMAS, 280, 1180, 66, gt, "worried", ("down", "phone"), look=0.3)
        eye_bags(ctx, 280, 1180, 66)
        zzz(ctx, 360, 650, gt, 0.8)
    else:
        # pemindai otak (lengkung) di sekitar kepala
        p = ease_back(prog(t, B2, B2 + 0.4))
        rounded_rect(ctx, 180, 520, 720, 560, 280); ctx.set_source_rgba(*hexc(WHITE, 0.9 * min(1, p))); ctx.fill()
        rounded_rect(ctx, 290, 610, 500, 470, 230); ctx.set_source_rgba(*hexc("#4A2D66", min(1, p))); ctx.fill()
        draw_bust(ctx, DIMAS, 540, 1090, 110, gt, "worried")
        sc = (gt * 0.8) % 1
        ctx.rectangle(300, 620 + sc * 440, 480, 10); ctx.set_source_rgba(*hexc(MINT, 0.7)); ctx.fill()
        for k in range(3):
            star4(ctx, 230 + k * 310, 480 + 10 * math.sin(gt * 3 + k), 20, min(1, p), SKY, gt + k)

def bar(ctx, x, y, w, h, frac, col, label, val, a=1.0):
    rounded_rect(ctx, x, y, w, h, h / 2); ctx.set_source_rgba(1, 1, 1, 0.14 * a); ctx.fill()
    if frac > 0:
        rounded_rect(ctx, x, y, max(h, w * frac), h, h / 2); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    set_font(ctx, 44); ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(x, y - 20); ctx.show_text(label)
    set_font(ctx, 52); e = ctx.text_extents(val)
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x + w - e.x_advance, y - 16); ctx.show_text(val)

def s4(ctx, t, gt):
    amy = ease_out(prog(t, 0.1, 0.9))
    brain(ctx, 540, 690, 230 * ease_back(prog(t, 0.0, 0.3)), gt, amy=amy, link=1.0)
    # label amigdala
    set_font(ctx, 42); ctx.set_source_rgba(*hexc(CORAL, min(1, amy * 1.5)))
    ctx.move_to(560, 940); ctx.show_text("amigdala")
    if t >= B2:
        f = ease_out(prog(t, B2, B2 + 1.0))
        bar(ctx, 170, 1030, 740, 44, 0.55, MINT, "Tidur normal", "", 1.0)
        bar(ctx, 170, 1140, 740, 44, 0.55 + 0.33 * f, CORAL, "Begadang", f"+{round(60 * f)}%", 1.0)

def s5(ctx, t, gt):
    link = 1.0 if t < B2 else max(0.0, 1 - prog(t, B2, B2 + 0.8))
    brain(ctx, 600, 700, 230, gt, amy=0.3 if t < B2 else 1.0, link=link)
    set_font(ctx, 40); ctx.set_source_rgba(*hexc(MINT)); ctx.move_to(300, 500); ctx.show_text("rem emosi")
    ctx.set_source_rgba(*hexc(MINT)); ctx.set_line_width(5)
    ctx.move_to(390, 515); ctx.line_to(420, 560); ctx.stroke()
    if t >= B2:
        q = ease_back(prog(t, B2 + 0.5, B2 + 0.9))
        set_font(ctx, int(110 * max(q, 0.01))); ctx.set_source_rgba(*hexc(YELLOW, min(1, q)))
        ctx.move_to(440, 960); ctx.show_text("?!")
    draw_bust(ctx, DIMAS, 180, 1180, 62, gt, "worried" if t < B2 else "shock")

def bed(ctx, x, y, w, a=1.0):
    rounded_rect(ctx, x - w / 2, y - 90, w, 90, 24); ctx.set_source_rgba(*hexc("#8C6BB8", a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 - 20, y - 220, 40, 240, 18); ctx.fill()
    rounded_rect(ctx, x - w / 2 + 30, y - 150, 170, 70, 30); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()

def s6(ctx, t, gt):
    if t < B2:
        # tidur nyenyak
        bed(ctx, 540, 1150, 760)
        draw_bust(ctx, DIMAS, 290, 1120, 46, gt, "calm")
        rounded_rect(ctx, 330, 1020, 520, 110, 40); ctx.set_source_rgba(*hexc(SKY)); ctx.fill()
        zzz(ctx, 360, 900, gt, 0.95, 64)
        ctx.arc(820, 560, 80, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        ctx.arc(856, 536, 70, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#4A2D66")); ctx.fill()
        for k in range(4):
            star4(ctx, 300 + k * 140, 520 + 30 * (k % 2), 18, 0.8 + 0.2 * math.sin(gt * 3 + k), YELLOW, gt + k)
    else:
        # segar, Rina datang, ngobrol baik-baik
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k in range(8):
            ang = k * math.pi / 4 + gt * 0.5
            ctx.move_to(540 + 110 * math.cos(ang), 560 + 110 * math.sin(ang))
            ctx.line_to(540 + 150 * math.cos(ang), 560 + 150 * math.sin(ang))
            ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
        ctx.arc(540, 560, 85 * p, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        shadow(ctx, 330, 1185, 110, 0.3); shadow(ctx, 790, 1185, 100, 0.3)
        draw_person(ctx, DIMAS, 330, 1180, 66, gt, "happy", ("down", "wave"), look=0.3)
        draw_person(ctx, RINA, 790, 1180, 62, gt, "happy", ("down", "down"), look=-0.3, phase=1.1)
        heart(ctx, 560, 820 + 10 * math.sin(gt * 3), 32 * p, PINK, 0.95)

def s7(ctx, t, gt):
    # LOOP: komposisi sama dengan adegan 1
    grumpy_scene(ctx, gt, shake=0.6)

SCENES = [s1, s2, s3, s4, s5, s6, s7]
