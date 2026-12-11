# Validação temporal — versão da dissertação × versão corrigida

Calibração 16/04/2015–31/12/2021, teste 01/01/2022–27/03/2024. Mesmo script (`30_validacao_temporal.py`) e
mesmas funções de ajuste; muda só o arquivo de entrada. Métricas somando TP/FP/FN/TN de todas as unidades.

## Pluviômetros (agregado, EA ≥ 4, K = 0,85)

| versão | score ajuste (1 h) | score teste (1 h) | só intensidade, teste (1 h) | score ajuste (média 10 durações) | score teste (média 10 durações) | só intensidade, teste (média 10 durações) |
|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | 0.054 | 0.018 | 0.008 | 0.052 | 0.032 | 0.006 |
| Corrigida, 13 est. | 0.088 | 0.054 | 0.010 | 0.070 | 0.041 | 0.009 |
| Corrigida, 33 est. | 0.066 | 0.052 | 0.012 | 0.065 | 0.050 | 0.011 |

Detalhe em 1 h (curva API):

| versão | período | TP | FP | FN | TN | POD | FAR | PPV | score |
|---|---|---|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | calibracao | 59 | 475 | 44 | 2619 | 0.573 | 0.154 | 0.110 | 0.054 |
| Dissertação (ids antigos) | teste | 10 | 184 | 14 | 858 | 0.417 | 0.177 | 0.052 | 0.018 |
| Corrigida, 13 est. | calibracao | 51 | 248 | 40 | 2858 | 0.560 | 0.080 | 0.171 | 0.088 |
| Corrigida, 13 est. | teste | 12 | 108 | 8 | 948 | 0.600 | 0.102 | 0.100 | 0.054 |
| Corrigida, 33 est. | calibracao | 116 | 795 | 85 | 6787 | 0.577 | 0.105 | 0.127 | 0.066 |
| Corrigida, 33 est. | teste | 35 | 332 | 22 | 2575 | 0.614 | 0.114 | 0.095 | 0.052 |

## Sub-bacias, EA ≥ 1 (anual)

| versão | score ajuste (1 h) | score teste (1 h) | só intensidade, teste (1 h) | score ajuste (média 10 durações) | score teste (média 10 durações) | só intensidade, teste (média 10 durações) | sub-bacias |
|---|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | 0.190 | 0.080 | 0.031 | 0.191 | 0.071 | 0.030 | 36 |
| Corrigida | 0.296 | 0.158 | 0.052 | 0.279 | 0.137 | 0.051 | 37 |

Detalhe em 1 h (curva API, K otimizado):

| versão | período | TP | FP | FN | TN | POD | FAR | PPV | score |
|---|---|---|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | calibracao | 580 | 892 | 476 | 6445 | 0.549 | 0.122 | 0.394 | 0.190 |
| Dissertação (ids antigos) | teste | 130 | 444 | 178 | 2348 | 0.422 | 0.159 | 0.226 | 0.080 |
| Corrigida | calibracao | 728 | 583 | 527 | 6740 | 0.580 | 0.080 | 0.555 | 0.296 |
| Corrigida | teste | 181 | 317 | 186 | 2391 | 0.493 | 0.117 | 0.363 | 0.158 |

Ganho de otimizar K (diferença de score):

| versão | K ótimo − K 0,85, ajuste (média) | K ótimo − K 0,85, teste (média) | durações em que K ótimo vence no teste |
|---|---|---|---|
| Dissertação (ids antigos) | 0.008 | 0.003 | 9/10 |
| Corrigida | 0.010 | 0.000 | 5/10 |

## Sub-bacias, EA ≥ 4 (anual)

| versão | score ajuste (1 h) | score teste (1 h) | só intensidade, teste (1 h) | score ajuste (média 10 durações) | score teste (média 10 durações) | só intensidade, teste (média 10 durações) | sub-bacias |
|---|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | 0.131 | 0.026 | 0.017 | 0.147 | 0.036 | 0.018 | 11 |
| Corrigida | 0.253 | 0.102 | 0.055 | 0.268 | 0.096 | 0.047 | 11 |

Detalhe em 1 h (curva API, K otimizado):

| versão | período | TP | FP | FN | TN | POD | FAR | PPV | score |
|---|---|---|---|---|---|---|---|---|---|
| Dissertação (ids antigos) | calibracao | 94 | 250 | 82 | 2162 | 0.534 | 0.104 | 0.273 | 0.131 |
| Dissertação (ids antigos) | teste | 13 | 123 | 29 | 788 | 0.310 | 0.135 | 0.096 | 0.026 |
| Corrigida | calibracao | 106 | 107 | 93 | 2253 | 0.533 | 0.045 | 0.498 | 0.253 |
| Corrigida | teste | 21 | 63 | 27 | 853 | 0.438 | 0.069 | 0.250 | 0.102 |

Ganho de otimizar K (diferença de score):

| versão | K ótimo − K 0,85, ajuste (média) | K ótimo − K 0,85, teste (média) | durações em que K ótimo vence no teste |
|---|---|---|---|
| Dissertação (ids antigos) | 0.010 | 0.002 | 6/10 |
| Corrigida | 0.009 | -0.000 | 4/10 |
