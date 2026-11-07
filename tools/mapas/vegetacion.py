"""0.86: caras frontales de los muros (vista 3/4) y vegetación que invade el suelo.

La vegetación es el tejido del Proyecto R.P.D.: nace en los laboratorios de P2 y se extiende por el edificio,
así que P2 es la planta más invadida y P5, la que menos. En las salas seguras apenas crece.

- caras(piso, g): [x, y, fotograma] de spr_tlc_cara para cada baldosa de muro con suelo justo debajo.
- vegetacion(piso, g): [x, y, fotograma] de spr_tlc_veg (32 x 32, esquina superior izquierda) sobre el suelo.
Los fotogramas siguen el orden de CARAS y VEG en tools/generar_ambiente.py.
"""
import random

T = 16
CRECIMIENTO = {'P5': 0.22, 'P4': 0.34, 'P3': 0.46, 'P2': 0.9, 'P1': 0.6, 'S1': 0.5}
# Índices en generar_ambiente.CARAS
LISAS, GRIETAS, HUMEDAD, HIEDRA, DESCONCHADA = [0, 1, 2], [3, 4], 5, [6, 7, 8], 9
# Índices en generar_ambiente.VEG
MATAS, MATOJOS, MUSGO, HOJAS, GRIETAS_SUELO = [0, 1, 2, 3, 4, 5], [6, 7, 8, 9], [10, 11], 12, [13, 14, 15]


# Salas donde no crece: la oficina de Alan, donde empieza el juego (el tejido aun no ha subido hasta alli).
SIN_VEGETACION = {('rm_p5', '501')}


def crecimiento(piso):
    c = CRECIMIENTO.get(piso['piso'], 0.4)
    if piso['room'] == 'rm_direccion':
        c = 0.2
    return c * (0.25 if piso['segura'] else 1)


def caras(piso, g):
    h, w = len(g), len(g[0])
    R = random.Random(f"caras/{piso['room']}")
    c = crecimiento(piso)
    sal = []
    for y in range(h - 1):
        for x in range(w):
            if g[y][x] != '#' or g[y + 1][x] != '.':
                continue
            r = R.random()
            if r < c * 0.35:
                f = HIEDRA[R.randrange(3)]
            elif r < c * 0.35 + 0.16:
                f = GRIETAS[R.randrange(2)]
            elif r < c * 0.35 + 0.24:
                f = HUMEDAD
            elif r < c * 0.35 + 0.27:
                f = DESCONCHADA
            else:
                f = LISAS[R.randrange(3)]
            sal.append([x * T, y * T, f])
    return sal


def vegetacion(piso, g):
    h, w = len(g), len(g[0])
    R = random.Random(f"veg/{piso['room']}")
    c = crecimiento(piso)
    sal = []

    def suelo(tx, ty):
        return 0 <= tx < w and 0 <= ty < h and g[ty][tx] == '.'

    for zid, _n, (zx, zy, zw, zh), _suelo, sec in piso['zonas']:
        if sec or (piso['room'], zid) in SIN_VEGETACION:
            continue
        area = zw * zh
        # Matas en grupos: un foco y varias matas alrededor (aspecto de invasión, no de alfombra).
        for _ in range(int(area * c / 55 + R.random())):
            cx, cy = R.randrange(zx, zx + zw), R.randrange(zy, zy + zh)
            if not suelo(cx, cy):
                continue
            for _k in range(R.randint(2, 5)):
                px, py = cx * T + R.randint(-22, 22), cy * T + R.randint(-18, 18)
                if suelo((px + 16) // T, (py + 16) // T):
                    sal.append([px, py, MATAS[R.randrange(6)]])
            for _k in range(R.randint(1, 3)):
                px, py = cx * T + R.randint(-34, 34), cy * T + R.randint(-30, 30)
                if suelo((px + 16) // T, (py + 16) // T):
                    sal.append([px, py, MATOJOS[R.randrange(4)]])
        # Grietas del suelo, sueltas (mas en las plantas mas invadidas).
        for _ in range(int(area * (0.012 + c * 0.012))):
            tx, ty = R.randrange(zx, zx + zw), R.randrange(zy, zy + zh)
            if suelo(tx, ty) and suelo(tx + 1, ty):
                sal.append([tx * T, ty * T - 8, GRIETAS_SUELO[R.randrange(3)]])
        # Musgo y hojas sueltas por toda la sala.
        for _ in range(int(area * (0.02 + c * 0.03))):
            tx, ty = R.randrange(zx, zx + zw), R.randrange(zy, zy + zh)
            if suelo(tx, ty):
                sal.append([tx * T - 8, ty * T - 8, MUSGO[R.randrange(2)] if R.random() < 0.7 else HOJAS])
    return sal
