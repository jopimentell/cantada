import re
"""Pastas cronológicas + PowerPoints (sem Flow).
Uso: python -I build_ordem.py imagens   -> 07_ORDEM_CRONOLOGICA (vídeo pronto, senão imagens) + CANTATA_2026_SLIDES_IMAGENS.pptx
     python -I build_ordem.py animar    -> anima as imagens com ffmpeg (zoom/pan lento, dissolvências) em 08_ANIMACOES_SEM_VEO
     python -I build_ordem.py animado   -> 09_ORDEM_CRONOLOGICA_ANIMADA (vídeo Veo pronto, senão animação) + CANTATA_2026_SLIDES_ANIMADO.pptx
"""
import os, re, glob, shutil, subprocess, sys, unicodedata
from lxml import etree
from pptx import Presentation
from pptx.util import Emu
from pptx.dml.color import RGBColor

BASE = r"G:\PROJETOS CLAUDE\CANTATA 2026"
FFDIR = r"C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF, FP = os.path.join(FFDIR, "ffmpeg.exe"), os.path.join(FFDIR, "ffprobe.exe")
IMG, FINAIS = os.path.join(BASE, "02_IMAGENS"), os.path.join(BASE, "04_VIDEOS_FINAIS_LOOP")
ANIM, TMP = os.path.join(BASE, "08_ANIMACOES_SEM_VEO"), os.path.join(BASE, "08_ANIMACOES_SEM_VEO", "_tmp")
AUD = os.path.join(BASE, "00_AUDIOS")
FPS, W, H = 24, 1920, 1080

# (pasta imagens, prefixo take, pasta final Veo, filtro nome final, rótulo, tipo, duração de cada imagem (film) ou ciclo (loop), áudio)
S = [
 ("00_abertura_titulo","take02","00_abertura_titulo","","Cena 00 - Abertura (titulo da cantata)","loop",24,None),
 ("00b_estrelas","","00b_estrelas","","Cena 00b - Estrelas (espera)","film",0,None),
 ("01_abertura_resumo","","01_abertura_resumo","","Cena 01 - Abertura (Eu sou a historia)","film",13.1,None),
 ("02_livro_abrindo","","02_livro_abrindo","","Cena 02 - O livro abrindo","film",10,None),
 ("03_clipe_danca","","03_clipe_danca","","Cena 03 - Clipe Quero Conhecer Jesus","film",0,"03_quero_conhecer_jesus_6m00s.mp3"),
 ("03b_criacao","","03b_criacao","","Cena 03b - A criacao","film",0,None),
 ("04_adao_e_eva","take01","04_adao_e_eva","take01","Cena 04 - Adao e Eva - Eden de dia","loop",24,None),
 ("04_adao_e_eva","take02","04_adao_e_eva","take02","Cena 04 - Adao e Eva - Arvore da vida","loop",24,None),
 ("04_adao_e_eva","take03","04_adao_e_eva","take03","Cena 04 - Adao e Eva - Eden de noite","loop",24,None),
 ("05_noe","take01","05_noe","take01","Cena 05 - Noe - Arca em construcao","loop",24,None),
 ("05_noe","take02","05_noe","take02","Cena 05 - Noe - Diluvio","film",10,None),
 ("05_noe","take03","05_noe","take03","Cena 05 - Noe - Arco-iris e pomba","loop",24,None),
 ("06_abraao","take01","06_abraao","take01","Cena 06 - Abraao - Tenda","loop",24,None),
 ("06_abraao","take02","06_abraao","take02","Cena 06 - Abraao - Deserto","loop",24,None),
 ("06_abraao","take03","06_abraao","take03","Cena 06 - Abraao - Altar","loop",24,None),
 ("06_abraao","take04","06_abraao","take04","Cena 06 - Abraao - Ovelha","film",12,None),
 ("10_moises_egito","","10_moises_egito","","Cena 10 - Moises - Egito","loop",24,None),
 ("11_mar_vermelho","","11_mar_vermelho","","Cena 11 - Abertura do Mar (Cantarei ao Senhor)","film",0,"11_cantarei_ao_senhor_5m01s.mp3"),
 ("12_casa_maria","","12_casa_maria","","Cena 12 - Casa de Maria","loop",24,None),
 ("12b_minhalma_maria","","12b_minhalma_maria","","Cena 12b - MinhAlma Engrandece","film",0,None),
 ("13_estabulo_externo","","13_estabulo_externo","","Cena 13 - Estabulo (fora)","loop",24,None),
 ("14_estabulo_interno","","14_estabulo_interno","","Cena 14 - Estabulo (dentro)","loop",24,None),
 ("15_jesus_nasceu","","15_jesus_nasceu","","Cena 15 - Jesus nasceu","film",30,None),
 ("16_feliz_natal","take02","16_feliz_natal","take02","Cena 16 - Feliz Natal","loop",24,None),
]
# telas pretas so entre cenas importantes: danca>eden, eden>noe, noe>abraao, mar vermelho>maria
TRANSICOES = {("03","03b"),("04","05"),("05","06"),("11","12")}
EXTRA = ("EX01_trovao", "Extra - Trovao")
TRANS = "EX02_transicao"

def slug(t):
    a = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "_", a).strip("_")

def dur(p):
    r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip())

def images(folder, take):
    fs = sorted(glob.glob(os.path.join(IMG, folder, (take or "take") + "*", "*.*")))
    return [f for f in fs if f.lower().endswith((".jpg", ".jpeg", ".png"))]

def final(folder, flt):
    fs = sorted(glob.glob(os.path.join(FINAIS, folder, "*.mp4")))
    if flt:
        fs = [f for f in fs if flt in os.path.basename(f)]
    return fs[-1] if fs else None

def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:]); raise SystemExit(1)

# ------------------------------------------------------------------ animação
def zoom_expr(n, loop, idx):
    if loop:   # vai e volta: primeiro quadro == último (loop perfeito)
        z = f"1+0.07*(1-cos(2*PI*on/{n}))/2"
        x = f"(iw-iw/zoom)*(0.5+0.25*sin(2*PI*on/{n}))"
        y = f"(ih-ih/zoom)*(0.5+0.15*sin(2*PI*on/{n}+1.2))"
    else:
        inn = idx % 2 == 0
        z = f"1+0.08*on/{n}" if inn else f"1.08-0.08*on/{n}"
        v = idx % 3
        x = ["(iw-iw/zoom)*0.5", f"(iw-iw/zoom)*on/{n}", f"(iw-iw/zoom)*(1-on/{n})"][v]
        y = "(ih-ih/zoom)*0.5"
    return z, x, y

def segment(img, out, secs, loop, idx, extra_vf=""):
    n = int(round(secs * FPS))
    nf = n + 1 if loop else n   # loop: renderiza 1 quadro a mais -> ultimo quadro == primeiro
    z, x, y = zoom_expr(n, loop, idx)
    vf = f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,zoompan=z='{z}':x='{x}':y='{y}':d={nf}:s={W}x{H}:fps={FPS}{extra_vf},format=yuv420p"
    run([FF, "-y", "-v", "error", "-i", img, "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-an", out])

def animate(scene):
    folder, take, _, _, label, kind, secs, audio = scene
    imgs = images(folder, take)
    name = slug(label)
    out = os.path.join(ANIM, name + ".mp4")
    if os.path.exists(out):
        return out
    os.makedirs(TMP, exist_ok=True)
    F = 1.5
    if kind == "loop":
        extra = ""
        if False:
            ft = "C\\:/Windows/Fonts/georgiab.ttf"
            extra = (f",drawtext=fontfile='{ft}':text='Feliz Natal':fontsize=190:fontcolor=0xFFF3C4:"
                     f"x=(w-text_w)/2:y=(h-text_h)/2:shadowcolor=black@0.6:shadowx=4:shadowy=4:"
                     f"alpha='0.8+0.2*sin(2*PI*t/{secs})'")
        segment(imgs[0], out, secs, True, 0, extra)
        return out
    atime = dur(os.path.join(AUD, audio)) if audio else None
    n = len(imgs)
    seg = atime / n if atime else secs
    parts = []
    for i, im in enumerate(imgs):
        p = os.path.join(TMP, f"{name}_{i:02d}.mp4")
        segment(im, p, seg + (F if i < n - 1 else 0) + (0.0), False, i)
        parts.append(p)
    if n == 1:
        shutil.copy2(parts[0], out)
    else:
        args = [FF, "-y", "-v", "error"]
        for p in parts:
            args += ["-i", p]
        if audio:
            args += ["-i", os.path.join(AUD, audio)]
        fc, last = [], "0:v"
        for i in range(1, n):
            fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={F}:offset={seg*i:.3f}[v{i}]")
            last = f"v{i}"
        args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]"]
        if audio:
            args += ["-map", f"{n}:a", "-c:a", "aac", "-b:a", "160k", "-shortest"]
        args += ["-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
        run(args)
    for p in parts:
        os.remove(p)
    return out

# ------------------------------------------------------------------ PPT
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
MUDO = ("Cena 03 ", "Cena 11 ", "Cena 12b", "Ovelha")                          # pedido do usuario: musicas e ovelha sem som
AMBIENTE = ("Cena 04 ", "Noe - Arca", "Noe - Arco-iris", "Cena 06 ")          # som ambiente ligado (pedido do usuario)
SEM_LOOP = ("Cena 01 ", "Cena 03b")                                                        # toca uma vez e para no ultimo quadro

def tratar_audio(v, label, base):
    """Liga/desliga o som de cada cena. Ambiente muito baixo ganha volume (media ~ -24 dB, sem estourar)."""
    d = os.path.join(BASE, "_TRABALHO", "audio_cenas"); os.makedirs(d, exist_ok=True)
    o = os.path.join(d, base + ".mp4")
    if any(k in label for k in MUDO) or not any(k in label for k in AMBIENTE):
        run([FF, "-y", "-v", "error", "-i", v, "-map", "0:v", "-c", "copy", "-an", "-movflags", "+faststart", o]); return o
    r = subprocess.run([FF, "-hide_banner", "-i", v, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mean, peak = (float(re.search(k + r": (-?[0-9.]+) dB", r).group(1)) for k in ("mean_volume", "max_volume"))
    g = max(0.0, min(-24.0 - mean, -1.0 - peak))
    run([FF, "-y", "-v", "error", "-i", v, "-c:v", "copy", "-af", f"volume={g:.1f}dB", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o]); return o

def timing_xml(spid, loop=True):
    x = f"""<p:timing xmlns:p="{NS['p']}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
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
    return x if loop else x.replace(' repeatCount="indefinite"', "").replace('showWhenStopped="0"', 'showWhenStopped="1"')

VARIANTE = os.environ.get("VARIANTE", "normal")      # normal | 43 | 43_720
VF = {"normal": "scale=1920:1080:force_original_aspect_ratio=decrease",
      "43":     "crop=ih*4/3:ih,scale=1440:1080",
      "43_720": "crop=ih*4/3:ih,scale=960:720"}
ENC = {"normal": ["-crf", "25", "-b:a", "128k"], "43": ["-crf", "24", "-b:a", "128k"],
       "43_720": ["-crf", "26", "-maxrate", "1800k", "-bufsize", "3600k", "-profile:v", "main", "-tune", "fastdecode", "-r", "24", "-b:a", "96k"]}
NOME = {"normal": "CANTATA_2026_1_NORMAL_16x9.pptx", "43": "CANTATA_2026_2_4x3_QUALIDADE_NORMAL.pptx", "43_720": "CANTATA_2026_3_4x3_LEVE_720p.pptx"}
# na versao leve, loops longos levam so UM ciclo (o PowerPoint repete sozinho): mesmo efeito, arquivo bem menor
CICLO = (("Arca", 18.625), ("Abraao - Tenda", 18.625), ("Abraao - Deserto", 18.625), ("Abraao - Altar", 18.625), ("Cena 04 ", 8.5833))

class Deck:
    def __init__(self, aux):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = (Emu(12192000), Emu(6858000)) if VARIANTE == "normal" else (Emu(9144000), Emu(6858000))
        self.aux = aux; os.makedirs(aux, exist_ok=True)
    def _slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor(0, 0, 0)
        return s
    def video(self, src, label, name):
        v = os.path.join(self.aux, name + "_ppt.mp4")
        if not os.path.exists(v):
            corte = next((["-t", str(s)] for k, s in CICLO if k in label), []) if VARIANTE == "43_720" else []
            run([FF, "-y", "-v", "error", "-i", src, *corte, "-vf", VF[VARIANTE], "-c:v", "libx264", "-preset", "medium", "-pix_fmt", "yuv420p",
                 "-c:a", "aac", *ENC[VARIANTE], "-movflags", "+faststart", v])
        po = os.path.join(self.aux, name + "_poster.jpg")
        if not os.path.exists(po):
            run([FF, "-y", "-v", "error", "-ss", "0.5", "-i", v, "-frames:v", "1", "-vf", "scale=960:-1", po])
        s = self._slide()
        mv = s.shapes.add_movie(v, 0, 0, self.prs.slide_width, self.prs.slide_height, poster_frame_image=po, mime_type="video/mp4")
        for t in s._element.findall("p:timing", NS): s._element.remove(t)
        s._element.append(etree.fromstring(timing_xml(mv.shape_id, not any(k in label for k in SEM_LOOP))))
        s.notes_slide.notes_text_frame.text = f"{label} | " + ("toca UMA vez e para no final." if any(k in label for k in SEM_LOOP) else "video em loop infinito; avance para a proxima cena.")
    def picture(self, img, label):
        s = self._slide()
        s.shapes.add_picture(img, 0, 0, self.prs.slide_width, self.prs.slide_height)
        s.notes_slide.notes_text_frame.text = f"{label} | imagem (video ainda nao gerado)."
    def save(self, path):
        self.prs.save(path)
        print("PPTX:", path, f"{os.path.getsize(path)/1e6:.0f} MB,", len(self.prs.slides), "slides")

def build(mode):
    animated = mode == "animado"
    ATUAL = os.path.join(BASE, "ARQUIVOS FINAIS", "ATUAL")
    folder = os.path.join(ATUAL, "VIDEOS_FINAIS" if animated else "IMAGENS_E_VIDEOS_EM_ORDEM") if VARIANTE == "normal" else os.path.join(BASE, "_TRABALHO", "ordem_" + VARIANTE)
    shutil.rmtree(folder, ignore_errors=True); os.makedirs(folder)
    extras = os.path.join(ATUAL, "EXTRAS") if VARIANTE == "normal" else os.path.join(folder, "EXTRAS"); os.makedirs(extras, exist_ok=True)
    deck = Deck(os.path.join(BASE, "_TRABALHO", ("aux_animado" if animated else "aux_imagens") + ("" if VARIANTE == "normal" else "_" + VARIANTE)))
    tr = final(TRANS, "")
    items, n, prev = [], 0, None
    entries = [(s, s[0].split("_")[0]) for s in S]
    for s, grp in entries:
        n += 1
        folder_i, take, ffold, flt, label, kind, secs, audio = s
        base = f"{n:02d}_{slug(label)}"
        v = final(ffold, flt)
        src_kind = "veo"
        if not v and animated:
            v = os.path.join(ANIM, slug(label) + ".mp4")
            src_kind = "anim"
            if not os.path.exists(v):
                print("FALTA animacao:", label); continue
        if prev is not None and (prev, grp) in TRANSICOES and tr:
            deck.video(tr, "Transicao (tela preta)", f"transicao_{n}")
        prev = grp
        if "Eden de noite" in label:
            tv = final(EXTRA[0], "")
            if tv: deck.video(tratar_audio(tv, "Trovao (mudo)", "trovao_mudo"), "Trovao (entre Eden de dia e Eden de noite)", "trovao_antes_noite")
        if v:
            v = tratar_audio(v, label, base)
            shutil.copy2(v, os.path.join(folder, base + ("_VEO_e_ANIMADO" if ("Cena 15" in label or "12b" in label) else "_ANIMADO" if (src_kind == "anim" or any(k in label for k in ("Cena 00b","Cena 01 ","Cena 03 "))) else "_MONTAGEM" if "03b" in label else "_VEO") + ".mp4"))
            deck.video(v, label, base)
            print(("VIDEO  " if src_kind == "veo" else "ANIM   ") + label)
        else:
            imgs = images(folder_i, take)
            for i, im in enumerate(imgs, 1):
                shutil.copy2(im, os.path.join(folder, f"{base}_IMG{i:02d}{os.path.splitext(im)[1].lower()}"))
                deck.picture(im, f"{label} ({i}/{len(imgs)})")
            print(f"IMAGENS({len(imgs)}) " + label)
    t = final(EXTRA[0], "")
    if t:
        n += 1
        shutil.copy2(tratar_audio(t, "Trovao (mudo)", "trovao_mudo"), os.path.join(extras, f"{slug(EXTRA[1])}.mp4"))
    if tr:
        shutil.copy2(tr, os.path.join(extras, "transicao_tela_preta.mp4"))
    deck.save(os.path.join(ATUAL, NOME[VARIANTE] if animated else "CANTATA_2026_SLIDES_IMAGENS.pptx"))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "imagens"
    if mode == "animar":
        os.makedirs(ANIM, exist_ok=True)
        only = sys.argv[2:]
        for s in S:
            if only and not any(o in s[4] for o in only): continue
            if final(s[2], s[3]):
                print("tem Veo, pulando:", s[4]); continue
            print("animando:", s[4], flush=True)
            print("  ->", animate(s), flush=True)
        shutil.rmtree(TMP, ignore_errors=True)
    else:
        build(mode)
