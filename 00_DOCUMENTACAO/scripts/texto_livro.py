"""Escreve a frase dentro do livro aberto (camada RGBA em perspectiva sobre as duas paginas, 1920x1080)."""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
W, H = 800, 900
import os
FONTE = next(os.path.join(d, "Old London.ttf") for d in (r"C:\Windows\Fonts", os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "Windows", "Fonts")) if os.path.exists(os.path.join(d, "Old London.ttf")))
def voluta(d, cx, cy, r, sx, sy, cor, w):
    pts = []
    for k in range(120):
        u = k/119; ang = u*3.6*np.pi; rr = r*(1-0.82*u)
        pts.append((cx + sx*rr*np.cos(ang), cy + sy*rr*np.sin(ang)))
    d.line(pts, fill=cor, width=w, joint="curve")
def pagina(linhas, tam):
    im = Image.new("RGBA", (W*2, H*2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cor = (84, 52, 28, 200); tinta = (48, 24, 10, 245)
    d.rectangle((40, 40, W*2-40, H*2-40), outline=cor, width=7); d.rectangle((66, 66, W*2-66, H*2-66), outline=cor, width=3)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        x = 160 if sx > 0 else W*2-160; y = 160 if sy > 0 else H*2-160
        voluta(d, x, y, 82, sx, sy, cor, 7)
        voluta(d, x + sx*150, y - sy*40, 46, -sx, sy, cor, 5); voluta(d, x - sx*40, y + sy*150, 46, sx, -sy, cor, 5)
    for y in (230, H*2-230):
        voluta(d, W-75, y, 60, -1, 1 if y < H else -1, cor, 6); voluta(d, W+75, y, 60, 1, 1 if y < H else -1, cor, 6)
        d.polygon([(W, y-24), (W+17, y), (W, y+24), (W-17, y)], fill=cor)
    f = ImageFont.truetype(FONTE, tam); passo = int(tam*1.12); y = H - len(linhas)*passo/2
    for s in linhas:
        d.text(((W*2 - d.textlength(s, font=f))/2, y), s, font=f, fill=tinta); y += passo
    return im.resize((W, H), Image.LANCZOS)
def coef(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float))
S = [(0, 0), (W, 0), (W, H), (0, H)]
camada = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
for quad, linhas, tam in ((((508, 372), (888, 418), (996, 826), (580, 798)), ["A maior", "história de", "todos os", "tempos"], 270),
                     (((900, 418), (1268, 312), (1424, 708), (1012, 826)), ["está", "prestes a", "começar..."], 270)):
    camada.alpha_composite(pagina(linhas, tam).transform((1920, 1080), Image.PERSPECTIVE, coef(quad, S), Image.BICUBIC))
camada.save(BASE + r"\_TRABALHO\previa_livro\texto_camada.png")
fundo = Image.open(sys.argv[1]).convert("RGBA").resize((1920, 1080)); fundo.alpha_composite(camada)
fundo.convert("RGB").save(BASE + r"\_TRABALHO\previa_livro\previa_livro_com_frase.jpg", quality=92)
