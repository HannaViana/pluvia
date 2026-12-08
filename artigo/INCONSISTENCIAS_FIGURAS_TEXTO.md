# Inconsistências entre figuras, artigo e dissertação

Verificação de 19/10/2026. Valores de referência recalculados a partir dos dados que geram as figuras.

- **Artigo:** versão publicada (Urban Climate 68, 103091).
- **Dissertação:** `dissertacao_alinhada_artigo.md`.

## 1. Mudanças nos scripts explicam alguma divergência?

**Não.**

- **Artigo (Figs 2–7, 11, 12):** os scripts das figuras e os dados de entrada não mudaram depois que as figuras foram geradas. A última alteração foi em 11/02/2026 (`config.py`); o chart_16 e seus dados estão inalterados desde 25/05/2026. Regerados hoje, os gráficos ficam idênticos pixel a pixel às figuras do artigo.
- **Capítulo de sub-bacia (charts 19–23):** scripts e dados inalterados desde 30/05–05/06/2026. Também são idênticos pixel a pixel aos PNGs atuais.
- **Definições alternativas:** testei data de fim, fuso de ±3 h, só 2019–2024 e só registros com coordenadas. Nenhuma reproduz os números divergentes do texto.
- **Origem dos números:** surgiram na revisão de junho/2026 (`artigo/Response_to_Reviewers.md`, linha 237) e não estão na submissão original. Os 47,9% atribuídos ao Tipo II são a fração de verão do total de registros (2330/4868).

## 2. Texto vs. figuras (artigo publicado e dissertação)

| # | Onde | Texto diz | Figura/dados mostram |
|---|---|---|---|
| 1 | Artigo e dissertação (Fig 5 / Fig 6 diss.) | Julho: "≈30 registros acumulados" | **84 registros** (média 14,0/mês) |
| 2 | Artigo e dissertação (Fig 6 / Fig 7 diss.) | Tipo III com "concentração/pico no verão" | Tipo III tem **mais registros no outono (235) que no verão (197)**; a média mensal tem pico em **março** |
| 3 | Só no artigo (Fig 6) | Tipo II: "47,9% no verão (2017 de 4217)" | **2054 de 4217 (48,7%)**; a dissertação já está correta |
| 4 | Só no artigo (Fig 6) | Tipo III: "46,0% no verão" | **197 de 466 (42,3%)**; a dissertação já está correta |
| 5 | Artigo e dissertação (Fig 5) | Fevereiro: "≈110/mês; quase 980" | 107,7/mês; 969 registros (aproximação aceitável) |
| 6 | Artigo e dissertação (Fig 7 / Fig 8 diss.) | Verão: picos "entre 18h e 20h" | As horas acima de média + 1σ vão das **17h às 20h** |
| 7 | Só na dissertação (Fig 8) | Primavera: "mais altas pela manhã (8h a 10h)" | 9h tem 24 eventos (abaixo da média de 29,0); as horas altas são **7h (38), 8h (40) e 10h (43)** |

Conferem: Figs 2, 3, 4, 11 e 12, contagens e percentuais sazonais totais, N por estação e toda a seção 3.8 / 4.4 (13 estações, 129 EA / 4291 ESA, 5,91–25,11 mm/h, POD 0,75–0,94, FAR 0,12–0,73).

## 3. Arquivo pré-publicação desatualizado

`artigo/Paper_20260227_mod_shared_v2_no_images.md` e os demais `Paper_20260227_*.md` / `versoes_atuais/artigo_v*.md` não correspondem à versão publicada:

- **Dezembro:** dizem "~78/mês"; a figura mostra 87,1. O trecho foi removido no publicado.
- **Seção 3.8:** dizem "≈4 a 25 mm/h; POD 0,50–0,94; FAR 0,27–0,94". O publicado e os dados dão 5,91–25,11, 0,75–0,94 e 0,12–0,73.
- **Seções ausentes:** faltam a 2.7 e a 3.9 (topografia e drenagem).

## 4. Reprodutibilidade e consistência metodológica

1. **Fig 6 do artigo sem script no repositório.** Reconstruí em `scripts/charts/v1_pt/figura_06_sazonal_por_tipo.py`, que reproduz o PNG pixel a pixel.
2. **Média mensal calculada de forma diferente nas Figs 5 e 6.**
   - A Fig 5 calcula a média só sobre os anos que têm registro naquele mês.
   - A Fig 6 preenche com zero os meses sem registro e usa só os anos em que cada tipo aparece (Tipo I: 2017–2024).
   - Resultado: a soma das médias por tipo em fevereiro (≈97) não fecha com a Fig 5 (107,7).
3. **Figs 3 e 4 com totais diferentes da Fig 2** (4400 e 456 contra 4402 e 466). O `chart_09` exclui durações negativas ou acima de 72 h, e o texto não documenta esse filtro.
4. **Período errado nos títulos internos.** O `config.py` usa `STUDY_PERIOD = "2019-2024"`, mas os dados cobrem 2015–2024. Esse título aparece nos PNGs que a dissertação usa hoje: `artigo/figures/*` (Figs 3–8, 14 e 17 da dissertação) e `results/charts/v1/chart_19…23` (Figs 18–22). As versões em PT já saem sem esse título.
5. **Versão do Python.** A dissertação (seção 3) diz "Python 3.10", mas o `chart_16` (Fig 12 / Fig 17 da dissertação) só roda em Python ≥ 3.12, por usar barra invertida dentro de f-string.
6. **Tabelas 3 e 4 com valores digitados à mão** nos scripts `table_03` e `table_04`. Conferem com os CSVs, com duas ressalvas:
   - Tabela 3: a Micro bacia da Urca empata no score entre 30 min (K = 0,80) e 3 h (K = 0,95); a tabela mostra 30 min.
   - Tabela 4: na linha "Anual", PPV e Score aparecem como "—", mas são calculáveis (0,094 e 0,020).
7. **Sobreposições no layout original**, mantidas nas versões em PT para preservar a identidade com as figuras atuais:
   - Fig 18 da dissertação: as caixas da equação cobrem a linha do limiar inferior.
   - Fig 20c da dissertação: a legenda cobre os rótulos "dias=…".
   - Figs 6b e 7 do artigo: a legenda cobre "N = 4,868" e "Peak: …".
