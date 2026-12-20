# Plano de produção revisado (nada gerado ainda)

## Método
**Loop (fundo):** 1 imagem → 2 clipes Veo de 8 s = trecho de **16 s** que começa e termina no mesmo quadro (imagem usada como primeiro e último quadro). O ffmpeg repete o trecho até a duração pedida (ex.: tenda de Abraão = 16 s x 15 = 4 min). Câmera parada, só movimento ambiente.
**Narrativa / música:** poucos clipes, reaproveitados e reordenados conforme o roteiro/letra. Mantém loops curtos dentro da sequência.
Cena 03 (clipe de dança): **pulada por enquanto**. Cenas 07–09 **não existem** (erro de digitação): a numeração fica 01–06, 10–16.

## Cenas em loop (1 imagem, 2 clipes, repetidos até a duração)
| Cena | Duração final | Imagem | Clipes |
|---|---|---|---|
| 04 Éden de dia | 1 min | nova | 2 |
| 04 Árvore da vida | 1 min | nova | 2 |
| 04 Éden de noite | 1 min | **já existe** (`IMG CENA JARDIM DO EDEM NOITE`) | 2 |
| 05 Arca em construção | 1 min | nova | 2 |
| 06 Tenda de Abraão | **4 min** | **já existe** (`IMG CENA TENDA ABRAÃO VIDEO`) | 2 |
| 06 Deserto | 1 min | nova | 2 |
| 06 Altar | 2 min | nova | 2 |
| 06 Ovelha | ~1:15 | 2 novas (distante → perto) | 3 (aproximação 8 s + loop 16 s) |
| 10 Egito visto de cima | 2 min | nova | 2 |
| 12 Casa de Maria | 2 min | **já existe** (`IMG CENA MARIA`) | 2 |
| 13 Estábulo externo | 2 min | nova | 2 |
| 14 Estábulo interno (sem bebê) | 2 min | base existente (`IMG CENA PRESEPIO VIDEO`) ou nova | 2 |
| 16 Feliz Natal | 2 min | nova (fundo) + letras animadas na montagem | 2 |

## Cenas com vários takes
| Cena | Duração | Imagens | Clipes | Como |
|---|---|---|---|---|
| 01 Abertura "Eu sou a história" | ~1:45 | ~8 | ~8 | fundo de estrelas em loop + imagens animadas + tópicos em texto na montagem |
| 02 Livro | ~0:40 | 3 | 3 | fechado→abrindo, folheando, aberto (termina em loop curto) |
| 05 Dilúvio | 2 min | ~6 | ~8 | porta da arca fechada, abre, tempestade, casas destruídas, arca em alto-mar |
| 11 Mar Vermelho (música, 5:11) | 5:11 | ~12 | ~18 | roteiro de takes pela letra; reaproveitar e reordenar |
| 15 Jesus nasceu (música, 4:00) | 4:00 | ~8 | ~12 | roteiro pela letra; manjedoura, céu, estrela, céu se abrindo; reaproveitar |

## Cena 03 (adicionada em 20/12/2026)
Clipe "Quero Conhecer Jesus" (6–7 min), só imagens, sem texto: ~12 imagens, ~14 clipes. Detalhes em `05_cena03_quero_conhecer_jesus_letra_e_takes.md`. Soma aos totais abaixo: ~59 imagens novas, ~89 clipes, 19 vídeos finais.

## Totais estimados
- **Imagens a gerar: ~47** (mais 4 que já existem: Éden noite, tenda, Maria, presépio).
- **Clipes Veo: ~75** (loops 27 + narrativas/músicas 49).
- **Vídeos finais: 18** (04x3, 05x2, 06x4, 10, 12, 13, 14, 16, 01, 02, 11, 15).

## Requisitos e riscos
- ffmpeg para repetir, emendar e fechar os loops (ainda não instalado).
- Em loops de 16 s repetidos por minutos, chama e água podem mostrar o ciclo; mitigação: dois clipes diferentes no trecho e crossfade na emenda.
- Quando a tenda e Maria forem animadas a partir do print, a qualidade segue a do vídeo original (já é Veo).
- Cota do Veo no AI Plus ainda não confirmada.
