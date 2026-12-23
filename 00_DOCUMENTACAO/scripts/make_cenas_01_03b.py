from montagem import *
ab = lambda n: I("01_abertura_resumo", "take01", n)
# Cena 01: fala de "Tenho paginas incontaveis" ate "Um proposito de amor" = 45 s + 20 s de folga (termina no livro, ligando com a cena 02)
montar([("i",ab(2),5.0),("i",ab(3),8.5),("i",ab(4),4.0),("i",ab(5),5.5),("i",ab(6),6.0),("i",ab(8),3.0),("i",ab(7),9.5),("i",ab(8),3.5),
        ("i",ab(2),10.0),("i",I("02_livro_abrindo","take01",2),10.0)],
       P("04_VIDEOS_FINAIS_LOOP","01_abertura_resumo","01_abertura_resumo_FINAL_45s_mais_20s.mp4"), particulas=True)
# Cena 03b: criacao (27 s no ritmo do texto manuscrito) + folga
V = P("001 DESDE O PRINCIPIO.mp4")
montar([("v",V,5.0,37.6,42.6),("v",V,3.5,43.0,46.6),("v",V,4.5,57.0,61.6),("v",V,3.0,96.0,99.2),("v",V,8.0,138.6,145.7),("v",V,9.0,71.5,80.4)],
       P("04_VIDEOS_FINAIS_LOOP","03b_criacao","03b_criacao_FINAL_27s_mais_folga.mp4"), X=0.5)
