"""Episode 011 — Negativity bias: satu kritik terasa lebih kuat dari banyak pujian.
Sumber utama: Baumeister, R. F., Bratslavsky, E., Finkenauer, C., & Vohs, K. D. (2001). "Bad Is Stronger Than Good."
Review of General Psychology 5(4):323-370 (APA). Abstrak: "The greater power of bad events over good ones is found in
everyday events"; "Bad emotions, bad parents, and bad feedback have more impact than good ones"; "Hardly any
exceptions (indicating greater power of good) can be found." -> narasi: hal buruk "hampir selalu" terasa lebih kuat,
termasuk kritik dibanding pujian (bad feedback vs good feedback).
Dicek di: (2) Rozin, P. & Royzman, E. B. (2001). "Negativity Bias, Negativity Dominance, and Contagion." Personality
and Social Psychology Review 5(4):296-320 -> nama efek "negativity bias"; (3) Greater Good Magazine (UC Berkeley,
13 Jan 2020), wawancara Baumeister & Tierney: "people will walk out of the evaluation focusing on that criticism";
tips "keeping a gratitude diary" / "thinking about the good things in your life"; (4) Psychology Today, Baumeister
(Jun 2023) "Bad is still much stronger than good".
Catatan: tidak memakai angka rasio (2-4x) karena hanya disebut lisan; tidak mengulang rasio 5:1 (ep007).
"""
from ke_lib import *

TITLE = "Banyak Pujian, Tapi Satu Kritik Kepikiran Terus?"
YT_TITLE = "Negativity Bias: Kenapa Kritik Lebih Nempel dari Pujian #shorts"
SLUG = "011-negativity-bias"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Dapet banyak pujian, tapi satu kritik, malah kepikiran terus?",
 "Tenang, kamu nggak sendirian.",
 "Tahun 2001, Baumeister dan timnya, mengulas banyak riset psikologi.",
 "Hasilnya, hal buruk hampir selalu terasa lebih kuat dari hal baik. Termasuk kritik, dibanding pujian.",
 "Namanya negativity bias. Otak kita lebih peka, ke hal negatif.",
 "Jadi, tiap malam, coba tulis hal baik hari ini. Biar pujian juga dapat tempat.",
 "Kirim ke teman yang suka overthinking, dan follow kawan emosi. Nah, dapet banyak pujian, tapi satu kritik,",
]
RATE = "+15%"
MIN_DUR = [3.8, 2.2, 4.4, 6.2, 4.2, 4.8, 4.6]
SEND_CTA = "Kirim ke teman yang overthinking!"

TEXTS = [
 [(0, ["Banyak *pujian*, tapi", "satu *kritik* kepikiran?"])],
 [(0, ["Tenang..."]), (0.3, ["kamu *nggak*", "*sendirian*"])],
 [(0, ["Riset *2001*", "*Baumeister* dkk."]), (0.45, ["mengulas *banyak*", "riset psikologi"])],
 [(0, ["Hal *buruk* terasa *lebih*", "*kuat* dari hal baik"]), (0.55, ["termasuk *kritik*", "dibanding *pujian*"])],
 [(0, ["Namanya *negativity* *bias*"]), (0.4, ["otak lebih *peka*", "ke hal *negatif*"])],
 [(0, ["Tiap malam, *tulis*", "*hal* *baik* hari ini"]), (0.45, ["biar *pujian* juga", "dapat *tempat*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, banyak *pujian...*"])],
]
B2 = 0.0

CAPTION = """Dapet banyak pujian, tapi satu kritik malah kepikiran sampai mau tidur? 😩

Tenang, kamu nggak sendirian. Tahun 2001, psikolog Roy Baumeister dan timnya menerbitkan ulasan besar berjudul "Bad Is Stronger Than Good" di jurnal Review of General Psychology. Setelah mengulas banyak riset, kesimpulannya: hal buruk hampir selalu berdampak lebih kuat daripada hal baik, termasuk umpan balik negatif dibanding yang positif. Di tahun yang sama, psikolog Paul Rozin dan Edward Royzman membahas kecenderungan ini dengan nama negativity bias.

Jadi wajar kalau satu kritik terasa lebih "nempel" daripada sepuluh pujian. Bukan berarti pujiannya nggak penting, otak kita aja yang lebih peka ke hal negatif.

💡 Tips: tiap malam, tulis beberapa hal baik yang terjadi hari ini, termasuk pujian yang kamu terima. Kebiasaan seperti jurnal syukur ini membantu pikiran kita memberi tempat juga untuk hal-hal baik.

Pujian apa yang pernah kamu dapat tapi hampir kamu lupakan? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #negativitybias #overthinking #selflove #faktapsikologi #jurnalsyukur"""

# ---------- karakter ----------
SARI = Person(SKIN[2], HAIR[0], "hijab", CORAL, pants="#2F3A5A", hijab=MINT)       # tokoh utama
BIMA = Person(SKIN[1], HAIR[1], "short", SKY, pants="#3A3F6B")
NARA = Person(SKIN[0], HAIR[3], "long", LILAC, pants="#3B3355")
DODI = Person(SKIN[3], HAIR[2], "curly", PEACH, pants="#2F3A5A")
RINA = Person(SKIN[1], HAIR[0], "bun", MINT, pants="#2F3A5A")


def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

PRAISE = [("Keren!", 200, 520), ("Mantap!", 180, 700), ("Rapi!", 250, 870), ("Hebat!", 900, 880)]

def praise_scene(ctx, gt, mood="worried", worry=True, fade=0.55):
    """pujian kecil-kecil di sekeliling, satu kritik besar di balon pikiran Sari."""
    for k, (txt, x, y) in enumerate(PRAISE):
        text_bubble(ctx, x, y + 6 * math.sin(gt * 2 + k), txt, a=fade, size=36, col=MINT, tail=0)
    shadow(ctx, 560, 1185, 110, 0.3)
    draw_person(ctx, SARI, 560, 1180, 64, gt, mood, ("think", "down") if worry else ("chest", "down"), look=0.2)
    if worry:
        pulse = 1 + 0.04 * math.sin(gt * 5)
        ctx.save(); ctx.translate(640, 560); ctx.scale(pulse, pulse)
        text_bubble(ctx, 0, 0, "Kurang rapi...", size=54, col=CORAL, tcol=WHITE, tail=-0.6, thought=True)
        ctx.restore()
        sweat(ctx, 700, 760 + 8 * ((gt * 1.5) % 1), 16, 0.9)

def scale_beam(ctx, t, gt, left_lbl, right_lbl, left_col, right_col, tilt):
    """timbangan: kiri (buruk) turun, kanan (baik) naik."""
    cx, cy = 540, 700
    ctx.set_source_rgba(*hexc(WHITE, 0.9)); rounded_rect(ctx, cx - 12, cy, 24, 400, 10); ctx.fill()
    rounded_rect(ctx, cx - 140, cy + 390, 280, 36, 18); ctx.fill()
    ang = -0.32 * tilt + 0.02 * math.sin(gt * 3)
    L = 340
    lx, ly = cx - L * math.cos(ang), cy - L * math.sin(ang)
    rx, ry = cx + L * math.cos(ang), cy + L * math.sin(ang)
    ctx.set_line_width(18); ctx.set_line_cap(1); ctx.move_to(lx, ly); ctx.line_to(rx, ry); ctx.stroke()
    ctx.arc(cx, cy, 26, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    for (px, py, lbl, col) in ((lx, ly, left_lbl, left_col), (rx, ry, right_lbl, right_col)):
        ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.set_line_width(5)
        ctx.move_to(px, py); ctx.line_to(px - 110, py + 150); ctx.move_to(px, py); ctx.line_to(px + 110, py + 150)
        ctx.stroke()
        ctx.save(); ctx.translate(px, py + 150); ctx.scale(1, 0.32)
        ctx.arc(0, 0, 140, 0, math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        label_pill(ctx, px, py + 105, lbl, col, size=40)

def notebook(ctx, x, y, a, checks):
    rounded_rect(ctx, x - 190, y - 230, 380, 460, 24); ctx.set_source_rgba(*hexc("#FFF7E6", a)); ctx.fill()
    ctx.set_source_rgba(*hexc(CORAL, a)); rounded_rect(ctx, x - 190, y - 230, 40, 460, 14); ctx.fill()
    for k in range(4):
        yy = y - 140 + k * 100
        ctx.set_source_rgba(*hexc(LILAC, a * 0.7)); ctx.set_line_width(4)
        ctx.move_to(x - 80, yy + 20); ctx.line_to(x + 160, yy + 20); ctx.stroke()
        q = max(0.0, min(1.0, checks - k))
        if q > 0:
            heart(ctx, x - 110, yy, 22 * ease_back(q), PINK, a)
            ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(7)
            ctx.move_to(x - 70, yy); ctx.line_to(x - 70 + 220 * q, yy); ctx.stroke()

def moon(ctx, x, y, r, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFF3C4", a)); ctx.fill()
    ctx.arc(x + r * 0.45, y - r * 0.25, r * 0.85, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM2, a)); ctx.fill()

# ---------- adegan ----------
def s1(ctx, t, gt):
    praise_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    if t < B2:
        praise_scene(ctx, gt)
        return
    p = ease_back(prog(t, B2, B2 + 0.4))
    for k, (x, who) in enumerate(((190, BIMA), (400, NARA), (680, DODI), (890, RINA))):
        y = 760 + (40 if k % 2 else 0)
        draw_bust(ctx, who, x, y, 34 * min(1, p) + 0.1, gt, "worried", look=0.0, phase=k * 0.7)
        bubble(ctx, x, y - 230, 90 * min(1, p) + 1, 70, tail=(0, 1), col=CORAL, thought=True, a=min(1, p))
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, SARI, 540, 1180, 50, gt, "calm", ("chest", "down"), look=0.0)
    for k, (dx, dy) in enumerate(((-200, -20), (200, -20))):
        star4(ctx, 540 + dx, 900 + dy + 8 * math.sin(gt * 3 + k), 24 * min(1, p), 0.95, YELLOW, gt)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    rounded_rect(ctx, 100, 470, 880 * p + 1, 680, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9)); ctx.fill()
    label_pill(ctx, 540, 470, "RISET 2001 · BAUMEISTER dkk.", LILAC, min(1, p), size=36)
    # tumpukan makalah riset
    for k in range(6):
        q = ease_back(prog(t, 0.2 + 0.18 * k, 0.5 + 0.18 * k))
        if q <= 0: continue
        x = 330 + (k % 2) * 30; y = 1040 - k * 62
        rounded_rect(ctx, x - 150, y - 46 * min(1, q), 300, 54, 10)
        ctx.set_source_rgba(*hexc([WHITE, "#FFF7E6"][k % 2])); ctx.fill()
        ctx.set_source_rgba(*hexc(LILAC)); ctx.set_line_width(4)
        ctx.move_to(x - 110, y - 20); ctx.line_to(x + 110, y - 20); ctx.stroke()
    shadow(ctx, 760, 1125, 90, 0.3)
    draw_person(ctx, SARI, 760, 1120, 54, gt, "neutral" if t < B2 else "shock", ("point", "down"), look=-0.5)

def s4(ctx, t, gt):
    if t < B2:
        tilt = ease_out(prog(t, 0.3, 1.3))
        scale_beam(ctx, t, gt, "BURUK", "BAIK", CORAL, MINT, tilt)
    else:
        scale_beam(ctx, t, gt, "1 KRITIK", "PUJIAN", CORAL, MINT, 1.0)
        p = ease_back(prog(t, B2, B2 + 0.5))
        for k in range(4):
            heart(ctx, 760 + (k - 1.5) * 70, 560 - 10 * math.sin(gt * 3 + k), 20 * min(1, p), PINK)

def s5(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 450, "NEGATIVITY BIAS", YELLOW, min(1, p), size=52)
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, SARI, 540, 1180, 62, gt, "shock" if t >= B2 else "worried", ("think", "down"), look=0.0)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        # radar otak: tanda seru merah berdenyut, hati hijau redup
        r = 70 * min(1, q) * (1 + 0.08 * math.sin(gt * 8))
        ctx.arc(330, 640, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
        set_font(ctx, int(90 * min(1, q)) + 1); e = ctx.text_extents("!")
        ctx.set_source_rgba(*hexc(WHITE)); ctx.move_to(330 - e.x_advance / 2, 640 + 32 * min(1, q)); ctx.show_text("!")
        heart(ctx, 760, 640, 40 * min(1, q), MINT, 0.45)

def s6(ctx, t, gt):
    moon(ctx, 880, 520, 60)
    for k in range(3):
        star4(ctx, 180 + k * 260, 500 + 40 * (k % 2), 14, 0.6 + 0.3 * math.sin(gt * 2 + k), WHITE, gt)
    p = ease_back(prog(t, 0.0, 0.4))
    notebook(ctx, 330, 860, min(1, p), (t - 0.3) * 1.4)
    shadow(ctx, 760, 1185, 100, 0.3)
    after = t >= B2
    draw_person(ctx, SARI, 760, 1180, 58, gt, "happy" if after else "calm",
                ("up", "up") if after else ("point", "down"), look=-0.5)
    if after:
        q = ease_back(prog(t, B2, B2 + 0.4))
        for k in range(4):
            heart(ctx, 620 + k * 90, 640 - 30 * ((gt + k * 0.3) % 1) * 3, 22 * min(1, q), PINK)

def s7(ctx, t, gt):
    praise_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
