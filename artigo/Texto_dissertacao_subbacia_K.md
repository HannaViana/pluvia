# Texto para a dissertação — análise por sub-bacia e escolha de K

Todos os números deste texto vêm de `data/processed/reproducao_subbacia/numeros_secao_4_5.md`, gerado pelos scripts de `scripts/reproducao_subbacia/` a partir dos mesmos dados brutos que reproduzem o artigo (Viana e Polifke, 2026). Os trechos estão na ordem da dissertação; substitua as seções correspondentes.

---

## [Capítulo 3] 3.6 Agregação espacial por sub-bacia hidrográfica

A precipitação foi agregada por sub-bacia hidrográfica a partir das mesmas observações pluviométricas e do mesmo banco de ocorrências usados nas análises por estação (Seções 3.2 a 3.5). Os pesos de cada estação foram obtidos pela interseção geométrica entre os polígonos de Thiessen e os polígonos das sub-bacias, sendo o peso da estação *i* proporcional à fração da área da sub-bacia coberta pelo seu polígono:

P_sb = Σ (w_i · P_i), com Σ w_i = 1

Foram excluídos o polígono correspondente a corpo d'água e três ilhas oceânicas sem denominação, o que resultou em 148 pares estação–sub-bacia distribuídos entre 51 sub-bacias. Em cada dia, os pesos foram renormalizados entre as estações com dado disponível. O mesmo procedimento foi aplicado ao total diário e às intensidades de pico nas dez durações (15 min a 24 h).

Seguindo o critério adotado por estação, foram analisados os dias em que a precipitação média ponderada da sub-bacia atingiu pelo menos 10 mm. O limiar foi aplicado ao total da sub-bacia, e não a cada pluviômetro isoladamente, para que estações secas no dia contribuam para a média areal. As ocorrências foram associadas às sub-bacias por junção espacial (ponto contido no polígono).

Para avaliar a sensibilidade dos resultados à definição de impacto, cada sub-bacia-dia foi classificado de duas formas:

- **EA ≥ 1:** Evento com Alagamento quando houve pelo menos um registro de bolsão d'água ou alagamento na sub-bacia no dia;
- **EA ≥ 4:** Evento com Alagamento quando houve pelo menos quatro registros, o mesmo critério usado na análise por estação (Seção 3.5).

Nos dois casos, os demais dias foram classificados como Evento sem Alagamento (ESA).

## [Capítulo 3] 3.7 Índice de Precipitação Antecedente (API) e o coeficiente K

O API foi calculado para cada sub-bacia-dia a partir da série diária composta completa da sub-bacia, incluindo os dias com menos de 10 mm:

API_n(t) = Σ_{i=1}^{n} K^i · P(t − i)

Aqui, P(t − i) é a precipitação média ponderada da sub-bacia no dia t − i, n é a janela antecedente (1 a 10 dias) e K é o coeficiente de decaimento. Quando faltava o dado de algum dos dias da janela, o API daquela janela não foi calculado.

O coeficiente K define por quanto tempo uma chuva continua "pesando" na condição do sistema. A Tabela X resume o significado de cada valor testado: o peso relativo da chuva de 1, 5 e 10 dias antes e a meia-vida da memória, isto é, o número de dias até que o peso de uma chuva caia à metade (ln 0,5 / ln K).

**Tabela X.** Significado hidrológico dos valores de K testados.

| K | Peso da chuva de ontem (K¹) | Peso de 5 dias antes (K⁵) | Peso de 10 dias antes (K¹⁰) | Meia-vida da memória | Interpretação |
|---|---|---|---|---|---|
| 0,60 | 0,60 | 0,08 | 0,006 | 1,4 dia | Memória muito curta: só a chuva de 1 a 2 dias antes importa |
| 0,70 | 0,70 | 0,17 | 0,03 | 1,9 dia | Memória curta |
| 0,75 | 0,75 | 0,24 | 0,06 | 2,4 dias | Memória curta a intermediária |
| 0,80 | 0,80 | 0,33 | 0,11 | 3,1 dias | Memória intermediária |
| 0,85 | 0,85 | 0,44 | 0,20 | 4,3 dias | Valor de referência (Ramos Filho et al., 2021) |
| 0,90 | 0,90 | 0,59 | 0,35 | 6,6 dias | Memória longa |
| 0,95 | 0,95 | 0,77 | 0,60 | 13,5 dias | Memória muito longa: o API se aproxima da chuva acumulada na janela |

Valores baixos de K representam sistemas que se recuperam rapidamente após a chuva, como pequenas bacias impermeabilizadas com drenagem eficiente. Valores altos representam sistemas em que o efeito da chuva persiste por vários dias, como bacias com canais e corpos d'água que permanecem cheios, maior armazenamento no solo ou influência de níveis d'água a jusante.

## [Capítulo 3] 3.8 Ajuste dos limiares API por sub-bacia e regra de escolha de K

Para cada sub-bacia e duração, os limiares superior e inferior com tolerância foram definidos como na análise por estação: percentil 99 das intensidades ESA e percentil 5 das intensidades EA. A zona intermediária, entre os dois limiares, foi dividida por uma curva exponencial I = a · e^(b · API) + c, seguindo Ramos Filho et al. (2021). Os parâmetros a, b e c foram obtidos por busca em grade: 50 valores de a, 20 valores de b entre −1 e −0,01, e 50 valores de c.

Como extensão a Ramos Filho et al. (2021), que fixam K = 0,85, K foi tratado como parâmetro de busca, com K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95}. Combinado com as janelas de 1 a 10 dias, isso dá 70 combinações (K, n) por sub-bacia e duração. Cada combinação foi avaliada pelo score = POD × PPV × (1 − FAR) na zona intermediária, em que:

- POD = VP/(VP + FN);
- PPV = VP/(VP + FP);
- FAR = FP/(FP + VN). Nesta formulação, FAR corresponde à probabilidade de falsa detecção (POFD), ou seja, a fração dos dias sem alagamento em que o alerta seria emitido.

**Empates e regra de escolha.** Com amostras pequenas, combinações diferentes de K e de janela frequentemente produzem exatamente a mesma classificação dos dias e, portanto, o mesmo score. Isso é esperado: com janela de 1 dia, por exemplo, mudar K apenas reescala o API (API₁ = K · P(t − 1)), e a curva compensa essa mudança de escala. Escolher simplesmente "o primeiro K testado" nesses casos atribuiria ao menor valor da grade (0,60) um significado físico que ele não tem. Por isso, adotou-se a seguinte regra entre as combinações que atingem o score máximo:

1. **O K mais próximo de 0,85.** Na ausência de evidência nos dados a favor de outro valor, mantém-se o valor de referência da literatura.
2. **A menor janela antecedente.** É o princípio da parcimônia: a janela mais curta que atinge o desempenho máximo.
3. **O menor K**, apenas para desempatar valores equidistantes de 0,85 (0,80 e 0,90).

Cada caso foi então classificado em três categorias:

- **K indiferente:** os sete valores de K atingem o mesmo score máximo. Os dados não permitem identificar a memória hidrológica, e adota-se K = 0,85.
- **Empate parcial:** mais de um valor de K atinge o máximo, mas não todos. Os dados restringem K a uma faixa, e escolhe-se o valor da faixa mais próximo de 0,85.
- **K único:** apenas um valor de K atinge o máximo. Somente estes casos são usados para interpretar fisicamente a memória hidrológica.

O ganho de otimizar K foi medido comparando o score do sistema completo (limiares + curva) com K ótimo e com K = 0,85.

## [Capítulo 3] 3.9 Separação sazonal dos limiares

O ajuste da Seção 3.8 foi repetido separadamente para cada estação do ano do Hemisfério Sul: verão (DJF), outono (MAM), inverno (JJA) e primavera (SON). A grade, as métricas e a regra de escolha de K foram as mesmas. Exigiram-se pelo menos 3 dias EA, 3 dias ESA e 10 dias no total por estação do ano. Abaixo desse mínimo o ajuste não foi feito, e o limiar anual é a alternativa operacional.

---

## [Capítulo 4] 4.5.1 Cobertura espacial e amostra

A Tabela Y mostra como as ocorrências do banco do COR-Rio chegam à análise por sub-bacia. Dos 4.683 registros de bolsão d'água, alagamento e enchente, os mesmos do artigo de base, 4.350 possuíam coordenadas válidas e 4.329 situavam-se em sub-bacias com cobertura pluviométrica. Desses, 3.195 (73,8%) ocorreram em sub-bacia-dias com chuva média de pelo menos 10 mm e entraram na análise. Os outros 1.134 (26,2%) ocorreram em dias em que a chuva média da sub-bacia ficou abaixo de 10 mm ou sem dado.

Essa fração não aparece nem como acerto nem como alarme perdido. Ela sugere que parte dos alagamentos está associada a chuvas muito localizadas, não captadas pela média areal, ou a fatores não pluviométricos, como obstrução da drenagem e maré.

**Tabela Y.** Fluxo das ocorrências na análise por sub-bacia.

| Etapa | N |
|---|---|
| Banco bruto COR-Rio | 87.620 |
| Bolsão d'água, alagamento, enchente e combinados | 4.683 |
| … com coordenadas válidas | 4.350 |
| … dentro de sub-bacias com cobertura pluviométrica | 4.329 |
| … em sub-bacia-dias com chuva ≥ 10 mm (incluídas) | 3.195 |
| … em sub-bacia-dias com chuva < 10 mm ou sem dado (não incluídas) | 1.134 |
| Sub-bacia-dias com chuva ≥ 10 mm | 16.322 |
| … EA pelo critério ≥ 1 ocorrência | 1.395 |
| … EA pelo critério ≥ 4 ocorrências | 235 |

As 51 sub-bacias tiveram ao menos um dia avaliado. Exemplificando a ponderação, a Micro Bacia do Galeão é atendida pelas estações 18 (80,5% do peso) e 21 (19,5%). Sub-bacias insulares ou de orla com poucos registros, como a Ilha de Paquetá, não atingiram a amostra mínima para o ajuste.

## [Capítulo 4] 4.5.2 Desempenho dos limiares API e o papel de K

**Critério EA ≥ 1.** Os limiares superior e inferior puderam ser definidos para 39 sub-bacias (390 combinações sub-bacia × duração), e a curva API para 37 (370 combinações). No limiar inferior, a média entre as combinações foi POD = 0,888, FAR = 0,731 e PPV = 0,123, e apenas 17% das combinações tiveram FAR inferior a 0,60. Esses valores refletem o desbalanceamento entre dias ESA e EA (cerca de 11:1).

O sistema completo, que soma a curva API à zona intermediária, reduz fortemente os alarmes falsos: entre as combinações, o POD variou de 0,053 a 0,889, a FAR de 0,010 a 0,460 e o PPV de 0,015 a 0,769. A Tabela 3 apresenta, para cada sub-bacia, a duração de melhor desempenho. As sub-bacias da área central e da bacia da Baía de Guanabara apresentaram os maiores scores: Micro Bacia do Centro (0,404), Acari/Pavuna/Meriti (0,328), Canal do Mangue (0,308) e Canal do Cunha (0,303).

**Tabela 3.** Sub-bacias com melhor desempenho do sistema completo (critério EA ≥ 1; melhor duração de cada sub-bacia).

| Sub-bacia | Duração | Janela (dias) | K | POD | FAR | PPV | Score | EA | ESA |
|---|---|---|---|---|---|---|---|---|---|
| Micro bacia do Centro | 2 h | 10 | 0,95 | 0,675 | 0,162 | 0,714 | 0,404 | 128 | 220 |
| Rios Acari/Pavuna/Meriti | 15 min | 10 | 0,95 | 0,568 | 0,176 | 0,701 | 0,328 | 135 | 192 |
| Canal do Mangue | 6 h | 10 | 0,90 | 0,600 | 0,181 | 0,627 | 0,308 | 117 | 236 |
| Canal do Cunha | 1 h | 10 | 0,80 | 0,585 | 0,189 | 0,637 | 0,303 | 126 | 226 |
| Arroio Fundo/Rio Grande | 6 h | 10 | 0,95 | 0,615 | 0,143 | 0,563 | 0,297 | 66 | 226 |
| Restinga da Barra | 24 h | 1 | 0,85 | 0,670 | 0,269 | 0,580 | 0,284 | 97 | 175 |
| Lagoa Rodrigo de Freitas | 24 h | 1 | 0,85 | 0,565 | 0,247 | 0,500 | 0,213 | 108 | 247 |
| Botafogo | 6 h | 7 | 0,85 | 0,421 | 0,091 | 0,533 | 0,204 | 59 | 238 |
| Copacabana | 3 h | 6 | 0,85 | 0,625 | 0,128 | 0,361 | 0,197 | 50 | 422 |
| Rio das Pedras | 8 h | 7 | 0,85 | 0,559 | 0,137 | 0,352 | 0,170 | 34 | 265 |
| Rio Irajá/Canal da Penha | 1 h | 1 | 0,75 | 0,571 | 0,105 | 0,320 | 0,164 | 28 | 324 |
| Rio da Cachoeira | 24 h | 8 | 0,70 | 0,558 | 0,184 | 0,353 | 0,161 | 44 | 250 |

*POD, FAR e PPV do sistema completo (limiares com tolerância + curva API). FAR = FP/(FP + VN).*

A Figura 18 mostra, para a Micro Bacia do Centro, as quatro zonas de alerta nas dez durações, com a curva API que divide a zona intermediária e a janela e o K escolhidos em cada duração. A Figura 19 apresenta os limiares de intensidade-duração da mesma sub-bacia, sem e com tolerância. As figuras equivalentes de todas as sub-bacias encontram-se no Apêndice A.

> **[INSERIR FIGURA 18]** `results/figuras_dissertacao/ea1/Figura_18_zonas_alerta_API_anual.png`

> **[INSERIR FIGURA 19]** `results/figuras_dissertacao/ea1/Figura_19_limiares_ID_anual.png`

**O papel de K.** Das 370 combinações com curva ajustada:

- em 56 (15%), os sete valores de K produziram exatamente o mesmo score (K indiferente);
- em 112 (30%), houve empate parcial;
- em 202 (55%), um único valor de K foi o melhor.

Nos casos de K único, predominaram valores altos: K = 0,95 em 36% e K ≥ 0,90 em 50%. Valores baixos (K ≤ 0,75) foram ótimos em 33%, e o valor de referência 0,85 em 11%. A janela antecedente média nesses casos foi de 6,9 dias.

As sub-bacias de melhor desempenho (Centro, Acari/Pavuna/Meriti, Canal do Mangue e Arroio Fundo/Rio Grande) combinaram K = 0,90–0,95 com janela de 10 dias. Ou seja, nelas o limiar crítico de intensidade é modulado pela chuva acumulada ao longo de cerca de dez dias, e não apenas pela chuva da véspera. Essas sub-bacias drenam para canais de macrodrenagem que desembocam na Baía de Guanabara, onde o nível elevado de canais e da baía após períodos chuvosos pode reduzir a capacidade de escoamento por vários dias.

Uma interpretação alternativa, não excludente, é que K alto e janela longa capturem a persistência de regimes chuvosos, como episódios de ZCAS, mais do que o armazenamento físico de água. Como não há dados de nível de canais nem de maré, esses mecanismos permanecem hipóteses.

O ganho de otimizar K foi pequeno. Em 30 sub-bacias, o melhor score com K ótimo superou o obtido com K = 0,85 em mais de 0,005, mas os maiores ganhos ficaram entre +0,02 e +0,04: Galeão (+0,041), Prata do Mendanha (+0,039), Cocotá/Pitangueiras (+0,025), Rio Ramos (+0,023) e Canal do Cunha (+0,022). Na Micro Bacia do Centro, o score passou de 0,399 com K = 0,85 para 0,404 com K = 0,95.

Assim, do ponto de vista operacional, K = 0,85 é uma escolha adequada para a maior parte das sub-bacias. A otimização de K tem valor sobretudo diagnóstico: indica onde a memória hidrológica é longa e onde a chuva antecedente não discrimina os dias com alagamento.

**Critério EA ≥ 4.** Exigir pelo menos quatro ocorrências no dia, como na análise por estação, reduz a amostra a 235 dias EA. Com isso, os limiares só puderam ser definidos para 15 sub-bacias, e a curva API para 11.

O limiar inferior passa a ter FAR menor (0,600, com 53% das combinações abaixo de 0,60) e POD um pouco menor (0,789). O PPV cai para 0,064, porque os dias com alagamento múltiplo são raros. No sistema completo, a FAR fica entre 0,009 e 0,239 e o POD entre 0,121 e 0,833. As sub-bacias de melhor desempenho são as mesmas do critério EA ≥ 1: Canal do Cunha (0,240), Canal do Mangue (0,206), Acari/Pavuna/Meriti (0,203) e Micro Bacia do Centro (0,147). Nos casos de K único, novamente predominam valores altos (K ≥ 0,90 em 60%).

O critério mais rígido identifica eventos mais severos com menos alarmes falsos, mas sacrifica a cobertura espacial. Por isso, o critério EA ≥ 1 foi adotado como referência para a análise por sub-bacia.

**Tabela Z.** Comparação entre os critérios de classificação EA.

| Critério | Dias EA | Sub-bacias com limiares | Sub-bacias com curva API | POD (limiar inferior) | FAR (limiar inferior) | Sub-bacias com ajuste no inverno |
|---|---|---|---|---|---|---|
| EA ≥ 1 | 1.395 | 39 | 37 | 0,888 | 0,731 | 11 |
| EA ≥ 4 | 235 | 15 | 11 | 0,789 | 0,600 | 0 |

## [Capítulo 4] 4.5.3 Análise sazonal dos limiares

Com o critério EA ≥ 1, das 2.040 combinações sub-bacia × estação do ano × duração, 949 (47%) atingiram a amostra mínima para os limiares e 929 para a curva API. Os 1.395 dias EA distribuem-se em 655 no verão (47,0%), 444 no outono (31,8%), 224 na primavera (16,1%) e apenas 72 no inverno (5,2%), padrão consistente com o regime pluviométrico do município (Seção 2.3) e com a sazonalidade das ocorrências (Seção 4.2).

**Tabela 4.** Desempenho médio do limiar inferior por estação do ano (critério EA ≥ 1; média sobre sub-bacias e durações).

| Estação | Sub-bacias | Dias EA | POD | FAR | PPV | Score | FAR < 0,60 | Limiar acima do anual | K indiferente | Janela média (dias) |
|---|---|---|---|---|---|---|---|---|---|---|
| Verão | 34 | 655 | 0,882 | 0,752 | 0,177 | 0,037 | 14% | 77% | 19% | 4,9 |
| Outono | 30 | 444 | 0,845 | 0,747 | 0,180 | 0,030 | 20% | 73% | 29% | 4,4 |
| Inverno | 11 | 72 | 0,789 | 0,593 | 0,230 | 0,098 | 51% | 75% | 73% | 2,6 |
| Primavera | 20 | 224 | 0,816 | 0,696 | 0,150 | 0,036 | 30% | 60% | 50% | 2,6 |
| Anual (ref.) | 39 | 1.395 | 0,888 | 0,731 | 0,123 | 0,023 | 17% | — | 15% | 4,9 |

O inverno produziu o maior ganho de especificidade (Figura 20a). A FAR média caiu de 0,731 no ajuste anual para 0,593, e 51% das combinações tiveram FAR inferior a 0,60, contra 17% no ajuste anual. O score médio subiu de 0,023 para 0,098. O custo foi uma redução do POD (de 0,888 para 0,789). Portanto, a separação sazonal melhora a precisão dos alertas no período seco, mas não sem perda de sensibilidade.

As maiores reduções de FAR no inverno ocorreram no Rio das Pedras (de 0,761 para 0,077), na Micro Bacia do Centro (de 0,746 para 0,442), no Canal do Cunha (de 0,852 para 0,581) e na Lagoa Rodrigo de Freitas (de 0,930 para 0,684).

Na maioria das combinações, o limiar inferior sazonal ficou acima do anual: 77% no verão, 73% no outono, 75% no inverno e 60% na primavera (Figura 20b). Isso ocorre porque o limiar anual é definido pelo percentil 5 das intensidades EA de todo o ano e, portanto, é puxado para baixo pelos eventos mais fracos de qualquer estação. Ao separar as estações, cada limiar se ajusta à distribuição de intensidades dos seus próprios dias com alagamento.

> **[INSERIR FIGURA 20]** `results/figuras_dissertacao/ea1/Figura_20_resumo_sazonal.png`

**K por estação.** A proporção de casos em que K é indiferente cresce à medida que a amostra diminui: 19% no verão, 29% no outono, 50% na primavera e 73% no inverno (Figura 20c). No inverno, com apenas 72 dias EA distribuídos em 11 sub-bacias, a chuva antecedente não discrimina os dias com e sem alagamento na grande maioria dos casos, e a janela escolhida é curta (média de 2,6 dias). Não é possível afirmar que a memória hidrológica no inverno seja curta: os dados simplesmente não permitem identificá-la.

Nas estações em que K pôde ser identificado (casos de K único), predominaram valores altos: K ≥ 0,90 em 59% dos casos no verão, 68% no outono e 72% na primavera, com janelas médias de 5 a 7 dias. A memória antecedente longa é mais evidente no verão, a estação com maior amostra.

As Figuras 21 e 22 ilustram esses resultados na Micro Bacia do Centro. Nos limiares de intensidade-duração (Figura 21), os limiares inferiores sazonais ficam acima do anual no verão e no inverno e abaixo dele na primavera. Nas zonas de alerta sazonais (Figura 22), o verão combina janelas de 8 a 10 dias com K entre 0,80 e 0,90 nas quatro durações mostradas, enquanto no inverno, com apenas 7 dias EA, o K é indiferente e a janela escolhida é de 1 dia em todas elas.

> **[INSERIR FIGURA 21]** `results/figuras_dissertacao/ea1/Figura_21_limiares_ID_sazonais.png`

> **[INSERIR FIGURA 22]** `results/figuras_dissertacao/ea1/Figura_22_zonas_alerta_API_sazonais.png`

A principal limitação da abordagem sazonal é a cobertura reduzida no inverno: 40 das 51 sub-bacias não atingem o mínimo de 3 dias EA nessa estação, e com o critério EA ≥ 4 nenhuma sub-bacia o atinge. Para essas sub-bacias, recomenda-se o limiar anual como alternativa operacional.

## [Capítulo 4] Parágrafo sobre limitações da Seção 4.5

Os limiares por sub-bacia foram ajustados e avaliados com os mesmos dados (avaliação dentro da amostra). Com 70 combinações de K e janela, e 50.000 combinações de (a, b, c) para cada uma, o desempenho reportado tende a ser otimista, especialmente nas sub-bacias e estações com poucos dias EA. A validação independente, por exemplo ajustando em 2015–2021 e avaliando em 2022–2024, é necessária antes do uso operacional.

Além disso, 26% das ocorrências situadas em sub-bacias ocorreram em dias com chuva média inferior a 10 mm e não participam da avaliação. Assim, o POD reportado refere-se apenas aos dias com chuva significativa na média da sub-bacia.

---

## Trechos para Resumo / Abstract e Conclusões

**Resumo (substituir a frase sobre K e a sazonalidade):**
> A busca do coeficiente de decaimento K mostrou que, quando a chuva antecedente discrimina os dias com alagamento, predominam memórias longas (K ≥ 0,90 em 50% dos casos, com janelas de 7 a 10 dias nas sub-bacias centrais), mas o ganho em relação ao valor de referência K = 0,85 é pequeno. A separação sazonal reduziu a FAR média do limiar inferior no inverno de 0,731 para 0,593, ao custo de menor POD, em uma estação na qual a chuva antecedente não discriminou os eventos em 73% dos casos.

**Abstract:**
> Optimizing the decay coefficient K showed that, where antecedent rainfall discriminates flood days, long memories prevail (K ≥ 0.90 in 50% of cases, with 7–10-day windows in central sub-basins), although the gain over the reference K = 0.85 is small. Seasonal stratification reduced the mean winter lower-threshold FAR from 0.731 to 0.593, at the cost of lower POD, in a season in which antecedent rainfall did not discriminate events in 73% of cases.

**Conclusões (substituir o parágrafo da extensão por sub-bacia):**
> A extensão por sub-bacia, contribuição própria desta dissertação, enfrenta a limitação da associação de cada ocorrência a um único pluviômetro. Com 37 sub-bacias ajustadas (critério EA ≥ 1), as de melhor desempenho situam-se na área central e na bacia da Baía de Guanabara (Micro Bacia do Centro, score 0,404; Acari/Pavuna/Meriti, 0,328; Canal do Mangue, 0,308). Nelas, o limiar crítico é modulado pela chuva acumulada em cerca de dez dias (K = 0,90–0,95). Em 15% dos casos o valor de K é indiferente, e o ganho da otimização sobre K = 0,85 é de no máximo 0,04 no score, o que torna K = 0,85 uma escolha operacional adequada e confere à otimização um papel principalmente diagnóstico. Exigir quatro ocorrências por dia, como na análise por estação, reduz a FAR, mas restringe o ajuste a 15 sub-bacias. A separação sazonal reduziu a FAR no inverno (0,731 → 0,593), com perda de POD e cobertura insuficiente em 40 das 51 sub-bacias. Os limiares ainda não foram validados de forma independente.

**Hipóteses (Seção 1.3): o que os resultados indicam**
- **H2 (heterogeneidade da memória):** parcialmente confirmada. A memória varia entre sub-bacias, mas no sentido oposto ao formulado: as sub-bacias centrais e densamente urbanizadas, que drenam para a Baía, mostraram memória longa (K alto), e não decaimento acelerado. Sugere-se reformular a hipótese ou discutir explicitamente o resultado contrário.
- **H3 (sazonalidade):** parcialmente confirmada. A FAR cai no inverno, mas com redução do POD (0,888 → 0,789), e não "sem comprometer o POD".
