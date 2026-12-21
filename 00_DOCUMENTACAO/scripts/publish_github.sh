#!/bin/bash
# Sobe o projeto para https://github.com/jopimentell/cantada.git  (uso: publish_github.sh "mensagem do commit")
# Monta _REPO (cópia limpa), parte arquivos >95 MB em .partNNN (limite do GitHub = 100 MB) e faz commit + push.
B="/g/PROJETOS CLAUDE/CANTATA 2026"; R="$B/_REPO"; MSG="${1:-Atualizacao}"
cd "$B" || exit 1
mkdir -p "$R"
# versoes antigas ficam so no repositorio (economiza disco); copia apenas as versoes presentes localmente
mkdir -p "$R/ARQUIVOS FINAIS"
for v in "$B/ARQUIVOS FINAIS"/*/; do n=$(basename "$v"); rm -rf "$R/ARQUIVOS FINAIS/$n"; mkdir -p "$R/ARQUIVOS FINAIS/$n"; cp -r "$v." "$R/ARQUIVOS FINAIS/$n/"; done
for d in 02_IMAGENS 08_ANIMACOES_SEM_VEO 00_DOCUMENTACAO; do
  rm -rf "$R/$d"; mkdir -p "$R/$d"; cp -r "$B/$d/." "$R/$d/"
done
rm -rf "$R/00_DOCUMENTACAO/scripts/__pycache__"
cat > "$R/LEIA-ME.md" <<'EOT'
# Cantata de Natal 2026 - A Historia Mais Bela
Fundos de video/imagem para telao (sem pessoas, camera parada, loops).
- `ARQUIVOS FINAIS/` - versoes entregues (PowerPoints + pasta com videos prontos e imagens em ordem).
- `02_IMAGENS/` - todas as imagens geradas (Gemini), por cena/take.
- `08_ANIMACOES_SEM_VEO/` - animacoes simples (zoom/pan) feitas com ffmpeg.
- `00_DOCUMENTACAO/` - roteiros, fila de producao e scripts.
**Arquivos grandes**: o GitHub limita 100 MB por arquivo, entao os maiores foram divididos em `NOME.ext.part000`, `.part001`...
Para juntar (PowerShell, dentro da pasta): `cmd /c copy /b "NOME.ext.part*" "NOME.ext"` ; (Git Bash/Linux): `cat NOME.ext.part* > NOME.ext`
EOT
# dividir arquivos grandes
find "$R" -type f -size +95M -not -path "*/.git/*" | while read -r f; do split -b 90M -d -a 3 "$f" "$f.part" && rm -f "$f"; done
cd "$R"
[ -d .git ] || { git init -q -b main; git remote add origin https://github.com/jopimentell/cantada.git; }
git config user.name "jopimentell"; git config user.email "jopimentell@users.noreply.github.com"
git config http.postBuffer 524288000
git add -A && git commit -q -m "$MSG" || echo "nada novo para commitar"
git push -u origin main 2>&1 | tail -5
