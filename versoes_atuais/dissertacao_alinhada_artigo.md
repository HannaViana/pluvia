UNIVERSIDADE FEDERAL DO RIO DE JANEIRO
INSTITUTO DE GEOCIÊNCIAS
PROGRAMA DE PÓS-GRADUAÇÃO EM METEOROLOGIA




 A OCORRÊNCIA DE ALAGAMENTOS NA CIDADE DO RIO DE JANEIRO: UMA ANÁLISE BASEADA EM DADOS DO COR-RIO E DO ALERTARIO




HANNA SOARES VIANA



Exame de Qualificação de Mestrado apresentada ao Programa de Pós-graduação em Meteorologia do Instituto de Geociências do Centro de Ciências Matemáticas e da Natureza da Universidade Federal do Rio de Janeiro (PPGM IGEO-CCMN-UFRJ), como parte dos requisitos necessários à obtenção do título de Mestre em Meteorologia. 

Orientador: Prof. Dr. Fabricio Polifke da Silva 






                                                      RIO DE JANEIRO
22 de Agosto de 2025
 A OCORRÊNCIA DE ALAGAMENTOS NA CIDADE DO RIO DE JANEIRO: UMA ANÁLISE BASEADA EM DADOS DO COR-RIO E DO ALERTA RIO
HANNA SOARES VIANA

Qualificação submetida ao corpo docente do Programa de Pós-Graduação em Meteorologia do Instituto de Geociências do Centro de Ciências Matemáticas e da Natureza da Universidade Federal do Rio de Janeiro (PPGM-IGEO/CCMN/UFRJ) como parte dos requisitos necessários para a obtenção do grau de Mestre em Ciências (Área: Meteorologia)

Examinada por:

____________________________________
D.Sc. Fabricio Polifke da Silva (PPGM-IGEO-UFRJ)

____________________________________
D.Sc. Lino Augusto Sander de Carvalho (PPGM-IGEO-UFRJ)
 
____________________________________
D. Sc. Daniel Andres Rodriguez  (COPPE-UFRJ)








RESUMO

Alagamentos urbanos representam um desafio crescente para a cidade do Rio de Janeiro, exacerbados pela expansão urbana e pela intensificação de eventos meteorológicos extremos. A gestão de riscos, muitas vezes reativa, carece de ferramentas preditivas calibradas para a complexa realidade do município. Este trabalho analisou a relação empírica entre eventos de precipitação e a ocorrência de alagamentos, com o propósito de estabelecer limiares de chuva para subsidiar sistemas de alerta precoce. Para isso, foram integradas e analisadas duas bases de dados operacionais para o período de 2015 a 2024: os registros de precipitação do Sistema Alerta Rio e as ocorrências georreferenciadas de alagamentos do Centro de Operações Rio (COR-Rio). A metodologia envolveu a caracterização descritiva, a análise da distribuição espaço-temporal dos eventos e o desenvolvimento de limiares de Intensidade-Duração (I-D) com incorporação do Índice de Precipitação Antecedente (API) por sub-bacia hidrográfica. Os resultados da análise dos dados de ocorrências revelam padrões bem definidos: dos 4868 registros, 86,6% são do Tipo II (bolsão d'água em via), 9,6% do Tipo III (alagamento) e 3,8% do Tipo I (lâmina d'água), e a persistência cresce com a severidade: a mediana de duração é de 1,95 h (percentil 90 de 5,71 h) para os Tipos I e II e de 2,99 h (percentil 90 de 8,36 h) para o Tipo III. Temporalmente, as ocorrências concentram-se no verão (2330 eventos, 47,9%) e no final da tarde e à noite, com pico entre 18h e 20h, coincidindo com o regime de chuvas convectivas da cidade. Espacialmente, os alagamentos não são aleatórios, concentrando-se em corredores urbanos e bairros específicos como Tijuca, Centro e Botafogo. A rede de pluviômetros cobre bem o banco de ocorrências (mediana de 1,81 km até a estação mais próxima; 90% a até 3,59 km). Na escala de estação, menor declividade mediana associou-se a maior fração de registros Tipo III (ρ de Spearman = −0,711). Limiares preliminares por estação (13 estações, escala diária, abordagem de três zonas de Ramos Filho et al., 2021) resultaram em limiares inferiores de 1 h entre 5,91 e 25,11 mm/h, POD de 0,75 a 0,94 e FAR de 0,12 a 0,73 (Viana e Polifke, 2026). A precipitação foi agregada ao nível de sub-bacia por ponderação de área (interseção dos Polígonos de Thiessen com as sub-bacias hidrográficas), e o API foi calculado com coeficiente de decaimento K = 0,85 para janelas de 1 a 10 dias antecedentes. Para 38 das 55 sub-bacias identificadas no município, foram ajustados limiares com curva exponencial intermediária I = a·e^(b·API) + c, avaliados em 10 escalas temporais (15 minutos a 24 horas). Os valores de Probabilidade de Detecção (POD) variaram de 0,14 a 1,0 e a Taxa de Alarmes Falsos (FAR) entre 0,004 e 0,52, com a maioria das sub-bacias apresentando melhor desempenho com janelas de 1 a 5 dias antecedentes. A otimização do coeficiente de decaimento K — testado nos valores 0,60; 0,70; 0,75; 0,80; 0,85; 0,90 e 0,95 — revelou que K = 0,60 é o ótimo para 34% das sub-bacias, indicando drenagem rápida e memória hidrológica curta em bacias altamente urbanizadas, enquanto valores elevados (0,90–0,95) predominam em sub-bacias com corpos d'água internos. 10 sub-bacias apresentaram melhora expressiva de desempenho em relação ao K fixo em 0,85, com destaque para o Canal do Mangue (+0,083) e Arroio Fundo/Rio Grande (+0,070). Complementarmente, a separação sazonal dos limiares — aplicada individualmente para as quatro estações meteorológicas (verão DJF, outono MAM, inverno JJA e primavera SON) — reduziu a Taxa de Alarmes Falsos média de 0,757 para 0,658 no inverno (−10 pontos percentuais), estação em que 75% das sub-bacias apresentaram K ótimo de 0,60 e janela antecedente média de apenas 1,7 dias, evidenciando a rápida drenagem do sistema no período seco. Os limiares de verão foram superiores aos anuais em 77% dos casos, refletindo a maior tolerância do sistema saturado nesta estação. Os resultados demonstram que a incorporação do API com K otimizado e a diferenciação sazonal refinam os limiares de alerta ao considerar tanto a intensidade do evento quanto o estado de saturação prévia e a sazonalidade do regime hidrológico, contribuindo para a melhoria da resiliência urbana frente a eventos extremos de chuva.
Palavras-chave: Alagamentos Urbanos; Limiar de Precipitação; Precipitação Antecedente; Análise Espaço-Temporal; Sub-bacia Hidrográfica; Rio de Janeiro; Dados Operacionais.








ABSTRACT

Urban flooding represents a growing challenge for the city of Rio de Janeiro, exacerbated by urban expansion and the intensification of extreme weather events. Risk management, often reactive, lacks predictive tools calibrated for the municipality's complex reality. This study analyzed the empirical relationship between precipitation events and flooding occurrences, aiming to establish rainfall thresholds to support early warning systems. For this purpose, two operational datasets from 2015 to 2024 were integrated and analyzed: precipitation records from the Alerta Rio System and georeferenced flooding occurrences from the Rio Operations Center (COR-Rio). The methodology involved descriptive characterization, spatiotemporal analysis of the events, and the development of Intensity-Duration (I-D) thresholds incorporating the Antecedent Precipitation Index (API) at the hydrological sub-basin scale. Results from the analysis of the occurrence data reveal well-defined patterns: of the 4,868 records, 86.6% are Type II (road ponding), 9.6% Type III (street flooding) and 3.8% Type I (shallow water layer), and persistence increases with severity: median duration is 1.95 h (90th percentile 5.71 h) for Types I and II and 2.99 h (90th percentile 8.36 h) for Type III. Temporally, occurrences are concentrated in the summer (2,330 events, 47.9%) and in the late afternoon and evening, peaking between 6 PM and 8 PM, coinciding with the city's convective rainfall regime. Spatially, the flooding events are not random but are concentrated in specific urban corridors and neighborhoods such as Tijuca, Centro, and Botafogo. The rain gauge network covers the occurrence database well (median distance to the nearest gauge 1.81 km; 90% within 3.59 km). At the station scale, lower median slope was associated with a higher fraction of Type III records (Spearman rho = −0.711). Preliminary station-level thresholds (13 stations, daily scale, three-zone approach of Ramos Filho et al., 2021) yielded 1-h lower thresholds of 5.91–25.11 mm/h, POD of 0.75–0.94 and FAR of 0.12–0.73 (Viana and Polifke, 2026). Precipitation was aggregated at the sub-basin level using area-weighted Thiessen polygon intersections, and the API was computed with a decay coefficient K = 0.85 for antecedent windows of 1 to 10 days. For 38 of the 55 sub-basins identified in the municipality, thresholds were fitted using an intermediate exponential curve I = a·e^(b·API) + c, evaluated across 10 time steps (15 minutes to 24 hours). The Probability of Detection (POD) ranged from 0.14 to 1.0 and the False Alarm Ratio (FAR) from 0.004 to 0.52, with most sub-basins performing best with 1 to 5 antecedent days. The optimization of the decay coefficient K — tested across values K ∈ {0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95} — revealed that K = 0.60 is optimal for 34% of sub-basins, reflecting fast drainage and short hydrological memory in highly impervious urban catchments, while high values (0.90–0.95) dominate in sub-basins with internal water bodies. Ten sub-basins showed meaningful performance gains over the fixed K = 0.85 baseline, with the largest improvements recorded for Canal do Mangue (+0.083) and Arroio Fundo/Rio Grande (+0.070). Further, seasonal threshold separation — fitting independent parameters for each meteorological season (Summer DJF, Autumn MAM, Winter JJA, Spring SON) — reduced the mean False Alarm Ratio from 0.757 to 0.658 in winter (−10 percentage points), the season in which 75% of sub-basins favour K = 0.60 and an average antecedent window of only 1.7 days, reflecting rapid drainage during the dry period. Summer thresholds exceeded annual thresholds in 77% of cases, consistent with greater system tolerance under the wet-season saturation regime. The results demonstrate that incorporating the API with sub-basin-optimized K and seasonal differentiation refines alert thresholds by jointly accounting for event intensity, prior hydrological saturation state, and intra-annual variability, contributing to enhanced urban resilience against extreme rainfall events.
Keywords: Urban Flooding; Rainfall Threshold; Antecedent Precipitation; Spatiotemporal Analysis; Hydrological Sub-basin; Rio de Janeiro; Operational Data.






LISTA DE FIGURAS

Figura 1 – Esquematização da Metodologia ............ XX
Figura 2 – Método do Polígono de Thiessen aplicado na cidade do Rio de Janeiro ............ XX
Figura 3 – Distribuição dos tipos de ocorrência ............ XX
Figura 4 – Distribuição de duração — Tipos I e II ............ XX
Figura 5 – Distribuição de duração — Tipo III ............ XX
Figura 6 – Distribuição temporal das ocorrências ............ XX
Figura 7 – Distribuição sazonal por tipo ............ XX
Figura 8 – Distribuição horária por estação ............ XX
Figura 9 – Mapa de pontos de acúmulos d'água ............ XX
Figura 10 – Mapa de Bairros com Ocorrências de Alagamento ............ XX
Figura 11 – Densidade espacial dos registros por tipo ............ XX
Figura 12 – Densidade espacial sazonal ............ XX
Figura 13 – Polígonos de Thiessen e contagem de ocorrências ............ XX
Figura 14 – Distância à estação mais próxima ............ XX
Figura 15 – Controles topográficos: elevação, declividade e distância à drenagem ............ XX
Figura 16 – Declividade mediana por polígono vs. fração de Tipo III ............ XX
Figura 17 – Dispersão intensidade-duração da estação 24 ............ XX
Figura 18 – Zonas de alerta API por sub-bacia com K otimizado (curva exponencial I = a·e^(b·API) + c) ............ XX
Figura 19 – Limiares de Intensidade-Duração por sub-bacia com K otimizado (brutos e com tolerância) ............ XX
Figura 20 – Resumo sazonal dos limiares API: métricas de desempenho, limiares inferiores e distribuição do K ótimo por estação ............ XX
Figura 21 – Limiares de Intensidade-Duração sazonais por sub-bacia (quatro painéis: verão, outono, inverno e primavera) ............ XX
Figura 22 – Zonas de alerta API sazonais por sub-bacia (grade 10 passos de tempo × 4 estações) ............ XX


LISTA DE TABELAS

Tabela 1. Categoria de acúmulos de água em via. Fonte: COR-Rio ……………...........................................................................................................17

Tabela 2. Etapas metodológicas de limiar…………………………………………………………………………………….37

Tabela 3. Sub-bacias com melhor desempenho após otimização de K………………………………………………….XX
Tabela 4. Desempenho médio dos limiares inferiores por estação (POD, FAR e Score)…………………………….XX











SUMÁRIO

1 INTRODUÇÃO
1.1 Contextualização do Problema
1.2 Justificativa
1.3 Hipóteses e Questões de Pesquisa
1.4 Objetivos
1.4.1 Objetivo Geral
1.4.2 Objetivos Específicos
1.5 Estrutura do Trabalho
2 FUNDAMENTAÇÃO TEÓRICA
      2.1. Precipitação e sua Medição
2.1.1 Bolsões d’água: Definições, Classificações e Implicações
2.3 Regime Pluviométrico e Padrões Sazonais no Rio de Janeiro
2.4 Técnicas de Interpolação Espacial de Precipitação
2.5 Metodologias de Limiares de Precipitação                                                                     2.5.1 A Relação Intensidade-Duração de Caine (1980)                                   2.5.2 Adaptação da Abordagem I-D para Inundações Urbanas com Dados Operacionais                                                                                                           2.5.3  Análises Multivariadas para Áreas Urbanas                                                       2.5.4 Limiar com a Precipitação Antecedente                                                           2.5.5 Incerteza para limiares de chuva 
3 MATERIAIS E MÉTODOS
3.1 Área de Estudo: Município do Rio de Janeiro
3.2 Base de Dados
3.2.1 Dados Pluviométricos (Sistema Alerta Rio)
3.2.2 Registros de Ocorrência de Bolsões d’água (COR-Rio)
3.3 Aplicação do Método de Thiessen
3.4 Associação Espaço-Temporal dos Dados
3.5 Aplicação dos Limiares
3.6 Agregação Espacial por Sub-bacia Hidrográfica
3.7 Cálculo do Índice de Precipitação Antecedente (API)
3.8 Ajuste de Limiares API por Sub-bacia
3.9 Separação Sazonal dos Limiares
3.10 Análise Estatística dos Controles Topográficos e de Drenagem
3.11 Ferramentas Computacionais Utilizadas
4 RESULTADO E DISCUSSÃO
4.1 Caracterização Geral das Ocorrências de Alagamento
4.1.1 Duração e persistência dos eventos
4.2 Distribuição Temporal das Ocorrências
4.3 Distribuição Espacial das Ocorrências
4.3.1 Densidade espacial por tipo e por estação
4.3.2 Acoplamento entre registros de impacto e a rede de pluviômetros
4.3.3 Controles topográficos e de drenagem sobre a severidade
4.4 Limiares Preliminares de Intensidade-Duração por Estação
4.5 Análise API por Sub-bacia Hidrográfica
4.5.1 Cobertura Espacial e Pesos de Agregação
4.5.2 Desempenho dos Limiares API
4.5.3 Análise Sazonal dos Limiares
5 CONSIDERAÇÕES FINAIS
5.1 Conclusões
5.2 Limitações da Pesquisa
     PASSOS FUTUROS
     CRONOGRAMA
REFERÊNCIAS

1 INTRODUÇÃO

1.1 Contextualização do Problema

Os alagamentos urbanos representam desafios socioambientais enfrentados por grandes centros urbanos, particularmente aqueles caracterizados por um crescimento desordenado e infraestrutura deficiente. Diversos fatores contribuem para o risco de inundações. Chuvas muito fortes, problemas na infraestrutura (como esgoto sobrecarregado ou bueiros entupidos), e características do terreno (inclinação, altura, e a presença de prédios ou áreas impermeáveis). A localização se torna um fator importante: áreas costeiras, por exemplo, são mais vulneráveis, pois a água do mar pode transbordar durante as chuvas, piorando a situação com o aumento do nível do mar e tempestades (Agonafir et al., 2023)
Relatórios do Painel Intergovernamental sobre Mudanças Climáticas (IPCC) apontam que a expansão urbana, especialmente o crescimento desordenado, aumenta a vulnerabilidade das populações e da infraestrutura a eventos meteorológicos extremos, cujas frequência e intensidade tendem a se acentuar no cenário das mudanças climáticas (IPCC, 2022). 
O contexto brasileiro exemplifica a tendência global. Com mais de 87% de sua população vivendo em áreas urbanas, segundo o censo demográfico de 2022 (IBGE, 2023), os grandes centros urbanos do país estão suscetíveis à vulnerabilidade meteorológica, devido à escassez de infraestrutura adequada ao crescimento populacional. 
Na cidade do Rio de Janeiro, como na maioria dos grandes pólos urbanos, tais eventos são recorrentes e provocam impactos severos em diversas esferas, incluindo perdas materiais, interrupção da mobilidade urbana, comprometimento da saúde pública e, em situações mais graves, fatalidades. A vulnerabilidade da cidade é produto de uma combinação de fatores: a alta impermeabilização do solo, a ocupação de áreas de risco e uma topografia que favorece a rápida concentração do escoamento superficial. Chuvas intensas nas encostas dos maciços geram fluxos que convergem para as planícies costeiras, onde se localiza a maior parte da malha urbana.
A gestão de riscos opera, em grande parte, de forma reativa aos eventos. A ausência de limiares de precipitação calibrados para as diferentes realidades topográficas e urbanísticas do município limita a capacidade de emissão de alertas preventivos com antecedência e especificidade geográfica adequadas. A sobrecarga da infraestrutura de escoamento, em função de volumes pluviométricos excessivos, demanda abordagens analíticas que integrem dados meteorológicos, como os dados de estações pluviométricas do Alerta Rio, e dados de alagamento, como os registros de ocorrências de alagamento do Centro de Operações do Rio (COR). Tal integração permite a identificação de padrões e a definição de limiares de alerta, promovendo uma maior proteção da população e o embasamento das ações dos órgãos de defesa civil.
Atualmente, a falta de limiares de precipitação localizados e específicos dificulta a emissão de alertas prévios, o que compromete a capacidade de resposta das autoridades e da população. A aplicação do método de interpolação espacial para a rede de pluviômetros, correlacionando dados de chuva com a localização de alagamentos, oferece uma abordagem empírica para suprir essa deficiência. Essa metodologia permite mapear áreas de maior suscetibilidade e identificar padrões espaço-temporais entre a precipitação e a formação dos bolsões d'água e alagamentos. Ao desenvolver um limiar de intensidade-duração baseado em evidências locais, esta pesquisa contribuirá diretamente para a melhora da resiliência urbana frente a eventos extremos de chuva. Os resultados poderão ser incorporados em sistemas de alerta precoce, otimizando a alocação de recursos, a mobilização de equipes de emergência e a comunicação com a população, minimizando, assim, os prejuízos socioeconômicos e ambientais causados pelos alagamentos.

Estudos empíricos recentes relacionam chuva e impactos de alagamento a partir de dados operacionais ou de observações de cidadãos. Georganta et al. (2022) definiram limiares de intensidade-duração na região da Ática, na Grécia, usando chamadas ao corpo de bombeiros como proxy de inundação, com curvas inferior e superior que delimitam uma zona de condições mistas, análoga à classificação de eventos com e sem alagamento (EA/ESA) adotada aqui. Tian et al. (2019) inferiram limiares críticos em Roterdã a partir de observações de cidadãos, e DeSouza et al. (2024) incorporaram variáveis socioeconômicas e do ambiente construído em Denver. Ramos Filho et al. (2021) introduziram o Índice de Precipitação Antecedente (API) no arcabouço de limiares para o Estado de São Paulo, reduzindo alarmes falsos. Até onde se sabe, este trabalho, em seus resultados publicados em Viana e Polifke (2026), é uma das primeiras avaliações em escala de cidade no Brasil a integrar observações de pluviômetros em alta resolução temporal a registros georreferenciados de alagamento classificados operacionalmente em três níveis de severidade, estabelecendo um arcabouço reprodutível de pareamento chuva–impacto. A dissertação o estende com limiares por sub-bacia hidrográfica, otimização do coeficiente de decaimento do API e separação sazonal.


1.4 Objetivos

1.4.1 Objetivo Geral

Investigar a relação entre os eventos de precipitação e a ocorrência de alagamentos no município do Rio de Janeiro, a partir da integração de dados do Alerta Rio e do Centro de Operações da Prefeitura do Rio de Janeiro (COR-Rio), com o propósito de estabelecer relações empíricas utilizando limiares de chuva que possam subsidiar sistemas de alerta precoce e a gestão de riscos hidrológicos.

1.4.2 Objetivos Específicos

Caracterizar a espacialização dos bolsões na cidade do Rio de Janeiro, identificando as áreas mais recorrentes, a distribuição por classe de severidade (Tipos I, II e III) e suas características geográficas, topográficas e urbanísticas.
Analisar a distribuição espacial e temporal dos bolsões em correlação com os padrões de chuva, utilizando técnicas de interpolação espacial para estimar a precipitação em locais não monitorados.
Estabelecer limiares de intensidade-duração da precipitação que servem como gatilho para a ocorrência dos alagamentos, considerando as particularidades das diferentes regiões da cidade, definindo curvas críticas para cada área de influência dos pluviômetros, primeiro por pluviômetro e depois por sub-bacia hidrográfica, com condicionamento pela precipitação antecedente.
Avaliar a influência da precipitação antecedente na duração dos bolsões d'água, para quantificar a relação entre a saturação do sistema e o tempo de permanência dos alagamentos.



2 FUNDAMENTAÇÃO TEÓRICA

2.1  Precipitação, sua Medição e Classificação de Acúmulos d'Água

Geralmente, alagamentos são desencadeados por eventos de chuva extremos em áreas com problemas de drenagem, como ocorre em vias urbanas. Para mitigar esses impactos, com métodos de controle não estruturais, cidades e regiões metropolitanas globalmente empregam dados de sensores para emitir alertas e implementar ações preventivas. Entre os equipamentos mais comuns está o pluviômetro, um sensor que fornece informações pontuais, específicas e factuais sobre a chuva. Esses sensores, em geral, são instalados em conjunto, formando uma rede para monitoramento (SIMOYAMA,2023)
Entretanto, para monitorar através de câmeras e gerenciar os impactos na cidade do Rio de Janeiro, o COR-Rio adota uma terminologia específica para classificar os diferentes tipos de acúmulo de água nas vias urbanas, com base nos impactos sobre a circulação de pedestres e veículos.
A categoria "bolsão d'água" refere-se a situações em que o pedestre é obrigado a entrar na água para atravessar a via, embora o tráfego de veículos leves seja possível, ainda que dificultado. Já a categoria “alagamento” é caracterizada por impedir completamente o trânsito de veículos leves, sendo, portanto, um evento de maior severidade.
Além dessas categorias, o COR-Rio classifica também as poças, definidas como pequenos acúmulos de água resultantes de imperfeições na pista, que não comprometem significativamente a mobilidade. Em contrapartida, as categorias “enchente”, “inundação” e “enxurrada” referem-se a acúmulos de grande porte, com maior potencial de impacto urbano.
O protocolo operacional vigente diante da ocorrência de bolsões d'água prevê a drenagem natural do volume acumulado por meio dos sistemas de escoamento pluvial. Quando esse processo não ocorre de forma satisfatória, a Companhia Municipal de Limpeza Urbana (Comlurb) é acionada para realizar a limpeza da via e verificar a necessidade de desobstrução dos ralos pluviais.

Tabela 1. Categoria de acúmulos de água em vias. Fonte: COR-Rio



2.3 Regime Pluviométrico e Padrões Sazonais no Rio de Janeiro

A compreensão da relação entre chuva e alagamentos no Rio de Janeiro exige, primeiramente, o conhecimento do regime pluviométrico local. A cidade apresenta uma forte variação sazonal. O trimestre de novembro a janeiro concentra os maiores volumes de chuva, devido à intensificação da atuação de sistemas convectivos associados ao aquecimento superficial e à circulação marítima mais vigorosa (DERECZYNSKI et al., 2009). Em contrapartida, o período de inverno, compreendido entre junho e agosto, apresenta os menores totais pluviométricos, resultado da menor frequência de sistemas frontais e convectivos.
Particularmente, o mês de setembro destaca-se por um pico de precipitação na região do Sumaré, revelando um padrão pluviométrico em escala local. Essa anomalia pode estar relacionada à topografia específica da região e às condições atmosféricas locais.
A distribuição da precipitação ao longo do dia varia conforme a estação do ano. Durante a primavera e o verão, as chuvas ocorrem majoritariamente no período da tarde e da noite, devido ao aquecimento diurno da superfície e à intensificação da brisa marítima (DERECZYNSKI et al., 2009). Já no outono e inverno, a precipitação apresenta uma distribuição mais uniforme ao longo do dia, com predominância de eventos associados à passagem de frentes frias.

2.4 Técnicas de Interpolação Espacial de Precipitação

As redes de pluviômetros são uma referência valiosa para validar dados de precipitação. No entanto, sua limitação reside na capacidade de fornecer medições apenas em locais específicos, não conseguindo representar a distribuição espacial da precipitação em áreas maiores, como uma cidade ou uma bacia hidrográfica. Por outro lado, imagens de radar e satélite oferecem dados espacialmente contínuos, mas carecem de continuidade temporal. Para suprir essa lacuna, a interpolação espacial pode ser usada para estimar a precipitação em pontos desconhecidos a partir dos dados coletados pelos pluviômetros dentro de uma área (SIMOYAMA, 2023). Assim, para estudos que necessitam do volume de chuva para áreas vizinhas de pluviômetros, como em eventos de inundações, alagamentos e vazão de bacia hidrográfica, a análise de interpolação espacial pode ser utilizada.
Múltiplos estudos, que comparam diferentes métodos de interpolação espacial, afirmam que a escolha do método depende do objetivo do estudo, a variabilidade climatológica da região, a escala do tempo, resolução espacial desejada e o contexto territorial da região, como a densidade das redes de pluviômetros, a topografia, área rural ou urbana etc (BORGES et al. 2016).
Os métodos de interpolação podem ser classificados em duas grandes categorias: determinísticos e geoestatísticos. Os métodos determinísticos utilizam funções matemáticas para criar superfícies a partir dos pontos medidos, com base em critérios de semelhança ou grau de suavização. Já os métodos geoestatísticos, fundamentados na teoria das variáveis regionalizadas, incorporam a autocorrelação espacial dos dados para realizar as estimativas. A seguir, são descritos três dos métodos mais consolidados na literatura, em ordem crescente de complexidade: Polígonos de Thiessen, Ponderação pelo Inverso da Distância (IDW) e Krigagem.
O método dos Polígonos de Thiessen, também conhecido como método do polígono de vizinhança mais próxima, é um dos interpoladores mais simples e diretos. Seu princípio baseia-se na definição de áreas de influência para cada estação pluviométrica. Para qualquer ponto dentro de um polígono, o valor de precipitação estimado é simplesmente o valor medido na estação contida nesse mesmo polígono (THIESSEN, 1911). Sua principal vantagem reside na simplicidade conceitual e na baixa exigência computacional, sendo facilmente implementado. No entanto, sua maior limitação é a geração de uma superfície descontínua, com transições abruptas e artificiais nas bordas dos polígonos, o que não representa a variabilidade gradual da precipitação na natureza.
A Ponderação pelo Inverso da Distância (IDW), é um método determinístico que opera sob a premissa da Primeira Lei da Geografia de Tobler: "tudo está relacionado com tudo, mas coisas próximas estão mais relacionadas do que coisas distantes". O valor estimado para um ponto não medido é calculado como uma média ponderada dos valores das estações vizinhas, onde o peso atribuído a cada estação é inversamente proporcional a uma potência de sua distância até o ponto de interesse (SHEPARD, 1968). A principal vantagem do IDW é sua natureza intuitiva e a capacidade de gerar uma superfície contínua e mais suave que a dos Polígonos de Thiessen. Contudo, o método apresenta limitações significativas. A escolha do expoente da distância é subjetiva e pode alterar drasticamente o resultado. Ademais, o IDW tende a produzir o chamado "efeito olho de boi" (bull's-eye effect) ao redor das estações, e é incapaz de estimar valores superiores ao máximo ou inferiores ao mínimo observado na amostra de dados, o que pode subestimar picos de precipitação.
Finalmente, a Krigagem representa a abordagem geoestatística mais robusta para a interpolação espacial. Diferentemente dos métodos determinísticos, seu princípio não se baseia apenas na distância, mas na estrutura de autocorrelação espacial dos dados, quantificada por meio do semivariograma. O semivariograma modela o grau de dependência espacial entre as amostras e é utilizado para calcular os pesos ótimos que resultam na melhor estimativa linear não enviesada (ISAAKS; SRIVASTAVA, 1989). A principal vantagem da Krigagem é sua fundamentação estatística, que não apenas fornece uma estimativa, mas também uma medida da incerteza associada a essa estimativa (a variância da krigagem). Além disso, variações como a Krigagem Universal podem incorporar tendências (como o efeito da altitude), e a Co-krigagem pode utilizar variáveis secundárias correlacionadas para melhorar a estimativa (Abo-Monasar & Al-Zahrani, 2014). Suas desvantagens, no entanto, residem na sua complexidade teórica e operacional. O método exige um número razoável de dados para a construção de um semivariograma confiável, e a modelagem do mesmo envolve um grau de subjetividade. 

2.5. Metodologias de Limiares de Precipitação

Limiares de precipitação podem ser utilizados como uma estratégia para criação de sistemas de alertas para desastres hidrológicos urbanos. Podendo correlacionar a relação entre a chuva e ocorrências de alagamentos. Ajudando a tomada de decisão de cidades, mobilizações de emergência e regras operacionais. Dada a sua importância, a literatura científica sobre o tema é extensa e abrange diversas abordagens metodológicas.
A escolha por uma abordagem empírica para a definição de limiares de precipitação, deve ser fundamentada não apenas em seus parâmetros, mas também em uma compreensão clara de suas alternativas. A literatura científica classifica as metodologias de definição de limiares em um espectro que vai do puramente estatístico ao fisicamente baseado. Demonstrar conhecimento sobre esse espectro é crucial para validar a escolha metodológica como uma decisão informada e adequada ao problema e aos dados disponíveis.
O artigo de Montesarchio et al. (2015), oferece uma análise comparativa direta e detalhada que serve como um guia para essa contextualização. O estudo se propôs a comparar explicitamente o desempenho de três famílias de métodos para a definição de limiares de inundação, aplicando-as a três bacias hidrográficas na Itália. As abordagens analisadas foram:
Método Empírico: Baseado na análise de dados históricos de chuva e inundações para traçar uma curva de lei de potência (similar à de Caine) que separa eventos com e sem desastres. Sua principal vantagem é a simplicidade e a baixa exigência de dados.
Método Hidrológico: Utiliza um modelo hidrológico calibrado (no caso, o HEC-HMS) para determinar, por meio de simulações inversas, qual a quantidade e o padrão de chuva necessários para gerar uma vazão crítica (de inundação) em um ponto específico da bacia. Sua vantagem é a representação mais realista dos processos físicos.
Método Probabilístico: Emprega a teoria da decisão Bayesiana e a teoria da entropia para definir um limiar que minimiza um "risco" ou "custo" esperado, considerando as probabilidades de acertos, alarmes falsos e falhas. Sua vantagem é a quantificação explícita da incerteza.
Os resultados da comparação mostraram que cada método possui um balanço distinto entre precisão e complexidade. O método probabilístico (entropia de risco) apresentou o melhor desempenho geral, com a maior taxa de sucesso e a menor taxa de alarmes falsos. Contudo, é o mais complexo de implementar. O método hidrológico também teve um bom desempenho, mas depende criticamente da disponibilidade de dados para calibração. O método empírico, embora o mais simples, mostrou-se eficaz, especialmente quando a disponibilidade de dados é limitada. A principal conclusão do artigo é que não existe um método universalmente "melhor"; a escolha depende do objetivo, do contexto e, fundamentalmente, da qualidade e quantidade dos dados disponíveis.
Complementando essa visão, a revisão sistemática de Henao Salgado & Zambrano Nájera (2022), reforça e atualiza essa classificação. Analisando 19 estudos de caso recentes, as autoras categorizam os métodos em quatro tipos: empírico, hidrológico/hidrodinâmico, probabilístico e composto (que combina elementos dos outros). A revisão confirma que, embora os modelos hidrodinâmicos sejam considerados mais robustos por sua base física, os métodos empíricos continuam sendo essenciais e amplamente utilizados, especialmente como uma primeira aproximação, em contextos urbanos complexos ou em cenários com dados limitados.
A abordagem empírica é a mais direta, operacionalmente viável e cientificamente validada para atingir os objetivos propostos. A utilização de uma método de alerta de inundação baseada em limiares de precipitação de um rede de pluviômetros geram uma vantagem operacional. Nesse contexto, a precipitação é o principal gatilho para alagamentos urbanos. Eles se baseiam na comparação direta da chuva observada com valores de referência pré-definidos, gerando uma resposta binária, limiar excedido ou não. Essa simplicidade permite que tomadores de decisão atuem rapidamente, sem a necessidade de formação técnica aprofundada em modelagem hidrológica (Montesarchio et al., 2015). No entanto, a eficácia de um sistema de alerta depende da capacidade de traduzir esses dados pontuais em ações práticas.

2.5.1 A Relação Intensidade-Duração de Caine (1980)

O ponto de partida para a análise de limiares empíricos de precipitação é o trabalho de Nel Caine, publicado em 1980, intitulado "The Rainfall Intensity: Duration Control of Shallow Landslides and Debris Flows". O problema que Caine se propôs a resolver foi a ausência de um critério quantitativo e generalizável para definir a "chuva crítica" capaz de deflagrar deslizamentos de terra superficiais e fluxos de detritos. Ele partiu da premissa de que o gatilho para esses eventos não era simplesmente a chuva total acumulada, nem uma intensidade instantânea máxima, mas sim uma combinação funcional de intensidade e duração.
O resultado principal do estudo foi a definição de uma curva-limite que separa, no gráfico I-D, as condições de chuva que resultaram em deslizamentos daquelas que, presumivelmente, não o fariam. Essa fronteira foi expressa pela equação de lei de potência:

I = α *D- β   

Onde (I) é a intensidade da chuva (mm/h), (D) é a duração (h), e (α) e (β) são parâmetros empíricos que definem a posição e a inclinação da curva que separa os eventos que deflagraram desastres daqueles que não o fizeram.

2.5.2 Adaptação da Abordagem I-D para Inundações Urbanas com Dados Operacionais

A estrutura conceitual de Caine (1980), embora fundamental, foi desenvolvida para um contexto de deslizamentos. A sua aplicação em sistemas de alerta para inundações urbanas exigiu adaptações, principalmente no que diz respeito à fonte de dados utilizada para validar a ocorrência dos desastres. Estudos mais recentes passaram a utilizar dados operacionais de alta frequência, gerados por agências municipais e serviços de emergência, para calibrar limiares locais e específicos, tornando-os mais representativos da realidade urbana.
Um exemplo dessa abordagem é o trabalho de Georganta et al. (2022), que definiu limiares de precipitação para a identificação de inundações na região da Ática, na Grécia. O problema central do estudo era atualizar e refinar os limiares existentes, utilizando um período de dados mais longo (2005-2017) e uma metodologia mais robusta. A principal contribuição metodológica foi o uso de dados do Corpo de Bombeiros Helênico como um proxy para a ocorrência de inundações. Os autores estabeleceram um critério estatístico para definir um "dia de inundação": um dia era classificado como tal se o número de chamadas de emergência relacionadas a inundações em uma determinada sub-bacia excedesse um valor limiar (calculado como o percentil 95 do número de chamadas diárias, resultando em aproximadamente 6 chamadas/dia). Com essa classificação, cada evento de chuva, identificado a partir de uma rede de 17 pluviômetros, pôde ser rotulado como "indutor de inundação" ou "não indutor de inundação". Ao plotar todos os eventos em um gráfico I-D, os autores definiram duas curvas de limiar, em vez de apenas uma. A curva inferior separava os eventos que certamente não causariam inundações, enquanto a curva superior identificava as condições de chuva acima das quais as inundações eram altamente prováveis. O espaço entre as duas curvas foi definido como uma zona de "condições mistas", onde a ocorrência de inundações é incerta e depende de outros fatores locais. 
Na mesma linha de pesquisa é apresentada por Tian et al. (2019), que inferiram limiares de precipitação para inundações pluviais urbanas a partir de observações de cidadãos em Roterdã. O desafio era extrair um sinal claro de um banco de dados massivo (70.000 relatos de inundações por cidadãos ao longo de 10 anos), que, por sua natureza, contém mais ruído e incerteza do que dados oficiais. Para isso, os autores correlacionaram os dias com alto número de relatos (>20 relatos/dia) com dados de radar de alta resolução espacial e temporal. Em vez de um ajuste visual de curvas, a metodologia empregou modelos de aprendizado de máquina (árvores de decisão) para identificar objetivamente quais características da chuva melhor separavam os dias com e sem inundação. Os modelos foram treinados usando as intensidades de pico de chuva em nove escalas temporais diferentes, de 5 minutos a 24 horas. O resultado mais significativo foi que os modelos de árvore de decisão, de forma consistente, selecionaram uma combinação de intensidades de chuva de curta duração (como 5 minutos) e de longa duração (como 24 horas) como os preditores mais importantes. Essa descoberta fornece uma prova quantitativa de que tanto o pico de intensidade (o "impacto" imediato da chuva) quanto o volume acumulado (a "saturação" do sistema) são cruciais para o gatilho de inundações urbanas. 

2.5.3  Análises Multivariadas para Áreas Urbanas

Apesar da ampla aplicação dos limiares baseados em chuva, a abordagem carrega uma premissa implícita: a de que a precipitação é o único fator determinante para a ocorrência de alagamentos. No entanto, o ambiente urbano é um sistema complexo onde a vulnerabilidade a inundações é modulada por uma interação de fatores meteorológicos, de infraestrutura e sociais. O trabalho de DeSouza et al. (2024), aborda essa questão de forma crítica e detalhada, para a necessidade de análises multivariadas.
O estudo, realizado na cidade de Denver, Colorado, partiu de uma causa: uma análise inicial para estabelecer um limiar de precipitação de variável única, similar às abordagens clássicas, apresentou um desempenho muito baixo. Utilizando o Coeficiente de Correlação de Matthews (MCC) como métrica de desempenho, os autores descobriram que nenhum limiar de intensidade ou duração da chuva conseguia distinguir de forma confiável entre tempestades que geraram relatos de inundação e aquelas que não o fizeram. O melhor desempenho obtido foi próximo ao de uma previsão aleatória, indicando que, para Denver, a chuva por si só era um preditor insuficiente.
Diante dessa limitação, a metodologia avançou para uma abordagem multivariada, utilizando um modelo de regressão logística. O objetivo era modelar a probabilidade de uma tempestade resultar em um relato de inundação, considerando um conjunto diversificado de variáveis preditoras. Essas variáveis foram agrupadas em três categorias: (I) Características da Tempestade: Intensidade máxima de precipitação em 5 minutos, profundidade total e duração da tempestade, (II) Características do Ambiente Construído: Densidade da tubulação de águas pluviais e porcentagem de área impermeável, (III) Características Sociais: Densidade populacional e renda média do setor censitário.
Os resultados da regressão logística representam a principal contribuição do artigo. A análise identificou que a intensidade máxima de precipitação em 5 minutos é o preditor mais forte, confirmando a importância do pico de intensidade como gatilho. No entanto, a densidade populacional emergiu como o segundo preditor mais forte, com um coeficiente de magnitude quase tão grande quanto o da intensidade da chuva. Outras variáveis significativas, em ordem de importância, foram a profundidade da tempestade, a duração, a renda média e a densidade da tubulação.
As variações nos limiares que serão encontradas entre as diferentes áreas de influência dos pluviômetros poderão ser explicadas não apenas por diferenças na chuva ou na topografia, mas também por fatores socioeconômicos e de infraestrutura. O trabalho de DeSousa et al. (2024) justifica a necessidade de desenvolver limiares locais e específicos, pois prova que a vulnerabilidade a alagamentos é uma função de características que variam espacialmente pela cidade.

2.5.4 Limiar com a Precipitação Antecedente

Uma limitação da abordagem de Intensidade-Duração (I-D) é que ela analisa cada evento de chuva como um episódio isolado, desconsiderando as condições de umidade pré-existentes no sistema hidrológico. Intuitivamente, um solo já saturado por chuvas recentes ou um sistema de drenagem urbana que ainda não escoou completamente um evento anterior atingirá sua capacidade crítica com um volume de chuva subsequente menor. Para incorporar essa "memória" do sistema e refinar fisicamente os modelos empíricos é a inclusão da Precipitação Antecedente (API).
O estudo de Ramos Filho et al. (2021), apresenta uma aplicação conceito. O problema que os autores buscaram resolver foi a alta incerteza e o número significativo de alarmes falsos que ocorrem na "zona de condições mistas",  a área entre os limiares superior e inferior nos gráficos I-D, onde a ocorrência de inundações é ambígua.
A metodologia proposta vai além de simplesmente adicionar a API como uma terceira variável em um gráfico 3D. O estudo introduz um "limiar intermediário" dinâmico, cuja posição depende das condições antecedentes. Esse limiar é definido por uma curva exponencial que relaciona a intensidade de pico da chuva (I) com o valor da API, geralmente na forma:

I = a ⋅ e(b ⋅ API)+ c

Onde (a), (b) e (c) são constantes ajustadas empiricamente. Essa abordagem permite que o limiar que separa as condições de inundação e não inundação se mova: para uma API baixa (sistema seco), uma intensidade de chuva maior é necessária para cruzar o limiar; para uma API alta (sistema úmido), uma intensidade de chuva muito menor já é suficiente para deflagrar um alerta. A análise foi aplicada a um banco de dados de inundações e chuvas no estado de São Paulo, testando a correlação para diferentes janelas de tempo de intensidade de pico (de 10 minutos a 24 horas) e diferentes períodos de cálculo da API (de 1 a 10 dias).
Os resultados demonstraram a eficácia da abordagem. A inclusão da API e da curva exponencial intermediária melhorou significativamente o desempenho preditivo dos limiares. Para inundações, a melhor correlação foi encontrada entre a intensidade de pico de 8 horas e a API de 8 dias, resultando em uma Probabilidade de Detecção (POD) de 81% e um Valor Preditivo Positivo (PPV) de 82%. Esses valores representam um aumento médio de 14% na POD em comparação com os limiares que não consideram a API. Além disso, a metodologia conseguiu excluir corretamente 63% das não ocorrências da zona de incerteza, reduzindo drasticamente o potencial de alarmes falsos.
.A análise de Ramos Filho et al. (2021) justifica por que a inclusão da API é uma validação necessária para aumentar a precisão dos limiares de alerta. A abordagem de definir curvas I-D que variam em função da API é um refinamento que pode explicar por que, em ambientes urbanos, chuvas de intensidade aparentemente moderada por vezes causam grandes alagamentos, elas podem estar ocorrendo sobre um sistema já saturado por eventos de chuva anteriores.

2.5.5 Incerteza para limiares de chuva 

A qualidade de qualquer limiar de precipitação, independentemente do método estatístico utilizado para derivá-lo, é criticamente dependente da qualidade e da representatividade dos dados de chuva que o alimentam. A literatura recente tem se aprofundado nas nuances relacionadas às fontes de dados (pluviômetros, satélites, radar) e à escala espacial da análise, destacando como essas escolhas metodológicas impactam diretamente o resultado final.
O estudo de Kampf et al. (2018), embora realizado em um contexto climático distinto (regiões áridas do Arizona), oferece conclusões de relevância sobre a escala espacial da medição de chuva. O problema central investigado foi como a escolha da fonte de dados de chuva, um único pluviômetro mais próximo versus a média de uma rede de pluviômetros ou dados de radar que afeta os limiares de precipitação para a geração de escoamento. A metodologia consistiu em comparar os limiares calculados usando diferentes fontes de dados para bacias hidrográficas de tamanhos variados.
O resultado mais importante do estudo foi a demonstração quantitativa de que o uso de um único pluviômetro é adequado apenas para bacias hidrográficas muito pequenas (geralmente <1 km²). Para áreas maiores, o uso de um único ponto de medição tende a superestimar significativamente o limiar necessário para gerar escoamento. Isso ocorre porque tempestades, especialmente as convectivas, são espacialmente heterogêneas, e um único pluviômetro pode não capturar a chuva que caiu em outras partes da bacia. A conclusão dos autores é que, para bacias maiores, é essencial utilizar uma média da rede de pluviômetros ou dados de radar para obter uma estimativa espacialmente representativa da chuva. 
Aprofundando a questão das fontes de dados, o trabalho de Rossi et al. (2017), foca na comparação entre limiares derivados de pluviômetros e de satélites, além de propor métodos para quantificar a incerteza. O estudo foi motivado pela crescente disponibilidade de estimativas de chuva por satélite e pela necessidade de avaliar sua utilidade para a previsão de desastres. A metodologia envolveu a definição de limiares para deslizamentos na região da Úmbria, Itália, usando três métodos estatísticos distintos (Mínimos Quadrados, Regressão Quantílica e Mínimos Quadrados Não Lineares) e duas fontes de dados: uma rede de 60 pluviômetros e estimativas do satélite TRMM.
Os resultados mostraram consistentemente que os limiares derivados de dados de satélite eram mais baixos do que os derivados de pluviômetros. Essa diferença é explicada pela tendência conhecida dos satélites de subestimarem a intensidade de chuvas fortes e localizadas. O estudo também concluiu que o método de Mínimos Quadrados Não Lineares (NLS) foi o mais robusto para ajustar as curvas de limiar aos dados. A principal contribuição deste artigo para a presente dissertação é o enriquecimento da discussão sobre as limitações e incertezas dos dados. Embora este trabalho utilize uma rede de pluviômetros, a análise de Rossi et al. (2017) destaca que mesmo essa fonte de dados não é perfeita e que a densidade da rede é um fator crítico. 
























3 MATERIAIS E MÉTODOS

Esta seção detalha os materiais e métodos empregados para a análise de eventos de chuva e alagamentos urbanos no município do Rio de Janeiro. Descreve-se a área de estudo, as bases de dados utilizadas, as ferramentas computacionais, os procedimentos de tratamento e pré-processamento dos dados, a técnica de análise espacial para a rede de pluviômetros aplicada aos registros de inundação e os respectivos limiares de alagamentos (Figura 1).



*[FIGURA PENDENTE — diagrama/fluxograma de metodologia ainda não gerado]*

                           Figura 1. Esquematização da Metodologia



3.1 Área de Estudo: Município do Rio de Janeiro
O presente estudo tem como foco a cidade do Rio de Janeiro, localizada na região Sudeste do Brasil. A cidade possui uma geografia caracterizada por uma extensa faixa litorânea, maciços costeiros, planícies e bacias hidrográficas internas, que influenciam os padrões de precipitação e a suscetibilidade a inundações. Com uma alta densidade populacional  5.174,60 hab/km² e urbanização intensa, particularmente em vias públicas, o Rio de Janeiro enfrenta eventos recorrentes de chuvas extremas.

3.2 Base de Dados

Este estudo adota uma abordagem quantitativa e descritiva para investigar a relação entre os volumes de precipitação e a ocorrência de alagamentos na cidade do Rio de Janeiro. Para isso, foram utilizados dados primários provenientes de duas fontes principais: o COR-Rio e o sistema Alerta Rio.
Os dados de alagamentos foram obtidos junto ao COR-Rio, que mantém um banco de informações georreferenciadas com registros de eventos de acúmulo de água, classificados segundo sua severidade (poças, bolsões, alagamentos e enchentes) e com indicação de data, hora e localização. Esses dados compreendem registros de eventos ocorridos em diferentes regiões do município ao longo do período de análise.
Em paralelo, foram coletados os dados pluviométricos disponibilizados pelo sistema Alerta Rio, composto por uma rede de pluviômetros automáticos distribuídos em pelos bairros da cidade. Esses instrumentos fornecem medições contínuas e de alta resolução temporal da precipitação acumulada, permitindo a identificação de períodos de chuvas intensas.



3.2.1 Dados Pluviométricos (Sistema Alerta Rio)
Os dados de precipitação foram obtidos do Sistema Alerta Rio, mantido pela Fundação Instituto de Geotécnica do Município do Rio de Janeiro (Geo-Rio). Esta base de dados consiste em registros de acumulado de chuva em diferentes intervalos temporais, coletados por uma rede de estações pluviométricas distribuídas pelo município. Para este estudo, foram utilizados dados de precipitação acumulada a cada 15 minutos, provenientes de 33 estações pluviométricas. A seleção das estações baseou-se na disponibilidade de medições. As informações cadastrais das estações, como identificador, nome, coordenadas geográficas (latitude e longitude) e cota, também foram disponibilizadas pelo Alerta Rio e utilizadas para georreferenciar os dados e durante a aplicação de métodos de espacialização da chuva. A série histórica original dos dados brutos compreende um período extenso, sendo que, para as análises de eventos de chuva e correlações com ocorrências de alagamento, considerou-se o período coberto pelo banco de ocorrências validado (10/04/2015 a 26/03/2024). Após aplicar os requisitos de chuva e de dados antecedentes da análise do Índice de Precipitação Antecedente (API), o conjunto final estação-dia chuva–impacto abrange de 16/04/2015 a 27/03/2024. Para a análise de limiares por API em escala diária por estação, utilizou-se um subconjunto de 13 pluviômetros com disponibilidade de dados adequada e correspondência espacial com o banco de ocorrências.
A série temporal contínua foi segmentada em eventos de chuva discretos para permitir a análise de Intensidade-Duração. Um evento de chuva foi definido como um período com registros de precipitação contínuos, separado do evento seguinte por um período seco de, no mínimo, 6 horas. Para cada evento de chuva identificado em cada estação, foram calculados dois parâmetros fundamentais:
Duração (D): O tempo total, em horas, desde o primeiro até o último registro de chuva do evento.
Intensidade Máxima (I): A maior taxa de precipitação registrada durante o evento, calculada como o maior acumulado de chuva em um intervalo de 1 hora (quatro medições consecutivas de 15 minutos), expressa em mm/h.

3.2.2 Registros de Ocorrência de Bolsões d’água (COR-Rio)
Os registros de ocorrências relacionadas a alagamentos e inundações foram fornecidos pelo Centro de Operações Rio (COR-Rio), órgão responsável pelo monitoramento e gerenciamento de eventos na cidade. Esses registros incluem informações como tipo de ocorrência, localização (bairro, coordenadas geográficas), data e hora de início e fim do evento, descrição e, em alguns casos, classificação de gravidade e prazo para solução. A base de dados de ocorrências, fornecida pelo COR-Rio, continha um total de 87620 registros para o período analisado, que estende-se de 10/04/2015 a 26/03/2024. Foram selecionados os 4868 registros relacionados a acúmulo de água em via, agrupados em três classes de severidade operacional, conforme o protocolo do COR-Rio: Tipo I, lâmina d'água (0 a 15 cm), acúmulo raso com baixo impacto na mobilidade; Tipo II, bolsão d'água em via (15 a 30 cm), em que o tráfego de veículos leves é possível, porém dificultado, e o pedestre precisa entrar na água para atravessar; e Tipo III, alagamento (30 a 50 cm), que impede a circulação de veículos leves. O banco descritivo contém 185 registros Tipo I (3,8%), 4217 Tipo II (86,6%) e 466 Tipo III (9,6%), e é usado na distribuição por tipo, duração, padrões temporais e horários, densidade espacial, pontos críticos e distância aos pluviômetros (Seções 4.1 a 4.3).

Para a análise diária EA/ESA (Seção 4.4) e a análise topográfica e de drenagem Tipo II/Tipo III (Seção 4.3.3), adotou-se um subconjunto mais restrito de ocorrências de alagamento: os registros de bolsão d'água em via foram mantidos como Tipo II, e os de alagamento, enchente e alagamentos e enchentes combinados foram agrupados como Tipo III. Os registros de lâmina d'água foram excluídos por representarem acúmulo raso e não integrarem a definição validada de ocorrência de alagamento usada na pareação chuva–impacto, e outras categorias hidrológicas sem relação direta com impactos pluviais em vias também foram excluídas. Após esse filtro, 4683 registros foram retidos do banco descritivo de 4868 (excluídos os 185 registros de lâmina d'água); desses, 333 não possuíam coordenadas geográficas válidas, restando 4350 georreferenciados, dos quais 4346 foram associados espacialmente aos polígonos de Thiessen (os 4 registros restantes, todos Tipo II, ficaram fora dos polígonos). O conjunto final Tipo II/Tipo III da análise topográfica e de drenagem foi, portanto, de 3918 registros Tipo II e 428 Tipo III, totalizando 4346. O banco descritivo de 4868 registros, usado nas Seções 4.1 a 4.3.2, é distinto desse subconjunto, e a definição restrita não altera a caracterização descritiva.
A limpeza de dados realizada removeu registros duplicados (mesmo local e horário de início) e ocorrências que não possuíam coordenadas geográficas válidas. Para cada ocorrência, a duração do alagamento foi calculada como a diferença entre o horário de fim e o horário de início do registro, fornecendo uma métrica da persistência do evento.

3.3 Aplicação do Método de Thiessen

O método dos Polígonos de Thiessen foi escolhido devido à sua simplicidade e eficácia em atribuir uma área de influência a cada ponto de medição de forma determinística. Essa abordagem é adequada para a finalidade deste estudo, que busca associar cada ocorrência de alagamento ao pluviômetro mais próximo e representativo.
Neste estudo, os polígonos de Thiessen foram gerados de forma estática, ou seja, utilizando o conjunto de estações pluviométricas ativas e com dados precipitação disponíveis durante o período de análise. As coordenadas (projetadas) das estações serviram como base para a geração dos diagramas de Voronoi. Os polígonos resultantes foram então formatados dentro do limite municipal do Rio de Janeiro, garantindo que apenas as áreas de influência dentro da cidade fossem consideradas.


*[FIGURA PENDENTE — mapa dos Polígonos de Thiessen ainda não gerado; dado geoespacial disponível em artigo/dados_figuras/thiessen_polygons_rio.gpkg]*

Figura 2. Método do Polígono de Thiessen aplicado na cidade do Rio de Janeiro 

3.4. Associação Espaço-Temporal dos Dados

Após o tratamento individual, as bases de dados de chuva e de alagamentos foram associadas para estabelecer uma relação de causa e efeito. O processo de associação foi realizado em duas etapas:
Associação Espacial: Cada registro de alagamento georreferenciado foi associado ao Polígono de Thiessen em que estava contido. Dessa forma, cada alagamento foi vinculado a um único pluviômetro de influência.
Associação Temporal: Um evento de chuva foi considerado o gatilho para um alagamento se o horário de início do alagamento ocorreu durante o período do evento de chuva. Este procedimento resultou em um banco de dados unificado, onde cada evento de alagamento foi pareado com as características (Intensidade e Duração) do evento de chuva que o provocou.


3.5 Aplicação dos Limiares

Os limiares por pluviômetro seguem a classificação de eventos de Georganta et al. (2022) e a abordagem de três zonas de Ramos Filho et al. (2021), conforme adotado em Viana e Polifke (2026). A relação de lei de potência I = α·D^(−β) de Caine (1980) (Seção 2.5.1) permanece como referência conceitual. O procedimento foi o seguinte:

Classificação dos eventos (EA/ESA): com base na associação espaço-temporal da seção 3.4, cada evento de chuva de 6 h foi classificado como Evento com Alagamento (EA) quando resultou em pelo menos um registro de alagamento na área de influência da estação, e como Evento sem Alagamento (ESA) caso contrário.

Variante diária: para a derivação dos limiares, a unidade passou a ser a estação-dia. Cada estação-dia com acumulado de pelo menos 10 mm foi avaliada com as intensidades de pico em dez janelas de duração (15 min, 30 min, 1, 2, 3, 6, 8, 10, 12 e 24 h) e classificada como EA quando houve pelo menos quatro ocorrências relacionadas a alagamento (subconjunto Tipo II e III, seção 3.2.2) na área de influência da estação no dia; critério mais rígido que o de uma ocorrência da pareação de 6 h, adequado à resolução temporal mais grosseira da unidade diária. A análise abrangeu 13 estações.

Limiares de três zonas: para cada estação e janela de duração, um limiar de tolerância superior (percentil 99 das intensidades ESA) e um limiar de tolerância inferior (percentil 5 das intensidades EA) delimitam uma zona incondicional de alagamento, uma zona incondicional de não alagamento e uma zona intermediária de incerteza. Nessa zona, a classificação é condicionada ao Índice de Precipitação Antecedente (API) por uma curva exponencial I = a·e^(b·API) + c, cujos parâmetros são específicos de cada estação e duração (Seções 3.7 e 3.8).





Tabela 2. Quadro de etapas metodológicas de limiar

Etapa 1: Preparação e Associação
Etapa 2: Análise e Classificação
Etapa 3: Modelagem e Resultado
1. Dados de Entrada: Rede de Pluviômetros (Alerta Rio)
 Pontos de Alagamento (COR-Rio)
3. Análise da Chuva: Para cada evento de chuva, calcular pares de (Intensidade Máx, Duração).
5. Construção do Gráfico I-D: Plotar todos os eventos de chuva em um gráfico log-log.
2. Associação Espacial:  Gerar Polígonos de Thiessen.  Atribuir cada ponto de alagamento ao seu pluviômetro mais próximo.
4. Classificação dos Eventos: Com Alagamento (EA): Chuva que coincidiu com ≥ 1 ocorrência no seu polígono (evento de 6 h) ou ≥ 4 ocorrências no dia (variante diária). Sem Alagamento (ESA): Chuva que não teve ocorrências no polígono.
6. Definição do Limiar: Limiares de tolerância (percentil 99 das intensidades ESA e percentil 5 das intensidades EA) e curva exponencial I = a·e^(b·API) + c na zona de incerteza, gerando os limiares críticos de alerta para cada pluviômetro (13 estações).




3.6 Agregação Espacial por Sub-bacia Hidrográfica

Para superar a limitação de associar cada ocorrência de alagamento a um único pluviômetro, a precipitação foi agregada ao nível de sub-bacia hidrográfica. Os pesos de influência de cada estação foram calculados pela interseção geométrica entre os Polígonos de Thiessen e os polígonos das sub-bacias do município, de modo que o peso de cada estação i para uma dada sub-bacia é proporcional à fração da área da sub-bacia coberta por seu respectivo polígono:

P_sb = Σ(w_i × P_i)

onde P_sb é a precipitação representativa da sub-bacia, P_i é a precipitação medida na estação i e w_i é o peso correspondente, com Σw_i = 1. Esse procedimento resultou em 149 pares estação–sub-bacia distribuídos entre as 55 sub-bacias identificadas no município, com sub-bacias de cobertura múltipla recebendo contribuições ponderadas de duas ou mais estações.

Para cada sub-bacia e dia com precipitação diária total superior a 10 mm, foram calculadas as intensidades de pico para 10 durações distintas: 15 minutos, 30 minutos, 1, 2, 3, 6, 8, 10, 12 e 24 horas. As ocorrências de alagamento foram associadas às sub-bacias por junção espacial, e cada dia foi classificado como Evento com Alagamento (EA), quando havia pelo menos um registro de bolsão na sub-bacia, ou Evento Sem Alagamento (ESA) em caso contrário. Sub-bacias com cobertura insuficiente de dados pluviométricos ou histórico de alagamentos insuficiente (número de registros EA < 1) foram excluídas da etapa de ajuste. Observa-se que, nesta etapa, o critério de EA por sub-bacia é de pelo menos um registro de alagamento no dia, enquanto a análise por estação (Seção 3.5) exige ao menos quatro registros no dia.


3.7 Cálculo do Índice de Precipitação Antecedente (API)

Seguindo a metodologia proposta por Ramos Filho et al. (2021), calculou-se o Índice de Precipitação Antecedente (API) para cada sub-bacia, com o objetivo de incorporar a "memória" do sistema hidrológico ao processo de definição dos limiares. O API quantifica o nível de saturação prévia do sistema, ponderando as chuvas dos dias anteriores por um coeficiente de decaimento exponencial. Para um dado dia t, o API com janela de n dias é definido como:

API_n(t) = Σ_{i=1}^{n} K^i × P(t−i)

onde P(t−i) é o total de precipitação da sub-bacia no dia t−i e K é o coeficiente de decaimento (K = 0,85). O valor de K = 0,85 pondera progressivamente a influência das chuvas mais antigas, atribuindo maior relevância aos dias mais recentes. Foram calculados valores de API para janelas de 1 a 10 dias antecedentes, permitindo identificar, para cada sub-bacia e duração, a janela temporal que maximiza o desempenho preditivo.


3.8 Ajuste de Limiares API por Sub-bacia

Para cada combinação de sub-bacia, duração e janela antecedente, ajustou-se uma curva exponencial intermediária seguindo a abordagem de Ramos Filho et al. (2021):

I = a · e^(b · API) + c

onde I é a intensidade de pico da chuva (mm/h) e os parâmetros a, b e c foram determinados por busca em grade (grid search). Foram definidos dois limiares fixos de intensidade — um superior e um inferior — calculados, respectivamente, como o máximo das intensidades ESA (limiar superior bruto) e o mínimo das intensidades EA (limiar inferior bruto), com versões alternativas usando o percentil 99 e o percentil 5 para incorporar tolerância estatística. A curva exponencial intermediária delimita quatro zonas de alerta:

(i) Zona vermelha: acima do limiar superior — alta probabilidade de alagamento;
(ii) Zona laranja: entre a curva exponencial e o limiar superior — probabilidade elevada;
(iii) Zona amarela: entre o limiar inferior e a curva — probabilidade moderada;
(iv) Zona azul: abaixo do limiar inferior — baixa probabilidade de alagamento.

O desempenho de cada combinação foi avaliado por três métricas clássicas de verificação de previsão binária:

- POD (Probability of Detection): TP / (TP + FN) — fração dos eventos de alagamento corretamente detectados;
- FAR (False Alarm Ratio): FP / (FP + TN) — fração de alarmes disparados sem ocorrência real;
- PPV (Positive Predictive Value): TP / (TP + FP) — precisão dos alarmes emitidos.

A seleção dos parâmetros ótimos para cada sub-bacia e duração foi realizada maximizando a função score = POD × PPV × (1 − FAR), que penaliza simultaneamente alarmes falsos e detecções perdidas.

Uma extensão metodológica em relação à abordagem original de Ramos Filho et al. (2021) diz respeito ao coeficiente de decaimento K. Enquanto estudos anteriores adotam K fixo em 0,85, este trabalho incorpora K como parâmetro de busca, avaliando os valores K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95}. A motivação é que sub-bacias com drenagem mais rápida ou menor capacidade de retenção do solo podem responder melhor a valores baixos de K — que atribuem pouca memória aos dias mais distantes — enquanto sub-bacias com corpos d'água internos ou solo mais permeável podem se beneficiar de valores elevados de K, que prolongam a influência das chuvas antecedentes. O K ótimo é determinado conjuntamente com a janela antecedente (n_dias) e os parâmetros da curva exponencial (a, b, c), ampliando o espaço de busca para 7 × 10 = 70 combinações K × n_dias por sub-bacia e duração.


3.9 Separação Sazonal dos Limiares

A abordagem descrita na seção 3.8 ajusta um único conjunto de parâmetros para cada combinação sub-bacia × duração utilizando todos os eventos do período 2015–2024. Essa configuração ignora a variabilidade intra-anual do regime hidrológico: no verão, o solo pode estar previamente saturado por chuvas convectivas frequentes, reduzindo a intensidade necessária para gerar alagamento; no inverno, a baixa frequência de precipitação mantém o sistema mais drenado, de modo que limiares mais altos são esperados para as mesmas escalas temporais.

Para incorporar esse efeito, aplicou-se o mesmo procedimento de ajuste separadamente para cada uma das quatro estações meteorológicas do hemisfério Sul:

- Verão (DJF): dezembro, janeiro e fevereiro;
- Outono (MAM): março, abril e maio;
- Inverno (JJA): junho, julho e agosto;
- Primavera (SON): setembro, outubro e novembro.

Cada evento do banco de dados foi atribuído à sua respectiva estação com base no mês da data de ocorrência. Para cada combinação sub-bacia × estação × duração, repetiu-se integralmente a busca em grade de K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95} e janelas antecedentes de 1 a 10 dias, com os mesmos critérios de métricas e score. Foram mantidos requisitos mínimos de amostra — pelo menos 3 eventos EA e 3 eventos ESA por estação — abaixo dos quais o ajuste não é realizado e o limiar anual serve como alternativa operacional. Os resultados sazonais são avaliados pelas mesmas métricas (POD, FAR, PPV e Score) e comparados aos valores anuais para quantificar o ganho introduzido pela separação estacional.


3.10 Análise Estatística dos Controles Topográficos e de Drenagem

As diferenças de elevação, declividade e distância à feição de drenagem mapeada mais próxima entre ocorrências Tipo II e Tipo III foram testadas pelo teste U de Mann-Whitney, não paramétrico e sem pressuposto de normalidade: U1 = n1·n2 + n1(n1+1)/2 − R1, em que n1 e n2 são os tamanhos amostrais dos grupos e R1 é a soma dos postos do grupo 1 na amostra conjunta ordenada.

O tamanho do efeito foi quantificado pelo delta de Cliff: δ = [#(xi > yj) − #(xi < yj)] / (n1·n2), com xi e yj as observações individuais de cada grupo. δ varia de −1 a 1; valores próximos de 0 indicam separação desprezível e magnitudes maiores indicam separação mais forte, interpretadas pelos limites convencionais (desprezível, pequeno, médio e grande).

Para avaliar o poder discriminativo conjunto das covariáveis, ajustou-se uma regressão logística para classificar ocorrências como Tipo II ou Tipo III com preditores padronizados: logit(p) = ln[p/(1−p)] = β0 + β1·x_elev + β2·x_decl + β3·x_dren, em que p é a probabilidade prevista de Tipo III. O desempenho foi avaliado por validação cruzada de 5 partições, reportando AUC ROC, precisão média, acurácia balanceada, precisão, revocação e F1.

Na escala de estação/polígono, a relação entre a declividade mediana e a fração de ocorrências Tipo III foi avaliada pelo coeficiente de correlação de postos de Spearman: ρ = 1 − 6·Σdi² / [n(n²−1)], em que di é a diferença entre os postos de cada par de observações e n é o número de estações.

3.11 Ferramentas Computacionais Utilizadas
Todas as etapas de processamento, análise de dados e geração de visualizações foram conduzidas utilizando a linguagem de programação Python (versão 3.10). As principais bibliotecas empregadas incluem: Pandas, para manipulação e análise de dados tabulares e séries temporais; GeoPandas, para manipulação de dados geoespaciais; NumPy, para operações numéricas; SciPy, especificamente scipy.spatial para a geração dos diagramas de Voronoi (base para os polígonos de Thiessen); Matplotlib e Seaborn, para a criação de gráficos; e Cartopy, para a elaboração de mapas.

4 RESULTADO E DISCUSSÃO
                                                                                          
Este capítulo apresenta os resultados obtidos a partir da análise descritiva e espaço-temporal dos dados de alagamentos fornecidos pelo COR-Rio para o período de 2015 a 2024. Seu objetivo é caracterizar a natureza, a frequência e a distribuição desses eventos no município do Rio de Janeiro. As Seções 4.1 a 4.4 correspondem, de forma expandida, aos resultados publicados em Viana e Polifke (2026, Urban Climate, v. 68, 103091); a Seção 4.5 apresenta a extensão por sub-bacia hidrográfica, com otimização do coeficiente de decaimento K e separação sazonal, desenvolvida nesta dissertação.

4.1 Caracterização Geral das Ocorrências de Alagamento

Dos 4868 registros do banco descritivo, 4217 (86,6%) correspondem ao Tipo II (bolsão d'água em via), 466 (9,6%) ao Tipo III (alagamento) e 185 (3,8%) ao Tipo I (lâmina d'água) (Figura 3). Essa distribuição indica que o banco operacional captura majoritariamente eventos de alta frequência e relevância para a mobilidade, isto é, acúmulos superficiais recorrentes que perturbam a circulação sem configurar inundação fluvial de grande escala. A predominância do Tipo II sugere limitações locais de drenagem e armazenamento superficial transitório nas vias, em linha com o protocolo operacional do COR-Rio, no qual o bolsão deve escoar naturalmente pela drenagem pluvial e a Comlurb é acionada quando isso não ocorre.

Essa atribuição deve ser interpretada com cautela. Diversos pontos críticos de Tipo II situam-se próximos a corpos d'água e zonas costeiras, onde o represamento pela maré e depressões topográficas podem contribuir para o acúmulo independentemente do desempenho da drenagem (Pereira et al., 2022). A concentração de registros Tipo II deve ser vista como expressão combinada de exposição à chuva, capacidade de drenagem, topografia local e condições de contorno costeiras ou fluviais. A menor proporção de Tipo III não implica severidade desprezível: indica apenas que eventos capazes de impedir totalmente a circulação de veículos leves ocorreram com menor frequência. Isso reforça a importância de tratar os impactos por classe de severidade.

![Distribuição dos tipos de ocorrência](artigo/figures/Figure_02_occurrence_types.png)

Figura 3. Distribuição dos tipos de ocorrência no banco descritivo (N = 4868). Tipo II (bolsão d'água em via) responde por 86,6%, seguido do Tipo III (alagamento), com 9,6%, e do Tipo I (lâmina d'água), com 3,8%. Um subconjunto mais restrito foi usado na análise diária EA/ESA e na análise topográfica (Seção 3.2.2).

4.1.1 Duração e persistência dos eventos

As Figuras 4 e 5 resumem a duração dos registros por classe de severidade. Como o Tipo I representa uma pequena fração do banco e é operacionalmente mais próximo do Tipo II do que do Tipo III, os Tipos I e II foram analisados em conjunto (severidade baixa a moderada) e o Tipo III separadamente (alta severidade). Os histogramas e as distribuições acumuladas foram plotados com corte de visualização em 12 h; as estatísticas calculadas sobre todas as durações válidas, incluindo as superiores a 12 h, constam nos quadros "All data" das figuras.

Para os Tipos I e II agrupados, a distribuição é assimétrica à direita, com maior frequência na primeira hora e rápido decaimento. Entre os eventos com duração inferior a 12 h, a mediana é de 1,95 h, a média de 2,61 h e o percentil 90 de 5,71 h. Ao incluir todos os valores, a média sobe para 3,29 h e o percentil 90 para 6,77 h, enquanto a mediana varia pouco (2,03 h): a tendência central é controlada por eventos curtos, e poucos casos longos pesam sobre a cauda superior.

O Tipo III apresenta persistência sistematicamente maior. Entre os eventos com menos de 12 h, a mediana é de 2,99 h, a média de 3,88 h e o percentil 90 de 8,36 h. Considerando todas as durações válidas, a média é de 8,62 h, a mediana de 4,12 h e o percentil 90 de 22,72 h, isto é, uma parcela relevante dos registros persiste por muitas horas, às vezes por quase um dia. Duas interpretações, não excludentes, são plausíveis. A primeira é física e de infraestrutura: acúmulos mais profundos em baixadas críticas, saídas de drenagem restritas, obstrução de elementos de condução ou condições compostas, como chuva prolongada e represamento de maré em áreas costeiras (Pereira et al., 2022). Como o estudo não inclui dados de maré, esse mecanismo é qualitativo e não foi testado diretamente. A segunda é operacional: como a duração é calculada a partir dos horários de início e fim do banco, durações muito longas podem refletir encerramento tardio do registro ou a persistência da condição reportada além da resposta hidrológica imediata.

O contraste entre os Tipos I e II e o Tipo III indica que a severidade está associada não só ao nível imediato de impacto, mas também à persistência. Do ponto de vista de alerta, isso sugere que os eventos mais disruptivos podem depender não apenas da intensidade de pico em curta duração, mas também de métricas associadas à duração e à persistência de chuva intensa ou recorrente, além das condições antecedentes investigadas na Seção 4.5. Um limiar calibrado para a população dominante de Tipos I e II capturaria sobretudo perturbações frequentes e curtas, e poderia representar mal as condições dos impactos persistentes do Tipo III.

![Distribuição de duração — Tipos I e II](artigo/figures/Figure_03_duration_types_I_II.png)

Figura 4. Distribuição de duração das ocorrências de severidade baixa a moderada (Tipos I e II agrupados). (a) Histograma de duração (h) com média, mediana e percentil 90. (b) Distribuição acumulada. Apenas eventos com menos de 12 h são plotados; o quadro reporta as estatísticas de todas as durações válidas.

![Distribuição de duração — Tipo III](artigo/figures/Figure_04_duration_type_III.png)

Figura 5. Distribuição de duração das ocorrências de alta severidade (Tipo III). (a) Histograma de duração (h) com média, mediana e percentil 90. (b) Distribuição acumulada. Apenas eventos com menos de 12 h são plotados; o quadro reporta as estatísticas de todas as durações válidas.

4.2 Distribuição Temporal das Ocorrências

A Figura 6 resume a variabilidade temporal do banco (N = 4868). A distribuição sazonal mostra forte concentração no verão, com 2330 eventos (47,9%), seguido por outono com 1534 (31,5%), primavera com 697 (14,3%) e inverno com 307 (6,3%) (Figura 6b). A existência de 307 registros no inverno indica que as ocorrências não se restringem à estação chuvosa, o que sugere influência de fatores locais de suscetibilidade, como limitações de drenagem, microtopografia, bloqueios crônicos e gargalos estruturais conhecidos.

![Distribuição temporal das ocorrências](artigo/figures/Figure_05_temporal_distribution.png)

Figura 6. Distribuição temporal dos registros de ocorrência no Rio de Janeiro (N = 4868). (a) Média mensal de eventos com intervalo de confiança de 95%. (b) Totais sazonais.

A curva mensal (Figura 6a) apresenta máximo pronunciado na estação quente. A média mensal cresce a partir de janeiro e atinge o valor mais alto em fevereiro, com aproximadamente 110 eventos por mês em média, o que corresponde a quase 980 registros acumulados em fevereiro no período analisado. A frequência permanece elevada em março, dezembro e janeiro, decai a partir de abril e atinge os menores níveis no inverno, com julho apresentando a menor média (cerca de 30 registros acumulados no período). De setembro a novembro a curva volta a subir, indicando a transição para a estação chuvosa. A banda de confiança de 95% é visivelmente mais larga nos meses quentes, o que indica maior variabilidade interanual no verão: poucos episódios de chuva de alto impacto em determinados verões podem ampliar a carga anual de ocorrências, enquanto outros anos apresentam menos eventos disruptivos. No inverno, a banda mais estreita sugere uma linha de base estável de poucos registros.

Este padrão sazonal está em forte concordância com o regime pluviométrico da cidade do Rio de Janeiro. O verão é caracterizado pela maior atividade de sistemas convectivos, frequentemente associados ao aquecimento da superfície e à influência de sistemas meteorológicos de grande escala, como a Zona de Convergência do Atlântico Sul (ZCAS). As chuvas de verão são tipicamente de alta intensidade e curta duração, o que sobrecarrega rapidamente a capacidade dos sistemas de drenagem urbana e explica a maior frequência de alagamentos. Em contrapartida, o inverno é a estação mais seca, o que justifica a baixa incidência de eventos registrada.

A estratificação por tipo (Figura 7) mostra que a concentração na estação quente é moldada principalmente pela alta frequência de eventos Tipo II. No verão ocorrem 2054 dos 4217 registros Tipo II (48,7%) e 197 dos 466 Tipo III (42,3%), o que indica que os impactos mais severos não estão temporalmente dissociados do padrão sazonal geral: o mesmo regime de chuva que favorece bolsões frequentes contribui para os alagamentos menos frequentes e mais disruptivos. O Tipo I apresenta distribuição sazonal um pouco mais ampla, embora a pequena amostra limite a interpretação. Operacionalmente, a convergência dos picos de Tipo II e Tipo III no verão reforça a necessidade de manter monitoramento e capacidade de resposta ampliados nessa estação.

![Distribuição sazonal por tipo](artigo/figures/Figure_06_seasonal_by_type.png)

Figura 7. Distribuição sazonal dos registros por tipo de severidade. (a) Média mensal de eventos por tipo, com intervalo de confiança de 95%. (b) Totais sazonais para os Tipos I, II e III.

A distribuição horária por estação (Figura 8) mostra que, no verão (N = 2330), as ocorrências se concentram no final da tarde e à noite, com picos entre cerca de 18h e 20h e várias horas consecutivas acima da média mais um desvio-padrão, isto é, uma janela diária bem definida de maior frequência. No outono (N = 1534), há máximo noturno entre 19h e 22h e um reforço menor entre 6h e 8h. No inverno (N = 307), a distribuição é irregular, com máximos isolados por volta de 6h, 16h e 23h, que devem ser lidos com cautela dada a pequena amostra. Na primavera (N = 697), há contagens relativamente mais altas pela manhã (8h a 10h) e picos isolados no fim da tarde e à noite, com excedência menos sustentada acima da média mais um desvio-padrão. Essa janela de fim de tarde e noite nas estações quentes é relevante para dimensionar a demanda de monitoramento.

O pico de ocorrências no verão e no final da tarde, conforme observado nos resultados, está em concordância com o regime pluviométrico da cidade, descrito por Dereczynski et al. (2009). Este padrão é característico da atuação de sistemas meteorológicos como a Zona de Convergência do Atlântico Sul (ZCAS) e, principalmente, de tempestades convectivas de verão. Tais tempestades, formadas pelo aquecimento da superfície e pela circulação de brisa marítima, produzem chuvas de alta intensidade e curta duração, sobrecarregando rapidamente a capacidade de escoamento do sistema de drenagem.

![Distribuição horária por estação](artigo/figures/Figure_07_hourly_by_season.png)

Figura 8. Distribuição horária dos registros de ocorrência por estação do ano: verão (N = 2330), outono (N = 1534), inverno (N = 307) e primavera (N = 697). A linha tracejada indica a média horária sazonal e a pontilhada, a média mais um desvio-padrão; barras mais escuras destacam as horas acima desse limite.

4.3 Distribuição Espacial das Ocorrências

A distribuição espacial dos pontos de alagamento (Figura 9) mostra que os eventos não ocorrem de forma aleatória, mas se concentram em corredores urbanos específicos. Observa-se uma alta densidade de ocorrências ao longo de eixos viários importantes da Zona Norte, no Centro da cidade, e em áreas densamente povoadas da Zona Oeste, como Campo Grande e Bangu.


![Mapa de pontos de acúmulos d'água](nbs/exploration/ocorrencias/maps/bubble_map_by_type.png)

Figura 9. Mapa de pontos de acúmulos dágua 

A agregação dos dados por bairro (Figura 10) quantifica essa concentração e identifica os principais bairros afetados por alagamento. Bairros como Tijuca, Lagoa, Centro, Botafogo e São Cristóvão destacam-se com mais de 100 eventos registrados no período. Em contraste, bairros da orla da Zona Norte e da Zone Oeste, embora também afetados, apresentam uma frequência menor. A concentração dos alagamentos em bairros da Zona Sul e em áreas centrais não pode ser atribuída unicamente à precipitação. Essas regiões historicamente combinam uma topografia de baixada, alta densidade de ocupação, elevado índice de impermeabilização do solo e uma infraestrutura de drenagem mais antiga e, por vezes, subdimensionada. Essa combinação de fatores de vulnerabilidade torna a área suscetível a alagamentos mesmo durante eventos de chuva de intensidade moderada, o que explica por que são as áreas mais recorrentes.


![Mapa de Bairros com Ocorrências de Alagamento](../results/charts/v1_pt/mapas_dissertacao/Figura_10_ocorrencias_por_bairro.png)

Figura 10. Mapa de Bairros com Ocorrências de Alagamento

4.3.1 Densidade espacial por tipo e por estação

As superfícies de densidade foram calculadas por estimativa de densidade de kernel sobre os pontos georreferenciados, com classes relativas (Muito Baixa a Muito Alta) definidas independentemente em cada painel por quantis. Os mapas enfatizam a concentração espacial relativa e a localização dos pontos críticos, mas não permitem comparar magnitudes absolutas de densidade entre tipos ou estações.

A densidade é espacialmente heterogênea (Figura 11a): as classes mais altas formam uma estrutura dominante nos setores central e leste do município, com áreas de densidade média a alta na Zona Norte e em partes da Zona Oeste, o que indica que os impactos se concentram em locais recorrentes. O Tipo I é mais localizado (Figura 11b), concentrado em trechos do corredor costeiro e densamente urbanizado. O Tipo II (Figura 11c) reproduz de perto o mapa de todos os tipos, e por isso determina a estrutura geral dos pontos críticos. Diversas áreas críticas de Tipo II ficam próximas à Lagoa Rodrigo de Freitas, à Baía de Guanabara e ao Canal do Mangue, onde o acúmulo pode refletir, além de limitações locais de drenagem, depressão topográfica e condições de contorno costeiras ou fluviais; como não há dados de maré ou hidráulicos, esses mecanismos são fatores plausíveis e não controles testados. O Tipo III (Figura 11d) apresenta campo de densidade mais amplo e difuso, com manchas maiores e menos núcleos bem definidos; como o Tipo III é muito menos frequente, a suavização de uma amostra menor pode gerar manchas mais largas, mas o contraste com o Tipo II sugere que os impactos de maior severidade não são simples versão em escala do padrão dominante.

![Figura 11](../artigo/figuras_pt/Figura_08_densidade_por_tipo.png)

Figura 11. Densidade espacial dos registros por tipo: (a) todos os tipos, (b) Tipo I, (c) Tipo II, (d) Tipo III.

Sazonalmente (Figura 12), o verão apresenta os pontos críticos mais extensos, com classes altas e muito altas em boa parte da área urbanizada, concentrações fortes nos setores leste e central e agrupamentos adicionais em outros setores. No outono o padrão permanece evidente, porém mais focado nos setores leste e central. No inverno o campo se contrai, restando poucas manchas localizadas, sobretudo ao longo da costa leste, o que é consistente com o menor total de registros. Na primavera os pontos críticos voltam a se expandir, sem alcançar a extensão e a continuidade do verão. O ciclo sazonal afeta, portanto, não só o número de registros, mas também a extensão espacial das áreas de concentração.

*[FIGURA PENDENTE — Figura 9 do artigo (densidade sazonal, todos os tipos); imagem ainda não incluída em artigo/figures/.]*

Figura 12. Densidade espacial sazonal dos registros (todos os tipos): (a) verão, (b) outono, (c) inverno, (d) primavera.

4.3.2 Acoplamento entre registros de impacto e a rede de pluviômetros

A Figura 13 combina os polígonos de Thiessen da rede Alerta Rio com o número de registros atribuídos a cada polígono, em cinco classes que vão de 2 a 27 registros na classe mais clara até 287 a 492 na mais escura. Os polígonos dos setores leste e central tendem a tons mais escuros, enquanto vários polígonos maiores do setor oeste apresentam menos registros. O banco de ocorrências não é, portanto, espacialmente uniforme, e as contagens refletem tanto o número de registros quanto a extensão do polígono, que varia com a densidade da rede.

*[FIGURA PENDENTE — Figura 10 do artigo (polígonos de Thiessen com contagem de ocorrências); dado geoespacial disponível em artigo/dados_figuras/thiessen_polygons_rio.gpkg]*

Figura 13. Polígonos de Thiessen da rede de pluviômetros do Alerta Rio e número de registros de ocorrência atribuídos a cada polígono.

A Figura 14 quantifica a distância entre cada ocorrência e o pluviômetro mais próximo: média de 1,98 km, mediana de 1,81 km e percentil 90 de 3,59 km, isto é, 50% das ocorrências estão a até 1,81 km e 90% a até 3,59 km de uma estação. Esses valores sustentam o uso da rede para a pareação baseada em Thiessen, mas a proximidade é condição necessária e não suficiente para a representatividade da chuva: em chuvas convectivas localizadas, os gradientes espaciais podem ser intensos em escalas de quilômetros. A validação contra campos de chuva espacialmente contínuos (radar ou produtos combinados) não foi realizada por indisponibilidade de dados com cobertura temporal consistente, de modo que a incerteza de classificação EA/ESA associada ao descasamento espacial não pode ser quantificada.

![Distância à estação mais próxima](artigo/figures/Figure_11_distance_analysis.png)

Figura 14. Distância de cada ocorrência ao pluviômetro do Alerta Rio mais próximo (N = 4868). (a) Histograma, com média (1,98 km), mediana (1,81 km) e percentil 90 (3,59 km). (b) Distribuição acumulada.

4.3.3 Controles topográficos e de drenagem sobre a severidade

Foi feita uma análise exploratória multivariada comparando elevação, declividade e distância à feição de drenagem mapeada mais próxima entre ocorrências Tipo II e Tipo III (Figura 15). Elevação (p = 0,621; delta de Cliff = −0,015) e distância à drenagem (p = 0,341; delta de Cliff = −0,028) não diferem significativamente entre os tipos, com efeitos desprezíveis. A declividade é menor nos registros Tipo III, diferença estatisticamente significativa (p < 0,001), porém com efeito pequeno (delta de Cliff = −0,167) e grande sobreposição entre as distribuições, de modo que não separa registros individuais por severidade. Coerentemente, a regressão logística padronizada com os três preditores apresentou baixo poder discriminativo (AUC ROC ≈ 0,58 em validação cruzada de 5 partições).

Na escala de estação/polígono (Figura 16), polígonos com menor declividade mediana tendem a apresentar maior fração de registros Tipo III: a correlação de Spearman é negativa e significativa (ρ = −0,711; p < 0,001; n = 33 estações). Áreas de influência mais planas associam-se, portanto, a maior proporção de registros severos, ainda que a declividade isolada não classifique ocorrências individuais com precisão. O contraste entre as Figuras 15 e 16 indica que a relação entre terreno e severidade depende da escala: no nível da ocorrência, a severidade provavelmente responde a fatores locais não representados (capacidade de drenagem de rua, obstrução de bocas de lobo, geometria viária, depressões locais, uso do solo e conectividade hidráulica em pequena escala); a agregação por área de influência reduz parte da variabilidade pontual e revela a associação com o relevo mais plano. Os resultados não implicam que a topografia, sozinha, determine a severidade.

*[FIGURA PENDENTE — Figura 13 do artigo (boxplots de elevação, declividade e distância à drenagem, Tipo II vs. Tipo III); imagem ainda não incluída em artigo/figures/.]*

Figura 15. Elevação (a), declividade (b) e distância à feição de drenagem mapeada mais próxima (c) para ocorrências Tipo II e Tipo III. Valores de p do teste U de Mann-Whitney; δ = delta de Cliff (Tipo III menos Tipo II).

*[FIGURA PENDENTE — Figura 14 do artigo (declividade mediana por polígono vs. fração de Tipo III); imagem ainda não incluída em artigo/figures/.]*

Figura 16. Declividade mediana por polígono de Thiessen versus fração de ocorrências Tipo III (entre Tipo II + Tipo III), um ponto por estação (n = 33). A linha tracejada é apenas guia visual.

4.4 Limiares Preliminares de Intensidade-Duração por Estação

Aplicando a classificação EA/ESA em escala diária (Seção 3.5), foram derivados limiares preliminares I-D para 13 estações selecionadas pela disponibilidade de dados de chuva e pela presença de registros de alagamento suficientes em seus polígonos. No total foram 129 estações-dia EA e 4291 ESA. Cada estação-dia com pelo menos 10 mm acumulados foi avaliada com as intensidades de pico em dez janelas de duração, de 15 min a 24 h, e classificada como EA quando houve pelo menos quatro ocorrências relacionadas a alagamento na área de influência da estação naquele dia (critério mais rígido que o de uma ocorrência usado na pareação de eventos de 6 h, e adequado à resolução temporal mais grosseira da unidade diária).

A Figura 17 ilustra o ajuste com a estação 24, escolhida por ter a maior amostra de EA entre as estações analisadas (33 casos EA e 304 ESA). Os pontos EA ocupam sistematicamente intensidades mais altas que os ESA em todas as escalas de duração, indicando que dias associados a alagamento tendem a apresentar maiores intensidades de chuva no nível da estação.

![Dispersão intensidade-duração da estação 24](artigo/figures/Figure_12_id_scatter_station24.png)

Figura 17. Dispersão intensidade-duração para a estação 24, com Eventos com Alagamento (EA, n = 33, círculos vermelhos) e Eventos sem Alagamento (ESA, n = 304, quadrados escuros) em dez janelas de duração (15 min a 24 h). (a) Limites superior e inferior brutos; (b) envelopes com tolerância (superior: percentil 99 das intensidades ESA; inferior: percentil 5 das intensidades EA), que definem uma zona de incerteza na qual o API condiciona a classificação.

Na escala de 1 h, os limiares de tolerância inferior variam de 5,91 a 25,11 mm/h entre as 12 estações com ajuste válido (a estação 33 não produziu ajuste válido nessa duração). A probabilidade de detecção (POD) no limiar inferior varia de 0,75 a 0,94, e a razão de alarmes falsos (FAR), de 0,12 a 0,73, valores coerentes com o desbalanceamento entre estações-dia ESA e EA (cerca de 33:1). O condicionamento pelo API na zona intermediária reduz os alarmes falsos nas estações com sinal mais claro: a estação 27 alcança POD = 0,75 e FAR = 0,02 na escala de 1 h com janela antecedente de 9 dias, e a estação 25, POD = 0,67 e FAR = 0,02 com janela de 5 dias.

Os alarmes falsos residuais refletem três restrições do arcabouço: (i) o desbalanceamento entre estações-dia ESA e EA; (ii) a agregação, pelo polígono de Thiessen, de ocorrências de locais com suscetibilidade local heterogênea; e (iii) a agregação de todos os registros relacionados a alagamento em uma única classe binária, em vez de limiares distintos por severidade. Um teste de suficiência amostral mostrou que nenhuma estação atingiu 20 dias EA apenas com Tipo III, considerados robustos para o ajuste I-D, e que somente as estações 31 e 32 superaram 10 dias sob o critério mais permissivo de ao menos uma ocorrência Tipo III por dia. O registro disponível sustenta, portanto, limiares preliminares por estação para dias EA combinados, mas não a calibração robusta de limiares específicos por severidade. A restrição (ii) motiva a agregação por sub-bacia hidrográfica apresentada a seguir.


4.5 Análise API por Sub-bacia Hidrográfica

A extensão da análise para o nível de sub-bacia hidrográfica, com incorporação do Índice de Precipitação Antecedente (API), representa o refinamento central desta pesquisa em relação à abordagem I-D clássica por estação pluviométrica. A abordagem permite que o limiar que separa condições de alagamento e não alagamento se mova dinamicamente em função do estado de saturação prévia do sistema: para uma API baixa (sistema seco), uma intensidade de chuva maior é necessária para cruzar o limiar; para uma API elevada (sistema úmido), uma intensidade moderada já pode ser suficiente para deflagrar um alerta. Os limiares por estação apresentados na Seção 4.4, derivados no artigo de base (Viana e Polifke, 2026), servem como ponto de partida para esta extensão.

4.5.1 Cobertura Espacial e Pesos de Agregação

A partir da interseção entre os Polígonos de Thiessen e os polígonos das 55 sub-bacias identificadas no município, foram calculados os pesos de influência de cada estação pluviométrica, resultando em 149 pares estação–sub-bacia. Exemplificando, a Micro Bacia do Galeão (ID 9) é atendida por duas estações: a Estação 18 contribui com 80,5% do peso e a Estação 21 com 19,5%, refletindo as áreas de cobertura relativas dos respectivos Polígonos de Thiessen sobre a sub-bacia. Sub-bacias localizadas em áreas insulares ou de orla com histórico insuficiente de eventos de alagamento — como a Ilha de Paquetá (ID 2) e sub-bacias das praias da Baía — não apresentaram dados suficientes para o ajuste dos parâmetros.

Ao todo, 21.799 pares dia–sub-bacia foram processados com precipitação diária total superior a 10 mm ao longo do período de análise (2015–2024), dos quais uma parcela foi classificada como EA (dia com pelo menos um registro de alagamento na sub-bacia) e o restante como ESA. O balanço EA/ESA varia consideravelmente entre as sub-bacias, refletindo as diferentes densidades de cobertura da rede de monitoramento e as características de uso do solo de cada região.

4.5.2 Desempenho dos Limiares API

Para as 38 sub-bacias com dados suficientes, foram ajustados parâmetros para 10 escalas temporais. Com K fixo em 0,85, os valores de POD variaram de 0,14 a 1,0, a FAR entre 0,004 e 0,52, e o PPV entre 0,015 e 0,83. O número ótimo de dias antecedentes variou de 1 a 10 dias, com a maioria das sub-bacias apresentando melhor desempenho com janelas de 1 a 5 dias, indicando que o estado de umidade de curto prazo é o principal modulador da suscetibilidade a alagamentos, em consonância com Ramos Filho et al. (2021).

A inclusão de K como parâmetro de busca — com o API recalculado corretamente a partir da série diária composta completa, incluindo dias com precipitação inferior a 10 mm — revelou que nenhum valor único é adequado para todas as sub-bacias. K = 0,60 foi o ótimo para 13 das 38 sub-bacias (34%), refletindo drenagem rápida e memória hidrológica curta, característica de bacias urbanas altamente impermeabilizadas. Valores elevados de K (0,90–0,95) foram ótimos para 9 sub-bacias (24%), incluindo Botafogo, Galeão e Sub-bacia Secundária do Rio da Prata do Mendanha, onde corpos d'água internos ou maior capacidade de retenção prolongam a influência das chuvas anteriores. K = 0,85 — adotado de forma uniforme por Ramos Filho et al. (2021) — mostrou-se ótimo para apenas 7 sub-bacias (18%), evidenciando que sua adoção universal introduz viés sistemático no ajuste dos limiares.

10 sub-bacias apresentaram ganho de score superior a 0,005 em relação ao K fixo em 0,85. As melhorias mais expressivas ocorreram no Canal do Mangue (+0,083), Sub-bacia do Arroio Fundo/Rio Grande (+0,070) e Lagoa Rodrigo de Freitas (+0,026). A Micro Bacia do Centro manteve a liderança em score absoluto (0,334; K = 0,80; duração de 6h; 10 dias antecedentes), seguida pelo Canal do Mangue (0,248; K = 0,60) e pela Sub-bacia dos Rios Acari/Pavuna/Meriti (0,236; K = 0,85). A Tabela 3 apresenta os resultados das sub-bacias com melhor desempenho.

Os limiares ajustados com K otimizado e as zonas de alerta correspondentes estão representados nas Figuras 18 e 19. A Figura 18 exibe, para cada sub-bacia, as quatro zonas de alerta delimitadas pela curva exponencial intermediária I = a·e^(b·API) + c, com os pontos classificados como EA (círculos vermelhos) e ESA (quadrados cinzas) sobrepostos ao gráfico de dispersão intensidade × API. A Figura 19 apresenta os limiares de Intensidade-Duração (I-D) por sub-bacia, comparando os limiares brutos e os limiares com tolerância estatística, evidenciando a variabilidade das condições críticas entre as diferentes regiões da cidade.

![Zonas de alerta API por sub-bacia com K otimizado — exemplo: Micro bacia do Centro](results/charts/v1/chart_19_api_alert_zones_per_subbacia_v2/subbacia_050.png)

Figura 18. Zonas de alerta API por sub-bacia com K otimizado (curva exponencial I = a·e^(b·API) + c). Exemplo: Micro bacia do Centro (sub-bacia de maior score; demais sub-bacias disponíveis em apêndice).

![Limiares de Intensidade-Duração por sub-bacia com K otimizado — exemplo: Micro bacia do Centro](results/charts/v1/chart_20_api_id_thresholds_per_subbacia_v2/subbacia_050.png)

Figura 19. Limiares de Intensidade-Duração por sub-bacia com K otimizado (brutos e com tolerância). Exemplo: Micro bacia do Centro.


![Sub-bacias com melhor desempenho após otimização de K](results/charts/v1/table_03_top_subbacias.png)

Tabela 3. Sub-bacias com melhor desempenho após otimização de K (ordenadas por score)

4.5.3 Análise Sazonal dos Limiares

A separação sazonal dos limiares foi realizada para as 51 sub-bacias com dados disponíveis, gerando 2.040 combinações sub-bacia × estação × duração, das quais 1.000 (49%) apresentaram eventos suficientes para o ajuste. A distribuição de eventos EA pelos dados ilustra a forte assimetria sazonal: o verão concentra 802 eventos EA (47%), o outono 521 (31%), a primavera 279 (16%) e o inverno apenas 104 (6%), padrão consistente com o regime pluviométrico do município descrito na seção 2.3.

O desempenho médio dos limiares por estação, apresentado na Tabela 4 e visualizado na Figura 20, evidencia que o inverno produz os maiores ganhos em especificidade. A FAR média caiu de 0,757 (valor anual de referência) para 0,658 no inverno (−10 pontos percentuais), e 43% dos casos apresentaram FAR inferior a 0,60, em contraste com apenas 11% no ajuste anual. Esse resultado confirma a hipótese de que limiares únicos anuais superestimam os alarmes na estação seca, pois qualquer chuva intensa em solo pouco saturado pode ultrapassar o limiar sem necessariamente causar alagamento. O Score médio do inverno (0,034) superou todas as demais estações, a despeito do menor POD (0,812), indicando que a maior precisão (PPV e menor FAR) compensa a redução de sensibilidade.

![Resumo sazonal dos limiares API: métricas de desempenho, limiares inferiores e distribuição do K ótimo por estação](results/charts/v1/chart_21_seasonal_thresholds/seasonal_summary.png)

Figura 20. Resumo sazonal dos limiares API: (a) métricas de desempenho por estação, (b) limiares inferiores por estação e duração, (c) distribuição do K ótimo por estação.

![Desempenho médio dos limiares API por estação](results/charts/v1/table_04_seasonal_performance.png)

Tabela 4. Desempenho médio dos limiares inferiores por estação (média sobre sub-bacias e durações)

Os limiares sazonais refletem as condições físicas esperadas. Os limiares de verão são superiores aos anuais em 77% dos pares sub-bacia × duração: em termos práticos, é preciso mais chuva para disparar um alerta no verão porque o sistema já opera próximo da sua capacidade, e eventos de alta intensidade são mais frequentes e nem sempre resultam em alagamento. Já o limiar de inverno ficou abaixo do anual em apenas 45% dos casos — o algoritmo se ajusta ao intervalo real de intensidades da estação, que já são menores, estabelecendo limiares absolutos compatíveis com a menor pluviosidade típica do período.

A distribuição do K ótimo por estação, apresentada na Figura 20c, revela um padrão hidrológico relevante. No inverno, 75% dos casos apresentam K = 0,60 e a janela antecedente modal é de 1 dia (média de 1,7 dias), indicando que a precipitação do dia imediatamente anterior é praticamente o único preditor relevante — o sistema drena tão rapidamente que a memória de dias mais distantes é negligenciável. No verão e outono, a distribuição de K é mais heterogênea (K ≥ 0,85 em 30–37% dos casos) e a janela antecedente média alcança 3,9 e 4,3 dias, respectivamente, sugerindo que a saturação acumulada ao longo de vários dias tem influência sobre o limiar crítico nessas estações.

As maiores reduções de FAR no inverno em relação ao valor anual ocorreram no Canal do Cunha (−0,458; de 0,857 para 0,399), na Micro Bacia do Centro (−0,430; de 0,789 para 0,359) e na Sub-bacia dos Rios Acari/Pavuna/Meriti (−0,360; de 0,911 para 0,550). Estas sub-bacias têm em comum altos volumes de eventos ESA no verão que inflam a FAR anual, mas no inverno apresentam poucas ocorrências sem alagamento acima do limiar, o que melhora substancialmente a precisão dos alertas.

A principal limitação da abordagem sazonal é a cobertura reduzida no inverno: 38 das 51 sub-bacias não possuem o mínimo de 3 eventos EA nessa estação, inviabilizando o ajuste. Para essas sub-bacias, recomenda-se adotar o limiar anual como alternativa operacional. As Figuras 21 e 22 apresentam, respectivamente, os limiares I-D sazonais e as zonas de alerta por sub-bacia, com painéis individuais para cada estação, evidenciando a variação dos parâmetros ajustados e a ausência de limiares nas estações com dados insuficientes.

![Limiares de Intensidade-Duração sazonais por sub-bacia — exemplo: Micro bacia do Centro](results/charts/v1/chart_22_seasonal_id_thresholds/subbacia_050.png)

Figura 21. Limiares de Intensidade-Duração sazonais por sub-bacia (quatro painéis: verão, outono, inverno e primavera). Exemplo: Micro bacia do Centro.

![Zonas de alerta API sazonais por sub-bacia — exemplo: Micro bacia do Centro](results/charts/v1/chart_23_seasonal_alert_zones/subbacia_050.png)

Figura 22. Zonas de alerta API sazonais por sub-bacia (grade 10 passos de tempo × 4 estações). Exemplo: Micro bacia do Centro.


5.1 Conclusões

Este trabalho integrou observações de chuva de alta resolução temporal a registros georreferenciados e classificados operacionalmente de alagamentos, para caracterizar quando, onde e por quanto tempo os impactos persistem no Rio de Janeiro, estabelecer um arcabouço reprodutível de pareamento chuva–impacto e derivar limiares de intensidade-duração, primeiro por estação (Viana e Polifke, 2026) e depois por sub-bacia hidrográfica, com API de K otimizado e separação sazonal.

Os impactos registrados são estruturados no tempo e no espaço. O bolsão d'água em via (Tipo II) domina o banco descritivo (86,6% dos 4868 registros), enquanto o alagamento (Tipo III, 9,6%) é menos frequente, porém mais persistente: a mediana de duração é de 1,95 h (percentil 90 de 5,71 h) para os Tipos I e II e de 2,99 h (percentil 90 de 8,36 h) para o Tipo III, com cauda superior muito longa (percentil 90 de 22,72 h considerando todos os valores). A ocorrência é fortemente sazonal (2330 eventos no verão, 47,9%) e concentrada no final da tarde e à noite nas estações quentes, com pontos críticos espaciais recorrentes e pegada mais difusa para o Tipo III. A rede do Alerta Rio cobre bem o banco (mediana de 1,81 km e percentil 90 de 3,59 km até a estação mais próxima), embora a representatividade areal da chuva não tenha sido validada contra campos independentes.

Os limiares preliminares por estação (13 estações, escala diária, três zonas) mostraram que dias com alagamento ocupam faixas de intensidade mais altas que dias sem alagamento (limiares inferiores de 1 h entre 5,91 e 25,11 mm/h, POD de 0,75 a 0,94, FAR de 0,12 a 0,73), com falsos alarmes afetados pelo desbalanceamento de classes, pela agregação em polígonos de Thiessen e pela suscetibilidade local heterogênea. O condicionamento pelo API reduziu falsos alarmes onde o sinal é mais claro (estação 27: POD = 0,75 e FAR = 0,02 com janela de 9 dias). O registro disponível sustenta limiares para dias EA combinados, mas não a calibração robusta por severidade. A análise topográfica indicou que a declividade é a única covariável com diferença significativa entre Tipo II e Tipo III no nível da ocorrência (p < 0,001, efeito pequeno, AUC ≈ 0,58), e que, no nível da estação, áreas mais planas têm maior fração de Tipo III (ρ = −0,711), o que sustenta uma interpretação multiescalar da severidade.

A extensão por sub-bacia, contribuição própria desta dissertação, enfrenta a limitação da associação de cada ocorrência a um único pluviômetro. Com 38 sub-bacias ajustadas, nenhum valor único de K é adequado para todas: K = 0,60 foi ótimo em 34% delas e K = 0,85 em apenas 18%, e 10 sub-bacias tiveram ganho de score relevante em relação ao K fixo (destaque para Canal do Mangue e Arroio Fundo/Rio Grande), com melhor desempenho na Micro Bacia do Centro (score de 0,334). A separação sazonal reduziu a FAR média de 0,757 para 0,658 no inverno, estação em que a janela antecedente modal é de 1 dia, embora a cobertura de eventos EA no inverno seja insuficiente em 38 das 51 sub-bacias. Os limiares ainda não foram validados de forma independente, o que orienta os passos futuros (Seção 5.3).

5.2 Limitações da Pesquisa

É importante reconhecer as limitações inerentes ao estudo. Primeiramente, os dados de ocorrência do COR-Rio, embora valiosos, dependem de registros humanos, o que pode introduzir subjetividade na classificação dos eventos e possíveis inconsistências nos horários de início e fim. Em segundo lugar, a rede de pluviômetros do Alerta Rio, apesar de densa, apresenta menor cobertura em partes da Zona Oeste, o que pode impactar a precisão da associação chuva-alagamento nesta região.

Adicionalmente, a pareação baseada em polígonos de Thiessen é reprodutível, mas não resolve integralmente a variabilidade espacial da chuva de curta duração em eventos convectivos localizados, e não foi possível validar a representatividade areal contra campos de precipitação independentes (por exemplo, radar), por indisponibilidade de produtos com cobertura temporal consistente. A densidade de registros também pode variar no município conforme exposição, práticas de monitoramento e visibilidade local dos impactos, e a longa cauda de duração do Tipo III pode refletir, em parte, práticas de encerramento de registro e não apenas persistência hidrológica. Como não foram utilizados dados de maré ou nível do mar, o efeito de represamento costeiro permanece uma hipótese qualitativa. Por fim, a amostra de dias com alagamento do Tipo III é insuficiente para calibrar limiares específicos por severidade: nenhuma estação atingiu o mínimo de 20 dias considerado robusto para o ajuste I-D e apenas duas (31 e 32) superaram 10 dias com ao menos uma ocorrência Tipo III por dia (Viana e Polifke, 2026).

5.3 Passos Futuros

Os resultados obtidos nas análises de caracterização espaço-temporal, limiares API por sub-bacia com K otimizado e separação sazonal estabelecem uma base técnica sólida para os próximos desenvolvimentos. Os próximos passos concentram-se em quatro frentes complementares.

A primeira frente é a validação independente dos limiares ajustados — tanto anuais quanto sazonais. Os parâmetros foram estimados sobre o conjunto completo de dados disponíveis (2015–2024); uma validação cruzada temporal — utilizando, por exemplo, os anos mais recentes (2022–2024) como conjunto de teste e o período anterior como treino — permitirá avaliar a estabilidade dos limiares e sua capacidade de generalização para eventos não observados no período de calibração. A validação sazonal apresenta desafio adicional, pois o número reduzido de eventos EA no inverno pode tornar os parâmetros ajustados mais sensíveis ao conjunto de treinamento.

A segunda frente é a análise de sensibilidade e interpretação física dos parâmetros sazonais. A distribuição bimodal do K ótimo (concentração em 0,60 e 0,90–0,95) e a variação da janela antecedente entre estações (média de 1,7 dias no inverno versus 3,9 dias no verão) devem ser relacionadas às características morfológicas, de uso do solo, de cobertura vegetal e de infraestrutura de drenagem de cada sub-bacia. Essa análise permitirá identificar quais atributos físicos explicam por que certas regiões retêm memória hidrológica prolongada ao longo do ano, enquanto outras apresentam resposta quase instantânea independentemente da estação.

A terceira frente é a ampliação da cobertura no inverno. Das 51 sub-bacias analisadas, 38 não possuem eventos EA suficientes para ajuste do limiar de inverno. Estratégias para contornar essa limitação incluem o agrupamento de sub-bacias morfologicamente semelhantes para o ajuste regional, a extensão do período de dados ou a incorporação de registros de outras fontes operacionais.

A quarta frente é a integração operacional. Os limiares sazonais ajustados serão avaliados quanto à viabilidade de incorporação ao sistema de alertas do COR-Rio, considerando a necessidade de seleção automática da estação vigente, a disponibilidade de dados de precipitação em tempo real para o cálculo da API e os requisitos de antecedência mínima para a emissão de alertas preventivos.


















5.4 Cronograma


Etapas
Set
Out
Nov
Dez
Jan
Fev
Mar
1. Associação de Dados (Chuva x Alagamento)














2. Construção dos Gráficos I-D (por pluviômetro)














3. Ajuste das Curvas de Limiar (I-D)














4.Submissão do artigo com análises preliminares














5. Validação e Avaliação de Desempenho














6. Redação dos Capítulos














7. Redação Final e Formatação














8. Preparação para a Defesa (Apresentação e Revisão Final)














9. Submissão artigo com resultado final
































REFERÊNCIAS

AGONAFIR, C. et al. A review of recent advances in urban flood research. Water Security, v. 19, p. 100141, 2023.

ALFIERI, L.; THIELEN, J. A European precipitation index for extreme rain-storm and flash flood early warning. Meteorological Applications, v. 22, n. 1, p. 3-13, 2015.

BORGES, P. A.; FRANKE, J.; da ANUNCIAÇÃO, Y. M. T. et al. Comparação de métodos de interpolação espacial para a estimativa da distribuição da precipitação no Distrito Federal, Brasil. Theoretical and Applied Climatology, v. 123, p. 335–348, 2016.

CAINE, N. The Rainfall Intensity: Duration Control of Shallow Landslides and Debris Flows. Geografiska Annaler: Series A, Physical Geography, v. 62, n. 1/2, p. 23-27, 1980.

COELHO NETTO, A. L. A interface florestal-urbana e os desastres naturais relacionados à água no Maciço da Tijuca: desafios ao planejamento urbano numa perspectiva sócio-ambiental. Revista do Departamento de Geografia, v. 16, p. 46-60, 2005.

DERECZYNSKI, C. P.; SILVA, J. O.; MACHADO, C. O. Climatologia da precipitação no município do Rio de Janeiro. Revista Brasileira de Meteorologia, v. 24, n. 1, p. 24-38, 2009.

DESOUZA, S. et al. Understanding Spatiotemporal Patterns and Drivers of Urban Flooding Using Municipal Reports. Hydrological Processes, 2024. (Nota: Este artigo foi citado como referência, mas os detalhes completos de publicação como volume e página podem ser de um pré-print ou de uma versão aceita, a serem confirmados na publicação final).

GEORGANTA, C. et al. Critical Rainfall Thresholds as a Tool for Urban Flood Identification in Attica Region, Greece. Atmosphere, v. 13, n. 5, p. 698, 2022.

HENAO SALGADO, M. J.; ZAMBRANO NÁJERA, J. Assessing Flood Early Warning Systems for Flash Floods. Frontiers in Climate, v. 4, p. 787042, 2022.

ISAAKS, E. H.; SRIVASTAVA, R. M. An Introduction to Applied Geostatistics. New York: Oxford University Press, 1989.

KAMPF, S. K. et al. Rainfall Thresholds for Flow Generation in Desert Ephemeral Streams. Water Resources Research, v. 54, n. 12, p. 9935-9950, 2018.

MONTESARCHIO, V. et al. Comparison of methodologies for flood rainfall thresholds estimation. Natural Hazards, v. 75, n. 1, p. 909-934, 2015.

PAPAGIANNAKI, K. et al. Flash flood occurrence and relation to the rainfall hazard in a highly urbanized area. Natural Hazards and Earth System Sciences, v. 15, n. 8, p. 1859-1871, 2015.

PEREIRA, R. M. S.; WANDERLEY, H. S.; DELGADO, R. C. Homogeneous regions for rainfall distribution in the city of Rio de Janeiro associated with the risk of natural disasters. Natural Hazards, v. 111, p. 333-351, 2022.

PUTRI QATRINNADA, W. F. et al. A literature review: rainfall thresholds as flash flood monitoring for an early warning system. Water Practice & Technology, v. 19, n. 11, p. 4486, 2024.

QIAN, K. et al. Urban pluvial flooding prediction by machine learning approaches – a case study of Shenzhen city, China. Advances in Water Resources, v. 145, p. 103719, 2020.

RAMOS FILHO, G. M. et al. An improved rainfall-threshold approach for robust prediction and warning of flood and flash flood hazards. Natural Hazards, v. 105, p. 2409–2429, 2021.

RAMOS FILHO, G. M. Performance of rainfall threshold for flood identification from ground- and satellite-based (sub)daily data. 2021. 99 f. Tese (Doutorado em Engenharia Civil e Ambiental) – Centro de Tecnologia, Universidade Federal da Paraíba, João Pessoa, 2021.

ROSSI, M. et al. Statistical approaches for the definition of landslide rainfall thresholds and their uncertainty using rain gauge and satellite data. Geomorphology, v. 285, p. 16-27, 2017.

SHEPARD, D. A two-dimensional interpolation function for irregularly-spaced data. In: ACM '68: PROCEEDINGS OF THE 1968 23RD ACM NATIONAL CONFERENCE, New York, 1968. Anais... New York: Association for Computing Machinery, 1968. p. 517-524.

SIMOYAMA, F. O. Location models to optimize flood monitoring networks. 2023. Dissertação (Mestrado) – Instituto Nacional de Pesquisas Espaciais, São José dos Campos, 2023.

THIESSEN, A. H. Precipitation averages for large areas. Monthly Weather Review, v. 39, n. 7, p. 1082-1084, 1911.
TIAN, X. et al. Critical rainfall thresholds for urban pluvial flooding inferred from citizen observations. Science of The Total Environment, v. 689, p. 258-268, 2019.
VIANA, H. S.; POLIFKE, F. Urban flooding in a tropical coastal environment: Rainfall-impact patterns for early warning. Urban Climate, v. 68, p. 103091, 2026. https://doi.org/10.1016/j.uclim.2026.103091.


