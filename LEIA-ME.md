# Cantata de Natal 2026 - A Historia Mais Bela
Fundos de video/imagem para telao (sem pessoas, camera parada, loops).
- `ARQUIVOS FINAIS/` - versoes entregues (PowerPoints + pasta com videos prontos e imagens em ordem).
- `02_IMAGENS/` - todas as imagens geradas (Gemini), por cena/take.
- `08_ANIMACOES_SEM_VEO/` - animacoes simples (zoom/pan) feitas com ffmpeg.
- `00_DOCUMENTACAO/` - roteiros, fila de producao e scripts.
**Arquivos grandes**: o GitHub limita 100 MB por arquivo, entao os maiores foram divididos em `NOME.ext.part000`, `.part001`...
Para juntar (PowerShell, dentro da pasta): `cmd /c copy /b "NOME.ext.part*" "NOME.ext"` ; (Git Bash/Linux): `cat NOME.ext.part* > NOME.ext`
