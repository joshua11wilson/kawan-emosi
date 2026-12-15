"""Episode 030 — Sering dibandingin sama saudara? Anggapan orang tua & nilai sekolah kakak-adik.
Kategori: Tips keluarga (beda dari ep029 asmara).
Sumber (dicek 15 Des 2026):
(1) Jensen & McHale 2015, J Fam Psychol 29(3):469-78, doi 10.1037/fam0000090 (abstrak, Penn State Pure): 388 keluarga,
    anak pertama & kedua usia remaja, 3 gelombang tahunan. "youth rated by parents as relatively more competent than
    their sibling earned relatively higher grades the following year"; prestasi relatif sebelumnya tidak memprediksi
    anggapan orang tua.
(2) BYU News / EurekAlert Juni 2015: mayoritas orang tua menganggap anak sulung lebih baik, padahal "on average,
    siblings' achievement was pretty similar"; saran: hargai kekuatan tiap anak, hindari membandingkan di depan mereka.
(3) AAP HealthyChildren "Sibling Rivalry" & Cleveland Clinic "Sibling Rivalry": hindari membandingkan anak.
Batasan: observasional, satu kelompok keluarga di AS. Narasi memakai "cenderung", bukan "menyebabkan".
"""
from ke_lib import *

TITLE = "Sering Dibandingin Sama Saudara?"
YT_TITLE = "Sering Dibandingin Sama Saudara? Ini Kata Riset #shorts"
SLUG = "030-dibandingin-saudara"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips keluarga"

LINES = [
 "Sering dibandingin, sama kakak atau adikmu?",
 "Rasanya kayak nggak pernah cukup. Wajar kok, kalau kamu sedih.",
 "Riset tahun dua ribu lima belas, mengikuti tiga ratus delapan puluh delapan keluarga, dengan dua anak remaja.",
 "Anak yang dianggap lebih pintar, nilainya cenderung lebih tinggi, di tahun berikutnya.",
 "Padahal, rata-rata, nilai kakak dan adik itu mirip. Jadi, anggapan orang, belum tentu cermin kemampuanmu.",
 "Pas suasana tenang, coba bilang, aku lebih semangat, kalau usahaku dihargai.",
 "Kirim ke saudaramu, dan follow kawan emosi. Biar tetap kompak, walau,",
]
RATE = "+15%"
MIN_DUR = [3.2, 3.8, 5.0, 4.6, 5.0, 4.4, 4.8]
SEND_CTA = "Kirim ke kakak atau adikmu!"

TEXTS = [
 [(0, ["Sering *dibandingin*", "sama *saudara*?"])],
 [(0, ["Kayak *nggak* *pernah*", "*cukup*"]), (0.52, ["*Wajar* kalau", "kamu sedih"])],
 [(0, ["Riset *2015*:", "*388* *keluarga*"]), (0.68, ["dengan *dua* *anak*", "remaja"])],
 [(0, ["Anak yang *dianggap*", "lebih pintar"]), (0.42, ["nilainya *cenderung*", "lebih tinggi", "*tahun* *berikutnya*"])],
 [(0, ["Padahal, rata-rata", "nilai mereka *mirip*"]), (0.48, ["Anggapan orang *belum*", "*tentu* cermin", "kemampuanmu"])],
 [(0, ["Pas *suasana* *tenang*,", "coba bilang:"]), (0.4, ["*\"Aku* *lebih* *semangat*", "*kalau* *usahaku* *dihargai\"*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Biar tetap *kompak*,", "walau..."])],
]
B2 = 0.0

CAPTION = """"Tuh, lihat kakakmu!" Pernah dengar kalimat ini di rumah? 🏠

Wajar kalau rasanya sedih. Riset Jensen & McHale (2015, Journal of Family Psychology) mengikuti 388 keluarga di Amerika Serikat dengan dua anak remaja. Hasilnya, anak yang dianggap orang tuanya lebih mampu daripada saudaranya cenderung mendapat nilai relatif lebih tinggi di tahun berikutnya. Padahal, rata-rata prestasi kakak dan adik cukup mirip, walau banyak orang tua mengira si sulung lebih unggul.

Catatan: ini temuan kaitan dari satu kelompok keluarga, bukan bukti sebab-akibat. Orang tua yang membandingkan juga belum tentu berniat menyakiti, sering kali mereka ingin memotivasi 🤍

💡 Yang bisa dicoba:
1. Pilih waktu yang tenang, lalu bilang: "Aku lebih semangat kalau usahaku dihargai."
2. Ingat, saudaramu bukan lawanmu. Kalian bisa saling dukung.
3. Buat orang tua: sebut kekuatan tiap anak, dan hindari membandingkan di depan mereka.

Kalimat perbandingan apa yang paling sering kamu dengar? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #keluarga #tipskeluarga #kakakadik #parenting #faktapsikologi"""

# ---------- karakter ----------
BIMA = Person(SKIN[2], HAIR[0], "spiky", CORAL, pants="#3A3F6B")      # tokoh utama (adik)
RANI = Person(SKIN[2], HAIR[1], "long", SKY, pants="#2F3A5A")         # kakak
IBU = Person(SKIN[1], HAIR[1], "hijab", MINT, pants="#3A2F5A", hijab=LILAC)
FY = 1180

def pop(t, a, d=0.4): return min(1, max(0.0, ease_back(prog(t, a, a + d))))

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tail=-1):
    if a <= 0: return
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def person(ctx, p, x, s, gt, mood, arms=("down", "down"), y=FY, **k):
    shadow(ctx, x, y + 5, s * 1.6, 0.3); draw_person(ctx, p, x, y, s, gt, mood, arms, **k)

def trophy(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hexc("#E0A92E", a)); ctx.set_line_width(0.13)
    for sx in (-1, 1):
        ctx.arc(sx * 0.55, -0.55, 0.28, 0, 2 * math.pi); ctx.stroke()
    ctx.set_source_rgba(*hexc(YELLOW, a))
    ctx.move_to(-0.6, -1.0); ctx.line_to(0.6, -1.0); ctx.curve_to(0.6, -0.1, 0.25, 0.1, 0, 0.1)
    ctx.curve_to(-0.25, 0.1, -0.6, -0.1, -0.6, -1.0); ctx.close_path(); ctx.fill()
    ctx.rectangle(-0.1, 0.05, 0.2, 0.4); ctx.fill()
    rounded_rect(ctx, -0.42, 0.42, 0.84, 0.25, 0.06); ctx.set_source_rgba(*hexc("#B07A5A", a)); ctx.fill()
    ctx.restore()

def house(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -0.75, -0.2, 1.5, 1.1, 0.08); ctx.set_source_rgba(*hexc("#FFF8EC", a)); ctx.fill()
    ctx.move_to(-1.0, -0.12); ctx.line_to(0, -0.95); ctx.line_to(1.0, -0.12); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    rounded_rect(ctx, -0.2, 0.3, 0.4, 0.6, 0.06); ctx.fill()
    ctx.restore()

def wall(ctx):
    """bingkai foto keluarga di dinding."""
    rounded_rect(ctx, 800, 425, 170, 130, 14); ctx.set_source_rgba(*hexc("#D9A07A")); ctx.fill()
    rounded_rect(ctx, 814, 439, 142, 102, 8); ctx.set_source_rgba(*hexc("#FFF8EC")); ctx.fill()
    for k, c in enumerate((MINT, CORAL, SKY)): people_icon(ctx, 847 + 38 * k, 512, 18, c)

def bars(ctx, x, base, h, w, col, label):
    rounded_rect(ctx, x - w / 2, base - h, w, max(1, h), 14); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    set_font(ctx, 36); e = ctx.text_extents(label)
    ctx.set_source_rgba(*hexc(WHITE, 0.95)); ctx.move_to(x - e.x_advance / 2, base + 46); ctx.show_text(label)

def hook_scene(ctx, gt):
    wall(ctx)
    person(ctx, IBU, 205, 62, gt, "neutral", ("down", "point"), look=0.8, talk=0.35 + 0.35 * math.sin(gt * 9))
    person(ctx, RANI, 865, 60, gt, "worried", ("down", "down"), look=-0.6, phase=2.0)
    trophy(ctx, 865 - 75, FY - 190 + 4 * math.sin(gt * 2), 62)
    person(ctx, BIMA, 530, 66, gt, "sad", ("chest", "down"), look=-0.4, phase=1.1)
    text_bubble(ctx, 375, 520, "Tuh, lihat kakakmu!", 1.0, 50, YELLOW, tail=-0.9)

# ---------- adegan ----------
def s1(ctx, t, gt): hook_scene(ctx, gt)

def s2(ctx, t, gt):
    # bayangan saudara yang terasa raksasa
    k = ease_in_out(prog(t, 0.0, 1.2)) * (1 - ease_in_out(prog(t, B2, B2 + 0.5)))
    if k > 0.01:
        ctx.push_group()
        sh = "#140A24"; g = Person(sh, sh, "long", sh, pants=sh)
        draw_person(ctx, g, 690, FY, 60 + 45 * k, gt, "calm", ("hip", "hip"), blush=0)
        trophy(ctx, 690, 430, 0.1)
        gr = ctx.pop_group(); ctx.set_source(gr); ctx.paint_with_alpha(0.6 * k)
    person(ctx, BIMA, 400 + 140 * prog(t, B2, B2 + 0.5), 62, gt, "sad" if t < B2 + 0.4 else "calm", ("down", "down") if t < B2 else ("chest", "chest"), look=0.6 if t < B2 else 0)
    if t >= B2:
        c = pop(t, B2 + 0.2)
        label_pill(ctx, 540, 500, "Perasaanmu valid", MINT, c, 46)
        for j, dx in enumerate((-230, 230)):
            heart(ctx, 540 + dx, 780 + 14 * math.sin(gt * 3 + j), 40 * c + 0.1, PINK, c)

def s3(ctx, t, gt):
    label_pill(ctx, 540, 430, "JENSEN & McHALE, 2015", LILAC, pop(t, 0.0), 38)
    cols = (CORAL, MINT, SKY, PEACH, LILAC, PINK)
    up = ease_in_out(prog(t, B2, B2 + 0.4))
    for k in range(12):
        c = pop(t, 0.1 + 0.07 * k, 0.35)
        house(ctx, 210 + 220 * (k % 4), 600 + 170 * (k // 4) + 4 * math.sin(gt * 2.5 + k), 72 * c + 0.1, cols[k % 6], c * (1 - 0.8 * up))
    if t >= B2:
        person(ctx, RANI, 400, 74 * pop(t, B2) + 0.1, gt, "happy", ("down", "wave"), look=0.4, phase=2.0)
        person(ctx, BIMA, 690, 66 * pop(t, B2 + 0.12) + 0.1, gt, "happy", ("wave", "down"), look=-0.4, phase=1.1)

def s4(ctx, t, gt):
    if t < B2:
        person(ctx, IBU, 270, 66, gt, "neutral", ("down", "think"), look=0.8)
        a = pop(t, 0.1)
        bubble(ctx, 690, 640, 520 * a + 1, 330 * a + 1, tail=(-1, 1), a=a, thought=True)
        if t > 0.35:
            draw_bust(ctx, RANI, 575, 770, 50, gt, "happy", phase=2.0); draw_bust(ctx, BIMA, 815, 770, 50, gt, "neutral", phase=1.1)
            c = pop(t, 0.5)
            star4(ctx, 575, 528, 40 * c + 0.1, c, "#E0A92E", gt)
            set_font(ctx, 54); ctx.set_source_rgba(*hexc(PLUM1, c)); ctx.move_to(800, 550); ctx.show_text("?")
    else:
        base = 1060; g = ease_in_out(prog(t, B2 + 0.1, B2 + 1.1))
        label_pill(ctx, 540, 440, "Nilai tahun berikutnya", LILAC, pop(t, B2), 42)
        h1, h2 = 250 + 75 * g, 250 + 20 * g
        bars(ctx, 350, base, h1, 170, YELLOW, "dianggap"); bars(ctx, 730, base, h2, 170, LILAC, "saudaranya")
        set_font(ctx, 36); ctx.set_source_rgba(*hexc(WHITE, 0.95)); e = ctx.text_extents("lebih pintar"); ctx.move_to(350 - e.x_advance / 2, base + 92); ctx.show_text("lebih pintar")
        draw_bust(ctx, RANI, 350, base - h1, 52, gt, "happy", phase=2.0)
        draw_bust(ctx, BIMA, 730, base - h2, 52, gt, "neutral", phase=1.1)

def mirror(ctx, x, y, gt, a=1.0):
    rounded_rect(ctx, x - 165, y - 260, 330, 520, 160); ctx.set_source_rgba(*hexc("#D9A07A", a)); ctx.fill()
    rounded_rect(ctx, x - 142, y - 237, 284, 474, 140); ctx.set_source_rgba(*hexc("#BFE3FF", a)); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    draw_bust(ctx, BIMA, x, y + 240, 92, gt, "happy", phase=1.1, a=a)
    for k in (0, 1):
        ctx.move_to(x - 120 + 45 * k, y + 60); ctx.line_to(x + 40 + 45 * k, y - 230)
        ctx.set_source_rgba(1, 1, 1, 0.28 * a); ctx.set_line_width(20 - 8 * k); ctx.stroke()
    ctx.restore()

def s5(ctx, t, gt):
    if t < B2:
        base = 1080; g = ease_out(prog(t, 0.1, 0.9))
        bars(ctx, 350, base, 320 * g, 170, LILAC, "kakak"); bars(ctx, 730, base, 312 * g, 170, PEACH, "adik")
        draw_bust(ctx, RANI, 350, base - 320 * g, 56, gt, "happy", look=0.5, phase=2.0)
        draw_bust(ctx, BIMA, 730, base - 312 * g, 56, gt, "happy", look=-0.5, phase=1.1)
        label_pill(ctx, 540, 470, "mirip!", MINT, pop(t, 0.9), 46)
    else:
        person(ctx, BIMA, 320, 66, gt, "happy", ("down", "chest"), look=0.7, phase=1.1)
        c = pop(t, B2); mirror(ctx, 740, 840, gt, c)
        for j, (x, y) in enumerate([(540, 600), (950, 620), (560, 1090)]):
            star4(ctx, x, y + 8 * math.sin(gt * 3 + j), 30 * c + 0.1, c, (YELLOW, PINK, MINT)[j], gt)

def s6(ctx, t, gt):
    wall(ctx)
    warm = t >= B2 + 1.0
    person(ctx, IBU, 300, 66, gt, "happy" if warm else "neutral", ("down", "chest") if warm else ("down", "down"), look=0.7)
    person(ctx, BIMA, 720, 64, gt, "happy" if warm else "neutral", ("chest", "down"), look=-0.7, phase=1.1,
           talk=(0.4 + 0.4 * math.sin(gt * 9)) if B2 <= t < B2 + 2.4 else 0)
    if t >= B2:
        text_bubble(ctx, 520, 640, "Bu, aku mau cerita...", pop(t, B2), 46, WHITE, tail=0.6)
        for j in range(3):
            c = pop(t, B2 + 1.0 + 0.1 * j)
            heart(ctx, 450 + 60 * j, 800 + 12 * math.sin(gt * 3 + j), 24 * c + 0.1, PINK, c)
    else:
        c = pop(t, 0.1)
        # cangkir teh hangat: suasana tenang
        rounded_rect(ctx, 465, 1040, 100, 70, 18); ctx.set_source_rgba(*hexc(PEACH, c)); ctx.fill()
        for k in range(2):
            f = (gt * 0.7 + k / 2) % 1
            ctx.move_to(498 + 34 * k, 1025 - 50 * f); ctx.curve_to(485 + 34 * k, 1005 - 50 * f, 512 + 34 * k, 990 - 50 * f, 498 + 34 * k, 970 - 50 * f)
            ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - f) * c); ctx.set_line_width(6); ctx.stroke()
        rounded_rect(ctx, 430, 1110, 170, 20, 8); ctx.set_source_rgba(*hexc("#D9A07A", c)); ctx.fill()
        for dx in (445, 570): rounded_rect(ctx, dx, 1125, 14, 60, 5); ctx.fill()

def s7(ctx, t, gt): hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
