"""Episode 003 — Kenapa nada pesan teks gampang disalahpahami (egosentrisme dalam komunikasi tertulis).
Sumber: Kruger, Epley, Parker & Ng (2005), "Egocentrism Over E-Mail: Can We Communicate as Well as We Think?",
Journal of Personality and Social Psychology 89(6):925-936 (30 pasang mahasiswa; pengirim email memperkirakan
±78% pesan sarkas/serius ditangkap benar, kenyataannya 56%, "tidak jauh beda dari kebetulan").
Dicek di: APA Monitor (Winerman, Feb 2006, "E-mails and egos"); AMA "The Miscommunication Medium";
BPS Research Digest (2006, "Oops! How sarcastic emails fall flat": tips membaca pesan dengan nada netral);
NYU Stern (Kruger, 2012: penyebabnya egosentrisme). Tips telepon untuk hal emosional: Epley via APA & AMA.
"""
from ke_lib import *

TITLE = "Kenapa Chat Biasa Dikira Marah?"
YT_TITLE = "Nada Chat Disalahpahami? Ini Kata Psikologi #shorts"
SLUG = "003-nada-chat-disalahpahami"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips berkomunikasi"

LINES = [
 "Pernah kirim chat biasa aja, tapi temanmu malah ngira kamu marah?",
 "Tenang, ini sering banget terjadi.",
 "Riset menemukan, pengirim pesan yakin hampir delapan puluh persen nadanya ditangkap benar.",
 "Kenyataannya, cuma sekitar lima puluh enam persen. Hampir kayak tebak lempar koin!",
 "Ternyata, kita dengar nada pesan di kepala sendiri. Penerima, nggak.",
 "Jadi, baca ulang pesanmu dengan nada datar. Soal perasaan, mending telepon.",
 "Kirim ke teman yang gampang baper, dan follow kawan emosi. Nah, jujur deh,",
]
RATE = "+15%"
MIN_DUR = [3.8, 2.8, 4.6, 4.6, 4.2, 4.4, 4.4]
SEND_CTA = "Kirim ke teman yang gampang baper!"

TEXTS = [
 [(0, ["Chat biasa aja,", "kok dikira *marah?*"]), (0.6, ["*salah* *paham* lagi..."])],
 [(0, ["*Tenang...*"]), (0.3, ["ini *sering* *banget*", "*terjadi*"])],
 [(0, ["Pengirim *yakin*"]), (0.35, ["*±78%* nadanya", "bakal *ditangkap* *benar*"])],
 [(0, ["Kenyataannya", "cuma *56%*"]), (0.55, ["hampir kayak", "*tebak* *lempar* *koin!*"])],
 [(0, ["Nadanya cuma ada", "di *kepala* *kita*"]), (0.6, ["penerima *nggak*", "*dengar* itu"])],
 [(0, ["*Baca* *ulang*", "dengan *nada* *datar*"]), (0.5, ["soal *perasaan?*", "mending *telepon*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *jujur* *deh...*"])],
]
B2 = 0.0
STORY_TIME = 1.0

CAPTION = """Pernah kirim chat biasa aja, tapi temanmu malah ngira kamu marah? 📱
Tenang, ini sering banget terjadi.

Dalam penelitian Kruger, Epley, dkk. (2005, Journal of Personality and Social Psychology), pengirim pesan memperkirakan sekitar 78% pesan mereka (serius atau sarkas) bakal ditangkap nadanya dengan benar. Kenyataannya, penerima cuma benar sekitar 56%, tidak jauh beda dari tebak-tebakan! Penyebabnya egosentrisme: saat menulis, kita "mendengar" nada pesan di kepala sendiri, padahal penerima cuma melihat tulisannya.

💡 Tips: sebelum kirim, baca ulang pesanmu dengan nada datar atau nada yang berbeda, lalu cek apakah bisa disalahartikan. Kalau menyangkut perasaan, lebih baik telepon atau ngobrol langsung.

Kamu pernah salah paham gara-gara chat? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #komunikasi #tipskomunikasi #chat #salahpaham #faktapsikologi #kawanemosi #edukasi"""

# ---------- karakter & properti ----------
def chat_icon(ctx, x, y, gt, a):
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -0.42, -0.3, 0.84, 0.52, 0.16); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.move_to(-0.2, 0.2); ctx.line_to(-0.32, 0.4); ctx.line_to(0.0, 0.2); ctx.close_path(); ctx.fill()
    for k in range(3):
        ctx.arc(-0.2 + k * 0.2, -0.04, 0.055, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.restore()

SARI = Person(SKIN[1], HAIR[0], "hijab", MINT, pants="#3B3355", hijab=LILAC, shirt_icon=chat_icon)
BIMA = Person(SKIN[2], HAIR[2], "curly", PEACH, pants="#2F3A5A")

def big_phone(ctx, x, y, w, h, a=1.0):
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, w * 0.12); ctx.set_source_rgba(*hexc("#2E2440", a)); ctx.fill()
    rounded_rect(ctx, x - w / 2 + 16, y - h / 2 + 30, w - 32, h - 60, w * 0.08)
    ctx.set_source_rgba(*hexc("#F4EEFF", a)); ctx.fill()

def chat_bubble(ctx, x, y, text, size=56, col=WHITE, txt=PLUM1, a=1.0, right=False):
    set_font(ctx, size); e = ctx.text_extents(text)
    w = e.x_advance + size * 0.9; h = size * 1.6
    rounded_rect(ctx, x - w / 2, y - h / 2, w, h, h * 0.4); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    tx = x + (w / 2 - 18 if right else -w / 2 + 18)
    ctx.move_to(tx, y + h / 2 - 20); ctx.line_to(tx + (14 if right else -14), y + h / 2 + 6)
    ctx.line_to(tx + (-22 if right else 22), y + h / 2 - 2); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc(txt, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def qmark(ctx, x, y, size, a, col=YELLOW):
    set_font(ctx, size); e = ctx.text_extents("?")
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y); ctx.show_text("?")

def angry_mark(ctx, x, y, r, a):
    ctx.set_line_width(r * 0.28); ctx.set_line_cap(1); ctx.set_source_rgba(*hexc(CORAL, a))
    for ang in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang + math.pi / 4)
        ctx.move_to(r * 0.3, -r * 0.3); ctx.curve_to(r * 0.6, -r * 0.3, r * 0.3, -r * 0.6, r * 0.3, -r * 0.9)
        ctx.stroke(); ctx.restore()

def chat_scene(ctx, gt, confused=0.0):
    """Sari (kiri) kirim "Oke." santai; Bima (kanan) membacanya dan khawatir."""
    shadow(ctx, 280, 1185, 110, 0.3); shadow(ctx, 800, 1185, 110, 0.3)
    draw_person(ctx, SARI, 280, 1180, 66, gt, "calm", ("down", "phone"), look=0.2)
    draw_person(ctx, BIMA, 800, 1180, 66, gt, "worried" if confused < 0.5 else "shock", ("phone", "down"), look=-0.2, phase=1.3)
    # pesan terbang dari Sari ke Bima
    fly = (gt * 0.45) % 1.0
    chat_bubble(ctx, 540, 520, "Oke.", 64, WHITE, PLUM1, 1.0)
    for k in range(3):
        ph = (fly + k / 3) % 1
        ctx.arc(330 + ph * 420, 640 - 60 * math.sin(ph * math.pi), 9, 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc(YELLOW, 0.8 * math.sin(ph * math.pi))); ctx.fill()
    # Sari santai (hati kecil), Bima menangkap "marah"
    heart(ctx, 170, 640 + 8 * math.sin(gt * 3), 22, PINK, 0.9)
    angry_mark(ctx, 930, 640 + 6 * math.sin(gt * 4), 46, 0.95)
    sweat(ctx, 890, 700, 16, 0.9)
    if confused > 0:
        for k, (dx, dy) in enumerate(((-90, -120), (40, -170), (150, -110))):
            qmark(ctx, 800 + dx, 470 + dy + 8 * math.sin(gt * 4 + k), 90 * ease_back(min(1, confused)), 0.95)

# ---------- adegan ----------
def s1(ctx, t, gt):
    # HOOK: penuh sejak t=0
    chat_scene(ctx, gt, confused=prog(t, B2, B2 + 0.4) if t >= B2 else 0.0)

def s2(ctx, t, gt):
    # banyak orang dengan balon chat bertanda tanya: sering terjadi
    for i in range(8):
        col_i, row_i = i % 4, i // 4
        x = 200 + col_i * 227; y = 560 + row_i * 220
        p = ease_back(prog(t, 0.05 * i, 0.05 * i + 0.4))
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 4 + i)); ctx.scale(p, p)
        people_icon(ctx, 0, 0, 44, (LILAC, SKY, PEACH, MINT)[i % 4], 1.0)
        chat_bubble(ctx, 0, -125, "?", 44, WHITE, CORAL, 1.0)
        ctx.restore()
    pp = ease_back(prog(t, 0.0, 0.4))
    ctx.save(); ctx.translate(540, 1195); ctx.scale(pp, pp)
    shadow(ctx, 0, 5, 90, 0.3)
    draw_person(ctx, SARI, 0, 0, 44, gt, "calm" if t < B2 else "happy", ("chest", "chest"),
                breathe=0.5 + 0.5 * math.sin(gt * 2))
    ctx.restore()
    if t >= B2:
        for k in range(3):
            r = 120 + 60 * ((gt * 0.6 + k / 3) % 1)
            ctx.arc(540, 1050, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(MINT, 0.35 * (1 - (r - 120) / 60)))
            ctx.set_line_width(8); ctx.stroke()

def meter(ctx, x, y, w, h, frac, col, label, a=1.0):
    rounded_rect(ctx, x, y, w, h, h / 2); ctx.set_source_rgba(1, 1, 1, 0.14 * a); ctx.fill()
    if frac > 0:
        rounded_rect(ctx, x, y, max(h, w * frac), h, h / 2); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    set_font(ctx, 46); ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(x, y - 22); ctx.show_text(label)
    pct = f"{round(frac * 100)}%"
    set_font(ctx, 56); e = ctx.text_extents(pct)
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x + w - e.x_advance, y - 18); ctx.show_text(pct)

def s3(ctx, t, gt):
    # Sari yakin: meter keyakinan naik ke 78%
    big_phone(ctx, 700, 700, 400, 540, ease_back(prog(t, 0.0, 0.3)))
    chat_bubble(ctx, 720, 590, "Oke.", 56, LILAC, PLUM1, prog(t, 0.1, 0.4), right=True)
    for k in range(3):
        star4(ctx, 590 + k * 110, 720 + 10 * math.sin(gt * 3 + k), 22, prog(t, 0.2, 0.5), YELLOW, gt + k)
    shadow(ctx, 240, 1185, 100, 0.3)
    draw_person(ctx, SARI, 240, 1180, 56, gt, "happy", ("down", "up" if t > B2 else "point"), look=0.4)
    f = 0.78 * ease_out(prog(t, B2, B2 + 1.2)) if t >= B2 else 0.0
    meter(ctx, 470, 1100, 520, 56, f, MINT, "Yakin", 1.0)

def coin(ctx, x, y, r, gt, a=1.0):
    sx = abs(math.cos(gt * 5))
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.08, sx), 1)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.arc(0, 0, r * 0.72, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E8B930", a)); ctx.set_line_width(r * 0.12); ctx.stroke()
    ctx.restore()

def s4(ctx, t, gt):
    rounded_rect(ctx, 90, 440, 900, 720, 40); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    meter(ctx, 150, 600, 780, 60, 0.78, MINT, "Perkiraan pengirim", 1.0)
    f = 0.56 * ease_out(prog(t, 0.2, 1.4))
    meter(ctx, 150, 790, 780, 60, f, CORAL, "Kenyataan", 1.0)
    if t >= B2:
        p = ease_back(prog(t, B2, B2 + 0.4))
        coin(ctx, 330, 1010 - 80 * abs(math.sin(gt * 3)), 70 * p, gt)
        set_font(ctx, 48); ctx.set_source_rgba(*hexc(YELLOW, min(1, p)))
        ctx.move_to(450, 1030); ctx.show_text("tebakan = 50%")
    else:
        draw_bust(ctx, SARI, 540, 1155, 50, gt, "shock")

def s5(ctx, t, gt):
    # kepala Sari: balon pikiran berisi nada (gelombang suara & not), ke Bima hanya tulisan datar
    shadow(ctx, 230, 1185, 100, 0.3)
    draw_person(ctx, SARI, 230, 1180, 56, gt, "happy", ("down", "phone"), look=0.3)
    p = ease_back(prog(t, 0.0, 0.4))
    ctx.save(); ctx.translate(300, 560); ctx.scale(p, p)
    bubble(ctx, 0, 0, 400, 230, tail=(-0.4, 1), thought=True)
    chat_bubble(ctx, 0, -30, "Oke.", 48, LILAC, PLUM1, 1.0)
    ctx.set_line_width(8); ctx.set_line_cap(1); ctx.set_source_rgba(*hexc(PINK))
    ctx.move_to(-150, 60)
    for x in range(-150, 151, 10):
        ctx.line_to(x, 60 + 18 * math.sin(x / 18 + gt * 6))
    ctx.stroke()
    heart(ctx, 150, -40, 20, PINK, 1.0)
    ctx.restore()
    shadow(ctx, 850, 1185, 100, 0.3)
    draw_person(ctx, BIMA, 850, 1180, 56, gt, "worried" if t < B2 else "sad", ("phone", "down"), look=-0.3, phase=1.3)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        ctx.save(); ctx.translate(760, 650); ctx.scale(q, q)
        chat_bubble(ctx, 0, 0, "Oke.", 52, WHITE, PLUM1, 1.0, right=True)
        ctx.restore()
        # gelombang dicoret (nada tidak sampai)
        ctx.set_line_width(10); ctx.set_source_rgba(*hexc(CORAL, min(1, q)))
        ctx.move_to(690, 730); ctx.line_to(830, 730); ctx.stroke()
        qmark(ctx, 960, 640 + 8 * math.sin(gt * 4), 90 * q, 0.95)

def call_icon(ctx, x, y, r, a, gt):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(MINT, a)); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6 + 0.15 * math.sin(gt * 12))
    rounded_rect(ctx, -r * 0.5, -r * 0.18, r, r * 0.36, r * 0.18); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.restore()
    for k in range(2):
        ctx.arc(x, y, r * (1.25 + 0.25 * k) + 6 * math.sin(gt * 6), -0.8, 0.2)
        ctx.set_source_rgba(*hexc(MINT, a * 0.7)); ctx.set_line_width(8); ctx.stroke()

def s6(ctx, t, gt):
    shadow(ctx, 360, 1185, 110, 0.3)
    if t < B2:
        draw_person(ctx, SARI, 360, 1180, 66, gt, "calm", ("down", "phone"), look=0.3, talk=0.5 + 0.5 * math.sin(gt * 10))
        p = ease_back(prog(t, 0.1, 0.5))
        ctx.save(); ctx.translate(740, 560); ctx.scale(p, p)
        bubble(ctx, 0, 0, 380, 200, tail=(-0.5, 1))
        set_font(ctx, 52); ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(-110, -10); ctx.show_text("\"Oke.\"")
        ctx.set_line_width(8); ctx.move_to(-120, 50); ctx.line_to(120, 50); ctx.stroke()  # nada datar
        ctx.restore()
        for k in range(3):
            star4(ctx, 640 + k * 100, 760, 18, 0.7, YELLOW, gt + k)
    else:
        draw_person(ctx, SARI, 360, 1180, 66, gt, "happy", ("down", "phone"), look=0.4, talk=0.5 + 0.5 * math.sin(gt * 10))
        p = ease_back(prog(t, B2, B2 + 0.4))
        call_icon(ctx, 760, 620, 90 * p, 1.0, gt)
        heart(ctx, 760, 860 + 10 * math.sin(gt * 3), 30 * p, PINK, 0.95)

def s7(ctx, t, gt):
    # LOOP: komposisi sama dengan adegan 1
    chat_scene(ctx, gt, confused=0.0)

SCENES = [s1, s2, s3, s4, s5, s6, s7]
