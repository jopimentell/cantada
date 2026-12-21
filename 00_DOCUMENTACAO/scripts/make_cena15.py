"""Cena 15 (Jesus nasceu, 4:00, SEM audio) refeita com os videos Veo da pasta video-coral + imagens animadas (ffmpeg) + particulas douradas.
Uso: python -I make_cena15.py"""
import os, sys, subprocess, shutil, glob, importlib.util
import numpy as np
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
FD = r"C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF = os.path.join(FD, "ffmpeg.exe")
CORAL = os.path.join(BASE, "video-coral"); PRON = os.path.join(CORAL, "prontos")
TMP = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "_tmp15"); os.makedirs(PRON, exist_ok=True); os.makedirs(TMP, exist_ok=True)
spec = importlib.util.spec_from_file_location("bo", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "build_ordem.py"))
bo = importlib.util.module_from_spec(spec); spec.loader.exec_module(bo)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)

# 1) limpar os videos do coral (sem marca d'agua / tarjas), 1920x1080, 24 fps, com audio ambiente
CROP = {"NATAL 02 ceu noite": "crop=1003:564:138:78", }
for f in sorted(glob.glob(os.path.join(CORAL, "*.mp4"))):
    n = os.path.splitext(os.path.basename(f))[0]
    out = os.path.join(PRON, n.replace(" ", "_") + "_limpo.mp4")
    if os.path.exists(out): continue
    c = CROP.get(n, "crop=1208:680:0:0")
    run([FF, "-y", "-v", "error", "-i", f, "-vf", f"{c},scale=1920:1080:flags=lanczos,fps=24", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", out])
    print("limpo:", out)

# 2) camada de particulas douradas (loop perfeito de 24 s)
PART = os.path.join(TMP, "particulas.mp4")
if not os.path.exists(PART):
    W, H, FPS, T = 960, 540, 24, 24
    rng = np.random.default_rng(15)
    N = 160
    x0 = rng.uniform(0, W, N); y0 = rng.uniform(0, H, N)
    m = rng.integers(1, 4, N); sway = rng.uniform(8, 40, N); nph = rng.integers(1, 4, N); ph = rng.uniform(0, 6.28, N)
    tw = rng.integers(2, 7, N); ph2 = rng.uniform(0, 6.28, N); rad = rng.choice([1.2, 1.8, 2.6, 3.6], N, p=[.45, .3, .18, .07])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=1920:1080:flags=bicubic", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", PART], stdin=subprocess.PIPE)
    for fr in range(FPS * T):
        t = fr / (FPS * T)
        img = np.zeros((H, W), np.float32)
        for i in range(N):
            y = (y0[i] - m[i] * H * t) % H
            x = (x0[i] + sway[i] * np.sin(2 * np.pi * nph[i] * t + ph[i])) % W
            b = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * tw[i] * t + ph2[i]))
            r = rad[i]; k = int(r * 4) + 2
            xi, yi = int(x), int(y)
            x1, x2, y1, y2 = max(0, xi - k), min(W, xi + k + 1), max(0, yi - k), min(H, yi + k + 1)
            if x1 >= x2 or y1 >= y2: continue
            d2 = (xx[y1:y2, x1:x2] - x) ** 2 + (yy[y1:y2, x1:x2] - y) ** 2
            img[y1:y2, x1:x2] += b * np.exp(-d2 / (2 * (r * 0.8) ** 2))
        img = np.clip(img, 0, 1)
        rgb = np.stack([img * 255, img * 205, img * 110], -1).astype(np.uint8)
        p.stdin.write(rgb.tobytes())
    p.stdin.close(); p.wait()
    print("particulas ok")

# 3) linha do tempo (240 s) -- Veo = video-coral limpo (ritmo lento 0.55x); anim = imagem com zoom/pan
I = lambda t, n: glob.glob(os.path.join(bo.IMG, "15_jesus_nasceu", t + "*", f"*img0{n}.*"))[0]
V = lambda n: glob.glob(os.path.join(PRON, n + "*_limpo.mp4"))[0]
TL = [("a", I("take02", 1), 30), ("a", I("take02", 2), 15), ("v", V("NATAL_02"), 15), ("a", I("take03", 1), 15), ("a", I("take03", 2), 15),
      ("v", V("NATAL_03"), 15), ("v", V("NATAL_01"), 15), ("a", I("take01", 1), 15), ("a", I("take01", 2), 15), ("v", V("NATAL_03"), 15),
      ("a", I("take04", 1), 25), ("v", V("NATAL_02"), 15), ("v", V("NATAL_01"), 15), ("a", I("take01", 2), 20)]
assert sum(x[2] for x in TL) == 240, sum(x[2] for x in TL)
F = 2.0
parts = []
for i, (k, src, sec) in enumerate(TL):
    out = os.path.join(TMP, f"s{i:02d}.mp4"); parts.append(out)
    L = sec + (F if i < len(TL) - 1 else 0)
    if k == "a":
        bo.segment(src, out, L, False, i)
    else:
        stretch = L / 8.0
        run([FF, "-y", "-v", "error", "-i", src, "-vf", f"setpts={stretch:.4f}*PTS,minterpolate=fps=24:mi_mode=blend,fps=24,trim=duration={L}", "-an",
             "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out])
    print("seg", i, k, sec, flush=True)
args = [FF, "-y", "-v", "error"]
for p_ in parts: args += ["-i", p_]
args += ["-stream_loop", "-1", "-i", PART]
n = len(parts); fc = []; last = "0:v"; acc = 0
for i in range(1, n):
    acc += TL[i - 1][2]
    fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={F}:offset={acc:.3f}[v{i}]"); last = f"v{i}"
fc.append(f"[{last}]format=gbrp[bb];[{n}:v]format=gbrp[pp];[bb][pp]blend=all_mode=screen:all_opacity=0.75:shortest=1,format=yuv420p[vout]")
out = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "Cena_15_Jesus_nasceu.mp4")
args += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-t", "240", "-an", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
run(args)
for p_ in parts: os.remove(p_)
print("OK", out)
