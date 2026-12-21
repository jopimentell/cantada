#!/bin/bash
# uso: pack_final.sh "Cantata vN" -> guarda copia dos PowerPoints da versao em _TRABALHO/versoes/<nome> (os videos finais ficam so em ARQUIVOS FINAIS/ATUAL)
B="/g/PROJETOS CLAUDE/CANTATA 2026"; D="$B/_TRABALHO/versoes/$1"; mkdir -p "$D"
cp -u "$B/ARQUIVOS FINAIS/ATUAL/"*.pptx "$D/" 2>/dev/null
echo "versao guardada em $D"
