"""Gera a imagem de prévia (Open Graph) 1200x630 do portfólio.

Uso:  py scripts\\gerar_imagem_preview.py og-cover.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "og-cover.png"
S = 2  # supersampling para bordas suaves
W, H = 1200 * S, 630 * S
PAPER, INK, LIME, ORANGE, OLIVE = "#f6f5f0", "#20231f", "#d6f36a", "#ff8059", "#829741"
F = "C:/Windows/Fonts/"


def font(name, size):
    return ImageFont.truetype(F + name, size * S)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

# Arte à direita (eco do hero do site): órbitas, cartão lima girado e faíscas
cx, cy = 905 * S, 315 * S
d.ellipse([cx - 255 * S, cy - 255 * S, cx + 255 * S, cy + 255 * S], outline="#d8d9ce", width=2 * S)
for i in range(0, 360, 6):  # órbita tracejada
    d.arc([cx - 198 * S, cy - 198 * S, cx + 198 * S, cy + 198 * S], i, i + 3, fill="#cfd0c4", width=2 * S)

cw, ch = 300 * S, 350 * S
card = Image.new("RGBA", (cw + 40 * S, ch + 40 * S), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rectangle([36 * S, 40 * S, cw + 36 * S, ch + 38 * S], fill="#e7e6dc")  # sombra deslocada
cd.rectangle([0, 0, cw, ch], fill=LIME)
cd.text((24 * S, 24 * S), "PESSOAS · IDEIAS · PROJETOS", font=font("consolab.ttf", 13), fill=INK)
mono = font("segoeuib.ttf", 128)
lc_w = cd.textlength("LC", font=mono)
dot_w = cd.textlength(".", font=mono)
mx = (cw - lc_w - dot_w) / 2
cd.text((mx, ch / 2), "LC", font=mono, fill=INK, anchor="lm")
cd.text((mx + lc_w, ch / 2), ".", font=mono, fill=ORANGE, anchor="lm")
cd.text((24 * S, ch - 28 * S), "Construindo o próximo capítulo.", font=font("seguisb.ttf", 16), fill=INK, anchor="lm")
card = card.rotate(-4, resample=Image.BICUBIC, expand=True)
img.paste(card, (int(cx - card.width / 2 + 10 * S), int(cy - card.height / 2 + 10 * S)), card)

d = ImageDraw.Draw(img, "RGBA")
d.text((1088 * S, 110 * S), "✳", font=font("seguisym.ttf", 52), fill=ORANGE, anchor="mm")
d.text((700 * S, 520 * S), "✳", font=font("seguisym.ttf", 34), fill=OLIVE, anchor="mm")

# Coluna de texto
x0 = 72 * S
brand = font("segoeuib.ttf", 40)
d.text((x0, 58 * S), "LC", font=brand, fill=INK)
d.text((x0 + d.textlength("LC", font=brand) + 2 * S, 58 * S), ".", font=brand, fill=ORANGE)

d.ellipse([x0 - 4 * S, 192 * S, x0 + 14 * S, 210 * S], fill="#e6edce")
d.ellipse([x0, 196 * S, x0 + 10 * S, 206 * S], fill="#91ac3d")
d.text((x0 + 26 * S, 201 * S), "PORTFÓLIO PROFISSIONAL", font=font("consolab.ttf", 18), fill="#4f5249", anchor="lm")

name_font = font("segoeuib.ttf", 64)
d.text((x0 - 3 * S, 232 * S), "Luiz Claudio", font=name_font, fill=INK)
d.text((x0 - 3 * S, 308 * S), "Oliveira da Silva", font=name_font, fill="#5d6057")

d.text((x0, 412 * S), "Projetos, trajetória e as ideias", font=font("seguisb.ttf", 28), fill=INK)
d.text((x0, 450 * S), "que me movem profissionalmente.", font=font("seguisb.ttf", 28), fill=INK)

d.line([(x0, 535 * S), (600 * S, 535 * S)], fill="#cfd0c4", width=S)
d.text((x0, 552 * S), "Destaque: CRT_Assist  ·  Python  ·  PySide6",
       font=font("consola.ttf", 17), fill="#4f5249")

img = img.resize((1200, 630), Image.LANCZOS)
img.save(OUT, optimize=True)
print("ok", OUT)
