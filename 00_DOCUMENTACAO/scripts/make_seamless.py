"""Loop perfeito: o ULTIMO quadro fica igual ao PRIMEIRO (e o audio emenda sem estalo).
Uso: python -I make_seamless.py <saida.mp4> <segundos> <clip1.mp4> [clip2.mp4 ...]
Tecnica: ciclo = [F..T] do clipe, com os ultimos F s dissolvidos para o inicio [0..F+1 quadro];
o ultimo quadro do ciclo == primeiro quadro. Depois repete o ciclo ate a duracao pedida (copia sem recodificar)."""
import os, sys, subprocess, tempfile, shutil
FD = r"C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF, FP = os.path.join(FD, "ffmpeg.exe"), os.path.join(FD, "ffprobe.exe")
def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def dur(p): return float(subprocess.run([FP,"-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
out, secs, clips = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
t = tempfile.mkdtemp()
lst = os.path.join(t, "l.txt")
open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(c).replace("\\", "/") for c in clips))
C = os.path.join(t, "c.mp4")
run([FF,"-y","-v","error","-f","concat","-safe","0","-i",lst,"-vf","scale=1920:1080:flags=lanczos,fps=24","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-ar","48000","-ac","2",C])
T = dur(C); F = min(1.5, T/4); q = 1/24
fc = (f"[0:v]split=2[va][vb];[va]trim=start={F}:end={T},setpts=PTS-STARTPTS[m];"
      f"[vb]trim=start=0:end={F+q:.5f},setpts=PTS-STARTPTS[h];[m][h]xfade=transition=fade:duration={F}:offset={T-2*F:.4f}[v];"
      f"[0:a]asplit=2[aa][ab];[aa]atrim=start={F}:end={T},asetpts=PTS-STARTPTS[am];[ab]atrim=start=0:end={F+0.05:.3f},asetpts=PTS-STARTPTS[ah];[am][ah]acrossfade=d={F}[a]")
cyc = os.path.join(t, "cyc.mp4")
run([FF,"-y","-v","error","-i",C,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",cyc])
cd = dur(cyc)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
if secs <= cd + 0.01:
    shutil.copy2(cyc, out)
else:
    reps = int(secs // cd)
    run([FF,"-y","-v","error","-stream_loop",str(reps),"-i",cyc,"-t",f"{secs}","-c","copy","-movflags","+faststart",out])
# confere primeiro x ultimo quadro do ciclo
from PIL import Image, ImageChops
import numpy as np
a, b = os.path.join(t,"a.png"), os.path.join(t,"b.png")
run([FF,"-y","-v","error","-i",cyc,"-frames:v","1",a])
run([FF,"-y","-v","error","-sseof","-0.05","-i",cyc,"-update","1","-frames:v","1",b])
d = np.abs(np.asarray(Image.open(a).convert("L"),float)-np.asarray(Image.open(b).convert("L"),float)).mean()
print(f"OK {out} ciclo={cd:.2f}s total={dur(out):.1f}s diff(primeiro,ultimo)={d:.2f}/255")
shutil.rmtree(t, ignore_errors=True)
