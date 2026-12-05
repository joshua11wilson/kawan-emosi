"""Episode 009 — Puji usahanya, bukan "pintar"-nya (praise for effort vs intelligence).
Sumber utama: Mueller, C. M. & Dweck, C. S. (1998). "Praise for intelligence can undermine children's motivation
and performance." J Pers Soc Psychol 75(1):33-52 (PDF columbia.edu). Studi 1: 128 anak kelas 5 (10-12 th).
Semua dapat "Wow, you did very well on these problems", lalu dipuji kemampuan ("You must be smart at these
problems") atau usaha ("You must have worked hard at these problems"). Kutipan: "Most children who received
intelligence feedback chose performance goals (67%), whereas few who received effort feedback preferred this
type of goal (8%). Instead, those who received effort feedback chose learning goals (92%)." Performance goal =
soal yang gampang supaya tetap terlihat pintar; learning goal = soal menantang untuk belajar. Setelah soal sulit,
anak yang dipuji pintar kurang menikmati, kurang mau bertahan, dan skornya turun; yang dipuji usaha naik.
Dicek di: (2) Dweck (2008), "The Perils and Promises of Praise", Educational Leadership (ASCD): "Most of those
praised for intelligence wanted the easy task, whereas most of those praised for effort wanted the challenging
task and the opportunity to learn." (3) Lumen Learning "Psych in Real Life: Growth Mindsets" (buku teks
psikologi terbuka) merangkum studi yang sama.
Catatan nuansa: efek intervensi mindset di sekolah secara umum kecil (Sisk dkk. 2018) -> narasi hanya
menyebut hasil studi 1998, tanpa klaim berlebihan.
"""
from ke_lib import *

TITLE = "Dipuji Pintar, Kok Malah Takut Coba?"
YT_TITLE = "Cara Memuji Anak: Puji Usaha, Bukan Pintarnya #shorts"
SLUG = "009-pujian-usaha"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Tips keluarga"

LINES = [
 "Pernah nggak, anak dipuji pintar, eh malah takut coba soal yang sulit?",
 "Ternyata, cara kita memuji itu ngaruh.",
 "Tahun 1998, Mueller dan Dweck meneliti anak kelas lima. Ada yang dipuji pintar, ada yang dipuji usahanya.",
 "Yang dipuji pintar, 67 persen pilih soal gampang. Yang dipuji usaha, cuma 8 persen.",
 "Pujian pintar bikin anak sibuk jaga citra. Pujian usaha bikin dia berani mencoba.",
 "Jadi, puji prosesnya. Wah, kamu gigih banget nyobanya!",
 "Kirim ke orang tua yang kamu kenal, dan follow kawan emosi. Nah, pernah nggak,",
]
RATE = "+15%"
MIN_DUR = [3.8, 2.4, 5.2, 5.0, 4.6, 3.6, 4.2]
SEND_CTA = "Kirim ke orang tua yang kamu kenal!"

TEXTS = [
 [(0, ["Dipuji *pintar*,", "kok malah *takut* *coba?*"])],
 [(0, ["Ternyata..."]), (0.3, ["cara *memuji*", "itu *ngaruh*"])],
 [(0, ["Riset *1998*", "*Mueller* & *Dweck*"]), (0.45, ["dipuji *pintar*", "vs dipuji *usaha*"])],
 [(0, ["Dipuji *pintar*:", "*67%* pilih soal *gampang*"]), (0.5, ["Dipuji *usaha*:", "cuma *8%*"])],
 [(0, ["Pujian *pintar* =", "sibuk *jaga* *citra*"]), (0.5, ["Pujian *usaha* =", "*berani* *mencoba*"])],
 [(0, ["Puji *prosesnya*"]), (0.35, ["\"Kamu *gigih* banget", "nyobanya!\""])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *pernah* *nggak...*"])],
]
B2 = 0.0
STORY_TIME = 1.0
STORY_TEXT = ["Dipuji *pintar*,", "kok malah *takut* *coba?*"]

CAPTION = """Pernah muji anak "kamu pintar banget!", tapi dia malah takut mencoba soal yang sulit? 🤔

Ternyata cara memuji itu ngaruh. Tahun 1998, psikolog Claudia Mueller dan Carol Dweck meneliti anak kelas 5. Setelah mengerjakan soal, sebagian dipuji kepintarannya ("kamu pasti pintar"), sebagian dipuji usahanya ("kamu pasti kerja keras"). Saat disuruh memilih soal berikutnya, 67% anak yang dipuji pintar memilih soal yang gampang, sedangkan dari yang dipuji usaha cuma 8%; sisanya memilih soal yang menantang supaya bisa belajar. Setelah ketemu soal sulit, anak yang dipuji pintar juga lebih cepat menyerah dan kurang menikmati tugasnya.

Kenapa? Pujian "pintar" bikin anak sibuk menjaga citra pintarnya, jadi takut kelihatan gagal. Pujian usaha bikin dia melihat kesulitan sebagai bagian dari belajar.

💡 Tips: puji hal yang bisa dia kendalikan: usaha, strategi, kegigihan. Contoh: "Kamu gigih banget nyobanya!" atau "Cara kamu cari jalan keluarnya keren!" Bonus: ini juga bisa kamu pakai ke adik, murid, bahkan diri sendiri.

Waktu kecil, kamu lebih sering dipuji pintar atau dipuji usaha? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #parenting #keluarga #growthmindset #psikologianak #tipsparenting"""

# ---------- karakter & properti ----------
SARI = Person(SKIN[1], HAIR[0], "hijab", CORAL, pants="#2F3A5A", hijab=LILAC)        # ibu (tokoh utama)
DIMAS = Person(SKIN[2], HAIR[0], "short", SKY, pants="#3A3F6B")                     # anak
KID_A = Person(SKIN[0], HAIR[1], "bun", PEACH, pants="#3B3355")
KID_B = Person(SKIN[3], HAIR[2], "curly", MINT, pants="#2F3A5A")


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

def paper(ctx, x, y, label, col, a=1.0, w=190, h=230, rot=0.0):
    """kertas soal dengan label (MUDAH / SULIT)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rounded_rect(ctx, -w / 2, -h / 2, w, h, 16); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    for k in range(4):
        ctx.rectangle(-w / 2 + 24, -h / 2 + 90 + k * 30, w - 48 - (k % 2) * 40, 8)
        ctx.set_source_rgba(*hexc("#C9B8DD", a)); ctx.fill()
    set_font(ctx, 34); e = ctx.text_extents(label)
    rounded_rect(ctx, -e.x_advance / 2 - 14, -h / 2 + 18, e.x_advance + 28, 50, 14)
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(-e.x_advance / 2, -h / 2 + 56); ctx.show_text(label)
    ctx.restore()

def table(ctx, x, y, w):
    rounded_rect(ctx, x - w / 2, y, w, 34, 12); ctx.set_source_rgba(*hexc("#B07A5A")); ctx.fill()
    for sx in (-1, 1):
        ctx.rectangle(x + sx * (w / 2 - 50) - 12, y + 30, 24, 100); ctx.set_source_rgba(*hexc("#8E5E45")); ctx.fill()

def mountain(ctx, x, y, w, h, a=1.0, flag=0.0, gt=0.0):
    ctx.move_to(x - w / 2, y); ctx.line_to(x, y - h); ctx.line_to(x + w / 2, y); ctx.close_path()
    ctx.set_source_rgba(*hexc("#8B6FB8", a)); ctx.fill()
    ctx.move_to(x - w * 0.12, y - h * 0.76); ctx.line_to(x, y - h); ctx.line_to(x + w * 0.12, y - h * 0.76)
    ctx.line_to(x + w * 0.04, y - h * 0.82); ctx.line_to(x - w * 0.04, y - h * 0.72); ctx.close_path()
    ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
    if flag > 0:
        ctx.rectangle(x - 3, y - h - 90 * flag, 6, 90 * flag); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill()
        wv = 6 * math.sin(gt * 6)
        ctx.move_to(x + 3, y - h - 90 * flag); ctx.line_to(x + 60 * flag, y - h - 72 * flag + wv)
        ctx.line_to(x + 3, y - h - 54 * flag); ctx.close_path(); ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.fill()

def home_scene(ctx, gt, kid_mood="worried", mom_mood="happy", praise="Kamu pintar banget!", sweat_on=True):
    """ibu memuji, anak menatap soal sulit."""
    shadow(ctx, 330, 1185, 120, 0.3)
    draw_person(ctx, SARI, 330, 1180, 64, gt, mom_mood, ("wave", "down"), look=0.4,
                talk=0.5 + 0.5 * math.sin(gt * 9))
    table(ctx, 830, 1050, 340)
    paper(ctx, 880, 958, "SULIT", CORAL, w=150, h=180, rot=0.08)
    shadow(ctx, 720, 1185, 80, 0.3)
    draw_person(ctx, DIMAS, 700, 1180, 44, gt, kid_mood, ("think", "down"), look=0.5, phase=1.3)
    if sweat_on:
        sweat(ctx, 760, 860 + 8 * ((gt * 1.5) % 1), 16, 0.9)
    text_bubble(ctx, 360, 560, praise, size=44, tail=-1)
    for k, (dx, dy) in enumerate(((-260, -10), (270, -40))):
        star4(ctx, 360 + dx, 560 + dy + 8 * math.sin(gt * 3 + k), 26, 0.9, YELLOW, gt)

# ---------- adegan ----------
def s1(ctx, t, gt):
    home_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    after = t >= B2
    home_scene(ctx, gt, "worried", "worried" if after else "happy")
    if after:
        p = ease_back(prog(t, B2, B2 + 0.4))
        # bola lampu ide di atas ibu
        ctx.arc(160, 760, 46 * p + 0.1, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(YELLOW)); ctx.fill()
        rounded_rect(ctx, 140, 800, 40 * p + 0.1, 30, 8); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
        for j in range(6):
            an = j * math.pi / 3 + gt
            ctx.move_to(160 + 62 * math.cos(an) * p, 760 + 62 * math.sin(an) * p)
            ctx.line_to(160 + 82 * math.cos(an) * p, 760 + 82 * math.sin(an) * p)
            ctx.set_source_rgba(*hexc(YELLOW)); ctx.set_line_width(8); ctx.stroke()

def s3(ctx, t, gt):
    p = ease_back(prog(t, 0.0, 0.4))
    rounded_rect(ctx, 100, 470, 880 * p + 1, 670, 30); ctx.set_source_rgba(*hexc("#3A2550", 0.9)); ctx.fill()
    label_pill(ctx, 540, 470, "RISET 1998", LILAC, min(1, p))
    for k, (x, kid) in enumerate(((300, KID_A), (780, KID_B))):
        shadow(ctx, x, 1105, 80, 0.3)
        draw_person(ctx, kid, x, 1100, 46, gt, "happy", ("down", "down"), look=0.0, phase=k)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 300, 640, "Kamu pintar!", a=min(1, q), size=40, col=PEACH, tail=1)
        q2 = ease_back(prog(t, B2 + 0.4, B2 + 0.8))
        text_bubble(ctx, 780, 640, "Kamu kerja keras!", a=min(1, q2), size=40, col=MINT, tail=-1)
    else:
        star4(ctx, 540, 760 + 8 * math.sin(gt * 3), 34 * min(1, p), 0.9, YELLOW, gt)

def bar(ctx, x, y_base, h, col, val, pct, label, a=1.0):
    rounded_rect(ctx, x - 100, y_base - h, 200, h + 1, 20); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    if pct > 0.2:
        set_font(ctx, 68); txt = f"{int(round(val * pct))}%"; e = ctx.text_extents(txt)
        ctx.set_source_rgba(*hexc(WHITE, a)); ctx.move_to(x - e.x_advance / 2, y_base - h - 24); ctx.show_text(txt)
    label_pill(ctx, x, y_base + 70, label, col, a, size=36)

def s4(ctx, t, gt):
    yb = 1060
    p0 = ease_back(prog(t, 0.0, 0.35))
    paper(ctx, 540, 560, "MUDAH", MINT, a=min(1, p0), w=150, h=180)
    p1 = ease_out(prog(t, 0.1, 1.0))
    bar(ctx, 320, yb, 520 * 0.67 * p1 + 1, CORAL, 67, p1, "PINTAR")
    if t >= B2:
        p2 = ease_out(prog(t, B2, B2 + 0.9))
        bar(ctx, 760, yb, 520 * 0.08 * p2 + 1, MINT, 8, p2, "USAHA")
    ctx.set_source_rgba(*hexc(WHITE, 0.6)); ctx.rectangle(160, yb, 760, 5); ctx.fill()

def s5(ctx, t, gt):
    # kiri: anak dipuji pintar memegang soal mudah, cemas; kanan: anak dipuji usaha mendaki gunung "SULIT"
    p = ease_back(prog(t, 0.0, 0.4))
    shadow(ctx, 270, 1185, 90, 0.3)
    draw_person(ctx, KID_A, 270, 1180, 50, gt, "worried", ("chest", "down"), look=0.3)
    paper(ctx, 270, 640, "MUDAH", MINT, a=min(1, p), w=150, h=180)
    sweat(ctx, 330, 880 + 8 * ((gt * 1.5) % 1), 14, 0.85)
    if t >= B2:
        q = ease_back(prog(t, B2, B2 + 0.5))
        mountain(ctx, 790, 1180, 420, 520 * min(1, q) + 1, flag=prog(t, B2 + 0.4, B2 + 0.9), gt=gt)
        set_font(ctx, 38); e = ctx.text_extents("SULIT")
        ctx.set_source_rgba(*hexc(WHITE, min(1, q))); ctx.move_to(790 - e.x_advance / 2, 1140); ctx.show_text("SULIT")
        shadow(ctx, 700, 1000, 60, 0.25)
        draw_person(ctx, KID_B, 690, 1000 - 40 * min(1, q), 40, gt, "happy", ("up", "wave"), look=0.3, phase=1)
        for k in range(3):
            star4(ctx, 600 + k * 180, 560 + 10 * math.sin(gt * 3 + k), 22 * min(1, q), 0.9, YELLOW, gt)

def s6(ctx, t, gt):
    after = t >= B2
    shadow(ctx, 330, 1185, 120, 0.3)
    draw_person(ctx, SARI, 330, 1180, 64, gt, "happy", ("down", "point") if not after else ("wave", "down"),
                look=0.4, talk=(0.5 + 0.5 * math.sin(gt * 9)) if after else 0)
    shadow(ctx, 760, 1185, 80, 0.3)
    draw_person(ctx, DIMAS, 760, 1180, 46, gt, "happy" if after else "calm",
                ("up", "up") if after else ("think", "down"), look=-0.4, phase=1.3)
    paper(ctx, 900, 870, "SULIT", CORAL, w=150, h=180, rot=0.1)
    if after:
        p = ease_back(prog(t, B2, B2 + 0.4))
        text_bubble(ctx, 400, 560, "Kamu gigih banget!", a=min(1, p), size=44, tail=-1)
        for k in range(4):
            heart(ctx, 640 + k * 70, 720 - 30 * ((gt + k * 0.3) % 1) * 3, 22 * min(1, p), PINK)
    else:
        label_pill(ctx, 540, 560, "USAHA  STRATEGI  GIGIH", YELLOW, min(1, ease_back(prog(t, 0, 0.4))), size=38)

def s7(ctx, t, gt):
    home_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
