# Revisão pré-banca — reanálises A4, A5, A6 e figuras

Material de apoio. **Nada aqui foi inserido na dissertação.**
Scripts em `scripts/revisao_banca/`. Os dados e resultados originais não foram alterados.

| Script | O que faz | Tempo |
|---|---|---|
| `a4_a5_grade_k_validacao.py` | Busca em grade com K ∈ {0,30…0,99}, no período todo e na calibração 2015–2021 com teste em 2022–2024 | ~45 min |
| `a4_a5_analise.py` | Resumo (`a4a5_resumo.txt`) e figuras A4/A5 | segundos |
| `a6_sazonal_pareado.py` / `a6_figura.py` | Comparação sazonal × anual pareada | ~1 min |
| `figura_03_thiessen.py` | Mapa dos polígonos de Thiessen (Fig. 3 dos Métodos) | segundos |

A reimplementação vetorizada reproduz **380/380** ajustes originais (mesmos K, n, a, b, c e métricas).

## A4 — Grade de K ampliada

- Na grade original, K = 0,60 (o limite da grade) é o ótimo em 35,8% dos casos. Com a grade ampliada, **79%** desses casos passam para K < 0,60. Os ótimos se acumulam **nas duas pontas** da grade: 0,30 em 28,7% e 0,99 em 17,4%.
- A superfície de score é plana em K:
  - em 51,6% das combinações há empate exato entre vários K;
  - a mediana é de 8 dos 11 valores de K com score ≥ 95% do máximo;
  - a diferença mediana entre o melhor e o pior K é de 0,008, contra um score mediano de 0,092.
- A janela ótima é n = 1 em 45% dos casos. Nesses casos K se confunde com b (o ajuste só vê o produto b·K).
- O K escolhido em 2015–2021 coincide com o do período completo em apenas 33% dos casos (ρ = 0,46).
- **Conclusão:** K não é identificável com estes dados. A distribuição do "K ótimo" (34% com K = 0,60; 75% no inverno) não sustenta uma interpretação física (memória hidrológica curta etc.).

## A5 — Validação temporal (calibração 2015-04 → 2021-12; teste 2022-01 → 2024-03)

330 combinações, 33 sub-bacias. Métricas agregadas (soma das matrizes de confusão):

| Estratégia | Score calibração | Score teste | POD teste | FAR teste | PPV teste |
|---|---|---|---|---|---|
| Só limiar inferior | 0,032 | 0,021 | 0,93 | 0,79 | 0,11 |
| Só limiar superior | 0,020 | 0,025 | 0,09 | 0,03 | 0,28 |
| Sistema API, K fixo 0,85 | 0,155 | **0,064** | 0,41 | 0,18 | 0,19 |
| Sistema API, K grade original | 0,159 | 0,062 | 0,40 | 0,18 | 0,19 |
| Sistema API, K grade ampliada | 0,161 | 0,063 | 0,40 | 0,18 | 0,19 |

- **Otimizar K não melhora a previsão fora da amostra:** a diferença em relação a K = 0,85 tem mediana 0, com p = 0,43 (grade original) e p = 0,57 (grade ampliada).
- O score do sistema cai cerca de 60% fora da amostra (0,16 → 0,06), um sinal de sobreajuste da busca em grade.
- Mesmo assim, **o sistema de 3 zonas com API é 2,5–3× melhor que os limiares fixos** no teste. Esse é o resultado defensável.
- Escolhendo a melhor duração por sub-bacia (como na Tabela 3), o score cai de 0,18 na calibração para 0,066 no teste.

## A6 — Sazonal × anual nas mesmas sub-bacias e nos mesmos dias

- A média anual da Tabela 4 (FAR 0,757) inclui 39 sub-bacias. **Restrita às 13 sub-bacias que têm ajuste de inverno, a média anual é FAR 0,839 e POD 0,945.**
- Aplicando o limiar anual aos mesmos dias de inverno (comparação in-sample pareada), a FAR vai de 0,750 para 0,658 e o POD de 0,891 para 0,812 (p < 0,001 nos dois). A queda de FAR existe, mas vem junto com a queda de POD: é o limiar subindo, não um ganho de habilidade. **A Hipótese 3 ("sem comprometer o POD") não se sustenta.**
- **Fora da amostra (2022–2024), no inverno não há diferença:** FAR 0,658 contra 0,667 (p = 0,78), POD 0,96 contra 0,96. No verão e no outono, a FAR cai, mas o POD também cai (verão: 0,87 → 0,72).
- No sistema completo (in-sample), a separação sazonal aumenta o POD no inverno (0,34 → 0,51) com FAR parecida. Porém são só ~8 EA de inverno por sub-bacia em média (104 EA em 13 sub-bacias), então isso provavelmente é sobreajuste.
- Arquivos: `a6_resumo.csv` e `figuras/A6_sazonal_x_anual_pareado.png`.

## Figuras pendentes da dissertação

A maioria **já existe em português** no repositório; só não foi inserida.

| Dissertação | Arquivo |
|---|---|
| Fig. 3 (Métodos) — polígonos de Thiessen | **nova:** `results/revisao_banca/figuras/Figura_03_poligonos_thiessen.png` |
| Fig. 9 — mapa de pontos | `results/charts/v1_pt/mapas_dissertacao/Figura_09_mapa_bolhas_por_tipo.png` |
| Fig. 10 — bairros | `results/charts/v1_pt/mapas_dissertacao/Figura_10_ocorrencias_por_bairro.png` |
| Fig. 11 — densidade por tipo | `artigo/figuras_pt/Figura_08_densidade_por_tipo.png` |
| Fig. 12 — densidade sazonal (imagem errada no PDF) | `artigo/figuras_pt/Figura_09_densidade_sazonal.png` |
| Fig. 13 — Thiessen com contagens | `artigo/figuras_pt/Figura_10_poligonos_thiessen.png` |
| Fig. 15 — topografia (boxplots) | `artigo/figuras_pt/Figura_13_topografia_drenagem.png` |
| Fig. 16 — declividade × Tipo III | `artigo/figuras_pt/Figura_14_declividade_tipo_III.png` |
| Fig. 17 — dispersão I-D estação 24 (imagem errada no PDF) | `artigo/figuras_pt/Figura_12_dispersao_ID_estacao_24.png` |

As figuras 11, 12, 13, 15 e 16 em PT foram feitas por troca de texto sobre as imagens publicadas (não há script SIG no repositório).

## Verificações de dados (pontos A9 e A14)

- Dos 4868 registros descritivos, **336 não têm coordenadas**. A Figura 14 (distância à estação, "N = 4868") só pode ter usado 4532.
- Dos registros Tipo II + III, 4350 têm coordenadas e **4346** caem dentro dos polígonos (4 ficam fora do recorte municipal). O total de "3922 Tipo II" inclui esses 4; dentro dos polígonos são 3918.
- Nos polígonos, as contagens por estação vão de 2 a 493. A legenda da Fig. 13 diz que o máximo é 492.
- **Fuso horário:** `data_inicio` vem marcado como `+00:00` (UTC), mas os horários batem com a hora local. Em 6/fev/2019, por exemplo, os registros começam às 20–21h, e a tempestade chegou por volta das 21h local; em UTC seriam 17–18h, antes da chuva. Os gráficos horários estão corretos, mas os Métodos precisam declarar que os horários são locais (UTC−3). Também convém confirmar que a chuva do Alerta Rio está no mesmo fuso, porque o pareamento trata as duas fontes como UTC.
