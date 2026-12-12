"""Episode 023 — OCD bukan sekadar suka rapi.
Sumber (dicek 12 Des 2026):
(1) NIMH, "Obsessive-Compulsive Disorder: When Unwanted Thoughts or Repetitive Behaviors Take Over" (revisi 2023):
    "Obsessions are repeated thoughts, urges, or mental images that are intrusive, unwanted, and make most people anxious";
    "Compulsions are repetitive behaviors a person feels the urge to do, often in response to an obsession";
    contoh kompulsi "Repeatedly checking things, such as that the door is locked"; "Spend more than 1 hour a day on their
    obsessions or compulsions"; "Don't get pleasure from their compulsions but may feel temporary relief from their anxiety";
    "Treatment helps many people"; "talk to a health care provider".
(2) Ruscio, Stein, Chiu & Kessler (2010), Molecular Psychiatry, NCS-R (PMC2797569): prevalensi seumur hidup OCD 2,3%;
    rata-rata waktu untuk obsesi/kompulsi berjam-jam per hari.
(3) Queensland Brain Institute (UQ), "OCD facts": "OCD affects ~3% of Australians in their lifetime";
    "neither is it just a preference for order or being neat".
(4) Psychology Today (2016), "4 Myths About OCD": "MYTH: People with OCD love keeping things neat and organized";
    "they don't enjoy them" (ritual); OCD bisa dibantu dengan penanganan.
Narasi: suka rapi bukan berarti OCD; OCD = pikiran mengganggu berulang + dorongan melakukan sesuatu berulang; contoh cek
kunci pintu; lega cuma sebentar; bisa >1 jam/hari; 2-3 dari 100 orang (2,3% NCS-R, ~3% QBI); bisa ditangani; ke
psikolog/puskesmas. Tanpa diagnosis penonton, tanpa nama obat/terapi.
"""
from ke_lib import *

TITLE = "Suka Rapi, Berarti OCD?"
YT_TITLE = "Suka Rapi Berarti OCD? Ini Bedanya #shorts"
SLUG = "023-ocd-bukan-sekadar-rapi"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan jiwa & gangguan mental"

LINES = [
 "Suka barang rapi, berarti kamu OCD?",
 "Belum tentu. Suka rapi itu wajar.",
 "OCD itu pikiran mengganggu yang terus berulang, plus dorongan melakukan sesuatu berulang kali.",
 "Misalnya, cek kunci pintu terus. Leganya cuma sebentar, dan bisa makan waktu lebih dari sejam sehari.",
 "Sekitar dua sampai tiga dari seratus orang pernah mengalaminya, dan OCD bisa ditangani.",
 "Jadi, jangan dijadikan bercandaan. Kalau pikiran berulang mengganggu harimu, ke psikolog atau puskesmas, ya.",
 "Kirim ke temanmu yang suka rapi, dan follow kawan emosi. Jadi, suka barang rapi,",
]
RATE = "+15%"
MIN_DUR = [3.0, 2.6, 5.6, 6.0, 5.0, 6.0, 4.6]
SEND_CTA = "Kirim ke teman yang suka rapi!"

TEXTS = [
 [(0, ["Suka *rapi*,", "berarti *OCD*?"])],
 [(0, ["*Belum* *tentu*!"]), (0.4, ["Suka rapi itu *wajar*"])],
 [(0, ["*Pikiran* *mengganggu*", "yang terus *berulang*"]), (0.5, ["+ *dorongan* melakukan", "sesuatu *berulang* *kali*"])],
 [(0, ["Cek *kunci* *pintu* terus"]), (0.42, ["Lega cuma *sebentar*,", "bisa *>1* *jam* sehari"])],
 [(0, ["*2-3* dari *100* orang"]), (0.55, ["dan *bisa* *ditangani*"])],
 [(0, ["*Bukan* bahan *bercanda*"]), (0.35, ["Mengganggu? Ke *psikolog*", "atau *puskesmas*"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Jadi, suka barang rapi..."])],
]
B2 = 0.0

CAPTION = """Suka barang rapi dan tertata, terus bilang "aku OCD banget"? 🤔

Ternyata suka rapi itu wajar, dan belum tentu OCD. Menurut NIMH (lembaga kesehatan jiwa Amerika Serikat), OCD atau gangguan obsesif-kompulsif adalah pikiran, dorongan, atau bayangan yang mengganggu dan terus berulang (obsesi), sering diikuti dorongan kuat untuk melakukan sesuatu berulang kali (kompulsi), misalnya mengecek kunci pintu terus-menerus. Orang dengan OCD tidak menikmati ritual itu; leganya cuma sebentar, dan gejalanya bisa makan waktu lebih dari 1 jam sehari sampai mengganggu aktivitas.

Survei nasional di AS (Ruscio dkk., 2010, Molecular Psychiatry) memperkirakan sekitar 2,3% orang pernah mengalami OCD seumur hidupnya; Queensland Brain Institute menyebut angka sekitar 3% di Australia. Kabar baiknya, OCD bisa ditangani dengan bantuan profesional.

💡 Yang bisa kita lakukan:
1. Hindari memakai "OCD" sebagai candaan untuk sekadar suka rapi.
2. Kalau ada pikiran berulang yang bikin cemas dan menyita waktu, ceritakan ke orang yang kamu percaya.
3. Kalau berlangsung lama dan mengganggu, konsultasi ke psikolog, psikiater, atau puskesmas.

Dulu kamu juga mengira OCD itu cuma suka rapi? Cerita di komentar 👇

Kalau kamu merasa butuh bantuan, jangan ragu menghubungi psikolog atau layanan kesehatan terdekat.

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #OCD #kesehatanjiwa #stopstigma #faktapsikologi #mentalhealth"""

# ---------- karakter ----------
NARA = Person(SKIN[1], HAIR[0], "long", CORAL, pants="#2F3A5A")          # tokoh utama
PSI = Person(SKIN[2], HAIR[1], "hijab", MINT, pants="#3A3F6B", hijab=SKY)  # psikolog


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def shelf(ctx, x, y, w, a=1.0, gt=0.0, messy=0.0):
    """rak dengan buku warna-warni tersusun rapi (messy 0..1 = sedikit miring)."""
    rounded_rect(ctx, x - w / 2, y, w, 26, 10); ctx.set_source_rgba(*hexc("#B07A5A", a)); ctx.fill()
    cols = (CORAL, PEACH, YELLOW, MINT, SKY, LILAC, PINK)
    n = 7; bw = (w - 80) / n
    for k in range(n):
        hgt = 120 + 18 * ((k * 3) % 4)
        ctx.save(); ctx.translate(x - w / 2 + 40 + bw * k + bw / 2, y)
        ctx.rotate(messy * 0.25 * math.sin(k * 2.1))
        rounded_rect(ctx, -bw / 2 + 4, -hgt, bw - 8, hgt, 8); ctx.set_source_rgba(*hexc(cols[k], a)); ctx.fill()
        ctx.rectangle(-bw / 2 + 12, -hgt + 24, bw - 24, 8); ctx.set_source_rgba(*hexc(WHITE, a * 0.6)); ctx.fill()
        ctx.restore()

def hook_scene(ctx, gt):
    shelf(ctx, 330, 900, 480, 1.0, gt)
    for j in range(3):
        star4(ctx, 150 + 180 * j, 700 + 12 * math.sin(gt * 3 + j), 20, 0.9, YELLOW, gt + j)
    shadow(ctx, 800, 1195, 90, 0.3)
    draw_person(ctx, NARA, 800, 1190, 66, gt, "happy", ("down", "point"), look=-0.5)
    # gelembung tanya "OCD?"
    text_bubble(ctx, 820, 520 + 6 * math.sin(gt * 3), "OCD?", 1.0, size=62, col=WHITE, tail=-1, thought=True)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shelf(ctx, 330, 900, 480, 1.0, gt)
    shadow(ctx, 800, 1195, 90, 0.3)
    draw_person(ctx, NARA, 800, 1190, 66, gt, "happy" if t < B2 else "calm", ("hip", "wave"), look=0.0)
    q = min(1, ease_back(prog(t, 0.05, 0.35)))
    label_pill(ctx, 540, 460, "Suka rapi = wajar", MINT, min(1, q), size=46)
    for j in range(4):
        c = min(1, ease_back(prog(t, 0.2 + 0.08 * j, 0.45 + 0.08 * j)))
        heart(ctx, 160 + 230 * j, 580 + 10 * math.sin(gt * 3 + j), 24 * c + 0.1, (PINK, MINT, PEACH, SKY)[j], min(1, c))

def loop_arrow(ctx, x, y, r, gt, a=1.0, col=CORAL):
    """panah melingkar berputar = 'berulang'."""
    ang = gt * 2.4
    ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(x, y, r, ang, ang + 1.65 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.stroke()
    ex, ey = x + r * math.cos(ang + 1.65 * math.pi), y + r * math.sin(ang + 1.65 * math.pi)
    tang = ang + 1.65 * math.pi + math.pi / 2
    ctx.move_to(ex + 34 * math.cos(tang), ey + 34 * math.sin(tang))
    ctx.line_to(ex + 26 * math.cos(tang + 2.3), ey + 26 * math.sin(tang + 2.3))
    ctx.line_to(ex + 26 * math.cos(tang - 2.3), ey + 26 * math.sin(tang - 2.3)); ctx.close_path()
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()

def s3(ctx, t, gt):
    shadow(ctx, 300, 1195, 90, 0.3)
    draw_person(ctx, NARA, 300, 1190, 64, gt, "worried", ("think", "down"), look=0.5)
    # pikiran berulang: gelembung kecil bermunculan bergiliran
    c = min(1, ease_back(prog(t, 0.0, 0.25)))
    bubble(ctx, 720, 560, 420, 300, tail=(-1, 1), a=min(1, c), col=WHITE, thought=True)
    loop_arrow(ctx, 720, 560, 95 * c + 1, gt, min(1, c), CORAL)
    set_font(ctx, 64); ctx.set_source_rgba(*hexc(PLUM1, min(1, c)))
    e = ctx.text_extents("?"); ctx.move_to(720 - e.x_advance / 2, 582); ctx.show_text("?")
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.25)))
        label_pill(ctx, 720, 780, "dorongan berulang", PEACH, min(1, q), size=38)
        for j in range(3):
            ph = (gt * 0.8 + j / 3) % 1
            x = 600 + 120 * j
            loop_arrow(ctx, x, 990 - 30 * ph, 34 * q + 1, gt * 1.5 + j, min(1, q) * (1 - ph * 0.6), LILAC)
    sweat(ctx, 350, 775, 16, 0.85)

def door(ctx, x, y, a=1.0, shake=0.0):
    ctx.save(); ctx.translate(x + shake, y)
    rounded_rect(ctx, -170, -560, 340, 560, 16); ctx.set_source_rgba(*hexc("#8C5A40", a)); ctx.fill()
    rounded_rect(ctx, -140, -530, 280, 230, 12); ctx.set_source_rgba(*hexc("#A86F50", a)); ctx.fill()
    rounded_rect(ctx, -140, -270, 280, 240, 12); ctx.set_source_rgba(*hexc("#A86F50", a)); ctx.fill()
    ctx.arc(110, -290, 20, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    # gembok/kunci
    rounded_rect(ctx, 90, -250, 40, 50, 8); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
    ctx.restore()

def clock(ctx, x, y, r, gt, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.set_line_width(10); ctx.stroke()
    for ang, ln in ((gt * 3, 0.7), (gt * 0.4, 0.45)):
        ctx.move_to(x, y); ctx.line_to(x + ln * r * math.sin(ang), y - ln * r * math.cos(ang))
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(8); ctx.stroke()

def s4(ctx, t, gt):
    shk = 6 * math.sin(gt * 20) if (gt * 2) % 1 < 0.25 else 0
    door(ctx, 300, 1190, 1.0, shk)
    shadow(ctx, 700, 1195, 90, 0.3)
    draw_person(ctx, NARA, 700, 1190, 64, gt, "worried", ("point", "down"), look=-0.6, lean=-0.05)
    # tanda centang yang terus bertambah
    n = min(5, 1 + int(t * 5.5))
    for j in range(n):
        x = 130 + 90 * j; y = 470
        ctx.arc(x, y, 34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(MINT, 1)); ctx.fill()
        ctx.move_to(x - 16, y); ctx.line_to(x - 4, y + 13); ctx.line_to(x + 17, y - 14)
        ctx.set_source_rgba(*hexc(PLUM1, 1)); ctx.set_line_width(7); ctx.stroke()
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.25)))
        clock(ctx, 860, 520, 80 * q + 1, gt, min(1, q))
        label_pill(ctx, 860, 660, "> 1 jam/hari", YELLOW, min(1, q), size=38)
    sweat(ctx, 755, 780, 16, 0.85)

def s5(ctx, t, gt):
    # 100 ikon orang, 2-3 disorot
    rounded_rect(ctx, 90, 440, 900, 640, 30); ctx.set_source_rgba(*hexc("#FFF8EC", 0.95)); ctx.fill()
    hl = {44: 1.0, 57: 1.0, 72: 0.5}
    for k in range(100):
        c = min(1, ease_back(prog(t, 0.0 + 0.003 * k, 0.15 + 0.003 * k)))
        x = 165 + 83 * (k % 10); y = 510 + 60 * (k // 10)
        if k in hl and t > 0.3:
            col = CORAL; a = hl[k]
            ctx.arc(x, y - 6, 32, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()
            people_icon(ctx, x, y + 6, 21 * c + 0.1, PLUM1, min(1, c))
            continue
        else:
            col = LILAC; a = 0.6
        people_icon(ctx, x, y, 17 * c + 0.1, col, min(1, c) * a)
    if t >= B2:
        q = min(1, ease_back(prog(t, B2, B2 + 0.25)))
        heart(ctx, 540, 1140 + 6 * math.sin(gt * 4), 40 * q + 0.1, PINK, min(1, q))

def s6(ctx, t, gt):
    c = min(1, ease_back(prog(t, 0.0, 0.25)))
    if t < B2:
        label_pill(ctx, 540, 470, "Bukan bahan bercanda", PEACH, min(1, c), size=42)
    shadow(ctx, 330, 1195, 85, 0.3)
    draw_person(ctx, NARA, 330, 1190, 62, gt, "calm", ("chest", "down"), look=0.5, talk=0.5 + 0.5 * math.sin(gt * 9))
    q = min(1, ease_back(prog(t, B2, B2 + 0.3))) if t >= B2 else 0.0
    if q > 0:
        shadow(ctx, 790, 1195, 85 * q, 0.3)
        draw_person(ctx, PSI, 790, 1190, 62 * q + 0.1, gt, "happy", ("down", "wave"), look=-0.5, phase=1.2, a=min(1, q))
        label_pill(ctx, 540, 470, "Psikolog / Puskesmas", MINT, min(1, q), size=42)
        text_bubble(ctx, 790, 620 + 5 * math.sin(gt * 3), "Ayo cerita", min(1, q), size=40, tail=-1)
        heart(ctx, 560, 720 + 8 * math.sin(gt * 3), 28 * q + 0.1, PINK, min(1, q))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
