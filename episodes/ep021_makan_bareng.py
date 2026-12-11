"""Episode 021 — Makan bareng keluarga & kesehatan mental remaja.
Sumber (dicek 11 Des 2026):
(1) Elgar, Craig & Trites (2013), "Family dinners, communication, and mental health in Canadian adolescents",
    Journal of Adolescent Health (PMID 23299005). Rilis McGill Newsroom (20 Mar 2013) & ScienceDaily (23 Mar 2013),
    WUFT News (5 Apr 2013): sampel "26,069 adolescents aged 11 to 15 years" (HBSC Kanada 2010); "More frequent family
    dinners related to fewer emotional and behavioural problems, greater emotional well-being ... higher life
    satisfaction"; "each additional dinner related to significantly better mental health"; manfaat tetap ada
    "regardless of whether or not they feel they can easily talk to their parents"; sama untuk gender, usia, ekonomi.
(2) Harrison dkk. (2015), tinjauan sistematis 14 studi, Canadian Family Physician 61(2):e96-e106: makan bersama sering
    berkaitan dengan lebih sedikit gejala depresi dan "increased self-esteem and school success"; asosiasi, bukan sebab.
(3) Snuggs & Harvey (2023), umbrella review 41 tinjauan, Nutrients 15(13):2841: frekuensi makan bersama keluarga
    berkaitan dengan kesehatan mental & kesejahteraan yang lebih baik; sebagian besar studi cross-sectional.
Narasi hanya memakai: 2013, Elgar & tim, 26 ribu remaja Kanada, makin sering makan malam bersama -> kesehatan mental &
kesejahteraan emosi lebih baik (kata "makin ... makin" = hubungan, bukan klaim sebab), tetap berkaitan walau komunikasi
tidak lancar. Tips umum (HP disimpan, satu pertanyaan ringan). Tidak menyebut topik makan/berat badan/diet.
"""
from ke_lib import *

TITLE = "Makan Bareng Keluarga Cuma Formalitas?"
YT_TITLE = "Makan Bareng Keluarga Ternyata Baik untuk Mental #shorts"
SLUG = "021-makan-bareng-keluarga"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips keluarga"

LINES = [
 "Makan bareng keluarga, kerasa cuma formalitas?",
 "Padahal, momen sederhana ini ternyata berarti banyak.",
 "Riset Elgar dan tim, tahun dua ribu tiga belas, terhadap dua puluh enam ribu remaja di Kanada:",
 "makin sering makan malam bareng keluarga, makin baik kesehatan mental dan kesejahteraan emosinya.",
 "Bahkan, kaitannya tetap ada, walau ngobrolnya nggak selalu lancar.",
 "Coba, simpan HP pas makan, dan tanya satu hal ringan tentang hari mereka.",
 "Kirim ke keluargamu, dan follow kawan emosi. Jadi, makan bareng keluarga,",
]
RATE = "+15%"
MIN_DUR = [3.4, 3.6, 5.6, 5.6, 4.4, 4.8, 4.6]
SEND_CTA = "Kirim ke grup keluargamu!"

TEXTS = [
 [(0, ["Makan bareng keluarga,", "cuma *formalitas*?"])],
 [(0, ["Momen *sederhana*"]), (0.4, ["ternyata *berarti*", "*banyak*"])],
 [(0, ["*Elgar* & tim, *2013*"]), (0.45, ["*26* *ribu* remaja", "di *Kanada*"])],
 [(0, ["Makin *sering* makan", "malam bareng keluarga"]), (0.5, ["makin *baik* kesehatan", "*mental* & emosinya"])],
 [(0, ["Kaitannya *tetap* *ada*"]), (0.4, ["walau ngobrolnya", "nggak selalu *lancar*"])],
 [(0, ["*Simpan* *HP* pas makan"]), (0.45, ["tanya *satu* hal ringan", "tentang *hari* mereka"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, makan bareng..."])],
]
B2 = 0.0

CAPTION = """Makan bareng keluarga, tapi semua sibuk sama HP masing-masing? Kerasa cuma formalitas? 🍽️

Ternyata momen sederhana ini berarti banyak. Riset Elgar, Craig & Trites (2013, Journal of Adolescent Health) terhadap 26.069 remaja usia 11–15 tahun di Kanada menemukan: makin sering makan malam bersama keluarga, makin baik kesehatan mental dan kesejahteraan emosi mereka, dan kaitannya tetap ada walau remaja merasa nggak gampang ngobrol dengan orang tua. Tinjauan 14 studi oleh Harrison dkk. (2015) juga mengaitkan makan bersama dengan rasa percaya diri yang lebih tinggi.

Catatan: ini temuan hubungan, bukan bukti sebab-akibat. Yang kemungkinan berperan adalah waktu bersama dan perhatiannya, bukan menunya.

💡 Coba mulai dari yang kecil:
1. Simpan HP selama makan.
2. Tanya satu hal ringan, misalnya "Hari ini ada yang seru nggak?"
3. Nggak harus tiap hari, sarapan atau makan akhir pekan juga bisa jadi momen bareng.

Biasanya keluargamu makan bareng berapa kali seminggu? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #keluarga #tipskeluarga #parenting #remaja #faktapsikologi"""

# ---------- karakter ----------
SARI = Person(SKIN[1], HAIR[0], "long", CORAL, pants="#3A3F6B")       # tokoh utama
IBU = Person(SKIN[2], HAIR[1], "hijab", MINT, pants="#2F3A5A", hijab=LILAC)
AYAH = Person(SKIN[2], HAIR[2], "short", SKY, pants="#2F3A5A")
ADIK = Person(SKIN[3], HAIR[0], "spiky", PEACH)


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def lamp(ctx, x, y, gt, a=1.0):
    ctx.move_to(x, 300); ctx.line_to(x, y - 40); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x - 90, y + 20); ctx.line_to(x - 40, y - 40); ctx.line_to(x + 40, y - 40); ctx.line_to(x + 90, y + 20)
    ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.save(); ctx.translate(x, y + 20); ctx.scale(260, 90 + 6 * math.sin(gt * 2))
    ctx.arc(0, 0, 1, 0, math.pi); ctx.restore(); ctx.set_source_rgba(*hexc("#FFF3C4", a * 0.12)); ctx.fill()

def table(ctx, x, y, w, a=1.0):
    rounded_rect(ctx, x - w / 2, y, w, 70, 20); ctx.set_source_rgba(*hexc("#B07A5A", a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 - 10, y - 14, w + 20, 34, 14); ctx.set_source_rgba(*hexc("#D9A07A", a)); ctx.fill()
    for sx in (-1, 1):
        rounded_rect(ctx, x + sx * (w / 2 - 70) - 18, y + 60, 36, 200, 10)
        ctx.set_source_rgba(*hexc("#8C5A40", a)); ctx.fill()

def plate(ctx, x, y, s=1.0, a=1.0, col=MINT):
    ctx.save(); ctx.translate(x, y); ctx.scale(70 * s, 22 * s)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.save(); ctx.translate(x, y - 6 * s); ctx.scale(40 * s, 14 * s)
    ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def steam(ctx, x, y, gt, a=1.0):
    for k in range(3):
        ph = (gt * 0.8 + k / 3) % 1
        ctx.move_to(x - 30 + 30 * k, y - 20 - 60 * ph)
        ctx.curve_to(x - 45 + 30 * k, y - 40 - 60 * ph, x - 15 + 30 * k, y - 55 - 60 * ph, x - 30 + 30 * k, y - 75 - 60 * ph)
        ctx.set_source_rgba(*hexc(WHITE, a * 0.5 * (1 - ph))); ctx.set_line_width(6); ctx.stroke()

SEATS = [(IBU, 240, 1010, 80, 0.0), (SARI, 540, 1000, 90, 1.1), (AYAH, 840, 1010, 80, 2.2)]

def family_table(ctx, gt, moods, phones=1.0, look=None, talk=(0, 0, 0)):
    lamp(ctx, 540, 520, gt)
    for k, (p, x, y, s, ph) in enumerate(SEATS):
        lk = look[k] if look else 0.0
        draw_bust(ctx, p, x, y, s, gt, moods[k], look=lk, talk=talk[k], phase=ph)
    table(ctx, 540, 1000, 900)
    for k, (p, x, y, s, ph) in enumerate(SEATS):
        plate(ctx, x, 985, 1.0, 1.0, (CORAL, YELLOW, MINT)[k])
        if phones > 0.02:
            phone(ctx, x + 10, 955 - 6 * math.sin(gt * 2 + k), 95, phones, 0.6 + 0.4 * math.sin(gt * 4 + k))
    steam(ctx, 540, 960, gt)

def hook_scene(ctx, gt):
    """Keluarga di meja makan, semua menatap HP masing-masing."""
    family_table(ctx, gt, ("neutral", "worried", "neutral"), phones=1.0, look=(0.3, 0.0, -0.3))
    for k, (p, x, y, s, ph) in enumerate(SEATS):
        set_font(ctx, 46); ctx.set_source_rgba(*hexc(WHITE, 0.6 + 0.3 * math.sin(gt * 3 + k)))
        ctx.move_to(x - 30, 600 - (40 if k == 1 else 0)); ctx.show_text("...")

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    ph = 1 - prog(t, 0.05, 0.35)
    happy = t > 0.3
    family_table(ctx, gt, ("happy",) * 3 if happy else ("neutral", "worried", "neutral"), phones=ph,
                 look=(0.4, 0.0, -0.4), talk=(0, 0.6 if happy else 0, 0))
    if t >= B2:
        for k in range(5):
            c = min(1, ease_back(prog(t, B2 + 0.08 * k, B2 + 0.08 * k + 0.35)))
            yy = 620 - 60 * ((gt * 0.5 + k * 0.2) % 1)
            heart(ctx, 200 + 170 * k, yy, 26 * c + 0.1, (PINK, CORAL, PEACH, PINK, CORAL)[k], min(1, c))

def map_pin(ctx, x, y, s, a=1.0):
    ctx.move_to(x, y); ctx.curve_to(x - s, y - s, x - s, y - 2.2 * s, x, y - 2.2 * s)
    ctx.curve_to(x + s, y - 2.2 * s, x + s, y - s, x, y); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.arc(x, y - 1.45 * s, s * 0.38, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 430, "ELGAR, CRAIG & TRITES, 2013", LILAC, min(1, p), size=36)
    shadow(ctx, 860, 1195, 90, 0.3)
    draw_person(ctx, SARI, 860, 1190, 56, gt, "neutral" if t < B2 else "happy", ("down", "point"), look=-0.5)
    q = min(1, ease_back(prog(t, 0.1, 0.45)))
    rounded_rect(ctx, 110, 560, 560, 300, 26); ctx.set_source_rgba(*hexc("#FFF8EC", min(1, q))); ctx.fill()
    set_font(ctx, 40); ctx.set_source_rgba(*hexc(PLUM1, min(1, q))); ctx.move_to(150, 630); ctx.show_text("Survei di sekolah")
    for r in range(3):
        ctx.rectangle(150, 680 + 50 * r, 470 - 80 * (r % 2), 14); ctx.set_source_rgba(*hexc(LILAC, min(1, q))); ctx.fill()
    if t >= B2:
        for k in range(18):
            c = min(1, ease_back(prog(t, B2 + 0.02 * k, B2 + 0.02 * k + 0.3)))
            col = (CORAL, MINT, SKY, PEACH, LILAC, PINK)[k % 6]
            people_icon(ctx, 150 + 85 * (k % 6), 960 + 95 * (k // 6) + 4 * math.sin(gt * 3 + k), 30 * c + 0.1, col, min(1, c))
        c = min(1, ease_back(prog(t, B2 + 0.2, B2 + 0.5)))
        map_pin(ctx, 860, 520 + 6 * math.sin(gt * 3), 50 * c + 0.1, min(1, c))
        label_pill(ctx, 860, 600, "KANADA", MINT, min(1, c), size=34)

def s4(ctx, t, gt):
    # grafik: makan malam bersama per minggu -> kesehatan mental
    x0, y0 = 150, 1060
    ctx.move_to(x0, 520); ctx.line_to(x0, y0); ctx.line_to(x0 + 560, y0)
    ctx.set_source_rgba(*hexc(WHITE, 0.8)); ctx.set_line_width(6); ctx.stroke()
    for k in range(8):
        c = min(1, ease_back(prog(t, 0.05 + 0.05 * k, 0.3 + 0.05 * k)))
        h = (90 + 55 * k) * c
        col = (LILAC, LILAC, SKY, SKY, MINT, MINT, YELLOW, YELLOW)[k]
        rounded_rect(ctx, x0 + 20 + 66 * k, y0 - h, 48, max(1, h), 10); ctx.set_source_rgba(*hexc(col, min(1, c + 0.01))); ctx.fill()
        set_font(ctx, 30); ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.move_to(x0 + 34 + 66 * k, y0 + 40); ctx.show_text(str(k))
    set_font(ctx, 30); ctx.set_source_rgba(*hexc(WHITE, 0.9)); ctx.move_to(x0 + 60, y0 + 85); ctx.show_text("makan bareng / minggu")
    shadow(ctx, 880, 1195, 85, 0.3)
    draw_person(ctx, SARI, 880, 1190, 54, gt, "happy" if t >= B2 else "neutral", ("down", "up" if t >= B2 else "down"), look=-0.5)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        heart(ctx, x0 + 20 + 66 * 7 + 24, y0 - 495 - 50 + 8 * math.sin(gt * 4), 40 * c + 0.1, PINK, min(1, c))
        for j in range(3):
            star4(ctx, 760 + 70 * j, 560 + 12 * math.sin(gt * 4 + j), 20 * c, min(1, c), YELLOW, gt)

def s5(ctx, t, gt):
    lamp(ctx, 540, 520, gt)
    draw_bust(ctx, AYAH, 330, 1010, 84, gt, "neutral" if t < B2 else "happy", look=0.4, phase=2.2)
    draw_bust(ctx, SARI, 750, 1000, 90, gt, "blush", look=-0.4, phase=1.1)
    table(ctx, 540, 1000, 900)
    plate(ctx, 330, 985, 1.0, 1.0, MINT); plate(ctx, 750, 985, 1.0, 1.0, YELLOW)
    steam(ctx, 540, 960, gt)
    q = min(1, ease_back(prog(t, 0.05, 0.35)))
    text_bubble(ctx, 330, 560, "Gimana sekolah?", size=40, a=min(1, q), tail=0)
    q2 = min(1, ease_back(prog(t, 0.25, 0.5)))
    text_bubble(ctx, 760, 590, "Biasa aja...", size=40, a=min(1, q2), tail=0)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        heart(ctx, 540, 800 + 10 * math.sin(gt * 3), 46 * c + 0.1, PINK, min(1, c))
        label_pill(ctx, 540, 450, "Tetap berarti", PEACH, min(1, c), size=36)

def basket(ctx, x, y, a=1.0):
    ctx.move_to(x - 130, y - 70); ctx.line_to(x + 130, y - 70); ctx.line_to(x + 100, y + 60); ctx.line_to(x - 100, y + 60)
    ctx.close_path(); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill()
    for k in range(4):
        ctx.move_to(x - 120 + 6 * k, y - 40 + 25 * k); ctx.line_to(x + 120 - 6 * k, y - 40 + 25 * k)
        ctx.set_source_rgba(*hexc("#D98A5E", a)); ctx.set_line_width(5); ctx.stroke()

def s6(ctx, t, gt):
    lamp(ctx, 540, 520, gt)
    for k, (p, x, y, s, ph) in enumerate(SEATS):
        draw_bust(ctx, p, x, y, s, gt, "happy" if (k != 1 or t >= B2) else "calm", look=(0.4, 0.0, -0.4)[k],
                  talk=0.6 if (k == 1 and t >= B2) else 0, phase=ph)
    table(ctx, 540, 1000, 900)
    for k, (p, x, y, s, ph) in enumerate(SEATS):
        plate(ctx, x, 985, 1.0, 1.0, (CORAL, YELLOW, MINT)[k])
    # HP-HP masuk keranjang di pojok
    basket(ctx, 160, 520)
    for k in range(3):
        c = prog(t, 0.05 + 0.08 * k, 0.3 + 0.08 * k)
        sx, sy = SEATS[k][1], 955
        x = sx + (150 - sx) * ease_back(c) if c < 1 else 130 + 30 * k
        y = sy + (470 - sy) * c
        phone(ctx, x, y, 90, 1.0, 0.3)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.35)))
        text_bubble(ctx, 640, 560, "Hari ini ada yang seru?", size=40, a=min(1, q), tail=-1)

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
