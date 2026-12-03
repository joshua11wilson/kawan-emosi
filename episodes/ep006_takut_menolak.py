"""Episode 006 — Takut menolak ajakan: dampaknya ternyata tidak separah dugaan kita.
Sumber utama: Givi, J. & Kirk, C. P. (2023/2024). "Saying no: The negative ramifications from invitation declines
are less severe than we think." Journal of Personality and Social Psychology (online 11 Des 2023).
Dicek di: (1) APA press release 11 Des 2023 "It's OK to say no to an invitation" — "five experiments with more than
2,000 total participants"; yang menolak memperkirakan pengundang akan marah, kecewa, dan enggan mengajak lagi lebih
dari kenyataannya; orang melebih-lebihkan seberapa pengundang fokus pada penolakan dibanding pertimbangan di baliknya;
saran Givi: boleh menolak sesekali, tapi jangan menolak semua ajakan.
(2) PsyPost (Dolan, 21 Sep 2024) — lima studi; invitee "significantly overestimated how negatively the inviter would
react"; pengundang lebih pengertian dan sering mempertimbangkan alasan; "I don't recommend always saying no".
Batasan: diuji pada acara santai sehari-hari (makan malam, jalan-jalan), bukan acara besar seperti pernikahan.
"""
from ke_lib import *

TITLE = "Takut Menolak Ajakan Teman?"
YT_TITLE = "Takut Menolak Ajakan Teman? Ini Kata Riset Psikologi #shorts"
SLUG = "006-takut-menolak-ajakan"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips berkomunikasi"

LINES = [
 "Pernah nggak, terpaksa bilang iya, karena takut teman kesal?",
 "Tenang, ternyata kita sering salah tebak.",
 "Riset Givi dan Kirk, lima eksperimen, dengan lebih dari dua ribu orang.",
 "Yang menolak mengira temannya bakal kecewa dan marah. Nyatanya, yang mengajak jauh lebih santai.",
 "Kita kira dia fokus ke penolakannya, padahal dia lebih memikirkan alasan kita.",
 "Tolak dengan sopan, kasih alasan singkat, tawarkan lain kali. Tapi jangan nolak terus, ya.",
 "Kirim ke teman yang susah bilang nggak, dan follow kawan emosi. Nah, pernah nggak,",
]
RATE = "+15%"
MIN_DUR = [3.6, 2.8, 4.4, 5.4, 4.6, 5.2, 4.4]
SEND_CTA = "Kirim ke teman yang susah nolak!"

TEXTS = [
 [(0, ["Terpaksa bilang *iya*", "karena *takut* *nolak?*"])],
 [(0, ["Tenang..."]), (0.35, ["kita sering", "*salah* *tebak!*"])],
 [(0, ["Riset *Givi* & *Kirk*", "(2023)"]), (0.45, ["*5* *eksperimen*,", "*2.000+* orang"])],
 [(0, ["Dugaan: dia bakal", "*kecewa* & *marah*"]), (0.55, ["Nyatanya: jauh", "lebih *santai!*"])],
 [(0, ["Kita fokus ke", "kata *\"nggak\"*"]), (0.45, ["dia lebih mikirin", "*alasan* kita"])],
 [(0, ["Tolak *sopan*, alasan", "*singkat*, *lain* *kali*"]), (0.62, ["tapi *jangan* *nolak*", "*terus* ya!"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *pernah* *nggak...*"])],
]
B2 = 0.0
STORY_TIME = 1.0
STORY_TEXT = ["Terpaksa bilang *iya*", "karena *takut* *nolak?*"]

CAPTION = """Pernah terpaksa bilang "iya" ke ajakan teman, cuma karena takut dia kesal kalau kamu nolak? 😅

Ternyata kita sering salah tebak. Riset Julian Givi & Colleen Kirk (2023, Journal of Personality and Social Psychology) lewat lima eksperimen dengan lebih dari 2.000 peserta menemukan: orang yang menolak ajakan cenderung melebih-lebihkan seberapa kecewa, marah, dan enggan mengajak lagi si pengajak. Kenyataannya, yang mengajak jauh lebih pengertian. Kita mengira dia fokus pada penolakannya, padahal dia lebih memikirkan alasan kita.

💡 Tips: tolak dengan sopan, beri alasan singkat yang jujur, dan tawarkan "lain kali, ya". Tapi jangan menolak terus-terusan, karena kebersamaan tetap penting untuk menjaga pertemanan. Catatan: riset ini menguji ajakan santai sehari-hari, bukan acara besar seperti pernikahan.

Kamu tipe yang gampang nolak atau susah bilang "nggak"? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #komunikasi #pertemanan #beranibilangtidak #selflove #tipskomunikasi"""

# ---------- karakter & properti ----------
def note_icon(ctx, x, y, gt, a):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(-0.12, 0.25, 0.14, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, 0.85 * a)); ctx.fill()
    ctx.rectangle(-0.01, -0.35, 0.07, 0.62); ctx.fill()
    ctx.restore()

DIMAS = Person(SKIN[2], HAIR[0], "short", SKY, pants="#2F3A5A", shirt_icon=note_icon)
RANI = Person(SKIN[1], HAIR[1], "hijab", PEACH, pants="#3A3F6B", hijab=MINT)
CROWD = [Person(SKIN[k % 4], HAIR[(k + 2) % 4], ["short", "long", "curly", "bun", "spiky", "hijab"][k % 6],
                SHIRT[(k + 3) % len(SHIRT)], hijab=PINK) for k in range(10)]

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

def invite_scene(ctx, gt):
    """Rani mengajak, Dimas memegang HP dengan cemas dan terpaksa bilang iya."""
    shadow(ctx, 330, 1185, 120, 0.3); shadow(ctx, 790, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 330, 1180, 70, gt, "worried", ("phone", "think"), look=0.3)
    draw_person(ctx, RANI, 790, 1180, 64, gt, "happy", ("down", "wave"), look=-0.3, phase=1.1,
                talk=0.5 + 0.5 * math.sin(gt * 9))
    text_bubble(ctx, 790, 560 + 6 * math.sin(gt * 3), "Nongkrong yuk!", tail=1)
    text_bubble(ctx, 300, 480 + 5 * math.sin(gt * 3 + 1), "I-iya deh...", size=42, tail=-1)
    sweat(ctx, 430, 700 + 10 * ((gt * 1.5) % 1), 22, 0.9)
    sweat(ctx, 225, 720 + 10 * ((gt * 1.5 + 0.5) % 1), 18, 0.8)

# ---------- adegan ----------
def s1(ctx, t, gt):
    invite_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 120, 0.3)
    after = t >= B2
    if not after:
        cloud(ctx, 540, 520 + 8 * math.sin(gt * 2), 130)
        for k in range(4):
            yy = 640 + ((gt * 300 + k * 70) % 160)
            ctx.set_source_rgba(*hexc(SKY, 0.8)); ctx.set_line_width(7); ctx.set_line_cap(1)
            ctx.move_to(450 + k * 60, yy); ctx.line_to(440 + k * 60, yy + 30); ctx.stroke()
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        ctx.arc(540, 540, 120 * p + 1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, 0.95)); ctx.fill()
        for k in range(10):
            ang = k * math.pi / 5 + gt * 0.4
            ctx.move_to(540 + 145 * p * math.cos(ang), 540 + 145 * p * math.sin(ang))
            ctx.line_to(540 + 185 * p * math.cos(ang), 540 + 185 * p * math.sin(ang))
            ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
        for j in range(3):
            star4(ctx, 300 + j * 240, 780 + 14 * math.sin(gt * 3 + j), 18, 0.85, WHITE, gt + j)
    draw_person(ctx, DIMAS, 540, 1180, 72, gt, "calm" if after else "worried",
                ("chest", "down") if after else ("think", "phone"), breathe=0.5 + 0.5 * math.sin(gt * 2))

def s3(ctx, t, gt):
    # papan klip riset + kerumunan peserta
    p = ease_back(prog(t, 0.0, 0.4))
    cx, cy = 540, 560
    rounded_rect(ctx, cx - 230 * p, cy - 170 * p, 460 * p + 1, 340 * p + 1, 26); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    rounded_rect(ctx, cx - 80 * p, cy - 195 * p, 160 * p + 1, 54 * p + 1, 14); ctx.set_source_rgba(*hexc(LILAC)); ctx.fill()
    if p > 0.6:
        for k in range(5):
            q = ease_back(prog(t, 0.3 + 0.15 * k, 0.6 + 0.15 * k))
            if q <= 0.01: continue
            y = cy - 105 + k * 58
            ctx.set_source_rgba(*hexc(MINT)); ctx.set_line_width(10); ctx.set_line_cap(1)
            ctx.move_to(cx - 180, y); ctx.line_to(cx - 162, y + 18); ctx.line_to(cx - 130, y - 16); ctx.stroke()
            ctx.set_source_rgba(*hexc(LILAC, 0.9)); ctx.set_line_width(14)
            ctx.move_to(cx - 100, y); ctx.line_to(cx - 100 + 260 * q, y); ctx.stroke()
    n = 9
    for k in range(n):
        q = ease_back(prog(t, B2 + 0.08 * k, B2 + 0.08 * k + 0.35)) if t >= B2 else 0
        if q <= 0.01: continue
        x = (150 + k * 190) if k < 5 else (245 + (k - 5) * 190); y = 960 if k < 5 else 1160
        draw_bust(ctx, CROWD[k], x, y, 46 * q, gt, "happy", phase=k)

def s4(ctx, t, gt):
    # kiri: dugaan (pikiran Dimas), kanan: kenyataan
    shadow(ctx, 270, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 270, 1180, 56, gt, "worried" if t < B2 else "shock", ("think", "phone"), look=0.3)
    bubble(ctx, 300, 520, 380, 270, a=0.95, thought=True)
    label_pill(ctx, 300, 380, "DUGAAN", CORAL)
    draw_bust(ctx, RANI, 300, 615, 48, gt, "angry", phase=0.3)
    cloud(ctx, 405, 440, 36, 0.9)
    if t >= B2:
        p = ease_back(prog(t, B2, B2 + 0.4))
        label_pill(ctx, 800, 380, "NYATANYA", MINT, min(1, p))
        shadow(ctx, 800, 1185, 100, 0.3)
        draw_person(ctx, RANI, 800, 1180, 62 * p + 0.1, gt, "happy", ("down", "wave"), look=-0.3, phase=1.1)
        text_bubble(ctx, 800, 530, "Oke, santai!", a=min(1, p), size=42, tail=1)
        heart(ctx, 920, 650 + 8 * math.sin(gt * 3), 30 * p, PINK)

def s5(ctx, t, gt):
    shadow(ctx, 290, 1185, 100, 0.3); shadow(ctx, 800, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 290, 1180, 60, gt, "worried" if t < B2 else "happy", ("down", "chest"), look=0.3)
    draw_person(ctx, RANI, 800, 1180, 60, gt, "calm", ("think", "down"), look=-0.3, phase=1.1)
    # fokus Dimas: kata NGGAK besar
    k = 1.0 if t < B2 else max(0.45, 1 - 0.8 * prog(t, B2, B2 + 0.5))
    set_font(ctx, int(110 * k)); txt = "NGGAK"; e = ctx.text_extents(txt)
    ctx.set_source_rgba(*hexc(CORAL, 0.95)); ctx.move_to(290 - e.x_advance / 2, 560 + 6 * math.sin(gt * 4)); ctx.show_text(txt)
    if t >= B2:
        p = ease_back(prog(t, B2, B2 + 0.45))
        bubble(ctx, 780, 520, 420 * p + 1, 230 * p + 1, a=0.95, thought=True)
        if p > 0.7:
            set_font(ctx, 40); ctx.set_source_rgba(*hexc(PLUM1))
            for j, line in enumerate(["Oh, dia lagi", "capek. Wajar."]):
                e = ctx.text_extents(line); ctx.move_to(780 - e.x_advance / 2, 505 + j * 52); ctx.show_text(line)
        heart(ctx, 560, 760 + 8 * math.sin(gt * 3), 26 * p, PINK, 0.9)

def s6(ctx, t, gt):
    shadow(ctx, 320, 1185, 110, 0.3); shadow(ctx, 790, 1185, 100, 0.3)
    if t < B2:
        draw_person(ctx, DIMAS, 320, 1180, 66, gt, "calm", ("down", "wave"), look=0.3,
                    talk=0.5 + 0.5 * math.sin(gt * 9))
        draw_person(ctx, RANI, 790, 1180, 62, gt, "happy", ("down", "down"), look=-0.3, phase=1.1)
        text_bubble(ctx, 360, 480, "Kali ini nggak dulu,", size=40, tail=-1)
        text_bubble(ctx, 360, 600, "lain kali ya!", size=40, tail=-1)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        draw_person(ctx, DIMAS, 320, 1180, 66, gt, "happy", ("down", "hug"), look=0.3)
        draw_person(ctx, RANI, 790, 1180, 62, gt, "happy", ("wave", "down"), look=-0.3, phase=1.1)
        # tiga kali tolak berturut-turut dicoret: jangan nolak terus
        for j in range(3):
            x = 380 + j * 160; q = ease_back(prog(t, B2 + 0.12 * j, B2 + 0.12 * j + 0.35))
            ctx.arc(x, 520, 58 * q + 1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, 0.95)); ctx.fill()
            set_font(ctx, 64); e = ctx.text_extents("X"); ctx.set_source_rgba(*hexc(CORAL, min(1, q)))
            ctx.move_to(x - e.x_advance / 2, 543); ctx.show_text("X")
        ctx.set_source_rgba(*hexc(YELLOW, min(1, p))); ctx.set_line_width(14); ctx.set_line_cap(1)
        ctx.move_to(290, 440); ctx.line_to(790, 600); ctx.stroke()
        heart(ctx, 555, 740 + 8 * math.sin(gt * 3), 34 * p, PINK, 0.9)

def s7(ctx, t, gt):
    invite_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
