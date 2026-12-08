# 2. Materiais e Métodos

Esta seção descreve a área de estudo, as fontes de dados, a definição dos eventos de chuva, o processamento das ocorrências de inundação urbana, a associação espaço-temporal entre chuva e impacto, a derivação dos limiares (por estação e por sub-bacia, com Índice de Precipitação Antecedente e separação sazonal) e as análises estatísticas dos controles topográficos e de drenagem (Figura 2).

![Fluxograma da metodologia](figures/Figure_02_methodology_flowchart.png)

**Fig. 2.** Fluxograma da metodologia: dados (chuva e ocorrências), pré-processamento e associação por polígonos de Thiessen, classificação EA/ESA por estação e por sub-bacia, cálculo do API, derivação dos limiares (anuais e sazonais) por busca em grade e análise estatística dos controles topográficos e de drenagem.

## 2.1. Área de estudo

O estudo foi conduzido no município do Rio de Janeiro, na região Sudeste do Brasil. A cidade tem extensa faixa litorânea, maciços costeiros (Gericinó-Mendanha, Pedra Branca e Tijuca), planícies e bacias hidrográficas internas, que condicionam os padrões de precipitação e a suscetibilidade a inundações. Com densidade populacional de 5.174,60 hab/km² e urbanização intensa, particularmente nas vias públicas, o município sofre eventos recorrentes de chuvas extremas.

**Fig. 1.** Localização da área de estudo. (a) América do Sul, com o Brasil destacado e o Rio de Janeiro indicado. (b) Estado do Rio de Janeiro, com o município do Rio de Janeiro destacado. (c) Topografia do município (elevação, m) e as 33 estações pluviométricas Alerta Rio usadas neste estudo (marcadores laranja, identificadores das estações mostrados ao lado de cada pluviômetro), com os maciços da Gericinó-Mendanha, Pedra Branca e Tijuca identificados como referência.

## 2.2. Fontes de dados

Os dados primários vieram de duas fontes complementares: uma representa o forçamento hidrometeorológico e a outra, os impactos observados no ambiente urbano. Isso permite a associação explícita entre chuva e impactos de inundação relatados.

**Chuva.** As informações de chuva vieram do sistema Alerta Rio, mantido pela Fundação Instituto de Geotécnica do Município do Rio de Janeiro (Geo-Rio), uma rede de pluviômetros automáticos distribuída pelo município. Foram disponibilizados registros de chuva acumulada em resolução de 15 minutos de 33 estações. A seleção das estações baseou-se na disponibilidade de medições. Os metadados das estações (identificador, nome, coordenadas geográficas e elevação) foram usados para o georreferenciamento e para a associação espacial entre as medições de chuva e os registros de ocorrência. Embora o arquivo bruto de chuva abranja um período mais amplo, as análises chuva-impacto foram restritas ao período coberto pelo banco de ocorrências validado, de 10 de abril de 2015 a 26 de março de 2024. Após a aplicação dos requisitos de chuva e de dados antecedentes da análise do Índice de Precipitação Antecedente (API), o banco final de chuva-impacto por estação-dia abrange de 16 de abril de 2015 a 27 de março de 2024. Para a análise de limiares por API em escala diária por estação, foi usado um subconjunto de 13 pluviômetros com disponibilidade de dados adequada e correspondência espacial com o banco de ocorrências.

**Ocorrências.** Os registros de ocorrência vieram do COR Rio (Centro de Operações Rio), que mantém um banco operacional georreferenciado de acúmulos de água e inundações em nível de rua. Cada registro traz tipo de ocorrência, localização (bairro e coordenadas geográficas), data e hora de início e término, descrição do evento e, quando disponível, classificação de severidade e tempo estimado de resolução. O banco original continha 87.620 registros para o período de 10 de abril de 2015 a 26 de março de 2024.

A classificação dos acúmulos de água segue o protocolo operacional do COR Rio, que distingue os eventos pelo impacto na circulação de pedestres e veículos. Poças referem-se ao acúmulo localizado de água que não afeta significativamente a mobilidade. O bolsão d'água designa condições em que o pedestre pode precisar entrar na água para atravessar a via, embora o tráfego de veículos leves permaneça possível, ainda que prejudicado. O alagamento refere-se a condições em que a circulação de veículos leves é impedida, o que representa severidade operacional mais elevada.

Os registros diretamente associados ao acúmulo de água em nível de rua foram agrupados em três classes de severidade: **Tipo I** (lâmina d'água, 0 a 15 cm, acúmulo raso com disrupção limitada da mobilidade), **Tipo II** (bolsão d'água em via, 15 a 30 cm) e **Tipo III** (alagamento, 30 a 50 cm, que impede a circulação de veículos leves). Esse banco descritivo contém 4868 registros (185 Tipo I, 3,8%; 4217 Tipo II, 86,6%; 466 Tipo III, 9,6%). Ele é usado nas análises de distribuição por tipo, duração, padrões temporais e horários, densidade espacial, pontos quentes (*hotspots*) e distância às estações (Seções 3.1 a 3.7).

Um subconjunto mais restrito foi usado na análise diária de EA/ESA (Seção 3.8) e na análise topográfica e de drenagem Tipo II/Tipo III (Seção 3.9). Nele, os registros de bolsão d'água em via foram mantidos como Tipo II, e os de alagamento, enchente e alagamentos e enchentes combinados foram agrupados como Tipo III. Os registros de lâmina d'água foram excluídos por representarem acúmulo raso e por não integrarem a definição validada de ocorrência de inundação usada no pareamento chuva-impacto. Outras categorias hidrológicas sem relação direta com impactos pluviais em nível de rua também foram excluídas. Após esse filtro, 4683 registros foram mantidos da base original do COR Rio; 333 não possuíam coordenadas geográficas válidas e 4346 foram associados espacialmente aos polígonos de Thiessen. O banco final Tipo II/Tipo III da análise topográfica e de drenagem foi composto por 3922 registros Tipo II e 428 Tipo III. Essa definição não altera a caracterização descritiva do banco de 4868 registros.

O protocolo para bolsões d'água prevê a drenagem natural pelo sistema de drenagem pluvial urbano como resposta primária. Quando ela não ocorre satisfatoriamente, a empresa municipal de limpeza urbana é acionada para desobstruir a via e verificar a necessidade de desobstrução das bocas de lobo. Essa distinção operacional separa o bolsão d'água, de menor impacto, das condições de inundação mais severas que interrompem a circulação de veículos. As categorias originais do COR Rio foram agrupadas e renomeadas pelos autores por consistência analítica, preservando seu significado operacional.

Estudos com abordagens semelhantes, baseadas em dados operacionais, foram conduzidos na região da Ática, Grécia (Georganta et al., 2022), em Roterdã (Tian et al., 2019) e em São Paulo (Ramos Filho et al., 2021). Uma caracterização em escala de cidade, estratificada por severidade, que integre redes de pluviômetros e registros de impacto municipais não havia sido reportada para uma metrópole brasileira desse porte e complexidade.

## 2.3. Definição e parametrização dos eventos de chuva

Adotou-se uma abordagem quantitativa e descritiva para investigar a relação entre volumes de chuva e impactos de inundação urbana, integrando observações de pluviômetros e registros de ocorrência georreferenciados. A série contínua de chuva de cada estação foi segmentada em eventos discretos para as análises de intensidade-duração. Isso permite comparar de forma consistente os episódios hidrometeorológicos e avaliar a coincidência temporal com os impactos registrados.

Um evento de chuva foi definido como um período com registros contínuos de chuva, separado do evento seguinte por um intervalo seco mínimo de 6 h. A definição de eventos independentes e a escolha do tempo mínimo entre eventos são etapas críticas, pois afetam diretamente duração, intensidade de pico e totais de evento (Restrepo Posada e Eagleson, 1982; Dunkerley, 2008; Medina Cobo et al., 2016). A sensibilidade das estatísticas de evento ao critério de separação também foi documentada em diferentes contextos climáticos, de modo que o intervalo seco é uma decisão operacional que deve ser declarada e justificada (Ignaccolo e De Michele, 2010; Molina Sanchis et al., 2016; Brasil et al., 2022; Tu et al., 2023). Neste estudo, o intervalo de 6 h reduz a fusão de episódios distintos e permite tratar cada evento como unidade independente no pareamento com as ocorrências (Dunkerley, 2008; Molina Sanchis et al., 2016).

Para cada evento de cada estação foram calculados dois parâmetros:

- **Duração (D):** tempo total, em horas, do primeiro ao último registro de chuva do evento.
- **Intensidade máxima (I):** maior taxa de chuva observada no evento, calculada como o maior acumulado em janela de 1 h (quatro medições consecutivas de 15 minutos), em mm/h.

Cada evento fica assim caracterizado por uma métrica de persistência (D) e uma de pico (I). Essa definição explícita é essencial para a reprodutibilidade e para a comparação com outros estudos de limiares para inundação urbana (Molina Sanchis et al., 2016; Tu et al., 2023).

## 2.4. Processamento e classificação das ocorrências de inundação urbana

Após a seleção dos registros relacionados a impactos de inundação urbana, os dados foram depurados: removeram-se duplicatas (mesmo local e horário de início) e ocorrências sem coordenadas geográficas válidas. Isso garante a consistência espacial na associação com as áreas de influência das estações e evita entradas redundantes que inflacionem as frequências de ocorrência. Para cada ocorrência, a duração foi calculada como a diferença entre os horários de término e de início, o que fornece uma métrica de persistência do impacto. Essa variável é um indicador complementar de severidade operacional, já que ocorrências mais persistentes tipicamente exigem tempos de resposta mais longos e podem implicar maior disrupção da mobilidade. Ela é útil quando o desenho de limiares busca distinguir disrupções frequentes de menor impacto de eventos menos frequentes, porém mais consequentes (Candela e Aronica, 2016; Young et al., 2021).

Nas análises estatísticas, as ocorrências foram classificadas nos Tipos I, II e III definidos na Seção 2.2. Essa classificação hierárquica permite relacionar os atributos dos eventos de chuva não só à ocorrência, mas também à severidade e à persistência dos impactos, em consonância com estudos de limiares de inundação pluvial urbana que distinguem categorias de impacto para melhorar a utilidade dos alertas (Candela e Aronica, 2016; Young et al., 2021; Georganta et al., 2022).

## 2.5. Polígonos de Thiessen e associação chuva-ocorrência

Os polígonos de Thiessen foram escolhidos por sua simplicidade e por atribuírem de forma determinística uma área de influência a cada pluviômetro, o que é adequado para associar cada ocorrência a um ponto de medição representativo próximo. A geração de polígonos de Thiessen e pesos associados está descrita na literatura hidrológica e de engenharia civil, que os apoia como método prático de pareamento para redes operacionais de chuva (Han e Bray, 2006; Panigrahy et al., 2009). Abordagens baseadas em Voronoi também foram exploradas para remapeamento e alocação espacial de precipitação (Kim et al., 2018).

Os polígonos foram gerados de forma estática, com o conjunto de estações ativas e com dados disponíveis no período de análise. As coordenadas projetadas das estações serviram de base para os diagramas de Voronoi, e os polígonos resultantes foram recortados pelo limite municipal, de modo que só as áreas de influência dentro do domínio de estudo fossem consideradas (Han e Bray, 2006).

*[FIGURA PENDENTE: mapa dos polígonos de Thiessen (Figura 3); dado geoespacial disponível em artigo/dados_figuras/thiessen_polygons_rio.gpkg]*

**Fig. 3.** Polígonos de Thiessen aplicados ao município do Rio de Janeiro.

A associação chuva-ocorrência foi feita em duas etapas:

1. **Associação espacial:** cada ocorrência georreferenciada foi atribuída ao polígono em que suas coordenadas estavam contidas e, portanto, a um único pluviômetro de influência.
2. **Associação temporal:** um evento de chuva foi considerado gatilho quando o horário de início da ocorrência caiu dentro do intervalo do evento registrado na estação do polígono correspondente.

Cada ocorrência fica assim pareada às características (I e D) do evento de chuva que a provocou.

O pareamento por polígonos herda limitações da variabilidade espacial da chuva e da geometria da rede. A densidade e a distribuição dos pluviômetros influenciam a representação da chuva areal e sua incerteza, em especial nas chuvas de curta duração (Lee et al., 2018). Comparações com estimativas apoiadas por radar em pequenas bacias indicam que os problemas de representatividade pesam mais em chuvas curtas e regimes convectivos (Hwang et al., 2020). Uma validação formal da representação areal contra campos independentes de chuva não foi feita, porque não havia campos derivados de radar com cobertura temporal consistente para todo o período.

## 2.6. Classificação de eventos e limiares por estação

Para a definição de limiares, seguiu-se a classificação de eventos de Georganta et al. (2022) e a abordagem de três zonas de Ramos Filho et al. (2021), conforme adotado em Viana e Polifke (2026). A relação de lei de potência I = α·D^(−β) de Caine (1980) permanece como referência conceitual.

**Classificação dos eventos.** Com base na associação da Seção 2.5, cada evento de chuva de 6 h foi classificado como Evento com Alagamento (EA) quando resultou em pelo menos um registro de inundação na área de influência da estação, e como Evento sem Alagamento (ESA) caso contrário. Essa classificação por polígonos permite comparar eventos com e sem impactos registrados, preservando a referência espacial da estação. Conceitos semelhantes são comuns em estudos de alerta por limiares de chuva para inundação pluvial urbana (Candela e Aronica, 2016; Young et al., 2021; Georganta et al., 2022).

**Variante diária.** Para a derivação dos limiares por API, a unidade passou a ser a estação-dia, seguindo Ramos Filho et al. (2021). Cada estação-dia com acumulado de pelo menos 10 mm foi caracterizada pelas intensidades de pico em dez janelas de duração (15 min, 30 min, 1, 2, 3, 6, 8, 10, 12 e 24 h). Foi classificada como EA quando houve pelo menos quatro ocorrências (subconjunto Tipo II e III, Seção 2.2) na área de influência da estação no dia, e como ESA caso contrário. Esse critério é mais rígido que o de uma ocorrência usado no pareamento de 6 h, o que é adequado à resolução temporal mais grosseira da unidade diária. A análise abrangeu 13 estações. A classificação da Seção 3.8 refere-se a essa variante diária, e a das Seções 3.1 a 3.7, ao pareamento de eventos de 6 h.

**Limiares de três zonas.** Para cada estação e janela de duração, um limiar de tolerância superior (percentil 99 das intensidades ESA) e um limiar de tolerância inferior (percentil 5 das intensidades EA) delimitam uma zona incondicional de alagamento, uma zona incondicional de não alagamento e uma zona intermediária de incerteza. Nessa zona, a classificação é condicionada ao API (Seção 2.8) por uma curva exponencial ajustada:

I = a · e^(b · API) + c

Os parâmetros a, b e c são específicos de cada estação e duração e foram obtidos por busca em grade (Seção 2.9). O resultado são os limiares críticos de alerta de cada um dos 13 pluviômetros.

## 2.7. Agregação espacial por sub-bacia hidrográfica

Para superar a limitação de associar cada ocorrência a um único pluviômetro, a precipitação também foi agregada por sub-bacia hidrográfica. Os pesos de cada estação foram calculados pela interseção geométrica entre os polígonos de Thiessen e os polígonos das sub-bacias. O peso da estação i para uma sub-bacia é proporcional à fração da área da sub-bacia coberta pelo polígono da estação:

P_sb = Σ (w_i · P_i)

onde P_sb é a precipitação representativa da sub-bacia, P_i é a precipitação medida na estação i e w_i é o peso correspondente, com Σ w_i = 1. O procedimento resultou em 149 pares estação-sub-bacia distribuídos entre as 55 sub-bacias do município. As sub-bacias cobertas por mais de um polígono recebem contribuições ponderadas de duas ou mais estações.

Para cada sub-bacia e dia com precipitação diária total superior a 10 mm, calcularam-se as intensidades de pico nas mesmas dez durações da Seção 2.6. As ocorrências foram associadas às sub-bacias por junção espacial. Cada dia foi classificado como EA quando havia pelo menos um registro de bolsão d'água na sub-bacia, e como ESA caso contrário. Sub-bacias com cobertura pluviométrica insuficiente ou com menos de um registro EA foram excluídas do ajuste. O critério de EA por sub-bacia (≥ 1 registro no dia) é, portanto, menos restritivo que o da análise por estação (≥ 4 registros no dia, Seção 2.6).

## 2.8. Índice de Precipitação Antecedente (API)

Seguindo Ramos Filho et al. (2021), calculou-se o API para cada sub-bacia (e, na análise por estação, para cada estação), a fim de incorporar a "memória" do sistema hidrológico à definição dos limiares. O API quantifica a saturação prévia do sistema ponderando as chuvas dos dias anteriores por um coeficiente de decaimento exponencial. Para o dia t, com janela de n dias:

API_n(t) = Σ_{i=1}^{n} K^i · P(t − i)

onde P(t − i) é a precipitação total da sub-bacia no dia t − i e K é o coeficiente de decaimento. Valores de K menores que 1 dão maior peso aos dias mais recentes. Calcularam-se valores de API para janelas de 1 a 10 dias antecedentes, o que permite identificar, para cada sub-bacia e duração, a janela que maximiza o desempenho preditivo.

## 2.9. Ajuste dos limiares API

Para cada combinação de sub-bacia (ou estação), duração e janela antecedente, ajustou-se uma curva exponencial intermediária, I = a · e^(b · API) + c, seguindo Ramos Filho et al. (2021). Nela, I é a intensidade de pico (mm/h), e os parâmetros a, b e c foram determinados por busca em grade (*grid search*).

Dois limiares fixos de intensidade, um superior e um inferior, foram calculados a partir das intensidades ESA e EA. O limiar superior bruto é o máximo das intensidades ESA, e o inferior bruto é o mínimo das intensidades EA. As versões com tolerância estatística usam o percentil 99 das intensidades ESA e o percentil 5 das intensidades EA (Seção 2.6). A curva exponencial divide a zona intermediária e define quatro níveis de alerta:

- **Vermelha:** acima do limiar superior, alta probabilidade de alagamento;
- **Laranja:** entre a curva exponencial e o limiar superior, probabilidade elevada;
- **Amarela:** entre o limiar inferior e a curva, probabilidade moderada;
- **Azul:** abaixo do limiar inferior, baixa probabilidade de alagamento.

O desempenho de cada combinação foi avaliado por três métricas de verificação de previsão binária, em que VP, FN, FP e VN denotam verdadeiros positivos, falsos negativos, falsos positivos e verdadeiros negativos na classificação EA/ESA:

- **POD** (probabilidade de detecção) = VP / (VP + FN), fração dos eventos de alagamento corretamente detectados;
- **FAR** (taxa de alarmes falsos) = FP / (FP + VN), fração dos eventos sem alagamento em que o alarme foi disparado;
- **PPV** (valor preditivo positivo) = VP / (VP + FP), precisão dos alarmes emitidos.

Os parâmetros ótimos de cada sub-bacia (ou estação) e duração foram escolhidos maximizando

score = POD × PPV × (1 − FAR),

que penaliza simultaneamente alarmes falsos e detecções perdidas.

Como extensão metodológica à abordagem de Ramos Filho et al. (2021), que fixa K = 0,85, este trabalho trata K como parâmetro de busca, com K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95}. A motivação é que sub-bacias de drenagem rápida ou menor retenção do solo podem responder melhor a valores baixos de K, que dão pouca memória aos dias distantes, enquanto sub-bacias com corpos d'água internos ou solo mais permeável podem se beneficiar de valores altos, que prolongam a influência das chuvas antecedentes. O K ótimo é determinado em conjunto com a janela antecedente (n dias) e os parâmetros a, b e c, o que amplia o espaço de busca para 7 × 10 = 70 combinações K × n por sub-bacia e duração.

## 2.10. Separação sazonal dos limiares

O ajuste da Seção 2.9 usa um único conjunto de parâmetros por combinação sub-bacia × duração, com todos os eventos de 2015 a 2024. Isso ignora a variabilidade intra-anual do regime hidrológico. No verão, o solo pode estar previamente saturado por chuvas convectivas frequentes, o que reduz a intensidade necessária para gerar alagamento. No inverno, a menor frequência de chuva mantém o sistema mais drenado, e limiares mais altos são esperados nas mesmas escalas de tempo.

Para incorporar esse efeito, o ajuste foi repetido separadamente para cada estação do ano do Hemisfério Sul:

- Verão (DJF): dezembro, janeiro e fevereiro;
- Outono (MAM): março, abril e maio;
- Inverno (JJA): junho, julho e agosto;
- Primavera (SON): setembro, outubro e novembro.

Cada evento foi atribuído à estação do ano pelo mês de ocorrência. Para cada combinação sub-bacia × estação × duração, repetiu-se a busca em grade completa sobre K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95} e janelas de 1 a 10 dias, com as mesmas métricas e o mesmo score. Exigiram-se pelo menos 3 eventos EA e 3 eventos ESA por estação do ano. Abaixo disso o ajuste não é feito e o limiar anual serve como alternativa operacional. Os resultados sazonais foram avaliados por POD, FAR, PPV e score e comparados aos valores anuais, para quantificar o ganho da separação sazonal.

## 2.11. Análise estatística dos controles topográficos e de drenagem

As diferenças de elevação, declividade e distância até a feição de drenagem mapeada mais próxima entre as ocorrências Tipo II e Tipo III (Seção 3.9) foram testadas pelo teste U de Mann-Whitney, não paramétrico e sem pressuposto de normalidade:

U₁ = n₁n₂ + n₁(n₁ + 1)/2 − R₁

onde n₁ e n₂ são os tamanhos amostrais dos dois grupos (Tipo II e Tipo III) e R₁ é a soma dos postos atribuídos ao grupo 1 na amostra combinada e ordenada.

O tamanho do efeito foi quantificado pelo delta de Cliff (δ):

δ = [#(xᵢ > yⱼ) − #(xᵢ < yⱼ)] / (n₁n₂)

onde xᵢ e yⱼ são observações individuais de cada grupo. δ varia de −1 a 1. Valores próximos de 0 indicam separação desprezível e magnitudes maiores indicam separação mais forte, interpretadas pelos limiares convencionais (desprezível, pequeno, médio e grande).

Para avaliar o poder discriminativo conjunto das covariáveis, ajustou-se uma regressão logística para classificar as ocorrências como Tipo II ou Tipo III, com preditores padronizados para que os coeficientes sejam comparáveis em magnitude:

logit(p) = ln[p / (1 − p)] = β₀ + β₁·x_elev + β₂·x_decl + β₃·x_dren

onde p é a probabilidade prevista de Tipo III, x_elev, x_decl e x_dren são os preditores padronizados de elevação, declividade e distância à drenagem, e β₀ a β₃ são os coeficientes ajustados. O desempenho foi avaliado por validação cruzada de 5 partições, com ROC AUC, precisão média, acurácia balanceada, precisão, revocação e F1.

Na escala de estação/polígono, a relação entre a declividade mediana e a fração de ocorrências Tipo III foi avaliada pelo coeficiente de correlação de postos de Spearman:

ρ = 1 − 6 Σdᵢ² / [n(n² − 1)]

onde dᵢ é a diferença entre os postos de cada par de observações (declividade mediana e fração de Tipo III por estação) e n é o número de estações.

## 2.12. Ferramentas computacionais

Todas as etapas de processamento, análise e visualização foram feitas em Python 3.10. As principais bibliotecas foram: Pandas, para dados tabulares e séries temporais; GeoPandas, para dados geoespaciais; NumPy, para operações numéricas; SciPy, para os diagramas de Voronoi (`scipy.spatial`, base dos polígonos de Thiessen) e os testes estatísticos; [CONFIRMAR biblioteca da regressão logística e da validação cruzada]; Matplotlib e Seaborn, para gráficos; e Cartopy, para mapas.
