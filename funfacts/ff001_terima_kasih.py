"""Fun fact 001 — Kita meremehkan dampak ucapan terima kasih.
Sumber: Kumar & Epley (2018), "Undervaluing Gratitude: Expressers Misunderstand the Consequences of Showing
Appreciation", Psychological Science 29(9). Dicek di: UChicago News (5 Sep 2018) dan APS Observer (13 Jul 2018):
penulis surat terima kasih meremehkan seberapa terkejut & senang penerimanya, dan melebih-lebihkan rasa canggungnya.
"""
from ke_lib import *

SLUG = "001-terima-kasih"
DATE = "2026-12-02"
CATEGORY = "Sosialisasi & percaya diri"
BIG = None
LINES = ["Orang yang kamu kirimi", "*ucapan* *terima* *kasih*", "ternyata *lebih* *senang*", "dari yang kamu *kira!*"]
SOURCE = "Sumber: Kumar & Epley (2018), Psychological Science"

def ART(ctx, cx, cy):
    # amplop surat terbuka dengan hati, penerima tersenyum
    ex, ey, w, h = cx - 170, cy + 10, 340, 230
    rounded_rect(ctx, ex - w / 2, ey - h / 2, w, h, 24); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.move_to(ex - w / 2, ey - h / 2 + 10); ctx.line_to(ex, ey + 20); ctx.line_to(ex + w / 2, ey - h / 2 + 10)
    ctx.set_source_rgba(*hexc(LILAC)); ctx.set_line_width(12); ctx.set_line_join(1); ctx.stroke()
    heart(ctx, ex, ey + 40, 46, CORAL)
    for k, (dx, dy) in enumerate(((-210, -150), (190, -170), (230, 60))):
        star4(ctx, ex + dx, ey + dy, 24, 0.95, YELLOW, k)
    draw_bust(ctx, Person(SKIN[1], HAIR[1], "hijab", MINT, hijab=PEACH), cx + 230, cy + 200, 64, 1.0, "love", look=-0.4)
    heart(ctx, cx + 380, cy - 140, 26, PINK); heart(ctx, cx + 90, cy - 170, 20, PINK)

CAPTION = """Pernah ragu bilang "makasih ya" karena takut canggung? 💌

Penelitian Kumar & Epley (2018, jurnal Psychological Science) meminta orang menulis surat ucapan terima kasih untuk seseorang yang berarti buat mereka. Hasilnya, penulis surat meremehkan seberapa senang dan terkejut penerimanya, dan terlalu khawatir penerimanya bakal merasa canggung. Padahal penerima senang karena kehangatan pesannya, bukan karena kata-katanya harus sempurna.

💡 Tips: kirim pesan singkat hari ini ke satu orang yang pernah membantumu. Sebut apa yang dia lakukan dan artinya buat kamu.

Siapa orang yang paling pengin kamu bilangin "makasih"? Tulis di komentar 👇

🎬 Video psikologi baru setiap hari di Reels @kawan.emosi
✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #funfactpsikologi #faktapsikologi #terimakasih #gratitude #kawanemosi #edukasi #selflove"""
