# Cantata de Natal 2026 — "A História Mais Bela"
Vídeos de cenário (fundo de telão). Câmera parada, só movimento ambiente, em loop invisível. Sem pessoas, exceto onde pedido (Moisés orando; povo/escravos no Egito).

## Estrutura de pastas
```
CANTATA 2026/
├─ 00_DOCUMENTACAO/            roteiro, prompts, este arquivo
├─ cenas de cantadas/          (suas refs, intactas)
├─ Cenas de filme de referencia/ (suas refs, intactas)
├─ cenas que podem ser utilizadas/ (suas refs, intactas)
├─ imagens de natal/           (suas refs, intactas)
├─ 02_IMAGENS/<cena>/<take>/   imagens geradas (uma pasta por cena, subpasta por take)
├─ 03_VIDEOS_BRUTOS/<cena>/<take>/  clipes crus do Veo (8 s cada)
└─ 04_VIDEOS_FINAIS_LOOP/<cena>/    vídeo final montado, em loop, pronto para o telão
```
Nomes de arquivo: `<cena>_<take>_img01.png`, `..._img02.png`; vídeos `<cena>_<take>_clip01.mp4`; final `<cena>_<take>_FINAL_LOOP.mp4`.
Numeração 07, 08 e 09 está livre (o roteiro pulou de 06 para 10) — confirmar se há cenas faltando.

## Fluxo de produção
1. **Imagem-base** de cada take (Gemini, 16:9, 4K se o plano permitir) a partir do prompt em `01_PROMPTS_...`.
2. **Imagem final do loop** = mesma cena com variação mínima (mesmo enquadramento) ou a própria imagem-base. Uso no Veo como "primeiro quadro / último quadro" para o vídeo voltar ao ponto de partida.
3. **Veo** anima a imagem (imagem → vídeo), câmera fixa, 8 s por clipe.
4. **Montagem (ffmpeg)**: encadear clipes + crossfade nas emendas + loop ping-pong/crossfade final até 1–2 min. Saída 1920x1080, 30 fps, H.264 (ou ProRes/HEVC se o telão exigir).

## Áudio
- Os clipes do Veo (Gemini "Criar vídeo") já vêm com trilha de áudio ambiente (AAC estéreo 48 kHz, nível baixo, ~-36 dB) e duram ~10 s, 1280x720, 24 fps.
- ffmpeg consegue: manter o áudio do Veo, trocar por trilha própria (música/ambiente/narração), mixar camadas, aplicar fade e fazer o áudio em loop sem estalo (crossfade). Cenas 01, 11 e 15 recebem a narração/música sincronizadas.
- **Decisão (20/12/2026): fundos em loop mantêm o som ambiente do Veo.** `scripts/make_loop.ps1` repete o clipe até a duração pedida e emenda o áudio com crossfade de 1 s. Testado: Éden 1 min, vídeo 60,1 s, áudio 60 s.

## Limitações a conhecer
- Veo gera clipes curtos (~8 s). Vídeos de 1–2 min = vários clipes costurados; o loop sem emenda visível é feito na montagem.
- Veo pode inventar pessoas, texto e rostos: todo prompt leva "no people, no text" (exceto cenas pedidas).
- Texto hebraico/português gerado por IA sai errado. O "No princípio..." (cena 02) e o "Feliz Natal" (cena 16) devem ser compostos como texto real na montagem, não gerados.
- Cena 11 (5:11) e 15 (4:00) são clipes sincronizados com música: precisam do áudio das músicas para marcar os cortes.

## Estado do ambiente (verificado em 20/12/2026)
- Python 3.14 + Pillow: ok. **ffmpeg: NÃO instalado** (necessário para loop/montagem).
- **Local do projeto: `G:\PROJETOS CLAUDE\CANTATA 2026`** (movido do C: em 20/12/2026). Tudo é salvo no G:.
- Espaço: G: ~23 GB livres (98% cheio); C: ~11 GB livres. Vídeos de 1–2 min x ~25 takes + 5:11 + 4:00 ocupam vários GB: vigiar o espaço.
- Conta no Chrome: **jobrandao2718@gmail.com, plano Google AI Plus** (aba `/u/4`). Gemini mostra "Helium"; "Neon" e "Carbon" bloqueados. Limites do Veo/imagens no Plus ainda **não confirmados**. O Flow (flow.google.com/u/4) pede aceite de termos antes de usar.
