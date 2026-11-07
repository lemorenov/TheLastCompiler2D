"""Armas de Alan v2 al estilo de los run and gun clasicos (0.75).

El usuario pidio que Alan empune y use las armas como en los Metal Slug clasicos. Aqui se imita esa
FORMA de sostenerlas (los dibujos son propios, no se copia ningun sprite):
  - El cuerpo (piernas, torso y cabeza) sigue caminando y la parte de arriba sostiene el arma con una
    pose fija por direccion, dibujada en pixel art (nada de rotar el arma pixel a pixel en el juego).
  - Pistola: un brazo extendido hacia delante a la altura del pecho; el otro cuelga atras.
  - Magnum: a dos manos, los brazos estirados (revolver pesado).
  - Escopeta, MP5 y AK: a la cadera, con las dos manos (la de atras en la empunadura y la de delante bajo
    el canon), como la ametralladora pesada.
  - Cuchillo: en la mano, hoja hacia delante; el tajo levanta el brazo y lo baja con una estela.
  - Disparo: retroceso de 2 fotogramas (el arma salta hacia atras y arriba y vuelve); fogonazo grande y
    casquillos los pone el juego.
  - 8 direcciones de apuntado: derecha, diagonal arriba, arriba, abajo y diagonal abajo se dibujan; las
    tres de la izquierda son el espejo (como en los clasicos). Las balas siguen yendo hacia el raton.

Sprites (no tocan los 36 provisionales ni los spr_alan2_* de cuerpo):
  spr_alan2_<traje>_<arma>  56 x 56, origen (28, 48) = los pies, como el cuerpo (24 x 32, origen 12, 31).
      30 fotogramas: capa * 15 + base * 3 + anim.
      capa 0 = delante del cuerpo, capa 1 = detras; base 0 der, 1 diag. arriba, 2 arriba, 3 abajo, 4 diag. abajo;
      anim 0 reposo, 1 disparo / preparar tajo, 2 retroceso / tajo.
  spr_tlc_fogonazo           14 x 10, origen (0, 5), 3 fotogramas, apunta a la derecha.
Script generado scr_tlc_armas_datos: boca del canon y salida de casquillos por arma y base.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/generar_armas.py           genera sprites, script y docs/ARMAS_V2.png
    python tools/generar_armas.py --check   solo dibuja y comprueba
"""
import json, math, sys
from pathlib import Path
from PIL import Image
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402

RAIZ = HERE.parent
CW, CH, OX, OY = 56, 56, 28, 48
CUERPO = (OX - 12, OY - 31)          # desplazamiento del sprite de cuerpo (24 x 32, origen 12, 31) en el lienzo
OUT = GA.OUT
BASES = ['der', 'diag_arriba', 'arriba', 'abajo', 'diag_abajo']
ANGULO = {'der': 0, 'diag_arriba': 45, 'arriba': 90, 'abajo': 270, 'diag_abajo': 315}
ARMAS_ORDEN = ['cuchillo', 'pistola', 'magnum', 'escopeta', 'mp5', 'ak']

# Colores de las armas
COL = {
    'K': (34, 36, 42), 'M': (70, 74, 84), 'L': (138, 144, 156),      # metal pavonado
    'S': (200, 204, 210), 's': (128, 132, 142),                        # acero inoxidable (Magnum)
    'W': (126, 74, 38), 'w': (86, 48, 24), 'P': (156, 100, 54),       # madera y guardamanos
    'H': (28, 26, 28),                                                 # empunadura
    'B': (214, 218, 226), 'b': (150, 156, 168),                        # hoja
}
# Plantillas mirando a la derecha (solo relleno; el contorno se anade despues). Puntos en coordenadas continuas:
# g = mano de la empunadura, f = mano de delante, m = boca del canon, e = salida de casquillos.
ARMAS = {
    # Proporciones de los clasicos: la larga mide unos 2/3 de la altura de Alan (32 px); la pistola, un tercio.
    'cuchillo': {'filas': ['HHHHKBBBBB', 'HHHHKbbbb.'], 'g': (2.0, 1.0), 'm': (10.0, 0.5), 'e': None, 'f': None},
    'pistola': {'filas': ['LLLLLLLLLLL', 'MMMMMMMMMMM', 'KKKKKKKKKKK', '.HHHKKK....', '.HHH.......', '.HHH.......'],
                'g': (2.5, 4.5), 'm': (11.0, 1.0), 'e': (6.0, 0.0), 'f': None},
    'magnum': {'filas': ['.SSSSSSSSSSSS', 'SSSSSsssssssS', 'SsSSSs.......', '.HHHs........', '.HHH.........', '.HH..........'],
               'g': (2.5, 4.5), 'm': (13.0, 0.5), 'e': None, 'f': None},
    'escopeta': {'filas': ['.......LLLLLLLLLLLLLLLL', 'WWWWWWKKKKKPPPPPPKKKKKK', 'wWWWWwKKKKKPPPPPPMMMMMM',
                           '.ww...KHHK.............', '.......HH..............'],
                 'g': (8.0, 4.0), 'f': (13.5, 3.0), 'm': (23.0, 1.0), 'e': (9.0, 0.0)},
    'mp5': {'filas': ['....LLLLLLLLLLLLL.', 'KKKKMMMMMMMMMMMMMK', 'K..KMMMMMKKKKKKKK.', 'K...KHHK..KK......',
                      '.....HH...KK......', '..........K.......'],
            'g': (5.5, 4.5), 'f': (14.0, 3.0), 'm': (18.0, 1.0), 'e': (10.0, 0.0)},
    'ak': {'filas': ['.....LLLLLLLLLLLLLLLLLL', 'WWWWWKKKKKKKKWWWWWWKKKK', 'wWWWwKKKKKKKKwwwwwwK...',
                     '.ww...KHHK..KK.........', '.......HH....KK........', '..............K........'],
           'g': (8.0, 4.5), 'f': (16.0, 3.0), 'm': (23.0, 0.5), 'e': (10.0, 0.0)},
}
CLASE = {'cuchillo': 'cuchillo', 'pistola': 'corta', 'magnum': 'magnum', 'escopeta': 'larga', 'mp5': 'larga', 'ak': 'larga'}


# --------------------------------------------------------------------------------------------
# Plantilla -> imagen, rotacion en pixel art y contorno
# --------------------------------------------------------------------------------------------
def plantilla(arma):
    t = ARMAS[arma]
    h, w = len(t['filas']), max(len(f) for f in t['filas'])
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    for y, fila in enumerate(t['filas']):
        for x, ch in enumerate(fila):
            if ch != '.':
                im.putpixel((x, y), COL[ch] + (255,))
    puntos = {k: t[k] for k in ('g', 'm', 'e', 'f') if t[k] is not None}
    return im, puntos


def rotar(im, puntos, ang):
    """Rota la plantilla ang grados (antihorario en pantalla). 90/270 exactos; 45/315 con supermuestreo x8 y
    voto por bloque (se conserva el pixel art). Devuelve imagen y puntos transformados."""
    w, h = im.size
    if ang == 0:
        return im, dict(puntos)
    if ang == 90:
        return im.transpose(Image.ROTATE_90), {k: (y, w - x) for k, (x, y) in puntos.items()}
    if ang == 270:
        return im.transpose(Image.ROTATE_270), {k: (h - y, x) for k, (x, y) in puntos.items()}
    k = 8
    grande = im.resize((w * k, h * k), Image.NEAREST).rotate(ang, resample=Image.NEAREST, expand=True)
    gw, gh = grande.size
    nw, nh = math.ceil(gw / k), math.ceil(gh / k)
    lienzo = Image.new('RGBA', (nw * k, nh * k), (0, 0, 0, 0))
    lienzo.paste(grande, (0, 0))
    a = np.array(lienzo).reshape(nh, k, nw, k, 4)
    sal = Image.new('RGBA', (nw, nh), (0, 0, 0, 0))
    for by in range(nh):
        for bx in range(nw):
            bloque = a[by, :, bx, :, :].reshape(-1, 4)
            opacos = bloque[bloque[:, 3] > 0]
            if len(opacos) >= 0.42 * k * k:
                cols, cuenta = np.unique(opacos[:, :3], axis=0, return_counts=True)
                sal.putpixel((bx, by), tuple(int(v) for v in cols[np.argmax(cuenta)]) + (255,))
    r = math.radians(ang)
    cx, cy, ncx, ncy = w / 2, h / 2, gw / k / 2, gh / k / 2
    tr = {n: (ncx + (x - cx) * math.cos(r) + (y - cy) * math.sin(r), ncy - (x - cx) * math.sin(r) + (y - cy) * math.cos(r))
          for n, (x, y) in puntos.items()}
    return sal, tr


def contorno(im):
    """Anade 1 px de contorno oscuro alrededor de lo opaco (como los sprites de los clasicos)."""
    w, h = im.size
    sal = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0))
    sal.paste(im, (1, 1))
    a = np.array(sal)
    op = a[:, :, 3] > 0
    borde = np.zeros_like(op)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        borde |= np.roll(np.roll(op, dy, axis=0), dx, axis=1)
    borde &= ~op
    a[borde] = OUT + (255,)
    return Image.fromarray(a)


_CACHE = {}


def arma_girada(arma, ang):
    clave = (arma, ang)
    if clave not in _CACHE:
        im, p = plantilla(arma)
        im, p = rotar(im, p, ang)
        _CACHE[clave] = (contorno(im), {k: (x + 1, y + 1) for k, (x, y) in p.items()})
    return _CACHE[clave]


# --------------------------------------------------------------------------------------------
# Brazos y manos en el lienzo grande
# --------------------------------------------------------------------------------------------
def capa_vacia():
    return Image.new('RGBA', (CW, CH), (0, 0, 0, 0))


def oscurecer(c, k=26):
    return tuple(max(0, v - k) for v in c)


def brazo(traje, hombro, mano, lejos=False):
    """Brazo grueso (2 px) del hombro a la mano, manga segun el traje, con contorno propio."""
    p = GA.PALETAS[traje]
    im = capa_vacia()
    (x0, y0), (x1, y1) = hombro, mano
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    piel = p.get('guante', GA.SKIN)
    for k in range(int(round(n)) + 1):
        x = round(x0 + (x1 - x0) * k / n)
        y = round(y0 + (y1 - y0) * k / n)
        c = p['manga_c'] if k < p['manga'] else piel
        if lejos:
            c = oscurecer(c)
        for dx in (0, 1):
            for dy in (0, 1):
                if 0 <= x + dx < CW and 0 <= y + dy < CH:
                    im.putpixel((x + dx, y + dy), c + (255,))
    return recorte_contorno(im)


def mano(traje, punto, lejos=False):
    p = GA.PALETAS[traje]
    c = p.get('guante', GA.SKIN)
    if lejos:
        c = oscurecer(c)
    im = capa_vacia()
    x, y = round(punto[0]) - 1, round(punto[1]) - 1
    for dx in (0, 1, 2):
        for dy in (0, 1):
            if 0 <= x + dx < CW and 0 <= y + dy < CH:
                im.putpixel((x + dx, y + dy), c + (255,))
    return recorte_contorno(im)


def recorte_contorno(im):
    con = contorno(im)
    return con.crop((1, 1, CW + 1, CH + 1))


def poner_arma(capa, arma, ang, agarre):
    """Pega el arma girada de modo que su punto g caiga en 'agarre'. Devuelve los puntos en el lienzo."""
    im, p = arma_girada(arma, ang)
    gx, gy = p['g']
    ox, oy = round(agarre[0] - gx), round(agarre[1] - gy)
    capa.alpha_composite(im, (ox, oy)) if ox >= 0 and oy >= 0 else _pegar(capa, im, ox, oy)
    return {k: (x + ox, y + oy) for k, (x, y) in p.items()}


def _pegar(capa, im, ox, oy):
    tmp = capa_vacia()
    tmp.paste(im, (ox, oy), im)
    capa.alpha_composite(tmp)


def estela(capa, centro, ang, radio=11):
    """Estela del tajo del cuchillo: arco claro de 110 grados alrededor del hombro."""
    for k in range(23):
        a = math.radians(ang + 60 - k * 5)
        for r, c in ((radio, (236, 236, 240)), (radio - 1, (200, 204, 214))):
            x = round(centro[0] + r * math.cos(a)); y = round(centro[1] - r * math.sin(a))
            if 0 <= x < CW and 0 <= y < CH and k % 1 == 0:
                capa.putpixel((x, y), c + (255,))


# --------------------------------------------------------------------------------------------
# Poses: hombros y manos por base y fotograma (lienzo 56 x 56, pies en 28, 48)
# --------------------------------------------------------------------------------------------
# Hombros: de lado (mirando a la derecha) el cercano y el lejano; de frente y de espaldas, izquierda y derecha.
HOMBRO_LADO_CERCA, HOMBRO_LADO_LEJOS = (27, 35), (28, 35)
HOMBRO_IZQ, HOMBRO_DER = (21, 35), (33, 35)


def pose(arma, base, anim):
    """Devuelve (capas [delante, detras], puntos del arma en el lienzo)."""
    clase, ang = CLASE[arma], ANGULO[base]
    traje = pose.traje
    delante, detras = capa_vacia(), capa_vacia()
    # Retroceso: anim 1 el arma salta hacia atras y arriba; anim 2 vuelve a medias.
    rx, ry = {0: (0, 0), 1: (-1, -1), 2: (-1, 0)}[anim] if arma != 'cuchillo' else (0, 0)
    if base in ('arriba',):
        rx, ry = {0: (0, 0), 1: (0, 1), 2: (0, 1)}[anim] if arma != 'cuchillo' else (0, 0)
    if base in ('abajo',):
        rx, ry = {0: (0, 0), 1: (0, -1), 2: (0, -1)}[anim] if arma != 'cuchillo' else (0, 0)
    if magnum_extra(arma, anim):
        ry -= 1
    puntos = {}

    def mover(p):
        return (p[0] + rx, p[1] + ry)

    if clase == 'cuchillo':
        return pose_cuchillo(traje, base, anim)

    if base in ('der', 'diag_arriba', 'diag_abajo'):
        cerca = HOMBRO_LADO_CERCA
        if clase == 'corta':
            m = mover({'der': (34, 37), 'diag_arriba': (34, 33), 'diag_abajo': (33, 41)}[base])
            puntos = poner_arma(delante, arma, ang, m)
            delante.alpha_composite(brazo(traje, cerca, m))
            delante.alpha_composite(mano(traje, m))
            detras.alpha_composite(brazo(traje, HOMBRO_LADO_LEJOS, (25, 40), lejos=True))   # brazo libre atras
        elif clase == 'magnum':
            m = mover({'der': (33, 38), 'diag_arriba': (33, 34), 'diag_abajo': (32, 41)}[base])
            puntos = poner_arma(delante, arma, ang, m)
            capa = capa_vacia()
            capa.alpha_composite(brazo(traje, HOMBRO_LADO_LEJOS, (m[0], m[1] + 1), lejos=True))
            capa.alpha_composite(delante)
            delante = capa
            delante.alpha_composite(brazo(traje, cerca, m))
            delante.alpha_composite(mano(traje, (m[0], m[1] + 1), lejos=True))
            delante.alpha_composite(mano(traje, m))
        else:   # larga: a la cadera, dos manos
            g = mover({'der': (29, 41), 'diag_arriba': (30, 39), 'diag_abajo': (29, 40)}[base])
            puntos = poner_arma(delante, arma, ang, g)
            f = puntos['f']
            capa = capa_vacia()
            capa.alpha_composite(brazo(traje, HOMBRO_LADO_LEJOS, f, lejos=True))   # brazo de apoyo, bajo el canon
            capa.alpha_composite(mano(traje, f, lejos=True))
            capa.alpha_composite(delante)
            delante = capa
            delante.alpha_composite(brazo(traje, cerca, g))
            delante.alpha_composite(mano(traje, g))
    elif base == 'arriba':
        # De espaldas, apuntando arriba: arma en alto detras de la cabeza; todo va en la capa de atras.
        if clase == 'corta':
            m = mover((31, 22))   # en alto: el canon asoma por encima de la cabeza
            puntos = poner_arma(detras, arma, ang, m)
            detras.alpha_composite(brazo(traje, HOMBRO_DER, m))
            detras.alpha_composite(mano(traje, m))
            detras.alpha_composite(brazo(traje, HOMBRO_IZQ, (20, 41)))
        else:
            g = mover((30, 26) if clase == 'larga' else (30, 23))
            puntos = poner_arma(detras, arma, ang, g)
            f = puntos.get('f', (g[0] - 1, g[1] + 1))
            detras.alpha_composite(brazo(traje, HOMBRO_IZQ, f))
            detras.alpha_composite(mano(traje, f))
            detras.alpha_composite(brazo(traje, HOMBRO_DER, g))
            detras.alpha_composite(mano(traje, g))
    else:   # abajo: de frente, el arma apunta hacia la camara (abajo en pantalla), delante del cuerpo
        if clase == 'corta':
            m = mover((33, 41))   # a la cadera derecha, al lado de las piernas
            puntos = poner_arma(delante, arma, ang, m)
            delante.alpha_composite(brazo(traje, HOMBRO_DER, m))
            delante.alpha_composite(mano(traje, m))
            delante.alpha_composite(brazo(traje, HOMBRO_IZQ, (20, 41)))
        else:
            g = mover((33, 38) if clase == 'larga' else (32, 40))
            puntos = poner_arma(delante, arma, ang, g)
            f = puntos.get('f', (g[0] - 1, g[1] + 1))
            delante.alpha_composite(brazo(traje, HOMBRO_IZQ, f))
            delante.alpha_composite(mano(traje, f))
            delante.alpha_composite(brazo(traje, HOMBRO_DER, g))
            delante.alpha_composite(mano(traje, g))
    return [delante, detras], puntos


def magnum_extra(arma, anim):
    """La Magnum patea mas: un pixel extra de subida en el disparo."""
    return arma == 'magnum' and anim == 1


def pose_cuchillo(traje, base, anim):
    delante, detras = capa_vacia(), capa_vacia()
    ang = ANGULO[base]
    lado = base in ('der', 'diag_arriba', 'diag_abajo')
    hombro = HOMBRO_LADO_CERCA if lado else HOMBRO_DER
    if anim == 0:     # en guardia: hoja hacia donde apunta, mano adelantada
        m = {'der': (32, 39), 'diag_arriba': (32, 35), 'arriba': (31, 31), 'abajo': (31, 41), 'diag_abajo': (32, 41)}[base]
        a = ang
    elif anim == 1:   # preparar: el brazo sube y atras, la hoja apunta arriba
        m = {'der': (28, 31), 'diag_arriba': (28, 30), 'arriba': (33, 29), 'abajo': (34, 33), 'diag_abajo': (28, 33)}[base]
        a = 90 if base != 'abajo' else 0
    else:             # tajo: el brazo baja de golpe con la estela
        m = {'der': (35, 40), 'diag_arriba': (35, 35), 'arriba': (29, 31), 'abajo': (28, 43), 'diag_abajo': (34, 43)}[base]
        a = {'der': 315, 'diag_arriba': 0, 'arriba': 90, 'abajo': 270, 'diag_abajo': 270}[base]
    capa = detras if base == 'arriba' else delante
    if anim == 2:
        estela(capa, hombro, ang)
    puntos = poner_arma(capa, 'cuchillo', a, m)
    capa.alpha_composite(brazo(traje, hombro, m))
    capa.alpha_composite(mano(traje, m))
    otro = (25, 40) if lado else (20, 41)
    detras.alpha_composite(brazo(traje, HOMBRO_LADO_LEJOS if lado else HOMBRO_IZQ, otro, lejos=lado))
    return [delante, detras], puntos


# --------------------------------------------------------------------------------------------
def sprite_arma(traje, arma):
    pose.traje = traje
    frames, puntos = [None] * 30, {}
    for b, base in enumerate(BASES):
        for anim in range(3):
            (delante, detras), p = pose(arma, base, anim)
            frames[b * 3 + anim] = delante
            frames[15 + b * 3 + anim] = detras
            if anim == 0:
                puntos[base] = p
    return frames, puntos


def fogonazo():
    """Fogonazo de 3 fotogramas (apunta a la derecha, origen en la boca): destello, llamarada y resto.
    Gota con nucleo blanco, llama amarilla y borde naranja, mas dos chispas laterales."""
    sal = []
    for k, (largo, ancho) in enumerate(((6.5, 2.6), (10.5, 3.6), (7.5, 2.0))):
        im = Image.new('RGBA', (14, 10), (0, 0, 0, 0))
        for x in range(14):
            for y in range(10):
                t = (x + 0.5) / largo                     # 0 en la boca, 1 en la punta
                if t > 1:
                    continue
                grosor = ancho * (0.55 + 0.45 * math.sin(math.pi * min(1, t * 1.15)))   # gota: estrecha en la boca
                d = abs(y + 0.5 - 5) / max(0.5, grosor)
                if d > 1:
                    continue
                r = max(t * 0.9, d)
                c = (255, 255, 236) if r < 0.45 else (255, 222, 82) if r < 0.75 else (238, 122, 36)
                if k == 2:
                    c = (255, 214, 110) if r < 0.5 else (232, 120, 40)
                im.putpixel((x, y), c + (255,))
        if k < 2:
            for ax, ay in ((round(largo * 0.55), 5 - round(ancho) - 1), (round(largo * 0.55), 5 + round(ancho) + 1)):
                if 0 <= ay < 10:
                    im.putpixel((ax, ay), (255, 200, 80, 255))
        sal.append(im)
    return sal


def datos_gml(puntos_por_arma):
    """scr_tlc_armas_datos: boca del canon y salida de casquillos (relativas a los pies) por arma y base."""
    lin = ['// GENERADO por tools/generar_armas.py. No editar a mano.',
           '/// Punto del arma de Alan v2 relativo a sus pies, mirando a la derecha (el juego refleja la x a la izquierda).',
           '/// _tipo: "boca" (canon / punta) o "casquillo". _base: 0 der, 1 diag. arriba, 2 arriba, 3 abajo, 4 diag. abajo.',
           'function tlc_arma_v2_punto(_arma,_base,_tipo) {',
           '    switch(_arma+"_"+string(_base)+"_"+_tipo) {']
    for arma, pb in puntos_por_arma.items():
        for b, base in enumerate(BASES):
            p = pb[base]
            for tipo, k in (('boca', 'm'), ('casquillo', 'e')):
                if k in p:
                    x, y = p[k]
                    lin.append(f'        case "{arma}_{b}_{tipo}": return [{round(x - OX, 1)},{round(y - OY, 1)}];')
    lin += ['    }', '    return [8,-12];', '}',
            '/// Angulo de cada base (grados, antihorario), para el fogonazo.',
            'function tlc_arma_v2_angulo(_base) {',
            '    switch(_base){case 1:return 45;case 2:return 90;case 3:return 270;case 4:return 315;}',
            '    return 0;', '}', '']
    return '\n'.join(lin)


def todo():
    sprites, puntos = {}, {}
    for t in GA.TRAJES:
        for a in ARMAS_ORDEN:
            fr, p = sprite_arma(t, a)
            sprites[f'spr_alan2_{t}_{a}'] = fr
            puntos[a] = p
    return sprites, puntos


def hoja(sprites, destino):
    """docs/ARMAS_V2.png: cuerpo armado + capas en las 8 direcciones (las de la izquierda en espejo)."""
    from PIL import ImageDraw
    esc = 3
    cuerpos = {t: GA.todos()[f'spr_alan2_{t}_armado'] for t in GA.TRAJES} if not hasattr(hoja, 'c') else hoja.c
    hoja.c = cuerpos
    dirs = [('der', False, 'right'), ('diag_arriba', False, 'right'), ('arriba', False, 'up'), ('diag_arriba', True, 'left'),
            ('der', True, 'left'), ('diag_abajo', True, 'left'), ('abajo', False, 'down'), ('diag_abajo', False, 'right')]
    filas = [(t, a, anim) for t in ('original', 'rpd') for a in ARMAS_ORDEN for anim in (0, 1)]
    im = Image.new('RGB', (110 + 8 * CW * esc, len(filas) * CH * esc), (52, 56, 60))
    d = ImageDraw.Draw(im)
    for i, (t, a, anim) in enumerate(filas):
        d.text((4, i * CH * esc + 8), f'{t}\n{a}\n{"reposo" if anim == 0 else "disparo" if a != "cuchillo" else "tajo"}', fill=(240, 230, 200))
        for j, (base, espejo, cara) in enumerate(dirs):
            b = BASES.index(base)
            celda = Image.new('RGBA', (CW, CH), (60 + 8 * (j % 2), 64, 68, 255))
            fr = sprites[f'spr_alan2_{t}_{a}']
            an = 2 if a == 'cuchillo' and anim == 1 else anim
            delante, detras = fr[b * 3 + an], fr[15 + b * 3 + an]
            if espejo:
                delante, detras = (x.transpose(Image.FLIP_LEFT_RIGHT) for x in (delante, detras))
                # el espejo de GameMaker refleja alrededor del origen: columna c -> 2*OX-1-c
                delante = desplazar(delante, 2 * OX - CW); detras = desplazar(detras, 2 * OX - CW)
            # En reposo el juego usa el paso 1 del cuerpo (cabeceo de 1 px, ya dibujado en el cuerpo) y sube
            # las capas del arma 1 px para acompanarlo.
            celda.alpha_composite(desplazar(detras, 0, -1))
            celda.alpha_composite(cuerpos[t][GA.DIRS.index(cara) * 4 + 1], CUERPO)
            celda.alpha_composite(desplazar(delante, 0, -1))
            if anim == 1 and a != 'cuchillo':
                # Fogonazo en la boca, como lo pone el juego (tlc_fogonazo_draw), con el retroceso del fotograma.
                mx, my = hoja.puntos[a][base]['m']
                mx, my = (mx - 1, my - 2) if base in ('der', 'diag_arriba', 'diag_abajo') else (mx, my + (1 if base == 'arriba' else -1) - 1)
                ang = ANGULO[base] if not espejo else 180 - ANGULO[base]
                if espejo:
                    mx = CW - mx
                f = hoja.fuego[1]
                e = 1.3 if a in ('escopeta', 'ak', 'magnum') else 1
                f = f.resize((round(14 * e), round(10 * e)), Image.NEAREST)
                lienzo = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); lienzo.paste(f, (40, 40 - round(5 * e)), f)
                lienzo = lienzo.rotate(ang, resample=Image.NEAREST, center=(40, 40))
                celda.alpha_composite(lienzo, (round(mx) - 40, round(my) - 40)) if mx >= 40 and my >= 40 else _pegar_recorte(celda, lienzo, round(mx) - 40, round(my) - 40)
            im.paste(celda.resize((CW * esc, CH * esc), Image.NEAREST), (110 + j * CW * esc, i * CH * esc))
    destino.mkdir(exist_ok=True)
    im.save(destino / 'ARMAS_V2.png')


def _pegar_recorte(celda, im, ox, oy):
    x0, y0 = max(0, -ox), max(0, -oy)
    trozo = im.crop((x0, y0, im.width, im.height))
    celda.alpha_composite(trozo, (max(0, ox), max(0, oy)))


def desplazar(im, dx, dy=0):
    sal = Image.new('RGBA', im.size, (0, 0, 0, 0))
    sal.paste(im, (dx, dy), im)
    return sal


def main():
    sprites, puntos = todo()
    for n, fr in sprites.items():
        assert len(fr) == 30, n
        for b in range(5):
            assert fr[b * 3].getbbox() or fr[15 + b * 3].getbbox(), (n, b)
    fuego = fogonazo()
    if '--check' not in sys.argv:
        for n, fr in sprites.items():
            GA.escribir(n, fr, CW, CH, OX, OY)
        GA.escribir('spr_tlc_fogonazo', fuego, 14, 10, 0, 5)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_armas_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_armas_datos.gml').write_text(datos_gml(puntos), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_armas_datos')
        hoja.puntos, hoja.fuego = puntos, fuego
        hoja(sprites, RAIZ / 'docs')
    print(json.dumps({'generado': '--check' not in sys.argv, 'sprites': len(sprites) + 1, 'fotogramas': 30 * len(sprites) + 3}))


if __name__ == '__main__':
    main()
