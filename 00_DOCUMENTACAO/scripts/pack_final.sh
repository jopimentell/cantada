#!/bin/bash
# uso: pack_final.sh "Cantata v1"  -> copia o que já existe para "ARQUIVOS FINAIS/<nome>" (idempotente)
B="/g/PROJETOS CLAUDE/CANTATA 2026"; D="$B/ARQUIVOS FINAIS/$1"; mkdir -p "$D"
[ -f "$B/CANTATA_2026_SLIDES_IMAGENS.pptx" ] && cp -u "$B/CANTATA_2026_SLIDES_IMAGENS.pptx" "$D/"
[ -f "$B/CANTATA_2026_SLIDES_ANIMADO.pptx" ] && cp -u "$B/CANTATA_2026_SLIDES_ANIMADO.pptx" "$D/"
[ -d "$B/07_ORDEM_CRONOLOGICA" ] && mkdir -p "$D/Videos_prontos_e_imagens_em_ordem" && cp -u "$B/07_ORDEM_CRONOLOGICA/"* "$D/Videos_prontos_e_imagens_em_ordem/"
