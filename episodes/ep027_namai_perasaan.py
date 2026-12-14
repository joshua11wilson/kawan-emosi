"""Episode 027 — Affect labeling: menamai perasaan bikin emosi lebih reda (Lieberman dkk., 2007).
Sumber (dicek 14 Des 2026):
(1) UCLA Health news release (21 Jun 2007), "Putting feelings into words produces therapeutic effects in the brain":
    30 peserta (18-36 th) di-scan fMRI sambil melihat foto wajah ekspresif; memilih kata emosi ("angry"/"fearful")
    atau nama ("Harry"/"Sally"). Lieberman: "When you attach the word 'angry,' you see a decreased response in the
    amygdala"; analogi rem lampu kuning: "you seem to be hitting the brakes on your emotional responses";
    efeknya "likely to be modest". Jurnal: Psychological Science 2007 (Lieberman, Eisenberger, Crockett, Tom,
    Pfeifer, Way), PubMed 17576282.
(2) National Geographic, "Say What You Feel" (Virginia Hughes, 2013): desain studi sama (foto wajah, kata emosi vs
    nama); Kircanski dkk. 2012: mahasiswa takut laba-laba yang menyebutkan rasa takutnya "more willing to get closer
    to the spider a week later"; orang umumnya mengira menamai emosi justru memperparah.
(3) Greater Good in Action (UC Berkeley), "Naming Your Emotions": latihan "I feel ___", mengutip Burklund dkk. 2014
    dan Kircanski dkk. 2012; catatan: paling berguna untuk emosi negatif yang kuat.
Narasi hanya memakai: 2007, peneliti UCLA, 30 orang, foto wajah, memilih kata seperti "marah", respons amigdala lebih
rendah, nama affect labeling, analogi rem (dibuat "rem pelan" karena efeknya sedang), tips "aku lagi kesal/cemas".
"""
from ke_lib import *

TITLE = "Lagi Kesel Tapi Bingung Kenapa?"
YT_TITLE = "Cara Cepat Redakan Emosi: Kasih Nama Perasaanmu #shorts"
SLUG = "027-namai-perasaan"
VOICE = "id-ID-ArdiNeural"
CATEGORY = "Kesehatan mental sehari-hari"

LINES = [
 "Lagi kesel, tapi bingung sebenarnya kenapa?",
 "Coba kasih nama perasaannya. Ini ada risetnya.",
 "Tahun dua ribu tujuh, peneliti UCLA memindai otak tiga puluh orang yang melihat foto wajah emosional.",
 "Saat mereka memilih kata seperti marah, respons amigdala, bagian otak pengolah emosi, jadi lebih rendah.",
 "Namanya affect labeling. Seperti menginjak rem pelan, untuk emosi.",
 "Tipsnya, bilang dalam hati, aku lagi kesal, atau, aku lagi cemas.",
 "Kirim ke teman yang suka mendem perasaan, dan follow kawan emosi. Jadi, lagi kesel kenapa?",
]
RATE = "+15%"
MIN_DUR = [3.0, 3.6, 5.6, 5.6, 4.6, 4.8, 5.4]
SEND_CTA = "Kirim ke teman yang suka mendem!"

TEXTS = [
 [(0, ["Lagi *kesel* tapi", "*bingung* kenapa?"])],
 [(0, ["Kasih *nama*", "perasaannya"]), (0.45, ["Ada *risetnya*!"])],
 [(0, ["Peneliti *UCLA*, *2007*"]), (0.45, ["*30* orang lihat", "foto *wajah* *emosional*"])],
 [(0, ["Pilih kata *\"marah\"*"]), (0.4, ["respons *amigdala*", "jadi lebih *rendah*"])],
 [(0, ["*Affect* *labeling*"]), (0.4, ["seperti *rem* *pelan*", "untuk emosi"])],
 [(0, ["Bilang dalam hati:"]), (0.4, ["\"aku lagi *kesal*\"", "\"aku lagi *cemas*\""])],
 [(0, ["Follow *kawan.emosi*"]), (0.6, ["Lagi *kesel*", "kenapa?"])],
]
B2 = 0.0

CAPTION = """Lagi kesel atau gelisah, tapi bingung sebenarnya kenapa? 😤

Coba deh kasih nama perasaannya. Tahun 2007, peneliti UCLA (Matthew Lieberman dkk., jurnal Psychological Science) memindai otak 30 orang yang melihat foto wajah emosional. Saat mereka memilih kata emosi seperti "marah" untuk wajah itu, respons amigdala (bagian otak yang mengolah emosi) lebih rendah dibanding saat memilih nama orang. Kata Lieberman, rasanya seperti menginjak rem untuk respons emosi, walau efeknya tidak besar.

Namanya affect labeling. Riset lanjutan (Kircanski dkk., 2012) menemukan mahasiswa yang takut laba-laba dan menyebutkan rasa takutnya lebih berani mendekat seminggu kemudian. Lucunya, banyak orang justru mengira menamai emosi bakal bikin makin parah.

💡 Tips:
1. Bilang dalam hati atau tulis: "aku lagi kesal", "aku lagi cemas", "aku lagi kecewa".
2. Cukup satu dua kata, nggak perlu langsung cari solusi.
3. Kalau perasaan berat terus muncul dan mengganggu aktivitas, nggak apa-apa cerita ke orang terpercaya atau psikolog.

Perasaan apa yang paling sering kamu rasain minggu ini? Tulis satu kata di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #kawanemosi #edukasi #emosi #affectlabeling #kelolaemosi #selflove #faktapsikologi"""

# ---------- karakter ----------
RANI = Person(SKIN[1], HAIR[1], "hijab", LILAC, pants="#2F3A5A", hijab=SKY)          # tokoh utama
FACES = [Person(SKIN[0], HAIR[0], "spiky", CORAL), Person(SKIN[3], HAIR[2], "curly", MINT),
         Person(SKIN[2], HAIR[3], "long", SKY)]


def label_pill(ctx, x, y, text, col, a=1.0, size=40):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 50
    rounded_rect(ctx, x - w / 2, y - 34, w, 68, 34); ctx.set_source_rgba(*hexc(col, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.move_to(x - e.x_advance / 2, y + 14); ctx.show_text(text)

def text_bubble(ctx, x, y, text, a=1.0, size=44, col=WHITE, tcol=PLUM1, tail=-1, thought=False):
    set_font(ctx, size); e = ctx.text_extents(text); w = e.x_advance + 60; h = size * 1.9
    bubble(ctx, x, y, w, h, tail=(tail, 1), a=a, col=col, thought=thought)
    ctx.set_source_rgba(*hexc(tcol, a)); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(text)

def small_label(ctx, x, y, text, size=32, col=WHITE, a=1.0):
    set_font(ctx, size); e = ctx.text_extents(text)
    ctx.set_source_rgba(*hexc(col, a)); ctx.move_to(x - e.x_advance / 2, y); ctx.show_text(text)

def storm(ctx, x, y, s, a=1.0, gt=0.0):
    """awan kusut + petir di atas kepala."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(gt * 3))
    ctx.set_source_rgba(*hexc("#6F5B86", a))
    for dx, dy, r in [(-0.6, 0.1, 0.45), (0, -0.15, 0.6), (0.6, 0.1, 0.45), (0, 0.2, 0.5)]:
        ctx.new_path(); ctx.arc(dx * s, dy * s, r * s, 0, 2 * math.pi); ctx.fill()
    # coretan kusut
    ctx.set_source_rgba(*hexc(WHITE, 0.7 * a)); ctx.set_line_width(5); ctx.new_path()
    for k in range(40):
        ang = k * 0.9 + gt * 2
        rr = s * (0.15 + 0.25 * ((k * 37) % 10) / 10)
        px, py = rr * math.cos(ang), rr * math.sin(ang) * 0.6
        ctx.line_to(px, py)
    ctx.stroke()
    if int(gt * 3) % 2 == 0:
        ctx.set_source_rgba(*hexc(YELLOW, a)); ctx.new_path()
        ctx.move_to(0.1 * s, 0.6 * s); ctx.line_to(-0.15 * s, 1.05 * s); ctx.line_to(0.05 * s, 1.05 * s)
        ctx.line_to(-0.1 * s, 1.45 * s); ctx.line_to(0.3 * s, 0.9 * s); ctx.line_to(0.1 * s, 0.9 * s)
        ctx.line_to(0.25 * s, 0.6 * s); ctx.close_path(); ctx.fill()
    ctx.restore()

def brain(ctx, x, y, s, a=1.0, amyg=1.0, gt=0.0):
    """otak samping; amyg 0..1 = kecerahan 'alarm' amigdala."""
    ctx.save(); ctx.translate(x, y)
    ctx.new_path()
    for dx, dy, r in [(-0.45, -0.1, 0.42), (-0.1, -0.35, 0.45), (0.35, -0.25, 0.42), (0.55, 0.1, 0.35),
                      (0.1, 0.15, 0.45), (-0.4, 0.2, 0.35)]:
        ctx.new_sub_path(); ctx.arc(dx * s, dy * s, r * s, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6)
    for k in range(4):
        ctx.new_path(); ctx.arc(-0.4 * s + k * 0.3 * s, -0.1 * s, 0.2 * s, 3.4, 5.6); ctx.stroke()
    # batang otak
    rounded_rect(ctx, 0.05 * s, 0.45 * s, 0.22 * s, 0.45 * s, 0.1 * s)
    ctx.set_source_rgba(*hexc(PINK, a)); ctx.fill()
    # amigdala
    pulse = 1 + 0.25 * amyg * math.sin(gt * 10)
    ctx.new_path(); ctx.arc(0.05 * s, 0.25 * s, 0.13 * s * pulse, 0, 2 * math.pi)
    col = CORAL if amyg > 0.5 else MINT
    ctx.set_source_rgba(*hexc(col, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()
    if amyg > 0.05:
        for k in range(3):
            r = (0.2 + 0.18 * k + 0.1 * ((gt * 1.5) % 1)) * s
            ctx.new_path(); ctx.arc(0.05 * s, 0.25 * s, r, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc(CORAL, a * amyg * (0.6 - 0.18 * k))); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def photo(ctx, p, x, y, w, gt, mood, a=1.0, phase=0.0):
    rounded_rect(ctx, x - w / 2, y - w * 0.62, w, w * 1.24, 18); ctx.set_source_rgba(*hexc(WHITE, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); rounded_rect(ctx, x - w / 2 + 14, y - w * 0.62 + 14, w - 28, w * 1.24 - 28, 12); ctx.clip()
    ctx.set_source_rgba(*hexc("#F3E6FF", a)); ctx.paint()
    draw_bust(ctx, p, x, y + w * 0.62 + w * 0.05, w * 0.21, gt, mood, phase=phase, a=a)
    ctx.restore()

def pedal(ctx, x, y, s, press, a=1.0):
    """pedal rem; press 0..1."""
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(14)
    ctx.move_to(0, -s * 1.2); ctx.line_to(0, -s * 0.2 + press * s * 0.2); ctx.stroke()
    ctx.rotate(-0.25 + 0.25 * press)
    rounded_rect(ctx, -s * 0.6, -s * 0.3, s * 1.2, s * 0.6, s * 0.12)
    ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6); ctx.stroke()
    set_font(ctx, int(s * 0.3)); e = ctx.text_extents("REM")
    ctx.move_to(-e.x_advance / 2, s * 0.1); ctx.show_text("REM")
    ctx.restore()

def hook_scene(ctx, gt):
    """Rani kesal, awan kusut di atas kepala, tanda tanya."""
    shadow(ctx, 420, 1185, 115, 0.3)
    draw_person(ctx, RANI, 420, 1180, 68, gt, "angry", ("hip", "hip"), look=0.3)
    storm(ctx, 430, 520, 120, 1.0, gt)
    for k, (x, y) in enumerate([(760, 620), (860, 800), (720, 900)]):
        set_font(ctx, 110 - 20 * k); ctx.set_source_rgba(*hexc((YELLOW, PEACH, LILAC)[k], 1))
        ctx.move_to(x, y + 10 * math.sin(gt * 3 + k)); ctx.show_text("?")
    sweat(ctx, 330, 760 + 6 * math.sin(gt * 3), 16, 0.9)

# ---------- adegan ----------
def s1(ctx, t, gt):
    hook_scene(ctx, gt)  # HOOK: penuh sejak t=0

def s2(ctx, t, gt):
    shadow(ctx, 360, 1185, 115, 0.3)
    draw_person(ctx, RANI, 360, 1180, 66, gt, "calm" if t < B2 else "happy",
                ("think" if t < B2 else "up", "down"), look=0.5)
    q = min(1, ease_back(prog(t, 0.0, 0.35)))
    # label nama perasaan seperti stiker
    ctx.save(); ctx.translate(760, 700); ctx.rotate(-0.08)
    label_pill(ctx, 0, 0, "kesal", CORAL, min(1, q), size=56); ctx.restore()
    label_pill(ctx, 760, 830, "cemas", LILAC, min(1, ease_back(prog(t, 0.2, 0.55))), size=48)
    label_pill(ctx, 700, 560, "kecewa", PEACH, min(1, ease_back(prog(t, 0.35, 0.7))), size=44)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        label_pill(ctx, 540, 440, "ADA RISETNYA!", MINT, c, size=44)
        for k, (x, y) in enumerate([(900, 600), (960, 900), (620, 960)]):
            star4(ctx, x, y + 10 * math.sin(gt * 3 + k), 30 * c + 0.1, c, (YELLOW, MINT, PINK)[k], gt)

def s3(ctx, t, gt):
    p = min(1, ease_back(prog(t, 0.0, 0.35)))
    label_pill(ctx, 540, 440, "UCLA, 2007", LILAC, p)
    brain(ctx, 540, 720, 170 * p + 1, min(1, p), amyg=1.0, gt=gt)
    if t >= B2:
        moods = ["angry", "shock", "sad"]
        for k, pp in enumerate(FACES):
            c = min(1, ease_back(prog(t, B2 + 0.12 * k, B2 + 0.12 * k + 0.4)))
            photo(ctx, pp, 250 + 290 * k, 1040, 190 * c + 1, gt, moods[k], min(1, c), phase=k)
        label_pill(ctx, 540, 1215, "30 ORANG", YELLOW, min(1, ease_back(prog(t, B2 + 0.4, B2 + 0.8))), size=36)

def s4(ctx, t, gt):
    calm = ease_out(prog(t, B2 + 0.2, B2 + 1.4)) if t >= B2 else 0.0
    photo(ctx, FACES[0], 250, 760, 260, gt, "angry")
    # dua pilihan kata
    q = min(1, ease_back(prog(t, 0.1, 0.45)))
    label_pill(ctx, 250, 1010, "\"marah\"", CORAL, q, size=44)
    if t > 0.9:
        c = min(1, ease_out(prog(t, 0.9, 1.3)))
        ctx.set_source_rgba(*hexc(MINT, c)); ctx.set_line_width(12)
        ctx.move_to(370, 1000); ctx.line_to(400, 1035); ctx.line_to(450, 965); ctx.stroke()
    small_label(ctx, 250, 1110, "bukan \"Budi\"", 34, a=0.8 * q)
    brain(ctx, 760, 760, 190, 1.0, amyg=1.0 - calm, gt=gt)
    if calm > 0.3:
        label_pill(ctx, 760, 1080, "LEBIH TENANG", MINT, min(1, calm), size=38)
    label_pill(ctx, 760, 470, "AMIGDALA", PINK, min(1, ease_back(prog(t, 0, 0.35))), size=40)

def s5(ctx, t, gt):
    shadow(ctx, 300, 1185, 110, 0.3)
    press = ease_out(prog(t, 0.6, 1.4)) if t >= B2 else 0.0
    draw_person(ctx, RANI, 300, 1180, 64, gt, "calm" if press > 0.5 else "worried", ("chest", "down"), look=0.5)
    label_pill(ctx, 540, 450, "AFFECT LABELING", CORAL, min(1, ease_back(prog(t, 0, 0.35))), size=44)
    storm(ctx, 760, 680, 100 * (1 - 0.7 * press) + 1, 1.0 - 0.8 * press, gt)
    if t >= B2:
        c = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        pedal(ctx, 760, 1020, 150 * c + 1, ease_out(prog(t, B2 + 0.5, B2 + 1.1)), min(1, c))
        if press > 0.5:
            ctx.new_path(); breath_ring(ctx, 300, 760, 140, (gt * 0.5) % 1, 0.8)

def s6(ctx, t, gt):
    shadow(ctx, 330, 1185, 110, 0.3)
    draw_person(ctx, RANI, 330, 1180, 64, gt, "calm", ("chest", "down"), look=0.6,
                talk=0.3 + 0.3 * math.sin(gt * 8))
    q = min(1, ease_back(prog(t, 0.05, 0.45)))
    text_bubble(ctx, 720, 620, "aku lagi kesal", min(1, q), size=46, thought=True, tail=-1)
    if t >= B2:
        q2 = min(1, ease_back(prog(t, B2, B2 + 0.4)))
        text_bubble(ctx, 760, 860, "aku lagi cemas", min(1, q2), size=46, thought=True, tail=-1, col=MINT)
        for k in range(3):
            heart(ctx, 600 + 150 * k, 1040 + 10 * math.sin(gt * 3 + k), 22 * q2 + 0.1, PINK, min(1, q2))

def s7(ctx, t, gt):
    hook_scene(ctx, gt)  # LOOP: sama dengan adegan 1

SCENES = [s1, s2, s3, s4, s5, s6, s7]
