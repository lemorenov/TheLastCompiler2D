"""Generador de mapas «La Torre»: especificación (tools/mapas/*.py) -> rooms .yy + scr_tlc_mapa_datos.gml.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/generar_mapas.py           genera y registra los recursos
    python tools/generar_mapas.py --check   solo construye y valida la geometría, sin escribir

No compila GML ni sustituye abrir el proyecto en GameMaker.
"""
import copy, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mapas import barricadas  # noqa: E402
from mapas import p5, direccion, p4, p3, p1, sotano, decoracion, amueblar, interior, paredes  # noqa: E402
from mapas import escasez  # noqa: E402  (v1.1: municion y curacion escasas)
from mapas import decorado  # noqa: E402  (v1.1: decoracion sala por sala para la entrega)
from mapas.noche import NOCHE  # noqa: E402
from mapas import vegetacion  # noqa: E402  (0.86)
from mapas.paredes import PARED as PARED_INDICE  # noqa: E402
from generar_decoracion import INDICE as DECO_INDICE, CAPA as DECO_CAPA  # noqa: E402
import pantalla  # noqa: E402

# Orden de la campaña (de arriba abajo): el validador acumula las llaves en este orden.
PISOS = p5.PISOS + direccion.PISOS + p4.PISOS + p3.PISOS + p1.PISOS + sotano.PISOS
T = 16  # px por baldosa
# Fuentes de luz fijas (ver tlc_luz_fuente): iluminan la oscuridad y tiñen la escena con su color.
# v1.1 (fase 4): tinte por defecto (verde azulado de la 0.86); cada piso puede tener el suyo.
TINTE_BASE = (196, 228, 214)
LUCES = {'calida', 'pantalla', 'fuego', 'baliza', 'faro', 'intermitente', 'relampago', 'emergencia',
         'piloto', 'aplique', 'led', 'sensor'}   # v1.1: piloto rojo de emergencia (con batería: sigue encendido en los apagones)


def rd(path):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', path.read_text(encoding='utf-8')))


# ---------------------------------------------------------------------------
# Geometría
# ---------------------------------------------------------------------------
def construir(piso):
    """Devuelve la rejilla: '#' muro, '.' suelo, 'S' muro secreto, 'B' bloque macizo."""
    w, h = piso['w'], piso['h']
    g = [['#'] * w for _ in range(h)]

    def tallar(rect, ch='.'):
        x, y, rw, rh = rect
        for yy in range(y, y + rh):
            for xx in range(x, x + rw):
                assert 0 < xx < w - 1 and 0 < yy < h - 1, f"{piso['room']}: rect fuera de la room {rect}"
                g[yy][xx] = ch

    for zona in piso['zonas']:
        tallar(zona[2])
    for v in piso['vanos']:
        tallar(v)
    for zona, x, fila, _tipo, _llave in piso['puertas']:
        tallar((x, fila, 2, 1))
    for zona, x, y, _tipo, _llave in piso.get('puertas_v', []):
        tallar((x, y, 1, 2))   # v1.1: puerta en un muro vertical (1 x 2 baldosas)
    for rect, _clave in piso['muros_secretos']:
        tallar(rect, 'S')
    for b in piso['bloques']:
        x, y, rw, rh = b[2]
        for yy in range(y, y + rh):
            for xx in range(x, x + rw):
                assert g[yy][xx] == '#', f"{piso['room']}: bloque {b[0]} pisa suelo"
                g[yy][xx] = 'B'
    if piso.get('contorno'):
        # v1.1: solo es muro lo que toca el suelo (tambien en diagonal); lo demas, vacio negro (' '). Asi el
        # contorno escalonado del edificio sigue a las salas, como en el plano del usuario.
        for yy in range(h):
            for xx in range(w):
                if g[yy][xx] == '#' and not any(0 <= yy + dy < h and 0 <= xx + dx < w and g[yy + dy][xx + dx] in '.SB'
                                                for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                    g[yy][xx] = ' '
    return g


def _amueblar_todos():
    """0.78: añade los muebles de pared de tools/mapas/amueblar.py a cada piso (una sola vez, al importar)."""
    # Objetos que scr_tlc_fase2 coloca en estas rooms (expedientes y llaves): no se tapan.
    f2 = (WORK / 'scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text(encoding='utf-8')
    for piso in PISOS:
        if piso.get('a_mano') and not piso.get('_amueblado'):
            # v1.1: los pisos fieles al plano se amueblan a mano; solo pasan los objetos a su version adaptada.
            piso['muebles'] = [_adaptado(m) for m in piso['muebles']]
            piso['_amueblado'] = True
        if not piso.get('_amueblado'):
            r = piso['room']
            extra = [(int(a), int(b)) for a, b in re.findall(rf'\["{r}", (\d+), (\d+), "', f2)]
            extra += [(int(a), int(b)) for _k, a, b in re.findall(rf'\["{r}", "(llave_\w+)", (\d+), (\d+)', f2)]
            # 0.81: puntos de llegada desde otras rooms (salidas que apuntan a esta): tampoco se tapan.
            extra += [(e[8], e[9]) for p2 in PISOS for e in p2['elementos']
                      if len(e) > 9 and e[7] == r and isinstance(e[8], int) and isinstance(e[9], int)]
            piso['muebles'] = list(piso['muebles']) + amueblar.amueblar(piso, construir(piso), extra)
            # 0.79: islas de muebles en el interior de cada sala (puestos, esperas, racks, camillas...).
            piso['muebles'] = piso['muebles'] + interior.interior(piso, construir(piso), extra)
            piso['muebles'] = [_adaptado(m) for m in piso['muebles']]
            piso['_amueblado'] = True
    # v1.1 (entrega): decoracion sala por sala (tools/mapas/decorado.py), despues del amueblado propio.
    for piso in PISOS:
        if not piso.get('_decorado'):
            piso['muebles'] = list(piso['muebles']) + [_adaptado(m) for m in decorado.muebles(piso['room'])]
            piso['_decorado'] = True
    # v1.1: barricadas (tools/mapas/barricadas.py): muebles sólidos; en el parqueadero, barreras de hormigón.
    for piso in PISOS:
        if piso.get('_barricadas'):
            continue
        tipo = 'barricada_hormigon' if piso['room'] == 'rm_sotano' else 'barricada'
        piso['muebles'] = list(piso['muebles']) + [(x, y, w, h, tipo, True)
                                                   for (x, y, w, h, *_m) in barricadas.BARRICADAS.get(piso['room'], [])]
        piso['_barricadas'] = True


# 0.80: objetos sueltos que pasan a su versión adaptada de las láminas del usuario (misma huella y solidez).
ADAPTADOS = {'barril': 'ref_barril_oxido', 'bolsas_basura': 'ref_bolsa_negra', 'neumatico': 'ref_neumatico',
             'palet': 'ref_palet', 'caja_madera': 'ref_caja_madera', 'cubo_basura': 'ref_cubo_metal',
             'contenedor_basura': 'ref_contenedor_verde',
             # 0.81: también los objetos de la 0.79 (sillas, papeleras, lámparas, sillones, electrodomésticos...)
             'papelera': 'ref_papelera', 'lampara_pie': 'ref_lampara', 'mesa_centro': 'ref_mesa_cristal',
             'nevera_mini': 'ref_nevera', 'cafetera': 'ref_cafetera2', 'impresora': 'ref_fax', 'tv': 'ref_monitor_grande',
             'maquina_escribir': 'ref_maquina_escribir', 'maceta_grande': 'ref_planta', 'tubo_especimen': 'ref_tubo_vidrio2'}
VARIANTES = {'silla_oficina': ['ref_silla_giratoria', 'ref_silla_giratoria2', 'ref_silla_espalda', 'ref_silla_azul'],
             'sillon_club': ['ref_sillon_negro', 'ref_sillon_verde']}


def _adaptado(m):
    x, y, w, h, tipo, solido = m
    if tipo == 'planta' and w == 1 and h == 1:
        return (x, y, w, h, 'ref_planta' if (x + y) % 3 else 'ref_planta_peq', solido)
    if tipo == 'agua' and w == 1 and h == 1:
        return (x, y, w, h, 'ref_fuente_agua', solido)
    if tipo in VARIANTES:
        v = VARIANTES[tipo]
        return (x, y, w, h, v[(x * 3 + y * 5) % len(v)], solido)
    return (x, y, w, h, ADAPTADOS.get(tipo, tipo), solido)


def fusionar(g, chars):
    """Une baldosas en rectángulos: tramos horizontales que luego crecen hacia abajo."""
    h, w = len(g), len(g[0])
    usado = [[False] * w for _ in range(h)]
    rects = []
    for y in range(h):
        x = 0
        while x < w:
            if g[y][x] in chars and not usado[y][x]:
                x2 = x
                while x2 + 1 < w and g[y][x2 + 1] in chars and not usado[y][x2 + 1]:
                    x2 += 1
                y2 = y
                while y2 + 1 < h and all(g[y2 + 1][k] in chars and not usado[y2 + 1][k] for k in range(x, x2 + 1)):
                    y2 += 1
                for yy in range(y, y2 + 1):
                    for xx in range(x, x2 + 1):
                        usado[yy][xx] = True
                rects.append((x, y, x2 - x + 1, y2 - y + 1))
                x = x2 + 1
            else:
                x += 1
    return rects


def ocupacion(piso, g):
    """Rejilla de colisión del validador: True = bloqueado (muros y muebles sólidos)."""
    h, w = piso['h'], piso['w']
    sol = [[g[y][x] != '.' for x in range(w)] for y in range(h)]
    for (x, y, mw, mh, _t, solido) in piso['muebles']:
        if solido:
            for yy in range(y, y + mh):
                for xx in range(x, x + mw):
                    sol[yy][xx] = True
    return sol


def preview(piso, g):
    filas = [''.join(r) for r in g]
    filas = [list(f) for f in filas]
    for (x, y, mw, mh, _t, solido) in piso['muebles']:
        for yy in range(y, y + mh):
            for xx in range(x, x + mw):
                if filas[yy][xx] == '.':
                    filas[yy][xx] = 'm' if solido else ','
    for zona, x, fila, tipo, _ in piso['puertas']:
        c = {'normal': 'D', 'electronica': 'E', 'llave': 'K'}[tipo]
        filas[fila][x] = filas[fila][x + 1] = c
    for zona, x, y, tipo, _ in piso.get('puertas_v', []):
        filas[y][x] = filas[y + 1][x] = {'normal': 'D', 'electronica': 'E', 'llave': 'K'}[tipo]
    for e in piso['elementos']:
        tx, ty = e[2] // T, e[3] // T
        filas[ty][tx] = {'salida': '>', 'pickup': '*', 'nota': 'n', 'escondite': 'H', 'guardar': 'G',
                         'baul': 'U', 'pared_secreta': '?', 'sofa': 's', 'monumento': 'M', 'encuentro': 'L', 'auto': 'C'}.get(e[1], '@')
    for en in piso['enemigos']:
        filas[en[2] // T][en[1] // T] = 'Z'
    ix, iy = piso['inicio']
    filas[iy // T][ix // T] = 'A'
    return '\n'.join(''.join(f) for f in filas)


_amueblar_todos()


# ---------------------------------------------------------------------------
# Salida GML
# ---------------------------------------------------------------------------
def gml(v):
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, (int, float)):
        return str(int(v)) if float(v).is_integer() else repr(v)
    if isinstance(v, str):
        return '"' + v.replace('\\', '\\\\').replace('"', '\\"') + '"'
    if isinstance(v, (list, tuple)):
        return '[' + ','.join(gml(x) for x in v) + ']'
    raise TypeError(v)


def luz(l):
    x, y, radio, tipo = l
    if tipo not in LUCES:
        raise ValueError(f'Tipo de luz desconocido: {tipo}')
    return [x * T + 8, y * T + 8, radio, tipo]


def datos_room(piso, g):
    muros = [tuple(c * T for c in r) for r in fusionar(g, '#B')]
    zonas = [[x * T, y * T, w * T, h * T, zid, nombre, suelo, sec] for zid, nombre, (x, y, w, h), suelo, sec in piso['zonas']]
    bloques = [[x * T, y * T, w * T, h * T, bid, nombre, tipo] for bid, nombre, (x, y, w, h), tipo in piso['bloques']]
    secretos = [[x * T, y * T, w * T, h * T, clave] for (x, y, w, h), clave in piso['muros_secretos']]
    muebles = [[x * T, y * T, w * T, h * T, tipo, solido] for (x, y, w, h, tipo, solido) in piso['muebles']]
    puertas, rotulos = [], []
    for zona, x, fila, tipo, llave in piso['puertas']:
        # Origen del sprite 32x56 en (0,0): la caja de colisión cubre la abertura de 2 baldosas.
        puertas.append([x * T, fila * T - 24, tipo, llave, zona])
        # Los nombres y números de sala solo se ven en el plano (M). En el escenario, las puertas con llave
        # llevan grabado su símbolo en el muro, como las cerraduras de la comisaría de RE2.
        if tipo == 'llave' and llave != 'atrancada':   # v1.1: las atrancadas no llevan simbolo
            simbolo = {'llave_punto_coma': ';', 'llave_bloque': '{ }', 'llave_numeral': '#'}.get(llave, 'o-')
            rotulos.append([x * T + 36, fila * T + 3, simbolo])
    for zona, x, y, tipo, llave in piso.get('puertas_v', []):
        # v1.1: puerta en muro vertical: origen arriba del hueco; sexto campo = 1 (scr_tlc_mapa).
        puertas.append([x * T, y * T, tipo, llave, zona, 1])
        if tipo == 'llave' and llave != 'atrancada':
            simbolo = {'llave_punto_coma': ';', 'llave_bloque': '{ }', 'llave_numeral': '#'}.get(llave, 'o-')
            rotulos.append([x * T - 2, y * T - 14, simbolo])
    elementos = []
    for e in piso['elementos']:
        e = escasez.elemento(e)
        if e is None:
            continue   # v1.1: MP5 y AK fuera de la campana
        e = list(e) + [''] * (12 - len(e))
        clave, tipo, x, y, etiqueta = e[:5]
        item = e[5] or ''
        n = e[6] if e[6] != '' else 1
        dest = e[7] or ''
        dx = e[8] if e[8] != '' else 0
        dy = e[9] if e[9] != '' else 0
        req = e[10] or ''
        atajo = e[11] or ''   # al usar la salida se activa este atajo (se abre desde este lado)
        elementos.append([clave, tipo, x, y, etiqueta, item, n, dest, dx, dy, req, atajo])
    # Decoracion (spr_tlc_deco) y brillo de equipos: ver tools/mapas/decoracion.py.
    deco, luces_auto = decoracion.generar(piso, ocupacion(piso, g), DECO_INDICE, DECO_CAPA)
    if piso.get('sin_energia'):
        luces_auto = []   # v1.1 (fase 4): sin energia no brillan pantallas ni servidores
    if piso['segura'] and not any(l[3] == 'calida' for l in piso.get('luces', [])):
        # v1.1: la sala segura tiene una lámpara cálida en el centro (contraste con el verde frío del piso).
        luces_auto = list(luces_auto) + [(piso['w'] // 2, piso['h'] // 2 - 1, 150, 'calida')]
    marca = piso.get('marca_padre', (0, 0))
    return {
        'w': piso['w'] * T, 'h': piso['h'] * T, 'piso': piso['piso'], 'nombre': piso['nombre'],
        'oscuridad': piso['oscuridad'], 'segura': piso['segura'],
        # v1.1 (fase 4): paleta del piso (multiplica el escenario en obj_tlc_luz).
        'tinte': list(piso.get('tinte', TINTE_BASE)),
        # v1.1: zonas que no son habitaciones aunque no sean pasillo (la plaza de los ascensores): sin vista de sala.
        'abiertas': list(piso.get('abiertas', [])), 'lentos': piso.get('lentos', 1), 'padre': piso['padre'],
        # v1.1 (parqueadero): plazas pintadas y numeradas [x, y, w, h, sentido, primer numero, paso] y donde espera Leo.
        'plazas': [[x * T, y * T, w * T, h * T, s, n0, paso] for (x, y, w, h, s, n0, paso) in piso.get('plazas', [])],
        'leo': list(piso.get('leo', (0, 0))),
        # v1.1: puertas con presion (zonas): mientras se hackean, un infectado se acerca por el pasillo.
        'presion': list(piso.get('presion', [])), 'mx': marca[0], 'my': marca[1],
        'zonas': zonas, 'bloques': bloques, 'muros': [list(m) for m in muros], 'secretos': secretos, 'muebles': muebles,
        'puertas': puertas, 'rotulos': rotulos, 'elementos': elementos,
        'objetos': [list(escasez.objeto(o)) for o in piso['objetos']], 'enemigos': [list(en) for en in piso['enemigos']],
        # 0.84: infectados que aparecen al avanzar la noche (tools/mapas/noche.py)
        'enemigos_tarde': [list(en) for en in NOCHE.get(piso['room'], [])],
        'parpadeo': list(piso.get('parpadeo', [])),
        'luces': [luz(l) for l in list(piso.get('luces', [])) + luces_auto],
        'deco': deco,
        # 0.79: decoracion de pared (spr_tlc_pared), sobre la cara de los muros.
        # v1.1: los pisos fieles al plano traen su propia decoracion de pared ('pared_fija', en px).
        'pared': [[x, y, PARED_INDICE.index(n)] for x, y, n in (piso['pared_fija'] if 'pared_fija' in piso
                                                                   else paredes.paredes(piso, g))
                                                    + decorado.paredes(piso['room'])],
        # 0.86: cara frontal de los muros (vista 3/4) y vegetación sobre el suelo (tools/mapas/vegetacion.py).
        'caras': vegetacion.caras(piso, g),
        'veg': vegetacion.vegetacion(piso, g),
    }


def escribir_gml(todos):
    lineas = ['// GENERADO por tools/generar_mapas.py a partir de tools/mapas/*.py. No editar a mano.',
              '// Unidades en px. Ver docs/TECNICO_v1_1.md.',
              'function tlc_mapa_salas() {', '    return ' + gml([p['room'] for p in PISOS]) + ';', '}',
              '/// Todas las salas secretas del mapa (el contador del juego se calcula con esta lista).',
              'function tlc_mapa_secretos_lista() {', '    return ' + gml([z[4] for p in PISOS for z in p['zonas'] if z[4]]) + ';', '}',
              'function tlc_mapa_datos(_nombre) {', '    switch(_nombre) {']
    for room, d in todos.items():
        campos = ',\n            '.join(f'{k}:{gml(v)}' for k, v in d.items())
        lineas.append(f'        case "{room}": return {{\n            {campos}\n        }};')
    lineas += ['    }', '    return undefined;', '}', '']
    carpeta = WORK / 'scripts' / 'scr_tlc_mapa_datos'
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / 'scr_tlc_mapa_datos.gml').write_text('\n'.join(lineas), encoding='utf-8', newline='\n')
    registrar_script('scr_tlc_mapa_datos')


# ---------------------------------------------------------------------------
# Recursos GameMaker
# ---------------------------------------------------------------------------
def registrar_script(nombre):
    carpeta = WORK / 'scripts' / nombre
    carpeta.mkdir(parents=True, exist_ok=True)
    yy = carpeta / (nombre + '.yy')
    if not yy.exists():
        plantilla = rd(WORK / 'scripts/scr_tlc_lobby/scr_tlc_lobby.yy')
        plantilla['%Name'] = plantilla['name'] = nombre
        yy.write_text(json.dumps(plantilla, indent=2) + '\n', encoding='utf-8', newline='\n')
    registrar_recurso(nombre, f'scripts/{nombre}/{nombre}.yy')


def registrar_recurso(nombre, ruta, sala=False):
    yyp = WORK / 'TheLastCompiler2D.yyp'
    texto = yyp.read_text(encoding='utf-8')
    proyecto = rd(yyp)
    cambiado = False
    if nombre not in [r['id']['name'] for r in proyecto['resources']]:
        proyecto['resources'].append({'id': {'name': nombre, 'path': ruta}})
        cambiado = True
    if sala and nombre not in [r['roomId']['name'] for r in proyecto['RoomOrderNodes']]:
        nodos = proyecto['RoomOrderNodes']
        idx = next((i for i, r in enumerate(nodos) if r['roomId']['name'] == 'rm_revision_alan'), len(nodos))
        nodos.insert(idx, {'roomId': {'name': nombre, 'path': ruta}})
        cambiado = True
    if cambiado:
        # Conserva el final de archivo del .yyp original (GameMaker no añade salto de línea).
        fin = '\n' if texto.endswith('\n') else ''
        yyp.write_text(json.dumps(proyecto, indent=2, ensure_ascii=False) + fin, encoding='utf-8', newline='\n')
    return cambiado


def instancia(nombre, objeto, x, y):
    return {'$GMRInstance': 'v4', '%Name': nombre, 'colour': 4294967295, 'frozen': False, 'hasCreationCode': False,
            'ignore': False, 'imageIndex': 0, 'imageSpeed': 1.0, 'inheritCode': False, 'inheritedItemId': None,
            'inheritItemSettings': False, 'isDnd': False, 'name': nombre,
            'objectId': {'name': objeto, 'path': f'objects/{objeto}/{objeto}.yy'}, 'properties': [],
            'resourceType': 'GMRInstance', 'resourceVersion': '2.0', 'rotation': 0.0, 'scaleX': 1.0, 'scaleY': 1.0,
            'x': x, 'y': y}


def escribir_room(piso):
    room = piso['room']
    # v1.1: plantilla propia (antes se copiaba rm_mantenimiento, una de las 21 rooms antiguas que se quitaron).
    d = rd(Path(__file__).resolve().parent / 'mapas' / 'plantilla_room.json')
    d['%Name'] = d['name'] = room
    d['roomSettings']['Width'] = piso['w'] * T
    d['roomSettings']['Height'] = piso['h'] * T
    pantalla.vistas_juego(d)   # v1.1: ventana de 1152 x 648 con vista de 384 x 216 (como la v2)
    base = 'inst_' + room + '_'
    ins = [instancia(base + '000', 'obj_gestor_partida', 8, 8),
           instancia(base + '001', 'obj_alan', piso['inicio'][0], piso['inicio'][1]),
           instancia(base + '002', 'obj_tlc_luz', 0, 0)]
    amb = [instancia(base + '003', 'obj_sector_ambiente', 0, 0)]
    capas = []
    for capa in d['layers']:
        if capa['resourceType'] == 'GMRTileLayer':
            continue  # El suelo se dibuja por código; evita una capa de tiles con otro tamaño.
        capa = copy.deepcopy(capa)
        if capa['resourceType'] == 'GMRInstanceLayer':
            capa['instances'] = ins if capa['name'] == 'Instances' else amb
        capas.append(capa)
    # v1.1: GameMaker vuelve a numerar la profundidad de las capas por su orden en la lista cuando
    # "userdefinedDepth" es false (lo hizo al recargar: el fondo opaco quedó encima del suelo). Se escriben
    # ordenadas de delante a atrás (Instances 0, Ambiente 50, Background 300) y con la profundidad fijada.
    capas.sort(key=lambda c: c['depth'])
    for capa in capas:
        capa['userdefinedDepth'] = True
    d['layers'] = capas
    d['instanceCreationOrder'] = [{'name': i['name'], 'path': f'rooms/{room}/{room}.yy'} for i in ins + amb]
    carpeta = WORK / 'rooms' / room
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / (room + '.yy')).write_text(json.dumps(d, indent=2) + '\n', encoding='utf-8', newline='\n')
    registrar_recurso(room, f'rooms/{room}/{room}.yy', sala=True)


def main():
    solo_comprobar = '--check' in sys.argv
    todos = {}
    for piso in PISOS:
        g = construir(piso)
        todos[piso['room']] = datos_room(piso, g)
        if not solo_comprobar:
            (RAIZ / 'tools/mapas' / f"preview_{piso['room']}.txt").write_text(preview(piso, g) + '\n', encoding='utf-8')
            escribir_room(piso)
    if not solo_comprobar:
        escribir_gml(todos)
        registrar_script('scr_tlc_mapa')
    resumen = {r: {'muros': len(d['muros']), 'muebles': len(d['muebles']), 'zonas': len(d['zonas']),
                   'puertas': len(d['puertas']), 'elementos': len(d['elementos'])} for r, d in todos.items()}
    print(json.dumps({'generado': not solo_comprobar, 'rooms': resumen}, indent=2))


if __name__ == '__main__':
    main()
