"""Episode 005 — Mere-exposure effect: makin sering ketemu, makin suka.
Sumber utama: Moreland & Beach (1992), "Exposure effects in the classroom", Journal of Experimental Social
Psychology 28. Empat perempuan (konfederat) hadir di kuliah 0, 5, 10, atau 15 kali selama satu semester, tanpa
berinteraksi dengan mahasiswa; di akhir semester, yang paling sering hadir dinilai paling menarik/disukai.
Dicek di: Reis, Maniaci, Caprariello, Eastwick & Finkel (2011, JPSP) — "four female confederates ... zero, five,
10, or 15 times ... did not interact ... The more often she had been seen ... the more she was liked";
Simply Psychology "Mere Exposure Effect" (0/5/10/15 sesi, tanpa bicara; yang 15 kali dinilai paling menarik).
Konsep: Zajonc (1968); meta-analisis Bornstein (1989) ±200 eksperimen, efek kuat (Wikipedia: 208 eksperimen;
Simply Psychology: ±200). Batasan: tidak berlaku bila kesan awal negatif; paparan berlebihan bisa menurunkan suka.
"""
from ke_lib import *

TITLE = "Kenapa Makin Sering Ketemu Makin Suka?"
YT_TITLE = "Makin Sering Ketemu Makin Suka? Mere Exposure Effect #shorts"
SLUG = "005-mere-exposure-effect"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Awalnya biasa aja, tapi makin sering ketemu, kok jadi makin suka?",
 "Itu bukan kebetulan, ada penjelasan psikologinya.",
 "Peneliti meminta empat perempuan hadir di kelas, nol sampai lima belas kali, tanpa ngobrol sama siapa pun.",
 "Di akhir semester, yang paling sering muncul, dinilai paling menarik dan disukai!",
 "Namanya mere exposure effect. Yang makin familiar, terasa makin nyaman.",
 "Mau lebih akrab? Hadir rutin dan sapa singkat. Tapi jangan maksa, ya.",
 "Kirim ke teman yang susah akrab, dan follow kawan emosi. Nah, pernah nggak,",
]
RATE = "+15%"
MIN_DUR = [3.8, 3.0, 5.2, 4.4, 4.4, 4.6, 4.4]
SEND_CTA = "Kirim ke teman yang susah akrab!"

TEXTS = [
 [(0, ["Makin sering ketemu,", "kok makin *suka?*"]), (0.55, ["padahal awalnya", "*biasa* *aja...*"])],
 [(0, ["Bukan *kebetulan*"]), (0.4, ["ada penjelasan", "*psikologinya!*"])],
 [(0, ["Eksperimen di *kelas:*", "hadir *0* s.d. *15* *kali*"]), (0.62, ["*tanpa* *ngobrol*", "sama siapa pun"])],
 [(0, ["Yang paling *sering*", "*muncul...*"]), (0.4, ["dinilai paling", "*menarik* & *disukai!*"])],
 [(0, ["*Mere* *exposure*", "*effect*"]), (0.45, ["makin *familiar*,", "makin *nyaman*"])],
 [(0, ["Mau akrab? *Hadir* *rutin*", "& *sapa* *singkat*"]), (0.62, ["tapi *jangan* *maksa*", "ya!"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *pernah* *nggak...*"])],
]
B2 = 0.0
STORY_TIME = 1.0
STORY_TEXT = ["Makin sering ketemu,", "kok makin *suka?*"]

CAPTION = """Awalnya biasa aja, tapi makin sering ketemu, kok jadi makin suka? 🤔💗
Itu bukan kebetulan. Namanya mere exposure effect.

Psikolog Robert Zajonc (1968) menunjukkan bahwa sesuatu yang makin sering kita lihat cenderung makin kita sukai, dan meta-analisis Bornstein (1989) terhadap sekitar 200 eksperimen menemukan efek ini cukup konsisten. Dalam penelitian Moreland & Beach (1992), empat perempuan hadir di sebuah kelas kuliah 0, 5, 10, atau 15 kali selama satu semester tanpa pernah mengobrol dengan mahasiswa. Di akhir semester, yang paling sering muncul dinilai paling menarik dan disukai.

💡 Tips: kalau ingin lebih akrab dengan teman baru atau rekan kerja, hadir secara rutin dan sapa singkat saja sudah membantu. Tapi efek ini ada batasnya: kalau kesan awalnya sudah negatif, makin sering ketemu tidak otomatis bikin suka, dan yang berlebihan malah bisa bikin bosan. Tetap hormati ruang orang lain, ya.

Kamu pernah jadi makin suka sama sesuatu atau seseorang karena sering ketemu? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #faktapsikologi #mereexposure #pertemanan #percayadiri #sosialisasi"""

# ---------- karakter & properti ----------
def leaf_icon(ctx, x, y, gt, a):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, 0.42); ctx.curve_to(-0.5, 0.0, -0.3, -0.45, 0, -0.45); ctx.curve_to(0.3, -0.45, 0.5, 0.0, 0, 0.42)
    ctx.set_source_rgba(*hexc(WHITE, 0.85 * a)); ctx.fill()
    ctx.restore()

SARI = Person(SKIN[1], HAIR[1], "hijab", MINT, pants="#3A3F6B", hijab=LILAC, shirt_icon=leaf_icon)
BIMA = Person(SKIN[2], HAIR[0], "short", PEACH, pants="#2F3A5A")
WOMEN = [Person(SKIN[0], HAIR[0], "long", CORAL), Person(SKIN[1], HAIR[3], "bun", SKY),
         Person(SKIN[2], HAIR[2], "curly", "#FFD54A"), Person(SKIN[3], HAIR[0], "hijab", PINK, hijab=SKY)]
STUDENTS = [Person(SKIN[k % 4], HAIR[(k + 1) % 4], ["short", "long", "spiky", "curly", "bun"][k % 5], SHIRT[k % len(SHIRT)])
            for k in range(8)]

def calendar(ctx, x, y, s, gt, checks=0, a=1.0):
    """kalender kecil dengan tanda centang (hari bertemu)."""
    rounded_rect(ctx, x - s, y - s * 0.8, 2 * s, 1.75 * s, s * 0.18); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    rounded_rect(ctx, x - s, y - s * 0.8, 2 * s, 0.42 * s, s * 0.18); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.rectangle(x - s, y - s * 0.5, 2 * s, 0.12 * s); ctx.fill()
    for k in range(6):
        cx = x - s * 0.62 + (k % 3) * s * 0.62; cy = y - s * 0.05 + (k // 3) * s * 0.55
        if k < checks:
            ctx.set_source_rgba(*hexc(MINT, a)); ctx.set_line_width(s * 0.1); ctx.set_line_cap(1)
            ctx.move_to(cx - s * 0.16, cy); ctx.line_to(cx - s * 0.03, cy + s * 0.14); ctx.line_to(cx + s * 0.2, cy - s * 0.16)
            ctx.stroke()
        else:
            ctx.arc(cx, cy, s * 0.07, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()

def eye_icon(ctx, x, y, r, a=1.0, gt=0.0):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-r, 0); ctx.curve_to(-r * 0.5, -r * 0.7, r * 0.5, -r * 0.7, r, 0)
    ctx.curve_to(r * 0.5, r * 0.7, -r * 0.5, r * 0.7, -r, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(0, 0, r * 0.32, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.arc(0, 0, r * 0.15, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    ctx.restore()

def arrow(ctx, x0, y, x1, a=1.0):
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.set_line_width(10); ctx.set_line_cap(1)
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    ctx.move_to(x1 - 22, y - 20); ctx.line_to(x1, y); ctx.line_to(x1 - 22, y + 20); ctx.stroke()

def hai_bubble(ctx, x, y, text, a=1.0, size=46):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 64
    rounded_rect(ctx, x - w / 2, y - 44, w, 88, 38); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.move_to(x - 16, y + 40); ctx.line_to(x - 30, y + 78); ctx.line_to(x + 12, y + 40); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 15); ctx.show_text(text)

def meet_scene(ctx, gt, k=1.0):
    """Sari (kiri) melihat Bima menyapa; hati di balon pikiran; kalender pertemuan."""
    shadow(ctx, 320, 1185, 120, 0.3); shadow(ctx, 800, 1185, 100, 0.3)
    draw_person(ctx, SARI, 320, 1180, 70, gt, "blush", ("think", "down"), look=0.3)
    draw_person(ctx, BIMA, 800, 1180, 64, gt, "happy", ("down", "wave"), look=-0.3, phase=1.1,
                talk=0.5 + 0.5 * math.sin(gt * 9))
    hai_bubble(ctx, 830, 560 + 6 * math.sin(gt * 3), "Hai, Sari!")
    # balon pikiran Sari dengan hati
    bubble(ctx, 260, 500, 200, 150, a=0.95, thought=True)
    pulse = 1 + 0.12 * math.sin(gt * 6)
    heart(ctx, 260, 505, 44 * pulse * k, PINK)
    calendar(ctx, 545, 470, 70, gt, checks=5)
    for j in range(3):
        star4(ctx, 470 + j * 150, 640 + 14 * math.sin(gt * 3 + j), 14, 0.8, YELLOW, gt + j)

# ---------- adegan ----------
def s1(ctx, t, gt):
    # HOOK: penuh sejak t=0
    meet_scene(ctx, gt)

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 120, 0.3)
    after = t >= B2
    draw_person(ctx, SARI, 540, 1180, 72, gt, "happy" if after else "worried", ("think", "down") if not after else ("down", "up"),
                look=0.0)
    if not after:
        set_font(ctx, 120); ctx.set_source_rgba(*hexc(YELLOW, 0.95))
        ctx.move_to(680, 640 + 8 * math.sin(gt * 3)); ctx.show_text("?")
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        # bohlam ide
        bx, by = 760, 560
        ctx.arc(bx, by, 80 * p, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        rounded_rect(ctx, bx - 36 * p, by + 70 * p, 72 * p, 50 * p, 10 * p); ctx.set_source_rgba(*hexc(LILAC)); ctx.fill()
        for k in range(8):
            ang = k * math.pi / 4 + gt * 0.4
            ctx.move_to(bx + 105 * p * math.cos(ang), by + 105 * p * math.sin(ang))
            ctx.line_to(bx + 140 * p * math.cos(ang), by + 140 * p * math.sin(ang))
            ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()

def s3(ctx, t, gt):
    # ruang kuliah: papan tulis + mahasiswa membelakangi kamera
    rounded_rect(ctx, 220, 400, 580, 200, 22); ctx.set_source_rgba(*hexc("#2E6B5A")); ctx.fill()
    rounded_rect(ctx, 220, 400, 580, 200, 22); ctx.set_source_rgba(*hexc("#8C6BB8")); ctx.set_line_width(12); ctx.stroke()
    set_font(ctx, 46); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.move_to(280, 475); ctx.show_text("PSIKOLOGI")
    ctx.set_line_width(5); ctx.move_to(280, 520); ctx.line_to(670, 520); ctx.stroke()
    ctx.move_to(280, 560); ctx.line_to(570, 560); ctx.stroke()
    # 4 perempuan + angka kehadiran
    counts = ["0x", "5x", "10x", "15x"]
    for k, p in enumerate(WOMEN):
        x = 160 + k * 220
        q = ease_back(prog(t, 0.15 * k, 0.15 * k + 0.4))
        if q <= 0.01: continue
        draw_bust(ctx, p, x, 925, 60 * q, gt, "neutral" if t < B2 else "calm", phase=k)
        set_font(ctx, 54); e = ctx.text_extents(counts[k])
        rounded_rect(ctx, x - e.x_advance / 2 - 22, 935, e.x_advance + 44, 70, 34)
        ctx.set_source_rgba(*hexc(YELLOW, min(1, q))); ctx.fill()
        ctx.set_source_rgba(*hexc(PLUM1, min(1, q))); ctx.move_to(x - e.x_advance / 2, 988); ctx.show_text(counts[k])
        if t >= B2:
            # mulut "terkunci": tanda tanpa obrolan
            z = ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35))
            bubble(ctx, x + 70, 665, 80 * z + 1, 62 * z + 1, a=0.95)
            ctx.set_source_rgba(*hexc(CORAL, min(1, z))); ctx.set_line_width(8); ctx.set_line_cap(1)
            ctx.move_to(x + 55, 652); ctx.line_to(x + 85, 678); ctx.stroke()
            ctx.move_to(x + 85, 652); ctx.line_to(x + 55, 678); ctx.stroke()
    for k, p in enumerate(STUDENTS[:5]):
        draw_bust(ctx, p, 150 + k * 190, 1200, 50, gt, turn=1, phase=k * 0.7)

def s4(ctx, t, gt):
    # grafik batang: makin sering hadir -> makin disukai (kualitatif, tanpa angka)
    base = 1060; labels = ["0x", "5x", "10x", "15x"]; hs = [0.3, 0.48, 0.66, 0.86]
    ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(6)
    ctx.move_to(150, base); ctx.line_to(930, base); ctx.stroke()
    f = ease_out(prog(t, 0.1, 1.2))
    for k in range(4):
        x = 230 + k * 190; h = 470 * hs[k] * f
        col = [LILAC, SKY, MINT, CORAL][k]
        rounded_rect(ctx, x - 60, base - h, 120, h + 1, 20); ctx.set_source_rgba(*hexc(col)); ctx.fill()
        draw_bust(ctx, WOMEN[k], x, base - h - 4, 34, gt, "happy" if k == 3 and t >= B2 else "neutral", phase=k)
        set_font(ctx, 46); e = ctx.text_extents(labels[k])
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.move_to(x - e.x_advance / 2, base + 70); ctx.show_text(labels[k])
    if t >= B2:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for j in range(3):
            heart(ctx, 800 + (j - 1) * 70, 450 - 25 * (j % 2) + 10 * math.sin(gt * 3 + j), 34 * p, PINK, 0.95)
        star4(ctx, 680, 520, 26 * p, 0.9, YELLOW, gt)

def s5(ctx, t, gt):
    # sering terlihat -> familiar -> nyaman
    p1 = ease_back(prog(t, 0.0, 0.35))
    for k in range(3):
        eye_icon(ctx, 200, 520 + k * 110, 70 * ease_back(prog(t, 0.1 * k, 0.1 * k + 0.35)), 1.0, gt)
    arrow(ctx, 300, 630, 430, min(1, p1))
    draw_bust(ctx, BIMA, 560, 740, 70, gt, "happy", phase=0.5)
    q = ease_back(prog(t, B2, B2 + 0.4)) if t >= B2 else 0
    if q > 0:
        arrow(ctx, 690, 630, 800, min(1, q))
        heart(ctx, 900, 630 + 8 * math.sin(gt * 3), 60 * q, PINK)
    shadow(ctx, 360, 1185, 110, 0.3)
    draw_person(ctx, SARI, 360, 1180, 50, gt, "calm" if t < B2 else "love", ("down", "chest"))
    if t >= B2:
        for k in range(3):
            r = 90 + 60 * ((gt * 0.6 + k / 3) % 1)
            ctx.arc(360, 950, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(MINT, 0.3 * (1 - (r - 90) / 60)))
            ctx.set_line_width(7); ctx.stroke()

def s6(ctx, t, gt):
    shadow(ctx, 320, 1185, 110, 0.3); shadow(ctx, 790, 1185, 100, 0.3)
    if t < B2:
        calendar(ctx, 540, 520, 85, gt, checks=1 + int(prog(t, 0.2, 2.0) * 5))
        draw_person(ctx, SARI, 320, 1180, 66, gt, "happy", ("down", "wave"), look=0.3)
        draw_person(ctx, BIMA, 790, 1180, 62, gt, "happy", ("wave", "down"), look=-0.3, phase=1.1)
        hai_bubble(ctx, 320, 700, "Pagi!", size=44)
    else:
        # jaga jarak yang nyaman: Sari memberi ruang, ada pengukur "secukupnya"
        draw_person(ctx, SARI, 320, 1180, 66, gt, "calm", ("down", "chest"), look=0.3)
        draw_person(ctx, BIMA, 790, 1180, 62, gt, "neutral", ("down", "down"), look=-0.3, phase=1.1)
        p = ease_back(prog(t, B2, B2 + 0.4))
        cx, cy, r = 555, 640, 150 * p + 1
        ctx.set_line_cap(1); ctx.set_line_width(28)
        for col, a0, a1 in ((MINT, math.pi, math.pi * 1.45), (YELLOW, math.pi * 1.45, math.pi * 1.7), (CORAL, math.pi * 1.7, math.pi * 2)):
            ctx.arc(cx, cy, r, a0, a1); ctx.set_source_rgba(*hexc(col, min(1, p))); ctx.stroke()
        ang = math.pi * 1.3 + 0.05 * math.sin(gt * 3)
        ctx.set_source_rgba(*hexc(WHITE, min(1, p))); ctx.set_line_width(10)
        ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.85 * math.cos(ang), cy + r * 0.85 * math.sin(ang)); ctx.stroke()
        ctx.arc(cx, cy, 16 * p, 0, 2 * math.pi); ctx.fill()
        heart(ctx, 555, 860 + 8 * math.sin(gt * 3), 30 * p, PINK, 0.9)

def s7(ctx, t, gt):
    # LOOP: komposisi sama dengan adegan 1
    meet_scene(ctx, gt)

SCENES = [s1, s2, s3, s4, s5, s6, s7]
