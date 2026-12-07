"""Episode 013 — Kenapa kita cepat lupa nama orang yang baru dikenal.
Sumber:
(1) Baker-baker paradox: McWeeny, Young, Hay & Ellis (1987), dikutip di Burton, Jenkins & Robertson (2019,
    QJEP, "I recognise your name but I can't remember your face"): "it is harder to learn 'Baker' as a person's
    surname than as a person's occupation." Dicek di Rendell, Castel & Craik (2005, QJEP 58A, 54-71): pekerjaan
    diingat lebih baik daripada nama keluarga di semua kelompok usia, "probably due to the greater semantic
    richness" -> narasi "nama nggak punya makna/gambaran". Juga ScienceABC: nama = "arbitrary labels with no
    built-in meaning".
(2) Next-in-line effect: Brenner (1973) — orang sulit mengingat info yang muncul tepat sebelum gilirannya tampil;
    tampaknya gangguan encoding (tidak tersimpan). Wikipedia (mengutip Brenner 1973; Bond 1985: memberi perhatian
    lebih mencegah efek ini) + ScienceABC (penerapan ke perkenalan: perhatian sudah ke giliran sendiri).
Tips: beri perhatian, ulangi nama, kaitkan dengan makna (konsisten dg semantic richness & Bond 1985).
"""
from ke_lib import *

TITLE = "Baru Kenalan, Langsung Lupa Namanya?"
YT_TITLE = "Kenapa Cepat Lupa Nama Orang Baru Kenalan? #shorts"
SLUG = "013-lupa-nama"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Baru kenalan, eh, langsung lupa namanya?",
 "Tenang, itu bukan berarti kamu cuek.",
 "Riset tahun 1987 menemukan, kata Baker lebih gampang diingat sebagai pekerjaan, tukang roti, daripada sebagai nama orang.",
 "Soalnya nama nggak punya makna, jadi susah nempel.",
 "Ditambah next in line effect. Kita sibuk mikirin giliran ngomong, jadi namanya nggak sempat tersimpan.",
 "Jadi, coba ulangi namanya, dan kaitkan dengan sesuatu yang kamu tahu.",
 "Kirim ke teman yang suka lupa nama, dan follow kawan emosi. Nah, baru kenalan,",
]
RATE = "+15%"
MIN_DUR = [2.8, 2.6, 6.6, 3.4, 5.6, 4.2, 4.4]
SEND_CTA = "Kirim ke teman si pelupa nama!"

TEXTS = [
 [(0, ["Baru kenalan, eh", "*lupa* *namanya*?"])],
 [(0, ["Tenang..."]), (0.3, ["itu bukan berarti", "kamu *cuek*"])],
 [(0, ["Riset *1987*", "McWeeny dkk."]), (0.3, ["*Baker* = tukang roti", "lebih *nempel* daripada", "*Baker* = nama orang"])],
 [(0, ["Nama *nggak* punya", "*makna*"]), (0.5, ["jadi susah *nempel*"])],
 [(0, ["*Next-in-line* *effect*"]), (0.4, ["sibuk mikirin", "*giliran* *ngomong*"])],
 [(0, ["*Ulangi* namanya", "saat ngobrol"]), (0.5, ["*kaitkan* dengan", "hal yang kamu tahu"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, baru *kenalan...*"])],
]
B2 = 0.0

CAPTION = """Baru kenalan, lima detik kemudian langsung lupa namanya? 😅

Tenang, itu bukan berarti kamu cuek. Psikolog McWeeny, Young, Hay, dan Ellis (1987) menemukan kata yang sama, misalnya "Baker", lebih gampang diingat sebagai pekerjaan (tukang roti) daripada sebagai nama orang. Riset Rendell, Castel, dan Craik (2005) juga menemukan pekerjaan lebih mudah diingat daripada nama, kemungkinan karena pekerjaan punya makna dan gambaran, sedangkan nama cuma label.

Ditambah lagi ada next-in-line effect (Brenner, 1973): kita sulit mengingat hal yang terjadi tepat sebelum giliran kita bicara. Pas kenalan, perhatian kita sudah ke "nanti aku ngomong apa ya?", jadi nama lawan bicara nggak sempat tersimpan.

💡 Tips: dengarkan namanya baik-baik, ulangi saat ngobrol ("Salam kenal, Dimas!"), lalu kaitkan dengan sesuatu yang kamu tahu, misalnya teman lain yang namanya sama.

Kamu pernah pura-pura ingat nama orang? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #percayadiri #pertemanan #komunikasi #memori #faktapsikologi"""

# ---------- karakter ----------
SARI = Person(SKIN[1], HAIR[0], "hijab", PEACH, pants="#2F3A5A", hijab=LILAC)   # tokoh utama
DIMAS = Person(SKIN[2], HAIR[1], "short", MINT, pants="#3A3F6B")               # kenalan baru


def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def name_tag(ctx, x, y, name, a=1.0, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rounded_rect(ctx, -150, -85, 300, 170, 22); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    rounded_rect(ctx, -150, -85, 300, 60, 22); ctx.set_source_rgba(*hexc(CORAL, a)); ctx.fill()
    ctx.rectangle(-150, -45, 300, 20); ctx.fill()
    set_font(ctx, 28); e = ctx.text_extents("HALO, NAMAKU")
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.move_to(-e.x_advance / 2, -44); ctx.show_text("HALO, NAMAKU")
    set_font(ctx, 50); e = ctx.text_extents(name)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(-e.x_advance / 2, 50); ctx.show_text(name)
    ctx.restore()

def bread(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, 40); ctx.curve_to(-130, -60, 130, -60, 110, 40); ctx.close_path()
    ctx.set_source_rgba(*hexc("#E0A060", a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#A0643A", a)); ctx.set_line_width(6); ctx.stroke()
    ctx.set_line_width(7); ctx.set_line_cap(1)
    for dx in (-50, 0, 50):
        ctx.move_to(dx - 15, 10); ctx.line_to(dx + 15, -25); ctx.stroke()
    ctx.restore()

def chef_hat(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_source_rgba(*hexc(WHITE, a))
    for dx, dy, r in ((-40, -20, 42), (0, -45, 50), (40, -20, 42)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.fill()
    ctx.rectangle(-55, -20, 110, 60); ctx.fill()
    ctx.restore()

def check(ctx, x, y, r, col=MINT, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.set_line_width(r * 0.22); ctx.set_line_cap(1)
    ctx.move_to(x - r * 0.45, y); ctx.line_to(x - r * 0.1, y + r * 0.35); ctx.line_to(x + r * 0.5, y - r * 0.35)
    ctx.stroke()

def qmark(ctx, x, y, size, col=YELLOW, a=1.0):
    set_font(ctx, size); e = ctx.text_extents("?")
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.35); ctx.show_text("?")

def mug(ctx, x, y, s=1.0, a=1.0, gt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rounded_rect(ctx, -50, -55, 100, 110, 16); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(SKY, a)); ctx.set_line_width(14)
    ctx.arc(55, 0, 28, -1.3, 1.3); ctx.stroke()
    ctx.set_source_rgba(*hexc(WHITE, 0.7 * a)); ctx.set_line_width(7); ctx.set_line_cap(1)
    for k in (-20, 15):
        o = 6 * math.sin(gt * 4 + k)
        ctx.move_to(k, -70); ctx.curve_to(k + 15 + o, -90, k - 15 - o, -110, k, -130); ctx.stroke()
    ctx.restore()

def intro_scene(ctx, gt, sari_mood="worried", forgot=True):
    """kiri: Dimas memperkenalkan diri; kanan: Sari lupa nama."""
    shadow(ctx, 280, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 280, 1180, 60, gt, "happy", ("wave", "down"), look=0.4, phase=0.7,
                talk=0.5 + 0.5 * math.sin(gt * 9))
    text_bubble(ctx, 300, 540, "Halo, aku Dimas!", size=42, col=MINT, tail=-1)
    shadow(ctx, 770, 1185, 110, 0.3)
    draw_person(ctx, SARI, 770, 1180, 64, gt, sari_mood, ("think", "down") if forgot else ("chest", "down"),
                look=-0.4)
    if forgot:
        text_bubble(ctx, 760, 690, "Eh... siapa tadi?", size=40, tail=1, thought=True)
        sweat(ctx, 860, 820 + 8 * ((gt * 1.5) % 1), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    intro_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    after = t >= B2
    intro_scene(ctx, gt, "calm" if after else "worried", forgot=not after)
    if after:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k, (dx, dy) in enumerate(((-120, -40), (0, -110), (120, -40))):
            star4(ctx, 770 + dx * p, 700 + dy * p + 8 * math.sin(gt * 3 + k), 26 * min(1, p), 0.95, YELLOW, gt)

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 450, "RISET 1987", LILAC, min(1, p))
    # panel kiri: Baker = pekerjaan
    q = ease_back(prog(t, 0.2, 0.6))
    rounded_rect(ctx, 90, 530, 420, 620, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9 * min(1, q))); ctx.fill()
    label_pill(ctx, 300, 590, "PEKERJAAN", MINT, min(1, q), size=34)
    shadow(ctx, 300, 1095, 70, 0.3)
    draw_person(ctx, DIMAS, 300, 1090, 36, gt, "happy", ("hip", "down"), look=0.2, a=min(1, q))
    chef_hat(ctx, 300, 1090 - 36 * 7.1, 0.7, min(1, q))
    bread(ctx, 300, 675 + 6 * math.sin(gt * 2), 0.65, min(1, q))
    # panel kanan: Baker = nama
    r = ease_back(prog(t, 0.5, 0.9))
    rounded_rect(ctx, 570, 530, 420, 620, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9 * min(1, r))); ctx.fill()
    label_pill(ctx, 780, 590, "NAMA", PEACH, min(1, r), size=34)
    name_tag(ctx, 780, 820, "Baker", min(1, r), 0.95 * min(1, r) + 0.01, 0.05 * math.sin(gt * 2))
    if t >= B2:
        c = ease_back(prog(t, B2 + 0.3, B2 + 0.7))
        check(ctx, 300, 1040, 50 * min(1, c) + 1, MINT, min(1, c))
        qmark(ctx, 780, 1030 + 8 * math.sin(gt * 3), 140 * min(1, c) + 1, YELLOW, min(1, c))

def s4(ctx, t, gt):
    shadow(ctx, 540, 1185, 110, 0.3)
    draw_person(ctx, SARI, 540, 1180, 62, gt, "worried", ("think", "down"), look=0.0)
    if t < B2:
        p = ease_back(prog(t, 0.0, 0.4))
        name_tag(ctx, 540, 600, "Dimas", min(1, p), min(1, p) + 0.01)
        for k, dx in enumerate((-260, 260)):
            qmark(ctx, 540 + dx, 600 + 10 * math.sin(gt * 3 + k), 90, YELLOW, min(1, p))
    else:
        # label nama melayang pergi & memudar
        f = prog(t, B2, B2 + 1.6)
        name_tag(ctx, 540 + 340 * f, 600 - 160 * f, "Dimas", max(0.0, 1 - f), 1 - 0.4 * f, 0.6 * f)
        for k in range(3):
            q = prog(t, B2 + 0.2 * k, B2 + 0.2 * k + 0.8)
            if 0 < q < 1:
                star4(ctx, 540 + 300 * q + 40 * k, 620 - 140 * q, 18, 1 - q, WHITE, gt)

def s5(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    label_pill(ctx, 540, 450, "NEXT-IN-LINE EFFECT", YELLOW, min(1, p), size=46)
    shadow(ctx, 280, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 280, 1180, 56, gt, "happy", ("wave", "down"), look=0.4, phase=0.7,
                talk=0.5 + 0.5 * math.sin(gt * 9))
    fade = 1.0 if t < B2 else max(0.25, 1 - prog(t, B2, B2 + 1.2))
    text_bubble(ctx, 300, 640, "Aku Dimas!", a=fade, size=42, col=MINT, tail=-1)
    shadow(ctx, 770, 1185, 110, 0.3)
    draw_person(ctx, SARI, 770, 1180, 62, gt, "worried", ("chest", "down"), look=-0.2)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 760, 690, "Nanti aku ngomong apa?", a=min(1, q), size=34, tail=1, thought=True)
        sweat(ctx, 860, 820 + 8 * ((gt * 1.5) % 1), 16, min(1, q))

def s6(ctx, t, gt):
    after = t >= B2
    shadow(ctx, 280, 1185, 100, 0.3)
    draw_person(ctx, DIMAS, 280, 1180, 56, gt, "happy", ("down", "down"), look=0.4, phase=0.7)
    shadow(ctx, 770, 1185, 110, 0.3)
    draw_person(ctx, SARI, 770, 1180, 64, gt, "happy", ("wave", "down") if not after else ("point", "down"),
                look=-0.4, talk=(0.5 + 0.5 * math.sin(gt * 9)) if not after else 0)
    if not after:
        p = ease_back(prog(t, 0.0, 0.4))
        text_bubble(ctx, 720, 620, "Salam kenal, Dimas!", a=min(1, p), size=40, col=PEACH, tail=1)
    else:
        p = ease_back(prog(t, B2, B2 + 0.4))
        name_tag(ctx, 360, 600, "Dimas", min(1, p), 0.8 * min(1, p) + 0.01)
        mug(ctx, 760, 620, 0.9 * min(1, p) + 0.01, min(1, p), gt)
        # rantai penghubung
        q = prog(t, B2 + 0.3, B2 + 0.8)
        ctx.set_source_rgba(*hexc(YELLOW, 0.95)); ctx.set_line_width(8); ctx.set_dash([18, 14]); ctx.set_line_cap(1)
        ctx.move_to(490, 600); ctx.line_to(490 + (680 - 490) * q, 600); ctx.stroke(); ctx.set_dash([])
        if q >= 1:
            heart(ctx, 585, 600 + 6 * math.sin(gt * 4), 24, PINK)
        set_font(ctx, 32); s = "suka kopi"; e = ctx.text_extents(s)
        ctx.set_source_rgba(*hexc(WHITE, min(1, p))); ctx.move_to(760 - e.x_advance / 2, 745); ctx.show_text(s)

def s7(ctx, t, gt):
    intro_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
