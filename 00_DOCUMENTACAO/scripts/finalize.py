"""Finalização: pasta só com vídeos finais em ordem cronológica + PowerPoint da cantata.
Uso: python -I finalize.py            (roda tudo; pula o que ainda não existe e avisa)
Saídas:
  05_VIDEOS_FINAIS_ORDEM/NN_nome.mp4   (apenas os vídeos finais, na ordem da cantata)
  06_PPT_AUX/*.mp4                     (versões de loop curto/compactadas usadas no PowerPoint)
  CANTATA_2026_SLIDES.pptx             (1 slide por cena, vídeo autoplay + loop infinito)
"""
import os, re, glob, shutil, subprocess, sys, copy
from lxml import etree
from pptx import Presentation
from pptx.util import Emu

BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
FFDIR = r"C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF, FP = os.path.join(FFDIR, "ffmpeg.exe"), os.path.join(FFDIR, "ffprobe.exe")
FINAIS = os.path.join(BASE, "04_VIDEOS_FINAIS_LOOP")
BRUTOS = os.path.join(BASE, "03_VIDEOS_BRUTOS")
ORDEM = os.path.join(BASE, "05_VIDEOS_FINAIS_ORDEM")
AUX = os.path.join(BASE, "06_PPT_AUX")
for d in (ORDEM, AUX):  # recomeça limpo para não misturar versões antigas
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d, exist_ok=True)

# (grupo de cena, pasta de final, filtro do nome do arquivo final, rótulo, tipo)
# tipo "loop": slide usa 1 ciclo curto em loop infinito; "film": usa o vídeo inteiro em loop infinito
SCENES = [
    ("01", "01_abertura_resumo", "", "Cena 01 - Abertura (Eu sou a história)", "film"),
    ("02", "02_livro_abrindo", "", "Cena 02 - O livro abrindo", "film"),
    ("03", "03_clipe_danca", "", "Cena 03 - Clipe Quero Conhecer Jesus", "film"),
    ("04", "04_adao_e_eva", "take01", "Cena 04 - Adão e Eva: Éden de dia", "loop"),
    ("04", "04_adao_e_eva", "take02", "Cena 04 - Adão e Eva: Árvore da vida", "loop"),
    ("04", "04_adao_e_eva", "take03", "Cena 04 - Adão e Eva: Éden de noite", "loop"),
    ("05", "05_noe", "take01", "Cena 05 - Noé: Arca em construção", "loop"),
    ("05", "05_noe", "take02", "Cena 05 - Noé: Dilúvio", "film"),
    ("06", "06_abraao", "take01", "Cena 06 - Abraão: Tenda", "loop"),
    ("06", "06_abraao", "take02", "Cena 06 - Abraão: Deserto", "loop"),
    ("06", "06_abraao", "take03", "Cena 06 - Abraão: Altar", "loop"),
    ("06", "06_abraao", "take04", "Cena 06 - Abraão: Ovelha", "film"),
    ("10", "10_moises_egito", "", "Cena 10 - Moisés: Egito", "loop"),
    ("11", "11_mar_vermelho", "", "Cena 11 - Abertura do Mar (Cantarei ao Senhor)", "film"),
    ("12", "12_casa_maria", "", "Cena 12 - Casa de Maria", "loop"),
    ("13", "13_estabulo_externo", "", "Cena 13 - Estábulo (fora)", "loop"),
    ("14", "14_estabulo_interno", "", "Cena 14 - Estábulo (dentro)", "loop"),
    ("15", "15_jesus_nasceu", "", "Cena 15 - Jesus nasceu", "film"),
    ("16", "16_feliz_natal", "", "Cena 16 - Feliz Natal", "film"),
]
EXTRAS = [
    ("EX", "EX01_trovao", "", "Extra - Trovão", "film"),
]
TRANS = ("EX", "EX02_transicao", "", "Transição (tela preta)", "film")

def dur(p):
    r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip())

def find_final(folder, flt):
    fs = sorted(glob.glob(os.path.join(FINAIS, folder, "*.mp4")))
    if flt:
        fs = [f for f in fs if flt in os.path.basename(f)]
    return fs[-1] if fs else None

def cycle_len(folder, flt):
    """soma dos clipes brutos do take (um ciclo do loop)."""
    pat = os.path.join(BRUTOS, folder, (flt + "*") if flt else "*", "*.mp4")
    clips = sorted(glob.glob(pat))
    return sum(dur(c) for c in clips) if clips else None

def aux_version(src, name, kind, folder, flt):
    out = os.path.join(AUX, name + "_ppt.mp4")
    if os.path.exists(out):
        return out
    args = [FF, "-y", "-v", "error", "-i", src]
    if kind == "loop":
        c = cycle_len(folder, flt)
        if c and c < dur(src) - 0.5:
            args += ["-t", f"{c:.3f}"]
    args += ["-c:v", "libx264", "-crf", "25", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    return out

def poster(src, name):
    p = os.path.join(AUX, name + "_poster.jpg")
    if not os.path.exists(p):
        subprocess.run([FF, "-y", "-v", "error", "-ss", "0.5", "-i", src, "-frames:v", "1", "-vf", "scale=1280:-1", p], check=True)
    return p

# ---------- 1) pasta final em ordem ----------
plan = []  # (rótulo, caminho_final, nome, tipo, folder, flt, grupo)
n = 0
for grp, folder, flt, label, kind in SCENES + EXTRAS:
    f = find_final(folder, flt)
    if not f:
        print("FALTA:", label, "(", folder, flt, ")")
        continue
    n += 1
    import unicodedata
    ascii_label = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^A-Za-z0-9]+", "_", ascii_label).strip("_")
    name = f"{n:02d}_{slug}"
    shutil.copy2(f, os.path.join(ORDEM, name + ".mp4"))
    plan.append((label, f, name, kind, folder, flt, grp))
tr = find_final(TRANS[1], "")
if tr:
    shutil.copy2(tr, os.path.join(ORDEM, "ZZ_transicao_tela_preta.mp4"))
print(f"{len(plan)} vídeos finais copiados para {ORDEM}")

# ---------- 2) PowerPoint ----------
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}

def timing_xml(spid):
    return f"""<p:timing xmlns:p="{NS['p']}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="1" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:cmd>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
<p:video><p:cMediaNode vol="100000" showWhenStopped="0"><p:cTn id="7" repeatCount="indefinite" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="5"/></p:cond></p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync></p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode></p:video>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""

prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)  # 16:9
blank = prs.slide_layouts[6]

def add_video_slide(label, src, name, kind, folder, flt, notes=None):
    v = aux_version(src, name, kind, folder, flt)
    po = poster(v, name)
    s = prs.slides.add_slide(blank)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = __import__("pptx.dml.color", fromlist=["RGBColor"]).RGBColor(0, 0, 0)
    mv = s.shapes.add_movie(v, 0, 0, prs.slide_width, prs.slide_height, poster_frame_image=po, mime_type="video/mp4")
    spid = mv.shape_id
    # remove timing antigo (se houver) e injeta autoplay + loop infinito
    for t in s._element.findall("p:timing", NS):
        s._element.remove(t)
    s._element.append(etree.fromstring(timing_xml(spid)))
    s.notes_slide.notes_text_frame.text = f"{label} | vídeo em loop infinito, avance com a seta/clique para a próxima cena. Fonte: {os.path.basename(src)}"
    return s

prev_grp = None
for label, f, name, kind, folder, flt, grp in plan:
    if prev_grp is not None and grp != prev_grp and tr and grp != "EX":
        add_video_slide("Transição (tela preta)", tr, "transicao_" + str(len(prs.slides)), "film", TRANS[1], "")
    add_video_slide(label, f, name, kind, folder, flt)
    prev_grp = grp
if tr and plan and plan[-1][-1] != "EX":
    pass
out = os.path.join(BASE, "CANTATA_2026_SLIDES.pptx")
prs.save(out)
print("PPTX:", out, f"({os.path.getsize(out)/1e6:.0f} MB, {len(prs.slides)} slides)")
