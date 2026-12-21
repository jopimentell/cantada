"""Cena 11 (Mar Vermelho, 5:01) = clipes Veo em camera lenta 0.55x + imagens animadas, dissolvencias de 1 s, audio do mp3."""
import os, sys, subprocess, importlib.util, glob, shutil
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
spec = importlib.util.spec_from_file_location("bo", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "build_ordem.py"))
bo = importlib.util.module_from_spec(spec); spec.loader.exec_module(bo)
FF = bo.FF; X = 1.0; TOTAL = 301.0
TMP = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "_tmp11"); shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
V = lambda t: glob.glob(os.path.join(BASE, "03_VIDEOS_BRUTOS", "11_mar_vermelho", t + "*", "*clip01.mp4"))[0]
def img(t, n): return bo.images("11_mar_vermelho", t)[n - 1]
CROPS = {0: "crop=1208:680:0:0", 1: "crop=940:529:0:0", 2: "crop=940:529:268:151"}   # 0 = inteiro (sem marca Veo), 1/2 = zoom em cantos diferentes
def veo(t, crop, i):
    o = os.path.join(TMP, f"s{i}.mp4")
    vf = f"{CROPS[crop]},scale=1920:1080:flags=lanczos,setpts=PTS/0.55,minterpolate=fps=24:mi_mode=blend,setsar=1,format=yuv420p"
    r = subprocess.run([FF,"-y","-v","error","-i",V(t),"-vf",vf,"-an","-c:v","libx264","-crf","18","-preset","veryfast",o],capture_output=True,text=True)
    if r.returncode: print(r.stderr[-800:]); sys.exit(1)
    return o, bo.dur(o)
def anim(path, d, i):
    o = os.path.join(TMP, f"s{i}.mp4"); bo.segment(path, o, d, False, i); return o, d
PLAN = [("v","take01",0),("v","take02",0),("a","take03",1,20),("v","take03",0),("a","take03",3,15),("v","take04",0),("a","take04",2,15),
        ("a","take05",1,20),("v","take05",0),("a","take06",1,15),("a","take05",2,15),("v","take03",1),("v","take04",1),("a","take02",2,20),
        ("v","take01",2),("v","take02",1),("a","take06",2,0)]   # ultimo anim preenche o restante
segs = []; used = 0.0
for i, p in enumerate(PLAN):
    if p[0] == "v": o, d = veo(p[1], p[2], i)
    else:
        d = p[3] if p[3] else None
        if d is None:
            d = TOTAL - (used - X * (len(segs)))   # restante (+ sobreposicoes)
            d = max(d, 10)
        o, d = anim(img(p[1], p[2]), d, i)
    segs.append((o, d)); used += d
    print(i, p, round(d,1), flush=True)
# cadeia xfade
inp = []; fc = []; off = 0.0; prev = "[0:v]"
for o, d in segs: inp += ["-i", o]
for k in range(1, len(segs)):
    off += segs[k-1][1] - X
    out = f"[x{k}]"; fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={off:.3f}{out}"); prev = out
tot = off + segs[-1][1]; print("total video", round(tot,1))
mp3 = os.path.join(BASE, "00_AUDIOS", "11_cantarei_ao_senhor_5m01s.mp3")
inp += ["-i", mp3]
outd = os.path.join(BASE, "04_VIDEOS_FINAIS_LOOP", "11_mar_vermelho"); os.makedirs(outd, exist_ok=True)
out = os.path.join(outd, "11_mar_vermelho_FINAL_veo_cantarei_ao_senhor_5m01s.mp4")
r = subprocess.run([FF,"-y","-v","error",*inp,"-filter_complex",";".join(fc),"-map",prev,"-map",f"{len(segs)}:a","-t",f"{TOTAL}","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out],capture_output=True,text=True)
print(r.stderr[-1000:] or "OK", out)
shutil.rmtree(TMP, ignore_errors=True)
