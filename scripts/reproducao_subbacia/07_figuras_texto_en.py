"""
English versions of dissertation Figures 19-23 (files Figura_18 ... Figura_22 of
06_figuras_texto.py), Micro Bacia do Centro, criterion EA >= 1.

Reuses the drawing functions of 05_apendice.py and 06_figuras_texto.py unchanged:
only labels are translated and the decimal comma becomes a decimal point, so data,
layout and style are identical to the Portuguese figures.

Output: results/figuras_dissertacao/ea{criterio}/en/Figure_19 ... Figure_23 (.png)

Usage: python scripts/reproducao_subbacia/07_figuras_texto_en.py [--criterio 1] [--subbacia 50]
"""

import argparse
import importlib.util
import pathlib

import matplotlib
matplotlib.use('Agg')
import matplotlib.figure
import matplotlib.text
from matplotlib.ticker import FuncFormatter

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts/reproducao_subbacia' / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ft = _load('ft', '06_figuras_texto.py')
ap = ft.ap

# Decimal point instead of comma
ap.num = lambda x, d=2: f'{x:.{d}f}'
ap.VIRGULA = FuncFormatter(lambda v, _: f'{v:g}')

# Season names (used as data, also in tick labels that matplotlib regenerates at draw time)
ap.SEASON_PT = {'Verao': 'Summer (DJF)', 'Outono': 'Autumn (MAM)', 'Inverno': 'Winter (JJA)',
                'Primavera': 'Spring (SON)'}
ft.EST_CURTO = {'Verao': 'Summer\n(DJF)', 'Outono': 'Autumn\n(MAM)', 'Inverno': 'Winter\n(JJA)',
                'Primavera': 'Spring\n(SON)', 'Anual': 'Annual'}

# Remaining labels: translated on every Text artist right before saving
EXACT = {'Valor': 'Value'}
SUBST = [
    ('(b) Limiar inferior por estação e duração', '(b) Lower threshold by season and duration'),
    ('(a) Desempenho do limiar inferior', '(a) Lower-threshold performance'),
    ('(c) Identificação de K', '(c) K identification'),
    ('(tracejado = média anual)', '(dashed = annual mean)'),
    ('% dos casos com curva API', '% of cases with API curve'),
    ('sem limiar sazonal (mín. 3 EA e 3 ESA)', 'no seasonal threshold (min. 3 EA and 3 ESA)'),
    ('amostra insuficiente para ajuste', 'insufficient sample for fitting'),
    ('Amostra\ninsuficiente', 'Insufficient\nsample'),
    ('Limiar superior sazonal', 'Seasonal upper threshold'),
    ('Limiar inferior sazonal', 'Seasonal lower threshold'),
    ('Limiar inferior anual', 'Annual lower threshold'),
    ('Limiar superior', 'Upper threshold'),
    ('Limiar inferior', 'Lower threshold'),
    ('Intensidade máxima', 'Maximum intensity'),
    ('Intensidade', 'Intensity'),
    ('(a) Sem tolerância', '(a) Without tolerance'),
    ('(b) Com tolerância', '(b) With tolerance'),
    ('K indiferente', 'K indifferent'),
    ('Empate parcial', 'Partial tie'),
    ('K único', 'Unique K'),
    ('K indif.', 'K indiff.'),
    ('Média anual', 'Annual mean'),
    ('sem curva API', 'no API curve'),
    ('Curva API', 'API curve'),
    (' · janela ', ' · window '),
    ('Duração', 'Duration'),
    ('Vermelho', 'Red'),
    ('Laranja', 'Orange'),
    ('Amarelo', 'Yellow'),
    ('Azul', 'Blue'),
]

LEFTOVER = set()


def traduz(s):
    if s in EXACT:
        return EXACT[s]
    for pt, en in SUBST:
        s = s.replace(pt, en)
    return s


_savefig = matplotlib.figure.Figure.savefig


def savefig_en(self, *args, **kwargs):
    for t in self.findobj(matplotlib.text.Text):
        s = t.get_text()
        if s:
            novo = traduz(s)
            if novo != s:
                t.set_text(novo)
            if any(c in novo for c in 'ãáàâçéêíóôõúÃÁÉÍÓÚÇ'):
                LEFTOVER.add(novo)
    return _savefig(self, *args, **kwargs)


matplotlib.figure.Figure.savefig = savefig_en


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--criterio', type=int, default=1, choices=[1, 4])
    a.add_argument('--subbacia', type=int, default=50)
    args = a.parse_args()

    ev, comp, an, sz = ap.carregar(args.criterio)
    serie = comp.set_index(['shi_cd', 'date'])['daily_total_mm']
    sb = args.subbacia
    ev_sb = ev[ev.shi_cd == sb].reset_index(drop=True)
    p_an, p_sz = an[an.shi_cd == sb], sz[sz.shi_cd == sb]

    out = ROOT / f'results/figuras_dissertacao/ea{args.criterio}/en'
    out.mkdir(parents=True, exist_ok=True)
    f = {19: out / 'Figure_19_API_alert_zones_annual.png',
         20: out / 'Figure_20_ID_thresholds_annual.png',
         21: out / 'Figure_21_seasonal_summary.png',
         22: out / 'Figure_22_ID_thresholds_seasonal.png',
         23: out / 'Figure_23_API_alert_zones_seasonal.png'}

    ap.figura_zonas(ev_sb, p_an, serie, f[19])
    ft.figura_19(ev_sb, p_an, f[20])
    ft.figura_20(an, sz, f[21])
    ap.figura_sazonal(ev_sb, p_an, p_sz, f[22])
    ft.figura_22(ev_sb, p_sz, serie, f[23])

    for p in f.values():
        print(p.relative_to(ROOT))
    if LEFTOVER:
        print('UNTRANSLATED:', *sorted(LEFTOVER), sep='\n  ')


if __name__ == '__main__':
    main()
