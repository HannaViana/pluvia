## PLANO DE TRABALHO PARA PRORROGAÇÃO DE PRAZO (MESTRADO)

**Atualização — 2ª solicitação de prorrogação**

**Discente:** Hanna Soares Viana

**Orientador:** Prof. Dr. Fabricio Polifke da Silva

**Título:** A Ocorrência de Alagamentos na Cidade do Rio de Janeiro: Uma Análise Baseada em Dados do COR-Rio e do Alerta Rio

---

## 1. Objetivos da Dissertação

O objetivo central desta pesquisa é investigar a relação empírica entre eventos de precipitação e a ocorrência de alagamentos no município do Rio de Janeiro, a partir da integração dos dados pluviométricos do Sistema Alerta Rio (33 estações, dados de 15 em 15 minutos) com os 4.868 registros georreferenciados de ocorrências do Centro de Operações Rio (COR-Rio), no período de 2015 a 2024.

Busca-se estabelecer limiares de chuva que possam subsidiar sistemas de alerta precoce e a gestão de riscos hidrológicos urbanos. Conforme recomendado pela banca de qualificação (22/08/2025) e consolidado ao longo da primeira prorrogação (mar–ago/2026), o escopo permanece ampliado para incluir:

- Substituição dos Polígonos de Thiessen por sub-bacias hidrográficas como unidade de análise espacial — **concluída**, com refinamento adicional: a agregação de chuva por sub-bacia foi feita por ponderação de área (interseção dos Polígonos de Thiessen com as 55 sub-bacias do município).
- Evolução metodológica dos limiares: em vez de uma curva de potência I-D simples por sub-bacia (conforme previsto originalmente), foi desenvolvida e validada uma abordagem baseada no **Índice de Precipitação Antecedente (API)**, com curva exponencial (I = a·e^(b·API) + c) e **otimização do coeficiente de decaimento K por sub-bacia**, por se mostrar mais aderente ao comportamento hidrológico observado.
- Análise de co-ocorrência espacial entre ocorrências de bolsão d'água e de alagamento no mesmo local, identificando padrões de escalonamento de severidade — **concluída**.
- Desenvolvimento de um modelo de alerta operacional baseado nos novos limiares e na precipitação antecedente, com validação quantitativa de desempenho — **concluída**, com os resultados de validação (POD/FAR/PPV por sub-bacia e por estação do ano) já consolidados e incorporados ao artigo científico.

## 2. Resumo do Plano de Trabalho

O plano de trabalho consegue a integração, reprocessamento e análise das bases de dados do Alerta Rio e do COR-Rio para o período de 2015–2024, utilizando as sub-bacias hidrográficas. Situação atual de cada frente:

| Tópico | Status |
|---|---|
| 2.1 Revisão Bibliográfica Complementar | **Concluída** (sub-bacias vs. Thiessen; limiares I-D/API) |
| 2.2 Reestruturação da Análise Espacial (Sub-bacias) | **Concluída** |
| 2.3 Análise de Co-ocorrência Espacial (bolsão e alagamento no mesmo local) | **Concluída** |
| 2.4 Análise Multivariada por Sub-bacias | **Concluída** (cruzamento de ocorrências, tipos de evento e desempenho de limiar por sub-bacia e por estação do ano) |
| 2.5 Modelagem de Limiares por Unidade Hidrológica | **Concluída**, com metodologia evoluída para API + K otimizado + sazonalidade |
| 2.6 Refinamento de Intensidade Pluviométrica | **Pendente** |
| 2.7 Modelo de Alerta e Validação | **Concluída** — resultados de validação incorporados ao artigo científico |

## 3. Cronograma do Plano de Trabalho: Progresso e Dificuldades

### 3.1 Atividades Concluídas

Além das etapas já relatadas na solicitação de prorrogação anterior (coleta e organização dos dados do COR-Rio e do Alerta Rio, limpeza e pré-processamento, caracterização espaço-temporal geral, tipificação das ocorrências, Exame de Qualificação e submissão do artigo à Urban Climate em fevereiro/2026), as seguintes etapas foram concluídas durante o período de prorrogação (março–agosto/2026):

| Atividade | Período | Status |
|---|---|---|
| Obtenção e processamento dos dados de sub-bacias hidrográficas do município do RJ (55 sub-bacias identificadas) e cálculo dos pesos de agregação de chuva por sub-bacia | Mar/2026 | Concluída |
| Reatribuição espacial das 4.868 ocorrências e das 33 estações pluviométricas às sub-bacias, substituindo a associação por Polígonos de Thiessen | Mar–Abr/2026 | Concluída |
| Cálculo do Índice de Precipitação Antecedente (API) por sub-bacia (janelas de 1 a 10 dias) e classificação dos eventos em EA/ESA | Abr–Mai/2026 | Concluída |
| Ajuste de limiares API por sub-bacia (curva exponencial intermediária) para 41 das 55 sub-bacias, avaliados em 10 escalas temporais (15 min a 24h), com métricas de POD e FAR | Mai/2026 | Concluída |
| Otimização do coeficiente de decaimento K por sub-bacia (grid search K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95}) e comparação de desempenho com K fixo em 0,85 | Mai–Jun/2026 | Concluída |
| Separação sazonal dos limiares API (verão, outono, inverno, primavera) com K ótimo por estação e comparação com o limiar anual | Jun/2026 | Concluída |
| Geração de 10 novos gráficos para publicação científica (charts 17 a 28): zonas de alerta API por sub-bacia, limiares I-D por sub-bacia, análise sazonal e comparação com K fixo | Mai–Jun/2026 | Concluída |
| Resposta à primeira rodada de pareceres da revista Urban Climate (revisão maior solicitada), incluindo nova seção com limiares API por sub-bacia (39 sub-bacias) e métricas de desempenho (POD/FAR/PPV) — resultados de validação do modelo de alerta consolidados | Jun/2026 | Concluída |
| Análise de co-ocorrência espacial entre ocorrências de bolsão d'água e de alagamento no mesmo local, identificando padrões de escalonamento de severidade | Jul–Ago/2026 | Concluída |
| Redação dos capítulos de Introdução, Fundamentação Teórica e Materiais e Métodos da dissertação, e dos Resultados até a análise API por sub-bacia | Jun–Set/2026 | Concluída (redação em andamento) |

### 3.2 Principais Resultados Obtidos (atualização)

- Para 41 das 55 sub-bacias do município, os limiares API ajustados apresentaram Probabilidade de Detecção (POD) entre 0,14 e 1,0 e Taxa de Alarmes Falsos (FAR) entre 0,004 e 0,52, com melhor desempenho geral para janelas antecedentes de 1 a 3 dias.
- O coeficiente de decaimento K = 0,60 mostrou-se ótimo para 34% das sub-bacias, indicando drenagem rápida em bacias altamente urbanizadas; valores elevados (0,90–0,95) predominam em sub-bacias com corpos d'água internos.
- Dez sub-bacias apresentaram ganho expressivo de desempenho com K otimizado em relação ao K fixo (0,85), com destaque para o Canal do Mangue (+0,083) e Arroio Fundo/Rio Grande (+0,070).
- A separação sazonal reduziu a FAR média de 0,757 para 0,658 no inverno (−10 pontos percentuais); os limiares de verão superaram os anuais em 77% dos casos.

### 3.3 Dificuldades e Justificativa da Nova Prorrogação

A necessidade de uma segunda prorrogação decorre de fatores que ampliaram o volume de trabalho analítico previsto na solicitação anterior:

1. **Aprofundamento metodológico não previsto:** o ajuste de um limiar de potência I-D simples por sub-bacia (conforme planejado originalmente) mostrou desempenho insuficiente nos testes preliminares. Foi necessário desenvolver, testar e validar uma abordagem baseada em precipitação antecedente (API) com otimização individual do coeficiente de decaimento K por sub-bacia — um esforço analítico significativamente maior do que o previsto, mas que resultou em limiares mais robustos e cientificamente defensáveis.
2. **Multiplicação da matriz de análise pela sazonalidade:** a extensão do modelo para quatro estações do ano (55 sub-bacias × 10 janelas temporais × 7 valores de K testados, por estação) multiplicou o tempo de processamento, validação e geração de figuras.
3. **Revisão maior solicitada pela Urban Climate:** os pareceres da primeira rodada de revisão exigiram a incorporação de uma análise completa de limiares por sub-bacia diretamente no corpo do artigo, absorvendo parte do tempo que seria dedicado à redação da dissertação.
4. **Redação da dissertação postergada:** por consequência dos itens acima, restou pouco tempo, dentro do prazo da primeira prorrogação, para a redação dos capítulos de Resultados/Discussão e Conclusão da dissertação e para o refinamento da análise de intensidade pluviométrica no horário do bolsão — únicas etapas do plano original ainda pendentes.

*Nota sobre o escopo:* a análise de variáveis ambientais adicionais (distância à rede hidrográfica e influência da maré), inicialmente prevista após a qualificação, foi retirada do escopo do trabalho. A análise de co-ocorrência espacial entre bolsão e alagamento foi mantida e já foi concluída.

Diante disso, solicita-se nova prorrogação de prazo, de **setembro a dezembro de 2026**, para concluir as análises pendentes e finalizar a redação da dissertação.

## 4. Cronograma do que será feito até a nova data de defesa

O período de prorrogação adicional (setembro a dezembro de 2026) será utilizado, com prioridade, para redigir e finalizar a dissertação — atividade que demanda os três meses centrais deste cronograma (set–nov/2026) — restando apenas o refinamento pontual da análise de intensidade pluviométrica como tarefa analítica ainda em aberto.

| Atividade | Mês 1 (Set) | Mês 2 (Out) | Mês 3 (Nov) | Mês 4 (Dez) |
|---|---|---|---|---|
| Gráficos de intensidade pluviométrica no horário de início do bolsão vs. intensidade máxima do evento | X | | | |
| **Redação dos capítulos de Resultados e Discussão** (incluindo co-ocorrência espacial e validação do modelo já concluídas) | X | X | X | |
| Redação do capítulo de Conclusão, Passos Futuros e integração final do manuscrito da dissertação | | | X | |
| Revisão final da dissertação (formatação, figuras, referências, consistência) | | | X | X |
| Acompanhamento da revisão do artigo na Urban Climate (2ª rodada de pareceres, se houver) | X | X | | |
| Preparação para a defesa (apresentação, ensaio, revisão final) | | | | X |
| **DEFESA DA DISSERTAÇÃO** | | | | **Dez/2026** |

**Data prevista para a defesa: Dezembro de 2026.**

---

*Dicas para o preenchimento dos formulários:*

*No formulário de justificativa: manter a opção "Devido à re-elaboração dos métodos de análise, excedeu-se ao prazo inicialmente previsto", reforçando que a extensão adicional decorre do aprofundamento metodológico (limiares API com otimização de K e sazonalidade) exigido tanto pela banca quanto pelos pareceristas da revista Urban Climate, e que o prazo solicitado garante a entrega de um produto final (modelo de alerta operacional validado) com aplicabilidade prática real para a cidade.*
