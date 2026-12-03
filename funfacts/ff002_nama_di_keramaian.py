"""Fun fact 002 — Mendengar nama sendiri di obrolan yang sedang diabaikan (cocktail party effect).
Sumber utama: Conway, Cowan & Bunting (2001), Psychonomic Bulletin & Review 8, 331-335:
"Moray ... only 33% of subjects reported hearing their own name when it is inserted into the irrelevant message";
"Wood and Cowan (1995) replicated Moray's experiment and found 34.6%". Dicek di PDF Conway dkk. (memory.psych.missouri.edu)
dan Naveh-Benjamin dkk. (2014), JEP:LMC (PMC4227939): "About one-third of the participants reported hearing their name".
"""
from ke_lib import *

SLUG = "002-nama-di-keramaian"
DATE = "2026-12-03"
CATEGORY = "Fakta/efek psikologi unik"
BIG = "33%"
BIG_SUB = "di eksperimen klasik, cuma sekitar"
LINES = ["yang *sadar* *namanya* *disebut*", "di obrolan lain saat lagi", "fokus dengerin *orang* *lain*"]
SOURCE = "Sumber: Moray (1959); Wood & Cowan (1995)"

def ART(ctx, cx, cy):
    # tokoh fokus mendengarkan teman, di belakang ada obrolan lain yang menyebut namanya
    draw_bust(ctx, Person(SKIN[2], HAIR[0], "short", SKY), cx - 260, cy + 200, 62, 1.0, "neutral", look=0.5)
    draw_bust(ctx, Person(SKIN[1], HAIR[2], "long", PEACH), cx - 20, cy + 200, 60, 1.0, "happy", look=-0.5, talk=0.6)
    rounded_rect(ctx, cx + 150, cy - 170, 270, 110, 40); ctx.set_source_rgba(*hexc(WHITE)); ctx.fill()
    ctx.select_font_face("Poppins", 0, 1); ctx.set_font_size(46); ctx.set_source_rgba(*hexc(PLUM1))
    ctx.move_to(cx + 185, cy - 98); ctx.show_text("...Dimas?")
    draw_bust(ctx, Person(SKIN[0], HAIR[1], "hijab", MINT, hijab=LILAC), cx + 300, cy + 200, 52, 1.0, "happy", look=-0.3, talk=0.6)
    for k, (dx, dy) in enumerate(((-420, -150), (90, -180), (440, -10))):
        star4(ctx, cx + dx, cy + dy, 20, 0.9, YELLOW, k)

CAPTION = """Pernah lagi asyik ngobrol di tempat ramai, terus tiba-tiba "nangkep" namamu disebut orang lain? 👂

Ini disebut cocktail party effect. Tapi ternyata nggak semua orang mengalaminya! Dalam eksperimen klasik Moray (1959), peserta diminta fokus mendengarkan satu pesan di satu telinga dan mengabaikan pesan di telinga lain. Saat nama mereka diselipkan ke pesan yang diabaikan, hanya sekitar 33% yang sadar. Wood & Cowan (1995) mengulang eksperimennya dan hasilnya mirip, 34,6%.

💡 Tips: kalau ingin menarik perhatian teman yang sedang sibuk atau fokus, panggil namanya dulu dengan jelas, lalu tunggu dia menoleh sebelum mulai bicara.

Kamu termasuk yang gampang "nangkep" namamu disebut, atau nggak? Tulis di komentar 👇

🎬 Video psikologi baru setiap hari di Reels @kawan.emosi
✨ FOLLOW @kawan.emosi biar makin kenal diri sendiri setiap hari!

#psikologi #funfactpsikologi #faktapsikologi #cocktailpartyeffect #fokus #kawanemosi #edukasi #faktaunik"""
