"""Episode 029 — Kabar baik cuma dijawab "oh, bagus?": respons aktif-konstruktif (capitalization).
Kategori: Tips asmara & cinta (beda dari ep028 kesehatan jiwa).
Sumber (dicek 15 Des 2026):
(1) Gable, Gonzaga & Strachman 2006, J Pers Soc Psychol 91(5):904-17 (PubMed 17059309): 79 pasangan pacaran direkam
    video saat bergantian membahas kejadian positif & negatif, tindak lanjut 2 bulan. "responses to positive event
    discussions were more closely related to relationship well-being and break-up than were responses to negative
    event discussions."
(2) Gable, Reis, Impett & Asher 2004, JPSP 87(2):228-45 (PubMed 15301629): empat studi; pasangan yang biasa merespons
    kabar baik dengan antusias berkaitan dengan kesejahteraan hubungan lebih tinggi (keintiman, kepuasan harian).
(3) APA Monitor Jan 2007 "People with cheerleader-partners report high relationship satisfaction" (79 pasangan).
(4) Scientific American "The Happy Couple" & UF/IFAS SMART Couples: contoh aktif-konstruktif vs pasif.
Batasan: korelasional, pasangan pacaran. Narasi memakai "berkaitan", bukan "menyebabkan".
"""
from ke_lib import *

TITLE = "Cerita Kabar Baik, Cuma Dijawab \"Oh, Bagus\"?"
YT_TITLE = "Cara Merespons Kabar Baik Pasangan, Menurut Riset #shorts"
SLUG = "029-respons-kabar-baik"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips asmara & cinta"

LINES = [
 "Cerita kabar baik, cuma dijawab, oh, bagus?",
 "Rasanya kayak balon yang langsung kempes. Wajar kok, kalau kamu kecewa.",
 "Di riset tahun dua ribu enam, tujuh puluh sembilan pasangan direkam, saat berbagi kabar baik dan buruk.",
 "Ternyata, respons ke kabar baik, lebih erat kaitannya dengan kondisi hubungan, daripada respons ke kabar buruk.",
 "Yang bikin hangat, disebut respons aktif konstruktif. Antusias, dan ikut penasaran.",
 "Coba taruh HP, tatap dia, lalu tanya, wah, gimana ceritanya?",
 "Kirim ke pasanganmu, dan follow kawan emosi. Soalnya, siapa sih yang mau,",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.8, 5.0, 5.0, 4.6, 4.4, 5.0]
SEND_CTA = "Kirim ke pasanganmu!"

TEXTS = [
 [(0, ["Cerita *kabar* *baik*,", "dijawab *\"oh,* *bagus\"*?"])],
 [(0, ["Kayak *balon*", "langsung *kempes*"]), (0.55, ["*Wajar* kalau", "kamu kecewa"])],
 [(0, ["Riset *2006*:", "*79* *pasangan* direkam"]), (0.55, ["saat berbagi kabar", "*baik* dan *buruk*"])],
 [(0, ["Respons ke *kabar* *baik*"]), (0.36, ["lebih erat kaitannya", "dengan *kondisi* *hubungan*"])],
 [(0, ["Namanya respons", "*aktif-konstruktif*"]), (0.58, ["*Antusias* &", "ikut *penasaran*"])],
 [(0, ["Taruh *HP*,", "*tatap* dia"]), (0.45, ["Tanya: *\"Wah,* *gimana*", "*ceritanya?\"*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Siapa sih yang *mau*..."])],
]
B2 = 0.0

CAPTION = """Lagi semangat cerita kabar baik, eh cuma dijawab "oh, bagus"? 🎈

Wajar kalau rasanya kempes. Dalam riset Gable, Gonzaga & Strachman (2006), 79 pasangan direkam saat bergantian membahas kejadian baik dan buruk. Hasilnya, cara pasangan merespons kabar baik lebih erat kaitannya dengan kondisi hubungan mereka daripada cara merespons kabar buruk. Riset Gable dkk. (2004) juga menemukan: pasangan yang biasa menanggapi kabar baik dengan antusias berkaitan dengan hubungan yang lebih intim dan memuaskan.

Respons seperti ini disebut aktif-konstruktif: antusias, hadir, dan ikut penasaran. Catatan: temuan ini soal kaitan, bukan vonis. Sekali dijawab datar bukan berarti hubunganmu buruk, bisa jadi dia lagi capek 🤍

💡 Tips pas dia bawa kabar baik:
1. Taruh HP sebentar dan tatap dia.
2. Tanya lanjutannya: "Wah, gimana ceritanya?"
3. Ikut rayakan: "Kamu memang udah kerja keras buat ini!"
4. Lagi capek? Jujur aja: "Aku seneng dengernya, nanti ceritain lengkap ya."

Kabar baik apa yang terakhir kamu ceritain ke seseorang? Tulis di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #tipsasmara #hubungansehat #komunikasi #pasangan #faktapsikologi"""

# ---------- karakter ----------
SARI = Person(SKIN[1], HAIR[1], "bun", CORAL, pants="#3A2F5A")      # tokoh utama
RAKA = Person(SKIN[2], HAIR[0], "curly", MINT, pants="#2F3A5A")       # pasangannya
LX, RX, FY = 320, 750, 1180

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

def couple(ctx, gt, ml, mr, al, ar, ll=0.6, lr=-0.6, tl=0.0, tr=0.0, s=66):
    for x in (LX, RX): shadow(ctx, x, FY + 5, 110, 0.3)
    draw_person(ctx, SARI, LX, FY, s, gt, ml, al, look=ll, talk=tl)
    draw_person(ctx, RAKA, RX, FY, s, gt, mr, ar, look=lr, talk=tr, phase=1.1)

def balloon(ctx, x, y, r, k=1.0, gt=0.0, col=PINK, string=230):
    """balon; k 1 = penuh, 0 = kempes."""
    rx, ry = r * (0.62 + 0.38 * k), r * (0.24 + 0.96 * k)
    ctx.move_to(x, y + ry); ctx.curve_to(x + 25 * math.sin(gt * 3), y + ry + string * 0.4, x - 25, y + ry + string * 0.7, x, y + ry + string)
    ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(x, y + ry - 6); ctx.line_to(x - 16, y + ry + 18); ctx.line_to(x + 16, y + ry + 18); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.save(); ctx.translate(x - rx * 0.35, y - ry * 0.4); ctx.rotate(0.5); ctx.scale(rx * 0.13 + 1, ry * 0.25 + 1)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()

CONF = [(random.Random(k).uniform(90, 960), random.Random(k + 99).uniform(0, 1), [CORAL, YELLOW, MINT, SKY, LILAC, PINK][k % 6]) for k in range(34)]
def confetti(ctx, gt, a=1.0):
    for k, (x, ph, col) in enumerate(CONF):
        f = (gt * 0.28 + ph) % 1
        ctx.save(); ctx.translate(x + 20 * math.sin(gt * 2 + k), 380 + 780 * f); ctx.rotate(gt * 3 + k)
        ctx.rectangle(-9, -5, 18, 10); ctx.restore()
        ctx.set_source_rgba(*hexc(col, a * min(1, (1 - f) * 4) * min(1, f * 8))); ctx.fill()

def video_cam(ctx, x, y, gt, a=1.0):
    for dx in (-45, 0, 45):
        ctx.move_to(x, y + 40); ctx.line_to(x + dx, y + 220)
        ctx.set_source_rgba(*hexc(LILAC, a)); ctx.set_line_width(9); ctx.stroke()
    rounded_rect(ctx, x - 75, y - 45, 150, 95, 18); ctx.set_source_rgba(*hexc("#FFF8EC", a)); ctx.fill()
    ctx.move_to(x - 72, y - 8); ctx.line_to(x - 125, y - 40); ctx.line_to(x - 125, y + 45); ctx.line_to(x - 72, y + 14); ctx.close_path()
    ctx.set_source_rgba(*hexc(LILAC, a)); ctx.fill()
    if math.sin(gt * 6) > -0.3:
        ctx.arc(x + 45, y - 18, 12, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FF4D4D", a)); ctx.fill()

def scale_pan(ctx, x, y, w, col):
    ctx.move_to(x - w / 2, y); ctx.curve_to(x - w / 2, y + 70, x + w / 2, y + 70, x + w / 2, y); ctx.close_path()
    ctx.set_source_rgba(*hexc(col)); ctx.fill()

def face_icon(ctx, x, y, r, happy=True):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW if happy else SKY)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1)); ctx.set_line_width(r * 0.12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        ctx.arc(x + sx * r * 0.35, y - r * 0.15, r * 0.1, 0, 2 * math.pi); ctx.fill()
    if happy: ctx.arc(x, y + r * 0.1, r * 0.42, 0.15 * math.pi, 0.85 * math.pi)
    else: ctx.arc(x, y + r * 0.65, r * 0.35, 1.2 * math.pi, 1.8 * math.pi)
    ctx.stroke()

def hook_scene(ctx, gt):
    couple(ctx, gt, "happy", "neutral", ("up", "up"), ("down", "phone"), lr=-0.2)
    text_bubble(ctx, 330, 500, "Aku diterima!", 1.0, 50, YELLOW, tail=-0.3)
    text_bubble(ctx, 790, 610, "oh, bagus.", 1.0, 42, tail=-0.3)
    for k, (x, y) in enumerate([(120, 620), (545, 640), (110, 790)]):
        star4(ctx, x, y + 10 * math.sin(gt * 3 + k), 26, 1.0, (YELLOW, PINK, MINT)[k], gt)

# ---------- adegan ----------
def s1(ctx, t, gt): hook_scene(ctx, gt)

def s2(ctx, t, gt):
    k = 1 - ease_in_out(prog(t, 0.35, 1.5))
    shadow(ctx, 400, FY + 5, 115, 0.3)
    draw_person(ctx, SARI, 400, FY, 70, gt, "sad" if t > 0.6 else "neutral", ("down", "wave") if t < B2 else ("down", "chest"), look=0.7 if t < B2 else 0)
    balloon(ctx, 730, 620 + 490 * (1 - k), 135, k, gt, string=40 + 180 * k)
    if 0.35 < t < 1.6:
        for j in range(4):
            f = (gt * 2 + j / 4) % 1
            ctx.arc(760 + 130 * f, 620 + 490 * (1 - k) + 150 * k + 40 * (j - 1.5) * f, 8 + 10 * f, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - f)); ctx.fill()
    if t >= B2:
        c = pop(t, B2); label_pill(ctx, 540, 470, "Nggak lebay kok", MINT, c, 46)
        heart(ctx, 730, 880 + 8 * math.sin(gt * 3), 44 * c + 0.1, PINK, c)

def s3(ctx, t, gt):
    label_pill(ctx, 540, 430, "79 PASANGAN", LILAC, pop(t, 0.0), 46)
    for i, (x, p, ph) in enumerate(((240, SARI, 0.0), (560, RAKA, 1.1))):
        shadow(ctx, x, FY + 5, 95, 0.3)
        talking = (i == 0) == (t < B2)
        draw_person(ctx, p, x, FY, 60, gt, ("happy" if t < B2 else "sad") if talking else "neutral", ("down", "chest") if talking else ("down", "down"),
                    look=0.6 if i == 0 else -0.6, talk=0.4 + 0.4 * math.sin(gt * 10) if talking else 0, phase=ph)
    video_cam(ctx, 880, 960, gt, pop(t, 0.1))
    if t < B2: 
        face_icon(ctx, 240, 610 + 6 * math.sin(gt * 3), 62 * pop(t, 0.2) + 0.1, True)
    else:
        face_icon(ctx, 560, 610 + 6 * math.sin(gt * 3), 62 * pop(t, B2) + 0.1, False)

def s4(ctx, t, gt):
    # timbangan: kabar baik lebih "berat" kaitannya
    k = ease_in_out(prog(t, 0.4, 1.6)); ang = -0.24 * k + 0.015 * math.sin(gt * 2.5)
    cx, cy = 540, 600; arm = 290
    rounded_rect(ctx, cx - 14, cy, 28, 520, 12); ctx.set_source_rgba(*hexc(LILAC)); ctx.fill()
    rounded_rect(ctx, cx - 150, 1110, 300, 44, 20); ctx.fill()
    ends = []
    for sx in (-1, 1): ends.append((cx + sx * arm * math.cos(ang), cy + sx * arm * math.sin(ang)))
    ctx.move_to(*ends[0]); ctx.line_to(*ends[1]); ctx.set_source_rgba(*hexc(PEACH)); ctx.set_line_width(22)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(cx, cy, 30, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
    for (ex, ey), col, happy, lab in ((ends[0], CORAL, True, "kabar baik"), (ends[1], SKY, False, "kabar buruk")):
        py = ey + 230
        for dx in (-95, 95):
            ctx.move_to(ex, ey); ctx.line_to(ex + dx, py); ctx.set_source_rgba(*hexc(WHITE, 0.7)); ctx.set_line_width(5); ctx.stroke()
        face_icon(ctx, ex, py - 62, 62, happy); scale_pan(ctx, ex, py, 220, col)
        label_pill(ctx, ex, py + 105, lab, col, 1.0, 38)
    if t >= B2:
        c = pop(t, B2)
        heart(ctx, 540, 455 + 6 * math.sin(gt * 4), 58 * c + 0.1, PINK, c)

def s5(ctx, t, gt):
    confetti(ctx, gt, prog(t, 0.0, 0.4))
    couple(ctx, gt, "happy", "happy", ("up", "up"), ("up", "up") if t < B2 else ("chest", "down"),
           tr=0.4 + 0.4 * math.sin(gt * 9) if t >= B2 else 0)
    if t < B2: text_bubble(ctx, 700, 520, "Wah, keren!", pop(t, 0.15), 50, MINT, tail=0.2)
    else: text_bubble(ctx, 690, 520, "Terus, terus?", pop(t, B2, 0.3), 50, MINT, tail=0.2)

def s6(ctx, t, gt):
    # HP diletakkan di meja kecil
    tx = 965
    rounded_rect(ctx, tx - 75, 960, 150, 24, 10); ctx.set_source_rgba(*hexc("#D9A07A")); ctx.fill()
    for dx in (-55, 45): rounded_rect(ctx, tx + dx, 980, 14, 200, 5); ctx.set_source_rgba(*hexc("#B07A5A")); ctx.fill()
    p = ease_in_out(prog(t, 0.25, 0.9)); down = t >= 0.25
    couple(ctx, gt, "happy" if t >= 0.9 else "neutral", "neutral" if t < 0.7 else "happy",
           ("down", "chest") if t >= B2 else ("down", "down"), ("down", "down" if down else "phone"),
           lr=-0.7 if t >= 0.7 else 0.1, tr=(0.4 + 0.4 * math.sin(gt * 9)) if B2 <= t < B2 + 1.6 else 0)
    if down:
        sx, sy = RX + 30, FY - 4.2 * 66
        x = sx + (tx - sx) * p; y = sy + (930 - sy) * p - 120 * math.sin(math.pi * p)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi / 2 * p); phone(ctx, 0, 0, 66, 1.0, 0.2 * (1 - p)); ctx.restore()
    if t >= B2:
        text_bubble(ctx, 620, 520, "Gimana ceritanya?", pop(t, B2), 50, MINT, tail=0.4)
        for k in range(3):
            heart(ctx, 455 + 80 * k, 700 + 12 * math.sin(gt * 3 + k), 22 * pop(t, B2 + 0.3) + 0.1, PINK, pop(t, B2 + 0.3))

def s7(ctx, t, gt): hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
