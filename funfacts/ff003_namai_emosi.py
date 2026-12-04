"""Fun fact 003 — Menamai emosi (affect labeling) meredakan respons emosi.
Sumber 1: Lieberman dkk. (2007), "Putting Feelings Into Words: Affect Labeling Disrupts Amygdala Activity in Response
to Affective Stimuli", Psychological Science 18(5), 421-428 (PDF lab UCLA SAN + rilis UCLA Health 21 Jun 2007):
"affect labeling, relative to other forms of encoding, diminished the response of the amygdala"; amigdala lebih
tenang saat memilih label emosi ("angry") dibanding label nama/gender ("Harry"). 30 peserta, fMRI, wajah emosional.
Sumber 2: Lieberman, Inagaki, Tabibnia & Crockett (2011), Emotion 11(3), 468-480 (PMC3444304):
"self-reported distress was lower during affect labeling, compared to passive watching, of negative emotional
pictures" dan "participants still predicted that affect labeling would increase distress in the future".
"""
from ke_lib import *

SLUG = "003-namai-emosi"
DATE = "2026-12-04"
CATEGORY = "Kesehatan mental sehari-hari"
BIG = None
LINES = ["Sekadar *menamai* emosi,", "kayak \"aku lagi *kesal*\",", "bikin respons *amigdala*", "di otak *lebih* *reda*"]
SOURCE = "Sumber: Lieberman dkk. (2007; 2011)"

def ART(ctx, cx, cy):
    # tokoh menenangkan diri dengan tangan di dada, balon berisi label emosi
    p = Person(SKIN[2], HAIR[3], "curly", CORAL)
    draw_person(ctx, p, cx - 150, cy + 190, 50, 1.0, "calm", arms=("chest", "down"), look=0.4)
    bubble(ctx, cx + 170, cy - 120, 380, 130, tail=(-1, 1))
    ctx.select_font_face("Poppins", 0, 1); ctx.set_font_size(44); ctx.set_source_rgba(*hexc(PLUM1))
    t = "aku lagi kesal"; e = ctx.text_extents(t)
    ctx.move_to(cx + 170 - e.x_advance / 2, cy - 105); ctx.show_text(t)
    ctx.new_path()
    breath_ring(ctx, cx + 200, cy + 110, 70, 0.6, 0.8, MINT)
    heart(ctx, cx + 200, cy + 110, 30, PINK)
    for k, (dx, dy) in enumerate(((-420, -150), (430, 40), (-330, 120))):
        star4(ctx, cx + dx, cy + dy, 20, 0.9, YELLOW, k)

CAPTION = """Lagi kesal atau cemas, tapi bingung kenapa rasanya campur aduk? 🌀

Coba kasih nama perasaannya. Dalam penelitian Lieberman dkk. (2007, Psychological Science) di UCLA, peserta yang memilih kata emosi untuk wajah-wajah emosional (misalnya "marah") menunjukkan respons amigdala, bagian otak yang terlibat dalam reaksi emosi, lebih rendah dibanding saat memilih label lain. Studi lanjutan Lieberman dkk. (2011, jurnal Emotion) juga menemukan rasa tertekan saat melihat gambar negatif jadi lebih rendah ketika orang memberi label emosinya. Uniknya, peserta tetap mengira memberi label justru bakal bikin makin tertekan!

💡 Tips: saat emosi memuncak, berhenti sebentar dan sebut perasaanmu dengan spesifik, misalnya "aku kecewa" atau "aku cemas", dalam hati, di jurnal, atau ke teman.

Emosi apa yang paling sering kamu rasakan minggu ini? Tulis di komentar 👇

🎬 Video psikologi baru setiap hari di Reels @kawan.emosi
✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #funfactpsikologi #faktapsikologi #kesehatanmental #kelolaemosi #kawanemosi #edukasi #selflove"""
