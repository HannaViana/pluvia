# Números da Seção 4.5 — reprodução por sub-bacia

Gerado por `scripts/reproducao_subbacia/03_resumo_numeros.py`. Não editar à mão.

## Fluxo das ocorrências e cobertura

| etapa | n |
|---|---|
| Banco bruto COR-Rio | 87.620 |
| Tipos de inundação (bolsão, alagamento, enchente, combinados) | 4.683 |
| ... com coordenadas válidas | 4.350 |
| ... dentro de sub-bacias com cobertura pluviométrica | 4.329 |
| ... em sub-bacia-dias com chuva >= 10 mm (entram na análise) | 3.705 |
| ... em sub-bacia-dias com chuva < 10 mm ou sem dado (descartadas) | 624 |
| Sub-bacia-dias com chuva >= 10 mm | 16.316 |
| ... EA com >= 1 ocorrência | 1.658 |
| ... EA com >= 4 ocorrências | 268 |
| Sub-bacias com pelo menos 1 dia avaliado | 51 |

- Pares estação–sub-bacia: 148, em 51 sub-bacias

## Critério EA ≥ 1 ocorrência(s) por sub-bacia-dia

### Anual
- Sub-bacias com limiares inferior/superior: 41 (410 casos sub-bacia × duração)
- Sub-bacias com curva API ajustada: 38 (376 casos)
- Limiar inferior (tolerância), média dos casos: POD 0,882, FAR 0,622, PPV 0,161; casos com FAR < 0,60: 39%
- Sistema completo (limiares + curva API), faixa entre casos: POD 0,111–0,875, FAR 0,008–0,346, PPV 0,026–0,810

**Distribuição de K (anual)** — 376 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 51 (14%)
- K sensível: 325 (86%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 6 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 37 | 11% | 124 | 33% |
| 0,70 | 26 | 8% | 46 | 12% |
| 0,75 | 27 | 8% | 38 | 10% |
| 0,80 | 32 | 10% | 20 | 5% |
| 0,85 | 82 | 25% | 32 | 9% |
| 0,90 | 45 | 14% | 41 | 11% |
| 0,95 | 76 | 23% | 75 | 20% |

- Janela antecedente escolhida: média 5,7 dias; moda 1 dia(s); nos casos com K sensível: média 6,2 dias

- Ganho do sistema completo com K otimizado vs. K = 0,85 (máximo por sub-bacia): 34 sub-bacias com ganho > 0,005; 1 sem ganho algum
  - maiores ganhos: Sub bacia do Rio Piraquê/Cabuçu (+0,062); Sub bacia Secundária do Rio da Prata do Mendanha (+0,058); Micro bacia do Canal dos Bancários (+0,055); Micro bacia do Galeão (+0,054); Sub bacia do Rio Irajá/Canal da Penha (+0,051)

**Tabela 3 — melhor duração por sub-bacia (ordenado pelo score do sistema completo), top 12**

| Sub-bacia | Duração | Dias API | K | POD | FAR | PPV | Score | EA | ESA |
|---|---|---|---|---|---|---|---|---|---|
| Sub bacia do Canal do Mangue | 1 h | 8.0 | 0,95 | 0,630 | 0,095 | 0,810 | 0,461 | 137 | 220 |
| Sub bacia do Canal do Cunha | 15 min | 10.0 | 0,95 | 0,669 | 0,158 | 0,795 | 0,448 | 136 | 154 |
| Micro bacia do Centro | 8 h | 9.0 | 0,95 | 0,624 | 0,135 | 0,780 | 0,421 | 127 | 171 |
| Sub bacia da Lagoa Rodrigo de Freitas | 1 h | 1.0 | 0,70 | 0,567 | 0,107 | 0,745 | 0,377 | 134 | 243 |
| Sub bacia Secundária do Rio Campinho | 15 min | 10.0 | 0,95 | 0,633 | 0,047 | 0,613 | 0,370 | 31 | 265 |
| Sub bacia de Botafogo | 2 h | 7.0 | 0,85 | 0,508 | 0,037 | 0,756 | 0,370 | 63 | 277 |
| Micro bacia do Canal dos Bancários | 8 h | 8.0 | 0,80 | 0,440 | 0,013 | 0,786 | 0,341 | 25 | 247 |
| Sub bacia dos Rios Acari/Pavuna/Meriti | 30 min | 3.0 | 0,95 | 0,444 | 0,094 | 0,800 | 0,322 | 137 | 161 |
| Sub bacia do Rio Irajá/Canal da Penha | 30 min | 2.0 | 0,60 | 0,805 | 0,168 | 0,478 | 0,320 | 41 | 216 |
| Sub bacia do Arroio Fundo/Rio Grande | 24 h | 8.0 | 0,85 | 0,622 | 0,147 | 0,597 | 0,317 | 75 | 218 |
| Restinga da Barra | 1 h | 10.0 | 0,95 | 0,639 | 0,240 | 0,634 | 0,308 | 137 | 211 |
| Sub bacia do Rio Sarapuí | 30 min | 5.0 | 0,85 | 0,500 | 0,026 | 0,632 | 0,308 | 24 | 274 |

### Sazonal
- Combinações sub-bacia × estação × duração avaliadas: 2040; com limiares: 1000 (49%); com curva API: 968

**Tabela 4 — desempenho médio do limiar inferior por estação do ano**

| Estação | Sub-bacias | Casos | Dias EA | POD | FAR | PPV | Score | FAR<0,60 | Limiar > anual | K indiferente | Janela média (d) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verao | 35 | 350 | 776 | 0,888 | 0,642 | 0,236 | 0,075 | 34% | 81% | 20% | 5,2 |
| Outono | 32 | 320 | 506 | 0,861 | 0,595 | 0,239 | 0,079 | 51% | 72% | 35% | 4,7 |
| Inverno | 13 | 130 | 109 | 0,823 | 0,553 | 0,232 | 0,088 | 58% | 72% | 49% | 4,1 |
| Primavera | 20 | 200 | 267 | 0,844 | 0,604 | 0,201 | 0,066 | 50% | 56% | 34% | 3,2 |
| Anual (ref.) | 41 | 410 | 1658 | 0,882 | 0,622 | 0,161 | 0,047 | 39% | — | 14% | 5,7 |

**Distribuição de K — Verao** — 349 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 69 (20%)
- K sensível: 280 (80%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 6 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 34 | 12% | 130 | 37% |
| 0,70 | 16 | 6% | 42 | 12% |
| 0,75 | 15 | 5% | 22 | 6% |
| 0,80 | 26 | 9% | 35 | 10% |
| 0,85 | 100 | 36% | 33 | 9% |
| 0,90 | 44 | 16% | 43 | 12% |
| 0,95 | 45 | 16% | 44 | 13% |

- Janela antecedente escolhida: média 5,2 dias; moda 1 dia(s); nos casos com K sensível: média 6,0 dias

**Distribuição de K — Outono** — 313 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 109 (35%)
- K sensível: 204 (65%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 28 (9%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 10 | 5% | 143 | 46% |
| 0,70 | 13 | 6% | 22 | 7% |
| 0,75 | 3 | 1% | 23 | 7% |
| 0,80 | 9 | 4% | 22 | 7% |
| 0,85 | 88 | 43% | 28 | 9% |
| 0,90 | 50 | 25% | 45 | 14% |
| 0,95 | 31 | 15% | 30 | 10% |

- Janela antecedente escolhida: média 4,7 dias; moda 1 dia(s); nos casos com K sensível: média 6,2 dias

**Distribuição de K — Inverno** — 108 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 53 (49%)
- K sensível: 55 (51%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 2 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 4 | 7% | 63 | 58% |
| 0,70 | 1 | 2% | 5 | 5% |
| 0,75 | 6 | 11% | 8 | 7% |
| 0,80 | 2 | 4% | 4 | 4% |
| 0,85 | 23 | 42% | 10 | 9% |
| 0,90 | 6 | 11% | 5 | 5% |
| 0,95 | 13 | 24% | 13 | 12% |

- Janela antecedente escolhida: média 4,1 dias; moda 1 dia(s); nos casos com K sensível: média 6,2 dias

**Distribuição de K — Primavera** — 198 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 68 (34%)
- K sensível: 130 (66%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 18 (9%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 11 | 8% | 100 | 51% |
| 0,70 | 3 | 2% | 18 | 9% |
| 0,75 | 5 | 4% | 12 | 6% |
| 0,80 | 7 | 5% | 13 | 7% |
| 0,85 | 58 | 45% | 11 | 6% |
| 0,90 | 26 | 20% | 25 | 13% |
| 0,95 | 20 | 15% | 19 | 10% |

- Janela antecedente escolhida: média 3,2 dias; moda 1 dia(s); nos casos com K sensível: média 4,2 dias

- Maiores reduções de FAR no inverno vs. anual: Sub bacia do Rio das Pedras (0,746 → 0,368); Sub bacia do Canal do Cunha (0,813 → 0,445); Sub bacia de Botafogo (0,659 → 0,302); Micro bacia de Copacabana (0,786 → 0,433)
- Sub-bacias sem ajuste no inverno (mínimo de 3 EA e 3 ESA): 38 de 51

## Critério EA ≥ 4 ocorrência(s) por sub-bacia-dia

### Anual
- Sub-bacias com limiares inferior/superior: 15 (150 casos sub-bacia × duração)
- Sub-bacias com curva API ajustada: 12 (112 casos)
- Limiar inferior (tolerância), média dos casos: POD 0,804, FAR 0,369, PPV 0,112; casos com FAR < 0,60: 78%
- Sistema completo (limiares + curva API), faixa entre casos: POD 0,167–0,833, FAR 0,010–0,222, PPV 0,132–0,667

**Distribuição de K (anual)** — 112 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 25 (22%)
- K sensível: 87 (78%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 1 (1%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 7 | 8% | 45 | 40% |
| 0,70 | 6 | 7% | 8 | 7% |
| 0,75 | 9 | 10% | 5 | 4% |
| 0,80 | 9 | 10% | 9 | 8% |
| 0,85 | 20 | 23% | 9 | 8% |
| 0,90 | 19 | 22% | 19 | 17% |
| 0,95 | 17 | 20% | 17 | 15% |

- Janela antecedente escolhida: média 5,1 dias; moda 1 dia(s); nos casos com K sensível: média 6,2 dias

- Ganho do sistema completo com K otimizado vs. K = 0,85 (máximo por sub-bacia): 10 sub-bacias com ganho > 0,005; 2 sem ganho algum
  - maiores ganhos: Sub bacia de Botafogo (+0,073); Sub bacia do Rio Irajá/Canal da Penha (+0,047); Micro bacia do Canal dos Bancários (+0,047); Restinga da Barra (+0,027); Sub bacia do Canal do Mangue (+0,026)

**Tabela 3 — melhor duração por sub-bacia (ordenado pelo score do sistema completo), top 12**

| Sub-bacia | Duração | Dias API | K | POD | FAR | PPV | Score | EA | ESA |
|---|---|---|---|---|---|---|---|---|---|
| Sub bacia de Botafogo | 3 h | 1.0 | indif. (0,85) | 0,692 | 0,015 | 0,643 | 0,438 | 13 | 327 |
| Sub bacia do Canal do Cunha | 8 h | 7.0 | 0,60 | 0,763 | 0,091 | 0,569 | 0,395 | 38 | 252 |
| Sub bacia do Canal do Mangue | 2 h | 1.0 | 0,80 | 0,702 | 0,071 | 0,600 | 0,391 | 47 | 310 |
| Sub bacia da Lagoa Rodrigo de Freitas | 12 h | 2.0 | indif. (0,85) | 0,703 | 0,077 | 0,500 | 0,324 | 37 | 340 |
| Sub bacia Secundária do Rio Campinho | 30 min | 1.0 | indif. (0,85) | 0,667 | 0,010 | 0,400 | 0,264 | 3 | 293 |
| Micro bacia do Centro | 2 h | 6.0 | 0,85 | 0,667 | 0,102 | 0,400 | 0,239 | 28 | 270 |
| Sub bacia de São Conrado | 30 min | 1.0 | 0,85 | 0,667 | 0,017 | 0,364 | 0,238 | 6 | 419 |
| Restinga da Barra | 10 h | 1.0 | 0,60 | 0,321 | 0,016 | 0,643 | 0,203 | 28 | 320 |
| Sub bacia dos Rios Acari/Pavuna/Meriti | 30 min | 3.0 | 0,85 | 0,636 | 0,149 | 0,350 | 0,189 | 34 | 264 |
| Micro bacia do Canal dos Bancários | 3 h | 2.0 | 0,75 | 0,429 | 0,015 | 0,429 | 0,181 | 7 | 265 |
| Sub bacia do Arroio Fundo/Rio Grande | 1 h | 9.0 | 0,90 | 0,833 | 0,062 | 0,217 | 0,170 | 7 | 299 |
| Sub bacia do Rio Irajá/Canal da Penha | 30 min | 8.0 | 0,90 | 0,400 | 0,013 | 0,400 | 0,158 | 5 | 252 |

### Sazonal
- Combinações sub-bacia × estação × duração avaliadas: 2040; com limiares: 240 (12%); com curva API: 211

**Tabela 4 — desempenho médio do limiar inferior por estação do ano**

| Estação | Sub-bacias | Casos | Dias EA | POD | FAR | PPV | Score | FAR<0,60 | Limiar > anual | K indiferente | Janela média (d) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verao | 10 | 100 | 126 | 0,851 | 0,537 | 0,147 | 0,058 | 58% | 61% | 26% | 5,0 |
| Outono | 8 | 80 | 96 | 0,874 | 0,429 | 0,243 | 0,135 | 69% | 72% | 50% | 4,0 |
| Inverno | 1 | 10 | 12 | 0,667 | 0,160 | 0,183 | 0,104 | 100% | 100% | — | — |
| Primavera | 5 | 50 | 34 | 0,785 | 0,351 | 0,220 | 0,141 | 80% | 74% | 56% | 2,7 |
| Anual (ref.) | 15 | 150 | 268 | 0,804 | 0,369 | 0,112 | 0,057 | 78% | — | 22% | 5,1 |

**Distribuição de K — Verao** — 100 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 26 (26%)
- K sensível: 74 (74%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 2 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 6 | 8% | 38 | 38% |
| 0,70 | 5 | 7% | 8 | 8% |
| 0,75 | 4 | 5% | 4 | 4% |
| 0,80 | 2 | 3% | 5 | 5% |
| 0,85 | 28 | 38% | 17 | 17% |
| 0,90 | 10 | 14% | 9 | 9% |
| 0,95 | 19 | 26% | 19 | 19% |

- Janela antecedente escolhida: média 5,0 dias; moda 1 dia(s); nos casos com K sensível: média 6,4 dias

**Distribuição de K — Outono** — 70 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 35 (50%)
- K sensível: 35 (50%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 0 (0%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 4 | 11% | 44 | 63% |
| 0,70 | 6 | 17% | 11 | 16% |
| 0,75 | 3 | 9% | 4 | 6% |
| 0,80 | 0 | 0% | 0 | 0% |
| 0,85 | 13 | 37% | 3 | 4% |
| 0,90 | 4 | 11% | 3 | 4% |
| 0,95 | 5 | 14% | 5 | 7% |

- Janela antecedente escolhida: média 4,0 dias; moda 1 dia(s); nos casos com K sensível: média 5,9 dias

**Distribuição de K — Primavera** — 41 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 23 (56%)
- K sensível: 18 (44%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 2 (5%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 1 | 6% | 26 | 63% |
| 0,70 | 1 | 6% | 3 | 7% |
| 0,75 | 0 | 0% | 3 | 7% |
| 0,80 | 1 | 6% | 2 | 5% |
| 0,85 | 8 | 44% | 1 | 2% |
| 0,90 | 4 | 22% | 3 | 7% |
| 0,95 | 3 | 17% | 3 | 7% |

- Janela antecedente escolhida: média 2,7 dias; moda 1 dia(s); nos casos com K sensível: média 4,8 dias

- Maiores reduções de FAR no inverno vs. anual: Sub bacia da Lagoa Rodrigo de Freitas (0,612 → 0,160)
- Sub-bacias sem ajuste no inverno (mínimo de 3 EA e 3 ESA): 50 de 51

## Comparação EA ≥ 1 × EA ≥ 4

| Critério EA | Sub-bacias c/ limiares | Sub-bacias c/ curva API | Casos c/ curva | POD limiar inf. | FAR limiar inf. | K indiferente | FAR inverno | Sub-bacias inverno |
|---|---|---|---|---|---|---|---|---|
| ≥ 1 | 41 | 38 | 376 | 0,882 | 0,622 | 14% | 0,553 | 13 |
| ≥ 4 | 15 | 12 | 112 | 0,804 | 0,369 | 22% | 0,160 | 1 |
