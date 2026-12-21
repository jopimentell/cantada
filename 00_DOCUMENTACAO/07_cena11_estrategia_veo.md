# Cena 11 (Mar Vermelho, 5:01) - estrategia para gastar poucos creditos de Veo
Analise das 12 imagens atuais (`02_IMAGENS/11_mar_vermelho`). Regra: Veo so onde o movimento e dificil de simular no ffmpeg (agua, fogo, multidao andando); o resto = imagem animada (zoom/pan lento + particulas + reflexos).

## Clipes Veo escolhidos (ordem de prioridade; cada um 1 geracao de ~10 s, reaproveitado varias vezes na musica em camera lenta 0.55x, com recortes/zoom diferentes e dissolvencias)
| # | Imagem | Por que | Movimento pedido (camera PARADA) |
|---|---|---|---|
| 1 (obrigatoria) | take03 img02 - mar se abrindo | e o climax; muralhas de agua em movimento real vendem a cena | espuma e vapor subindo das muralhas, agua escorrendo, raios de luz pulsando, nuvens |
| 2 (obrigatoria) | take04 img01 - povo no meio do mar (plano aberto) | multidao e animais andando entre as muralhas; no ffmpeg ficaria "foto" | povo caminhando devagar para o fundo, poeira, borrifos nas muralhas, luz |
| 3 (obrigatoria) | take01 img01 - povo marchando com Moises | coluna sinuosa no deserto, poeira | fila andando, poeira levantando, nuvens, luz do amanhecer |
| 4 (alto valor) | take02 img01 - coluna de fogo | chama real e impossivel de simular bem | fogo ondulando, fumaca, brasas, poeira do exercito ao fundo |
| 5 (so se sobrar cota) | take05 img01 - carros e cavalos nas ondas | acao do refrao | ondas batendo, espuma, cavalos/carros se debatendo (sem sangue) |
Custo: 4 geracoes (5 se sobrar). Na conta Plus observada = ~3 clipes por janela de 4-5 h -> 2 janelas.

## Ficam so animadas no ffmpeg (sem Veo)
take03 img01 (Moises de costas com a vara: zoom lento + vento/particulas), take03 img03, take02 img02 (Moises orando), take04 img02 (familia de costas), take05 img02 (destrocos), take06 img01/img02 (por do sol: brilho na agua, particulas).

## Montagem (301 s com o audio `00_AUDIOS/11_cantarei_ao_senhor_5m01s.mp3`)
0:00-0:20 Veo#3 marcha | 0:20-0:35 Veo#4 fogo | 0:35-0:55 anim take03 img01 (Moises, vara) | 0:55-1:20 Veo#1 mar abrindo (+anim take03 img03) | 1:20-1:50 Veo#2 povo no mar (+anim take04 img02) | 1:50-2:50 refrao: anim take05 img01/02 e take06 img01/02 alternando (+Veo#5 se existir) | 2:50-3:40 repete Veo#1 e Veo#2 com outros recortes | 3:40-4:40 take05 + take06 + Veo#3 | 4:40-5:01 take06 img01 -> img02 (nascer do sol).
