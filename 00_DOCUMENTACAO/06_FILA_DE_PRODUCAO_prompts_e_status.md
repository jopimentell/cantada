# FILA DE PRODUÇÃO — prompts e status (documento mestre para qualquer sessão continuar)

Regras do usuário (20/12/2026): **FASE 1 = gerar TODAS as imagens. FASE 2 = gerar os clipes (por último).** Fundos mantêm o som ambiente do Veo. Cena 15 (Jesus nasceu) **sem áudio de música**. Controlar tudo sem pedir autorização; usuário pode estar offline.
Áudios reais (em `00_AUDIOS`): cena 11 "Cantarei ao Senhor" = **5:01**; cena 03 "Quero Conhecer Jesus" = **6:00**. (Os tempos 5:11 e 7:00 ditos antes estavam errados.)

## BLOQUEIOS
- **RESOLVIDO 20/12/2026 ~06:30**: cota renovou às 05:30; as 38 imagens restantes foram geradas. **FASE 1 CONCLUÍDA (57/57, 0 itens `[ ]`).** Próximo passo: FASE 2 (clipes).
- **20/12/2026 ~04:20 (horário local)**: Gemini (conta jobrandao2718, Plus) atingiu o limite de imagens. Mensagem: "I can create more images as soon as your limit resets. Check your usage in Settings." / banner "Limite atingido · Redefinido às 05:30". Geradas 19 de 57 imagens da FASE 1 nesta sessão (~1 h antes do limite). **Próxima imagem a gerar: `01_abertura_resumo/.../img06`** (img06 e img07 falharam por causa do limite). Retomar após 05:30 seguindo a ordem da lista.
- Dica de automação que funcionou: navegar para `/u/4/image`, esperar 4 s, focar o campo via JS (`document.querySelector('[contenteditable="true"]').focus()`), digitar, Enter, esperar ~38 s, "..." (1235,294) > esperar 2 s > Baixar (1172,337) com janela 1536x742. Nomes: `<cena>_<take>_imgNN.jpeg`.
- **20/12/2026 (sessão de clipes, pouco depois das 04:20)**: em `/u/4/app` o menu + > Mais ferramentas mostra **'Criar vídeo' e 'Criar música' DESABILITADOS (cinza)** enquanto o banner 'Limite atingido · Redefinido às 05:30' está ativo (o limite parece compartilhado com imagens). Nenhum clipe foi gerado. **Próximo item: FASE 2 item 1 (05 arca construção)**; retomar após 05:30 e verificar se 'Criar vídeo' fica ativo.
- **20/12/2026 ~06:35 (sessão de clipes, retomada)**: depois das 05:30 'Criar vídeo' voltou a ficar ativo e gerei **1 clipe** (05 arca, clip01, salvo em `03_VIDEOS_BRUTOS/05_noe/take01_arca_construcao/05_noe_take01_arca_construcao_clip01.mp4`, 1280x720, 10 s, com áudio, sem pessoas). Ao tentar o 2º clipe, 'Criar vídeo' voltou a ficar **desabilitado (cinza)** no menu + > Mais ferramentas ('Criar música' continua ativo), sem mensagem de texto — cota de VÍDEO do Plus esgotada após 1 clipe. **Próximo: clip02 da arca (prompt: nuvens de tempestade rolando, poeira rasteira, cordas balançando), depois 06 tenda...** Testar de novo mais tarde (reset de cota desconhecido; abrir o menu e ver se 'Criar vídeo' está ativo). Macro que funcionou: navegar /u/4/app, + (613,370), Mais ferramentas (700,617), tecla Right, Criar vídeo (906,425), `find` file-input + file_upload, clicar caixa (800,554), digitar, Enter, ~2,5 min, rolar, '...' sob o vídeo > Baixar vídeo.
- **20/12/2026 07:45**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: clip02 da arca.
- **20/12/2026 08:45**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: clip02 da arca.
- **20/12/2026 09:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: clip02 da arca. (Dica: se a aba do Chrome 'dormir', abrir aba nova; a janela nova tem 1536x686, + em (613,342), Mais ferramentas (700,589).)
- **20/12/2026 11:55**: 'Criar vídeo' voltou ativo e gerei 3 clipes (arca clip02, tenda clip01 e clip02); depois desabilitou de novo (cota de vídeo ~3 clipes por janela de ~5 h?). FASE 2 item 1 (arca, 60 s) e item 2 (tenda, 240 s) PRONTOS em `04_VIDEOS_FINAIS_LOOP`. **Próximo: 06 deserto (clip01).** Scripts novos: `scripts/mv_clip.sh <cena> <take> <NN>` (move o download) e `scripts/loop.sh <saida> <seg> <clips...>` (chama make_loop.ps1 certo). Obs: a tenda tem texto hebraico na própria imagem (faixas do tecido).
- **20/12/2026 12:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 06 deserto clip01. (Aba do Chrome: se der 'not in tab group', abrir aba nova via navigate newTab.)
- **20/12/2026 13:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 06 deserto clip01.
- **20/12/2026 14:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 06 deserto clip01.
- **20/12/2026 15:55**: 'Criar vídeo' voltou ativo; gerei deserto clip01+clip02 (FINAL 60 s pronto: `04_VIDEOS_FINAIS_LOOP/06_abraao/06_abraao_take02_deserto_FINAL_LOOP_1min.mp4`) e altar clip01 (`03_VIDEOS_BRUTOS/06_abraao/take03_altar/..._clip01.mp4`); depois desabilitou de novo (~3 clipes por janela). **Próximo: 06 altar clip02 (prompt: névoa rasteira e luz do amanhecer, folhas de oliveira), montar 120 s; depois Egito...** ATENÇÃO: se file_upload der 'connection lost', conferir o thumbnail da imagem antes de enviar (um envio sem imagem gera vídeo errado e gasta cota).
- **20/12/2026 15:57 — Flow investigado (parou por exigir aceite de termos)**: `https://flow.google.com/?authuser=4` abre na conta jobrandao2718 (sem authuser abre outra conta, contalucro — NÃO usar). Novo projeto > '+' (topo direito) > 'Enviar' abre seletor; truque que funcionou para anexar sem o seletor do Windows: via JS sobrescrever `HTMLInputElement.prototype.click` para anexar o input[type=file] ao body, clicar 'Enviar', `find` 'file input', `file_upload`. Porém, a cada upload o Flow mostra o diálogo **'Direitos de uso desta imagem' (Cancelar / Concordo)** — é aceite de termos; as regras desta sessão proíbem aceitar termos sem o usuário, então cliquei Cancelar. **Para usar o Flow o usuário precisa autorizar o 'Concordo'** (basta uma vez? não testado). Cota do Flow não verificada. Whisk/Vids/Gemini outras contas não testados. Um projeto vazio 'dez. 20 - 15:56' e uma 'Coleção sem título' foram criados no Flow (inofensivos).
- **20/12/2026 16:47**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: altar clip02.
- **20/12/2026 17:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: altar clip02.
- **20/12/2026 18:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: altar clip02.
- **20/12/2026 19:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: altar clip02.
- **20/12/2026 20:55**: 'Criar vídeo' ativo de novo; gerei altar clip02, Egito clip01+clip02 (3 clipes) e desabilitou outra vez. PRONTOS: altar 120 s (`06_abraao/06_abraao_take03_altar_FINAL_LOOP_2min.mp4`) e Egito 120 s (`10_moises_egito/10_moises_egito_take01_visao_aerea_FINAL_LOOP_2min.mp4`). **Próximo: 12 Maria clip01/02 (img `12_casa_maria/take01_quarto_janela/..img01.png`), 13, 14, ovelha nova, Feliz Natal take02, 05 take03 arco-íris/pomba, 00 abertura título, dilúvio, lote B.** Padrão: ~3 clipes por janela; a janela reabre ~a cada 4-5 h. Janela do Chrome nova tem 1536x686: + (613,342), Mais ferramentas (700,589), tecla Right, Criar vídeo (906,398), caixa de texto (800,498), '...' sob o vídeo após rolar (700,449), Baixar vídeo (764,295).
- **20/12/2026 21:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 12 Maria clip01.
- **20/12/2026 22:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 12 Maria clip01.
- **20/12/2026 23:46**: checagem horária — 'Criar vídeo' ainda desabilitado. Próximo: 12 Maria clip01.
- **21/12/2026 11:23 — NOVA ORIENTAÇÃO (economizar: 1 clipe/cena, loop curto 10 s)**: entrada que funcionou: `https://gemini.google.com/u/4/videos` (abre direto em modo vídeo, aceita imagem via file_upload no 'file-input in uploads' 2º da lista, caixa de texto ~(800,498) na janela 1536x686). NÃO há seletor Omni/Veo nessa página (só Auto/Hélio/Neon/Carbon) e a cota é a mesma do '+ > Criar vídeo'. Cota observada: **3 clipes por janela** (a do dia 21 reabriu ~04h e acabou após Maria, estábulo fora, estábulo dentro; campo de texto fica desabilitado quando acaba). FEITOS (finais curtos de 10 s `..._FINAL_LOOP_curto.mp4`): 12 Maria, 13 estábulo fora, 14 estábulo dentro (estábulo dentro tem muita fumaça/vapor adicionada pelo Veo — conferir). **Próximo: 05 take03 arco-íris/pomba (img01), 06 take04 ovelha img01, 16 take02 Feliz Natal (texto fixo), 00 abertura título, 05 take02 dilúvio img01/03/04.. e lote B.** Para a próxima janela: navegar /videos, esperar 8 s, find 'hidden file-input in uploads' e usar o 2º, conferir miniatura, digitar, Enter; baixar: rolar, '...' (700,449), Baixar (764,295); mv_clip.sh; loop.sh <saida> 10 <clip>.

- 21/12 ~11h30 (sessao de video): NOVA imagem da ovelha gerada (Gemini /image, 1 imagem, Moriah ao entardecer, ovelha branca limpa no canto superior direito ~12% da altura, 2688x1512) -> 02_IMAGENS/06_abraao/take04_ovelha/06_abraao_take04_ovelha_img01.jpeg (antigas em _antigas/ com _v2). img02 NAO gerada (poupando cota). Finais curtos de Maria, estabulo fora e estabulo dentro refeitos com make_seamless.py (ciclo 8.58s, total 10.1s, diff 1.2/1.7/2.1 de 255).

- 21/12 ~11h40: BLOQUEIO de video: /u/4/videos com composer cinza/desativado (imagem anexa mas nao aceita texto). Proximo: 05 take03 arco-iris/pomba (img01), depois 06 take04 ovelha (NOVA img01), 16 take02, 00 abertura, 05 take02 dilúvio, lote B.

- 21/12 ~11h50: conta nova cantatadanatalieq@gmail.com = indice /u/5. /u/5/videos mostra 'Faca upgrade para criar videos' (plano gratuito, sem Veo). Nao fiz upgrade nem aceitei nada (so 'Agora nao'). Video segue so na conta /u/4 (cota esgotada). Imagens na /u/5 nao testadas.

- 21/12 ~12h: /u/4/videos REABRIU. FEITO 06 take04 ovelha (imagem nova img01): clip01 (ovelha desce/aproxima e berra, enquadramento fecha em close) e clip02 (ovelha anda na rocha, planos estaveis), ambos 10 s com audio. Finais: 04_VIDEOS_FINAIS_LOOP/06_abraao/06_abraao_take04_ovelha_FINAL_LOOP_curto.mp4 (clip02, diff 1.70) e ..._curto_alt_clip01.mp4 (diff 1.73). Dois clipes consumidos da cota; proximo: 05 take03 arco-iris/pomba.

- 21/12 ~12h10: FEITO 05 take03 arco-iris/pomba (1 clipe, final 05_noe_take03_arco_iris_pomba_FINAL_LOOP_curto.mp4, diff 1.59). Janela de 3 clipes esgotada (ovelha x2 + arco-iris); /u/4/videos com seletor desativado de novo. BLOQUEADO. Proximo: 16 take02 Feliz Natal (texto fixo), 00 abertura, 05 take02 diluvio, lote B, 2os clipes.

- 21/12: clipes suspensos por ordem do usuario ate nova autorizacao. Nada novo gerado, baixado ou montado apos isso (so leitura de e-mail do menu da conta nas abas /u/0, /u/1, /u/2; nenhuma geracao).

- 21/12 ~13h (CONSUMO/BLOQUEIO): conta progr.jopimentell (/u/3, plano 'Plus'): /u/3/videos com campo de texto e seletor desativados (imagem da ovelha anexa, mas nao aceita digitar) e em /u/3/app '+ > Mais ferramentas > Criar video' aparece CINZA (sem mensagem de limite visivel). Nenhum clipe gerado nessa conta (0 de 3 autorizados). Pausado ate nova orientacao. Pendente: ovelha corrigida (camera parada, ovelha no mesmo ponto), 16 take02, 00 abertura.

- 21/12 (CONSUMO/BLOQUEIO, cena 02 livro abrindo): testei /u/4 (jobrandao2718) e /u/3 (progr.jopimentell), ambas Plus: em /u/N/videos a imagem img02 do livro anexa, mas o campo de texto nao recebe digitacao e o seletor de modo fica desativado (mesmo comportamento de cota esgotada; sem mensagem de limite visivel). Nenhum clipe A/B gerado. Hora aprox. 14h. Pendentes: 02 clipe A (abrir livro) e B (livro aberto em loop), ovelha corrigida, 16 take02, 00 abertura.

- 21/12 (CONSUMO/BLOQUEIO, nova tentativa livro + mar vermelho): /u/3 (progr.jopimentell, Plus) e /u/4 (jobrandao2718, Plus): em /u/N/videos o 'seletor de modo' aparece DESATIVADO e o composer cinza (mesmo estado de cota esgotada nas duas; sem mensagem de limite visivel). Nada gerado. Pendentes na ordem: 02 livro clipe A e B; 11 take03 img02, take04 img01, take01 img01, take02 img01, (take05 img01 se sobrar); ovelha corrigida; 16 take02; 00 abertura.

- 21/12 ~14h30 (FLOW, conta /u/4 jobrandao2718, CONSUMO): usuario autorizou no chat aceitar so a janela 'Direitos de uso desta imagem' (aceita 1x). Flow agora e um chat de agente (Omni 1.2 Flash padrao, 16:9, 1 saida, 'Confirmar antes de gerar: Sempre'). Custos: 3 s=9 cred; 8 s 720p=24 cred (360p=8); 15 s 720p=60. Download: icone no editor > 720p 'tamanho original' (1080p aprimorada, 4K exige upgrade). Gerado: 02 livro clip01 (8 s, 720p, 24 cred) -> 03_VIDEOS_BRUTOS/02_livro_abrindo/take01_livro/..._clip01.mp4, termina com livro ABERTO e estavel (sem marca d'agua). Saldo exato nao lido (250 - 24 = ~226 estimado). Fluxo: criar projeto > chat > + > Fazer upload (override do click) > file_upload > escrever pedido > Aprovar.

- 21/12 ~14h50 (FLOW /u/4, CONSUMO): 4 geracoes de 24 cred cada (8 s, 720p, Omni 1.2 Flash, 1 saida) = 96 cred gastos de ~250: 02 livro clip01 (abre, termina aberto) e clip02 (loop sutil, partiu do ultimo quadro de clip01 sem recorte, pois Flow nao poe marca d'agua), 11 mar take03 img02 clip01, 11 mar take04 img01 clip01. Todos 1280x720, 8 s, com audio. Saldo estimado ~154 (nao lido na tela). Proximo: 11 take01 img01, take02 img01, take05 img01 (se sobrar).

- 21/12 ~15h20 (FLOW /u/4, CONSUMO, FIM do lote): +3 geracoes (11 take01 img01, take02 img01, take05 img01), total 7 x 24 = 168 cred gastos (8 s, 720p, 1 saida, Omni 1.2 Flash). Saldo estimado ~82 (nao lido na tela; 250 iniciais). Todos os clipes 1280x720, 8 s, com audio, em 03_VIDEOS_BRUTOS: 02_livro_abrindo/take01_livro clip01+clip02; 11_mar_vermelho take01,02,03,04,05 clip01. Nenhum refeito. Finais NAO montados (a pedido).

- 21/12 ~15h10 (FLOW /u/4, CONSUMO FINAL): +4 geracoes: ovelha corrigida (24, camera fixa, ok), Feliz Natal take02 (24), abertura 00 take02 (24), diluvio take02 img01 (10 cred, Veo 3.1 Lite, comeca seco e termina no mar). Total 11 geracoes na conta = 250 cred (7x24 + 3x24 + 10); saldo Flow /u/4 = 0 (aviso 'creditos acabaram', renova 2027-01-20). Finais montados (loop): 00, 06 ovelha, 16, 05 diluvio, 11 mar vermelho (make_cena11). PPTX ANIMADO/IMAGENS reconstruidos. PENDENTES sem Veo (ficam animados): 01, 03, 15, 05 take02 so 1 clipe, 11 take06.

- 21/12 ~19h30 (FLOW /u/3 progr.jopimentell, CONSUMO): Gemini 'Criar video' indisponivel em /u/3 e /u/4 (menu so oferece Criar imagem). Flow /u/3 funcionou (250 cred, aceito so o dialogo de direitos de imagem). +7 clipes 8s 720p Omni (11 take02 img02, take03 img01/img03, take04 img02, take05 img02, take06 img01/img02) = 168 cred, saldo ~82. Cena 11 remontada SO com video (make_cena11_video.py: 19 clipes em camera lenta, sem imagem estatica/zoom), 301 s com a musica. PPTX reconstruidos.

## Como gerar (passo a passo — ver também a memória `cantata-2026-workflow`)
**Imagem (Gemini, conta jobrandao2718 = URL `https://gemini.google.com/u/4/image`)**: abrir a URL, tirar screenshot, clicar na caixa "Descreva sua imagem", digitar `PROMPT + STYLE`, Enter, esperar ~30 s; no resultado clicar "..." (canto superior direito da imagem) > Baixar. O download cai sozinho em `01_ENTRADA_DOWNLOADS`; mover/renomear para `02_IMAGENS/<cena>/<take>/<cena>_<take>_imgNN.jpeg`. Sempre tirar screenshot antes de clicar (a posição dos menus muda com a janela). Mostrar a imagem ao usuário só no fim do lote (ele pode estar offline).
**STYLE (acrescentar a todo prompt):** `Cinematic 16:9, ultra detailed photorealistic, high-end Veo cinematic film look, rich natural lighting, static composition suitable as a stage backdrop, no text, no watermark, no logo.`
**NO-PEOPLE:** acrescentar `no people, no animals` exceto onde a linha disser que pessoas são permitidas.
**Clipe (fase 2)**: `https://gemini.google.com/u/4/app` > `+` > Mais ferramentas > Criar vídeo; `find` o `file-input` oculto e usar `file_upload` com a imagem; digitar o prompt de movimento; Enter; ~90 s; "..." sob o vídeo > Baixar vídeo; mover para `03_VIDEOS_BRUTOS/<cena>/<take>/<...>_clipNN.mp4`; montar com `scripts/make_loop.ps1`.
**Só uma sessão por vez usa o Chrome** (aba id muda; usar `tabs_context_mcp`).

## FASE 1 — IMAGENS
Status: `[ ]` pendente, `[x]` feita. Imagem salva em `02_IMAGENS/<pasta>/`.

### Já prontas
- [x] 04 Éden de dia (Gemini) · [x] 04 Árvore da vida (Gemini) · [x] 04 Éden de noite (quadro limpo do vídeo original)
- [x] 06 tenda `06_abraao/take01_tenda` · [x] 12 Maria `12_casa_maria/take01_quarto_janela` · [x] 14 estábulo interno `14_estabulo_interno/take01_interno_vazio` (quadros limpos dos vídeos de referência)

### 05 Noé (7)
- [x] `05_noe/take01_arca_construcao/img01` — Colossal wooden ark half-built on dry cracked land at golden hour, wooden scaffolding and ladders, massive curved ribs and partly planked hull, stacked timber and ropes, dark storm clouds gathering far away, dust in the air, epic scale. No people, no animals.
- [x] `05_noe/take02_diluvio/img01` — Low-angle view of the enormous sealed wooden ark with its great door tightly CLOSED, weathered planks and iron bands, dry muddy ground, ominous heavy clouds, first raindrops and a distant flash of lightning. No people, no animals.
- [x] `05_noe/take02_diluvio/img02` — Heavy torrential rain over a dark plain, rising brown floodwater flooding stone and mud-brick houses in the distance, the ark standing in the background, dramatic stormy sky. No people.
- [x] `05_noe/take02_diluvio/img03` — Rushing flood waters destroying and sweeping away ancient mud-brick houses and trees, debris in churning water, dark storm clouds, rain, lightning. No people, no animals.
- [x] `05_noe/take02_diluvio/img04` — The enormous wooden ark afloat on a stormy ocean with giant waves, rain and wind, dramatic dark sky with sun rays breaking through clouds, epic wide shot. No people.
- [x] `05_noe/take02_diluvio/img05` — The ark seen from the side riding huge dark waves under a violent lightning storm, spray and foam, cinematic and epic. No people.
- [x] `05_noe/take02_diluvio/img06` — Calm endless sea after the flood at dawn, the ark floating peacefully far away, golden light breaking through parting clouds with sun rays, hope and peace. No people.

### 06 Abraão (4)
- [x] `06_abraao/take02_deserto/img01` — Wide biblical desert landscape at golden hour, a winding dusty path through rolling sand dunes and rocky hills, dramatic cloud-filled sky with long cloud shadows, a few dry bushes, warm light. No people, no animals.
- [x] `06_abraao/take03_altar/img01` — A rough stone altar made of piled stones in the center of a hilltop clearing, olive trees and dry grass and wildflowers around, soft dawn light with mist, dramatic sky, sacred quiet atmosphere. No people, no animals.
- [x] `06_abraao/take04_ovelha/img01` — Same hilltop clearing with the stone altar in the middle, in the far background a small white sheep appears near thorny bushes, dawn light, olive trees, mist. (starting wide frame; no people)
- [x] `06_abraao/take04_ovelha/img02` — Close-up of a white sheep with its wool caught and entangled in a thorn thicket (a ram stuck in a thicket) near a stone altar, soft golden dawn light, shallow depth of field, tense gentle mood. No people.

### 10 Moisés — Egito (1)
- [x] `10_moises_egito/take01_visao_aerea/img01` — High aerial view from a hill over the whole ancient Egyptian city of Moses' time: sandstone temples and pyramids, obelisks, mud-brick houses, the Nile with boats and palms, construction sites with scaffolding where many tiny slaves carry heavy stones and bricks and people walk the streets, warm hazy sunlight, epic scale. (many tiny people allowed, no close faces)

### 13 Estábulo externo (1)
- [x] `13_estabulo_externo/take01_externo_estrela/img01` — Exterior of a simple stone and thatched stable at night in Bethlehem, a warm golden light glowing from inside and spilling out, a donkey, an ox and sheep gathered at the entrance looking toward the glowing center, a brilliant big star shining above the roof with soft rays, deep blue starry sky, quiet hills in the distance, magical holy atmosphere. (animals allowed, no people)

### 16 Feliz Natal (1)
- [x] `16_feliz_natal/take01_texto_animado/img01` — Elegant empty Christmas background: deep red silk fabric folds with gold ribbon, glowing golden stars, soft bokeh lights and sparkles, spotlight rays, plenty of clean empty space in the center for a title. No text, no characters.

### 01 Abertura "Eu sou a história" (8) — fundo preto + estrelas
- [x] `01_abertura_resumo/take01_estrelas_e_topicos/img01` — Pure deep black space with a delicate field of tiny distant stars, subtle depth, very dark, minimal.
- [x] `.../img02` — Ancient parchment pages and old manuscript sheets floating weightlessly in black starry space, golden dust particles, warm amber glow. No readable text.
- [x] `.../img03` — Golden silhouettes of an ancient royal crown and the ruins of a fallen empire (broken columns) glowing in black starry space, warm amber light.
- [x] `.../img04` — Dramatic golden-sepia silhouettes in black starry space: an ancient battlefield with spears and banners fading into smoke, a ship leaving a harbor, a glowing tear of light. No faces.
- [x] `.../img05` — Constellation-like glowing golden paths that fork and never close, forming abstract question marks of light across black starry space.
- [x] `.../img06` — A single bright lonely star in vast dark space, everything else faded, peaceful and solemn.
- [x] `.../img07` — Primordial formless void: dark swirling cosmic mist from which earth, sea and sky are beginning to take shape, deep blues and gold, epic.
- [x] `.../img08` — Warm golden halo of divine light radiating from the center like a heart of light in black starry space, purpose of love, soft and glorious.

### 02 Livro (3)
- [x] `02_livro_abrindo/take01_livro/img01` — A large antique leather-bound book, closed, on a dark surface in black starry space, gold embossed cross on the cover, golden dust and warm candlelight glow.
- [x] `.../img02` — The same antique book opening with pages fanning and turning mid-air, golden light bursting from the pages, particles of light.
- [x] `.../img03` — The same antique book lying open to a blank aged parchment page with empty clean space for handwriting, warm golden glow, candle light, dark starry background. No text.

### 11 Mar Vermelho (12) — pessoas em silhueta/plano aberto permitidas
- [x] `11_mar_vermelho/take01_saida_egito/img01` — Biblical exodus: a huge crowd of Israelites with sheep and carts walking through a vast desert at dawn, seen from far in warm silhouette, dust in the air, epic wide cinematic shot.
- [x] `.../take02_perseguicao_coluna_fogo/img01` — At dusk a towering pillar of fire in the sky behind the Israelite people in the desert, dark threatening dust cloud of the Egyptian army and chariots on the far horizon, dramatic.
- [x] `.../take02_perseguicao_coluna_fogo/img02` — Moses seen from behind in silhouette praying on a rock, arms raised, with the pillar of fire glowing over a stormy sky, epic cinematic mood.
- [x] `.../take03_moises_abre_mar/img01` — Moses seen from behind standing at the edge of the Red Sea raising his staff, wind blowing his robe, stormy sky, rays of light, dramatic.
- [x] `.../take03_moises_abre_mar/img02` — The Red Sea miraculously parting with enormous walls of water on both sides and a dry path between, dramatic storm clouds and light, epic wide shot.
- [x] `.../take03_moises_abre_mar/img03` — Close view inside the parted sea: towering glowing walls of water on both sides, dry seabed path, light shafts from above.
- [x] `.../take04_povo_atravessa/img01` — A large crowd of Israelites crossing the dry seabed between the walls of water, wide shot, silhouettes, sheep and carts, epic.
- [x] `.../take04_povo_atravessa/img02` — Closer view of Israelite families crossing between the walls of water, hands holding children, robes blowing, awe and relief (faces not in sharp focus).
- [x] `.../take05_soldados_carros_na_agua/img01` — Egyptian chariots and horses caught in the returning sea, wheels breaking, the walls of water collapsing, huge waves and foam, dramatic (no gore, no faces).
- [x] `.../take05_soldados_carros_na_agua/img02` — Aftermath: wrecked chariot wheels, shields and debris floating on churning sea, storm clearing.
- [x] `.../take06_comemoracao/img01` — Israelites celebrating on the far shore at sunrise, dancing with tambourines and raised arms, in warm silhouette, joyful.
- [x] `.../take06_comemoracao/img02` — Golden sunrise over the calm Red Sea with a pillar of light in the sky, peace and victory, wide.

### 15 Jesus nasceu (8) — sem pessoas, sem bebê
- [x] `15_jesus_nasceu/take01_manjedoura/img01` — Close view of a rustic wooden manger filled with straw, soft golden glow inside it, warm lantern light, dust and fireflies of light, stone wall behind. Empty manger, no baby, no people.
- [x] `.../take01_manjedoura/img02` — The wooden manger seen from the front in a rustic stable, straw glowing with golden light, small animals' silhouettes (ox and donkey) softly lit beside it. No people, no baby.
- [x] `.../take02_ceu_estrelado/img01` — Immense deep-blue night sky full of stars over quiet hills of Bethlehem, the Milky Way, one star slightly brighter, peaceful.
- [x] `.../take02_ceu_estrelado/img02` — The Star of Bethlehem shining intensely above a stable on a hill, long light rays, deep blue starry sky.
- [x] `.../take03_ceu_se_abrindo/img01` — Night sky clouds parting wide to reveal glowing golden heavenly light with huge rays, majestic and divine, over silent hills.
- [x] `.../take03_ceu_se_abrindo/img02` — Wonders of heaven: golden light beams and sparkling particles descending from an open sky onto a small stable below, awe-inspiring. No people.
- [x] `.../take04_externo_com_ceu/img01` — Wide view of the humble stable from outside with the manger glowing in the open front, the starry sky and big star above, golden light spilling out.
- [x] `.../take04_externo_com_ceu/img02` — The stable glowing in the valley under the open golden sky, soft mist, fireflies of light, glorious silent night.

### 03 "Quero Conhecer Jesus" (12) — escuro -> cor -> glória; pessoas em silhueta permitidas em `take04`
- [x] `03_clipe_danca/take01_escuridao_estrelas/img01` — Very dark night, black and deep violet sky with faint stars, almost no color, mysterious, first hints of blue light at the horizon.
- [x] `.../take02_jardim_amanhecer/img01` — A beautiful garden at early dawn with flowers beginning to open, soft pink and teal light, mist, colors growing.
- [x] `.../take03_montanhas_mar/img01` — Majestic mountains at sunrise, golden light on the peaks, valleys in mist, vivid sky.
- [x] `.../take03_montanhas_mar/img02` — Calm sea at dawn under a rose and gold sky, glittering water, peaceful and wide.
- [x] `.../take04_adoracao/img01` — Worship scene at golden dusk: a crowd of people seen from behind in silhouette with raised hands, beautiful warm glowing sky, light rays, beautiful place (no faces).
- [x] `.../take04_adoracao/img02` — A group of people worshipping with hands raised on a hill under a vivid sky, sunset, lens flare, silhouettes.
- [x] `.../take05_fogo_altar/img01` — A sacred worship fire burning on a stone altar at night, sparks rising into a deep blue and orange sky, passionate and powerful. No people.
- [x] `.../take05_fogo_altar/img02` — Heaven and earth: golden light descending from the clouds over a mountain landscape and a sea, fire glowing on the horizon.
- [x] `.../take06_ceu_dourado/img01` — A vast golden sky with huge rays of divine light bursting through radiant clouds, glorious.
- [x] `.../take07_coroa_trono_cruz/img01` — A radiant golden crown glowing in the center of a golden heavenly sky, rays of light, sparkling particles. No people.
- [x] `.../take07_coroa_trono_cruz/img02` — A majestic golden throne in a kingdom of dazzling golden light and clouds, glorious and heavenly. No people.
- [x] `.../take07_coroa_trono_cruz/img03` — A large wooden cross on a hill against a glorious golden sky with radiant light rays. No people.

## FASE 1B — IMAGENS EXTRAS (pedido do usuário, 20/12/2026) — CONCLUÍDA
- [x] `05_noe/take03_arco_iris_pomba/img01` — topo de montanha, oliveira viçosa, céu azul, arco-íris, pomba branca, terra renovada. Sem pessoas.
- [x] `06_abraao/take04_ovelha/img01` e `img02` — REFEITAS: cenário do monte Moriá ao entardecer/crepúsculo como protagonista, carneiro preso no arbusto ~20% (pequeno, terço inferior). Antigas movidas para `06_abraao/take04_ovelha/_antigas/`.
- [x] `00_abertura_titulo/take01_titulo/img01` — céu estrelado, estrela dourada de Belém, livro aberto com luz dourada, montanhas e manjedoura ao fundo. SEM texto.
- [x] `16_feliz_natal/take02_texto_final/img01` — cortinas vermelhas com fitas douradas, estrelas e bokeh; texto "Feliz Natal" dourado serifado (grafia conferida: correta, sem outro texto).

## FASE 1C — "Minh'Alma Engrandece" (Maria), 22/12/2026 — CONCLUÍDA
Estilo dos vídeos `MARIA 01-04`. Conta progr.jopimentell (/u/3). Pasta `02_IMAGENS/12b_minhalma_maria/take01_minhalma/`.
- [x] `img01` — Maria de costas, véu claro, ajoelhada em oração junto à janela ao entardecer.
- [x] `img02` — caminho entre oliveiras subindo a colina ao nascer do sol.
- [x] `img03` — campo de trigo dourado com cântaro de água.
- [x] `img04` — pátio de pedra em Nazaré à noite, lamparinas e flores.
- [x] `img05` — céu com raios de luz sobre pequena aldeia.

## FASE 2 — CLIPES (só depois de TODAS as imagens)
Loop = 2 clipes diferentes da mesma imagem, ~10 s cada, montar com `make_loop.ps1` até a duração. Prompt de movimento padrão: `Static locked-off camera, no camera movement. Gentle ambient motion only: <elementos da cena>. Seamless loop: the final frame matches the first frame. No people, no text, no watermark. <som ambiente>.`
Já feitos: 04 Éden dia, 04 Árvore, 04 Éden noite (loops de 1 min em `04_VIDEOS_FINAIS_LOOP`).
- [x] 05 arca construção (1 min) · [x] 06 tenda (**4 min**) · [x] 06 deserto (1 min) · [x] 06 altar (2 min) · [ ] 06 ovelha (aproximação + loop ~1:15) · [x] 10 Egito (2 min) · [~x] 12 Maria (loop curto 10 s; falta 2º clipe p/ 2 min) · [~x] 13 estábulo externo (loop curto 10 s) · [~x] 14 estábulo interno (loop curto 10 s) · [ ] 16 Feliz Natal (2 min, letras animadas na montagem)
- [ ] 01 abertura (~8 clipes) · [ ] 02 livro (3 clipes) · [ ] 05 dilúvio (~8 clipes, 2 min) · [ ] 11 Mar Vermelho (~18 clipes, montar em **5:01** sincronizado com `00_AUDIOS/11_...mp3`) · [ ] 15 Jesus nasceu (~12 clipes, 4:00, **sem áudio de música**, só ambiente) · [ ] 03 clipe dança (~14 clipes, montar em **6:00** com `00_AUDIOS/03_...mp3`)


## ORQUESTRAÇÃO E FASE 3 (atualizado 20/12/2026 — usuário offline, finalizar tudo sozinho)
- Ordem: FASE 1 (imagens) -> FASE 2 (clipes, sessões em sequência, uma por vez no Chrome: 1) loops curtos 05/06/10/13/16 + 2) 12/14 já com imagem, 3) cenas 01, 02, 05 dilúvio, 4) cena 11, 5) cena 15, 6) cena 03) -> FASE 3.
- **Montagem por cena** (cada cena deve terminar com um arquivo em `04_VIDEOS_FINAIS_LOOP/<cena>/<cena>_<take>_FINAL_*.mp4`; o nome precisa conter `take0N` quando a cena tiver takes, para o `finalize.py` achar):
  - loops: `scripts/make_loop.ps1 -Clips <clipes brutos> -Seconds <duração> -Out <final>` (tenda 240, deserto 60, altar 120, arca construção 60, Egito 120, Maria 120, estábulo fora 120, estábulo dentro 120, Feliz Natal 120 com texto animado "Feliz Natal" sobre o fundo; texto composto com ffmpeg drawtext ou PIL, fonte elegante dourada).
  - films com sequência de clipes (01, 02, 05 dilúvio, 06 ovelha, 11, 15, 03): concatenar os clipes (reordenar/repetir/câmera lenta 0,5x quando precisar, dissolvências de 1 s) até a duração. **Cena 11 = 5:01 com o áudio `00_AUDIOS/11_cantarei_ao_senhor_5m01s.mp3`; cena 03 = 6:00 com `00_AUDIOS/03_quero_conhecer_jesus_6m00s.mp3`; cena 15 = 4:00 SEM música (só áudio ambiente do Veo); cena 02 e 01 com som ambiente (a narração será colocada pelo usuário no palco).** Textos da cena 01 (tópicos) e da página do livro na cena 02: opcionais, só se der para compor bem; cena 03 sem texto.
- Já prontos: `EX01_trovao` (vídeo com relâmpagos sincronizados no TROVAO.aac, 3:20) e `EX02_transicao` (tela preta 10 s) em `04_VIDEOS_FINAIS_LOOP`.
- **FASE 3**: `python -I 00_DOCUMENTACAO/scripts/finalize.py` -> cria `05_VIDEOS_FINAIS_ORDEM/` (só os finais, numerados em ordem cronológica) e `CANTATA_2026_SLIDES.pptx` (um slide por vídeo, autoplay + loop infinito, transições pretas entre cenas). Depois `python -I 00_DOCUMENTACAO/scripts/verify_pptx.py CANTATA_2026_SLIDES.pptx` deve mostrar 0 problemas. O script avisa "FALTA:" para cena sem final: conferir que não falta nenhuma.
- Relatório final para o usuário: lista do que foi feito, o que ficou duvidoso, tamanhos, e que o trovão ficou como extra (posição na cantata a definir) e a transição só entra entre grupos de cenas.
