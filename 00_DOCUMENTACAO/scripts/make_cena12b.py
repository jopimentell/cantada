from montagem import *
# Cena 12b: Minh'Alma Engrandece (4:12). Ciclo visual de ~90 s com os videos MARIA + imagens, repetido ate o fim da musica.
M = lambda n: P(n)
W = "crop=1208:680:0:0"
imgs = bo.images("12b_minhalma_maria", "take01")
def v(path, dur): return ("v", path, dur, 0.2, 7.9, W)
vids = [M("MARIA 01.mp4"), M("MARIA 02.mp4"), M("MARIA 03 - 0,5.mp4"), M("MARIA 04.mp4"), P("video-coral","prontos","MARIA_04-azeite_limpo.mp4")]
ciclo = []
for k, vd in enumerate(vids):
    ciclo.append(("v", vd, 11.0, 0.2, 7.9, "" if "limpo" in vd else W))
    if k < len(imgs): ciclo.append(("i", imgs[k], 8.0))
plano, soma, k = [], 0.0, 0
while soma < 252.0:
    p = ciclo[k % len(ciclo)]; plano.append(p); soma += p[2]; k += 1
montar(plano, P("04_VIDEOS_FINAIS_LOOP","12b_minhalma_maria","12b_minhalma_maria_FINAL_4m12s.mp4"), audio=P("AUDIO MinhAlma Engrandece -Especial de Natal.mp3"), X=1.0, total=252.0)
