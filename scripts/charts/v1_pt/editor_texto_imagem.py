"""
Troca de textos em figuras raster (mapas exportados de SIG, figuras sem script).

Para cada texto:
  1. localiza o texto original renderizando-o com a fonte indicada em vários
     tamanhos e procurando o melhor encaixe na imagem (template matching), o que
     ignora linhas, marcadores e outros elementos vizinhos;
  2. apaga só os pixels das letras (e do contorno branco, se houver) com
     inpainting, preservando o mapa em volta;
  3. escreve o texto novo com a mesma fonte, tamanho, cor e linha de base.

Nada além dos textos indicados é alterado.
"""

import os

import cv2
import matplotlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

_WIN = 'C:/Windows/Fonts'
_MPL = os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf')
FONTES = {
    'arial': f'{_WIN}/arial.ttf', 'arial-b': f'{_WIN}/arialbd.ttf',
    'dejavu': f'{_MPL}/DejaVuSans.ttf', 'dejavu-b': f'{_MPL}/DejaVuSans-Bold.ttf',
}


def _fonte(nome, tamanho):
    return ImageFont.truetype(FONTES[nome], tamanho)


def _render(texto, nome, tamanho, contorno=0):
    """Cobertura (0-1) das letras e do contorno, e posição da origem (linha de base)."""
    fonte = _fonte(nome, tamanho)
    l, t, r, b = fonte.getbbox(texto, anchor='ls', stroke_width=contorno)
    pad = 2
    w, h = int(np.ceil(r - l)) + 2 * pad, int(np.ceil(b - t)) + 2 * pad
    origem = (-l + pad, -t + pad)
    letras = Image.new('L', (w, h), 0)
    ImageDraw.Draw(letras).text(origem, texto, font=fonte, fill=255, anchor='ls')
    total = Image.new('L', (w, h), 0)
    ImageDraw.Draw(total).text(origem, texto, font=fonte, fill=255, anchor='ls',
                               stroke_width=contorno, stroke_fill=255)
    return np.asarray(letras) / 255.0, np.asarray(total) / 255.0, origem


def _localizar(escuro, texto, nome, tamanho_aprox, faixa=0.45):
    """Melhor (score, tamanho, x, y) do texto renderizado sobre o mapa de 'escuridão'."""
    melhor = None
    alvo = escuro.astype(np.float32)
    for tam in np.arange(tamanho_aprox * (1 - faixa), tamanho_aprox * (1 + faixa), 0.25):
        letras, _, _ = _render(texto, nome, float(tam))
        if letras.shape[0] > alvo.shape[0] or letras.shape[1] > alvo.shape[1]:
            continue
        res = cv2.matchTemplate(alvo, letras.astype(np.float32), cv2.TM_CCOEFF_NORMED)
        _, valor, _, (x, y) = cv2.minMaxLoc(res)
        if melhor is None or valor > melhor[0]:
            melhor = (valor, float(tam), x, y)
    return melhor


def _girar(img, k):
    return np.ascontiguousarray(np.rot90(img, k))


def trocar(img, caixa, original, novo, fonte='arial', alinhar='esquerda', contorno=0,
           rot=0, tamanho=None, apagar='retangulo', escala=1.0, log=None):
    """Troca `original` por `novo` dentro de `caixa` (x0, y0, x1, y1).

    alinhar: 'esquerda', 'centro' ou 'direita' (em relação ao texto original).
    contorno: largura (px) do contorno branco do texto, se houver.
    rot=90: texto vertical lido de baixo para cima.
    tamanho: tamanho aproximado em px (padrão: altura da caixa).
    apagar: 'retangulo' apaga todo pixel contrastante no retângulo do texto (fundo liso);
            'letras' apaga só o formato das letras (texto sobre o mapa, perto de linhas).
    escala: fator aplicado ao tamanho do texto novo (1.0 = mesmo tamanho do original)."""
    if rot == 90:
        h = img.shape[0]
        x0, y0, x1, y1 = caixa
        res = trocar(_girar(img, -1), (h - y1, x0, h - y0, x1), original, novo, fonte,
                     alinhar, contorno, 0, tamanho, apagar, escala, log)
        return _girar(res, 1)

    img = img.copy()
    x0, y0, x1, y1 = caixa
    reg = img[y0:y1, x0:x1].astype(float)
    lum = reg.mean(axis=2)
    borda = np.concatenate([lum[0], lum[-1], lum[:, 0], lum[:, -1]])
    escuro = np.clip(np.median(borda) - lum, 0, 255) / 255.0

    score, tam, mx, my = _localizar(escuro, original, fonte, tamanho or (y1 - y0) * 0.8)
    letras, total, origem = _render(original, fonte, tam, contorno)
    letras_sem, _, origem_sem = _render(original, fonte, tam)
    # alinha a versão com contorno à posição encontrada (sem contorno)
    base_x = x0 + mx + origem_sem[0]
    base_y = y0 + my + origem_sem[1]
    ox, oy = int(round(base_x - origem[0])), int(round(base_y - origem[1]))

    # cor: pixels mais escuros dentro das letras (as bordas vêm clareadas pelo JPEG)
    miolo = np.zeros(img.shape[:2], bool)
    hh, ww = letras_sem.shape
    sub = miolo[y0 + my:y0 + my + hh, x0 + mx:x0 + mx + ww]
    sub[:] = letras_sem[:sub.shape[0], :sub.shape[1]] > 0.5
    pix = img[miolo].astype(float)
    if len(pix):
        lum_pix = pix.mean(axis=1)
        escuros = pix[lum_pix <= np.percentile(lum_pix, 15)]
        cor = tuple(int(c) for c in np.median(escuros, axis=0))
    else:
        cor = (0, 0, 0)

    # apaga letras (+ contorno) do texto original
    m = np.zeros(img.shape[:2], np.uint8)
    hh, ww = total.shape
    ya, xa = max(oy, 0), max(ox, 0)
    m[ya:oy + hh, xa:ox + ww] = (total[ya - oy:, xa - ox:][:m.shape[0] - ya, :m.shape[1] - xa]
                                 > 0.05).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2)
    if apagar == 'retangulo':
        # todo pixel contrastante nas linhas do texto, na largura toda da caixa
        ys, _ = np.nonzero(m)
        ra, rb = max(ys.min() - 3, y0), min(ys.max() + 4, y1)
        fundo = np.median(borda)
        contraste = np.abs(img[ra:rb, x0:x1].astype(float).mean(axis=2) - fundo) > 20
        bloco = cv2.dilate(contraste.astype(np.uint8) * 255, np.ones((3, 3), np.uint8))
        m[ra:rb, x0:x1] = np.maximum(m[ra:rb, x0:x1], bloco)
    else:
        # perto das letras: pixels do contorno branco (claros e sem cor). A tinta escura
        # vem só do molde, para não apagar contornos de marcadores e linhas vizinhas.
        perto = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=4) > 0
        f = img.astype(float)
        lum_t, sat = f.mean(axis=2), f.max(axis=2) - f.min(axis=2)
        alvo = perto & (lum_t > 232) & (sat < 22)
        m = np.maximum(m, cv2.dilate(alvo.astype(np.uint8) * 255, np.ones((3, 3), np.uint8)))
    img = cv2.inpaint(img, m, 3, cv2.INPAINT_TELEA)

    # escreve o texto novo
    lo, _, ro, _ = _fonte(fonte, tam).getbbox(original, anchor='ls')
    f = _fonte(fonte, tam * escala)
    l, t, r, b = f.getbbox(novo, anchor='ls')
    if alinhar == 'centro':
        px = base_x + (lo + ro) / 2 - (l + r) / 2
    elif alinhar == 'direita':
        px = base_x + ro - r
    else:
        px = base_x
    pil = Image.fromarray(img)
    ImageDraw.Draw(pil).text((px, base_y), novo, font=f, fill=cor, anchor='ls',
                             stroke_width=contorno, stroke_fill=(255, 255, 255))
    if log is not None:
        log.append(f'{original!r} -> {novo!r}: {fonte} {tam:.2f}px encaixe={score:.2f} cor={cor}')
    return np.asarray(pil)


def trocar_rotulo(img, linhas, fonte='dejavu', contorno=2, alcance_escuro=1, subir=0, log=None):
    """Troca um rótulo de várias linhas com contorno branco, desenhado sobre o mapa.

    linhas: lista de (caixa, original, novo, alinhar). Todas as linhas são localizadas
    no original e apagadas juntas antes de escrever as novas, para que uma linha nova
    não seja apagada ao tratar a seguinte.
    alcance_escuro: px além do formato das letras em que tinta escura também é apagada
    (aumentar só onde não há números de estação ou linhas a preservar por perto).
    subir: px para deslocar o rótulo novo para cima (ex.: descendentes que cobririam
    um número de estação logo abaixo)."""
    img = img.copy()
    f = img.astype(float)
    lum, sat = f.mean(axis=2), f.max(axis=2) - f.min(axis=2)
    molde = np.zeros(img.shape[:2], np.uint8)
    novas = []
    for (x0, y0, x1, y1), original, novo, alinhar in linhas:
        reg = lum[y0:y1, x0:x1]
        borda = np.concatenate([reg[0], reg[-1], reg[:, 0], reg[:, -1]])
        escuro = np.clip(np.median(borda) - reg, 0, 255) / 255.0
        score, tam, mx, my = _localizar(escuro, original, fonte, (y1 - y0) * 0.8)
        _, total, origem = _render(original, fonte, tam, contorno)
        _, _, origem_sem = _render(original, fonte, tam)
        base_x, base_y = x0 + mx + origem_sem[0], y0 + my + origem_sem[1]
        ox, oy = int(round(base_x - origem[0])), int(round(base_y - origem[1]))
        hh, ww = total.shape
        molde[oy:oy + hh, ox:ox + ww] |= (total > 0.05).astype(np.uint8) * 255
        novas.append((novo, alinhar, tam, base_x, base_y, original, score))

    perto = cv2.dilate(molde, np.ones((3, 3), np.uint8), iterations=3) > 0
    colado = cv2.dilate(molde, np.ones((3, 3), np.uint8), iterations=alcance_escuro) > 0
    laranja = cv2.dilate((sat > 80).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2) > 0
    alvo = ((perto & (lum > 232) & (sat < 22))
            | (colado & (lum < 120) & (sat < 40) & ~laranja))
    # o alvo não é dilatado: números de estação vizinhos têm traços de 1-2 px
    m = (cv2.dilate(molde, np.ones((3, 3), np.uint8)) > 0) | alvo
    # preenche com o fundo estimado só a partir de pixels não apagados e não escuros,
    # para não arrastar linhas pretas para dentro da área apagada
    fundo_ok = (~m & (lum >= 120)).astype(np.float32)
    estimado = np.zeros_like(f, dtype=np.float32)
    pendente = np.ones(m.shape, bool)
    for sigma in (4, 8, 16, 32):  # vizinhança cresce só onde a menor não tem fundo válido
        soma = cv2.GaussianBlur(f.astype(np.float32) * fundo_ok[..., None], (0, 0), sigma)
        peso = cv2.GaussianBlur(fundo_ok, (0, 0), sigma)
        ok = pendente & (peso > 0.15)
        estimado[ok] = soma[ok] / peso[ok][..., None]
        pendente &= ~ok
    img = img.copy()
    img[m] = np.clip(estimado[m], 0, 255).astype(np.uint8)

    pil = Image.fromarray(img)
    desenho = ImageDraw.Draw(pil)
    for novo, alinhar, tam, base_x, base_y, original, score in novas:
        fo = _fonte(fonte, tam)
        l, _, r, _ = fo.getbbox(novo, anchor='ls')
        lo, _, ro, _ = fo.getbbox(original, anchor='ls')
        px = base_x + (lo + ro) / 2 - (l + r) / 2 if alinhar == 'centro' else base_x
        desenho.text((px, base_y - subir), novo, font=fo, fill=(0, 0, 0), anchor='ls',
                     stroke_width=contorno, stroke_fill=(255, 255, 255))
        if log is not None:
            log.append(f'{original!r} -> {novo!r}: {fonte} {tam:.2f}px encaixe={score:.2f}')
    return np.asarray(pil)


def largura(texto, fonte, tamanho):
    l, _, r, _ = _fonte(fonte, tamanho).getbbox(texto, anchor='ls')
    return r - l


def medir(img, caixa, texto, fonte='arial', tamanho=None):
    """(tamanho, x_esquerda, x_direita) do texto original dentro da caixa."""
    x0, y0, x1, y1 = caixa
    lum = img[y0:y1, x0:x1].astype(float).mean(axis=2)
    borda = np.concatenate([lum[0], lum[-1], lum[:, 0], lum[:, -1]])
    escuro = np.clip(np.median(borda) - lum, 0, 255) / 255.0
    _, tam, mx, _ = _localizar(escuro, texto, fonte, tamanho or (y1 - y0) * 0.8)
    _, _, origem = _render(texto, fonte, tam)
    l, _, r, _ = _fonte(fonte, tam).getbbox(texto, anchor='ls')
    esq = x0 + mx + origem[0] + l
    return tam, esq, esq + (r - l)


def _mais_escura(perfil, inicio):
    return inicio + int(np.argmin(perfil))


def estender_caixa(img, caixa, nova_direita):
    """Alarga para a direita uma caixa de legenda semitransparente branca.

    caixa: (x0, y0, x1, y1) aproximados, com x1/y0/y1 a até 4 px das bordas reais.
    A opacidade é estimada comparando o interior da caixa com o mapa logo à direita
    dela; a faixa nova recebe a mesma mistura sobre o mapa, e as bordas são refeitas."""
    lum = img.astype(float).mean(axis=2)
    x0, y0, x1, y1 = caixa
    meio_x = slice(x0 + 10, x1 - 10)
    meio_y = slice(y0 + 10, y1 - 10)
    xb = _mais_escura(lum[meio_y, x1 - 4:x1 + 5].mean(axis=0), x1 - 4)
    yt = _mais_escura(lum[y0 - 4:y0 + 5, meio_x].mean(axis=1), y0 - 4)
    yb = _mais_escura(lum[y1 - 4:y1 + 5, meio_x].mean(axis=1), y1 - 4)

    dentro = lum[yt + 3:yb - 2, xb - 4]
    fora = lum[yt + 3:yb - 2, xb + 4]
    ok = (fora < 235) & (dentro > fora + 5)
    alfa = float(np.median((dentro[ok] - fora[ok]) / (255 - fora[ok]))) if ok.sum() > 5 else 0.8

    res = img.astype(float).copy()
    orig = img.astype(float)
    for x in range(xb - 3, nova_direita - 1):
        base = orig[yt + 2:yb - 1, max(x, xb + 3)]
        res[yt + 2:yb - 1, x] = alfa * 255 + (1 - alfa) * base
    for yy in range(yt - 1, yt + 2):
        res[yy, xb - 2:nova_direita] = orig[yy, xb - 12]
    for yy in range(yb - 1, yb + 2):
        res[yy, xb - 2:nova_direita] = orig[yy, xb - 12]
    for dx in (-1, 0, 1):
        res[yt - 1:yb + 2, nova_direita + dx] = orig[yt - 1:yb + 2, xb + dx]
    return np.clip(res, 0, 255).astype(np.uint8)


def carregar(caminho):
    return np.asarray(Image.open(caminho).convert('RGB')).copy()


def salvar(img, caminho):
    Image.fromarray(img).save(caminho)
