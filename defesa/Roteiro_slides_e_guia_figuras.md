# Defesa de mestrado: roteiro dos slides e guia das figuras

Defesa: 15/12/2026, 10h30. Tempo-alvo da apresentação: cerca de 35 minutos.

Este documento tem três partes:

1. **Roteiro dos 25 slides**: o que falar em cada um, com tempo e relógio acumulado.
2. **Guia das 23 figuras da dissertação**: o que é cada figura, como ler, o que ela mostra e o que a banca pode perguntar.
3. **Pontos de atenção**: detalhes das figuras que a banca pode notar, com a resposta pronta.

**Versão enviada à banca:** `_Hanna_Viana_CORRETO.pdf` (Desktop). Todos os números deste roteiro foram conferidos com essa versão. O texto dela é idêntico ao do `_Hanna_Viana__REVISADO.docx`; as únicas diferenças são "pólos" → "polos" e a quebra de página de algumas legendas. A numeração das figuras e tabelas é a mesma, mas os **números de página mudam**. Ao citar uma página para a banca, use a do PDF:

| Figura | p. | Figura | p. | Figura | p. | Tabela | p. |
|---|---|---|---|---|---|---|---|
| 1 | 28 | 9 | 54 | 17 | 62 | 1 | 32 |
| 2 | 30 | 10 | 55 | 18 | 63 | 2 | 43 |
| 3 | 35 | 11 | 56 | 19 | 67 | 3 | 65 |
| 4 | 49 | 12 | 57 | 20 | 68 | 4 | 66 |
| 5 | 50 | 13 | 58 | 21 | 71 | 5 | 70 |
| 6 | 51 | 14 | 59 | 22 | 73 | 6 | 70 |
| 7 | 51 | 15 | 60 | 23 | 74 | | |
| 8 | 53 | 16 | 61 | | | | |

---

## Parte 1 — Roteiro dos slides

**Como usar.** Não decore o texto palavra por palavra. Decore a frase-chave de cada slide (em negrito) e os números. O resto você fala com as suas palavras. Os blocos "Se perguntarem" são para a arguição, não para a apresentação.

| # | Slide | Tempo | Relógio |
|---|---|---|---|
| 1 | Capa | 1 min | 1:00 |
| 2 | O problema | 1,5 min | 2:30 |
| 3 | Pergunta de pesquisa | 0,5 min | 3:00 |
| 4 | Hipóteses | 1,5 min | 4:30 |
| 5 | Objetivos | 1 min | 5:30 |
| 6 | Artigo publicado | 0,5 min | 6:00 |
| 7 | Área de estudo (Fig. 2) | 1 min | 7:00 |
| 8 | Dados | 1,5 min | 8:30 |
| 9 | Fluxograma (Fig. 1) | 1,5 min | 10:00 |
| 10 | Pareamento (Fig. 3) | 1,5 min | 11:30 |
| 11 | Três zonas + API (Fig. 18) | 2,5 min | 14:00 |
| 12 | Extensão por sub-bacia | 2 min | 16:00 |
| 13 | Tipos (Fig. 4) | 1 min | 17:00 |
| 14 | Persistência (Figs. 5 e 6) | 1 min | 18:00 |
| 15 | Quando (Fig. 9) | 1 min | 19:00 |
| 16 | Onde (Fig. 12) | 1 min | 20:00 |
| 17 | Rede e topografia (Figs. 15 e 17) | 2 min | 22:00 |
| 18 | Limiares por pluviômetro | 2 min | 24:00 |
| 19 | Sub-bacias: desempenho | 2 min | 26:00 |
| 20 | Micro Bacia do Centro (Fig. 20) | 2 min | 28:00 |
| 21 | O papel de K | 2 min | 30:00 |
| 22 | Sazonalidade | 2 min | 32:00 |
| 23 | Hipóteses revisitadas | 1,5 min | 33:30 |
| 24 | Conclusões | 1 min | 34:30 |
| 25 | Obrigada | 0,5 min | 35:00 |

**Marcos para olhar o relógio.** No slide 11 você deve estar perto de 14 minutos. No slide 18, perto de 24. Se estiver atrasada, encurte os slides 13 a 16, que são descritivos e estão no artigo publicado.

---

### Slide 1 — Capa (1 min)

> Bom dia a todos. Agradeço aos membros da banca pela presença e pela leitura do trabalho, e ao meu orientador, professor Fabricio. Vou apresentar a dissertação "Limiares de precipitação para alerta precoce de alagamentos urbanos no Rio de Janeiro". **Em uma frase: eu junto a chuva medida pelo Alerta Rio com os alagamentos registrados pelo COR-Rio para descobrir quanta chuva basta para alagar cada parte da cidade.**

---

### Slide 2 — O problema (1,5 min)

> Alagamentos param a cidade: afetam a mobilidade, a saúde e as operações da prefeitura. No Rio, três fatores se somam. O relevo: maciços íngremes escoam a água rapidamente para as baixadas, onde está a maior parte da cidade. A ocupação: o solo é muito impermeabilizado e a drenagem nem sempre acompanhou o crescimento. E a chuva: no verão, tempestades convectivas curtas e intensas sobrecarregam a drenagem em minutos.
>
> **A lacuna é que faltam limiares de chuva locais, calibrados com os impactos que de fato aconteceram.** Em geral, chuva e impacto são estudados separadamente. Este trabalho junta as duas coisas.

---

### Slide 3 — Pergunta de pesquisa (0,5 min)

> A pergunta que guia o trabalho é: **quanta chuva, em quanto tempo e sobre que condição antecedente basta para gerar alagamento em cada parte da cidade?** Ela tem três partes: intensidade e duração, chuva dos dias anteriores, e a dimensão espacial.

Pause depois de ler a pergunta. É o slide mais curto e o que dá o tom do resto.

---

### Slide 4 — Hipóteses (1,5 min)

> Formulei três hipóteses.
>
> **H1, condição antecedente:** se o sistema já está carregado pela chuva dos dias anteriores, basta menos intensidade para alagar.
>
> **H2, memória heterogênea:** a velocidade com que essa memória se perde, representada pelo coeficiente K do índice de precipitação antecedente, o API, varia entre as sub-bacias.
>
> **H3, sazonalidade:** limiares separados por estação do ano reduzem os alarmes falsos no período seco sem perder detecção.
>
> Volto às três no final.

---

### Slide 5 — Objetivos (1 min)

> O objetivo geral é investigar a relação entre a chuva do Alerta Rio e os alagamentos do COR-Rio e estabelecer limiares que possam apoiar o alerta precoce. Os três objetivos específicos seguem a ordem dos resultados: **primeiro caracterizar onde, quando e por quanto tempo os alagamentos acontecem; depois ligar cada ocorrência à chuva; e, por fim, estabelecer os limiares, por pluviômetro e por sub-bacia, condicionados à chuva antecedente.**

---

### Slide 6 — Artigo publicado (0,5 min)

> Uma parte deste trabalho já foi publicada na Urban Climate, volume 68, em 2026. Corresponde às seções 4.1 a 4.4 da dissertação, e a primeira página está no Apêndice A. **O que vem depois, a extensão por sub-bacia, a otimização de K e a análise sazonal, é contribuição própria da dissertação.**

Esse slide é importante. Ele mostra à banca, logo no início, o que é novo em relação ao artigo.

---

### Slide 7 — Área de estudo (Figura 2) (1 min)

> A área de estudo é o município do Rio de Janeiro. No mapa da direita, a topografia mostra os três maciços: Tijuca, Pedra Branca e Gericinó-Mendanha, separados por baixadas onde está a maior parte da ocupação. Os pontos laranja são os **33 pluviômetros do Alerta Rio**. Na análise por sub-bacia, usei as **51 sub-bacias hidrográficas do Data.Rio**.

Aponte os três maciços no mapa. Isso prepara a discussão sobre a topografia no slide 17.

---

### Slide 8 — Dados (1,5 min)

> São duas bases operacionais, de abril de 2015 a março de 2024. A chuva vem do Alerta Rio: 33 pluviômetros com registro a cada 15 minutos. O impacto vem do COR-Rio: **dos 87.620 registros brutos, selecionei os 4.868 de acúmulo de água em via.** Eles foram agrupados em três classes de severidade pela altura da lâmina: Tipo I, lâmina d'água, de 0 a 15 centímetros; Tipo II, bolsão d'água, de 15 a 30; e Tipo III, alagamento, de 30 a 50. Dos 4.868, 4.532 têm coordenadas válidas e entram nas análises espaciais.

**Os três N que você precisa saber:**

| N | O que é | Onde aparece |
|---|---|---|
| 4.868 | Banco descritivo (Tipos I, II e III) | Tipo, duração, padrões temporais |
| 4.532 | 4.868 com coordenadas válidas | Mapas, densidade, distância ao pluviômetro |
| 4.350 | Tipos II e III com coordenadas | Análise EA/ESA por sub-bacia |

---

### Slide 9 — Fluxograma (Figura 1) (1,5 min)

> O método tem quatro etapas. **Etapa 1:** as duas bases. **Etapa 2:** a limpeza, a definição dos eventos de chuva, separados por pelo menos 6 horas secas, e o pareamento de cada ocorrência com um pluviômetro, pelos polígonos de Thiessen. **Etapa 3:** os dias são classificados em com alagamento, EA, e sem alagamento, ESA, em duas escalas, pluviômetro e sub-bacia, e calcula-se o API. **Etapa 4:** os limiares de três zonas e a avaliação. As caixas lilás, à direita, são as análises descritivas e topográficas. Os próximos slides detalham cada etapa.

Não leia todas as caixas. Percorra as quatro faixas de cima para baixo com o ponteiro.

---

### Slide 10 — Pareamento (Figura 3) (1,5 min)

> Para ligar chuva e impacto, **cada ocorrência é atribuída ao pluviômetro cujo polígono de Thiessen a contém, e ao dia em que começou.** A unidade de análise é o dia com pelo menos 10 milímetros. Na escala do pluviômetro, o dia é EA quando há pelo menos quatro ocorrências no polígono. Na sub-bacia, testei dois critérios: pelo menos uma e pelo menos quatro. Para cada dia, calculo a intensidade de pico em dez durações, de 15 minutos a 24 horas.
>
> Uma limitação conhecida: Thiessen não considera barreiras topográficas, e não pude validar com radar.

**Se perguntarem:**

- **Por que 10 mm?** Segue Ramos Filho et al. (2021). Elimina dias de chuva fraca que quase nunca causam alagamento e que inflariam os ESA.
- **Por que EA ≥ 4 no pluviômetro?** A unidade diária é grosseira, e um único registro num dia pode não ter relação com a chuva medida. Exigir quatro dá mais confiança de que o alagamento foi pluvial.
- **Por que Thiessen e não IDW ou krigagem?** É simples, reprodutível e determinístico: cada ocorrência fica com um único pluviômetro. A sub-bacia, com média ponderada, reduz essa dependência.

---

### Slide 11 — Limiares de três zonas + API (Figura 18) (2,5 min)

Este é o slide mais importante do método. Fale devagar.

> Seguindo Ramos Filho et al. (2021), defini três zonas. No gráfico, o eixo horizontal são as dez durações, e o vertical, a intensidade de pico, em escala logarítmica. Os círculos vermelhos são os dias com alagamento; os quadrados cinza, os dias sem.
>
> **Acima do limiar superior, que é o percentil 99 das intensidades dos dias sem alagamento, quase todo dia alaga. Abaixo do limiar inferior, o percentil 5 dos dias com alagamento, quase nenhum alaga.** Entre os dois fica a zona de incerteza. Ali, quem decide é a chuva antecedente: uma curva exponencial, I = a·e^(b·API) + c. Com mais chuva antecedente, basta menos intensidade.
>
> Os parâmetros são escolhidos por busca em grade, maximizando o score, que é POD vezes PPV vezes um menos FAR. A FAR aqui é FP sobre FP mais VN, e por isso não depende do desbalanceamento entre dias com e sem alagamento. Quem depende é o PPV.

**Explique as quatro cores do alerta (ou guarde para o slide 20):**

| Zona | Onde fica | Leitura |
|---|---|---|
| Vermelho | Acima do limiar superior | Alta probabilidade de alagamento |
| Laranja | Entre a curva API e o limiar superior | Probabilidade elevada |
| Amarelo | Entre o limiar inferior e a curva API | Probabilidade moderada |
| Azul | Abaixo do limiar inferior | Baixa probabilidade |

**As métricas, de cor:**

- **POD** = VP / (VP + FN): dos dias que alagaram, quantos foram alertados.
- **FAR** = FP / (FP + VN): dos dias que **não** alagaram, em quantos haveria alerta. É a POFD.
- **PPV** = VP / (VP + FP): dos alertas emitidos, quantos acertaram.
- **Score** = POD × PPV × (1 − FAR).

---

### Slide 12 — Extensão por sub-bacia (2 min)

> A contribuição própria da dissertação começa aqui: levar a análise para as 51 sub-bacias. **A chuva de cada sub-bacia é a média dos pluviômetros, ponderada pela área de interseção com os polígonos de Thiessen.** São 148 pares pluviômetro–sub-bacia.
>
> O K, que Ramos Filho fixa em 0,85, aqui vira parâmetro de busca, de 0,60 a 0,95, com janelas de 1 a 10 dias: são 70 combinações por sub-bacia e duração. Os empates vão para o valor de referência, 0,85.
>
> A tabela mostra o que K significa. **Com K = 0,60, a chuva de dez dias antes praticamente não conta, com peso de 0,006. Com 0,95, ela ainda pesa 60%.** A meia-vida vai de 1,4 dia a 13,5 dias.
>
> Além do ajuste anual, ajustei os limiares separadamente por estação do ano.

**O API, se pedirem a fórmula:** API_n(t) = Σ K^i · P(t − i), com i de 1 a n dias. O peso da chuva de i dias atrás é K^i. A meia-vida é ln(0,5) / ln(K).

---

### Slide 13 — Tipos (Figura 4) (1 min)

> Começando os resultados. **A grande maioria dos registros é de bolsão d'água, o Tipo II, com 86,6%.** Alagamento, o mais severo, é 9,6%, e lâmina d'água, 3,8%. O problema mais recorrente que o COR-Rio monitora é o acúmulo de menor escala, que afeta a mobilidade, mas não é inundação de grande porte.

---

### Slide 14 — Persistência (Figuras 5 e 6) (1 min)

> A duração mostra outro lado da severidade. Nos Tipos I e II, a mediana é de 1,95 hora. No Tipo III, de 2,99 horas, e a cauda é muito mais longa. **Severidade também é persistência.** Uma ressalva: parte da cauda longa do Tipo III pode refletir a forma como os registros são encerrados, e não só a hidrologia.

---

### Slide 15 — Quando (Figura 9) (1 min)

> No tempo, o padrão acompanha o regime de chuva da cidade. **Quase metade dos registros está no verão, 47,9%, com pico em fevereiro: 969 registros, média de 107,7 por mês.** O inverno tem só 307. Nas estações quentes, as ocorrências se concentram no fim da tarde e à noite, coerente com as tempestades convectivas.

**Se perguntarem sobre o horário:** os horários do banco estão marcados como UTC. Se forem de fato UTC, o pico em hora local fica três horas antes, ou seja, por volta das 15h às 17h no verão. Não pude confirmar o fuso com o COR-Rio.

---

### Slide 16 — Onde (Figura 12) (1 min)

> No espaço, os registros formam pontos críticos que se repetem, não aleatórios. **A maior densidade está no Centro, na Zona Sul, na Barra da Tijuca e em eixos da Zona Norte.** A Zona Oeste é heterogênea: a Barra concentra registros, e Santa Cruz e Campo Grande têm poucos. O Tipo I é mais localizado no corredor costeiro; o Tipo III é mais difuso.

Lembre de dizer que o registro depende de exposição: só se registra onde há via e gente passando.

---

### Slide 17 — Rede e topografia (Figuras 15 e 17) (2 min)

> Dois resultados de apoio. À esquerda: **metade das ocorrências está a menos de 1,81 quilômetro de um pluviômetro, e 90% a menos de 3,59.** Isso sustenta o pareamento por Thiessen, mas proximidade não garante representatividade em chuva convectiva.
>
> À direita: comparei elevação, declividade e distância à drenagem entre Tipo II e Tipo III. Só a declividade difere, com efeito pequeno, e a regressão logística tem AUC de 0,58, pouco melhor que o acaso. **Mas, agregando por polígono, áreas mais planas têm maior fração de Tipo III, com correlação de Spearman de −0,711.** A relação entre relevo e severidade depende da escala.

---

### Slide 18 — Limiares por pluviômetro (2 min)

> Na escala do pluviômetro, 13 estações tiveram amostra suficiente, com 129 dias EA e 4.291 ESA. **Os limiares inferiores de 1 hora variam de 5,91 a 25,11 mm/h entre as estações. Ou seja, um limiar único para a cidade não serve.**
>
> O POD do limiar inferior é alto, de 0,75 a 0,94, mas a FAR também pode ser alta, de 0,12 a 0,73. Onde o sinal é claro, o API derruba a FAR: na estação 27, ela cai para 0,02, com POD de 0,75 e janela de 9 dias.
>
> Limiares só para o Tipo III não foram possíveis: nenhuma estação chegou a 20 dias EA só com Tipo III.

Diga que esses são os resultados do artigo. Daqui em diante, é tudo novo.

---

### Slide 19 — Sub-bacias: desempenho (2 min)

> Na escala da sub-bacia, com o critério EA ≥ 1, os limiares foram definidos para 39 sub-bacias e a curva API para 37. **Só com o limiar inferior, a FAR média é 0,731: haveria alerta em quase três de cada quatro dias sem alagamento. Com o sistema completo, limiares mais a curva API, a FAR cai para entre 0,01 e 0,46.**
>
> As melhores sub-bacias ficam na área central e na bacia da Baía de Guanabara: Micro Bacia do Centro, Acari/Pavuna/Meriti, Canal do Mangue, Canal do Cunha e Arroio Fundo. Todas usaram janela de 10 dias, e quatro delas com K de 0,90 ou 0,95.

**Se perguntarem por que o PPV é tão baixo (0,123 no limiar inferior):** há cerca de 11 dias ESA para cada dia EA. Mesmo uma FAR moderada gera mais alertas falsos do que verdadeiros. A FAR não depende dessa proporção; o PPV, sim.

---

### Slide 20 — Micro Bacia do Centro (Figura 20) (2 min)

> Este é o exemplo da Micro Bacia do Centro, a de melhor desempenho, com 128 dias EA e 220 ESA. A figura mostra os limiares de intensidade-duração sem tolerância, à esquerda, e com tolerância, à direita. **Com tolerância, a zona intermediária fica mais estreita, e é nela que a curva API trabalha.**
>
> Na duração de 2 horas, com K = 0,95 e janela de 10 dias, **o sistema completo detecta cerca de dois terços dos dias com alagamento, POD de 0,675, com FAR de 0,162; e, quando alerta, acerta em 71% das vezes.** O score é 0,404. A Figura 19 da dissertação mostra as quatro zonas de alerta nas dez durações.

Tenha a Figura 19 pronta como slide extra. É a figura que a banca mais provavelmente vai pedir.

---

### Slide 21 — O papel de K (2 min)

> O que aprendemos sobre K. Das 370 combinações com curva API: **em 55% há um único K ótimo, e nelas predominam valores altos: K ≥ 0,90 em metade dos casos. Em 15%, K é indiferente**: os sete valores dão o mesmo score, ou seja, os dados não identificam a memória. Os outros 30% são empates parciais.
>
> E o ganho de otimizar K é pequeno: **no máximo 0,04 de score**, no Galeão. No Centro, de 0,399 para 0,404. **Conclusão prática: K = 0,85 serve para operar; otimizar K serve para diagnosticar onde a memória é longa.**
>
> Uma interpretação alternativa para K alto: ele pode capturar a persistência de regimes chuvosos, como episódios de ZCAS, mais do que água armazenada.

---

### Slide 22 — Sazonalidade (2 min)

> Separando por estação do ano, **o inverno é onde a especificidade mais melhora: a FAR média do limiar inferior cai de 0,731 para 0,593, e o score sobe de 0,023 para 0,098. Mas o POD também cai, de 0,888 para 0,789.** E só 11 sub-bacias têm amostra suficiente no inverno, contra 39 no ano todo. Para as demais, o limiar anual continua sendo a alternativa operacional.
>
> As maiores reduções de FAR no inverno foram no Rio das Pedras, de 0,761 para 0,077, na Micro Bacia do Centro e no Canal do Cunha.

---

### Slide 23 — Hipóteses revisitadas (1,5 min)

> Voltando às hipóteses.
>
> **H1, confirmada em parte:** o API reduz os alarmes falsos onde o sinal é claro; nas melhores sub-bacias, a chuva de cerca de dez dias antes modula o limiar.
>
> **H2, confirmada em parte:** a memória varia entre sub-bacias, com K alto em metade dos casos de K único e K baixo em um terço, mas em 15% os dados não distinguem K. E a ligação entre K e o tipo de bacia não foi testada diretamente.
>
> **H3, não confirmada:** a hipótese dizia "sem perder detecção", e o POD caiu no inverno. **Prefiro apresentar isso como resultado: o teste foi feito e a resposta foi negativa.**

Diga a última frase com segurança. Uma hipótese rejeitada não é defeito do trabalho.

---

### Slide 24 — Conclusões (1 min)

> Para fechar. **As contribuições:** um pareamento chuva–impacto reprodutível com dados operacionais, limiares locais por pluviômetro e por sub-bacia, e a validação de K = 0,85 como escolha operacional.
>
> **As limitações:** avaliei só dentro da amostra; Thiessen não foi validado com radar; os registros do COR-Rio são humanos; e não usei dados de maré.
>
> **Os próximos passos** atacam essas limitações: validação com anos fora da amostra, chuva por radar, inclusão da maré e um teste operacional com o COR-Rio.

---

### Slide 25 — Obrigada (0,5 min)

> Agradeço a atenção da banca e fico à disposição para as perguntas.

Pare de falar e espere. Não preencha o silêncio.

---

## Parte 2 — Guia das 23 figuras da dissertação

Para cada figura: **o que é**, **como ler**, **o que mostra** e **o que a banca pode perguntar**. As figuras marcadas com ★ estão nos slides; as outras você deve saber explicar se a banca abrir a dissertação nelas.

**Figuras de apoio (não estão nos slides):** 7, 8, 10, 11, 13, 14, 16, 19, 21, 22 e 23. Recomendo ter as Figuras 19, 21 e 23 como slides extras no fim da apresentação, porque são as mais prováveis de serem pedidas.

---

### Figura 1 ★ — Fluxograma metodológico (Seção 3; slide 9)

**O que é:** o resumo de todo o método em quatro faixas horizontais: 1. Dados, 2. Pré-processamento, 3. Classificação e agregação, 4. Limiares e avaliação.

**Como ler:** as cores das caixas indicam a natureza de cada passo.

| Cor | Natureza |
|---|---|
| Azul | Dados de entrada |
| Verde | Processamento |
| Laranja | Limiares |
| Lilás | Análises descritivas e estatísticas |
| Verde-água | Avaliação |

**O que mostra, de cima para baixo:**

1. **Dados:** Alerta Rio (33 pluviômetros, 15 min, 10/04/2015 a 26/03/2024) e COR-Rio (87.620 registros).
2. **Pré-processamento:**
   - Eventos de chuva: intervalo seco mínimo de 6 h; D = duração; I = intensidade máxima em 1 h.
   - Depuração do COR-Rio: banco descritivo de 4.868 e subconjunto restrito de 4.346 (Tipos II e III).
   - Thiessen: associação espacial (ocorrência → pluviômetro) e temporal (início da ocorrência dentro do evento).
3. **Classificação e agregação:**
   - Dois ramos laranja: por estação (13 estações; EA ≥ 4) e por sub-bacia (51 sub-bacias; 148 pares; EA ≥ 1 e EA ≥ 4).
   - Os dois ramos convergem para o cálculo do API, com janelas de 1 a 10 dias.
4. **Limiares e avaliação:**
   - Três zonas (P99 ESA, P5 EA, curva exponencial), seguidas da busca em grade.
   - K = 0,85 na estação e K de 0,60 a 0,95 na sub-bacia; empates vão para 0,85.
   - Limiares anuais e sazonais (mín. 10 dias, com ≥ 3 EA e ≥ 3 ESA), seguidos da avaliação.
5. **Caixas lilás à direita:** caracterização espaço-temporal (4.868 registros) e controles topográficos (3.918 Tipo II × 428 Tipo III).

**Pergunta provável:** "Por que o subconjunto tem 4.346 e não 4.350?" Dos 4.350 georreferenciados, 4 Tipo II ficaram fora dos polígonos de Thiessen (Seção 3.2.3).

---

### Figura 2 ★ — Localização da área de estudo (Seção 3.1; slide 7)

**O que é:** três mapas encaixados.

**Como ler:**

- (a) América do Sul, com o Brasil em verde e o Rio destacado.
- (b) Estado do Rio de Janeiro, com o município em laranja.
- (c) Topografia do município: cor de bege a marrom = elevação de 0 a cerca de 1.000 m. Pontos laranja numerados = os 33 pluviômetros.

**O que mostra:** os três maciços (Gericinó-Mendanha a noroeste, Pedra Branca a oeste-centro, Tijuca no leste) separam baixadas. A rede é bem mais densa no leste (Centro, Zona Sul, Zona Norte) do que no oeste.

**Mensagem:** o relevo cria contrastes em poucos quilômetros: encostas geram escoamento rápido, baixadas acumulam. A rede é desigual, o que afeta o tamanho dos polígonos de Thiessen.

**Atenção:** os rótulos desta figura estão em inglês ("South America", "Elevation"), porque vieram do artigo. Se notarem, diga que a figura é a mesma do artigo publicado.

---

### Figura 3 ★ — Polígonos de Thiessen (Seção 3.4; slide 10)

**O que é:** o município dividido em 33 polígonos, um por pluviômetro. Cada polígono é a área mais próxima daquele pluviômetro do que de qualquer outro (diagrama de Voronoi), recortada pelo limite municipal.

**Como ler:** cada cor é um polígono, e o número é o identificador da estação.

**O que mostra:** os polígonos são pequenos no leste, onde a rede é densa (estações 1 a 7, 15, 16, 31, 32, 33), e enormes no oeste (estações 22, 26, 27, 20, 25). No oeste, um único pluviômetro representa dezenas de quilômetros quadrados.

**Pergunta provável:** "Um polígono que cruza um maciço não mistura chuvas diferentes?" Sim. É a limitação de Thiessen, que não considera barreiras topográficas. A agregação por sub-bacia reduz parte dessa dependência, e a validação com radar fica como trabalho futuro.

---

### Figura 4 ★ — Distribuição dos tipos de ocorrência (Seção 4.1; slide 13)

**O que é:** barras horizontais com o número de registros por tipo (N = 4.868).

**O que mostra:**

| Tipo | Registros | % |
|---|---|---|
| Tipo I (lâmina d'água) | 185 | 3,8% |
| Tipo II (bolsão d'água) | 4.217 | 86,6% |
| Tipo III (alagamento) | 466 | 9,6% |

**Mensagem:** o banco é dominado por acúmulos frequentes de menor escala, que afetam a mobilidade. A predominância do Tipo II sugere limitações locais de drenagem. Perto da costa, a maré também pode contribuir.

**Pergunta provável:** "A menor proporção de Tipo III quer dizer que ele é pouco importante?" Não. Ele é menos frequente, mas é o que impede totalmente a circulação de veículos leves. Por isso tratei os impactos por classe de severidade.

---

### Figura 5 ★ — Duração dos Tipos I e II (Seção 4.1.1; slide 14)

**O que é:** dois painéis sobre a duração dos registros de severidade baixa a moderada.

**Como ler:**

- (a) Histograma da duração em horas. Linhas verticais: média (vermelho, 2,61 h), mediana (verde, 1,95 h) e percentil 90 (laranja pontilhado, 5,71 h).
- (b) Curva acumulada. A linha horizontal em 50% cruza a curva na mediana, e a de 90% no P90.

**O que mostra:**

- A distribuição é assimétrica à direita: a maioria dura até 2 a 3 horas, e poucos registros longos formam a cauda.
- A média é maior que a mediana justamente por causa dessa cauda.
- O gráfico corta em 12 h (N = 4.260 abaixo de 12 h, de 4.400 com duração válida).
- O quadro "Todos os dados" traz as estatísticas sem corte: média 3,29 h, mediana 2,03 h, P90 6,77 h.

**Mensagem:** a tendência central é controlada por eventos curtos. A mediana quase não muda com ou sem o corte, mas a média e o P90 mudam.

---

### Figura 6 ★ — Duração do Tipo III (Seção 4.1.1; slide 14)

**O que é:** o mesmo gráfico da Figura 5, para o Tipo III.

**O que mostra:**

- Abaixo de 12 h (N = 369): mediana de 2,99 h, média de 3,88 h e P90 de 8,36 h.
- Com todas as durações (total de 456 com duração válida): mediana de 4,12 h, média de 8,62 h e P90 de 22,72 h.
- O histograma é mais achatado e espalhado que o da Figura 5. A curva acumulada sobe mais devagar.

**Mensagem:** severidade também é persistência. Há duas explicações, não excludentes:

- **Física:** baixadas críticas, saídas de drenagem restritas, represamento de maré.
- **Operacional:** o registro pode ser encerrado tarde.

**Pergunta provável:** "Como você sabe que a duração é real?" Não sei com certeza. A duração vem dos horários de abertura e fechamento do registro. Por isso apresento as duas interpretações e não testei a maré diretamente.

---

### Figura 7 — Distribuição temporal (Seção 4.2)

**O que é:** dois painéis sobre quando os registros acontecem (N = 4.868).

**Como ler:**

- (a) Média mensal de registros (linha azul com pontos), com intervalo de confiança de 95% (faixa azul clara). A média é calculada entre os anos do período.
- (b) Total de registros por estação do ano (barras).

**O que mostra:**

- **Pico mensal:** fevereiro, com média de 107,7 registros por mês (969 no total). Março, dezembro e janeiro também são altos. O mínimo é em julho, com média de cerca de 14.
- **Totais por estação:**

  | Estação | Registros | % |
  |---|---|---|
  | Verão | 2.330 | 47,9% |
  | Outono | 1.534 | 31,5% |
  | Primavera | 697 | 14,3% |
  | Inverno | 307 | 6,3% |

- **Largura da faixa:** é muito larga no verão, sobretudo em dezembro, de quase 0 a cerca de 170. Isso indica grande variabilidade entre anos: alguns verões tiveram poucos episódios de chuva muito impactantes. No inverno, a faixa é estreita, com uma linha de base estável.

**Mensagem:** o padrão acompanha o regime de chuva da cidade: convecção de verão e ZCAS. Os 307 registros no inverno mostram que fatores locais também importam.

**Atenção:** veja o item 2 dos pontos de atenção, sobre julho e sobre como a média foi calculada.

---

### Figura 8 — Distribuição sazonal por tipo (Seção 4.2)

**O que é:** a Figura 7 separada por tipo.

**Como ler:**

- (a) Média mensal por tipo, com IC 95%: Tipo I em azul claro, Tipo II em azul escuro, Tipo III em vermelho.
- (b) Totais por estação para cada tipo.

**O que mostra:**

| Estação | Tipo I | Tipo II | Tipo III |
|---|---|---|---|
| Verão | 79 | 2.054 | 197 |
| Outono | 42 | 1.257 | 235 |
| Inverno | 19 | 282 | 6 |
| Primavera | 45 | 624 | 28 |

- O Tipo II define o formato da curva geral.
- O Tipo III tem pico em março e é **maior no outono (235) do que no verão (197)**. Isso é pouco comentado no texto, então vale saber.
- 197 dos 466 Tipo III (42,3%) e 2.054 dos 4.217 Tipo II (48,7%) estão no verão.

**Mensagem:** os impactos severos não estão dissociados do padrão sazonal geral. O mesmo regime de chuva que causa bolsões causa alagamentos.

**Pergunta provável:** "Por que o Tipo III é maior no outono?" O outono começa em março, ainda chuvoso, com o solo e os canais carregados após o verão. Isso é compatível com a ideia de memória antecedente da H1, mas não foi testado diretamente. Use isso como hipótese, não como resultado.

---

### Figura 9 ★ — Distribuição horária por estação (Seção 4.2; slide 15)

**O que é:** quatro histogramas, um por estação, com o número de registros por hora do dia (0h a 23h).

**Como ler:**

- Linha tracejada cinza: média horária da estação.
- Linha pontilhada vermelha: média + 1 desvio-padrão.
- Barras em vinho: horas acima de média + 1 desvio-padrão, ou seja, as horas de pico.

**O que mostra:**

| Estação | N | Média/h | Média + 1σ | Picos |
|---|---|---|---|---|
| Verão | 2.330 | 97,1 | 165,3 | Bloco contínuo de 17h a 20h |
| Outono | 1.534 | 63,9 | 87,7 | 19h a 22h, com reforço menor às 6h–7h |
| Inverno | 307 | 12,8 | 18,9 | Picos isolados (6h, 7h, 16h, 23h); amostra pequena |
| Primavera | 697 | 29,0 | 40,2 | Picos isolados, incluindo de manhã |

**Mensagem:** nas estações quentes há uma janela bem definida de fim de tarde e noite, coerente com convecção por aquecimento e brisa marítima. Isso orienta o reforço de monitoramento nesse horário.

**Pergunta provável:** "Esses horários estão em hora local?" O banco marca UTC. Se for UTC de fato, o pico local fica cerca de 3 h antes. Não pude confirmar com o COR-Rio.

---

### Figura 10 — Mapa de pontos de acúmulo d'água (Seção 4.3)

**O que é:** cada registro georreferenciado como uma bolha sobre o mapa da cidade, em fundo escuro.

**Como ler:**

- Cor = tipo: azul claro = lâmina; azul = bolsão; laranja = alagamentos e enchentes.
- **Tamanho da bolha = duração do evento.** O título interno da figura é "Mapa de Bolhas: Duração de Eventos por Tipo".

**O que mostra:**

- **Concentrações:** eixos viários da Zona Norte, o Centro, a orla da Zona Sul (Copacabana, Botafogo) e a Barra da Tijuca.
- **Extremo oeste:** Santa Cruz e Campo Grande têm pontos esparsos, mas vários deles são laranja, de alagamento, e grandes, ou seja, longos.

**Mensagem:** os eventos se concentram em corredores. O registro também reflete exposição, porque só se registra onde há via e gente.

**Atenção:** veja o item 4 dos pontos de atenção, sobre o rótulo "Bangu" repetido e os nomes de municípios vizinhos.

---

### Figura 11 — Ocorrências por bairro (Seção 4.3)

**O que é:** um mapa coroplético, em que cada bairro é pintado pelo número de ocorrências, de amarelo-claro (poucas) a vinho (cerca de 390).

**O que mostra:**

- **Mais ocorrências:** a Barra da Tijuca tem o maior número do município (o vinho mais escuro). Em seguida vêm a Lagoa, Copacabana e um conjunto de bairros da região de Madureira, na Zona Norte.
- **Menos ocorrências:** Santa Cruz e Campo Grande. Bangu e Jacarepaguá ficam em posição intermediária.

**Mensagem:** a Zona Oeste não é homogênea. A concentração não se explica só pela chuva: combina baixada, ocupação densa e impermeabilização. Essa hipótese não foi testada.

**Pergunta provável:** "A Barra não lidera só porque é um bairro enorme?" Em parte, sim. Contagem por bairro mistura suscetibilidade com área e exposição. Por isso a dissertação usa também a densidade de kernel (Figura 12), que não depende do limite dos bairros.

---

### Figura 12 ★ — Densidade espacial por tipo (Seção 4.3.1; slide 16)

**O que é:** quatro mapas de densidade de kernel: (a) todos os tipos, (b) Tipo I, (c) Tipo II, (d) Tipo III.

**Como ler:** cinco classes, de Muito Baixa (branco) a Muito Alta (cor mais escura). **As classes são quantis calculados separadamente em cada mapa.** Isso mostra onde cada tipo se concentra *em relação a ele mesmo*. Não dá para comparar a intensidade absoluta entre mapas.

**O que mostra:**

- (a) Núcleo dominante no centro e no leste, com manchas médias na Zona Norte e em partes da Zona Oeste.
- (b) Tipo I: localizado no corredor costeiro (Barra, Zona Sul).
- (c) Tipo II: quase igual ao mapa (a), porque é 86,6% dos registros. Núcleos perto da Lagoa Rodrigo de Freitas, da Baía de Guanabara e do Canal do Mangue.
- (d) Tipo III: mais espalhado, com manchas maiores e menos núcleos definidos.

**Pergunta provável:** "O Tipo III ser difuso não é só efeito da amostra pequena?" Pode ser em parte, porque o kernel suaviza mais quando há poucos pontos. A dissertação reconhece isso. Mas o contraste com o Tipo II sugere que o Tipo III não é uma versão em escala do padrão dominante.

---

### Figura 13 — Densidade espacial sazonal (Seção 4.3.1)

**O que é:** a densidade de kernel de todos os tipos, separada por estação: (a) verão, (b) outono, (c) inverno, (d) primavera.

**Como ler:** a mesma regra da Figura 12. As classes são quantis por mapa, então a comparação é de padrão, não de magnitude.

**O que mostra:**

- **Verão:** os pontos críticos mais extensos, cobrindo boa parte da área urbanizada, com núcleos fortes no leste e no centro.
- **Outono:** padrão ainda claro, mais focado no leste e no centro.
- **Inverno:** o campo se contrai em poucas manchas, sobretudo na costa leste e na Barra.
- **Primavera:** volta a se expandir, sem chegar à extensão do verão.

**Mensagem:** a estação muda não só quantos registros há, mas também o tamanho da área afetada.

---

### Figura 14 — Polígonos de Thiessen com contagem de ocorrências (Seção 4.3.2)

**O que é:** os mesmos 33 polígonos da Figura 3, pintados pelo número de registros que caíram dentro de cada um. Os triângulos vermelhos são os pluviômetros.

**Como ler:** cinco classes, de 2–27 registros (mais claro) a 287–492 (mais escuro).

**O que mostra:**

- **Mais escuros:** os polígonos do leste e do centro, como o 32 (Centro), o 16 (Zona Sul) e o 17 (Barra).
- **Mais claros:** vários polígonos grandes do oeste, como o 20, o 25 e o 27.

**Mensagem:** a contagem por polígono mistura duas coisas: quantos registros há e o tamanho do polígono, que depende da densidade da rede. É a base da escolha das 13 estações com amostra suficiente.

---

### Figura 15 ★ — Distância ao pluviômetro mais próximo (Seção 4.3.2; slide 17)

**O que é:** a distância de cada uma das 4.532 ocorrências georreferenciadas ao pluviômetro mais próximo.

**Como ler:**

- (a) Histograma, com média de 1,98 km, mediana de 1,81 km e P90 de 3,59 km.
- (b) Curva acumulada, que cruza 50% em 1,81 km e 90% em 3,59 km.

**O que mostra:** a grande maioria está a até 4 km de uma estação. A cauda vai até cerca de 12 km, com poucos casos, provavelmente no oeste, onde os polígonos são grandes.

**Mensagem:** a rede cobre bem o banco. Mas **proximidade é condição necessária, não suficiente**: em chuva convectiva, a intensidade pode mudar muito em 2 km.

**Pergunta provável:** "1,8 km é perto o bastante?" Para chuva estratiforme, sim. Para uma célula convectiva, não necessariamente. Por isso o radar está nos trabalhos futuros, e a incerteza de classificação EA/ESA não pôde ser quantificada.

---

### Figura 16 — Controles topográficos (Seção 4.3.3)

**O que é:** três pares de boxplots comparando 3.918 ocorrências Tipo II (amarelo) com 428 Tipo III (verde).

**Como ler:**

- (a) Elevação (m), (b) declividade (graus), (c) distância à drenagem mais próxima (m).
- A caixa vai do 1º ao 3º quartil, a linha preta é a mediana, as hastes mostram a dispersão e os círculos são valores extremos.
- No canto de cada painel: o p do teste de Mann-Whitney (as distribuições diferem?) e o δ de Cliff (quanto diferem).

**O que mostra:**

| Variável | p | δ de Cliff | Leitura |
|---|---|---|---|
| Elevação | 0,621 | −0,015 | Não difere |
| Declividade | < 0,001 | −0,167 | Tipo III em terreno um pouco mais plano |
| Distância à drenagem | 0,341 | −0,028 | Não difere |

- Na declividade, a diferença é significativa, mas o efeito é pequeno e as caixas quase se sobrepõem.
- A regressão logística com as três variáveis tem AUC de cerca de 0,58, em validação cruzada de 5 partições. Uma AUC de 0,5 seria o acaso.

**Como explicar o δ de Cliff:** ele mede a probabilidade de um valor de Tipo III ser maior que um de Tipo II, menos a probabilidade do contrário. Vai de −1 a 1, e zero é nenhuma diferença. Referência usual: |δ| < 0,147 é desprezível e até 0,33 é pequeno.

**Mensagem:** no nível da ocorrência, o relevo não separa bolsão de alagamento.

**Pergunta provável:** "Com p < 0,001, por que você diz que o efeito é pequeno?" Com milhares de pontos, qualquer diferença mínima fica significativa. O δ mostra que ela é pequena na prática.

---

### Figura 17 ★ — Declividade por polígono vs. fração de Tipo III (Seção 4.3.3; slide 17)

**O que é:** um ponto por estação (n = 33). Eixo x: declividade mediana do polígono de Thiessen. Eixo y: fração de Tipo III entre os registros Tipo II + III daquele polígono.

**Como ler:** o número em cada círculo é a estação. A linha tracejada laranja é só um guia visual, não uma regressão ajustada. A estatística é a correlação de Spearman, baseada em postos.

**O que mostra:**

- ρ = −0,711, p < 0,001: quanto mais plano o polígono, maior a fração de alagamentos severos.
- **Extremos:** as estações 6 (cerca de 0,46) e 2 (cerca de 0,33) têm as maiores frações, em terreno muito plano.
- **Exceção:** a estação 26 tem declividade de cerca de 28°, porque o polígono inclui o maciço, e fração de cerca de 0,11. Por ser baseado em postos, o Spearman é pouco sensível a esse ponto.

**Mensagem:** comparada com a Figura 16, mostra que **a relação depende da escala**. Ponto a ponto, fatores locais dominam: boca de lobo, geometria da rua, depressões. Agregando por área, aparece a associação com o relevo plano.

---

### Figura 18 ★ — Dispersão intensidade-duração da estação 24 (Seção 4.4; slide 11)

**O que é:** o gráfico que define o método de limiares, para a estação com mais dias EA (33 EA e 304 ESA).

**Como ler:**

- **Eixos:** o x são as dez durações, de 15 min a 24 h. O y é a intensidade máxima em mm/h, em escala logarítmica.
- **Pontos:** em cada duração, os quadrados cinza são os dias ESA e os círculos vermelhos são os dias EA, deslocados um pouco à direita.
- **(a) Sem tolerância:** limiares brutos. O superior é o **máximo** das intensidades ESA e o inferior é o **mínimo** das intensidades EA.
- **(b) Com tolerância:** o superior é o **P99** das intensidades ESA e o inferior é o **P5** das intensidades EA.

**O que mostra:**

- As intensidades caem com a duração, porque a média em janela longa é menor.
- Em todas as durações, os círculos EA ficam mais altos que a nuvem ESA.
- **(a)** A zona entre os limiares é enorme: um único dia ESA muito intenso empurra o superior para cima, e um único dia EA fraco puxa o inferior para baixo.
- **(b)** A tolerância descarta esses extremos e estreita a zona de incerteza. É nela que o API vai trabalhar.

**Pergunta provável:** "Por que P99 e P5, e não P95 e P10?" Segue Ramos Filho et al. (2021). A ideia é descartar só os casos realmente extremos, mantendo zonas "incondicionais" quase sem erro. Outros percentis mudariam a largura da zona intermediária. Uma análise de sensibilidade a essa escolha é um bom trabalho futuro.

---

### Figura 19 — Zonas de alerta API da Micro Bacia do Centro (Seção 4.5.2)

Esta é a figura mais provável de ser pedida. Tenha-a como slide extra.

**O que é:** dez painéis, um por duração, mostrando o sistema completo de alerta da melhor sub-bacia (critério EA ≥ 1).

**Como ler cada painel:**

- **Eixos:** x = API em mm (a chuva antecedente); y = intensidade de pico em mm/h.
- **Limiares:** linha tracejada vermelha = limiar superior (P99 ESA); tracejada azul = limiar inferior (P5 EA).
- **Curva API:** linha preta contínua, I = a·e^(b·API) + c. Ela é decrescente porque b é negativo: com mais chuva antecedente, basta menos intensidade.
- **Fundo colorido:** as quatro zonas de alerta (vermelho, laranja, amarelo, azul).
- **Pontos:** círculos = dias EA; quadrados cinza = dias ESA.
- **Título:** duração · janela antecedente escolhida · K escolhido.

**O que mostra:**

| Duração | Janela | K |
|---|---|---|
| 15 min | 1 d | 0,85 |
| 30 min | 2 d | 0,90 |
| 1 h | 10 d | 0,85 |
| **2 h** | **10 d** | **0,95** |
| 3 h | 10 d | 0,85 |
| 6 h | 9 d | 0,90 |
| 8 h | 8 d | 0,60 |
| 10 h | 10 d | 0,85 |
| 12 h | 9 d | 0,60 |
| 24 h | 9 d | 0,90 |

- A linha em negrito, 2 h com janela de 10 dias e K = 0,95, é o caso de melhor score: 0,404.
- Na maioria das durações, a janela é longa, de 8 a 10 dias.
- **Formato típico da curva:** ela começa alta com API perto de zero (sem chuva antecedente, só alaga com intensidade alta) e cai rapidamente até se estabilizar perto do limiar inferior.
- **Os pontos:** os círculos EA ocupam sobretudo o laranja e o vermelho; os quadrados ESA, o amarelo e o azul.

**Detalhes de leitura que a banca pode perguntar:**

- **Eixos cortados:** para legibilidade, o eixo x vai até no máximo 100 mm (cerca de 1,15 × P99 do API), e o eixo y até 1,5 × o limiar superior. Alguns dias com API ou intensidade muito altos ficam fora da área desenhada, mas entram no cálculo.
- **K = 0,85 em várias durações:** pode ser K ótimo ou empate. A regra de desempate escolhe 0,85.

---

### Figura 20 ★ — Limiares I-D da Micro Bacia do Centro (Seção 4.5.2; slide 20)

**O que é:** a mesma lógica da Figura 18, agora para a Micro Bacia do Centro (EA = 128, ESA = 220), com a chuva média ponderada da sub-bacia.

**Como ler:**

- (a) Sem tolerância: máximo ESA e mínimo EA.
- (b) Com tolerância: P99 ESA e P5 EA.
- Linha vermelha = superior; tracejada azul = inferior.

**O que mostra:**

- Com tolerância, o limiar superior baixa (em 15 min, de cerca de 97 para cerca de 65 mm/h) e o inferior sobe bastante (de cerca de 4 para cerca de 9 mm/h).
- A zona intermediária fica bem mais estreita.
- **A proporção EA:ESA no Centro é cerca de 1:1,7**, muito mais equilibrada que a média de cerca de 1:11. Isso ajuda a explicar o melhor desempenho.

**Pergunta provável:** "Por que o Centro é a melhor sub-bacia?" Há três razões:

1. Tem muitos dias EA, então a amostra é robusta.
2. A rede de pluviômetros é densa ali.
3. Drena para canais que desembocam na Baía de Guanabara, onde o nível alto após dias chuvosos pode reduzir a vazão. Isso é coerente com a janela de 10 dias e o K alto, mas não foi testado sem dados de nível e maré.

---

### Figura 21 — Resumo sazonal dos limiares API (Seção 4.5.3)

**O que é:** três painéis que resumem a análise sazonal de todas as sub-bacias (critério EA ≥ 1).

**(a) Desempenho do limiar inferior**

- **Como ler:** para cada estação, três barras: POD (azul), FAR (vermelho, com o valor escrito) e score (verde-água). As linhas tracejadas nas mesmas cores são a média anual.
- **O que mostra:** a FAR cai de cerca de 0,75 no verão e no outono para **0,59 no inverno**, o menor valor e bem abaixo da linha anual de 0,731. O POD também cai no inverno, de 0,888 para 0,789. O score é baixo em todas as estações, mas maior no inverno.

**(b) Limiar inferior por estação e duração**

- **Como ler:** boxplots, em escala logarítmica, do limiar inferior entre as sub-bacias, para cada duração e estação: verão em vermelho, outono em laranja, inverno em azul, primavera em verde. O traço preto tracejado é a média anual.
- **O que mostra:**
  - O limiar cai com a duração.
  - Na maioria das combinações, o limiar sazonal fica acima do anual: 77% no verão, 73% no outono, 75% no inverno e 60% na primavera.
  - Isso acontece porque o P5 anual é puxado para baixo pelos dias EA mais fracos de qualquer estação.
  - A primavera tende a ficar abaixo nas durações curtas.

**(c) Identificação de K**

- **Como ler:** barras empilhadas, de 0 a 100% dos casos com curva API, para cada estação e o anual. Cinza = K indiferente; hachurado = empate parcial; cores de azul a vermelho = K único, de 0,60 a 0,95. O valor de n no topo é o número de combinações sub-bacia × duração.
- **O que mostra:**

  | Grupo | n | K indiferente |
  |---|---|---|
  | Verão | 340 | 19% |
  | Outono | 300 | 29% |
  | Inverno | 99 | **73%** |
  | Primavera | 190 | 50% |
  | Anual | 370 | 15% |

  - **Quanto menor a amostra, mais K fica indiferente.** No inverno, os dados não identificam a memória. Isso não quer dizer que ela seja curta.
  - Nos casos de K único, predominam os vermelhos (K ≥ 0,90).

**Pergunta provável:** veja o item 1 dos pontos de atenção, sobre o score do painel (a) e o da Tabela 6.

---

### Figura 22 — Limiares I-D sazonais da Micro Bacia do Centro (Seção 4.5.3)

**O que é:** quatro painéis, um por estação, com os dias EA e ESA do Centro naquela estação.

**Como ler:**

- Linha contínua colorida = limiar superior sazonal.
- Tracejada colorida = limiar inferior sazonal.
- Pontilhada cinza = limiar inferior **anual**, para comparação.
- O título traz o número de dias EA e ESA.

**O que mostra:**

| Estação | EA | ESA |
|---|---|---|
| Verão | 52 | 67 |
| Outono | 42 | 53 |
| Inverno | 7 | 41 |
| Primavera | 27 | 59 |
| **Total** | **128** | **220** |

- **Verão e inverno:** o limiar inferior sazonal fica acima do anual.
- **Primavera:** fica abaixo do anual.
- **Outono:** fica praticamente igual ao anual.
- **Inverno:** só 7 dias EA, então o limiar se apoia em pouquíssimos eventos.

**Mensagem:** separar por estação ajusta o limiar à distribuição de cada estação, mas, no inverno, com muito pouca amostra.

---

### Figura 23 — Zonas de alerta API sazonais da Micro Bacia do Centro (Seção 4.5.3)

**O que é:** a Figura 19 separada por estação. São quatro durações representativas (linhas: 15 min, 1 h, 6 h e 24 h) nas quatro estações (colunas). A grade completa, de 10 × 4, não caberia legível numa página.

**Como ler:** igual à Figura 19. O título de cada painel traz a janela e o K. "K indif." quer dizer que os sete valores de K deram o mesmo score.

**O que mostra:**

| Duração | Verão | Outono | Inverno | Primavera |
|---|---|---|---|---|
| 15 min | 9 d · 0,90 | 2 d · 0,80 | 1 d · indif. | 2 d · 0,75 |
| 1 h | 10 d · 0,80 | 2 d · 0,85 | 1 d · indif. | 2 d · 0,90 |
| 6 h | 9 d · 0,90 | 9 d · 0,60 | 1 d · indif. | 1 d · 0,95 |
| 24 h | 8 d · 0,85 | 10 d · 0,95 | 1 d · indif. | 2 d · 0,90 |

- **Verão:** janelas longas, de 8 a 10 dias, com K de 0,80 a 0,90. A memória antecedente aparece com clareza.
- **Inverno:** K indiferente e janela de 1 dia em todas as durações, porque, com só 7 dias EA, não há como identificar a memória.
- **Detalhe visual no inverno, 1 h:** a curva cai abaixo do limiar inferior. Nesse trecho, o alerta fica limitado pelos próprios limiares, porque a curva é cortada entre o inferior e o superior.

**Mensagem:** a memória longa é mais evidente no verão, a estação com mais amostra. Nas outras, a janela fica curta, sobretudo por falta de dados.

---

## Parte 3 — Pontos de atenção nas figuras

São detalhes que a banca pode notar. Nenhum muda as conclusões, mas é melhor você saber antes.

### 1. Score da Figura 21a vs. Tabela 6

A barra de score do inverno na Figura 21a parece em torno de 0,07, mas a Tabela 6 diz 0,098. A linha anual tracejada fica perto de 0,03, e a tabela diz 0,023.

**Por quê:** as duas usam médias diferentes.

| Grupo | Score dos valores médios (Figura 21a) | Média dos scores (Tabela 6) |
|---|---|---|
| Anual | 0,029 | 0,023 |
| Verão | 0,039 | 0,037 |
| Outono | 0,038 | 0,030 |
| Inverno | 0,074 | 0,098 |
| Primavera | 0,037 | 0,036 |

- **Figura 21a:** calcula POD × PPV × (1 − FAR) com as médias de POD, PPV e FAR.
- **Tabela 6:** calcula o score de cada combinação sub-bacia × duração e depois tira a média.

**Resposta pronta:** "São duas formas de resumir. A tabela traz a média dos scores; o gráfico, o score das métricas médias. Pelas duas, o inverno tem o maior score, de duas a quatro vezes o anual. A conclusão não muda."

### 2. Julho na Figura 7

**O que está no texto:** julho tem a menor média, com "cerca de 30 registros acumulados no período". O trecho está assim no PDF enviado à banca.

**O que os dados dão:** julho tem média de 14,0 registros por mês, em 6 anos com registros, ou seja, 84 no total. O número de 30 não confere.

**Outro detalhe:** a média mensal foi calculada só sobre os meses que tiveram pelo menos um registro. Meses de anos sem nenhum registro não entram como zero. Por isso, nos meses secos, a média fica um pouco inflada.

| Mês | Anos com registro | Total | Média |
|---|---|---|---|
| Junho | 5 | 114 | 22,8 |
| Julho | 6 | 84 | 14,0 |
| Agosto | 7 | 109 | 15,6 |
| Dezembro | 8 | 697 | 87,1 |
| Fevereiro | 9 | 969 | 107,7 |

**Resposta pronta, se perguntarem:** "Julho tem média de cerca de 14 registros por mês, 84 no período. O 'cerca de 30' do texto é um erro de digitação que vou corrigir na versão final. A média considera os anos com registro naquele mês, o que superestima um pouco os meses secos. O padrão sazonal não muda."

### 3. Totais diferentes nas Figuras 5 e 6

**O que a banca pode notar:**

- Na Figura 6, o total do Tipo III é 456, e não 466.
- Na Figura 5, o total dos Tipos I e II é 4.400, e não 4.402 (185 + 4.217).

**Explicação provável:** as figuras de duração só contam registros com horário de fim válido. Não verifiquei isso no script, então confira antes de afirmar.

**Resposta pronta:** "São os registros com duração válida, ou seja, com horário de início e de fim consistentes."

### 4. Rótulos nos mapas

- **Figura 10:** o rótulo "Bangu" aparece duas vezes, uma perto de Realengo, ao norte, e outra no lugar certo. Duque de Caxias e Nova Iguaçu aparecem, mas estão fora do município, como referência.
- **Figura 2:** os rótulos estão em inglês, porque a figura veio do artigo.
- **Figura 9:** o quadro "Pico: …" no canto de cada painel fica sobreposto à legenda e está pouco legível. Os picos estão descritos no texto.

Se notarem algum desses, reconheça e diga que vai corrigir na versão final.

### 5. Eixos cortados nas Figuras 19 e 23

Os eixos das zonas de alerta foram limitados para legibilidade:

- **Eixo x:** API de até no máximo 100 mm.
- **Eixo y:** intensidade de até 1,5 × o limiar superior.

Alguns dias extremos ficam fora da área desenhada, mas entram em todas as métricas.

---

## Resumo de uma página: os números que você precisa saber de cor

| Tema | Número |
|---|---|
| Período | 10/04/2015 a 26/03/2024 |
| Pluviômetros | 33 (Alerta Rio, 15 min) |
| Sub-bacias | 51 (148 pares pluviômetro–sub-bacia) |
| Registros brutos COR-Rio | 87.620 |
| Banco descritivo | 4.868 (I: 185, 3,8% · II: 4.217, 86,6% · III: 466, 9,6%) |
| Com coordenadas | 4.532 |
| Tipos II e III com coordenadas | 4.350 |
| Mediana de duração | I e II: 1,95 h (P90 5,71) · III: 2,99 h (P90 8,36) |
| Verão | 2.330 registros (47,9%) |
| Pico mensal | Fevereiro: 969 registros, média 107,7 |
| Inverno | 307 registros |
| Distância ao pluviômetro | Mediana 1,81 km · P90 3,59 km |
| Topografia | Spearman ρ = −0,711 · AUC ≈ 0,58 |
| Limiares por estação | 13 estações · 129 EA / 4.291 ESA · limiar de 1 h de 5,91 a 25,11 mm/h |
| Estação 27 com API | FAR 0,02 · POD 0,75 · janela de 9 dias |
| Sub-bacias (EA ≥ 1) | Limiares em 39 · curva API em 37 (370 combinações) |
| Limiar inferior, anual | POD 0,888 · FAR 0,731 · PPV 0,123 |
| Sistema completo | FAR de 0,010 a 0,460 |
| Centro (2 h, K 0,95, 10 d) | POD 0,675 · FAR 0,162 · PPV 0,714 · score 0,404 |
| K | 55% K único (K ≥ 0,90 em 50%; K ≤ 0,75 em 33%) · 30% empate parcial · 15% indiferente |
| Ganho máximo ao otimizar K | +0,04 (Galeão) · Centro: 0,399 → 0,404 |
| Inverno | FAR 0,731 → 0,593 · POD 0,888 → 0,789 · 11 sub-bacias · 72 dias EA |
