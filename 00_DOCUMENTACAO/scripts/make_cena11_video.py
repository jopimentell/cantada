"""Cena 11 (Mar Vermelho, 5:01) SOMENTE com clipes Veo/Omni (sem imagem estatica nem zoom). Dissolvencias de 1 s; audio do mp3.
Cada clipe em camera lenta uniforme; alguns repetidos numa segunda passada para cobrir 301 s."""
import os, sys, subprocess, importlib.util, glob, shutil
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
spec = importlib.util.spec_from_file_location("bo", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "build_ordem.py"))
bo = importlib.util.module_from_spec(spec); spec.loader.exec_module(bo)
FF = bo.FF; X = 1.0; TOTAL = 301.0
TMP = os.path.join(BASE, "_TRABALHO", "tmp11v"); shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
def V(t, n): return glob.glob(os.path.join(BASE, "03_VIDEOS_BRUTOS", "11_mar_vermelho", t + "*", f"*clip{n:02d}.mp4"))[0]
P1 = [("take01",1),("take02",1),("take02",2),("take03",2),("take03",1),("take03",3),("take04",1),("take04",2),("take05",1),("take05",2),("take06",1),("take06",2)]
P2 = [("take01",1),("take02",2),("take03",3),("take04",2),("take05",2),("take06",1),("take06",2)]
PLAN = P1 + P2
n = len(PLAN); d = (TOTAL + 3.3 + (n - 1) * X) / n; speed = 8.0 / d
print("clipes", n, "dur cada", round(d, 2), "velocidade", round(speed, 3), flush=True)
segs = []
for i, (t, k) in enumerate(PLAN):
    o = os.path.join(TMP, f"s{i}.mp4")
    vf = f"scale=1920:1080:flags=lanczos,setpts=PTS/{speed:.5f},minterpolate=fps=24:mi_mode=blend,setsar=1,format=yuv420p"
    r = subprocess.run([FF,"-y","-v","error","-i",V(t,k),"-vf",vf,"-an","-c:v","libx264","-crf","18","-preset","veryfast",o],capture_output=True,text=True)
    if r.returncode: print(r.stderr[-800:]); sys.exit(1)
    segs.append((o, bo.dur(o))); print(i, t, k, round(segs[-1][1],1), flush=True)
inp=[]; fc=[]; off=0.0; prev="[0:v]"
for o,_ in segs: inp += ["-i", o]
for k in range(1, len(segs)):
    off += segs[k-1][1] - X; out = f"[x{k}]"
    fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={off:.3f}{out}"); prev = out
print("total video", round(off + segs[-1][1], 1))
inp += ["-i", os.path.join(BASE, "00_AUDIOS", "11_cantarei_ao_senhor_5m01s.mp3")]
outd = os.path.join(BASE, "04_VIDEOS_FINAIS_LOOP", "11_mar_vermelho"); os.makedirs(outd, exist_ok=True)
out = os.path.join(outd, "11_mar_vermelho_FINAL_veo_cantarei_ao_senhor_5m01s.mp4")
r = subprocess.run([FF,"-y","-v","error",*inp,"-filter_complex",";".join(fc),"-map",prev,"-map",f"{len(segs)}:a","-t",f"{TOTAL}","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],capture_output=True,text=True)
print(r.stderr[-1000:] or "OK", out)
shutil.rmtree(TMP, ignore_errors=True)
