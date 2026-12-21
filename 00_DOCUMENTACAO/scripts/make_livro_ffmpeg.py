"""Cena 02 provisoria SEM Veo: livro fechado (img02) -> clarao dourado -> livro aberto (img03) mantido ate 60 s, com particulas.
Substituida automaticamente se existir final Veo em 04_VIDEOS_FINAIS_LOOP/02_livro_abrindo."""
import os, sys, subprocess, importlib.util
BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
spec = importlib.util.spec_from_file_location("bo", os.path.join(BASE, "00_DOCUMENTACAO", "scripts", "build_ordem.py"))
bo = importlib.util.module_from_spec(spec); spec.loader.exec_module(bo)
FF = bo.FF; TMP = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "_tmp15"); PART = os.path.join(TMP, "particulas.mp4")
I = lambda n: bo.images("02_livro_abrindo", "take01")[n - 1]
a, b = os.path.join(TMP, "livro_a.mp4"), os.path.join(TMP, "livro_b.mp4")
bo.segment(I(2), a, 9.0, False, 0)            # livro fechado, zoom lento
bo.segment(I(3), b, 53.0, False, 1)           # livro aberto (vela), zoom lento
out = os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "Cena_02_O_livro_abrindo.mp4")
fc = ("[0:v][1:v]xfade=transition=fadewhite:duration=2.5:offset=6.5[v];"
      "[v]format=gbrp[bb];[2:v]format=gbrp[pp];[bb][pp]blend=all_mode=screen:all_opacity=0.9:shortest=1,format=yuv420p[vout]")
r = subprocess.run([FF, "-y", "-v", "error", "-i", a, "-i", b, "-stream_loop", "-1", "-i", PART, "-filter_complex", fc, "-map", "[vout]", "-t", "59.5", "-an",
                    "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], capture_output=True, text=True)
print(r.stderr[-800:] or "OK", out)
os.remove(a); os.remove(b)
