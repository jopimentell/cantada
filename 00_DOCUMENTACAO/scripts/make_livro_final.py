"""Cena 02 final com Veo: clip01 (livro abrindo) + clip02 (livro aberto em loop) ate ~60 s.
Uso: python -I make_livro_final.py   (le 03_VIDEOS_BRUTOS/02_livro_abrindo/take01_livro/*clip01/clip02.mp4)"""
import os, sys, subprocess, tempfile, shutil, glob
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
FD = r"C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF, FP = os.path.join(FD, "ffmpeg.exe"), os.path.join(FD, "ffprobe.exe")
R = os.path.join(BASE, "03_VIDEOS_BRUTOS", "02_livro_abrindo", "take01_livro")
A, B = glob.glob(os.path.join(R, "*clip01.mp4"))[0], glob.glob(os.path.join(R, "*clip02.mp4"))[0]
OUT = os.path.join(BASE, "04_VIDEOS_FINAIS_LOOP", "02_livro_abrindo", "02_livro_abrindo_take01_livro_FINAL_abre_e_loop_1min.mp4")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def dur(p): return float(subprocess.run([FP,"-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
t = tempfile.mkdtemp()
loopB = os.path.join(t, "loopB.mp4")   # clipe B em ciclo perfeito (ultimo quadro = primeiro), repetido ~55 s
run([sys.executable, "-I", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "make_seamless.py"), loopB, "55", B])
da = dur(A); X = 1.0
fc = (f"[0:v]scale=1920:1080,fps=24,setsar=1,format=yuv420p[a];[1:v]scale=1920:1080,fps=24,setsar=1,format=yuv420p[b];"
      f"[a][b]xfade=transition=fade:duration={X}:offset={da-X:.3f}[v];[0:a]aresample=48000[aa];[1:a]aresample=48000[ba];[aa][ba]acrossfade=d={X}[a]")
run([FF,"-y","-v","error","-i",A,"-i",loopB,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT])
print("OK", OUT, f"{dur(OUT):.1f}s")
shutil.rmtree(t, ignore_errors=True)
