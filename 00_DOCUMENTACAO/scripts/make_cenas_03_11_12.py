from montagem import *
import glob, subprocess
# ---- Cena 03: danca (audio novo 2:33, instrumental). Cortes nas mudancas da musica (24, 33, 48, 72, 104, 129 s): escuro -> cor -> gloria
d = lambda t, n: I("03_clipe_danca", t, n)
plano = [("i",d("take01",1),12),("i",d("take06",1),12),("i",d("take02",1),9),("i",d("take03",1),8),("i",d("take03",2),7),
         ("i",d("take02",1),8),("i",d("take04",1),8),("i",d("take03",1),8),("i",d("take05",1),8),("i",d("take04",2),8),("i",d("take05",2),8),("i",d("take04",1),8),
         ("i",d("take07",1),9),("i",d("take07",2),8),("i",d("take07",3),8),("i",d("take06",1),8),("i",d("take07",3),8),("i",d("take06",1),8),("i",d("take07",2),8)]
AUD = P("AUDIO DANÇA.mp4")
montar(plano, P("04_VIDEOS_FINAIS_LOOP","03_clipe_danca","03_clipe_danca_FINAL_audio_novo_2m33s.mp4"), audio=AUD, particulas=True, total=153.0)
# ---- Cena 11: trecho pedido = refrao 2x (62.8-100.6 do audio) + estrofe "Por que clamas" (23.3-62.8)
tmp = P("_TRABALHO","audio_transc","trecho_mar.m4a")
run([FF,"-y","-v","error","-i",P("AUDIO CLIP CANTAREI AO SENHOR.mp3"),"-filter_complex",
     "[0:a]asplit[x][y];[x]atrim=62.8:100.6,asetpts=PTS-STARTPTS[r];[y]atrim=23.3:62.9,asetpts=PTS-STARTPTS[v];[r][v]acrossfade=d=0.4,afade=t=out:st=75.6:d=1.3[a]",
     "-map","[a]","-c:a","aac","-b:a","192k",tmp])
clips = sorted(glob.glob(P("03_VIDEOS_BRUTOS","11_mar_vermelho","*","*.mp4")))
def c(n, dur, ini=0.3):
    fim = min(8.0, ini + max(dur, 4.0))          # nunca acelera; no maximo camera lenta leve
    return ("v", clips[n-1], dur, ini, fim, "crop=1208:680:0:0")
cortes = [0,3.6,9.3,12.8,18.4,22.0,27.7,31.2,37.4]
plano = [c(n, cortes[i+1]-cortes[i], ini) for i,(n,ini) in enumerate([(11,.3),(9,.3),(12,.3),(10,.3),(11,3.5),(9,2.0),(10,2.0),(12,3.0)])]
v = [0,5.1,10.2,14.6,19.7,22.0,24.8,29.2,33.6,39.6]
plano += [c(n, v[i+1]-v[i]) for i,n in enumerate([3,1,5,4,7,8,9,2,12])]
montar(plano, P("04_VIDEOS_FINAIS_LOOP","11_mar_vermelho","11_mar_vermelho_FINAL_refrao2x_e_estrofe.mp4"), audio=tmp, X=0.4, total=76.9)
# ---- Cena 12: volta a janela fixa (loop original)
pasta = P("04_VIDEOS_FINAIS_LOOP","12_casa_maria"); ant = os.path.join(pasta,"_antigos")
for f in glob.glob(os.path.join(pasta,"*mix_azeite*.mp4")): shutil.move(f, os.path.join(ant, os.path.basename(f)))
for f in glob.glob(os.path.join(ant,"*FINAL_LOOP_curto.mp4")): shutil.copy2(f, pasta)
print(os.listdir(pasta))
