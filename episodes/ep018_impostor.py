"""Episode 018 — Impostor phenomenon: berhasil tapi merasa cuma beruntung & takut "ketahuan".
Sumber (dicek 9 Des 2026):
(1) Bravata dkk. (2020), J Gen Intern Med 35(4):1252-1275, "Prevalence, Predictors, and Treatment of Impostor
    Syndrome: a Systematic Review" (PMC7174434). "62 studies of 14,161 participants"; "Prevalence rates ... varied
    widely from 9 to 82% largely depending on the screening tool and cutoff used"; "often comorbid with depression and
    anxiety and is associated with impaired job performance, job satisfaction, and burnout"; "Impostor syndrome is not
    a recognized psychiatric disorder" (tidak ada di DSM maupun ICD-10). "Clance originally identified the syndrome
    among high-achieving professional women."
(2) APA Monitor on Psychology, Juni 2021, "How to overcome impostor phenomenon" (Abramson): istilah "impostor
    phenomenon" dicetuskan Pauline Rose Clance & Suzanne Imes (1978); "Up to 82% of people face feelings of impostor
    phenomenon" (mengutip Bravata 2020); takut "ketahuan" (found out); Clance: "isn't a clinical diagnosis".
    Tips: "Share your feelings", "Celebrate your successes" (simpan email/pesan pujian), self-compassion.
Narasi hanya memakai: 1978 Clance & Imes, perempuan berprestasi, 62 studi, 9-82% tergantung alat ukur,
bukan diagnosis, sering muncul bersama cemas & berkaitan dengan burnout, 2 tips APA.
"""
from ke_lib import *

TITLE = "Berhasil, Tapi Merasa Cuma Beruntung?"
YT_TITLE = "Impostor Syndrome: Berhasil Tapi Merasa Cuma Beruntung? #shorts"
SLUG = "018-impostor-syndrome"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Pernah berhasil, tapi ngerasa cuma beruntung, dan takut ketahuan?",
 "Tenang, perasaan ini umum banget, bahkan pada orang yang berprestasi.",
 "Tahun sembilan belas tujuh puluh delapan, psikolog Clance dan Imes menemukannya pada perempuan berprestasi tinggi.",
 "Tinjauan enam puluh dua studi: sembilan sampai delapan puluh dua persen orang mengalaminya, tergantung alat ukurnya.",
 "Namanya impostor phenomenon. Bukan diagnosis, tapi sering muncul bersama rasa cemas, dan berkaitan dengan burnout.",
 "Coba ceritakan ke orang yang kamu percaya, dan simpan pesan pujian sebagai bukti usahamu.",
 "Kirim ke teman yang suka merendah, dan follow kawan emosi. Jadi, pernah berhasil,",
]
RATE = "+15%"
MIN_DUR = [3.4, 3.4, 5.6, 6.0, 6.2, 5.2, 4.8]
SEND_CTA = "Kirim ke teman yang suka merendah!"

TEXTS = [
 [(0, ["*Berhasil*, tapi merasa", "cuma *beruntung*?"])],
 [(0, ["Perasaan ini *umum*,"]), (0.4, ["bahkan pada orang", "yang *berprestasi*"])],
 [(0, ["Clance & Imes, *1978*"]), (0.4, ["ditemukan pada perempuan", "*berprestasi* *tinggi*"])],
 [(0, ["Tinjauan *62* *studi*:"]), (0.35, ["*9–82%* orang mengalaminya", "(tergantung alat ukur)"])],
 [(0, ["*Impostor* *phenomenon*"]), (0.35, ["bukan diagnosis, tapi", "berkaitan dg *cemas* & *burnout*"])],
 [(0, ["*Cerita* ke orang", "yang kamu percaya"]), (0.5, ["*Simpan* pesan pujian", "sebagai bukti usahamu"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, pernah berhasil..."])],
]
B2 = 0.0

CAPTION = """Pernah berhasil, tapi ngerasa cuma beruntung dan takut suatu hari "ketahuan" nggak sehebat itu? 😶

Perasaan ini punya nama: impostor phenomenon (sering disebut impostor syndrome). Istilahnya dicetuskan psikolog Pauline Clance dan Suzanne Imes pada 1978, yang awalnya mengamatinya pada perempuan berprestasi tinggi.

Tinjauan sistematis Bravata dkk. (2020, Journal of General Internal Medicine) terhadap 62 studi menemukan angka kejadiannya sangat beragam, 9 sampai 82%, tergantung alat ukur yang dipakai. Ini BUKAN diagnosis gangguan mental, tapi sering muncul bersama rasa cemas dan depresi, serta berkaitan dengan burnout (APA Monitor on Psychology, 2021).

💡 Tips dari APA:
1. Ceritakan perasaanmu ke orang yang kamu percaya. Sering kali mereka juga pernah merasakannya.
2. Simpan pesan atau email pujian, lalu baca lagi saat ragu pada dirimu.
3. Rayakan keberhasilan kecil, dan perlakukan dirimu dengan baik saat gagal.

Kalau perasaan ini berlangsung lama dan mengganggu keseharianmu, jangan ragu ngobrol dengan psikolog atau layanan kesehatan terdekat.

Kamu pernah ngerasa jadi "penipu" padahal sudah berusaha keras? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #impostorsyndrome #percayadiri #selflove #faktapsikologi #karier"""

# ---------- karakter ----------
DITA = Person(SKIN[1], HAIR[0], "hijab", CORAL, pants="#2F3A5A", hijab=LILAC)   # tokoh utama
RAKA = Person(SKIN[2], HAIR[2], "curly", MINT, pants="#3A3F6B")                    # teman
CROWD = [Person(SKIN[0], HAIR[1], "short", SKY), Person(SKIN[3], HAIR[0], "long", PEACH),
         Person(SKIN[2], HAIR[3], "bun", MINT), Person(SKIN[1], HAIR[2], "spiky", LILAC)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def trophy(ctx, x, y, s, a=1.0):
    """piala sederhana, (x,y) = pusat mangkuk."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(0.08)
    for sx in (-1, 1):  # gagang
        ctx.arc(sx * 0.55, -0.1, 0.25, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.12); ctx.stroke()
        ctx.arc(sx * 0.55, -0.1, 0.25, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(0.07); ctx.stroke()
    ctx.move_to(-0.6, -0.5); ctx.line_to(0.6, -0.5); ctx.curve_to(0.6, 0.3, 0.3, 0.45, 0, 0.45)
    ctx.curve_to(-0.3, 0.45, -0.6, 0.3, -0.6, -0.5); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.06); ctx.stroke()
    ctx.rectangle(-0.08, 0.45, 0.16, 0.3); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    rounded_rect(ctx, -0.35, 0.72, 0.7, 0.2, 0.05); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.stroke()
    star4(ctx, 0, -0.05, 0.18, a, WHITE)
    ctx.restore()

def mask(ctx, x, y, s, a=1.0):
    """topeng pesta (simbol merasa 'menyamar')."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-1, -0.3); ctx.curve_to(-0.5, -0.55, 0.5, -0.55, 1, -0.3)
    ctx.curve_to(1.05, 0.3, 0.6, 0.5, 0.2, 0.25); ctx.curve_to(0.1, 0.15, -0.1, 0.15, -0.2, 0.25)
    ctx.curve_to(-0.6, 0.5, -1.05, 0.3, -1, -0.3); ctx.close_path()
    ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.07); ctx.stroke()
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 0.48, -0.03); ctx.scale(0.28, 0.17)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    ctx.restore()

def cloud(ctx, x, y, s, a=1.0, col="#8E86A8"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for cx, cy, r in ((-0.6, 0.1, 0.45), (0, -0.2, 0.6), (0.6, 0.1, 0.45), (0, 0.25, 0.45)):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.new_sub_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill(); ctx.restore()

def envelope(ctx, x, y, s, a=1.0, col=WHITE):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -1, -0.65, 2, 1.3, 0.12); ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(0.08); ctx.stroke()
    ctx.move_to(-1, -0.6); ctx.line_to(0, 0.1); ctx.line_to(1, -0.6); ctx.stroke()
    ctx.restore()
    heart(ctx, x, y + s * 0.25, s * 0.3, PINK, a)

def hook_scene(ctx, gt):
    """Dita memegang piala, teman-teman bertepuk, tapi pikirannya: 'Cuma beruntung...'."""
    for k, p in enumerate(CROWD):
        x = (140, 330, 750, 940)[k]
        draw_bust(ctx, p, x, 1230, 46, gt, "happy", phase=k * 1.3)
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, DITA, 540, 1180, 66, gt, "worried", ("up", "down"), look=0.0)
    trophy(ctx, 380, 640 + 6 * math.sin(gt * 3), 75)
    text_bubble(ctx, 600, 470, "Aku cuma beruntung...", size=42, thought=True, tail=-1)
    sweat(ctx, 640, 700 + 6 * math.sin(gt * 3), 16, 0.9)
    for k in range(4):
        star4(ctx, 180 + k * 240, 900 + 15 * math.sin(gt * 3 + k), 16, 0.9, YELLOW, gt)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, DITA, 540, 1180, 66, gt, "calm" if t > 0.4 else "worried", ("chest", "down"), look=0.0)
    pos = [(170, 560), (910, 560), (200, 900), (880, 900)]
    for k, (p, (x, y)) in enumerate(zip(CROWD, pos)):
        q = min(1, ease_back(prog(t, 0.1 + 0.12 * k, 0.4 + 0.12 * k)))
        if q > 0.02:
            draw_bust(ctx, p, x, y + 120, 34 * q, gt, "worried", phase=k, a=min(1, q))
            text_bubble(ctx, x, y - 140, "Beruntung?", size=30, a=min(1, q), thought=True, tail=0)
    if t > 0.45:
        q = min(1, ease_back(prog(t, 0.45, 0.8)))
        heart(ctx, 540, 520 + 10 * math.sin(gt * 3), 40 * q + 0.1, PINK, q)

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "CLANCE & IMES, 1978", LILAC, p)
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, DITA, 540, 1180, 62, gt, "worried", ("hip", "down"), look=0.0)
    if t >= B2:
        for k in range(3):
            q = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35)))
            x = [230, 850, 850][k]; y = [700, 640, 900][k]
            trophy(ctx, x, y + 6 * math.sin(gt * 3 + k), 50 * q + 0.1, min(1, q))
        q = min(1, ease_back(prog(t, B2 + 0.3, B2 + 0.6)))
        star4(ctx, 230, 920, 24 * q, q, YELLOW, gt)

def s4(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.3)))
    label_pill(ctx, 540, 430, "TINJAUAN 62 STUDI", LILAC, p)
    # batang rentang 9% .. 82%
    x0, x1, y = 160, 920, 640
    rounded_rect(ctx, x0, y - 22, x1 - x0, 44, 22); ctx.set_source_rgba(*hexc(WHITE, 0.25)); ctx.fill()
    if t >= B2:
        q = prog(t, B2, B2 + 0.4)
        a0 = x0 + (x1 - x0) * 0.09; a1 = a0 + ((x0 + (x1 - x0) * 0.82) - a0) * q
        rounded_rect(ctx, a0, y - 22, max(44, a1 - a0), 44, 22); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
        set_font(ctx, 46); ctx.set_source_rgb(*hexc(WHITE)[:3])
        ctx.move_to(a0 - 40, y - 50); ctx.show_text("9%")
        if q > 0.95:
            ctx.move_to(a1 - 60, y - 50); ctx.show_text("82%")
    shadow(ctx, 540, 1185, 100, 0.3)
    draw_person(ctx, DITA, 540, 1180, 52, gt, "shock" if t >= B2 else "neutral", ("down", "down"), look=0.0)
    cols = [MINT, SKY, PEACH, PINK, LILAC, YELLOW]
    for k in range(8):
        c = min(1, ease_back(prog(t, 0.1 + 0.05 * k, 0.4 + 0.05 * k)))
        x = (150 + (k % 4) * 80) if k < 4 else (690 + (k % 4) * 80)
        people_icon(ctx, x, 830 + 4 * math.sin(gt * 3 + k), 26 * max(c, 0.01), cols[k % 6], c)

def s5(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.3)))
    label_pill(ctx, 540, 430, "IMPOSTOR PHENOMENON", PEACH, p, size=38)
    shadow(ctx, 540, 1185, 115, 0.3)
    draw_person(ctx, DITA, 540, 1180, 64, gt, "worried", ("think", "down"), look=0.0)
    q = min(1, ease_back(prog(t, 0.05, 0.35)))
    mask(ctx, 540, 600 + 6 * math.sin(gt * 3), 90 * q + 0.1, q)
    if t >= B2:
        for k, (s, x) in enumerate((("cemas", 220), ("burnout", 860))):
            c = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35)))
            cloud(ctx, x, 820 + 6 * math.sin(gt * 2 + k), 100 * c + 0.1, c)
            set_font(ctx, 34); e = ctx.text_extents(s)
            ctx.set_source_rgba(*hexc(WHITE, c)); ctx.move_to(x - e.x_advance / 2, 838); ctx.show_text(s)

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 105, 0.3)
    draw_person(ctx, DITA, 330, 1180, 62, gt, "happy" if t >= B2 else "calm", ("chest", "down"), look=0.5,
                talk=0.3 + 0.3 * math.sin(gt * 8) if t < B2 else 0.0)
    shadow(ctx, 790, 1185, 105, 0.3)
    draw_person(ctx, RAKA, 790, 1180, 60, gt, "calm", ("think", "down"), look=-0.5)
    q = min(1, ease_back(prog(t, 0.05, 0.35)))
    text_bubble(ctx, 560, 470, "Aku ngerasa nggak pantas...", size=36, a=q, tail=-1)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        envelope(ctx, 540, 610 + 8 * math.sin(gt * 3), 70 * q2 + 0.1, q2)
        label_pill(ctx, 530, 715, "Pujian & bukti usaha", MINT, q2, size=34)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
