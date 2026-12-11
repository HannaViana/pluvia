"""Junta as validações temporais (versão da dissertação × corrigida) numa tabela.
Lê só as saídas de 30_validacao_temporal.py. Saída: results/correcao_thiessen/COMPARACAO_validacao_temporal.md"""
import pathlib
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / 'data/processed'
OUT = ROOT / 'results/correcao_thiessen/COMPARACAO_validacao_temporal.md'
if OUT.exists():
    raise SystemExit(f'{OUT} já existe: não sobrescrevo')

VERSOES = [('Dissertação (ids antigos)', D / 'validacao_temporal_versao_dissertacao', 'estacao13'),
           ('Corrigida, 13 est.', D / 'correcao_thiessen/validacao_temporal_13est', 'estacao13'),
           ('Corrigida, 33 est.', D / 'correcao_thiessen/validacao_temporal', 'estacao33')]
TS = ['I_15min', 'I_30min', 'I_1h', 'I_2h', 'I_3h', 'I_6h', 'I_8h', 'I_10h', 'I_12h', 'I_24h']


def md(df):
    cols = [str(c) for c in df.columns]
    rows = [' | '.join(str(v) for v in r) for r in df.astype(object).values]
    return chr(10).join(['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['| ' + r + ' |' for r in rows])


def f(v):
    return '—' if pd.isna(v) else f'{v:.3f}'


def linha(nome, m, extra=None):
    """m: métricas de uma análise (todas as durações). Retorna uma linha resumo para 1 h e a média das durações."""
    g = lambda mod, per, col, ts=None: (m[(m.modelo == mod) & (m.periodo == per) & (m.time_step_col == ts)][col].iloc[0]
                                        if ts else m[(m.modelo == mod) & (m.periodo == per)][col].mean())
    r = {'versão': nome}
    for rot, ts in [('1 h', 'I_1h'), ('média 10 durações', None)]:
        r[f'score ajuste ({rot})'] = f(g('api', 'calibracao', 'score', ts))
        r[f'score teste ({rot})'] = f(g('api', 'teste', 'score', ts))
        r[f'só intensidade, teste ({rot})'] = f(g('intensidade', 'teste', 'score', ts))
    if extra is not None:
        r.update(extra)
    return r


def det(nome, m):
    t = m[(m.time_step_col == 'I_1h') & (m.modelo == 'api')]
    return [{'versão': nome, 'período': p, 'TP': int(x.TP), 'FP': int(x.FP), 'FN': int(x.FN), 'TN': int(x.TN),
             'POD': f(x.POD), 'FAR': f(x.FAR), 'PPV': f(x.PPV), 'score': f(x.score)}
            for p in ('calibracao', 'teste') for _, x in t[t.periodo == p].iterrows()]


L = ['# Validação temporal — versão da dissertação × versão corrigida', '',
     'Calibração 16/04/2015–31/12/2021, teste 01/01/2022–27/03/2024. Mesmo script (`30_validacao_temporal.py`) e',
     'mesmas funções de ajuste; muda só o arquivo de entrada. Métricas somando TP/FP/FN/TN de todas as unidades.', '']

L += ['## Pluviômetros (agregado, EA ≥ 4, K = 0,85)', '']
rows, dets = [], []
for nome, pasta, pref in VERSOES:
    m = pd.read_csv(pasta / f'{pref}_agregado_metricas.csv')
    rows.append(linha(nome, m)); dets += det(nome, m)
L += [md(pd.DataFrame(rows)), '', 'Detalhe em 1 h (curva API):', '', md(pd.DataFrame(dets)), '']

for crit in (1, 4):
    L += [f'## Sub-bacias, EA ≥ {crit} (anual)', '']
    rows, dets, krows = [], [], []
    for nome, pasta, _ in VERSOES:
        if nome == 'Corrigida, 13 est.':
            continue   # sub-bacia não depende da seleção de estações; é igual à corrigida
        m = pd.read_csv(pasta / f'subbacia_ea{crit}_metricas.csv')
        conf = pd.read_csv(pasta / 'subbacia_confusao.csv')
        n_sb = conf[(conf.criterio == crit) & (conf.kset == 'otimo')].shi_cd.nunique()
        mo, mk = m[m.kset == 'otimo'], m[m.kset == 'k085']
        rows.append(linha(nome.replace(', 33 est.', ''), mo, {'sub-bacias': n_sb}))
        dets += det(nome.replace(', 33 est.', ''), mo)
        te = lambda x, ts=None: (x[(x.modelo == 'api') & (x.periodo == 'teste') & (x.time_step_col == ts)].score.iloc[0]
                                 if ts else x[(x.modelo == 'api') & (x.periodo == 'teste')].score.mean())
        ca = lambda x: x[(x.modelo == 'api') & (x.periodo == 'calibracao')].score.mean()
        ganho = [te(mo, ts) - te(mk, ts) for ts in TS]
        krows.append({'versão': nome.replace(', 33 est.', ''),
                      'K ótimo − K 0,85, ajuste (média)': f(ca(mo) - ca(mk)),
                      'K ótimo − K 0,85, teste (média)': f(te(mo) - te(mk)),
                      'durações em que K ótimo vence no teste': f'{sum(g > 1e-9 for g in ganho)}/10'})
    L += [md(pd.DataFrame(rows)), '', 'Detalhe em 1 h (curva API, K otimizado):', '', md(pd.DataFrame(dets)), '',
          'Ganho de otimizar K (diferença de score):', '', md(pd.DataFrame(krows)), '']

OUT.write_text(chr(10).join(L), encoding='utf-8')
print('ok ->', OUT)
