"""Spanish cover for the Python book: repaint the text on assets/cover.jpg."""
import sys
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]
S = 2
img = Image.open(src).convert("RGB").resize((1000*S, 1500*S), Image.LANCZOS)
d = ImageDraw.Draw(img)
ORANGE = img.getpixel((20*S, 700*S - 600*S)); CREAM = img.getpixel((40*S, 700*S)); INK = (35, 31, 28)
ACCENT = img.getpixel((500*S, 866*S))
ADF = "/usr/share/fonts/truetype/adf/"
gill = lambda n: ImageFont.truetype(ADF + "GilliusADFNo2-Bold.otf", n*S)
mono = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", n*S)
def spaced(cx, y, text, font, fill, tr):
    ws = [d.textlength(c, font=font) for c in text]; x = cx - (sum(ws) + tr*S*(len(text)-1))/2
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + tr*S
def clear(x0, y0, x1, y1, col): d.rectangle((x0*S, y0*S, x1*S, y1*S), fill=col)
cx = 500*S
clear(55, 238, 945, 270, ORANGE); spaced(cx, 246*S, "DOMINICAN · ESCUELA DE ESTUDIOS DE LA INFORMACIÓN", mono(13), CREAM, 3)
clear(20, 552, 980, 590, CREAM); spaced(cx, 562*S, "UN CURSO DE PENSAMIENTO COMPUTACIONAL", mono(14), ACCENT, 5)
clear(20, 610, 980, 845, CREAM)
title = ["PROGRAMACIÓN", "EN PYTHON"]; size = 100
while max(d.textlength(t, font=gill(size)) + 6 for t in title) > 720*S: size -= 2
for i, t in enumerate(title):
    w = d.textlength(t, font=gill(size)); d.text((cx - w/2, (628 + (100-size)/2 + i*100)*S), t, font=gill(size), fill=INK, stroke_width=3, stroke_fill=INK)
spaced(cx, 975*S, "EDICIÓN EN ESPAÑOL", mono(15), ACCENT, 6)
clear(300, 1103, 700, 1140, ORANGE); spaced(cx, 1110*S, "OTOÑO 2026", ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 20*S), CREAM, 8)
clear(55, 1428, 945, 1458, ORANGE); spaced(cx, 1436*S, "FUNDAMENTOS  ·  ESTRUCTURAS DE DATOS  ·  SISTEMAS Y API  ·  ROBÓTICA", mono(12), CREAM, 2)
img.resize((1000, 1500), Image.LANCZOS).save(out, quality=92, progressive=True)
