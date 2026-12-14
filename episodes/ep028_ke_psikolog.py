"""Episode 028 — Mitos: ke psikolog = "gila". Edukasi anti-stigma + ajakan mencari bantuan profesional.
Kategori: Kesehatan jiwa & gangguan mental (beda dari ep027 kesehatan mental sehari-hari).
Sumber (dicek 14 Des 2026):
(1) WHO fact sheet "Mental disorders" (replikasi di knowledge-action-portal.com/en/node/8673):
    "In 2019, 1 in every 8 people, or 970 million people around the world were living with a mental disorder,
    with anxiety and depressive disorders the most common." Juga: "Many people also experience stigma..."
(2) Kestel dkk., Bulletin of the WHO 2022 (PMC9511667): "In 2019, an estimated 970 million people were living
    with a mental disorder." "Depression and anxiety are the most prevalent mental disorders".
    (rilis WHO 17 Jun 2022: "In 2019, nearly a billion people ... were living with a mental disorder.")
(3) APA, "What do practicing psychologists do?": "Psychologists can help people learn to cope with stressful
    situations"; "short-term problems ... such as feeling overwhelmed by a new job"; "help people learn to cope
    more effectively with life issues and mental health problems."
(4) APA, "How to find help through seeing a psychologist": "Research suggests that therapy effectively decreases
    patients' depression and anxiety and related symptoms."
Narasi hanya memakai: WHO, 2019, 970 juta orang hidup dengan gangguan mental, cemas & depresi paling umum,
APA: psikolog juga membantu stres / kewalahan di kerjaan baru, tips: kalau berat lama & mengganggu, cerita ke
psikolog/puskesmas. Tanpa diagnosis, tanpa obat.
"""
from ke_lib import *

TITLE = "Takut Dibilang Gila Kalau ke Psikolog?"
YT_TITLE = "Ke Psikolog Bukan Berarti Gila: Mitos yang Harus Stop #shorts"
SLUG = "028-ke-psikolog"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan jiwa & gangguan mental"

LINES = [
 "Takut dibilang gila, kalau ke psikolog?",
 "Tenang, itu cuma mitos. Minta bantuan itu wajar.",
 "WHO mencatat, tahun dua ribu sembilan belas, sekitar sembilan ratus tujuh puluh juta orang hidup dengan gangguan mental.",
 "Paling banyak, cemas dan depresi. Jadi, kamu nggak sendirian.",
 "Menurut APA, psikolog juga membantu masalah sehari-hari, seperti stres, atau kewalahan di kerjaan baru.",
 "Tipsnya, kalau beban terasa lama dan mengganggu, mulai cerita ke psikolog, atau puskesmas terdekat.",
 "Kirim ke teman yang lagi butuh ini, dan follow kawan emosi. Jadi, masih takut ke psikolog?",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.6, 6.0, 4.2, 5.8, 5.4, 5.4]
SEND_CTA = "Kirim ke teman yang butuh ini!"

TEXTS = [
 [(0, ["Takut dibilang *gila*", "kalau ke *psikolog*?"])],
 [(0, ["Itu cuma *mitos*!"]), (0.45, ["Minta *bantuan*", "itu *wajar*"])],
 [(0, ["Data *WHO*, *2019*"]), (0.4, ["*970* *juta* orang hidup", "dengan *gangguan* *mental*"])],
 [(0, ["Paling banyak:", "*cemas* & *depresi*"]), (0.5, ["Kamu *nggak* *sendirian*"])],
 [(0, ["Kata *APA*: psikolog juga", "bantu masalah *harian*"]), (0.45, ["*stres*, *kewalahan*", "di *kerjaan* *baru*"])],
 [(0, ["Berat *lama* &", "*mengganggu*?"]), (0.4, ["Cerita ke *psikolog*", "atau *puskesmas*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Masih *takut*", "ke *psikolog*?"])],
]
B2 = 0.0

CAPTION = """Takut dibilang "gila" kalau ke psikolog? 😟

Tenang, itu cuma mitos. Menurut WHO, pada 2019 sekitar 970 juta orang di dunia (kira-kira 1 dari 8 orang) hidup dengan gangguan mental, dan yang paling umum adalah gangguan kecemasan dan depresi. Artinya, butuh bantuan itu hal yang sangat manusiawi, bukan aib.

Psikolog juga bukan cuma untuk kondisi berat. Menurut American Psychological Association (APA), psikolog membantu orang menghadapi situasi yang bikin stres, termasuk masalah jangka pendek seperti merasa kewalahan di pekerjaan baru. Riset yang dirangkum APA juga menunjukkan terapi efektif menurunkan gejala depresi dan kecemasan.

💡 Tips:
1. Kalau beban perasaan terasa lama (berminggu-minggu) dan mulai mengganggu tidur, kerja, atau sekolah, itu tanda baik untuk mulai cerita ke profesional.
2. Bisa mulai dari puskesmas terdekat atau layanan psikolog.
3. Kalau temanmu yang ke psikolog, dukung dia, bukan diledek.

Menurutmu, kenapa masih banyak yang malu ke psikolog? Tulis di komentar 👇

Kalau kamu merasa butuh bantuan, jangan ragu menghubungi psikolog atau layanan kesehatan terdekat.

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #kepsikolog #stopstigma #mentalhealth #selflove #faktapsikologi"""

# ---------- karakter ----------
DIMAS = Person(SKIN[2], HAIR[0], "short", SKY, pants="#2F3A5A")                     # tokoh utama
PSI = Person(SKIN[1], HAIR[2], "hijab", MINT, pants="#3A2F5A", hijab=LILAC)            # psikolog
GOSSIP = [Person(SKIN[0], HAIR[3], "curly", PEACH), Person(SKIN[3], HAIR[1], "bun", PINK)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def door(ctx, x, y, w, h, opened=0.0, a=1.0):
    """pintu ruang konsultasi; (x,y) = tengah bawah. opened 0..1."""
    rounded_rect(ctx, x - w / 2 - 14, y - h - 14, w + 28, h + 14, 14)
    ctx.set_source_rgba(*hexc("#3A2050", a)); ctx.fill()
    if opened > 0:
        ctx.rectangle(x - w / 2, y - h, w, h); ctx.set_source_rgba(*hexc("#FFF3C4", a * 0.9 * opened)); ctx.fill()
    dw = w * (1 - 0.75 * opened)
    rounded_rect(ctx, x - w / 2, y - h, dw, h, 8); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x - w / 2 + dw - 22, y - h * 0.48, 9, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    # papan nama
    set_font(ctx, 30); e = ctx.text_extents("PSIKOLOG")
    rounded_rect(ctx, x - e.x_advance / 2 - 18, y - h - 70, e.x_advance + 36, 50, 12)
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y - h - 34); ctx.show_text("PSIKOLOG")

def stamp(ctx, x, y, text, k, a=1.0, col=CORAL):
    """cap stempel miring; k 0..1 pop."""
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.2); s = 0.6 + 0.4 * k; ctx.scale(s * 1.4 - 0.4 * k, s * 1.4 - 0.4 * k)
    set_font(ctx, 90); e = ctx.text_extents(text)
    rounded_rect(ctx, -e.x_advance / 2 - 30, -75, e.x_advance + 60, 120, 20)
    ctx.set_source_rgba(*hexc(col, a * min(1, k))); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(-e.x_advance / 2, 30); ctx.show_text(text)
    ctx.restore()

def globe(ctx, x, y, r, gt, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    off = (gt * 30) % (2 * r)
    ctx.set_source_rgba(*hexc(MINT, a))
    for bx, by, br in [(-0.4, -0.3, 0.35), (0.3, 0.2, 0.4), (-0.1, 0.55, 0.25), (0.7, -0.45, 0.3)]:
        for sh in (0, -2 * r):
            ctx.new_path(); ctx.arc(x + bx * r + off + sh, y + by * r, br * r, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6); ctx.stroke()

def laptop(ctx, x, y, s, a=1.0, gt=0.0):
    rounded_rect(ctx, x - s, y - s * 1.2, s * 2, s * 1.2, 12); ctx.set_source_rgba(*hexc("#3A2050", a)); ctx.fill()
    rounded_rect(ctx, x - s + 12, y - s * 1.2 + 12, s * 2 - 24, s * 1.2 - 24, 8); ctx.set_source_rgba(*hexc("#FFF3C4", a)); ctx.fill()
    ctx.set_source_rgba(*hexc(CORAL, a))
    for k in range(4):
        w = (0.5 + 0.4 * ((k * 7) % 5) / 5) * (s * 2 - 60)
        ctx.rectangle(x - s + 30, y - s * 1.2 + 40 + k * s * 0.22, w, s * 0.1); ctx.fill()
    rounded_rect(ctx, x - s * 1.2, y, s * 2.4, s * 0.14, 6); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()

def couch(ctx, x, y, w, a=1.0):
    rounded_rect(ctx, x - w / 2, y - 190, w, 130, 30); ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 - 20, y - 110, w + 40, 90, 26); ctx.set_source_rgba(*hexc("#A98BE0", a)); ctx.fill()
    for sx in (-1, 1):
        rounded_rect(ctx, x + sx * (w / 2 - 10) - 30, y - 150, 60, 130, 24); ctx.fill()

def hook_scene(ctx, gt):
    """Dimas ragu di depan pintu psikolog, dua orang berbisik 'gila?'."""
    door(ctx, 800, 1180, 210, 420)
    shadow(ctx, 480, 1185, 115, 0.3)
    draw_person(ctx, DIMAS, 480, 1180, 66, gt, "worried", ("cover", "down"), look=0.6)
    sweat(ctx, 410, 760 + 6 * math.sin(gt * 3), 16, 0.9)
    for k, (bx, by) in enumerate([(150, 860), (260, 800)]):
        draw_bust(ctx, GOSSIP[k], bx, by, 46, gt, "shock", look=0.5, talk=0.5 + 0.5 * math.sin(gt * 9 + k), phase=k)
    text_bubble(ctx, 240, 560, "gila ya?", 1.0, size=48, col=WHITE, tail=0)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    door(ctx, 800, 1180, 210, 420, opened=ease_out(prog(t, B2, B2 + 1.0)) if t >= B2 else 0.0)
    shadow(ctx, 480, 1185, 115, 0.3)
    draw_person(ctx, DIMAS, 480, 1180, 66, gt, "calm" if t < B2 else "happy", ("chest", "down") if t < B2 else ("wave", "down"), look=0.5)
    text_bubble(ctx, 240, 560, "gila ya?", 0.35, size=48, col=WHITE, tail=-1)
    stamp(ctx, 260, 560, "MITOS", ease_back(prog(t, 0.05, 0.45)))
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 800, 640, "WAJAR!", MINT, c, size=48)
        for k, (x, y) in enumerate([(930, 560), (600, 600), (960, 760)]):
            star4(ctx, x, y + 10 * math.sin(gt * 3 + k), 28 * c + 0.1, c, (YELLOW, MINT, PINK)[k], gt)

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "WHO, 2019", LILAC, p)
    globe(ctx, 540, 700, 190 * p + 1, gt, min(1, p))
    if t >= B2:
        cols = [CORAL, PEACH, MINT, SKY, PINK, YELLOW, LILAC, WHITE]
        n = int(8 * ease_out(prog(t, B2, B2 + 1.2)))
        for k in range(n):
            x = 160 + k * 108
            people_icon(ctx, x, 1060 + 6 * math.sin(gt * 3 + k), 34, cols[k], 1.0)
        c = min(1, ease_back(prog(t, B2 + 0.4, B2 + 0.8)))
        label_pill(ctx, 540, 1180, "970 JUTA ORANG", YELLOW, c, size=42)

def s4(ctx, t, gt):
    shadow(ctx, 540, 1185, 115, 0.3)
    alone = t < B2
    draw_person(ctx, DIMAS, 540, 1180, 64, gt, "sad" if alone else "happy", ("down", "down") if alone else ("hug", "hug"), look=0.0)
    q = min(1, ease_back(prog(t, 0.05, 0.45)))
    label_pill(ctx, 300, 520, "CEMAS", LILAC, q, size=46)
    label_pill(ctx, 780, 520, "DEPRESI", SKY, min(1, ease_back(prog(t, 0.25, 0.65))), size=46)
    if not alone:
        c = min(1, ease_back(prog(t, B2, B2 + 0.5)))
        for k, (x, y, pp) in enumerate([(230, 1180, GOSSIP[0]), (850, 1180, GOSSIP[1])]):
            shadow(ctx, x, y + 5, 80, 0.25 * c)
            draw_person(ctx, pp, x, y, 50 * c + 1, gt, "happy", ("wave", "down") if k else ("down", "wave"), a=min(1, c), phase=k)
        for k in range(3):
            heart(ctx, 400 + 140 * k, 700 + 12 * math.sin(gt * 3 + k), 26 * c + 0.1, PINK, min(1, c))

def s5(ctx, t, gt):
    label_pill(ctx, 540, 440, "APA", PEACH, min(1, ease_back(prog(t, 0, 0.35))), size=44)
    laptop(ctx, 720, 1100, 130, 1.0, gt)
    shadow(ctx, 340, 1185, 110, 0.3)
    draw_person(ctx, DIMAS, 340, 1180, 62, gt, "worried" if t < B2 + 0.8 else "calm", ("think", "down"), look=0.5)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        text_bubble(ctx, 720, 640, "kerjaan baru...", min(1, c), size=40, thought=True, tail=-1)
        sweat(ctx, 270, 760 + 6 * math.sin(gt * 3), 16, 0.9 * c)
        label_pill(ctx, 720, 820, "STRES", CORAL, min(1, ease_back(prog(t, B2 + 0.3, B2 + 0.7))), size=40)

def s6(ctx, t, gt):
    couch(ctx, 330, 1180, 300)
    shadow(ctx, 330, 1185, 110, 0.3)
    draw_person(ctx, DIMAS, 330, 1150, 58, gt, "calm", ("chest", "down"), look=0.6,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    shadow(ctx, 790, 1185, 100, 0.3)
    draw_person(ctx, PSI, 790, 1180, 60, gt, "happy", ("down", "think"), look=-0.6)
    q = min(1, ease_back(prog(t, 0.05, 0.45)))
    text_bubble(ctx, 380, 520, "aku capek...", min(1, q), size=42, tail=-1)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        text_bubble(ctx, 760, 640, "ceritain ya", min(1, q2), size=42, col=MINT, tail=1)
        for k in range(3):
            heart(ctx, 460 + 120 * k, 820 + 10 * math.sin(gt * 3 + k), 20 * q2 + 0.1, PINK, min(1, q2))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
