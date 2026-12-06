"""Episode 012 — Burnout: bukan sekadar capek biasa.
Sumber utama: WHO (28 Mei 2019), "Burn-out an 'occupational phenomenon': International Classification of Diseases":
"Burn-out is a syndrome conceptualized as resulting from chronic workplace stress that has not been successfully
managed." Tiga dimensi: "feelings of energy depletion or exhaustion; increased mental distance from one's job, or
feelings of negativism or cynicism related to one's job; and reduced professional efficacy." "It is not classified as a
medical condition." "Burn-out refers specifically to phenomena in the occupational context." -> masuk ICD-11 sebagai
"occupational phenomenon".
Dicek di: (2) WHO FAQ "Burn-out an occupational phenomenon" (who.int/standards/classifications/frequently-asked-questions);
(3) American Medical Association, "WHO adds burnout to ICD-11. What it means for physicians" (2019) -> tiga dimensi yang
sama; (4) Mayo Clinic, "Job burnout: How to spot it and take action" -> tips: bicarakan dengan atasan, cari dukungan
rekan/teman/keluarga, dan pertimbangkan bicara dengan tenaga kesehatan mental.
Catatan keamanan: tidak mendiagnosis ("bisa jadi"), tidak ada obat/terapi, ditutup arahan ke psikolog.
"""
from ke_lib import *

TITLE = "Baru Senin, Udah Capek Mikirin Kerjaan?"
YT_TITLE = "Burnout: Bukan Sekadar Capek Kerja Biasa #shorts"
SLUG = "012-burnout"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan mental sehari-hari"

LINES = [
 "Baru hari Senin, tapi udah capek banget, mikirin kerjaan?",
 "Bisa jadi, itu bukan capek biasa.",
 "Tahun 2019, Badan Kesehatan Dunia mendefinisikan burnout, sebagai fenomena pekerjaan, bukan kondisi medis.",
 "Tandanya tiga. Energi terkuras, sinis sama kerjaan, dan merasa nggak efektif.",
 "Penyebabnya, stres kerja kronis yang nggak tertangani. Bukan karena kamu lemah.",
 "Ceritakan bebanmu ke atasan, atau orang terdekat. Kalau tetap berat, konsultasi ke psikolog.",
 "Kirim ke teman yang capek kerja, dan follow kawan emosi. Nah, baru hari Senin, tapi,",
]
RATE = "+15%"
MIN_DUR = [3.8, 2.4, 5.6, 5.2, 4.6, 5.4, 4.6]
SEND_CTA = "Kirim ke teman yang capek kerja!"

TEXTS = [
 [(0, ["Baru *Senin*, udah", "*capek* mikirin kerja?"])],
 [(0, ["Bisa jadi..."]), (0.3, ["bukan *capek*", "*biasa*"])],
 [(0, ["*WHO* *2019*", "*burnout* di ICD-11"]), (0.5, ["*fenomena* *pekerjaan*", "bukan kondisi *medis*"])],
 [(0, ["*3* *tanda*:", "*energi* terkuras"]), (0.4, ["*sinis* sama kerjaan", "merasa *nggak* *efektif*"])],
 [(0, ["Stres kerja *kronis*", "yang *nggak* tertangani"]), (0.58, ["*bukan* karena", "kamu *lemah*"])],
 [(0, ["*Cerita* ke atasan", "atau orang *terdekat*"]), (0.5, ["masih *berat*?", "ke *psikolog*, ya"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, baru *Senin...*"])],
]
B2 = 0.0

CAPTION = """Baru hari Senin, tapi udah capek banget tiap mikirin kerjaan? 😮‍💨

Bisa jadi itu bukan capek biasa. Tahun 2019, WHO (Badan Kesehatan Dunia) menjelaskan burnout di ICD-11 sebagai "fenomena pekerjaan", bukan kondisi medis. Menurut WHO, burnout muncul dari stres kerja kronis yang nggak berhasil dikelola, dengan tiga tanda: energi terkuras atau kelelahan, makin berjarak atau sinis terhadap pekerjaan, dan merasa kurang efektif dalam bekerja.

Artinya, burnout bukan tanda kamu lemah atau malas. Itu sinyal ada beban kerja yang perlu diurus.

💡 Tips (dari Mayo Clinic): ceritakan bebanmu ke atasan untuk cari jalan keluar bersama, dan cari dukungan dari rekan, teman, atau keluarga. Kalau rasa capeknya berlangsung lama dan mengganggu, konsultasi ke psikolog.

Bagian kerja mana yang paling bikin kamu capek? Cerita di komentar 👇

Kalau kamu merasa butuh bantuan, jangan ragu menghubungi psikolog atau layanan kesehatan terdekat.

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #burnout #capekkerja #stresskerja #selfcare #worklifebalance"""

# ---------- karakter ----------
DIMAS = Person(SKIN[1], HAIR[0], "short", SKY, pants="#2F3A5A")              # tokoh utama
RINA = Person(SKIN[2], HAIR[1], "hijab", PEACH, pants="#3B3355", hijab=LILAC)
NARA = Person(SKIN[0], HAIR[3], "long", MINT, pants="#3B3355")


def label_pill(ctx, x, y, text, col, a=1.0, size=40, tcol=PLUM1):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def battery(ctx, x, y, s, level, col, a=1.0):
    w, h = 120 * s, 60 * s
    ctx.set_line_width(8 * s); ctx.set_source_rgba(*hexc(WHITE, a))
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 12 * s); ctx.stroke()
    rounded_rect(ctx, x + w / 2 + 2 * s, y - h / 5, 12 * s, 2 * h / 5, 4 * s); ctx.fill()
    if level > 0:
        ctx.set_source_rgba(*hexc(col, a)); rounded_rect(ctx, x - w / 2 + 10 * s, y - h / 2 + 10 * s,
                                                        (w - 20 * s) * level, h - 20 * s, 6 * s); ctx.fill()

def calendar(ctx, x, y, text, a=1.0):
    rounded_rect(ctx, x - 110, y - 90, 220, 180, 22); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    rounded_rect(ctx, x - 110, y - 90, 220, 60, 22); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.rectangle(x - 110, y - 50, 220, 20); ctx.fill()
    set_font(ctx, 46); e = ctx.text_extents(text)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 50); ctx.show_text(text)

def paper_stack(ctx, x, y, n, gt, a=1.0):
    for k in range(n):
        xx = x + 10 * math.sin(k * 1.7 + gt * 0.5 * (k == n - 1)); yy = y - k * 34
        rounded_rect(ctx, xx - 100, yy - 30, 200, 30, 6)
        ctx.set_source_rgba(*hexc([WHITE, "#FFF7E6"][k % 2], a)); ctx.fill()
        ctx.set_source_rgba(*hexc(LILAC, a * 0.8)); ctx.set_line_width(3)
        ctx.move_to(xx - 70, yy - 15); ctx.line_to(xx + 70, yy - 15); ctx.stroke()

def cloud(ctx, x, y, s, col, a=1.0):
    ctx.set_source_rgba(*hexc(col, a))
    for dx, dy, r in ((-40, 10, 38), (0, -14, 48), (44, 8, 36), (0, 20, 36)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.fill()

def down_chart(ctx, x, y, s, a=1.0):
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.set_line_width(7 * s)
    ctx.move_to(x - 70 * s, y - 70 * s); ctx.line_to(x - 70 * s, y + 60 * s); ctx.line_to(x + 75 * s, y + 60 * s); ctx.stroke()
    ctx.set_source_rgba(*hexc(CORAL, a)); ctx.set_line_width(10 * s); ctx.set_line_cap(1)
    pts = [(-50, -50), (-10, -10), (15, -25), (55, 35)]
    ctx.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: ctx.line_to(x + px * s, y + py * s)
    ctx.stroke()
    ctx.move_to(x + 70 * s, y + 50 * s); ctx.line_to(x + 40 * s, y + 45 * s); ctx.line_to(x + 62 * s, y + 20 * s)
    ctx.close_path(); ctx.fill()

def tired_scene(ctx, gt):
    """kalender SENIN, tumpukan kerjaan, baterai Dimas hampir habis."""
    calendar(ctx, 230, 560, "SENIN")
    paper_stack(ctx, 860, 1150, 9, gt)
    blink = 0.55 + 0.45 * (math.sin(gt * 6) > 0)
    battery(ctx, 540, 560, 1.3, 0.12, CORAL, blink)
    shadow(ctx, 520, 1185, 110, 0.3)
    draw_person(ctx, DIMAS, 520, 1180, 62, gt, "sad", ("cover", "down"), look=0.1, lean=0.08)
    sweat(ctx, 600, 780 + 8 * ((gt * 1.5) % 1), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    tired_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1185, 110, 0.3)
    after = t >= B2
    draw_person(ctx, DIMAS, 540, 1180, 62, gt, "shock" if after else "worried", ("think", "down"), look=0.0)
    p = ease_back(prog(t, 0.1, 0.5))
    label_pill(ctx, 300, 560, "CAPEK BIASA", MINT, min(1, p), size=40)
    if after:
        q = ease_back(prog(t, B2, B2 + 0.4))
        ctx.set_source_rgba(*hexc(CORAL)); ctx.set_line_width(10)
        ctx.move_to(170, 520); ctx.line_to(170 + 260 * min(1, q), 600); ctx.stroke()
        label_pill(ctx, 780, 660, "BURNOUT?", YELLOW, min(1, q), size=48)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    rounded_rect(ctx, 110, 470, 860 * min(1, p) + 1, 640, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9)); ctx.fill()
    label_pill(ctx, 540, 470, "WHO · ICD-11 · 2019", LILAC, min(1, p), size=40)
    # globe sederhana
    q = ease_back(prog(t, 0.2, 0.6))
    if q > 0:
        r = 110 * min(1, q)
        ctx.arc(330, 760, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY)); ctx.fill()
        ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.set_line_width(5)
        ctx.arc(330, 760, r, 0, 2 * math.pi); ctx.stroke()
        ctx.save(); ctx.translate(330, 760); ctx.scale(0.45, 1); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
        ctx.move_to(330 - r, 760); ctx.line_to(330 + r, 760); ctx.stroke()
    if t >= B2:
        q2 = ease_back(prog(t, B2, B2 + 0.4))
        label_pill(ctx, 330, 960, "PEKERJAAN", MINT, min(1, q2), size=40)
    shadow(ctx, 760, 1125, 90, 0.3)
    draw_person(ctx, DIMAS, 760, 1120, 54, gt, "neutral" if t < B2 else "shock", ("point", "down"), look=-0.5)

def s4(ctx, t, gt):
    p1 = ease_back(prog(t, 0.2, 0.6))
    if p1 > 0:
        battery(ctx, 220, 600, 1.1 * min(1, p1), 0.08, CORAL)
        label_pill(ctx, 220, 720, "ENERGI", CORAL, min(1, p1), size=34)
    if t >= B2:
        p2 = ease_back(prog(t, B2, B2 + 0.4)); p3 = ease_back(prog(t, B2 + 1.0, B2 + 1.4))
        if p2 > 0:
            cloud(ctx, 540, 600 + 6 * math.sin(gt * 2), min(1, p2), "#8E7AA8")
            label_pill(ctx, 540, 720, "SINIS", LILAC, min(1, p2), size=34)
        if p3 > 0:
            down_chart(ctx, 860, 600, min(1, p3))
            label_pill(ctx, 860, 720, "EFEKTIF?", SKY, min(1, p3), size=34)
    shadow(ctx, 540, 1185, 90, 0.3)
    draw_person(ctx, DIMAS, 540, 1180, 50, gt, "sad", ("down", "down"), look=0.0)

def s5(ctx, t, gt):
    after = t >= B2
    n = 4 + int(8 * ease_out(prog(t, 0.2, max(0.3, B2 - 0.2)))) if not after else 12
    paper_stack(ctx, 260, 1150, n, gt)
    # jam: waktu terus berjalan (stres kronis)
    ctx.arc(860, 500, 90, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1)); ctx.set_line_width(8); ctx.set_line_cap(1)
    a = gt * 2.5
    ctx.move_to(860, 500); ctx.line_to(860 + 65 * math.sin(a), 500 - 65 * math.cos(a)); ctx.stroke()
    ctx.move_to(860, 500); ctx.line_to(860 + 40 * math.sin(a / 12), 500 - 40 * math.cos(a / 12)); ctx.stroke()
    shadow(ctx, 640, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 640, 1180, 58, gt, "calm" if after else "worried",
                ("chest", "down") if after else ("think", "down"), look=-0.3)
    if after:
        q = ease_back(prog(t, B2, B2 + 0.4))
        heart(ctx, 640, 700 - 6 * math.sin(gt * 3), 50 * min(1, q), PINK)
        label_pill(ctx, 600, 620, "BUKAN LEMAH", YELLOW, min(1, q), size=38)

def s6(ctx, t, gt):
    after = t >= B2
    shadow(ctx, 360, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 360, 1180, 58, gt, "calm" if after else "neutral", ("chest", "down"), look=0.5, talk=0.6)
    if not after:
        p = ease_back(prog(t, 0.0, 0.4))
        draw_person(ctx, RINA, 780, 1180, 56, gt, "calm", ("down", "down"), look=-0.5)
        bubble(ctx, 330, 560, 220 * min(1, p) + 1, 120, tail=(0.3, 1), a=min(1, p))
        for k in range(3):
            ctx.arc(270 + k * 60, 560, 12 * min(1, p), 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1)); ctx.fill()
        heart(ctx, 780, 600 - 10 * math.sin(gt * 3), 30 * min(1, p), PINK)
    else:
        q = ease_back(prog(t, B2, B2 + 0.4))
        draw_person(ctx, NARA, 780, 1180, 56, gt, "happy", ("wave", "down"), look=-0.5)
        label_pill(ctx, 780, 560, "PSIKOLOG", MINT, min(1, q), size=42)
        for k in range(3):
            star4(ctx, 600 + k * 180, 460 + 20 * (k % 2), 18 * min(1, q), 0.9, YELLOW, gt)

def s7(ctx, t, gt):
    tired_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
