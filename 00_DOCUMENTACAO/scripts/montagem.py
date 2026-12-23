"""Ferramentas comuns das cenas v10: segmentos (imagem animada / trecho de video), dissolvencias alinhadas a fala, particulas, audio."""
import os, subprocess, importlib.util, shutil, sys
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
spec = importlib.util.spec_from_file_location("bo", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "build_ordem.py"))
bo = importlib.util.module_from_spec(spec); spec.loader.exec_module(bo)
FF = bo.FF; PART = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "_tmp15", "particulas.mp4")
P = lambda *a: os.path.join(BASE, *a)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def I(folder, take, n): return bo.images(folder, take)[n-1]
def montar(plano, out, audio=None, X=0.8, particulas=False, total=None):
    """plano = lista de (tipo, fonte, duracao[, inicio, fim, crop]); tipo 'i' imagem, 'v' video (trecho inicio-fim ajustado a duracao)."""
    tmp = out + ".tmp"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    segs = []
    for k, p in enumerate(plano):
        o = os.path.join(tmp, f"s{k:03d}.mp4"); d = p[2] + (X if k < len(plano)-1 else 0)
        if p[0] == "i": bo.segment(p[1], o, d, False, k)
        else:
            a, b = p[3], p[4]; spd = (b - a) / d
            crop = (p[5] + ",") if len(p) > 5 and p[5] else ""
            mi = ",minterpolate=fps=24:mi_mode=blend" if spd < 0.95 else ""
            run([FF,"-y","-v","error","-ss",str(a),"-t",str(b-a),"-i",p[1],"-vf",
                 f"{crop}scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setpts=PTS/{spd:.5f}{mi},fps=24,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1",
                 "-t",f"{d:.3f}","-an","-c:v","libx264","-crf","18","-preset","veryfast",o])
        segs.append((o, d))
    inp, fc, prev, off = [], [], "[0:v]", 0.0
    for o, d in segs: inp += ["-i", o]
    for k in range(1, len(segs)):
        off += plano[k-1][2]; fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[x{k}]"); prev = f"[x{k}]"
    tot = total or sum(p[2] for p in plano); n = len(segs)
    if particulas:
        inp += ["-stream_loop","-1","-i",PART]
        fc.append(f"{prev}format=gbrp[bb];[{n}:v]format=gbrp[pp];[bb][pp]blend=all_mode=screen:all_opacity=0.6:shortest=1,format=yuv420p[vf]"); prev = "[vf]"; n += 1
    maps = ["-map", prev if fc else "0:v"]
    if audio:
        inp += ["-i", audio]; maps += ["-map", f"{n}:a", "-c:a","aac","-b:a","192k"]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run([FF,"-y","-v","error",*inp, *(["-filter_complex",";".join(fc)] if fc else []), *maps, "-t",f"{tot:.3f}","-c:v","libx264","-crf","20","-preset","veryfast","-pix_fmt","yuv420p","-movflags","+faststart",out])
    shutil.rmtree(tmp, ignore_errors=True); print("OK", out, f"{tot:.1f}s", flush=True)
