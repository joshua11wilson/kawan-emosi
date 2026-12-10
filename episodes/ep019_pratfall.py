"""Episode 019 — Pratfall effect: kesalahan kecil bisa bikin orang yang tampak mampu lebih disukai.
Sumber (dicek 10 Des 2026):
(1) Aronson, Willerman & Floyd (1966), "The effect of a pratfall on increasing interpersonal attractiveness",
    Psychonomic Science 4(6):227-228, doi 10.3758/BF03342263 (teks via paperity.org): peserta mendengar rekaman
    (tape) "a student trying out for the College Quiz Bowl team"; "On two tapes the stimulus person answered 92% of
    the questions correctly" (rekaman biasa: 30%); pratfall = "clumsily spilled a cup of coffee all over himself";
    pratfall "had the effect of increasing the liking" untuk yang unggul dan "decreased his liking" untuk yang biasa.
(2) Wikipedia "Pratfall effect": angka 92% vs 30%, menumpahkan secangkir kopi; efek berlaku untuk orang yang
    dinilai sangat kompeten, orang rata-rata bisa jadi kurang disukai karena kesalahan yang sama.
(3) APS (psychologicalscience.org), "Why admitting a weakness makes people like you more": kutipan Aronson
    "The pratfall made the contestant more appealing."
Narasi hanya memakai: 1966, Aronson, rekaman peserta kuis, 92% benar, tumpah kopi -> lebih disukai, peserta biasa
-> kurang disukai. Tips (umum, bukan klaim riset): tetap berusaha maksimal, akui salah kecil & tertawakan bareng.
"""
from ke_lib import *

TITLE = "Salah Tingkah Bikin Kamu Lebih Disukai?"
YT_TITLE = "Pratfall Effect: Salah Kecil Bikin Kamu Lebih Disukai #shorts"
SLUG = "019-pratfall-effect"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Habis salah tingkah di depan orang, terus malu seharian?",
 "Tenang, kesalahan kecil justru bisa bikin kamu lebih disukai.",
 "Tahun sembilan belas enam puluh enam, Elliot Aronson memutar rekaman peserta kuis yang menjawab benar sembilan puluh dua persen.",
 "Saat dia menumpahkan kopi, pendengar justru makin suka. Tapi peserta yang biasa saja, malah jadi kurang disukai.",
 "Namanya pratfall effect. Salah kecil bikin orang yang tampak mampu, terasa lebih dekat.",
 "Jadi, tetap lakukan yang terbaik. Kalau salah kecil, akui saja, dan tertawakan bareng.",
 "Kirim ke teman yang gampang malu, dan follow kawan emosi. Jadi, habis salah tingkah,",
]
RATE = "+15%"
MIN_DUR = [3.4, 3.4, 6.0, 6.0, 5.0, 5.0, 4.8]
SEND_CTA = "Kirim ke teman yang gampang malu!"

TEXTS = [
 [(0, ["Habis *salah* *tingkah*,", "terus *malu* seharian?"])],
 [(0, ["Kesalahan *kecil*"]), (0.35, ["bisa bikin kamu", "lebih *disukai*"])],
 [(0, ["*Aronson*, *1966*"]), (0.4, ["peserta kuis yang", "benar *92%* soal"])],
 [(0, ["Tumpah kopi:", "pendengar makin *suka*"]), (0.5, ["Peserta *biasa*:", "malah kurang disukai"])],
 [(0, ["*Pratfall* *effect*"]), (0.35, ["yang tampak *mampu*", "terasa lebih *dekat*"])],
 [(0, ["Tetap lakukan", "yang *terbaik*"]), (0.4, ["Salah kecil? *Akui*,", "lalu *tertawakan* bareng"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, habis salah tingkah..."])],
]
B2 = 0.0

CAPTION = """Habis salah tingkah di depan orang, terus kepikiran dan malu seharian? 😳

Tenang, kesalahan kecil nggak selalu bikin kamu kelihatan buruk. Ada eksperimen klasik tentang ini: tahun 1966, psikolog Elliot Aronson dan rekan (Psychonomic Science) memutar rekaman seorang peserta kuis yang menjawab benar 92% soal. Di salah satu versi rekaman, dia menumpahkan secangkir kopi ke bajunya. Hasilnya, pendengar justru lebih menyukai peserta pintar yang ceroboh itu. Tapi pada peserta yang kemampuannya biasa saja, kesalahan yang sama malah membuatnya kurang disukai.

Fenomena ini disebut pratfall effect. Riset lanjutan menunjukkan efeknya tidak selalu sama untuk semua orang dan situasi, tapi pesannya jelas: kamu nggak harus tampil sempurna supaya disukai.

💡 Tips:
1. Tetap lakukan yang terbaik, karena efek ini muncul saat orang melihat kemampuanmu.
2. Kalau salah kecil, akui saja tanpa panik.
3. Tertawakan bareng. Kesalahan kecil sering bikin suasana lebih cair.

Kamu pernah salah tingkah paling malu di mana? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #pratfalleffect #percayadiri #faktapsikologi #sosialisasi #selflove"""

# ---------- karakter ----------
BIMA = Person(SKIN[2], HAIR[0], "short", SKY, pants="#2F3A5A")                      # tokoh utama
SARI = Person(SKIN[1], HAIR[1], "hijab", PEACH, pants="#3A3F6B", hijab=MINT)        # teman
CROWD = [Person(SKIN[0], HAIR[1], "long", MINT), Person(SKIN[3], HAIR[0], "curly", PEACH),
         Person(SKIN[1], HAIR[2], "hijab", LILAC, hijab=PINK), Person(SKIN[2], HAIR[3], "spiky", CORAL)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def cup(ctx, x, y, s, tilt=0.0, a=1.0):
    """cangkir kopi; (x,y) = pusat cangkir, tilt dalam radian."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.set_line_width(0.08)
    ctx.arc(0.62, 0.0, 0.25, -math.pi / 2, math.pi / 2)  # gagang
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.14); ctx.stroke()
    ctx.arc(0.62, 0.0, 0.25, -math.pi / 2, math.pi / 2)
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.move_to(-0.6, -0.5); ctx.line_to(0.6, -0.5); ctx.line_to(0.48, 0.5); ctx.line_to(-0.48, 0.5); ctx.close_path()
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.rectangle(-0.56, -0.2, 1.1, 0.2); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.save(); ctx.translate(0, -0.5); ctx.scale(0.6, 0.12); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#7A4A2A", a)); ctx.fill()
    ctx.restore()

def splash(ctx, x, y, s, k, a=1.0):
    """tumpahan kopi melayang (k = 0..1 progres)."""
    col = hexc("#8B5A3C", a)
    for j in range(6):
        ang = -2.4 + j * 0.35
        r = s * (0.4 + 1.1 * k)
        cx = x + r * math.cos(ang); cy = y + r * math.sin(ang) + 120 * k * k
        ctx.arc(cx, cy, s * (0.16 - 0.015 * j), 0, 2 * math.pi)
        ctx.set_source_rgba(*col); ctx.fill()

def puddle(ctx, x, y, w, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.22); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#8B5A3C", a * 0.9)); ctx.fill()

def cassette(ctx, x, y, s, gt, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -1.2, -0.75, 2.4, 1.5, 0.15); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.07); ctx.stroke()
    rounded_rect(ctx, -0.85, -0.45, 1.7, 0.6, 0.1); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 0.42, -0.15); ctx.rotate(gt * 4)
        ctx.arc(0, 0, 0.18, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
        for q in range(3):
            ctx.rotate(2 * math.pi / 3); ctx.rectangle(-0.03, 0.04, 0.06, 0.1)
            ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
        ctx.restore()
    ctx.move_to(-0.6, 0.75); ctx.line_to(-0.45, 0.35); ctx.line_to(0.45, 0.35); ctx.line_to(0.6, 0.75)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.stroke()
    ctx.restore()

def notes(ctx, x, y, gt, a=1.0):
    for k in range(3):
        ph = (gt * 0.6 + k / 3) % 1
        nx = x + 60 * k - 60 + 20 * math.sin(gt * 3 + k); ny = y - 160 * ph
        aa = a * (1 - ph)
        ctx.arc(nx, ny, 13, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, aa)); ctx.fill()
        ctx.rectangle(nx + 9, ny - 50, 6, 50); ctx.fill()

def arrow(ctx, x, y, s, up=True, col=MINT, a=1.0):
    d = -1 if up else 1
    ctx.move_to(x, y + d * s); ctx.line_to(x + s * 0.7, y); ctx.line_to(x + s * 0.28, y)
    ctx.line_to(x + s * 0.28, y - d * s); ctx.line_to(x - s * 0.28, y - d * s); ctx.line_to(x - s * 0.28, y)
    ctx.line_to(x - s * 0.7, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(4); ctx.stroke()

def hook_scene(ctx, gt):
    """Bima baru menumpahkan kopi di depan teman-teman, wajah merah malu."""
    for k, p in enumerate(CROWD):
        x = (140, 330, 750, 940)[k]
        draw_bust(ctx, p, x, 1230, 46, gt, "shock", phase=k * 1.3)
    shadow(ctx, 540, 1185, 115, 0.3)
    puddle(ctx, 680, 1190, 95)
    draw_person(ctx, BIMA, 540, 1180, 66, gt, "blush", ("cover", "point"), look=0.2)
    cup(ctx, 770, 800 + 8 * math.sin(gt * 4), 95, tilt=1.9)
    splash(ctx, 770, 780, 85, 0.55 + 0.1 * math.sin(gt * 4))
    text_bubble(ctx, 560, 470, "Duh, malu banget...", size=44, thought=True, tail=-1)
    sweat(ctx, 640, 690 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, BIMA, 540, 1180, 66, gt, "happy" if t > B2 else "worried", ("chest", "down"), look=0.0)
    pos = [(180, 640), (900, 640), (200, 950), (880, 950)]
    for k, (x, y) in enumerate(pos):
        q = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35))) if t >= B2 else 0
        if q > 0.02:
            heart(ctx, x, y + 10 * math.sin(gt * 3 + k), 44 * q + 0.1, (PINK, CORAL, PEACH, PINK)[k], min(1, q))
    q = min(1, ease_back(prog(t, 0.05, 0.4)))
    cup(ctx, 540, 540 + 6 * math.sin(gt * 3), 105 * q + 0.1, tilt=0.0, a=min(1, q))

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "ARONSON DKK., 1966", LILAC, p)
    q = min(1, ease_back(prog(t, 0.1, 0.45)))
    cassette(ctx, 300, 700, 110 * q + 0.1, gt, min(1, q))
    notes(ctx, 300, 580, gt, min(1, q))
    shadow(ctx, 760, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 760, 1180, 60, gt, "calm", ("think", "down"), look=-0.6)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        set_font(ctx, int(120 * q2) + 1); s = "92%"; e = ctx.text_extents(s)
        ctx.set_source_rgba(*hexc(YELLOW, min(1, q2))); ctx.move_to(300 - e.x_advance / 2, 1010); ctx.show_text(s)
        for k in range(3):
            star4(ctx, 150 + 150 * k, 1080 + 8 * math.sin(gt * 3 + k), 18 * q2, min(1, q2), YELLOW, gt)

def s4(ctx, t, gt):
    # kiri: peserta pintar + tumpah kopi -> hati naik; kanan: peserta biasa -> panah turun
    a_r = 1.0 if t >= B2 else 0.35
    draw_bust(ctx, BIMA, 290, 1100, 80, gt, "blush", phase=0.0)
    cup(ctx, 440, 730, 70, tilt=1.9)
    splash(ctx, 440, 715, 60, 0.6 + 0.1 * math.sin(gt * 4))
    label_pill(ctx, 290, 470, "PINTAR", MINT, 1.0, size=38)
    q = min(1, ease_back(prog(t, 0.6, 1.0)))
    for k in range(3):
        heart(ctx, 160 + 130 * k, 590 - 20 * math.sin(gt * 3 + k), 34 * q + 0.1, PINK, min(1, q))
    other = Person(SKIN[0], HAIR[3], "curly", PEACH)
    draw_bust(ctx, other, 790, 1100, 80, gt, "sad" if t >= B2 else "neutral", phase=1.0, a=a_r)
    label_pill(ctx, 790, 470, "BIASA", PEACH, a_r, size=38)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2 + 0.1, B2 + 0.45)))
        arrow(ctx, 790, 640 + 6 * math.sin(gt * 3), 60 * q2 + 0.1, up=False, col=CORAL, a=min(1, q2))
    # garis pemisah
    ctx.rectangle(538, 520, 4, 620); ctx.set_source_rgba(*hexc(WHITE, 0.25)); ctx.fill()

def s5(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.3)))
    label_pill(ctx, 540, 430, "PRATFALL EFFECT", PEACH, p, size=40)
    for k, pp in enumerate(CROWD[:2]):
        x = (200, 880)[k]
        draw_bust(ctx, pp, x, 1180, 48, gt, "happy", phase=k * 1.7)
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, BIMA, 540, 1180, 64, gt, "happy" if t >= B2 else "blush", ("chest", "down"), look=0.0)
    if t >= B2:
        for k in range(4):
            c = min(1, ease_back(prog(t, B2 + 0.08 * k, B2 + 0.08 * k + 0.35)))
            x = (230, 400, 680, 850)[k]
            heart(ctx, x, 640 - 15 * math.sin(gt * 3 + k), 32 * c + 0.1, (PINK, CORAL, PINK, PEACH)[k], min(1, c))

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, BIMA, 330, 1180, 62, gt, "happy", ("chest" if t < B2 else "wave", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t >= B2 else 0.0)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, SARI, 790, 1180, 60, gt, "happy" if t >= B2 else "calm", ("down", "down"), look=-0.5)
    if t < B2:
        q = min(1, ease_back(prog(t, 0.05, 0.4)))
        star4(ctx, 330, 560 + 8 * math.sin(gt * 3), 40 * q + 0.1, min(1, q), YELLOW, gt)
        label_pill(ctx, 330, 470, "Usaha terbaik", MINT, min(1, q), size=36)
    else:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        text_bubble(ctx, 480, 480, "Ups, maaf ya, hehe!", size=42, a=min(1, q2), tail=-1)
        for k in range(3):
            star4(ctx, 560 + 70 * k, 650 + 12 * math.sin(gt * 4 + k), 18 * q2, min(1, q2), YELLOW, gt)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
