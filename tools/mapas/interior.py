"""Amueblado del interior de las salas (0.79): «islas» de muebles con sentido según el tipo de sala.

Complementa a amueblar.py (paredes). En el centro de cada sala se colocan conjuntos completos: puestos de
trabajo (escritorio, silla, papelera), zonas de espera (sillones y mesa baja), filas de racks, camillas con
gotero, pilas de cajas y palés... Inspirado en las referencias del usuario, con dibujos propios.

Garantía de recorrido: una isla solo se acepta si TODAS las baldosas libres de la sala siguen conectadas entre
sí y con sus entradas (BFS dentro de la sala). Respeta puertas, vanos, elementos, enemigos, objetos e inicio.
"""
import random
from collections import deque

T = 16
EXCLUIR = {'PN', 'PS', 'TO', 'TE', 'TC', '524', 'ASC', 'EVAC', 'PKB', 'DES', 'PEA', 'PKA', 'PKAC', 'PKAE', 'RAM',
           '535', '517', '320', '421', '510', '102', '216', '501', '507', '411', '416', 'GAL', 'MIR', '305'}


def M(x, y, w, h, tipo, solido=True):
    return (x, y, w, h, tipo, solido)


# Islas: lista de piezas (dx, dy, w, h, tipo, sólido). Huella total = caja que las contiene.
ISLAS = {
    'puesto': [(0, 0, 3, 2, 'mesa', True), (1, 2, 1, 1, 'silla_oficina', False), (3, 1, 1, 1, 'papelera', False)],
    'puesto_doble': [(0, 0, 3, 2, 'mesa', True), (3, 0, 3, 2, 'mesa', True), (1, 2, 1, 1, 'silla_oficina', False),
                     (4, 2, 1, 1, 'silla_oficina', False)],
    'reunion': [(0, 0, 4, 2, 'reunion', True), (0, 2, 1, 1, 'silla_oficina', False), (3, 2, 1, 1, 'silla_oficina', False)],
    'espera': [(0, 0, 1, 1, 'sillon_club', True), (1, 0, 2, 1, 'mesa_centro', True), (3, 0, 1, 1, 'sillon_club', True)],
    'racks': [(0, 0, 4, 1, 'servidor', True), (0, 2, 4, 1, 'servidor', True)],
    'camilla': [(0, 0, 2, 3, 'camilla', True), (2, 0, 1, 1, 'suero', False)],
    'cajas': [(0, 0, 2, 2, 'cajas', True), (2, 1, 1, 1, 'caja_madera', True)],
    'palet': [(0, 0, 2, 1, 'palet', False), (2, 0, 1, 1, 'barril', True), (0, 1, 1, 1, 'caja_madera', True)],
    'lectura': [(0, 0, 3, 2, 'mesa', True), (0, 2, 1, 1, 'silla_oficina', False), (2, 2, 1, 1, 'silla_oficina', False),
                (3, 0, 1, 1, 'lampara_pie', False)],
    'laboratorio': [(0, 0, 4, 2, 'banco', True), (4, 0, 1, 1, 'tubo_especimen', True)],
    # 0.80: objetos adaptados de las láminas del usuario
    'informatica': [(0, 0, 2, 1, 'ref_ordenador', True), (2, 0, 1, 1, 'ref_impresora', True), (0, 1, 1, 1, 'silla_oficina', False)],
    'basura': [(0, 0, 2, 1, 'ref_contenedor_azul', True), (2, 0, 1, 1, 'ref_bolsa_rota', False), (0, 1, 1, 1, 'ref_bolsa_negra', False)],
    'chatarra': [(0, 0, 2, 1, 'ref_montana_basura', False), (2, 0, 1, 1, 'ref_carrito', True), (0, 1, 2, 1, 'ref_escombros', False)],
    'acuario': [(0, 0, 2, 1, 'ref_acuario', True), (2, 0, 1, 1, 'ref_planta', True)],
    'almacen': [(0, 0, 1, 1, 'ref_caja_carton', True), (1, 0, 1, 1, 'ref_caja_plastico', True), (0, 1, 2, 1, 'ref_cajas_rotas', True)],
    # 0.81: más objetos de las láminas del usuario
    'telefonia': [(0, 0, 2, 1, 'mesa', True), (2, 0, 1, 1, 'ref_fax', True), (0, 1, 1, 1, 'silla_oficina', False),
                  (3, 0, 1, 1, 'ref_papelera', False)],
    'archivo_mesa': [(0, 0, 2, 2, 'ref_mesa_cajones', True), (2, 1, 1, 1, 'ref_caja_fuerte_peq', True), (2, 0, 1, 1, 'ref_libros', False)],
    'sala_tv': [(0, 0, 2, 1, 'ref_escritorio_tv', True), (0, 2, 3, 1, 'sofa', True), (3, 2, 1, 1, 'ref_altavoz', True)],
    'enfermeria': [(0, 0, 2, 3, 'camilla', True), (2, 0, 1, 1, 'ref_botiquin', False), (2, 2, 1, 1, 'ref_papelera', False)],
    'oficina_dir': [(0, 0, 2, 2, 'ref_mesa_grande', True), (0, 2, 1, 1, 'ref_silla_giratoria', False), (2, 0, 1, 1, 'ref_planta', True)],
    'limpieza': [(0, 0, 1, 1, 'ref_lavadora', True), (1, 0, 1, 1, 'ref_lavadora2', True), (2, 0, 1, 1, 'ref_escoba', False),
                 (2, 1, 1, 1, 'ref_cubo_lleno', False)],
    'office': [(0, 0, 1, 1, 'ref_nevera_grande', True), (1, 0, 1, 1, 'ref_nevera_plata', True), (2, 0, 1, 1, 'ref_microondas', True),
               (1, 1, 1, 1, 'ref_mesita', True), (0, 2, 1, 1, 'ref_silla_madera', False), (2, 2, 1, 1, 'ref_silla_madera', False)],
    'recreo': [(0, 0, 1, 1, 'ref_arcade', True), (1, 0, 1, 1, 'ref_maquina2', True), (2, 0, 1, 1, 'ref_maquina3', True),
               (1, 2, 1, 1, 'ref_sillon_roto', False)],
    'destrozo': [(0, 0, 1, 1, 'ref_sillon_roto', False), (1, 0, 2, 1, 'ref_escombros', False), (0, 1, 1, 1, 'ref_silla_lado', False),
                 (2, 1, 1, 1, 'ref_botellas', False)],
    'correo': [(0, 0, 1, 1, 'ref_buzon', True), (1, 0, 1, 1, 'ref_carrito', True), (2, 0, 1, 1, 'ref_mesilla_roja', True),
               (2, 1, 1, 1, 'ref_maquina_escribir', False)],
    'guardia': [(0, 0, 3, 2, 'ref_cama_doble', True), (3, 0, 1, 1, 'ref_calefactor', True), (3, 1, 1, 1, 'ref_pecera', True)],
    'obras': [(0, 0, 2, 1, 'ref_barrera', True), (2, 0, 1, 1, 'ref_cono', False), (0, 1, 1, 1, 'ref_extintor', False)],
}

POR_SUELO = {
    'moqueta_azul': ['puesto', 'puesto_doble', 'espera', 'informatica', 'telefonia', 'archivo_mesa', 'correo', 'destrozo'],
    'moqueta_gris': ['puesto', 'puesto_doble', 'reunion', 'informatica', 'telefonia', 'oficina_dir', 'office', 'destrozo'],
    'moqueta_roja': ['espera', 'reunion', 'acuario', 'oficina_dir', 'sala_tv', 'recreo'],
    'madera': ['lectura', 'reunion', 'espera', 'archivo_mesa', 'guardia', 'recreo'],
    'vinilo': ['puesto', 'reunion', 'informatica', 'telefonia', 'sala_tv', 'office', 'correo'],
    'tecnico': ['racks', 'cajas', 'informatica', 'limpieza'], 'rejilla': ['racks'],
    'clinico': ['camilla', 'laboratorio', 'enfermeria', 'guardia'],
    'hormigon': ['cajas', 'palet', 'basura', 'chatarra', 'almacen', 'limpieza', 'obras'], 'marmol': ['espera', 'acuario', 'destrozo'],
}


def interior(piso, g, extra=()):
    w, h = piso['w'], piso['h']
    sol = [[g[y][x] != '.' for x in range(w)] for y in range(h)]
    reserva = [[False] * w for _ in range(h)]   # no se pueden ocupar (entorno de puertas, elementos...)

    def marcar(x, y, r):
        for yy in range(y - r, y + r + 1):
            for xx in range(x - r, x + r + 1):
                if 0 <= xx < w and 0 <= yy < h:
                    reserva[yy][xx] = True

    for (x, y, mw, mh, _t, solido) in piso['muebles']:
        for yy in range(y, y + mh):
            for xx in range(x, x + mw):
                marcar(xx, yy, 1)
                if solido:
                    sol[yy][xx] = True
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
        for dy in range(-3, 2):
            marcar(o[1] // T - 1, o[2] // T + dy, 2)
    for ex, ey in extra:
        marcar(ex // T, ey // T, 1)
    marcar(piso['inicio'][0] // T, piso['inicio'][1] // T, 2)

    nuevos = []
    USO = {}   # 0.81: islas usadas en esta planta; se prefieren las menos usadas para repartir todos los objetos
    for zid, _n, (zx, zy, zw, zh), suelo, sec in piso['zonas']:
        if sec or zid in EXCLUIR or piso['segura'] or suelo not in POR_SUELO or zw < 8 or zh < 7:
            continue
        R = random.Random(f"interior/{piso['room']}/{zid}")
        celdas = {(x, y) for y in range(zy, zy + zh) for x in range(zx, zx + zw)}

        def alcance(bloqueadas):
            """Baldosas libres alcanzables desde la componente principal de la sala (la mayor)."""
            libres = {c for c in celdas if not sol[c[1]][c[0]] and c not in bloqueadas}
            mejor, vistos_tot = set(), set()
            for c0 in sorted(libres):
                if c0 in vistos_tot:
                    continue
                comp, cola = {c0}, deque([c0])
                while cola:
                    cx, cy = cola.popleft()
                    for n in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                        if n in libres and n not in comp:
                            comp.add(n); cola.append(n)
                vistos_tot |= comp
                if len(comp) > len(mejor):
                    mejor = comp
            return mejor

        def conexa(bloqueadas):
            """La isla no deja aislada ninguna baldosa que antes se alcanzaba."""
            antes = alcance(set())
            despues = alcance(bloqueadas)
            return len(despues) == len(antes - bloqueadas)

        objetivo = max(1, min(5, (zw * zh) // 50))
        puestas, intentos, usadas = 0, 0, set()
        while puestas < objetivo and intentos < 250:
            intentos += 1
            opciones = [n for n in POR_SUELO[suelo] if n not in usadas] or POR_SUELO[suelo]   # variar dentro de la sala
            minimo = min(USO.get(n, 0) for n in opciones)            # y en todo el edificio: primero las menos usadas
            opciones = [n for n in opciones if USO.get(n, 0) <= minimo + (intentos // 40)]
            nombre_isla = opciones[R.randrange(len(opciones))]
            isla = ISLAS[nombre_isla]
            iw = max(p[0] + p[2] for p in isla); ih = max(p[1] + p[3] for p in isla)
            if iw + 4 > zw or ih + 4 > zh:
                continue
            ox = R.randint(zx + 2, zx + zw - iw - 2); oy = R.randint(zy + 2, zy + zh - ih - 2)
            caja = {(x, y) for y in range(oy - 1, oy + ih + 1) for x in range(ox - 1, ox + iw + 1)}
            huella = {(x, y) for y in range(oy, oy + ih) for x in range(ox, ox + iw)}
            if any(sol[y][x] for x, y in caja) or any(reserva[y][x] for x, y in huella):
                continue
            solidas = {(ox + dx + i, oy + dy + j) for dx, dy, pw, ph, _t, s in isla if s for j in range(ph) for i in range(pw)}
            if not conexa(solidas):
                continue
            for dx, dy, pw, ph, tipo, s in isla:
                nuevos.append(M(ox + dx, oy + dy, pw, ph, tipo, s))
            for x, y in solidas:
                sol[y][x] = True
            for x, y in caja:
                reserva[y][x] = True
            puestas += 1
            usadas.add(nombre_isla)
            USO[nombre_isla] = USO.get(nombre_isla, 0) + 1
    return nuevos
