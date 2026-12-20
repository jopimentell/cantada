"""Cena do trovão: tela preta + relâmpagos sincronizados com os estrondos do áudio.
Uso: python -I make_trovao.py <audio.aac> <saida.mp4> <ffmpeg_bin_dir> <tmp_dir>
"""
import sys, os, math, random, subprocess, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.signal import find_peaks

audio, out, ffdir, tmp = sys.argv[1:5]
FF = os.path.join(ffdir, "ffmpeg.exe")
W, H, FPS = 1920, 1080, 24
os.makedirs(tmp, exist_ok=True)

# 1) áudio -> envelope
raw = subprocess.run([FF, "-v", "error", "-i", audio, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32)
dur = len(x) / 8000.0
win = 400  # 50 ms
env = np.sqrt(np.convolve(x * x, np.ones(win) / win, mode="same"))
env_db = 20 * np.log10(env + 1e-6)
step = 8000 // FPS
e = env_db[::step]
# estrondos = picos fortes e separados
thr = np.percentile(e, 80)
peaks, _ = find_peaks(e, height=thr, prominence=6, distance=int(5 * FPS))
# onset do pico: sobe até o início da subida forte
events = []
for p in peaks:
    i = p
    while i > 0 and e[i - 1] < e[i] - 0.3 and p - i < int(1.5 * FPS):
        i -= 1
    events.append(max(0, i - 1) / FPS)  # relâmpago um pouco antes do estrondo
print(f"duração {dur:.2f}s, {len(events)} relâmpagos em:", [round(t, 1) for t in events])

# 2) gerador de relâmpago
rng = random.Random(7)

def bolt(x0, y0, x1, y1, disp, depth, segs, w=5, branch_ok=True):
    if depth == 0:
        segs.append(((x0, y0), (x1, y1), w))
        return
    mx, my = (x0 + x1) / 2 + rng.uniform(-disp, disp), (y0 + y1) / 2 + rng.uniform(-disp * 0.3, disp * 0.3)
    bolt(x0, y0, mx, my, disp / 2, depth - 1, segs, w, branch_ok)
    bolt(mx, my, x1, y1, disp / 2, depth - 1, segs, w, branch_ok)
    if branch_ok and 3 <= depth <= 5 and rng.random() < 0.30:  # ramificação curta e torta
        ex = mx + rng.uniform(-170, 170)
        ey = my + rng.uniform(60, 230)
        bolt(mx, my, ex, ey, disp / 2.5, 5, segs, max(1, w - 3), False)

def make_flash_frames(idx):
    sx = rng.uniform(0.2, 0.8) * W
    segs = []
    bolt(sx, -20, sx + rng.uniform(-300, 300), rng.uniform(0.55, 0.95) * H, 170, 7, segs)
    core = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(core)
    for a, b, w in segs:
        d.line([a, b], fill=255, width=w)
    glow1 = core.filter(ImageFilter.GaussianBlur(6))
    glow2 = core.filter(ImageFilter.GaussianBlur(40))
    # nuvens iluminadas
    n = np.random.default_rng(idx).random((H // 8, W // 8)).astype(np.float32)
    cl = Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(60))
    cl = np.asarray(cl, dtype=np.float32) / 255.0
    cl = (cl - cl.min()) / (cl.max() - cl.min() + 1e-6)
    g2 = np.asarray(glow2, dtype=np.float32) / 255.0
    g2 = np.clip(g2 * 6, 0, 1)
    sky_light = np.clip(cl * (0.25 + 0.9 * np.asarray(glow2.filter(ImageFilter.GaussianBlur(120)), dtype=np.float32) / 255.0 * 6), 0, 1)
    c = np.asarray(core, dtype=np.float32) / 255.0
    g1 = np.asarray(glow1, dtype=np.float32) / 255.0
    # tremulação: intensidades por quadro (2 golpes)
    seq = [1.0, 0.25, 0.85, 0.55, 0.3, 0.15, 0.06]
    files = []
    for k, inten in enumerate(seq):
        rgb = np.zeros((H, W, 3), dtype=np.float32)
        base = sky_light * 0.55 * inten
        bolt_l = (c * 1.0 + g1 * 0.8) * inten
        halo = g2 * 0.55 * inten
        rgb[..., 0] = base * 0.55 + bolt_l * 0.92 + halo * 0.55
        rgb[..., 1] = base * 0.65 + bolt_l * 0.95 + halo * 0.65
        rgb[..., 2] = base * 1.00 + bolt_l * 1.00 + halo * 1.00
        im = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
        f = os.path.join(tmp, f"flash{idx:02d}_{k:02d}.png")
        im.save(f)
        files.append(f)
    return files

# 3) segmentos: preto / relâmpago
enc = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
segments = []
t = 0.0
n = 0
def black(dur_s, name):
    p = os.path.join(tmp, name)
    subprocess.run([FF, "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}", "-t", f"{dur_s:.4f}"] + enc + [p], check=True)
    return p

for i, ev in enumerate(events):
    gap = ev - t
    if gap > 0.05:
        segments.append(black(gap, f"b{n:02d}.mp4")); n += 1
    files = make_flash_frames(i)
    lst = os.path.join(tmp, f"fl{i:02d}.txt")
    with open(lst, "w") as fh:
        for f in files:
            fh.write(f"file '{f.replace(chr(92), '/')}'\nduration {1.0/FPS:.5f}\n")
        fh.write(f"file '{files[-1].replace(chr(92), '/')}'\n")
    p = os.path.join(tmp, f"f{i:02d}.mp4")
    subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", f"fps={FPS}"] + enc + [p], check=True)
    segments.append(p)
    t = ev + len(files) / FPS
if dur - t > 0.05:
    segments.append(black(dur - t, f"b{n:02d}.mp4"))

cl = os.path.join(tmp, "concat.txt")
with open(cl, "w") as fh:
    for s in segments:
        fh.write(f"file '{s.replace(chr(92), '/')}'\n")
vid = os.path.join(tmp, "video.mp4")
subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", cl, "-c", "copy", vid], check=True)
subprocess.run([FF, "-y", "-v", "error", "-i", vid, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
shutil.rmtree(tmp, ignore_errors=True)
print("OK", out)
