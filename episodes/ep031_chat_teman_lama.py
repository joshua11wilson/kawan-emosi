"""Episode 031 — Takut menyapa teman lama (the surprise of reaching out).
Sumber (dicek 16 Des 2026):
(1) Aknin & Sandstrom (2024), "People are surprisingly hesitant to reach out to old friends", Communications
    Psychology 2:34, PMC11332216; juga rilis University of Sussex & BPS Research Digest. Peserta punya teman lama
    yang ingin disapa, punya kontaknya, diberi waktu menulis pesan: yang benar-benar mengirim 28% (studi 3) dan
    37% (studi 4) -> "sekitar sepertiga". Hambatan teratas: takut teman tidak ingin dihubungi & takut canggung.
    Studi 7: latihan dulu mengirim pesan ke teman yang sekarang -> yang menyapa teman lama 53% vs 31%.
(2) Liu, Rim, Min & Min (2022), "The Surprise of Reaching Out: Appreciated More than We Think", Journal of
    Personality and Social Psychology, doi 10.1037/pspi0000402; rilis APA & ScienceDaily: lebih dari 5.900 peserta,
    orang konsisten meremehkan seberapa besar sapaan dihargai; makin mengejutkan, makin dihargai.
Batasan: riset soal teman yang memang masih ingin disapa, bukan memperbaiki konflik (dicantumkan di caption).
"""
from ke_lib import *

TITLE = "Takut Nyapa Teman Lama?"
YT_TITLE = "Chat Teman Lama Takut Awkward? Ini Kata Riset #shorts"
SLUG = "031-chat-teman-lama"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Pengin chat teman lama, tapi takut canggung?",
 "Tenang, kamu nggak sendirian. Banyak orang juga ragu.",
 "Di riset tahun dua ribu dua puluh empat, orang diminta nulis pesan buat teman lamanya. Yang beneran ngirim, cuma sekitar sepertiga.",
 "Padahal, riset lain dengan lebih dari lima ribu sembilan ratus orang nunjukin, sapaan kita lebih dihargai dari yang kita kira.",
 "Ternyata, makin nggak disangka, makin terasa berarti.",
 "Coba pemanasan dulu, chat teman dekat. Habis itu, kirim, hai, tiba-tiba keinget kamu.",
 "Kirim ini ke teman lamamu, dan follow kawan emosi. Jadi, masih takut chat teman lama?",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.4, 5.4, 5.4, 3.6, 4.8, 5.0]
SEND_CTA = "Kirim ke teman lamamu!"

TEXTS = [
 [(0, ["Pengin chat *teman*", "*lama*, tapi takut?"])],
 [(0, ["Kamu nggak", "*sendirian*"]), (0.5, ["Banyak orang", "juga *ragu*"])],
 [(0, ["Riset *2024*: nulis pesan", "buat *teman* *lama*"]), (0.6, ["Yang beneran ngirim", "cuma sekitar *sepertiga*"])],
 [(0, ["Riset lain,", "*5.900+* *orang*"]), (0.5, ["Sapaan kita *lebih*", "*dihargai* dari dugaan"])],
 [(0, ["Makin *nggak* *disangka*,"]), (0.5, ["makin terasa", "*berarti*"])],
 [(0, ["Pemanasan dulu:", "chat *teman* *dekat*"]), (0.45, ["Lalu kirim: \"Hai, tiba-tiba", "*keinget* *kamu*\""])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Masih takut", "chat *teman* *lama*?"])],
]
B2 = 0.0

CAPTION = """Pernah ngetik chat buat teman lama, terus dihapus lagi karena takut canggung? 🥲

Kamu nggak sendirian. Di riset Lara Aknin & Gillian Sandstrom (Communications Psychology, 2024), peserta diberi waktu menulis pesan untuk teman lama yang memang ingin mereka sapa. Yang benar-benar mengirim cuma 28% di satu studi dan 37% di studi lain. Alasan teratasnya: takut temannya nggak ingin dihubungi, dan takut canggung.

Padahal, riset Peggy Liu dkk. (Journal of Personality and Social Psychology, 2022) dengan lebih dari 5.900 peserta menemukan bahwa kita cenderung meremehkan seberapa besar sapaan kita dihargai. Makin nggak disangka sapaannya, makin dihargai.

💡 Tips:
1. Pemanasan dulu: chat beberapa teman yang masih dekat. Di riset 2024 itu, cara ini menaikkan jumlah orang yang menyapa teman lamanya dari 31% jadi 53%.
2. Kirim pesan singkat aja: "Hai, tiba-tiba keinget kamu. Apa kabar?"
3. Kalau belum dibalas, nggak apa-apa. Bisa jadi dia lagi sibuk, jadi nggak perlu didesak.

Catatan: ini soal teman yang memang masih ingin kamu sapa, ya. Kamu nggak wajib menghubungi lagi orang yang pernah menyakitimu.

Siapa teman lama yang tiba-tiba kamu ingat pas nonton ini? Tulis di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #temanlama #persahabatan #pertemanan #percayadiri #faktapsikologi"""

# ---------- karakter ----------
DEWI = Person(SKIN[2], HAIR[0], "bun", MINT, pants="#3A3F6B")            # tokoh utama
ADIT = Person(SKIN[1], HAIR[2], "curly", PEACH, pants="#2F3A5A")         # teman lama
DEKAT = Person(SKIN[0], HAIR[1], "hijab", SKY, hijab=PINK)               # teman dekat
CROWD = [Person(SKIN[0], HAIR[3], "short", CORAL), Person(SKIN[3], HAIR[0], "curly", LILAC),
         Person(SKIN[1], HAIR[1], "hijab", PEACH, hijab=SKY), Person(SKIN[2], HAIR[2], "spiky", YELLOW)]

def pop(t, st, d=0.35): return max(0.001, ease_back(prog(t, st, st + d)))

def label_pill(ctx, x, y, text, col, k=1.0, size=40):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, -w / 2, -34, w, 68, 34); ctx.set_source_rgba(*hexc(col)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(-e.x_advance / 2, 14); ctx.show_text(text); ctx.restore()

def msg(ctx, x, y, w, text, col, size=34, a=1.0):
    """gelembung chat, (x,y) = kiri atas."""
    rounded_rect(ctx, x, y, w, 70, 26); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    set_font(ctx, size); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x + 24, y + 46); ctx.show_text(text)

def avatar(ctx, p, x, y, r, gt, mood="happy"):
    ctx.save(); ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(LILAC)); ctx.fill_preserve(); ctx.clip()
    draw_bust(ctx, p, x, y + r * 1.25, r * 0.52, gt, mood); ctx.restore()

def plane(ctx, x, y, s, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-1, -0.75); ctx.line_to(1.1, 0); ctx.line_to(-1, 0.75); ctx.line_to(-0.6, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.move_to(-0.6, 0); ctx.line_to(1.1, 0); ctx.line_to(-1, 0.75); ctx.close_path()
    ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill(); ctx.restore()

def chat_phone(ctx, x, y, p, name, gt, draft="", hist=True, sent=0.0, reply=0.0, mood="happy"):
    """HP besar 420x700; (x,y) = tengah."""
    ctx.save(); ctx.translate(x, y)
    rounded_rect(ctx, -220, -360, 440, 720, 56); ctx.set_source_rgba(*hexc("#140A22")); ctx.fill()
    rounded_rect(ctx, -200, -338, 400, 676, 40); ctx.set_source_rgba(*hexc("#FFF6EE")); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.rectangle(-200, -338, 400, 120); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill(); ctx.restore()
    avatar(ctx, p, -140, -278, 42, gt, mood)
    set_font(ctx, 36); ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(-80, -265); ctx.show_text(name)
    if hist:
        set_font(ctx, 25); ctx.set_source_rgba(*hexc("#8A7A9A")); s = "terakhir chat: 3 tahun lalu"
        e = ctx.text_extents(s); ctx.move_to(-e.x_advance / 2, -175); ctx.show_text(s)
        msg(ctx, -180, -145, 262, "Sampai nanti!", "#E6DCF2", 29)
    if sent > 0:
        ctx.save(); ctx.translate(180, 30); k = max(0.001, sent); ctx.scale(k, k)
        rounded_rect(ctx, -345, -60, 345, 120, 28); ctx.set_source_rgba(*hexc(MINT)); ctx.fill()
        set_font(ctx, 30); ctx.set_source_rgba(*hexc(PLUM1))
        ctx.move_to(-322, -12); ctx.show_text("Hai, tiba-tiba"); ctx.move_to(-322, 32); ctx.show_text("keinget kamu :)")
        ctx.restore()
    if reply > 0:
        ctx.save(); ctx.translate(-180, 160); k = max(0.001, reply); ctx.scale(k, k)
        msg(ctx, 0, -35, 275, "Eh, apa kabar?", "#E6DCF2", 29); ctx.restore()
    rounded_rect(ctx, -180, 245, 290, 66, 33); ctx.set_source_rgba(*hexc("#E9DFEF")); ctx.fill()
    set_font(ctx, 30); ctx.set_source_rgba(*hexc(PLUM1)); cur = "|" if (gt * 1.6) % 1 < 0.6 else ""
    ctx.move_to(-155, 289); ctx.show_text(draft + cur)
    ctx.new_path(); ctx.arc(150, 278, 34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL)); ctx.fill()
    plane(ctx, 151, 278, 15)
    ctx.restore()

def person(ctx, p, x, gt, mood, arms, s=72, **k):
    shadow(ctx, x, 1185, s * 1.6, 0.3); draw_person(ctx, p, x, 1180, s, gt, mood, arms, **k)

def hook_scene(ctx, gt):
    person(ctx, DEWI, 285, gt, "worried", ("think", "down"), look=0.7)
    full = "Hai, apa k"; n = int(6 + 4 * (0.5 + 0.5 * math.sin(gt * 1.8)))
    chat_phone(ctx, 715, 790, ADIT, "Adit", gt, full[:n])
    bubble(ctx, 270, 500, 390, 104, tail=(0, 1), thought=True)
    set_font(ctx, 40); s = "Aneh nggak ya?"; e = ctx.text_extents(s)
    ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(270 - e.x_advance / 2, 514); ctx.show_text(s)

# ---------- adegan ----------
def s1(ctx, t, gt): hook_scene(ctx, gt)

def s2(ctx, t, gt):
    for k, p in enumerate(CROWD):
        x = (170, 350, 730, 910)[k]; q = pop(t, 0.12 * k)
        draw_bust(ctx, p, x, 860 + 120 * (1 - q), 62, gt, "worried" if t >= B2 else "neutral", look=0.5 if x < 540 else -0.5, phase=k)
        if t >= B2:
            c = pop(t, B2 + 0.1 * k)
            bubble(ctx, x, 520 + 8 * math.sin(gt * 3 + k), 120 * c, 84 * c, tail=(0, 1), thought=True)
            for j in range(3):
                ctx.new_path(); ctx.arc(x - 28 + 28 * j, 520 + 8 * math.sin(gt * 3 + k), 8 * c, 0, 2 * math.pi)
                ctx.set_source_rgba(*hexc(PLUM1)); ctx.fill()
    person(ctx, DEWI, 540, gt, "calm" if t < B2 else "happy", ("chest", "down"), s=66)

def s3(ctx, t, gt):
    label_pill(ctx, 540, 400, "RISET 2024", LILAC, pop(t, 0))
    if t < B2:
        person(ctx, DEWI, 285, gt, "neutral", ("down", "phone"), look=0.6)
        full = "Hai, apa kabar?"
        chat_phone(ctx, 715, 815, ADIT, "Adit", gt, full[:int(len(full) * prog(t, 0.5, B2 - 0.5))])
    else:
        u = t - B2
        for k in range(3):
            x = (215, 540, 865)[k]; p = (DEWI, CROWD[0], CROWD[2])[k]; go = k == 0
            q = pop(u, 0.1 * k)
            draw_bust(ctx, p, x, 1170 + 80 * (1 - q), 82, gt, "happy" if go else "worried", phase=k)
            if go:
                f = ease_in_out(prog(u, 0.5, 1.7))
                plane(ctx, x + 30 * math.sin(f * 6), 780 - 220 * f, 62, -0.6 - 0.4 * f)
                label_pill(ctx, x, 690 + 40, "TERKIRIM", MINT, pop(u, 1.2), 32)
            else:
                plane(ctx, x, 720 + 6 * math.sin(gt * 3 + k), 52, 0, 0.35)
                label_pill(ctx, x, 620, "BATAL", CORAL, pop(u, 0.6 + 0.15 * k), 32)

def s4(ctx, t, gt):
    label_pill(ctx, 540, 400, "RISET 2022", LILAC, pop(t, 0))
    if t < B2:
        n = 0
        for r in range(5):
            for c in range(9):
                q = pop(t, 0.025 * n, 0.3); n += 1
                people_icon(ctx, 156 + 96 * c, 560 + 130 * r + 4 * math.sin(gt * 3 + n), 38 * q, (CORAL, MINT, SKY, LILAC, PEACH)[(r * 2 + c) % 5])
    else:
        u = t - B2
        for x, lab, h, col in ((340, "Yang kita kira", 200, LILAC), (740, "Kenyataannya", 440, CORAL)):
            hh = h * ease_out(prog(u, 0.1, 0.9)) + 1
            rounded_rect(ctx, x - 110, 1080 - hh, 220, hh, min(30, hh / 2)); ctx.set_source_rgba(*hexc(col)); ctx.fill()
            set_font(ctx, 36); e = ctx.text_extents(lab); ctx.set_source_rgba(*hexc(WHITE)); ctx.move_to(x - e.x_advance / 2, 1140); ctx.show_text(lab)
            heart(ctx, x, 1080 - hh - 70 + 6 * math.sin(gt * 3), 34 if h < 300 else 60, PINK)
        set_font(ctx, 26); e = ctx.text_extents("(ilustrasi, bukan skala data)"); ctx.set_source_rgba(1, 1, 1, 0.7)
        ctx.move_to(540 - e.x_advance / 2, 1195); ctx.show_text("(ilustrasi, bukan skala data)")
        for k in range(3):
            star4(ctx, (590, 890, 900)[k], (620, 560, 760)[k], 24 + 7 * math.sin(gt * 4 + k), 1, YELLOW)

def s5(ctx, t, gt):
    on = t >= B2
    q = pop(t, 0.15)
    person(ctx, ADIT, 540, gt, "shock" if not on else "love", ("cover" if not on else "chest", "phone"), s=86)
    ctx.save(); ctx.translate(800, 620); ctx.scale(q, q); ctx.rotate(0.05 * math.sin(gt * 5))
    rounded_rect(ctx, -135, -65, 270, 130, 36); ctx.set_source_rgba(*hexc(MINT)); ctx.fill()
    set_font(ctx, 36); ctx.set_source_rgba(*hexc(PLUM1)); ctx.move_to(-105, -8); ctx.show_text("Dewi:"); ctx.move_to(-105, 38); ctx.show_text("Hai, Adit!")
    ctx.restore()
    if not on:
        for k in range(5):
            an = -2.6 + 0.35 * k; r0 = 150 + 12 * math.sin(gt * 10)
            ctx.move_to(540 + r0 * math.cos(an), 680 + r0 * math.sin(an)); ctx.line_to(540 + (r0 + 45) * math.cos(an), 680 + (r0 + 45) * math.sin(an))
            ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(10); ctx.stroke()
    else:
        for k in range(7):
            ph = (gt * 0.45 + k / 7) % 1
            heart(ctx, (130, 220, 310, 390, 720, 830, 930)[k], 1100 - 640 * ph, 26 + 8 * (k % 3), (PINK, CORAL, PEACH)[k % 3], math.sin(math.pi * ph))

def s6(ctx, t, gt):
    person(ctx, DEWI, 285, gt, "happy", ("down", "phone") if t < B2 else ("wave", "phone"), look=0.6)
    if t < B2:
        ctx.save(); ctx.translate(715, 790)
        ctx.restore(); chat_phone(ctx, 715, 790, DEKAT, "Teman dekat", gt, "", hist=False)
        ctx.save(); ctx.translate(895, 640); k = pop(t, 0.4); ctx.scale(k, k); msg(ctx, -270, -35, 270, "Lagi apa nih?", MINT, 30); ctx.restore()
        ctx.save(); ctx.translate(535, 750); k = pop(t, 1.1); ctx.scale(k, k); msg(ctx, 0, -35, 245, "Lagi santai!", "#E6DCF2", 30); ctx.restore()
        label_pill(ctx, 270, 500, "1. PEMANASAN", YELLOW, pop(t, 0.1), 36)
    else:
        u = t - B2
        chat_phone(ctx, 715, 790, ADIT, "Adit", gt, "", sent=pop(u, 0.5), reply=pop(u, 1.9) if u > 1.9 else 0)
        label_pill(ctx, 270, 500, "2. SAPA", MINT, pop(u, 0.0), 36)

def s7(ctx, t, gt): hook_scene(ctx, gt)   # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
