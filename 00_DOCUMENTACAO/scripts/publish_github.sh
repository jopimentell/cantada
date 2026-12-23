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
git config core.compression 0; git config pack.window 0      # videos ja sao comprimidos: nao perder tempo recomprimindo
rm -f .git/index.lock
# o GitHub recusa um envio maior que 2 GB: commita e envia em lotes de ate ~1 GB
LIM=$((1000*1000*1000)); soma=0; n=1; : > .git/lote.txt
envia() {
  [ -s .git/lote.txt ] || return 0
  git add -A --pathspec-from-file=.git/lote.txt || exit 1
  git commit -q -m "$MSG (lote $n)" || { echo "lote $n: nada a commitar"; : > .git/lote.txt; soma=0; return 0; }
  echo "$(date +%H:%M) enviando lote $n ($((soma/1000000)) MB)"
  git push -q -u origin main 2>&1 | grep -v "^remote" ; [ "${PIPESTATUS[0]}" = 0 ] || { echo "FALHOU o envio do lote $n"; exit 1; }
  echo "$(date +%H:%M) lote $n enviado"; n=$((n+1)); : > .git/lote.txt; soma=0
}
git push -q origin main 2>&1 | grep -v "^remote"            # commits que tenham ficado sem enviar
while IFS= read -r -d '' l; do
  f="${l:3}"; t=0; [ -f "$f" ] && t=$(stat -c %s "$f")
  [ $((soma+t)) -gt $LIM ] && envia
  printf '%s\n' "$f" >> .git/lote.txt; soma=$((soma+t))
done < <(git status --porcelain -z -uall --no-renames)
envia
echo "PUBLICADO"
