# Números da Seção 4.5 — reprodução por sub-bacia

Gerado por `scripts/reproducao_subbacia/03_resumo_numeros.py`. Não editar à mão.

## Fluxo das ocorrências e cobertura

| etapa | n |
|---|---|
| Banco bruto COR-Rio | 87.620 |
| Tipos de inundação (bolsão, alagamento, enchente, combinados) | 4.683 |
| ... com coordenadas válidas | 4.350 |
| ... dentro de sub-bacias com cobertura pluviométrica | 4.329 |
| ... em sub-bacia-dias com chuva >= 10 mm (entram na análise) | 3.195 |
| ... em sub-bacia-dias com chuva < 10 mm ou sem dado (descartadas) | 1.134 |
| Sub-bacia-dias com chuva >= 10 mm | 16.322 |
| ... EA com >= 1 ocorrência | 1.395 |
| ... EA com >= 4 ocorrências | 235 |
| Sub-bacias com pelo menos 1 dia avaliado | 51 |

- Pares estação–sub-bacia: 148, em 51 sub-bacias

## Critério EA ≥ 1 ocorrência(s) por sub-bacia-dia

### Anual
- Sub-bacias com limiares inferior/superior: 39 (390 casos sub-bacia × duração)
- Sub-bacias com curva API ajustada: 37 (370 casos)
- Limiar inferior (tolerância), média dos casos: POD 0,888, FAR 0,731, PPV 0,123; casos com FAR < 0,60: 17%
- Sistema completo (limiares + curva API), faixa entre casos: POD 0,053–0,889, FAR 0,010–0,460, PPV 0,015–0,769

**Distribuição de K (anual)** — 370 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 56 (15%)
- K sensível: 314 (85%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 0 (0%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 27 | 9% | 123 | 33% |
| 0,70 | 17 | 5% | 31 | 8% |
| 0,75 | 34 | 11% | 38 | 10% |
| 0,80 | 31 | 10% | 30 | 8% |
| 0,85 | 88 | 28% | 33 | 9% |
| 0,90 | 43 | 14% | 42 | 11% |
| 0,95 | 74 | 24% | 73 | 20% |

- Janela antecedente escolhida: média 4,9 dias; moda 1 dia(s); nos casos com K sensível: média 5,6 dias

- Ganho do sistema completo com K otimizado vs. K = 0,85 (máximo por sub-bacia): 30 sub-bacias com ganho > 0,005; 2 sem ganho algum
  - maiores ganhos: Micro bacia do Galeão (+0,041); Sub bacia Secundária do Rio da Prata do Mendanha (+0,039); Micro bacia de Cocotá/Pitangueiras/Zumbi/Ribeira (+0,025); Sub bacia do Rio Ramos (+0,023); Sub bacia do Canal do Cunha (+0,022)

**Tabela 3 — melhor duração por sub-bacia (ordenado pelo score do sistema completo), top 12**

| Sub-bacia | Duração | Dias API | K | POD | FAR | PPV | Score | EA | ESA |
|---|---|---|---|---|---|---|---|---|---|
| Micro bacia do Centro | 2 h | 10.0 | 0,95 | 0,675 | 0,162 | 0,714 | 0,404 | 128 | 220 |
| Sub bacia dos Rios Acari/Pavuna/Meriti | 15 min | 10.0 | 0,95 | 0,568 | 0,176 | 0,701 | 0,328 | 135 | 192 |
| Sub bacia do Canal do Mangue | 6 h | 10.0 | 0,90 | 0,600 | 0,181 | 0,627 | 0,308 | 117 | 236 |
| Sub bacia do Canal do Cunha | 1 h | 10.0 | 0,80 | 0,585 | 0,189 | 0,637 | 0,303 | 126 | 226 |
| Sub bacia do Arroio Fundo/Rio Grande | 6 h | 10.0 | 0,95 | 0,615 | 0,143 | 0,563 | 0,297 | 66 | 226 |
| Restinga da Barra | 24 h | 1.0 | 0,85 | 0,670 | 0,269 | 0,580 | 0,284 | 97 | 175 |
| Sub bacia da Lagoa Rodrigo de Freitas | 24 h | 1.0 | 0,85 | 0,565 | 0,247 | 0,500 | 0,213 | 108 | 247 |
| Sub bacia de Botafogo | 6 h | 7.0 | 0,85 | 0,421 | 0,091 | 0,533 | 0,204 | 59 | 238 |
| Micro bacia de Copacabana | 3 h | 6.0 | 0,85 | 0,625 | 0,128 | 0,361 | 0,197 | 50 | 422 |
| Sub bacia do Rio das Pedras | 8 h | 7.0 | 0,85 | 0,559 | 0,137 | 0,352 | 0,170 | 34 | 265 |
| Sub bacia do Rio Irajá/Canal da Penha | 1 h | 1.0 | 0,75 | 0,571 | 0,105 | 0,320 | 0,164 | 28 | 324 |
| Sub bacia do Rio da Cachoeira | 24 h | 8.0 | 0,70 | 0,558 | 0,184 | 0,353 | 0,161 | 44 | 250 |

### Sazonal
- Combinações sub-bacia × estação × duração avaliadas: 2040; com limiares: 949 (47%); com curva API: 929

**Tabela 4 — desempenho médio do limiar inferior por estação do ano**

| Estação | Sub-bacias | Casos | Dias EA | POD | FAR | PPV | Score | FAR<0,60 | Limiar > anual | K indiferente | Janela média (d) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verao | 34 | 340 | 655 | 0,882 | 0,752 | 0,177 | 0,037 | 14% | 77% | 19% | 4,9 |
| Outono | 30 | 300 | 444 | 0,845 | 0,747 | 0,180 | 0,030 | 20% | 73% | 29% | 4,4 |
| Inverno | 11 | 110 | 72 | 0,789 | 0,593 | 0,230 | 0,098 | 51% | 75% | 73% | 2,6 |
| Primavera | 20 | 199 | 224 | 0,816 | 0,696 | 0,150 | 0,036 | 30% | 60% | 50% | 2,6 |
| Anual (ref.) | 39 | 390 | 1395 | 0,888 | 0,731 | 0,123 | 0,023 | 17% | — | 15% | 4,9 |

**Distribuição de K — Verao** — 340 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 66 (19%)
- K sensível: 274 (81%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 1 (0%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 22 | 8% | 125 | 37% |
| 0,70 | 11 | 4% | 27 | 8% |
| 0,75 | 18 | 7% | 26 | 8% |
| 0,80 | 25 | 9% | 32 | 9% |
| 0,85 | 86 | 31% | 23 | 7% |
| 0,90 | 47 | 17% | 44 | 13% |
| 0,95 | 65 | 24% | 63 | 19% |

- Janela antecedente escolhida: média 4,9 dias; moda 1 dia(s); nos casos com K sensível: média 5,8 dias

**Distribuição de K — Outono** — 300 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 86 (29%)
- K sensível: 214 (71%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 5 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 8 | 4% | 131 | 44% |
| 0,70 | 11 | 5% | 32 | 11% |
| 0,75 | 7 | 3% | 22 | 7% |
| 0,80 | 22 | 10% | 24 | 8% |
| 0,85 | 95 | 44% | 23 | 8% |
| 0,90 | 27 | 13% | 25 | 8% |
| 0,95 | 44 | 21% | 43 | 14% |

- Janela antecedente escolhida: média 4,4 dias; moda 1 dia(s); nos casos com K sensível: média 5,2 dias

**Distribuição de K — Inverno** — 99 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 72 (73%)
- K sensível: 27 (27%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 16 (16%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 6 | 22% | 85 | 86% |
| 0,70 | 2 | 7% | 5 | 5% |
| 0,75 | 5 | 19% | 0 | 0% |
| 0,80 | 4 | 15% | 1 | 1% |
| 0,85 | 5 | 19% | 3 | 3% |
| 0,90 | 2 | 7% | 2 | 2% |
| 0,95 | 3 | 11% | 3 | 3% |

- Janela antecedente escolhida: média 2,6 dias; moda 1 dia(s); nos casos com K sensível: média 5,4 dias

**Distribuição de K — Primavera** — 190 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 95 (50%)
- K sensível: 95 (50%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 10 (5%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 4 | 4% | 110 | 58% |
| 0,70 | 6 | 6% | 12 | 6% |
| 0,75 | 2 | 2% | 6 | 3% |
| 0,80 | 3 | 3% | 9 | 5% |
| 0,85 | 31 | 33% | 8 | 4% |
| 0,90 | 19 | 20% | 18 | 9% |
| 0,95 | 30 | 32% | 27 | 14% |

- Janela antecedente escolhida: média 2,6 dias; moda 1 dia(s); nos casos com K sensível: média 4,0 dias

- Maiores reduções de FAR no inverno vs. anual: Sub bacia do Rio das Pedras (0,761 → 0,077); Micro bacia do Centro (0,746 → 0,442); Sub bacia do Canal do Cunha (0,852 → 0,581); Sub bacia da Lagoa Rodrigo de Freitas (0,930 → 0,684)
- Sub-bacias sem ajuste no inverno (mínimo de 3 EA e 3 ESA): 40 de 51

## Critério EA ≥ 4 ocorrência(s) por sub-bacia-dia

### Anual
- Sub-bacias com limiares inferior/superior: 15 (150 casos sub-bacia × duração)
- Sub-bacias com curva API ajustada: 11 (110 casos)
- Limiar inferior (tolerância), média dos casos: POD 0,789, FAR 0,600, PPV 0,064; casos com FAR < 0,60: 53%
- Sistema completo (limiares + curva API), faixa entre casos: POD 0,121–0,833, FAR 0,009–0,239, PPV 0,050–0,571

**Distribuição de K (anual)** — 110 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 20 (18%)
- K sensível: 90 (82%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 2 (2%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 6 | 7% | 37 | 34% |
| 0,70 | 7 | 8% | 14 | 13% |
| 0,75 | 13 | 14% | 7 | 6% |
| 0,80 | 7 | 8% | 7 | 6% |
| 0,85 | 15 | 17% | 7 | 6% |
| 0,90 | 16 | 18% | 13 | 12% |
| 0,95 | 26 | 29% | 25 | 23% |

- Janela antecedente escolhida: média 5,0 dias; moda 1 dia(s); nos casos com K sensível: média 5,7 dias

- Ganho do sistema completo com K otimizado vs. K = 0,85 (máximo por sub-bacia): 10 sub-bacias com ganho > 0,005; 0 sem ganho algum
  - maiores ganhos: Sub bacia do Canal do Cunha (+0,029); Restinga da Barra (+0,015); Sub bacia da Lagoa Rodrigo de Freitas (+0,015); Micro bacia do Canal dos Bancários (+0,009); Sub bacia de São Conrado (+0,009)

**Tabela 3 — melhor duração por sub-bacia (ordenado pelo score do sistema completo), top 12**

| Sub-bacia | Duração | Dias API | K | POD | FAR | PPV | Score | EA | ESA |
|---|---|---|---|---|---|---|---|---|---|
| Sub bacia do Canal do Cunha | 15 min | 10.0 | 0,80 | 0,543 | 0,069 | 0,475 | 0,240 | 35 | 317 |
| Sub bacia de São Conrado | 1 h | 1.0 | indif. (0,85) | 0,500 | 0,013 | 0,429 | 0,212 | 6 | 317 |
| Sub bacia do Canal do Mangue | 8 h | 7.0 | 0,85 | 0,632 | 0,132 | 0,375 | 0,206 | 40 | 313 |
| Sub bacia dos Rios Acari/Pavuna/Meriti | 8 h | 8.0 | 0,85 | 0,667 | 0,130 | 0,351 | 0,203 | 31 | 296 |
| Micro bacia do Centro | 2 h | 6.0 | 0,90 | 0,720 | 0,175 | 0,247 | 0,147 | 26 | 322 |
| Restinga da Barra | 6 h | 1.0 | 0,70 | 0,650 | 0,144 | 0,255 | 0,142 | 20 | 263 |
| Sub bacia da Lagoa Rodrigo de Freitas | 30 min | 2.0 | 0,75 | 0,212 | 0,021 | 0,500 | 0,104 | 33 | 340 |
| Sub bacia do Arroio Fundo/Rio Grande | 2 h | 5.0 | 0,80 | 0,833 | 0,110 | 0,139 | 0,103 | 7 | 285 |
| Sub bacia de Botafogo | 6 h | 2.0 | 0,75 | 0,692 | 0,188 | 0,145 | 0,082 | 13 | 284 |
| Micro bacia do Canal dos Bancários | 8 h | 3.0 | 0,90 | 0,833 | 0,140 | 0,111 | 0,080 | 6 | 289 |
| Sub bacia do Rio Irajá/Canal da Penha | 30 min | 9.0 | 0,95 | 0,750 | 0,080 | 0,100 | 0,069 | 4 | 348 |

### Sazonal
- Combinações sub-bacia × estação × duração avaliadas: 2040; com limiares: 240 (12%); com curva API: 225

**Tabela 4 — desempenho médio do limiar inferior por estação do ano**

| Estação | Sub-bacias | Casos | Dias EA | POD | FAR | PPV | Score | FAR<0,60 | Limiar > anual | K indiferente | Janela média (d) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verao | 11 | 110 | 109 | 0,826 | 0,576 | 0,110 | 0,039 | 53% | 75% | 7% | 5,7 |
| Outono | 8 | 80 | 87 | 0,876 | 0,557 | 0,210 | 0,108 | 49% | 81% | 64% | 1,7 |
| Inverno | 0 | 0 | 8 | — | — | — | — | — | — | — | — |
| Primavera | 5 | 50 | 31 | 0,758 | 0,466 | 0,130 | 0,069 | 60% | 66% | 60% | 2,1 |
| Anual (ref.) | 15 | 150 | 235 | 0,789 | 0,600 | 0,064 | 0,022 | 53% | — | 18% | 5,0 |

**Distribuição de K — Verao** — 110 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 8 (7%)
- K sensível: 102 (93%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 0 (0%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 4 | 4% | 15 | 14% |
| 0,70 | 1 | 1% | 16 | 15% |
| 0,75 | 5 | 5% | 12 | 11% |
| 0,80 | 6 | 6% | 11 | 10% |
| 0,85 | 36 | 35% | 7 | 6% |
| 0,90 | 28 | 27% | 27 | 25% |
| 0,95 | 22 | 22% | 22 | 20% |

- Janela antecedente escolhida: média 5,7 dias; moda 7 dia(s); nos casos com K sensível: média 5,9 dias

**Distribuição de K — Outono** — 70 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 45 (64%)
- K sensível: 25 (36%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 1 (1%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 0 | 0% | 54 | 77% |
| 0,70 | 0 | 0% | 5 | 7% |
| 0,75 | 2 | 8% | 4 | 6% |
| 0,80 | 5 | 20% | 4 | 6% |
| 0,85 | 12 | 48% | 0 | 0% |
| 0,90 | 5 | 20% | 2 | 3% |
| 0,95 | 1 | 4% | 1 | 1% |

- Janela antecedente escolhida: média 1,7 dias; moda 1 dia(s); nos casos com K sensível: média 2,8 dias

**Distribuição de K — Primavera** — 45 casos com curva ajustada
- K indiferente (os 7 valores de K empatam no score máximo): 27 (60%)
- K sensível: 18 (40%)
- Janela indiferente (todas as janelas empatam com o K escolhido): 6 (13%)
| K | casos sensíveis (regra nova) | % sensíveis | todos os casos (regra antiga) | % (regra antiga) |
|---|---|---|---|---|
| 0,60 | 0 | 0% | 33 | 73% |
| 0,70 | 1 | 6% | 1 | 2% |
| 0,75 | 1 | 6% | 1 | 2% |
| 0,80 | 3 | 17% | 2 | 4% |
| 0,85 | 5 | 28% | 1 | 2% |
| 0,90 | 6 | 33% | 5 | 11% |
| 0,95 | 2 | 11% | 2 | 4% |

- Janela antecedente escolhida: média 2,1 dias; moda 1 dia(s); nos casos com K sensível: média 3,7 dias

- Sub-bacias sem ajuste no inverno (mínimo de 3 EA e 3 ESA): 51 de 51

## Comparação EA ≥ 1 × EA ≥ 4

| Critério EA | Sub-bacias c/ limiares | Sub-bacias c/ curva API | Casos c/ curva | POD limiar inf. | FAR limiar inf. | K indiferente | FAR inverno | Sub-bacias inverno |
|---|---|---|---|---|---|---|---|---|
| ≥ 1 | 39 | 37 | 370 | 0,888 | 0,731 | 15% | 0,593 | 11 |
| ≥ 4 | 15 | 11 | 110 | 0,789 | 0,600 | 18% | — | 0 |
