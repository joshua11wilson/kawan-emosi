"""Episode 001 — Spotlight effect: orang lain nggak memperhatikan kamu sebanyak yang kamu kira.
Sumber: Gilovich, Medvec & Savitsky (2000), J. Personality & Social Psychology 78(2):211-222 (PubMed 10707330);
Psychology Today ("Stuck in your own spotlight", 2022: tebakan 50%, kenyataan 23%); Wikipedia "Spotlight effect".
"""
from ke_lib import *

TITLE = "Kenapa Kita Merasa Selalu Diperhatikan?"
YT_TITLE = "Kenapa Kita Merasa Selalu Diperhatikan? #shorts"
SLUG = "001-spotlight-effect"
VOICE = "id-ID-GadisNeural"
CATEGORY = "Sosialisasi & percaya diri"

LINES = [
 "Pernah ngerasa semua orang merhatiin kamu, pas salah kostum?",
 "Tenang, yang sadar jauh lebih sedikit.",
 "Di sebuah penelitian, mahasiswa pakai kaos memalukan, lalu masuk ke ruangan penuh orang.",
 "Mereka menebak, separuh ruangan sadar. Ternyata, cuma sekitar seperempat!",
 "Ini namanya spotlight effect. Padahal, orang lain sibuk mikirin dirinya sendiri.",
 "Jadi pas grogi, tarik napas. Sorotannya, nggak seterang itu.",
 "Kirim ke teman yang gampang malu, dan follow kawan emosi. Nah, jujur deh,",
]
RATE = "+18%"
MIN_DUR = [3.8, 3.2, 4.6, 4.6, 4.6, 4.4, 4.4]
SEND_CTA = "Kirim ke teman yang gampang malu!"

TEXTS = [
 [(0, ["Merasa semua orang", "*memperhatikanmu?*"]), (0.6, ["pas *salah* *kostum*"])],
 [(0, ["*Tenang...*"]), (0.3, ["yang sadar *jauh*", "*lebih* *sedikit*"])],
 [(0, ["Eksperimen", "*kaos* *memalukan*"]), (0.55, ["masuk ruangan", "*penuh* *orang*"])],
 [(0, ["Tebakan: *50%*", "bakal sadar"]), (0.5, ["Kenyataan:", "cuma *±23%!*"])],
 [(0, ["*Spotlight* *Effect*"]), (0.35, ["orang lain sibuk", "*mikirin* *dirinya*"])],
 [(0, ["Lagi grogi?", "*Tarik* *napas*"]), (0.45, ["sorotannya *nggak*", "*seterang* itu"])],
 [(0, ["Follow *kawan.emosi*"]), (0.62, ["Nah, *jujur* *deh...*"])],
]
B2 = 0.0

CAPTION = """Pernah ngerasa semua orang merhatiin kamu? 👀
Tenang, kemungkinan besar nggak sebanyak itu.

Dalam penelitian Gilovich dkk. (Cornell University, 2000), mahasiswa yang memakai kaos memalukan menebak sekitar 50% orang di ruangan menyadari kaosnya. Kenyataannya, hanya sekitar 23%. Fenomena ini disebut spotlight effect: kita melebih-lebihkan seberapa diperhatikan diri kita, karena orang lain juga sibuk dengan pikirannya sendiri.

💡 Tips: saat grogi, tarik napas pelan dan ingat bahwa sorotan itu sebagian besar ada di kepala kita sendiri.

Kamu pernah punya momen malu yang ternyata nggak ada yang ingat? Cerita di komentar 👇

✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #kesehatanmental #spotlighteffect #overthinking #percayadiri #faktapsikologi #selflove #kawanemosi #edukasi"""

# ---------- karakter ----------
def pig_icon(ctx, x, y, gt, a):
    """gambar lucu di kaos (bikin malu)."""
    ctx.save(); ctx.translate(x, y + 0.05 * math.sin(gt * 3))
    ctx.arc(0, 0, 0.55, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#FF9EC4", a)); ctx.fill()
    for sx in (-1, 1):
        ctx.move_to(sx * 0.3, -0.42); ctx.line_to(sx * 0.55, -0.7); ctx.line_to(sx * 0.5, -0.3); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.scale(1, 0.7); ctx.arc(0, 0.2, 0.24, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hexc("#E86A9A", a)); ctx.fill()
    ctx.set_source_rgba(*hexc(PLUM1, a))
    for sx in (-1, 1):
        ctx.arc(sx * 0.08, 0.14, 0.045, 0, 2 * math.pi); ctx.fill()
        ctx.arc(sx * 0.24, -0.16, 0.06, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

NARA = Person(SKIN[0], HAIR[0], "long", YELLOW, shirt_icon=pig_icon)
CROWD = [Person(SKIN[2], HAIR[1], "short", MINT), Person(SKIN[1], HAIR[0], "hijab", PEACH, hijab=LILAC),
         Person(SKIN[3], HAIR[2], "curly", SKY), Person(SKIN[1], HAIR[3], "bun", "#F06292")]
CX = [130, 330, 750, 935]

def small_eye(ctx, x, y, s, look_x, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-s, 0); ctx.curve_to(-s * 0.4, -s * 0.75, s * 0.4, -s * 0.75, s, 0)
    ctx.curve_to(s * 0.4, s * 0.75, -s * 0.4, s * 0.75, -s, 0); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    ctx.arc(look_x * s * 0.35, 0, s * 0.32, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.fill()
    ctx.restore()

def stage(ctx, gt, mood, arms, light=1.0, crowd_turn=1.0, eyes=1.0, crowd_mood="neutral", phones=0.0):
    spotlight(ctx, 540, 360, 540, 1105, 230, light)
    shadow(ctx, 540, 1110, 120, 0.3)
    draw_person(ctx, NARA, 540, 1105, 76, gt, mood, arms, look=0.0)
    for i, (p, x) in enumerate(zip(CROWD, CX)):
        draw_bust(ctx, p, x, 1215, 46, gt, crowd_mood, look=0.0, phase=i * 0.9, turn=crowd_turn)
        if eyes > 0:
            bob = 6 * math.sin(gt * 3 + i)
            small_eye(ctx, x - 18, 1000 + bob, 20, 1 if x < 540 else -1, eyes)
            small_eye(ctx, x + 18, 1000 + bob, 20, 1 if x < 540 else -1, eyes)
        if phones > 0:
            phone(ctx, x + 40, 1130, 70 * (0.6 + 0.4 * ease_back(phones)), phones, 0.5 + 0.5 * math.sin(gt * 4 + i))

# ---------- adegan ----------
def s1(ctx, t, gt):
    # HOOK: semua sudah tampil penuh di t=0; Nara cemas di bawah lampu sorot, semua "mata" melihat
    stage(ctx, gt, "worried", ("cover", "cover") if t < B2 else ("down", "down"), light=0.9 + 0.1 * math.sin(gt * 7))
    if t >= B2:
        p = ease_back(prog(t, B2, B2 + 0.4))
        for k, (dx, dy) in enumerate(((-230, -560), (230, -520))):
            star4(ctx, 540 + dx, 1105 + dy, 26 * p, 0.9, YELLOW, gt)

def s2(ctx, t, gt):
    turned = prog(t, B2 - 0.1, B2 + 0.2)
    stage(ctx, gt, "happy" if t > B2 else "neutral", ("down", "down"), light=0.9 - 0.3 * turned,
          crowd_turn=1.0 if turned < 0.5 else 0.0, eyes=1 - prog(t, 0.2, 0.6), crowd_mood="neutral", phones=turned)
    if t > B2:
        heart(ctx, 660, 560 - 20 * math.sin(gt * 3), 22 * ease_back(prog(t, B2, B2 + 0.4)), PINK, 0.9)

def s3(ctx, t, gt):
    # ruangan: pintu kiri, meja + orang duduk di kanan
    rounded_rect(ctx, 70, 560, 190, 520, 16); ctx.set_source_rgba(*hexc("#2E1A40")); ctx.fill()
    rounded_rect(ctx, 85, 575, 160, 505, 10); ctx.set_source_rgba(*hexc("#FFE3B0", 0.85)); ctx.fill()
    ctx.arc(225, 840, 9, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(PLUM1)); ctx.fill()
    seats = [(470, CROWD[0]), (640, CROWD[2]), (810, CROWD[1])]
    for i, (x, p) in enumerate(seats):
        draw_bust(ctx, p, x, 990, 44, gt, "neutral", look=-0.6, phase=i)
    rounded_rect(ctx, 380, 975, 560, 46, 14); ctx.set_source_rgba(*hexc("#8B5E83")); ctx.fill()
    rounded_rect(ctx, 400, 1015, 26, 110, 8); ctx.fill(); rounded_rect(ctx, 895, 1015, 26, 110, 8); ctx.fill()
    for k, x in enumerate((470, 640, 810)):
        rounded_rect(ctx, x - 50, 955, 100, 22, 4); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    k = ease_in_out(prog(t, 0.1, 2.6))
    x = 170 + 150 * k
    walking = 1.0 if 0.1 < t < 2.6 else 0.0
    shadow(ctx, x, 1112, 90, 0.3)
    draw_person(ctx, NARA, x, 1108, 70, gt, "worried" if t > B2 else "neutral", ("down", "down"), look=0.6, walk=walking)
    if t > B2:
        p = ease_back(prog(t, B2, B2 + 0.4))
        sweat(ctx, x + 70, 650, 16 * p, 0.9)

def row_people(ctx, y, n_on, col, t0, t, gt, label, pct, pct_col):
    p_lab = prog(t, t0, t0 + 0.3)
    set_font(ctx, 46)
    ctx.set_source_rgba(1, 1, 1, 0.9 * p_lab); ctx.move_to(120, y - 105); ctx.show_text(label)
    set_font(ctx, 96)
    e = ctx.text_extents(pct)
    ctx.set_source_rgba(*hexc(pct_col, p_lab)); ctx.move_to(960 - e.x_advance, y - 85); ctx.show_text(pct)
    for i in range(8):
        pi = ease_back(prog(t, t0 + 0.05 * i, t0 + 0.05 * i + 0.35))
        if pi <= 0: continue
        x = 160 + i * 108
        on = i < n_on
        c = col if on else "#7A6A90"
        bob = (8 * math.sin(gt * 5 + i)) if on else 0
        ctx.save(); ctx.translate(x, y + bob); ctx.scale(pi, pi)
        people_icon(ctx, 0, 0, 40, c, 1.0)
        ctx.restore()

def s4(ctx, t, gt):
    rounded_rect(ctx, 90, 430, 900, 330, 36); ctx.set_source_rgba(1, 1, 1, 0.07); ctx.fill()
    rounded_rect(ctx, 90, 800, 900, 330, 36); ctx.set_source_rgba(1, 1, 1, 0.07 * prog(t, B2 - 0.2, B2)); ctx.fill()
    row_people(ctx, 660, 4, CORAL, 0.0, t, gt, "TEBAKAN", "50%", CORAL)
    if t > B2 - 0.2:
        row_people(ctx, 1030, 2, YELLOW, B2 - 0.2, t, gt, "KENYATAAN", "±23%", YELLOW)

THOUGHTS = ["heart", "phone", "food", "clock"]

def thought_icon(ctx, kind, x, y, s, gt, a):
    if kind == "heart": heart(ctx, x, y, s * 0.5, PINK, a)
    elif kind == "phone": phone(ctx, x, y, s * 0.9, a, 1.0)
    elif kind == "food":
        ctx.arc(x, y - s * 0.05, s * 0.5, 0, math.pi); ctx.set_source_rgba(*hexc(PEACH, a)); ctx.fill()
        for k in range(3):
            ctx.move_to(x - s * 0.25 + k * s * 0.25, y - s * 0.2)
            ctx.curve_to(x - s * 0.35 + k * s * 0.25, y - s * 0.45, x - s * 0.15 + k * s * 0.25, y - s * 0.55, x - s * 0.25 + k * s * 0.25, y - s * 0.75)
            ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.set_line_width(5); ctx.stroke()
    elif kind == "clock":
        ctx.arc(x, y, s * 0.45, 0, 2 * math.pi); ctx.set_source_rgba(*hexc(SKY, a)); ctx.fill()
        ctx.set_source_rgba(*hexc(PLUM1, a)); ctx.set_line_width(6)
        ctx.move_to(x, y); ctx.line_to(x, y - s * 0.3); ctx.stroke()
        ang = gt * 2
        ctx.move_to(x, y); ctx.line_to(x + s * 0.25 * math.cos(ang), y + s * 0.25 * math.sin(ang)); ctx.stroke()

def s5(ctx, t, gt):
    spotlight(ctx, 540, 360, 540, 1000, 170, 0.8 * (1 - 0.6 * prog(t, B2, B2 + 0.6)))
    shadow(ctx, 540, 1005, 100, 0.3)
    draw_person(ctx, NARA, 540, 1000, 62, gt, "shock" if t < B2 else "happy", ("down", "down"))
    pos = [(160, 900), (330, 1215), (750, 1215), (920, 900)]
    for i, ((x, y), p) in enumerate(zip(pos, CROWD)):
        draw_bust(ctx, p, x, y, 42, gt, "neutral" if i % 2 else "happy", look=0.0, phase=i)
        pb = ease_back(prog(t, B2 + 0.1 * i, B2 + 0.1 * i + 0.4))
        if pb > 0:
            bx, byy = x + (40 if x < 540 else -40), y - 230 - (0 if y < 1000 else 0)
            ctx.save(); ctx.translate(bx, byy); ctx.scale(pb, pb)
            bubble(ctx, 0, 0, 130, 100, tail=(-0.3 if x < 540 else 0.3, 1), thought=True)
            thought_icon(ctx, THOUGHTS[i], 0, 4, 60, gt, 1.0)
            ctx.restore()

def s6(ctx, t, gt):
    dim = 1 - 0.75 * ease_in_out(prog(t, B2 - 0.3, B2 + 1.0))
    spotlight(ctx, 540, 360, 540, 1105, 230, dim)
    k = 0.5 + 0.5 * math.sin(t * 2.0 - 1.57)
    breath_ring(ctx, 540, 760, 300, k, 0.9, MINT)
    shadow(ctx, 540, 1110, 120, 0.3)
    draw_person(ctx, NARA, 540, 1105, 76, gt, "calm", ("chest", "chest"), breathe=k, bob=0.0)
    set_font(ctx, 40)
    word = "tarik..." if k > 0.5 and math.cos(t * 2.0 - 1.57) > 0 else ("hembuskan..." if math.cos(t * 2.0 - 1.57) < 0 else "tarik...")
    e = ctx.text_extents(word)
    ctx.set_source_rgba(*hexc(MINT, 0.9)); ctx.move_to(540 - e.x_advance / 2, 455); ctx.show_text(word)

def s7(ctx, t, gt):
    # LOOP: komposisi sama dengan adegan 1 (Nara di bawah lampu sorot, semua melihat)
    stage(ctx, gt, "happy" if t < B2 else "worried", ("down", "wave") if t < B2 else ("cover", "cover"),
          light=0.9 + 0.1 * math.sin(gt * 7))

SCENES = [s1, s2, s3, s4, s5, s6, s7]
