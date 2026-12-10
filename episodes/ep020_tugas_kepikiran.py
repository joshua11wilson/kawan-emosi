"""Episode 020 — Tugas belum selesai terus kepikiran; menulis rencana spesifik meredakan gangguannya.
Sumber (dicek 10 Des 2026):
(1) Masicampo & Baumeister (2011), "Consider It Done! Plan Making Can Eliminate the Cognitive Effects of
    Unfulfilled Goals", Journal of Personality and Social Psychology 101(4):667-683, doi 10.1037/a0024192
    (abstrak via katalog Primo bib-bvb.de & tuklas.up.edu.ph): "Unfinished goals caused intrusive thoughts during an
    unrelated reading task", "poor performance on an unrelated anagram task"; "Allowing participants to formulate
    specific plans for their unfulfilled goals eliminated the various activation and interference effects."
(2) Psychology Today (Peg Streep, 2013), "Why your to-do list drives you crazy": dengan membuat rencana "that inner
    nag can be turned off, or at least toned down"; "the plan doesn't actually have to be carried out"; catatan:
    perencanaan tidak menurunkan rasa cemas, hanya pikiran yang menyelip.
(3) SciTechDaily (2022) "Boost your productivity with the Zeigarnik effect": ringkasan studi yang sama (rencana kapan &
    bagaimana belajar -> tidak terganggu di tugas melengkapi kata).
(4) Ghibellini & Meier (2025), meta-analisis Zeigarnik/Ovsiankina (Humanities & Social Sciences Communications):
    keunggulan MEMORI tugas yang belum selesai tidak terbukti umum -> narasi TIDAK mengklaim "lebih diingat";
    nama "Zeigarnik" hanya disebut di caption dengan catatan.
Narasi hanya memakai: 2011, Masicampo & Baumeister, tugas belum selesai menyelip di pikiran, rencana spesifik ->
gangguan hilang walau tugas belum dikerjakan, otak cukup tahu kapan & bagaimana. Tips (umum): tulis tugas, kapan,
langkah pertama.
"""
from ke_lib import *

TITLE = "Tugas Belum Selesai Terus Kepikiran?"
YT_TITLE = "Overthinking Tugas Belum Selesai? Coba Tulis Rencana #shorts"
SLUG = "020-tugas-belum-selesai"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan mental sehari-hari"

LINES = [
 "Mau tidur, tapi kerjaan yang belum beres terus kepikiran?",
 "Tenang, otak memang suka nagih urusan yang belum selesai.",
 "Riset Masicampo dan Baumeister, tahun dua ribu sebelas: tugas yang belum selesai terus nyelip di pikiran.",
 "Tapi setelah peserta menulis rencana spesifik, gangguan itu hilang, padahal tugasnya belum dikerjakan.",
 "Ternyata, otak cukup tahu kapan, dan gimana kamu akan ngerjainnya.",
 "Jadi sebelum tidur, tulis tugasnya, kapan dikerjakan, dan langkah pertamanya.",
 "Kirim ke teman yang suka overthinking, dan follow kawan emosi. Jadi, mau tidur,",
]
RATE = "+15%"
MIN_DUR = [3.4, 3.4, 5.6, 5.6, 4.4, 4.8, 4.8]
SEND_CTA = "Kirim ke teman si overthinker!"

TEXTS = [
 [(0, ["Mau *tidur*, tapi kerjaan", "terus *kepikiran*?"])],
 [(0, ["Otak suka *nagih*"]), (0.35, ["urusan yang", "*belum* *selesai*"])],
 [(0, ["*Masicampo* & *Baumeister*", "*2011*"]), (0.45, ["tugas belum selesai", "terus *nyelip* di pikiran"])],
 [(0, ["Tulis *rencana* spesifik:", "gangguan *hilang*"]), (0.55, ["padahal tugasnya", "*belum* dikerjakan"])],
 [(0, ["Otak cukup *tahu*"]), (0.35, ["*kapan* & *gimana*", "kamu ngerjainnya"])],
 [(0, ["Sebelum tidur, *tulis*:"]), (0.3, ["tugas, *kapan*,", "& *langkah* *pertama*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, mau tidur..."])],
]
B2 = 0.0

CAPTION = """Udah mau tidur, tapi kerjaan yang belum beres malah muter-muter di kepala? 😵‍💫

Kamu nggak sendirian. Riset Masicampo & Baumeister (2011, Journal of Personality and Social Psychology) menemukan bahwa tugas yang belum selesai cenderung terus nyelip di pikiran, bahkan bikin peserta kurang fokus di tugas lain. Menariknya, saat peserta diminta menulis rencana yang spesifik untuk tugas itu, gangguan tersebut hilang, padahal tugasnya sendiri belum dikerjakan.

Fenomena "urusan belum selesai terus kepikiran" ini sering dikaitkan dengan Zeigarnik effect, walau riset terbaru menunjukkan efek "lebih diingat"-nya tidak selalu muncul. Yang bisa langsung kamu pakai: menulis rencana yang jelas bisa membantu mengurangi pikiran yang terus menyelip itu.

💡 Tips sebelum tidur:
1. Tulis tugas yang belum selesai.
2. Tentukan kapan kamu akan mengerjakannya.
3. Tulis satu langkah pertama yang kecil dan jelas.

Kalau pikiran yang berputar terus berlangsung lama dan mengganggu tidur atau aktivitasmu, nggak apa-apa cerita ke psikolog atau tenaga kesehatan.

Tugas apa yang paling sering bikin kamu kepikiran? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #overthinking #produktif #tidur #faktapsikologi #selflove"""

# ---------- karakter ----------
NARA = Person(SKIN[1], HAIR[0], "long", LILAC, pants="#3A3F6B")      # tokoh utama
IRA = Person(SKIN[3], HAIR[2], "hijab", PEACH, pants="#2F3A5A", hijab=MINT)


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def moon(ctx, x, y, r, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FFF3C4", a)); ctx.fill()
    ctx.arc(x + r * 0.45, y - r * 0.25, r * 0.85, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#3A2550", a)); ctx.fill()

def window(ctx, x, y, w, h, gt, a=1.0):
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 18); ctx.set_source_rgba(*hexc("#3A2550", a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PEACH, a)); ctx.set_line_width(10); ctx.stroke()
    moon(ctx, x - w * 0.15, y - h * 0.12, w * 0.16, a)
    for k in range(3):
        star4(ctx, x + w * (0.1 + 0.12 * k), y + h * (0.05 + 0.1 * (k % 2)), 9 + 3 * math.sin(gt * 3 + k), a, YELLOW, gt)
    ctx.rectangle(x - 4, y - h / 2, 8, h); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill()

def task_card(ctx, x, y, s, text, col, a=1.0, done=False):
    set_font(ctx, int(30 * s)); e = ctx.text_extents(text); w = e.x_advance + 90 * s; h = 64 * s
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 18 * s); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    bx = x - w / 2 + 18 * s
    rounded_rect(ctx, bx, y - 14 * s, 28 * s, 28 * s, 6 * s); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    if done:
        ctx.move_to(bx + 5 * s, y); ctx.line_to(bx + 12 * s, y + 8 * s); ctx.line_to(bx + 24 * s, y - 9 * s)
        ctx.set_source_rgba(*hexc("#2E9E7A", a)); ctx.set_line_width(5 * s); ctx.stroke()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(bx + 40 * s, y + 10 * s); ctx.show_text(text)

def alert(ctx, x, y, r, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    set_font(ctx, int(r * 1.4)); e = ctx.text_extents("!")
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.move_to(x - e.x_advance / 2, y + r * 0.5); ctx.show_text("!")

def notebook(ctx, x, y, w, h, rows, k, a=1.0, size=34):
    """buku catatan; rows = list (label, isi); k = progres tulisan 0..1."""
    rounded_rect(ctx, x - w / 2 + 10, y - h / 2 + 12, w, h, 22); ctx.set_source_rgba(*hexc(PLUM1, a * 0.5)); ctx.fill()
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, 22); ctx.set_source_rgba(*hexc("#FFF8EC", a)); ctx.fill()
    rounded_rect(ctx, x - w / 2, y - h / 2, 34, h, 12); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    n = len(rows)
    for i, (lab, txt) in enumerate(rows):
        yy = y - h / 2 + (i + 1) * h / (n + 1)
        ctx.rectangle(x - w / 2 + 60, yy + 18, w - 100, 3); ctx.set_source_rgba(*hexc(LILAC, a * 0.6)); ctx.fill()
        q = max(0, min(1, k * n - i))
        if q <= 0:
            continue
        set_font(ctx, size); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.move_to(x - w / 2 + 64, yy + 6); ctx.show_text(lab)
        e = ctx.text_extents(lab)
        s = txt[:int(len(txt) * q + 0.5)]
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - w / 2 + 80 + e.x_advance, yy + 6); ctx.show_text(s)

def pencil(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.7); ctx.scale(s, s)
    ctx.rectangle(-0.12, -1.0, 0.24, 1.0); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.move_to(-0.12, 0); ctx.line_to(0.12, 0); ctx.line_to(0, 0.3); ctx.close_path()
    ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill()
    ctx.rectangle(-0.12, -1.12, 0.24, 0.14); ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.restore()

TASKS = [("Laporan", CORAL), ("Balas chat", SKY), ("Tugas kuliah", MINT), ("Bayar tagihan", PEACH)]
TASK_POS = [(220, 520), (840, 560), (200, 760), (870, 800)]

def hook_scene(ctx, gt):
    """Nara di kamar malam hari, pakai piyama, dikelilingi kartu tugas yang belum beres."""
    window(ctx, 540, 520, 300, 240, gt)
    # kasur
    rounded_rect(ctx, 250, 1080, 580, 110, 30); ctx.set_source_rgba(*hexc("#6B4C8A")); ctx.fill()
    rounded_rect(ctx, 270, 1050, 170, 60, 26); ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.fill()
    shadow(ctx, 540, 1195, 120, 0.3)
    draw_person(ctx, NARA, 540, 1190, 64, gt, "worried", ("think", "cover"), look=0.0)
    for k, ((lab, col), (x, y)) in enumerate(zip(TASKS, TASK_POS)):
        yy = y + 10 * math.sin(gt * 2.5 + k)
        task_card(ctx, x, yy, 0.95, lab, col)
        alert(ctx, x + 105, yy - 34, 18 + 2 * math.sin(gt * 6 + k))
    sweat(ctx, 625, 700 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 540, 1195, 115, 0.3)
    draw_person(ctx, NARA, 540, 1190, 64, gt, "calm" if t > B2 else "worried", ("chest", "down"), look=0.0)
    q = min(1, ease_back(prog(t, 0.05, 0.4)))
    text_bubble(ctx, 540, 470, "Eh, yang itu belum, lho!", size=42, a=min(1, q), thought=True, tail=0)
    if t >= B2:
        for k, ((lab, col), (x, y)) in enumerate(zip(TASKS, TASK_POS[:2] + [(190, 960), (890, 960)])):
            c = min(1, ease_back(prog(t, B2 + 0.08 * k, B2 + 0.08 * k + 0.35)))
            if c > 0.02:
                yy = y + 60 + 8 * math.sin(gt * 3 + k)
                task_card(ctx, x, yy, 0.85 * c + 0.05, lab, col, min(1, c))

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 430, "MASICAMPO & BAUMEISTER, 2011", LILAC, p, size=36)
    shadow(ctx, 720, 1195, 105, 0.3)
    draw_person(ctx, NARA, 720, 1190, 60, gt, "neutral" if t < B2 else "worried", ("phone", "down"), look=-0.4)
    # buku bacaan di tangan -> tugas lain
    q = min(1, ease_back(prog(t, 0.1, 0.45)))
    rounded_rect(ctx, 150, 620, 280, 200, 18); ctx.set_source_rgba(*hexc("#FFF8EC", min(1, q))); ctx.fill()
    for r in range(5):
        ctx.rectangle(180, 655 + 32 * r, 220 - 30 * (r % 2), 8); ctx.set_source_rgba(*hexc(LILAC, min(1, q))); ctx.fill()
    label_pill(ctx, 290, 580, "Tugas lain", SKY, min(1, q), size=32)
    if t >= B2:
        for k, (lab, col) in enumerate(TASKS[:3]):
            c = min(1, ease_back(prog(t, B2 + 0.1 * k, B2 + 0.1 * k + 0.35)))
            x = (230, 420, 300)[k]; y = (900, 990, 1080)[k] + 8 * math.sin(gt * 3 + k)
            task_card(ctx, x, y, 0.8 * c + 0.05, lab, col, min(1, c))
            alert(ctx, x + 95, y - 30, 15 * c + 0.1, min(1, c))

def s4(ctx, t, gt):
    rows = [("Laporan", " Sabtu 09.00")]
    k = prog(t, 0.05, 0.45)
    notebook(ctx, 330, 760, 480, 300, rows, k, size=34)
    if k < 1:
        pencil(ctx, 300 + 220 * k, 730, 80)
    shadow(ctx, 820, 1195, 100, 0.3)
    draw_person(ctx, NARA, 820, 1190, 58, gt, "calm" if t < B2 else "happy", ("down", "chest"), look=-0.5)
    # kartu tugas memudar
    fade = 1 - prog(t, 0.2, 0.55)
    for j, ((lab, col), (x, y)) in enumerate(zip(TASKS, [(200, 480), (800, 480), (240, 1060), (500, 1110)])):
        if fade > 0.02:
            task_card(ctx, x, y - 40 * (1 - fade), 0.75, lab, col, fade)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        label_pill(ctx, 330, 1020, "Belum dikerjakan", PEACH, min(1, c), size=34)
        for j in range(3):
            star4(ctx, 700 + 70 * j, 560 + 12 * math.sin(gt * 4 + j), 20 * c, min(1, c), YELLOW, gt)

def calendar(ctx, x, y, s, gt, a=1.0):
    ctx.new_path()
    rounded_rect(ctx, x - s, y - s * 0.8, 2 * s, 1.8 * s, 20); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    rounded_rect(ctx, x - s, y - s * 0.8, 2 * s, 0.45 * s, 20); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    for r in range(3):
        for c in range(4):
            cx = x - s * 0.72 + c * s * 0.48; cy = y - s * 0.05 + r * s * 0.42
            hit = (r == 1 and c == 2)
            ctx.arc(cx, cy, s * (0.14 if hit else 0.08), 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(MINT if hit else LILAC, a)); ctx.fill()

def clock(ctx, x, y, r, gt, a=1.0):
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(SKY, a)); ctx.set_line_width(10); ctx.stroke()
    ang = gt * 1.5
    ctx.move_to(x, y); ctx.line_to(x + r * 0.7 * math.sin(ang), y - r * 0.7 * math.cos(ang))
    ctx.move_to(x, y); ctx.line_to(x, y - r * 0.45)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(8); ctx.stroke()

def s5(ctx, t, gt):
    shadow(ctx, 540, 1195, 115, 0.3)
    draw_person(ctx, NARA, 540, 1190, 64, gt, "happy", ("chest", "down"), look=0.0)
    q = min(1, ease_back(prog(t, 0.0, 0.35)))
    text_bubble(ctx, 540, 470, "Oke, udah ada rencananya.", size=40, a=min(1, q), thought=True, tail=0)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        calendar(ctx, 220, 760 + 8 * math.sin(gt * 3), 110 * c + 0.1, gt, min(1, c))
        label_pill(ctx, 220, 940, "KAPAN", MINT, min(1, c), size=34)
        c2 = min(1, ease_back(prog(t, B2 + 0.12, B2 + 0.47)))
        clock(ctx, 860, 760 + 8 * math.sin(gt * 3 + 1), 95 * c2 + 0.1, gt, min(1, c2))
        label_pill(ctx, 860, 940, "GIMANA", SKY, min(1, c2), size=34)

def s6(ctx, t, gt):
    rows = [("Tugas:", " Laporan"), ("Kapan:", " Sabtu 09.00"), ("Langkah 1:", " buka file")]
    k = prog(t, B2, B2 + 0.55) if t >= B2 else 0.0
    notebook(ctx, 400, 760, 600, 420, rows, k, size=36)
    if 0 < k < 1:
        pencil(ctx, 420 + 160 * ((k * 3) % 1), 600 + 280 * k, 80)
    shadow(ctx, 900, 1195, 90, 0.3)
    draw_person(ctx, NARA, 900, 1190, 52, gt, "happy", ("down", "point"), look=-0.6)
    q = min(1, ease_back(prog(t, 0.05, 0.35)))
    moon(ctx, 880, 470, 50 * q + 0.1, min(1, q))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
