"""
Versões em português dos mapas e das figuras sem script (só troca de textos).

Não há projeto de SIG nem script para estas figuras no repositório, então elas não
podem ser regeradas. As versões em PT são feitas sobre as imagens publicadas
(artigo/figuras_publicadas/, extraídas do PDF do artigo na Urban Climate) e sobre
os PNGs que a dissertação usa, trocando apenas os textos (editor_texto_imagem.py).
Coordenadas dos eixos dos mapas ficam como no original.

Uso (a partir da raiz do repositório):
    python scripts/charts/v1_pt/gerar_mapas_pt.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import editor_texto_imagem as E

ORIGEM = 'artigo/figuras_publicadas'
SAIDA_ARTIGO = 'artigo/figuras_pt'
SAIDA_DISSERTACAO = 'results/charts/v1_pt/mapas_dissertacao'

CLASSES = [('Very Low', 'Muito Baixa'), ('Low', 'Baixa'), ('Medium', 'Média'),
           ('High', 'Alta'), ('Very High', 'Muito Alta')]


def titulo_legenda(img, caixa_texto, original, novo, caixa_legenda, log, limite=None):
    """Troca o título da legenda, alargando a caixa se o texto novo não couber.
    `limite`: x máximo da caixa (para não cobrir dados do mapa); acima disso o título
    é reduzido só o necessário para caber."""
    tam, esq, dir_ = E.medir(img, caixa_texto, original, 'arial-b')
    margem = caixa_legenda[2] - dir_
    largura_nova = E.largura(novo, 'arial-b', tam)
    necessario = esq + largura_nova + margem
    escala = 1.0
    if limite and necessario > limite:
        escala = (limite - margem - esq) / largura_nova
        necessario = limite
    if necessario > caixa_legenda[2]:
        img = E.estender_caixa(img, caixa_legenda, int(round(necessario)))
    return E.trocar(img, caixa_texto, original, novo, 'arial-b', escala=escala, log=log)


def classes(img, x0, x1, linhas, log):
    for (y0, y1), (original, novo) in zip(linhas, CLASSES):
        img = E.trocar(img, (x0, y0, x1, y1), original, novo, 'arial', log=log)
    return img


def figura_08(log):
    img = E.carregar(f'{ORIGEM}/Figure_08_density_by_type.jpg')
    sup = [(132, 160), (163, 192), (195, 224), (226, 256), (258, 288)]
    inf_c = [(y0 + 868, y1 + 868) for y0, y1 in sup]
    inf_d = [(y0 + 870, y1 + 870) for y0, y1 in sup]
    paineis = [
        ((58, 90, 305, 125), 'All Types (density)', 'Todos os Tipos (densidade)',
         (50, 80, 313, 296), (112, 240), sup),
        ((1030, 90, 1318, 125), 'Flood Type I (density)', 'Tipo I (densidade)',
         (1024, 80, 1323, 296), (1086, 1214), sup),
        ((54, 958, 350, 993), 'Flood Type II (density)', 'Tipo II (densidade)',
         (48, 948, 356, 1164), (110, 240), inf_c),
        ((1030, 960, 1355, 995), 'Flood Type III (density)', 'Tipo III (densidade)',
         (1024, 950, 1361, 1166), (1086, 1214), inf_d),
    ]
    for caixa, original, novo, legenda, (x0, x1), linhas in paineis:
        img = titulo_legenda(img, caixa, original, novo, legenda, log)
        img = classes(img, x0, x1, linhas, log)
    return img


def figura_09(log):
    img = E.carregar(f'{ORIGEM}/Figure_09_density_by_season.jpg')
    sup = [(132, 160), (164, 192), (196, 224), (227, 256), (258, 288)]
    inf = [(998, 1026), (1030, 1058), (1062, 1090), (1093, 1122), (1125, 1154)]
    paineis = [
        ((60, 92, 435, 126), 'All Types - Summer (density)', 'Todos os Tipos - Verão (densidade)',
         (52, 82, 444, 296), (114, 245), sup),
        ((1032, 92, 1400, 126), 'All Types - Autumn (density)', 'Todos os Tipos - Outono (densidade)',
         (1024, 82, 1409, 296), (1086, 1215), sup),
        ((60, 958, 412, 992), 'All Types - Winter (density)', 'Todos os Tipos - Inverno (densidade)',
         (52, 948, 421, 1162), (114, 245), inf),
        ((1032, 958, 1385, 992), 'All Types - Spring (density)', 'Todos os Tipos - Primavera (densidade)',
         (1024, 948, 1395, 1162), (1086, 1215), inf),
    ]
    # painel (d): a mancha de densidade começa em x ≈ 1520 na altura da legenda
    limites = [None, None, None, 1512]
    for (caixa, original, novo, legenda, (x0, x1), linhas), limite in zip(paineis, limites):
        img = titulo_legenda(img, caixa, original, novo, legenda, log, limite)
        img = classes(img, x0, x1, linhas, log)
    return img


def figura_10(log):
    img = E.carregar(f'{ORIGEM}/Figure_10_thiessen_counts.jpg')
    img = E.trocar(img, (86, 80, 252, 126), 'Legend', 'Legenda', 'arial-b', log=log)
    img = E.trocar(img, (164, 141, 392, 186), 'Rain gauges', 'Pluviômetros', 'arial', log=log)
    img = E.trocar(img, (84, 194, 328, 240), 'Flood events', 'Ocorrências', 'arial-b', log=log)
    return img


def figura_01(log):
    img = E.carregar(f'{ORIGEM}/Figure_01_study_area.jpg')
    d, db = 'dejavu', 'dejavu-b'
    edicoes = [
        ((108, 0, 545, 48), '(a) South America', '(a) América do Sul', db, 'esquerda', 0),
        ((1118, 0, 1480, 32), '(b) Rio de Janeiro State', '(b) Estado do Rio de Janeiro', db, 'esquerda', 0),
        ((1063, 664, 1460, 692), '(c) Topography and Alerta Rio stations',
         '(c) Topografia e estações do Alerta Rio', db, 'esquerda', 0),
    ]
    for caixa, original, novo, fonte, alinhar, contorno in edicoes:
        img = E.trocar(img, caixa, original, novo, fonte, alinhar, contorno, log=log)
    # rótulos de duas linhas com contorno branco, sobre o mapa
    rotulos = [
        [((1418, 365, 1554, 391), 'Rio de Janeiro', 'Município do', 'esquerda'),
         ((1418, 387, 1542, 413), 'municipality', 'Rio de Janeiro', 'esquerda')],
        [((1280, 777, 1354, 798), 'Gericinó-', 'Maciço Gericinó-', 'centro'),
         ((1258, 792, 1378, 813), 'Mendanha Massif', 'Mendanha', 'centro')],
        [((1276, 959, 1370, 981), 'Pedra Branca', 'Maciço da', 'centro'),
         ((1294, 973, 1350, 994), 'Massif', 'Pedra Branca', 'centro')],
        [((1566, 920, 1620, 941), 'Tijuca', 'Maciço da', 'centro'),
         ((1566, 934, 1622, 955), 'Massif', 'Tijuca', 'centro')],
    ]
    # o rótulo do município não tem números de estação por perto: apaga tinta num raio maior;
    # Pedra Branca e Tijuca encostam nas estações 42/43 e 54: só o formato das letras, e o
    # rótulo novo sobe alguns px para não cobrir esses números (o "j" de Tijuca desce mais)
    for linhas, alcance, subir in zip(rotulos, [3, 1, 0, 0], [0, 0, 3, 4]):
        img = E.trocar_rotulo(img, linhas, d, contorno=2, alcance_escuro=alcance, subir=subir,
                              log=log)
    img = E.trocar(img, (1870, 818, 1895, 926), 'Elevation (m)', 'Altitude (m)', d, 'centro',
                   rot=90, log=log)
    return img


def figura_13(log):
    img = E.carregar(f'{ORIGEM}/Figure_13_topography_boxplots.jpg')
    d = 'dejavu'
    edicoes = [
        ((88, 0, 262, 28), '(a) Elevation', '(a) Elevação', 'esquerda'),
        ((732, 0, 858, 28), '(b) Slope', '(b) Declividade', 'esquerda'),
        ((1375, 0, 1696, 28), '(c) Distance to drainage', '(c) Distância à drenagem', 'esquerda'),
        ((482, 55, 593, 78), 'p = 0.621', 'p = 0,621', 'direita'),
        ((474, 78, 593, 101), 'δ = -0.015', 'δ = -0,015', 'direita'),
        ((1124, 55, 1235, 78), 'p < 0.001', 'p < 0,001', 'direita'),
        ((1117, 78, 1235, 101), 'δ = -0.167', 'δ = -0,167', 'direita'),
        ((1767, 55, 1877, 78), 'p = 0.341', 'p = 0,341', 'direita'),
        ((1760, 78, 1878, 101), 'δ = -0.028', 'δ = -0,028', 'direita'),
        ((852, 628, 930, 657), 'Type II', 'Tipo II', 'esquerda'),
        ((1016, 628, 1101, 657), 'Type III', 'Tipo III', 'esquerda'),
    ]
    for x_ii, x_iii in [(182, 433), (826, 1077), (1468, 1720)]:
        edicoes.append(((x_ii, 564, x_ii + 78, 594), 'Type II', 'Tipo II', 'centro'))
        edicoes.append(((x_iii, 564, x_iii + 84, 594), 'Type III', 'Tipo III', 'centro'))
    for caixa, original, novo, alinhar in edicoes:
        img = E.trocar(img, caixa, original, novo, d, alinhar, log=log)
    for caixa, original, novo in [((0, 212, 31, 378), 'Elevation (m)', 'Elevação (m)'),
                                  ((652, 236, 688, 352), 'Slope (°)', 'Declividade (°)'),
                                  ((1271, 144, 1305, 444), 'Distance to drainage (m)',
                                   'Distância à drenagem (m)')]:
        img = E.trocar(img, caixa, original, novo, d, 'centro', rot=90, log=log)
    return img


def figura_14(log):
    img = E.carregar(f'{ORIGEM}/Figure_14_slope_vs_typeIII.jpg')
    d = 'dejavu'
    img = E.trocar(img, (0, 70, 42, 900), 'Fraction of Type III among Type II–III occurrences',
                   'Fração de Tipo III entre ocorrências Tipo II–III', d, 'centro', rot=90, log=log)
    img = E.trocar(img, (448, 1026, 1096, 1070), 'Median slope by Thiessen polygon (°)',
                   'Declividade mediana por polígono de Thiessen (°)', d, 'centro', log=log)
    img = E.trocar(img, (1028, 30, 1382, 70), 'Spearman ρ = -0.711', 'Spearman ρ = -0,711', d,
                   'direita', log=log)
    img = E.trocar(img, (1200, 68, 1382, 106), 'p < 0.001', 'p < 0,001', d, 'direita', log=log)
    for y, valor in [(143, '0.4'), (328, '0.3'), (511, '0.2'), (696, '0.1'), (880, '0.0')]:
        img = E.trocar(img, (46, y, 106, y + 31), valor, valor.replace('.', ','), d, 'direita', log=log)
    return img


def mapa_bolhas(log):
    img = E.carregar('nbs/exploration/ocorrencias/maps/bubble_map_by_type.png')
    img = E.trocar(img, (2450, 30, 5050, 210), 'Bubble Map: Event Duration by Type',
                   'Mapa de bolhas: duração dos eventos por tipo', 'dejavu', 'centro', log=log)
    img = E.trocar(img, (940, 420, 1500, 570), 'Event Type', 'Tipo de ocorrência', 'dejavu',
                   'centro', log=log)
    return img


def mapa_bairros(log):
    img = E.carregar('nbs/exploration/ocorrencias/maps/choropleth_event_frequency.png')
    img = E.trocar(img, (2200, 310, 4680, 510), 'Event Frequency by Neighborhood',
                   'Frequência de ocorrências por bairro', 'dejavu', 'centro', log=log)
    img = E.trocar(img, (6950, 1440, 7131, 3090), 'Event Count per Neighborhood',
                   'Número de ocorrências por bairro', 'dejavu', 'centro', rot=90, log=log)
    return img


FIGURAS = [
    (figura_01, SAIDA_ARTIGO, 'Figura_01_area_de_estudo.png'),
    (figura_08, SAIDA_ARTIGO, 'Figura_08_densidade_por_tipo.png'),
    (figura_09, SAIDA_ARTIGO, 'Figura_09_densidade_sazonal.png'),
    (figura_10, SAIDA_ARTIGO, 'Figura_10_poligonos_thiessen.png'),
    (figura_13, SAIDA_ARTIGO, 'Figura_13_topografia_drenagem.png'),
    (figura_14, SAIDA_ARTIGO, 'Figura_14_declividade_tipo_III.png'),
    (mapa_bolhas, SAIDA_DISSERTACAO, 'Figura_09_mapa_bolhas_por_tipo.png'),
    (mapa_bairros, SAIDA_DISSERTACAO, 'Figura_10_ocorrencias_por_bairro.png'),
]


if __name__ == '__main__':
    so = sys.argv[1:]
    for construir, pasta, nome in FIGURAS:
        if so and not any(s in nome for s in so):
            continue
        log = []
        img = construir(log)
        os.makedirs(pasta, exist_ok=True)
        E.salvar(img, os.path.join(pasta, nome))
        print(nome)
        print('  ' + '\n  '.join(log))
