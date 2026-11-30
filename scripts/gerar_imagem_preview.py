"""Gera a imagem de prévia (Open Graph) 1200x630 do portfólio de projetos.

Uso:  py scripts\\gerar_imagem_preview.py og-cover.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "og-cover.png"
S = 2  # supersampling para bordas suaves
W, H = 1200 * S, 630 * S
INK, NAVY, PAPER, AMBER, CORAL = "#17243a", "#18375b", "#f4f6f9", "#ffbf5b", "#e87552"
F = "C:/Windows/Fonts/"


def font(name, size):
    return ImageFont.truetype(F + name, size * S)


img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img, "RGBA")

# Grade de fundo
for x in range(0, W, 35 * S):
    d.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=S)
for y in range(0, H, 35 * S):
    d.line([(0, y), (W, y)], fill=(255, 255, 255, 10), width=S)

# Cartão do projeto em destaque (eco do topo do site)
x1, y1, x2, y2 = 760 * S, 96 * S, 1128 * S, 534 * S
d.rectangle([x1 + 14 * S, y1 + 14 * S, x2 + 14 * S, y2 + 14 * S], fill=AMBER)
d.rectangle([x1, y1, x2, y2], fill=NAVY)
mono = font("consola.ttf", 13)
d.text((x1 + 28 * S, y1 + 26 * S), "PROJETO EM DESTAQUE", font=mono, fill="#b9c6dc")
big = font("segoeuib.ttf", 46)
d.text((x1 + 26 * S, y1 + 62 * S), "CRT_Assist", font=big, fill="white")
w = d.textlength("CRT_Assist", font=big)
d.text((x1 + 26 * S + w, y1 + 62 * S), "_", font=big, fill=AMBER)
steps = ["Identifica a estação", "Diagnostica e repara", "Registra cada ação", "Emite relatório PDF"]
yy = y1 + 150 * S
for i, s in enumerate(steps, 1):
    d.line([(x1 + 28 * S, yy), (x2 - 28 * S, yy)], fill=(255, 255, 255, 45), width=S)
    d.text((x1 + 28 * S, yy + 15 * S), f"0{i}", font=font("consola.ttf", 15), fill=AMBER)
    d.text((x1 + 66 * S, yy + 11 * S), s, font=font("seguisb.ttf", 19), fill="white")
    yy += 52 * S
d.line([(x1 + 28 * S, yy), (x2 - 28 * S, yy)], fill=(255, 255, 255, 45), width=S)

# Coluna de texto
x0 = 72 * S
brand = font("segoeuib.ttf", 40)
d.text((x0, 58 * S), "LC", font=brand, fill=PAPER)
d.text((x0 + d.textlength("LC", font=brand) + 2 * S, 58 * S), ".", font=brand, fill=CORAL)

d.ellipse([x0, 186 * S, x0 + 10 * S, 196 * S], fill="#4f9a6a")
d.text((x0 + 22 * S, 191 * S), "ANALISTA DE TI  ·  RIO DE JANEIRO",
       font=font("consola.ttf", 17), fill="#c7d4e9", anchor="lm")

name_font = font("segoeuib.ttf", 56)
d.text((x0 - 3 * S, 218 * S), "Luiz Claudio", font=name_font, fill=PAPER)
d.text((x0 - 3 * S, 284 * S), "Oliveira da Silva", font=name_font, fill=PAPER)

sub = font("seguisb.ttf", 28)
d.text((x0, 392 * S), "Automação que deixa o suporte", font=sub, fill=AMBER)
d.text((x0, 430 * S), "de TI mais rápido e auditável.", font=sub, fill=AMBER)

d.line([(x0, 520 * S), (680 * S, 520 * S)], fill=(199, 212, 233, 70), width=S)
d.text((x0, 538 * S), "Estudos de caso  ·  Python  ·  PySide6  ·  Windows",
       font=font("consola.ttf", 16), fill="#c7d4e9")

img = img.resize((1200, 630), Image.LANCZOS)
img.save(OUT, optimize=True)
print("ok", OUT)
