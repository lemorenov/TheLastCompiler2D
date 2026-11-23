"""Decoracion de las salas (0.67): reparte los fotogramas de spr_tlc_deco por cada zona.

Tres fuentes, todas deterministas (misma semilla -> mismo resultado):
1. REGLAS por tipo de suelo: oficinas con sillas volcadas y papeles, banos con charcos, zonas medicas con
   vendas y residuos, parqueadero con aceite y conos...
2. ESCENAS colocadas a mano en cada piso: cuentan lo que paso (el arrastre hacia los banos de P5, la
   cuarentena con bolsas de cadaver en P2, la barricada del vestibulo de P1...).
3. Luces automaticas: servidores, camaras y pantallas emiten un brillo tenue (tipo 'pantalla').

Nunca bloquea: la decoracion no tiene colision. Se evita encima de muros, muebles solidos, puertas y
objetos interactivos, para no confundir al jugador.
"""
import random

T = 16

# Escala base de cada fotograma (48 px): los objetos se ajustan al tamano de Alan y de las baldosas.
ESCALA = {
    'sangre_charco': 1.0, 'sangre_charco_p': 0.85, 'sangre_salpicadura': 0.9, 'sangre_arrastre': 1.1, 'huellas_sangre': 0.8,
    'papeles': 0.6, 'papeles_sangre': 0.6, 'cristales': 0.6, 'charco_agua': 0.85, 'mancha_aceite': 0.85, 'casquillos': 0.5,
    'vendas_sangre': 0.55, 'jeringas': 0.5, 'cables': 0.7, 'escombros': 0.7, 'marcas_neumatico': 1.0, 'huella_mano': 0.45,
    'folletos': 0.55, 'quemadura': 0.8, 'silla_volcada': 0.5, 'monitor_roto': 0.45, 'caja_carton': 0.55, 'bolsa_basura': 0.55,
    'senal_mojado': 0.4, 'cono': 0.4, 'biorriesgo': 0.45, 'traje_hazmat': 0.6, 'maletin': 0.45, 'planta_muerta': 0.5,
    'dispensador_volcado': 0.55, 'cpu': 0.4, 'extintor': 0.4, 'camilla_sangre': 0.8, 'bolsa_cadaver': 0.75,
    'cadaver_cubierto': 0.75, 'barricada': 0.8, 'teclado_cafe': 0.5, 'carrito_limpieza': 0.55,
}
SANGRIENTOS = {'sangre_charco', 'sangre_charco_p', 'sangre_salpicadura', 'sangre_arrastre', 'huellas_sangre', 'papeles_sangre',
               'huella_mano', 'vendas_sangre', 'camilla_sangre', 'cadaver_cubierto', 'bolsa_cadaver'}

# suelo -> (decorados de suelo con peso, objetos con peso)
REGLAS = {
    'pasillo': ([('papeles', 1), ('huellas_sangre', 2), ('sangre_arrastre', 2), ('sangre_charco_p', 2), ('sangre_salpicadura', 1),
                 ('cristales', 1), ('folletos', 1)],
                [('senal_mojado', 1), ('extintor', 1), ('planta_muerta', 1), ('bolsa_basura', 1)]),
    'moqueta_azul': ([('papeles', 2), ('papeles_sangre', 1), ('sangre_salpicadura', 2), ('sangre_charco_p', 1), ('cristales', 1)],
                     [('silla_volcada', 3), ('monitor_roto', 2), ('teclado_cafe', 2), ('caja_carton', 1), ('cpu', 1), ('maletin', 1)]),
    'madera': ([('papeles', 2), ('papeles_sangre', 1), ('sangre_charco_p', 1), ('sangre_salpicadura', 1)], [('caja_carton', 3), ('maletin', 1), ('silla_volcada', 1)]),
    'vinilo': ([('papeles', 2), ('sangre_salpicadura', 1), ('escombros', 1)], [('silla_volcada', 1), ('caja_carton', 1), ('planta_muerta', 1)]),
    'baldosa': ([('charco_agua', 3), ('cristales', 2), ('sangre_salpicadura', 1), ('huella_mano', 1)],
                [('senal_mojado', 2), ('bolsa_basura', 1), ('carrito_limpieza', 1)]),
    'tecnico': ([('cables', 4), ('quemadura', 1), ('escombros', 1)], [('cpu', 2), ('monitor_roto', 1), ('caja_carton', 1), ('extintor', 1)]),
    'hormigon': ([('mancha_aceite', 2), ('escombros', 2), ('charco_agua', 1)], [('caja_carton', 2), ('bolsa_basura', 1), ('cono', 1)]),
    'asfalto': ([('mancha_aceite', 3), ('marcas_neumatico', 2), ('charco_agua', 1), ('casquillos', 1)], [('cono', 2), ('bolsa_basura', 1)]),
    'marmol': ([('cristales', 2), ('folletos', 2), ('huellas_sangre', 1), ('sangre_arrastre', 1), ('casquillos', 1)],
               [('maletin', 2), ('planta_muerta', 1)]),
    'clinico': ([('vendas_sangre', 3), ('jeringas', 2), ('sangre_charco', 1), ('sangre_salpicadura', 1)],
                [('biorriesgo', 2), ('camilla_sangre', 1), ('traje_hazmat', 1)]),
    'exterior': ([('charco_agua', 3), ('escombros', 1)], [('planta_muerta', 1)]),
    'rejilla': ([('cables', 1), ('mancha_aceite', 1)], []),
    'seguridad': ([('papeles', 1)], []),
}
REGLAS['moqueta_gris'] = REGLAS['moqueta_azul']
REGLAS['moqueta_roja'] = REGLAS['moqueta_azul']

# Zonas donde no debe haber sangre: el arranque tranquilo de la oficina de Alan.
SIN_SANGRE = {('rm_p5', '501')}

# Escenas colocadas a mano: (nombre, x, y en baldosas, angulo). Se ajustan a la baldosa libre mas cercana.
ESCENAS = {
    # 0.78: escenas recolocadas para el mapa v3 y ampliadas (cada sala cuenta algo).
    'rm_p5': [
        # v1.1 (fase 4): barricadas por fuera de las salas atrancadas (videoconferencia 515 y terraza 535).
        ('barricada', 113, 40, 0), ('barricada', 117, 41, 180), ('huella_mano', 112, 39, 0),
        # Open plan: alguien fue arrastrado hacia los banos; un companero cubierto entre los cubiculos.
        ('sangre_arrastre', 38, 33, 180), ('sangre_arrastre', 36, 33, 175), ('huella_mano', 35, 29, 0),
        ('cadaver_cubierto', 62, 35, 10), ('sangre_charco', 63, 36, 0), ('monitor_roto', 54, 28, 30),
        # Pasillo sur: huellas hacia la escalera de servicio.
        ('huellas_sangre', 80, 41, 0), ('huellas_sangre', 86, 41, 5), ('huellas_sangre', 92, 41, 0),
        # Despacho de Leo: su maletin abierto y papeles.
        ('maletin', 24, 9, 20), ('papeles', 27, 7, 0),
        # Cocina: vasos rotos y el dispensador volcado.
        ('dispensador_volcado', 44, 9, 0), ('cristales', 40, 9, 0),
        # Antesala de direccion: la secretaria intento atrancar la puerta del despacho.
        ('sangre_salpicadura', 113, 8, 0), ('papeles_sangre', 106, 7, 0), ('silla_volcada', 110, 10, 40),
        # Vestibulo de ascensores: alguien esperaba un ascensor que nunca llego.
        ('huellas_sangre', 63, 12, 90), ('sangre_charco_p', 66, 8, 0), ('maletin', 60, 7, 120),
        # Estudio web: el ultimo becario.
        ('cadaver_cubierto', 84, 54, 200), ('sangre_charco', 85, 55, 0), ('teclado_cafe', 81, 52, 0),
        # Videoconferencia: sillas volcadas y la pantalla rota.
        ('silla_volcada', 112, 30, 0), ('silla_volcada', 116, 31, 150), ('cristales', 114, 27, 0),
    ],
    'rm_p4': [
        # Banos inundados: todo el suelo encharcado.
        ('charco_agua', 79, 47, 0), ('charco_agua', 83, 50, 40), ('charco_agua', 86, 54, 80), ('charco_agua', 80, 53, 120),
        ('senal_mojado', 84, 46, 0),
        # Centro de datos: un rack quemado.
        ('quemadura', 30, 6, 0), ('cables', 32, 6, 90), ('extintor', 33, 9, 40),
        # Taller: aceite y cajas.
        ('mancha_aceite', 10, 52, 0), ('caja_carton', 18, 46, 0),
        # Sala de operaciones: el tecnico de guardia no llego a la sala segura.
        ('cadaver_cubierto', 20, 35, 30), ('sangre_charco', 21, 36, 0), ('casquillos', 24, 34, 0), ('huella_mano', 12, 33, 0),
        # Baterias UPS: un cortocircuito y cables pelados.
        ('quemadura', 68, 30, 0), ('cables', 70, 27, 0), ('extintor', 72, 31, 200),
        # Vestibulo de ascensores: escombros del techo.
        ('escombros', 62, 10, 0), ('escombros', 66, 6, 90),
    ],
    'rm_p3': [
        # Deposito y hemeroteca: archivos tirados por el suelo.
        ('caja_carton', 95, 25, 10), ('papeles', 98, 25, 0), ('papeles', 104, 33, 0), ('papeles', 37, 6, 0), ('papeles', 45, 8, 0),
        # Auditoria interna: el maletin de Valencia con la evidencia.
        ('maletin', 37, 54, 0), ('papeles_sangre', 34, 54, 0),
        # Mirador: alguien se asomo demasiado.
        ('cristales', 58, 35, 0), ('cristales', 50, 22, 0), ('sangre_arrastre', 62, 22, 0), ('huella_mano', 49, 26, 0),
        # Sala de lectura y juntas.
        ('papeles', 8, 27, 0), ('silla_volcada', 15, 33, 60), ('papeles_sangre', 80, 10, 0), ('sangre_salpicadura', 86, 4, 0),
    ],
    'rm_p2': [
        # Cuarentena: bolsas de cadaver alineadas y trajes de proteccion.
        ('bolsa_cadaver', 6, 46, 0), ('bolsa_cadaver', 6, 50, 0), ('bolsa_cadaver', 6, 54, 0),
        ('traje_hazmat', 20, 44, 30), ('traje_hazmat', 24, 52, 200), ('biorriesgo', 27, 41, 0),
        # Enfermeria: camillas manchadas.
        ('camilla_sangre', 96, 26, 0), ('camilla_sangre', 102, 33, 90), ('vendas_sangre', 99, 30, 0),
        # Descontaminacion: charcos de las duchas.
        ('charco_agua', 37, 45, 0), ('charco_agua', 40, 51, 60),
        # Sala de espera: el triaje se desbordo.
        ('sangre_arrastre', 10, 26, 0), ('vendas_sangre', 24, 30, 0), ('cadaver_cubierto', 30, 35, 100), ('sangre_charco', 31, 36, 0),
        ('jeringas', 18, 34, 0),
        # Virologia: la contencion fallo aqui.
        ('biorriesgo', 66, 27, 0), ('cristales', 75, 26, 0), ('sangre_charco', 78, 34, 0), ('traje_hazmat', 86, 28, 300),
        ('jeringas', 70, 28, 0),
        # Sala de rayos sellada: el fantasma no estaba solo.
        ('sangre_charco', 84, 55, 0),
    ],
    'rm_p1': [
        # Vestibulo: la barricada de la manana, ya rota; casquillos junto a recepcion; cristales de la fachada.
        ('barricada', 30, 53, 0), ('barricada', 42, 53, 180), ('casquillos', 15, 47, 0), ('casquillos', 20, 49, 0),
        ('cristales', 16, 55, 0), ('cristales', 50, 55, 0), ('cadaver_cubierto', 46, 50, 15), ('sangre_charco', 47, 51, 0),
        ('maletin', 24, 42, 60), ('maletin', 52, 40, 200), ('folletos', 34, 44, 0),
        # Comedor de la horda.
        ('sangre_charco', 12, 6, 0), ('sangre_charco', 26, 11, 0), ('papeles_sangre', 20, 6, 0),
        # Exposiciones y sucursal bancaria: vitrinas rotas y un atraco a medias.
        ('cristales', 66, 30, 0), ('papeles', 70, 34, 0), ('papeles', 84, 30, 0), ('casquillos', 80, 28, 0),
    ],
    'rm_sotano': [
        ('cono', 60, 17, 0), ('cono', 66, 17, 0), ('mancha_aceite', 30, 5, 0), ('marcas_neumatico', 80, 11, 0),
        ('cadaver_cubierto', 100, 44, 200), ('sangre_charco', 101, 45, 0), ('casquillos', 104, 46, 0),
        ('maletin', 63, 12, 0), ('huellas_sangre', 64, 16, 90),
    ],
    'rm_direccion': [
        ('huella_mano', 3, 16, 0), ('sangre_arrastre', 12, 18, 0), ('papeles_sangre', 26, 8, 0), ('papeles', 22, 8, 0),
        ('papeles', 6, 5, 0), ('caja_carton', 2, 6, 0),
    ],
}
TIPOS_PANTALLA = {'servidor', 'cctv', 'pantalla', 'consola', 'recreativa'}


def _elegir(R, opciones):
    total = sum(p for _n, p in opciones)
    x = R.random() * total
    for n, p in opciones:
        x -= p
        if x <= 0:
            return n
    return opciones[-1][0]


def _ocupadas(piso):
    """Baldosas que la decoracion debe evitar: objetos interactivos, puertas e inicio (con su entorno)."""
    o = set()
    for e in piso['elementos']:
        tx, ty = e[2] // T, e[3] // T
        o |= {(tx + dx, ty + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    for _z, x, fila, _t, _l in piso['puertas']:
        o |= {(x + dx, fila + dy) for dx in (-1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)}
    for ob in piso['objetos']:
        tx, ty = ob[1] // T, ob[2] // T
        o |= {(tx + dx, ty + dy) for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)}
    ix, iy = piso['inicio'][0] // T, piso['inicio'][1] // T
    o |= {(ix + dx, iy + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    return o


def _zona(piso, tx, ty):
    for z in piso['zonas']:
        x, y, w, h = z[2]
        if x <= tx < x + w and y <= ty < y + h:
            return z
    return None


def generar(piso, sol, indice, capas):
    """Devuelve (deco, luces): deco = [x, y, fotograma, angulo, escala, capa, secreto]."""
    room = piso['room']
    R = random.Random('deco/' + room)
    evitar = _ocupadas(piso)
    usadas = set()
    deco = []

    def libre(tx, ty):
        return 0 <= ty < len(sol) and 0 <= tx < len(sol[0]) and not sol[ty][tx] and (tx, ty) not in evitar

    def poner(nombre, tx, ty, ang, secreto):
        usadas.update((tx + dx, ty + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
        jx, jy = R.randint(-4, 4), R.randint(-4, 4)
        esc = round(ESCALA[nombre] * R.uniform(0.9, 1.1), 2)
        deco.append([tx * T + 8 + jx, ty * T + 8 + jy, indice[nombre], int(ang) % 360, esc, capas[nombre], secreto])

    # 1. Escenas a mano: a la baldosa libre mas cercana (radio 3).
    for nombre, x, y, ang in ESCENAS.get(room, []):
        for r in range(4):
            cand = [(x + dx, y + dy) for dy in range(-r, r + 1) for dx in range(-r, r + 1) if libre(x + dx, y + dy)]
            if cand:
                tx, ty = min(cand, key=lambda c: (abs(c[0] - x) + abs(c[1] - y), c))
                z = _zona(piso, tx, ty)
                poner(nombre, tx, ty, ang, z[4] if z else '')
                break
        else:
            raise ValueError(f'{room}: escena {nombre} en ({x},{y}) sin baldosa libre cerca')

    # 2. Reglas por suelo.
    for zid, _nombre, (x, y, w, h), suelo, secreto in piso['zonas']:
        if suelo not in REGLAS:
            continue
        sueloD, objetos = REGLAS[suelo]
        area = w * h
        segura = piso['segura'] or suelo == 'seguridad'
        # 0.78: mas ambientacion (antes area/45 y area/110).
        n_deco = 1 if segura else max(2, min(22, round(area / 30)))
        n_obj = 0 if segura else max(1, min(8, round(area / 70)))
        # v1.1 (fase 4): la sangre ya no se reparte al azar; solo la de las ESCENAS, que cuenta algo.
        sin_sangre = True
        celdas = [(xx, yy) for yy in range(y, y + h) for xx in range(x, x + w)]
        R.shuffle(celdas)
        for lista, cuantos, es_obj in ((sueloD, n_deco, False), (objetos, n_obj, True)):
            if sin_sangre:
                lista = [(n, p) for n, p in lista if n not in SANGRIENTOS]
            puestos = 0
            for tx, ty in celdas:
                if puestos >= cuantos or not lista:
                    break
                if not libre(tx, ty) or (tx, ty) in usadas:
                    continue
                nombre = _elegir(R, lista)
                ang = (R.choice([0, 90, 180, 270]) + R.randint(-15, 15)) if es_obj else R.randint(0, 359)
                if nombre in ('sangre_arrastre', 'huellas_sangre', 'marcas_neumatico'):
                    # Rastros a lo largo de la sala (en los pasillos, en su direccion), no en angulos al azar.
                    ang = (R.choice([0, 180]) if w >= h else R.choice([90, 270])) + R.randint(-10, 10)
                poner(nombre, tx, ty, ang, secreto)
                puestos += 1

    # 3. Luces de equipos: un brillo tenue por zona en servidores, camaras y pantallas.
    luces, zonas_con_luz = [], set()
    for (mx, my, mw, mh, tipo, _s) in piso['muebles']:
        if tipo not in TIPOS_PANTALLA:
            continue
        z = _zona(piso, mx + mw // 2, my + mh // 2)
        clave = z[0] if z else (mx, my)
        if clave in zonas_con_luz or (z and z[4]):
            continue
        zonas_con_luz.add(clave)
        luces.append((mx + mw // 2, my + mh // 2, 44, 'pantalla'))
    return deco, luces
