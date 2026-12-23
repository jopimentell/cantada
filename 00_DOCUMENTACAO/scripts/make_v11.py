from montagem import *
import numpy as np, glob
def antigos(folder, keep=""):
    d = P("04_VIDEOS_FINAIS_LOOP", folder); a = os.path.join(d, "_antigos"); os.makedirs(a, exist_ok=True)
    for f in glob.glob(os.path.join(d, "*.mp4")):
        if not keep or keep not in f: shutil.move(f, os.path.join(a, os.path.basename(f)))
# ---- 00b: estrelas em movimento, ciclo perfeito de 30 s
W, H, FPS, T = 1920, 1080, 24, 30
os.makedirs(P("04_VIDEOS_FINAIS_LOOP","00b_estrelas"), exist_ok=True)
out = P("04_VIDEOS_FINAIS_LOOP","00b_estrelas","00b_estrelas_FINAL_LOOP_30s.mp4")
rng = np.random.default_rng(7); N = 1400
x0, y0 = rng.uniform(0, W, N), rng.uniform(0, H, N)
camada = rng.choice([0, 1, 2], N, p=[.65, .27, .08]); voltas = np.array([0, 0, 0])
dx = np.array([W/4, W/2, W])[camada] ; dx = np.where(camada == 0, W/8, dx)   # deslocamento por ciclo (divide W => fecha o loop)
dx = np.array([W/8, W/4, W/2])[camada]
tam = np.array([1, 2, 3])[camada]; brilho = rng.uniform(70, 255, N); fase = rng.uniform(0, 6.283, N); freq = rng.integers(3, 14, N)
# para fechar exatamente: cada camada anda uma largura inteira de um padrao repetido
for c, rep in ((0, 8), (1, 4), (2, 2)):
    idx = np.where(camada == c)[0]; base = len(idx)//rep
    for r in range(rep):
        sel = idx[r*base:(r+1)*base]; x0[sel] = x0[idx[:base]] + r*W/rep; y0[sel] = y0[idx[:base]]; brilho[sel] = brilho[idx[:base]]; fase[sel] = fase[idx[:base]]; freq[sel] = freq[idx[:base]]
    brilho[idx[rep*base:]] = 0
bg = np.zeros((H, W, 3), np.float32); bg[...] = (3, 5, 14)
pr = subprocess.Popen([FF,"-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
for f in range(T*FPS):
    u = f/(T*FPS); img = bg.copy()
    x = ((x0 + dx*u) % W).astype(int); y = y0.astype(int)
    b = brilho*(0.75 + 0.25*np.sin(6.283*freq*u + fase))
    for ox, oy, w, s in ((0,0,1.0,1),(1,0,.8,2),(0,1,.8,2),(1,1,.6,2),(-1,0,.35,3),(0,-1,.35,3),(2,0,.3,3)):
        m = tam >= s; xx = (x[m]+ox) % W; yy = np.clip(y[m]+oy, 0, H-1)
        np.maximum.at(img, (yy, xx), (b[m]*w)[:, None]*np.array([0.92, 0.95, 1.0]))
    pr.stdin.write(img.clip(0,255).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait(); print("OK", out)
# ---- 01: abertura no tempo do audio de teste (38,5 s) + 20 s de folga
ab = lambda n: I("01_abertura_resumo", "take01", n); lv = lambda n: I("02_livro_abrindo","take01",n)
cortes = [0, 1.8, 4.7, 8.1, 10.4, 13.1, 17.25, 22.0, 26.4, 28.7, 31.6, 35.0, 38.5]
imgs   = [ab(2), lv(3), ab(3), ab(3), ab(4), ab(4), ab(5), ab(6), ab(8), ab(7), ab(7), ab(8)]
plano = [("i", im, cortes[i+1]-cortes[i]) for i, im in enumerate(imgs)] + [("i", ab(2), 10.0), ("i", lv(2), 10.0)]
antigos("01_abertura_resumo")
montar(plano, P("04_VIDEOS_FINAIS_LOOP","01_abertura_resumo","01_abertura_resumo_FINAL_no_tempo_da_fala.mp4"), X=0.4, particulas=True)
# ---- 03b: criacao (comeca no escuro, explosao completa, termina parada no coracao)
V = P("001 DESDE O PRINCIPIO.mp4")
antigos("03b_criacao")
montar([("v",V,6.0,36.2,42.6),("v",V,3.0,43.0,46.2),("v",V,4.0,57.0,61.2),("v",V,3.0,96.0,99.2),("v",V,8.0,138.6,145.7),("v",V,8.0,71.6,79.4)],
       P("04_VIDEOS_FINAIS_LOOP","03b_criacao","03b_criacao_FINAL_sem_loop.mp4"), X=0.5)
# ---- 10: Egito com movimento lento tipo drone (periodico: ultimo quadro = primeiro)
src = glob.glob(P("04_VIDEOS_FINAIS_LOOP","10_moises_egito","*.mp4")); src = [s for s in src if "drone" not in s][0]
n = int(subprocess.run([bo.FP,"-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",src],capture_output=True,text=True).stdout.strip().strip(","))
w = f"2*PI*on/{n}"
vf = (f"scale=3840:2160:flags=lanczos,zoompan=z='1.17-0.11*cos(2*{w})':x='(iw-iw/zoom)*(0.5+0.42*sin({w}))':y='(ih-ih/zoom)*(0.5-0.34*cos({w}))'"
      f":d=1:s=1920x1080:fps=24,format=yuv420p")
tmp = P("_TRABALHO","egito_drone.mp4")
run([FF,"-y","-v","error","-i",src,"-vf",vf,"-an","-c:v","libx264","-crf","20","-preset","veryfast",tmp])
antigos("10_moises_egito")
shutil.move(tmp, P("04_VIDEOS_FINAIS_LOOP","10_moises_egito","10_moises_egito_take01_visao_aerea_FINAL_LOOP_drone.mp4")); print("OK egito", n)
