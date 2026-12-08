# 4 RESULTADOS E DISCUSSÃO

Este capítulo apresenta e discute os resultados em cinco etapas. Primeiro, caracteriza-se o banco de ocorrências do COR-Rio quanto à tipologia, à duração, à distribuição temporal e à distribuição espacial (Seções 4.1 a 4.3). Em seguida, avalia-se a representatividade da rede de pluviômetros do Alerta Rio para o pareamento chuva-impacto (Seção 4.4). Depois, são derivados e discutidos os limiares de intensidade-duração e de precipitação antecedente, na escala da estação pluviométrica (Seção 4.5) e na escala da sub-bacia hidrográfica, com otimização do coeficiente de decaimento K (Seção 4.6) e separação sazonal (Seção 4.7). Por fim, examinam-se os controles topográficos sobre a severidade das ocorrências (Seção 4.8) e sintetizam-se os resultados frente aos objetivos da pesquisa (Seção 4.9).

Duas definições do banco de dados orientam a leitura. A caracterização descritiva (Seções 4.1 a 4.4) usa os 4.868 registros de acúmulo de água do COR-Rio entre 10 de abril de 2015 e 26 de março de 2024, classificados em Tipo I (lâmina d'água), Tipo II (bolsão d'água em via) e Tipo III (alagamento). As análises de limiares e de topografia (Seções 4.5 a 4.8) usam um subconjunto mais restrito, que exclui as lâminas d'água, mantém os bolsões como Tipo II e agrupa alagamentos e enchentes como Tipo III. Esse subconjunto tem 4.346 registros associados espacialmente aos polígonos de Thiessen (3.922 Tipo II e 428 Tipo III). Como a unidade de análise e o critério de evento (EA) diferem entre as escalas, os resultados por estação e por sub-bacia não são diretamente comparáveis entre si (Seções 4.5 e 4.6).

## 4.1 Caracterização geral das ocorrências

Os bolsões d'água em via (Tipo II) respondem por 4.217 dos 4.868 registros (86,6%). Os alagamentos (Tipo III) somam 466 registros (9,6%) e as lâminas d'água (Tipo I), 185 (3,8%) (Figura 3). O banco operacional do COR-Rio registra, portanto, majoritariamente acúmulos recorrentes de água que prejudicam a mobilidade, e não inundações de grande escala. Essa predominância é coerente com o protocolo de resposta do órgão, em que o bolsão deve ser drenado naturalmente pelo sistema pluvial e a empresa de limpeza urbana só é acionada quando a drenagem natural é insatisfatória, em geral por bocas de lobo obstruídas ou elementos de condução sobrecarregados.

![Distribuição dos tipos de ocorrência](artigo/figures/Figure_02_occurrence_types.png)

*Figura 3. Distribuição dos tipos de ocorrência (N = 4.868).*

Essa atribuição à capacidade de drenagem exige cautela. Diversos pontos quentes de Tipo II (Seção 4.3) localizam-se próximos à Lagoa Rodrigo de Freitas, à Baía de Guanabara e ao Canal do Mangue, onde a baixa cota e o remanso de maré podem produzir acúmulo de água independentemente do desempenho da infraestrutura (Pereira et al., 2022). A alta frequência de registros de Tipo II expressa, portanto, a combinação de exposição à chuva, capacidade de drenagem, topografia local e condições de contorno costeiras ou fluviais. Como esta pesquisa não dispõe de dados de maré nem de rede de drenagem, esses mecanismos são aqui hipóteses plausíveis, não controles testados. A menor proporção de registros de Tipo III, por sua vez, não indica severidade desprezível: indica que eventos capazes de impedir a circulação de veículos leves ocorreram menos vezes. O contraste entre classes justifica tratar os impactos por severidade, pois impactos moderados e frequentes e impactos raros e disruptivos podem responder a condições de chuva e suscetibilidade distintas.

### 4.1.1 Duração e persistência dos impactos

A duração das ocorrências mostra dependência clara da severidade (Figuras 4 e 5). Os Tipos I e II, tratados em conjunto por serem operacionalmente próximos, formam uma distribuição assimétrica à direita, com maior concentração na primeira hora e queda rápida a partir daí. Entre os registros com menos de 12 h, a mediana é de 1,95 h, a média de 2,61 h e o percentil 90 de 5,71 h. Incluindo-se todos os registros válidos, a média sobe para 3,29 h e o percentil 90 para 6,77 h, enquanto a mediana quase não muda (2,03 h). A tendência central é, portanto, controlada pelos eventos de curta duração, e um número pequeno de casos longos pesa na cauda superior.

![Distribuição de duração dos Tipos I e II](artigo/figures/Figure_03_duration_types_I_II.png)

*Figura 4. Duração das ocorrências dos Tipos I e II: (a) histograma e (b) distribuição cumulativa (corte de visualização em 12 h).*

O Tipo III apresenta persistência maior. Entre os registros com menos de 12 h, a mediana é de 2,99 h, a média de 3,88 h e o percentil 90 de 8,36 h. Considerando todos os registros, a média chega a 8,62 h, a mediana a 4,12 h e o percentil 90 a 22,72 h. Um subconjunto expressivo dos alagamentos, portanto, persiste por muitas horas e, em alguns casos, por quase um dia.

![Distribuição de duração do Tipo III](artigo/figures/Figure_04_duration_type_III.png)

*Figura 5. Duração das ocorrências do Tipo III: (a) histograma e (b) distribuição cumulativa.*

Duas explicações, não excludentes, são plausíveis para essa cauda. A primeira é física: acúmulo mais profundo em áreas de baixa cota, saídas de drenagem restritas e, em regiões costeiras, remanso de maré que reduz a capacidade de escoamento durante períodos de nível elevado (Pereira et al., 2022). A segunda é operacional: como a duração deriva dos horários de início e término informados pelos operadores, durações muito longas podem refletir fechamento tardio do registro ou persistência da condição relatada além da resposta hidrológica. Por isso, a cauda do Tipo III deve ser interpretada com cautela, tanto para a leitura hidrometeorológica quanto para o desenho de limiares.

O resultado sustenta uma das hipóteses do trabalho: a duração dos impactos mais graves não depende apenas da intensidade de pico da chuva. Além disso, mostra que um limiar calibrado para os eventos frequentes e curtos (Tipos I e II) pode não representar as condições associadas aos impactos mais persistentes (Tipo III). Essa limitação é retomada na Seção 4.5.

## 4.2 Distribuição temporal das ocorrências

### 4.2.1 Sazonalidade

A distribuição sazonal concentra as ocorrências na estação quente (Figura 6). O verão reúne 2.330 registros (47,9%), seguido pelo outono (1.534; 31,5%), pela primavera (697; 14,3%) e pelo inverno (307; 6,3%). A curva mensal cresce a partir de janeiro e atinge o máximo em fevereiro, com cerca de 980 registros acumulados no período, permanece alta em março, dezembro e janeiro e cai a partir de abril. O mínimo ocorre em julho, com cerca de 30 registros acumulados, e a frequência volta a crescer de setembro a novembro, na transição para a estação chuvosa.

![Distribuição temporal das ocorrências](artigo/figures/Figure_05_temporal_distribution.png)

*Figura 6. Distribuição temporal das ocorrências: (a) média mensal com intervalo de confiança de 95% e (b) totais sazonais.*

O intervalo de confiança de 95% da média mensal é mais largo nos meses quentes. Isso indica maior variabilidade interanual no verão: poucos episódios de chuva intensa em determinados verões podem elevar o total anual, enquanto outros verões produzem menos ocorrências. Esse comportamento limita o uso de uma expectativa sazonal determinística para o planejamento de preparação. No inverno, o intervalo mais estreito indica uma linha de base baixa e estável.

A concentração no verão concorda com o regime pluviométrico da cidade. Nessa estação predominam sistemas convectivos, frequentemente associados ao aquecimento da superfície e à Zona de Convergência do Atlântico Sul, que produzem chuvas de alta intensidade e curta duração e sobrecarregam rapidamente a drenagem. Por outro lado, os 307 registros de inverno mostram que os impactos não se restringem à estação chuvosa. Eles apontam para fatores de suscetibilidade local, como limitações de drenagem, microtopografia e obstrução crônica, que permitem acúmulo de água mesmo em meses relativamente secos.

A estratificação por tipo mostra que a concentração no verão é moldada principalmente pelo Tipo II, que tem 47,9% dos seus 4.217 registros nessa estação (2.017 registros). O Tipo III apresenta concentração semelhante, com cerca de 46,0% dos registros no verão (Figura 7). Os impactos mais severos não estão, portanto, desvinculados do regime sazonal geral: o mesmo regime que favorece o bolsão frequente contribui para os alagamentos menos frequentes. O Tipo I, com amostra pequena, mostra dispersão sazonal um pouco maior, de interpretação limitada.

![Distribuição mensal e sazonal por tipo](artigo/figures/Figure_06_seasonal_by_type.png)

*Figura 7. Distribuição mensal (a) e sazonal (b) das ocorrências por tipo.*

### 4.2.2 Ciclo diário

A distribuição horária varia com a estação (Figura 8). No verão, as ocorrências aumentam após o meio da tarde e atingem o máximo entre 18h e 20h, com várias horas consecutivas acima de média mais um desvio-padrão. Isso mostra uma janela diária bem definida, e não um pico isolado. No outono, o máximo se desloca para 19h a 22h, com um reforço menor entre 06h e 08h. No inverno, há poucos registros e picos isolados (por volta de 06h, 16h e 23h), que devem ser lidos com cautela por causa da amostra pequena (N = 307). A primavera é transicional, com contagens mais altas pela manhã (08h a 10h) e picos adicionais no fim da tarde e à noite.

![Distribuição horária por estação do ano](artigo/figures/Figure_07_hourly_by_season.png)

*Figura 8. Distribuição horária das ocorrências por estação do ano. A linha tracejada marca a média sazonal e a pontilhada, a média mais um desvio-padrão.*

O pico de final de tarde e início de noite coincide com o regime descrito por Dereczynski et al. (2009), no qual tempestades convectivas de verão, formadas pelo aquecimento da superfície e pela circulação de brisa marítima, produzem chuva intensa e de curta duração. Do ponto de vista operacional, esse resultado indica horários de maior demanda de monitoramento. Do ponto de vista dos limiares, sugere que as durações curtas de chuva são as mais relevantes para os eventos dominantes de severidade baixa e moderada, o que é testado na Seção 4.5.

## 4.3 Distribuição espacial das ocorrências

As superfícies de densidade por kernel mostram que as ocorrências são espacialmente heterogêneas e se concentram em locais recorrentes, em vez de se distribuírem uniformemente. As maiores densidades formam núcleos nos setores central e leste do município e se estendem a áreas densamente urbanizadas da Zona Norte e a corredores viários da Zona Oeste. A estrutura geral de pontos quentes é determinada pelo Tipo II, que domina o banco de dados, e a assinatura espacial do conjunto completo é, em grande parte, a do bolsão d'água recorrente.

Em bairros da Zona Sul e áreas centrais, como Tijuca, Lagoa, Centro, Botafogo e São Cristóvão, a concentração de registros não pode ser atribuída apenas à precipitação. Essas áreas combinam topografia de baixada, alta densidade de ocupação, elevada impermeabilização e infraestrutura de drenagem mais antiga, o que as torna suscetíveis mesmo com chuva de intensidade moderada.

O Tipo III apresenta uma estrutura espacial mais difusa, com manchas amplas e núcleos menos definidos. Esse padrão deve ser interpretado com cautela, porque a amostra é muito menor e a suavização por kernel tende a alargar as manchas de densidade. Ainda assim, o contraste sugere que os alagamentos mais severos não são uma versão reduzida do padrão de bolsões, e ocupam um conjunto mais amplo de locais vulneráveis.

A extensão dos pontos quentes varia com a estação. No verão, as classes de densidade alta e muito alta abrangem uma ampla porção da área urbanizada e múltiplos setores da cidade. No outono, o padrão se concentra nos setores leste e central. No inverno, o campo de densidade se contrai a poucas manchas costeiras, e na primavera os pontos quentes voltam a se expandir, sem atingir a continuidade do verão. O ciclo sazonal modula, portanto, não só o número de ocorrências, mas também a extensão espacial das áreas de impacto. A persistência de manchas no inverno reforça que algumas áreas permanecem suscetíveis mesmo na estação com menos registros.

## 4.4 Acoplamento entre registros de impacto e rede de pluviômetros

Para associar cada ocorrência a uma medição de chuva, o município foi dividido em 33 polígonos de Thiessen, um por pluviômetro do Alerta Rio. O número de ocorrências por polígono varia de 2 a 492. Os polígonos dos setores leste e central, mais densamente instrumentados, concentram as classes mais altas, e os polígonos maiores do setor oeste têm menos registros. Essa contagem reflete tanto o número de registros quanto a extensão do polígono, e é consistente com os mapas de densidade da Seção 4.3.

A distância entre cada ocorrência e o pluviômetro mais próximo tem mediana de 1,81 km, média de 1,98 km e percentil 90 de 3,59 km (Figura 9). Os valores são curtos na escala municipal e apoiam o uso da rede para o pareamento chuva-impacto baseado em polígonos de Thiessen.

![Distância entre ocorrências e o pluviômetro mais próximo](artigo/figures/Figure_11_distance_analysis.png)

*Figura 9. Distância entre cada ocorrência e o pluviômetro Alerta Rio mais próximo: (a) histograma e (b) distribuição cumulativa.*

A proximidade, no entanto, é uma condição necessária, mas não suficiente, para a representatividade da chuva. Em eventos convectivos localizados, os gradientes de precipitação podem ser acentuados em escala de quilômetros, e uma ocorrência próxima a um pluviômetro ainda pode ter sido afetada por chuva diferente da medida (Lee et al., 2018; Hwang et al., 2020). A validação contra campos contínuos de chuva, como radar ou produtos mesclados pluviômetro-radar, não foi possível, pois não havia dados de radar com cobertura temporal consistente. O erro na classificação EA/ESA por incompatibilidade espacial não pôde, portanto, ser quantificado. A agregação por sub-bacia (Seção 4.6) é uma forma de reduzir, mas não eliminar, essa limitação.

## 4.5 Limiares de intensidade-duração e precipitação antecedente por estação

Na escala da estação, a unidade de análise é a estação-dia com chuva acumulada de pelo menos 10 mm, caracterizada pelas intensidades de pico em dez durações (15 min a 24 h). Um dia é EA quando há pelo menos quatro ocorrências Tipo II/III na área de influência da estação. A análise cobre 13 pluviômetros com disponibilidade de dados e correspondência espacial com as ocorrências, e resulta em 129 estações-dia EA e 4.291 ESA. Os limiares seguem a abordagem de três zonas de Ramos Filho et al. (2021): o percentil 99 das intensidades ESA define o limiar superior, o percentil 5 das intensidades EA define o limiar inferior, e a zona intermediária é dividida pela curva I = a·e^(b·API) + c.

A Figura 10 ilustra o procedimento para a estação 24, que tem a maior amostra EA (33 casos). Em todas as durações, os pontos EA ocupam intensidades mais altas que os ESA, o que mostra que os dias com alagamento se associam a chuvas mais intensas no nível da estação.

![Limiares I-D da estação 24](artigo/figures/Figure_12_id_scatter_station24.png)

*Figura 10. Limiares de intensidade-duração da estação 24: (a) limites brutos e (b) limites com tolerância estatística.*

Na duração de 1 h, os limiares inferiores variam de 5,91 a 25,11 mm/h entre as 12 estações com ajuste válido (a estação 33 não produziu ajuste). A probabilidade de detecção (POD) nesse limiar fica entre 0,75 e 0,94, e a taxa de falso alarme (FAR) entre 0,12 e 0,73. A grande amplitude dos limiares confirma que um valor único para toda a cidade não representa a variabilidade das condições críticas, o que justifica derivar limiares por área de influência. O condicionamento pelo API na zona intermediária reduz os falsos alarmes onde o sinal é mais claro. A estação 27 atinge POD = 0,75 e FAR = 0,02 na duração de 1 h, com janela antecedente de 9 dias, e a estação 25 atinge POD = 0,67 e FAR = 0,02, com janela de 5 dias.

Os falsos alarmes remanescentes têm três causas estruturais. A primeira é o desbalanceamento entre estações-dia ESA e EA, que limita a especificidade de qualquer limiar baseado em intensidade. A segunda é que o polígono de Thiessen agrega locais com suscetibilidade local heterogênea. A terceira é que o critério EA reúne todos os níveis de severidade em uma única classe binária. Um teste de suficiência amostral mostrou que o registro disponível não sustenta limiares específicos para o Tipo III: nenhuma estação atingiu 20 dias EA exclusivos do Tipo III, e apenas as estações 31 e 32 passaram de 10 dias sob o critério mais permissivo (ao menos uma ocorrência de Tipo III no dia). Os limiares por estação são, portanto, preliminares e se aplicam à classe EA combinada. A diferença de persistência entre Tipos II e III (Seção 4.1.1) indica que uma calibração específica por severidade seria desejável, mas exigiria um registro mais longo.

## 4.6 Limiares API por sub-bacia hidrográfica

A agregação por sub-bacia busca superar a limitação de associar cada ocorrência a um único pluviômetro. Os pesos das estações foram obtidos pela interseção entre os polígonos de Thiessen e os polígonos das 55 sub-bacias do município, o que resultou em 149 pares estação-sub-bacia. A Micro Bacia do Galeão, por exemplo, é atendida por duas estações: a estação 18 contribui com 80,5% do peso e a estação 21 com 19,5%. Sub-bacias de orla ou insulares com histórico insuficiente de ocorrências, como a Ilha de Paquetá, não permitiram ajuste.

Foram processados 21.799 pares dia-sub-bacia com chuva diária superior a 10 mm. Nessa escala, um dia é EA quando há ao menos um registro de bolsão d'água na sub-bacia, critério menos restritivo que o das estações (ao menos quatro registros). Esse critério aumenta o número de eventos EA por unidade, mas também o de dias classificados como EA por registros isolados. Por isso, os scores das duas escalas não devem ser comparados diretamente.

### 4.6.1 Desempenho e janela antecedente

Para as 38 sub-bacias com dados suficientes, foram ajustados os parâmetros para dez durações. Com K fixo em 0,85, o POD variou de 0,14 a 1,00, a FAR de 0,004 a 0,52 e o PPV de 0,015 a 0,83. A janela antecedente ótima variou de 1 a 10 dias, mas a maioria das sub-bacias teve o melhor desempenho com 1 a 5 dias. Isso indica que a umidade de curto prazo é o principal modulador da suscetibilidade ao alagamento, resultado coerente com Ramos Filho et al. (2021).

### 4.6.2 Otimização do coeficiente de decaimento K

Tratar K como parâmetro de busca, com valores de 0,60 a 0,95 e o API recalculado sobre a série diária completa, incluindo dias com menos de 10 mm, mostrou que nenhum valor único serve a todas as sub-bacias:

- K = 0,60 foi o ótimo em 13 das 38 sub-bacias (34%). Esse valor corresponde a memória hidrológica curta, compatível com bacias urbanas muito impermeabilizadas e de drenagem rápida.
- K entre 0,90 e 0,95 foi ótimo em 9 sub-bacias (24%), entre elas Botafogo, Galeão e a sub-bacia secundária do Rio da Prata do Mendanha. Nessas áreas, corpos d'água internos ou maior retenção prolongam a influência da chuva antecedente.
- K = 0,85, valor fixo adotado por Ramos Filho et al. (2021), foi ótimo em apenas 7 sub-bacias (18%).

A adoção universal de K = 0,85 introduz, assim, um viés sistemático no ajuste dos limiares nesta cidade. Dez sub-bacias ganharam mais de 0,005 em score com a otimização. Os maiores ganhos ocorreram no Canal do Mangue (+0,083), na sub-bacia do Arroio Fundo/Rio Grande (+0,070) e na Lagoa Rodrigo de Freitas (+0,026). A Micro Bacia do Centro teve o maior score absoluto (0,334; K = 0,80; duração de 6 h; 10 dias antecedentes), seguida pelo Canal do Mangue (0,248; K = 0,60) e pela sub-bacia dos rios Acari/Pavuna/Meriti (0,236; K = 0,85) (Tabela 3).

![Sub-bacias com melhor desempenho após otimização de K](results/charts/v1/table_03_top_subbacias.png)

*Tabela 3. Sub-bacias com melhor desempenho após a otimização de K (ordenadas por score).*

Os scores absolutos são baixos, porque o desbalanceamento entre dias EA e ESA e o critério de EA com um único registro limitam a precisão. O ganho da etapa está em identificar que a resposta hidrológica à chuva antecedente é espacialmente heterogênea, e em ajustar o limiar a cada sub-bacia.

A Figura 11 mostra as quatro zonas de alerta (azul, amarela, laranja e vermelha) para a Micro Bacia do Centro. Os dias EA (círculos vermelhos) e ESA (quadrados cinzas) são plotados no espaço intensidade × API, e a curva exponencial divide a zona intermediária. A Figura 12 apresenta os limiares I-D correspondentes, com os valores brutos e com tolerância estatística.

![Zonas de alerta API, Micro Bacia do Centro](results/charts/v1/chart_19_api_alert_zones_per_subbacia_v2/subbacia_050.png)

*Figura 11. Zonas de alerta API com K otimizado (curva I = a·e^(b·API) + c). Exemplo: Micro Bacia do Centro.*

![Limiares I-D, Micro Bacia do Centro](results/charts/v1/chart_20_api_id_thresholds_per_subbacia_v2/subbacia_050.png)

*Figura 12. Limiares de intensidade-duração com K otimizado (brutos e com tolerância). Exemplo: Micro Bacia do Centro.*

## 4.7 Separação sazonal dos limiares

A separação sazonal responde à variabilidade intra-anual do regime hidrológico, que o ajuste anual único desconsidera. Foram analisadas 51 sub-bacias, o que gera 2.040 combinações sub-bacia × estação × duração. Delas, 1.000 (49%) tinham eventos suficientes (ao menos três EA e três ESA). A assimetria sazonal dos eventos EA acompanha a dos registros brutos (Seção 4.2.1): verão com 802 (47%), outono com 521 (31%), primavera com 279 (16%) e inverno com 104 (6%).

O ganho principal da separação sazonal ocorre no inverno (Tabela 4 e Figura 13). A FAR média caiu de 0,757 no ajuste anual para 0,658 no inverno, e 43% dos casos de inverno ficaram com FAR abaixo de 0,60, contra 11% no ajuste anual. O score médio de inverno (0,034) foi o maior entre as estações, apesar do menor POD (0,812), pois o ganho de precisão compensou a perda de sensibilidade. Um limiar anual único gera alarmes em excesso na estação seca, quando qualquer chuva intensa sobre solo pouco saturado pode superá-lo sem causar alagamento. As maiores reduções de FAR no inverno ocorreram no Canal do Cunha (de 0,857 para 0,399), na Micro Bacia do Centro (de 0,789 para 0,359) e na sub-bacia dos rios Acari/Pavuna/Meriti (de 0,911 para 0,550). Essas sub-bacias têm muitos dias ESA de verão que inflam a FAR anual, mas poucos no inverno acima do limiar.

![Resumo sazonal dos limiares API](results/charts/v1/chart_21_seasonal_thresholds/seasonal_summary.png)

*Figura 13. Resumo sazonal dos limiares API: (a) métricas de desempenho por estação, (b) limiares inferiores por estação e duração e (c) distribuição do K ótimo por estação.*

![Desempenho médio dos limiares por estação](results/charts/v1/table_04_seasonal_performance.png)

*Tabela 4. Desempenho médio dos limiares inferiores por estação (média sobre sub-bacias e durações).*

Os parâmetros ótimos refletem diferenças físicas entre as estações. No inverno, 75% dos casos têm K = 0,60 e a janela antecedente modal é de 1 dia (média de 1,7 dia), de modo que apenas a chuva do dia anterior é relevante, porque o sistema drena rapidamente. No verão e no outono, K ≥ 0,85 aparece em 30% a 37% dos casos e a janela média sobe para 3,9 e 4,3 dias. Isso indica que, nessas estações, a saturação acumulada ao longo de vários dias influencia o limiar crítico.

Quanto aos valores absolutos, os limiares de verão ficaram acima dos anuais em 77% dos pares sub-bacia × duração, e os de inverno ficaram abaixo dos anuais em apenas 45%. A expectativa inicial era de limiares menores no verão, por causa da saturação prévia. O resultado sugere outra leitura: no verão são frequentes as chuvas intensas que não causam alagamento, e o limiar de tolerância, ligado ao percentil 99 dos dias ESA, sobe junto. Essa explicação ainda não foi testada diretamente, e é um dos pontos a investigar com a análise de sensibilidade (Seção 5.3).

A principal limitação da abordagem sazonal é a cobertura no inverno: 38 das 51 sub-bacias não têm ao menos três eventos EA nessa estação, o que impede o ajuste. Para elas, o limiar anual permanece como alternativa operacional. Os limiares I-D e as zonas de alerta sazonais (Figuras 14 e 15) mostram a variação dos parâmetros entre estações e a ausência de limiar quando os dados são insuficientes.

![Limiares I-D sazonais, Micro Bacia do Centro](results/charts/v1/chart_22_seasonal_id_thresholds/subbacia_050.png)

*Figura 14. Limiares de intensidade-duração sazonais (verão, outono, inverno e primavera). Exemplo: Micro Bacia do Centro.*

![Zonas de alerta API sazonais, Micro Bacia do Centro](results/charts/v1/chart_23_seasonal_alert_zones/subbacia_050.png)

*Figura 15. Zonas de alerta API sazonais (dez durações × quatro estações). Exemplo: Micro Bacia do Centro.*

## 4.8 Controles topográficos e de drenagem sobre a severidade

Para examinar como as características do terreno se relacionam à severidade, compararam-se os registros Tipo II (3.922) e Tipo III (428) quanto à elevação, à declividade e à distância até a feição de drenagem mapeada mais próxima. A elevação não difere entre os tipos (p = 0,621; delta de Cliff = −0,015), nem a distância à drenagem (p = 0,341; delta de Cliff = −0,028), ambas com tamanho de efeito desprezível. A declividade é menor nos registros de Tipo III, com diferença estatisticamente significativa (p < 0,001), mas de tamanho de efeito pequeno (delta de Cliff = −0,167), o que indica ampla sobreposição entre as distribuições. Uma regressão logística com as três covariáveis padronizadas teve poder discriminativo modesto (ROC AUC de cerca de 0,58 em validação cruzada de 5 partições). Elas, isoladamente, não bastam para prever a severidade de uma ocorrência individual.

Na escala da estação, a relação se torna evidente. A declividade mediana de cada polígono se correlaciona negativamente com a fração de registros Tipo III (ρ de Spearman = −0,711; p < 0,001; n = 33 estações). As áreas de influência mais planas concentram proporção maior de alagamentos severos, mesmo que a declividade não classifique corretamente registros individuais.

O contraste entre as escalas indica que a relação entre terreno e severidade depende da escala espacial. No ponto, a severidade é provavelmente afetada por fatores não representados nas covariáveis testadas, como a capacidade de drenagem em nível de rua, a obstrução de bocas de lobo, a geometria da via, as depressões locais, o uso do solo e a conectividade hidráulica em pequena escala. Quando as ocorrências são agregadas por área de influência, essas variações locais se atenuam e o efeito do terreno plano aparece. Os resultados apoiam uma interpretação multiescala: o terreno contribui para a organização espacial da severidade, mas não a determina sozinho. A tendência de áreas planas e de baixa cota concentrarem os alagamentos mais severos concorda com a ocorrência de pontos quentes próximos à Lagoa, à Baía de Guanabara e ao Canal do Mangue (Seção 4.3).

## 4.9 Síntese dos resultados frente aos objetivos

Em relação ao primeiro objetivo (espacialização dos bolsões e suas características), os impactos se concentram em pontos quentes recorrentes nos setores central, leste e em partes da Zona Norte e da Zona Oeste. O Tipo II define a estrutura geral, e a extensão dos pontos quentes varia com a estação. Os alagamentos mais severos ocupam um conjunto mais amplo de locais e se associam a áreas de menor declividade (Seções 4.3 e 4.8).

Em relação ao segundo objetivo (distribuição espaço-temporal e padrões de chuva), as ocorrências se concentram no verão (47,9%) e no final da tarde e início da noite. Esse padrão é compatível com a convecção de verão. A rede de pluviômetros mostra distância mediana de 1,81 km às ocorrências, adequada ao pareamento, embora sem validação independente da representatividade da chuva (Seções 4.2 e 4.4).

Em relação ao terceiro objetivo (limiares de intensidade-duração por área de influência), foram derivados limiares para 13 estações e para 38 sub-bacias com ajuste anual. Os limiares variam bastante entre locais (limiares inferiores de 1 h entre 5,91 e 25,11 mm/h nas estações), o que justifica não adotar um valor único para a cidade. O desbalanceamento de classes, o critério de EA e o número pequeno de registros de Tipo III mantêm os limiares como preliminares (Seções 4.5 e 4.6).

Em relação ao quarto objetivo (precipitação antecedente), a inclusão do API melhora a separação entre dias EA e ESA, e o coeficiente K ótimo varia entre sub-bacias (K = 0,60 em 34%, K entre 0,90 e 0,95 em 24% e K = 0,85 em apenas 18%) e entre estações do ano. A separação sazonal reduz os alarmes falsos no inverno (FAR média de 0,757 para 0,658). O API foi avaliado quanto ao seu efeito no limiar de alerta, e não diretamente na duração dos bolsões, relação que permanece como tema para trabalhos futuros (Seções 4.6 e 4.7).

A principal contribuição do capítulo é combinar, em uma só cadeia, a caracterização por severidade, os limiares por estação e a extensão para sub-bacias com K otimizado e sazonalidade. Os resultados também mostram o que o registro disponível ainda não sustenta: limiares específicos para o Tipo III, validação independente com radar ou com período de teste, e quantificação da influência da maré. Esses pontos orientam as limitações e os trabalhos futuros apresentados no capítulo seguinte.
