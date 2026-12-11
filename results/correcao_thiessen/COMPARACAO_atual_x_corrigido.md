# Correção dos ids do Thiessen — resultados atuais × corrigidos

08/12/2026. Nenhum resultado anterior foi apagado ou sobrescrito.

## O problema
`GeoSeries.voronoi_polygons()` não preserva a ordem dos pontos. Por isso o `id_estacao` gravado em cada polígono de
`thiessen_polygons_rio.gpkg` não é o da estação que está dentro dele.
- Nenhum dos 33 pluviômetros cai no polígono com o seu número.
- Spearman entre distância e correlação da chuva: −0,85 com os ids corretos e −0,03 com os ids do gpkg.
- Consequência: as ocorrências de um polígono foram pareadas com a chuva de outro pluviômetro, a uma distância mediana de 20,5 km.

## Correção
`scripts/correcao_thiessen/00_corrigir_ids_thiessen.py`: o id de cada polígono é reatribuído pelo pluviômetro
que fica dentro dele (geometrias inalteradas). O resultado está em `data/processed/correcao_thiessen/thiessen_polygons_rio_corrigido.gpkg`
e a tabela de-para em `mapa_ids_thiessen.csv`.

**Validação:** o pipeline novo, rodado com o gpkg antigo, reproduz o `api_analysis_events.csv` do artigo
(mesmos 129 EA, mesmas intensidades e mesmo API). A única diferença é 1 ESA a mais em 27/03/2024, no último dia da série (efeito de borda).
Portanto, todas as diferenças abaixo vêm só dos ids.

## Backups
- `C:/Users/Hanna/work/projects/backups/rain-and-flood-analysis_antes_correcao_thiessen_2026-12-08/`: cópia completa do estado anterior.
- Tag git `antes-correcao-thiessen`, que aponta para o commit f918f96 e já está no GitHub.
- `C:/Users/Hanna/work/projects/backups/correcao_thiessen_estacao_13_*`: backup dos gráficos corrigidos da estação 13 antes de serem regenerados.

## Seção 4.4 — por estação (EA ≥ 4, K = 0,85)

| | Atual | Corrigido (13 est. do artigo) | Corrigido (33 est.) |
|---|---|---|---|
| Estação-dias EA / ESA | 129 / 4.291 | 113 / 4.308 | 258 / 10.496 |
| Estações com curva API | 19* | 7 | 19 |
| Média POD / FAR / PPV (curvas por estação) | 0,51 / 0,08 / 0,21* | 0,58 / 0,05 / 0,40 | 0,55 / 0,04 / 0,37 |

\* O `api_threshold_parameters_per_station.csv` atual foi ajustado sobre as 33 estações, e não sobre as 13 do arquivo de eventos.
A comparação justa dele é com a coluna das 33 estações.

**EA por estação:**
- Os EA se concentram em São Cristóvão (44), Laranjeiras (25), Jardim Botânico (25), Barrinha (22), Ilha do Governador (20), Saúde (18) e Penha (15).
- Anchieta cai de 33 para 4 EA, porque as ocorrências que recebia eram do polígono de São Cristóvão.
- Sepetiba, Santa Cruz e Grota Funda ficam com 1 EA cada e deixam de ter limiar.
- **A seleção das 13 estações do artigo foi feita com base nos polígonos trocados.** Com os ids corretos, ela não se sustenta, e o conjunto de estações precisa ser redefinido.

**Limiares agregados:** limiar inferior de 1 h passa de 6,2 para 8,9 mm/h (33 est.); o superior fica em 58 mm/h. O FAR agregado
cai de cerca de 0,13 para cerca de 0,09, e o PPV sobe de cerca de 0,11 para cerca de 0,13.

## Seção 4.5 — por sub-bacia (resumo completo em `data/processed/correcao_thiessen/subbacia/numeros_secao_4_5.md`)

| | Atual | Corrigido |
|---|---|---|
| Ocorrências que entram na análise | 3.195 | 3.705 |
| Sub-bacia-dias / EA ≥ 1 / EA ≥ 4 | 16.322 / 1.395 / 235 | 16.316 / 1.658 / 268 |
| EA ≥ 1: sub-bacias com limiares / com curva | 39 / 37 | 41 / 38 |
| EA ≥ 1: limiar inferior, POD / FAR / PPV | 0,888 / 0,731 / 0,123 | 0,882 / 0,622 / 0,161 |
| EA ≥ 1: casos com FAR < 0,60 | 17% | 39% |
| EA ≥ 1: melhor sub-bacia (score) | Centro 0,404 | Canal do Mangue 0,461 (Centro 0,421) |
| EA ≥ 1: K indiferente | 15% | 14% |
| EA ≥ 4: limiar inferior, POD / FAR / PPV | 0,789 / 0,600 / 0,064 | 0,804 / 0,369 / 0,112 |
| EA ≥ 4: melhor sub-bacia (score) | Canal do Cunha 0,240 | Botafogo 0,438 |

As mensagens qualitativas do capítulo se mantêm: K = 0,85 é o mais escolhido quando K importa, o inverno tem poucos EA e o critério EA ≥ 4 reduz a amostra.
Os números melhoram, porque a chuva agora é a do pluviômetro certo.

## Gráficos corrigidos (`results/correcao_thiessen/`)
- `figuras_dissertacao/ea1`, `ea4`: Figuras 18 a 22 e Tabelas 3 e 4 da seção 4.5, mais o docx.
- `capitulo_subbacia_reproducao/ea1`, `ea4` e `apendice_subbacia/ea1`, `ea4`.
- `estacao_13/` e `estacao_33/`: `chart_13` (I-D agregado), `chart_14` (zonas agregadas), `chart_15` (zonas por estação) e `chart_16` (I-D por estação).

## Scripts (`scripts/correcao_thiessen/`)
Cópias dos scripts originais com entrada e saída redirecionadas; os originais não foram alterados.
- `00`: correção do gpkg.
- `10`, `11`, `13`: eventos e ajustes por estação e agregado.
- `12`: gráficos por estação.
- `21` a `26`: sub-bacia, figuras e apêndice.
- `chart_13_py310.py` e `chart_16_py310.py`: cópias com uma f-string ajustada para rodar no Python 3.10.

## Figura 12 (I-D por estação, em português)
`results/correcao_thiessen/figuras_ID_estacao_pt/` tem a Figura 12 no mesmo formato da dissertação para as 22 estações que,
com os dados corrigidos, têm EA suficiente para limiar. O script é `scripts/correcao_thiessen/14_figura_ID_estacao_pt.py`.
O painel atual × corrigido está em `COMPARACAO_Figura_12_atual_x_corrigido.png`.

- **Atual, estação 24:** 33 EA. Essas ocorrências vinham do polígono de São Cristóvão, pareadas com a chuva de Anchieta.
- **Corrigido, estação 24 (Anchieta):** só 4 EA. O limiar inferior sobe muito (a faixa entre os limiares quase some) e não serve mais como exemplo.
- **Corrigido, estação 32 (São Cristóvão):** 44 EA e o padrão I-D mais claro. É a candidata natural a substituir a estação 24 como exemplo da Figura 12.
- **Sem limiar** (EA insuficiente): estações 1, 2, 5, 13, 20, 21, 22, 25, 27, 28 e 30.
