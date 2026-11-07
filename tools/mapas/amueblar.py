"""Amueblado automático (0.78): llena las salas a lo largo de sus paredes, sin tocar el recorrido.

El usuario reportó salas vacías y con poca ambientación. Las salas del mapa v3 conservan sus muebles diseñados a
mano (mesas, cubículos, camillas...) y aquí se añade lo que cualquier oficina tiene contra las paredes:
archivadores, estanterías, racks, cajas, bancos y plantas en las esquinas, según el tipo de suelo.

Reglas (deterministas: misma semilla -> mismo resultado):
- Solo en baldosas pegadas a un MURO (no a otra zona abierta) y nunca en pasillos, escaleras, núcleo,
  salas seguras, salas secretas ni arenas de jefe.
- Respeta 2 baldosas alrededor de puertas y vanos, 1 alrededor de elementos y enemigos, 2 alrededor de los
  objetos (cajones) y 1 alrededor de los muebles existentes.
- Piezas de 1 baldosa de fondo y 2-4 de largo, con huecos entre ellas.
El validador (test_mapa_v2.py) comprueba después que todo siga siendo alcanzable.
"""
import random

T = 16
EXCLUIR = {'PN', 'PS', 'TO', 'TE', 'TC', '524', 'ASC', 'EVAC', 'VES', 'PKB', 'DES', 'PEA', 'PKA', 'PKAC', 'PKAE', 'RAM',
           '535', '517', '320', '421', '510', '102', '216', '501'}   # 501: decorada a mano (0.79)
POR_SUELO = {
    'moqueta_azul': ['archivo', 'estante', 'archivo'], 'moqueta_gris': ['archivo', 'estante', 'archivo'],
    'moqueta_roja': ['estante'], 'madera': ['estante', 'archivo'], 'vinilo': ['archivo', 'cajas', 'estante'],
    'tecnico': ['servidor', 'cajas', 'servidor'], 'rejilla': ['servidor', 'cajas'], 'clinico': ['estante', 'archivo'],
    'hormigon': ['cajas'], 'asfalto': ['cajas'], 'marmol': ['banco_vest'],
}
CON_PLANTAS = {'moqueta_azul', 'moqueta_gris', 'moqueta_roja', 'madera', 'vinilo', 'marmol', 'clinico'}


def amueblar(piso, g, extra=()):
    """extra: posiciones (px) de objetos que coloca el juego (expedientes de fase 2): se respetan."""
    w, h = piso['w'], piso['h']
    ocupado = [[False] * w for _ in range(h)]

    def marcar(x, y, r):
        for yy in range(y - r, y + r + 1):
            for xx in range(x - r, x + r + 1):
                if 0 <= xx < w and 0 <= yy < h:
                    ocupado[yy][xx] = True

    for (x, y, mw, mh, _t, _s) in piso['muebles']:
        for yy in range(y, y + mh):
            for xx in range(x, x + mw):
                marcar(xx, yy, 1)
    for _z, x, fila, _t, _l in piso['puertas']:
        marcar(x, fila, 2); marcar(x + 1, fila, 2)
    for (vx, vy, vw, vh) in piso['vanos']:
        for yy in range(vy, vy + vh):
            for xx in range(vx, vx + vw):
                marcar(xx, yy, 2)
    for e in piso['elementos']:
        marcar(e[2] // T, e[3] // T, 1)
    for en in piso['enemigos']:
        marcar(en[1] // T, en[2] // T, 1); marcar(en[3] // T, en[4] // T, 1)
    for o in piso['objetos']:
        marcar(o[1] // T, o[2] // T, 2); marcar(o[1] // T, o[2] // T - 1, 2)
    for (x, y, sw, sh), _c in piso['muros_secretos']:
        for yy in range(y, y + sh):
            for xx in range(x, x + sw):
                marcar(xx, yy, 1)
    for ex, ey in extra:
        marcar(ex // T, ey // T, 1)
    ix, iy = piso['inicio']
    marcar(ix // T, iy // T, 2)

    def muro(x, y):
        return not (0 <= x < w and 0 <= y < h) or g[y][x] in '#B'

    nuevos = []
    for zid, _n, (zx, zy, zw, zh), suelo, sec in piso['zonas']:
        if sec or zid in EXCLUIR or piso['segura'] or suelo not in POR_SUELO or zw < 6 or zh < 6:
            continue
        R = random.Random(f"{piso['room']}/{zid}")
        tipos = POR_SUELO[suelo]
        # Plantas en las esquinas superiores.
        if suelo in CON_PLANTAS:
            for cx in (zx, zx + zw - 1):
                if not ocupado[zy][cx] and muro(cx, zy - 1) and R.random() < 0.8:
                    nuevos.append((cx, zy, 1, 1, 'planta', True)); marcar(cx, zy, 1)
        # Pared norte: tramos horizontales.
        x = zx + 1
        while x < zx + zw - 1:
            largo = R.randint(2, 4)
            tramo = [xx for xx in range(x, min(x + largo, zx + zw - 1))]
            if len(tramo) >= 2 and all(not ocupado[zy][xx] and muro(xx, zy - 1) for xx in tramo) and R.random() < 0.75:
                tipo = tipos[R.randrange(len(tipos))]
                nuevos.append((tramo[0], zy, len(tramo), 1, tipo, True))
                for xx in tramo:
                    marcar(xx, zy, 1)
                x += len(tramo) + R.randint(1, 3)
            else:
                x += 1
        # Paredes oeste y este: tramos verticales (2-3 baldosas).
        for cx, fuera in ((zx, zx - 1), (zx + zw - 1, zx + zw)):
            y = zy + 2
            while y < zy + zh - 2:
                largo = R.randint(2, 3)
                tramo = [yy for yy in range(y, min(y + largo, zy + zh - 2))]
                if len(tramo) >= 2 and all(not ocupado[yy][cx] and muro(fuera, yy) for yy in tramo) and R.random() < 0.6:
                    tipo = tipos[R.randrange(len(tipos))]
                    if tipo == 'banco_vest':
                        tipo = 'planta' if len(tramo) == 1 else 'banco_vest'
                    nuevos.append((cx, tramo[0], 1, len(tramo), tipo, True))
                    for yy in tramo:
                        marcar(cx, yy, 1)
                    y += len(tramo) + R.randint(2, 4)
                else:
                    y += 1
    return nuevos
