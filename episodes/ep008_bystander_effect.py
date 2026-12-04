"""Episode 008 — Bystander effect: makin banyak orang yang melihat, makin kecil peluang tiap orang menolong.
Sumber utama: Darley, J. M. & Latané, B. (1968). "Bystander intervention in emergencies: Diffusion of responsibility."
J Pers Soc Psychol 8(4):377-383. Mahasiswa NYU mendengar lewat interkom seorang peserta lain seolah mengalami
serangan kejang (rekaman). Tabel 1, "% responding by end of fit": merasa sendirian (2 orang) 85%, mengira ada
1 orang lain 62%, mengira ada 4 orang lain 31%. Penjelasan: diffusion of responsibility.
Dicek di: (1) teks asli makalah (is.muni.cz PDF): "Eighty-five percent of the subjects who thought they alone knew
of the victim's plight ... only 31% of those who thought four other bystanders were present did so."
(2) Fischer dkk. (2011), Psychological Bulletin 137(4):517-537, meta-analisis >7.700 partisipan, 105 effect size:
kehadiran orang lain menurunkan kemungkinan menolong (g = -0.35); efek melemah di situasi yang jelas berbahaya.
(3) Wikipedia "Bystander effect" + PsyPost: Philpot dkk. (2020, American Psychologist), rekaman CCTV >200 konflik
publik di Inggris, Belanda, Afrika Selatan: di sekitar 9 dari 10 kejadian setidaknya satu orang menolong ->
dipakai di caption sebagai nuansa (orang pada dasarnya mau menolong).
Tips menunjuk satu orang: konsisten dengan difusi tanggung jawab; studi ruang obrolan (Markey 2000, dikutip
Wikipedia) — bantuan lebih cepat bila korban menyebut nama orang tertentu.
"""
from ke_lib import *

TITLE = "Kenapa Di Keramaian Orang Malah Diam?"
YT_TITLE = "Bystander Effect: Kenapa Orang Diam Saat Ada yang Butuh Tolong #shorts"
SLUG = "008-bystander-effect"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Fakta/efek psikologi unik"

LINES = [
 "Pernah nggak, ada orang jatuh di keramaian, tapi semua cuma diam?",
 "Tenang, biasanya bukan karena orangnya jahat.",
 "Tahun 1968, Darley dan Latané bikin eksperimen, seolah ada orang kejang lewat interkom.",
 "Yang merasa sendirian, 85 persen cari bantuan. Yang mengira ada empat orang lain, cuma 31 persen.",
 "Ini bystander effect. Tanggung jawab terasa kebagi, semua mikir, pasti ada yang nolong.",
 "Jadi kalau butuh bantuan, tunjuk satu orang. Kak baju biru, tolong saya!",
 "Kirim ke temanmu, dan follow kawan emosi. Nah, pernah nggak,",
]
RATE = "+15%"
MIN_DUR = [3.6, 2.6, 4.4, 5.6, 4.8, 4.2, 4.0]
SEND_CTA = "Kirim ke teman kamu!"

TEXTS = [
 [(0, ["Ada yang *jatuh*,", "kok *semua* *diam?*"])],
 [(0, ["Tenang..."]), (0.3, ["biasanya *bukan* karena", "orangnya *jahat*"])],
 [(0, ["Eksperimen *1968*", "*Darley* & *Latané*"]), (0.5, ["seolah ada orang", "*kejang* lewat *interkom*"])],
 [(0, ["Merasa *sendirian*:", "*85%* cari bantuan"]), (0.5, ["Kira ada *4* orang lain:", "cuma *31%*"])],
 [(0, ["*Bystander* *effect*"]), (0.35, ["tanggung jawab *kebagi*,", "\"pasti ada yang *nolong*\""])],
 [(0, ["Butuh bantuan?", "*Tunjuk* *satu* *orang*"]), (0.5, ["\"Kak baju *biru*,", "*tolong* saya!\""])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *pernah* *nggak...*"])],
]
B2 = 0.0
STORY_TIME = 1.0
STORY_TEXT = ["Ada yang *jatuh*,", "kok *semua* *diam?*"]

CAPTION = """Pernah lihat ada orang jatuh di tempat ramai, tapi semua orang cuma diam? 🤔

Biasanya bukan karena orangnya jahat. Tahun 1968, psikolog John Darley dan Bibb Latané membuat eksperimen: mahasiswa mendengar lewat interkom seolah ada peserta lain yang mengalami kejang. Yang merasa hanya dirinya yang mendengar, 85% bergerak cari bantuan. Yang mengira ada 4 orang lain juga mendengar, cuma 31%. Ini disebut bystander effect: tanggung jawab terasa terbagi, jadi semua mikir "pasti ada yang nolong". Meta-analisis Fischer dkk. (2011) terhadap lebih dari 7.700 partisipan juga menemukan efek ini, walau melemah saat situasinya jelas berbahaya.

Kabar baiknya: rekaman CCTV kejadian nyata (Philpot dkk., 2020) menunjukkan di sekitar 9 dari 10 konflik di tempat umum, ada orang yang turun tangan. Kita pada dasarnya mau menolong, cuma kadang ragu siapa yang harus mulai.

💡 Tips: kalau kamu butuh bantuan, tunjuk satu orang secara spesifik ("Kak yang baju biru, tolong telepon ambulans!"). Kalau kamu yang melihat, jangan menunggu orang lain: tanya "kamu nggak apa-apa?" atau hubungi petugas.

Kamu pernah jadi yang menolong, atau yang ragu-ragu? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #bystandereffect #faktapsikologi #psikologisosial #salingtolong #peduli"""

# ---------- karakter & properti ----------
NARA = Person(SKIN[1], HAIR[0], "curly", CORAL, pants="#2F3A5A")
KORBAN = Person(SKIN[2], HAIR[3], "short", PEACH, pants="#3A3F6B")
BIRU = Person(SKIN[0], HAIR[1], "short", SKY, pants="#2F3A5A")
CROWD = [
    Person(SKIN[3], HAIR[2], "spiky", MINT, pants="#3B3355"),
    Person(SKIN[0], HAIR[1], "hijab", PEACH, pants="#3A3F6B", hijab=PINK),
    BIRU,
    Person(SKIN[2], HAIR[0], "bun", LILAC, pants="#2F3A5A"),
]

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, h * 0.45); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    tx = x + tail * w * 0.22
    ctx.move_to(tx - 16, y + h / 2 - 4); ctx.line_to(tx + tail * 10, y + h / 2 + 34); ctx.line_to(tx + 16, y + h / 2 - 4)
    ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def qmark(ctx, x, y, size, a=1.0, col=WHITE):
    set_font(ctx, size); e = ctx.text_extents("?")
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y); ctx.show_text("?")

def fallen(ctx, x, y, s, gt):
    """orang yang terjatuh (berbaring miring), tas & jeruk berserakan."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-math.pi / 2 + 0.08)
    draw_person(ctx, KORBAN, 0, 0, s, gt, "worried", ("think", "up"), bob=0.0)
    ctx.restore()
    rounded_rect(ctx, x + 6.5 * s, y - 70, 90, 70, 14); ctx.set_source_rgba(*hexc("#8E6A9E")); ctx.fill()
    for k, (dx, dy) in enumerate(((7.0, 10), (8.3, -5), (5.6, 25))):
        ctx.arc(x + dx * s, y + dy, 20, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PEACH)); ctx.fill()

def crowd_scene(ctx, gt, nara_mood="worried", qs=True):
    """kerumunan berdiri diam di sekitar orang yang jatuh."""
    xs = [150, 330, 750, 930]
    for k, (p, x) in enumerate(zip(CROWD, xs)):
        shadow(ctx, x, 1035, 70, 0.25)
        draw_person(ctx, p, x, 1030, 46, gt, "worried" if k % 2 else "neutral",
                    ("down", "phone") if k in (0, 3) else ("down", "down"), look=0.4 if x < 540 else -0.4, phase=k)
        if qs:
            qmark(ctx, x + 40, 640 + 10 * math.sin(gt * 3 + k), 70, 0.9)
    shadow(ctx, 540, 1185, 220, 0.3)
    fallen(ctx, 440, 1170, 40, gt)
    sweat(ctx, 330, 1080 + 8 * ((gt * 1.5) % 1), 16, 0.85)
    shadow(ctx, 540, 1035, 80, 0.3)
    draw_person(ctx, NARA, 540, 1030, 56, gt, nara_mood, ("think", "down"), look=0.0)

def speaker(ctx, x, y, s, gt, a=1.0):
    rounded_rect(ctx, x - s, y - 1.3 * s, 2 * s, 2.6 * s, 0.3 * s); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    for k, r in enumerate((0.6, 0.35)):
        ctx.arc(x, y + (-0.5 if k else 0.4) * s, r * s, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc("#3A2550", a)); ctx.fill()
    for j in range(3):
        ph = (gt * 1.2 + j / 3) % 1
        ctx.arc(x, y, s * (1.6 + ph * 1.6), -0.6, 0.6)
        ctx.set_source_rgba(*hexc(YELLOW, a * (1 - ph))); ctx.set_line_width(10); ctx.stroke()

def warn(ctx, x, y, s, a=1.0):
    ctx.move_to(x, y - s); ctx.line_to(x + s * 1.1, y + s * 0.8); ctx.line_to(x - s * 1.1, y + s * 0.8); ctx.close_path()
    ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    set_font(ctx, int(s * 1.2)); e = ctx.text_extents("!")
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + s * 0.6); ctx.show_text("!")

# ---------- adegan ----------
def s1(ctx, t, gt):
    crowd_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    after = t >= B2
    crowd_scene(ctx, gt, "calm" if after else "worried", qs=not after)
    if after:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k, x in enumerate((150, 330, 750, 930)):
            heart(ctx, x + 10, 650 + 10 * math.sin(gt * 3 + k), 34 * p + 0.1, PINK)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    # bilik eksperimen
    rounded_rect(ctx, 140, 470, 800 * p + 1, 640, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9)); ctx.fill()
    label_pill(ctx, 540, 470, "LAB 1968", LILAC, min(1, p))
    shadow(ctx, 360, 1105, 100, 0.3)
    draw_person(ctx, NARA, 360, 1100, 56, gt, "shock" if t >= B2 else "neutral",
                ("cover", "down") if t >= B2 else ("down", "down"), look=0.5)
    speaker(ctx, 740, 760, 60, gt, min(1, p))
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 740, 580, "Tolong...!", a=min(1, q), size=46, tail=1)
        warn(ctx, 740, 950 + 6 * math.sin(gt * 6), 50 * q + 0.1)

def bar(ctx, x, y_base, h, col, val, pct, n_people, gt, a=1.0):
    rounded_rect(ctx, x - 90, y_base - h, 180, h + 1, 20); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    if pct > 0.2:
        set_font(ctx, 64); txt = f"{int(round(val * pct))}%"; e = ctx.text_extents(txt)
        ctx.set_source_rgba(*hexc(WHITE, a)); ctx.move_to(x - e.x_advance / 2, y_base - h - 24); ctx.show_text(txt)
    for j in range(n_people):
        people_icon(ctx, x - (n_people - 1) * 30 + j * 60, y_base + 70, 22, WHITE if j == 0 else LILAC, a)

def s4(ctx, t, gt):
    yb = 1060
    p1 = ease_out(prog(t, 0.1, 1.0))
    bar(ctx, 320, yb, 520 * 0.85 * p1, MINT, 85, p1, 1, gt)
    if t >= B2:
        p2 = ease_out(prog(t, B2, B2 + 0.9))
        bar(ctx, 760, yb, 520 * 0.31 * p2, CORAL, 31, p2, 5, gt)
    ctx.set_source_rgba(*hexc(WHITE, 0.6)); ctx.rectangle(160, yb, 760, 5); ctx.fill()

def s5(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    cx, cy, r = 540, 720, 210 * p + 1
    cols = [MINT, PEACH, SKY, LILAC, CORAL]
    split = prog(t, B2, B2 + 0.6) if t >= B2 else 0
    for k in range(5):
        a0 = -math.pi / 2 + k * 2 * math.pi / 5; a1 = a0 + 2 * math.pi / 5
        mid = (a0 + a1) / 2; off = 50 * split
        ox, oy = cx + off * math.cos(mid), cy + off * math.sin(mid)
        ctx.move_to(ox, oy); ctx.arc(ox, oy, r, a0, a1); ctx.close_path()
        ctx.set_source_rgba(*hexc(cols[k])); ctx.fill()
    if split > 0.3:
        for k in range(5):
            mid = -math.pi / 2 + (k + 0.5) * 2 * math.pi / 5
            draw_bust(ctx, ([NARA] + CROWD)[k], cx + 330 * math.cos(mid), cy + 330 * math.sin(mid) + 50, 32, gt,
                      "neutral", phase=k)
    elif p > 0.8:
        for k, txt in enumerate(("TANGGUNG", "JAWAB")):
            set_font(ctx, 52); e = ctx.text_extents(txt)
            ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(cx - e.x_advance / 2, cy - 10 + k * 62); ctx.show_text(txt)

def s6(ctx, t, gt):
    # Nara (sekarang yang butuh bantuan) menunjuk satu orang: si baju biru
    shadow(ctx, 300, 1185, 110, 0.3); shadow(ctx, 800, 1185, 100, 0.3)
    after = t >= B2
    draw_person(ctx, NARA, 300, 1180, 64, gt, "worried" if not after else "calm", ("down", "point"), look=0.4,
                talk=(0.5 + 0.5 * math.sin(gt * 9)) if after else 0)
    draw_person(ctx, BIRU, 800, 1180, 62, gt, "shock" if not after else "happy",
                ("chest", "down") if not after else ("wave", "down"), look=-0.4, phase=1.1)
    spotlight(ctx, 800, 380, 800, 1180, 170, 0.35 + 0.1 * math.sin(gt * 3))
    if not after:
        star4(ctx, 800, 470 + 8 * math.sin(gt * 3), 30, 0.9, YELLOW, gt)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 340, 520, "Kak baju biru, tolong!", a=min(1, p), size=40, tail=-1)
        text_bubble(ctx, 790, 650, "Siap, aku bantu!", a=min(1, prog(t, B2 + 0.5, B2 + 0.8)), size=40, tail=1)

def s7(ctx, t, gt):
    crowd_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
