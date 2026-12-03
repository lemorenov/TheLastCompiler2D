"""Validador estático de los mapas «La Torre» (BFS por baldosas). NO es GameMaker.

Comprueba:
- la progresión de llaves;
- que todo sea alcanzable;
- que muebles y objetos no tapen puertas;
- que las salas seguras no tengan enemigos;
- que las salidas tengan una llegada válida.
"""
import json, sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generar_mapas as gen  # noqa: E402
from mapas.noche import NOCHE  # noqa: E402  (0.84)

T = gen.T
PASILLOS = ('PN', 'PS', 'TO', 'TE')
# Llaves que se obtienen en pisos aún no rediseñados (M2/M3): sus salas pueden quedar cerradas en M1.
LLAVES_FUTURAS = {'llave_punto_coma', 'llave_bloque'}
SALAS_ANTIGUAS = {'rm_escaleras', 'rm_laboratorio', 'rm_direccion', 'rm_parqueadero'}  # destinos fuera del mapa nuevo (transición)
# Objetos de progresión que se recogen como «llave» (banderas en global.llaves).
def es_llave(item):
    return item.startswith('llave_') or item.startswith('modulo_') or item in ('tarjeta_p3', 'fusible_p2', 'pase_recepcion')
LLAVES_GLOBALES = set()   # se acumulan piso a piso, en el orden de la campaña
REQUISITOS = []           # (room, salida, llave): se comprueban al terminar todos los pisos
import re  # noqa: E402
# Llaves que coloca scr_tlc_fase2 en rooms del mapa nuevo: {room: [(llave, x, y)]}
_F2 = (gen.WORK / 'scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text(encoding='utf-8')
F2_LLAVES = {}
for _r, _k, _x, _y in re.findall(r'\["(rm_\w+)", "(llave_\w+)", (\d+), (\d+)', _F2):
    F2_LLAVES.setdefault(_r, []).append((_k, int(_x), int(_y)))
errores, pruebas = [], []


def check(ok, msg):
    if not ok:
        errores.append(msg)


def libre(sol, tx, ty):
    return 0 <= ty < len(sol) and 0 <= tx < len(sol[0]) and not sol[ty][tx]


def bfs(piso, sol, inicio, llaves, secretos_abiertos):
    """Puertas: normal y electrónica (hackeo) se pueden cruzar; las de llave, solo con la llave."""
    bloqueo = {}
    for zona, x, fila, tipo, llave in piso['puertas']:
        if tipo == 'llave' and llave not in llaves:
            bloqueo[(x, fila)] = bloqueo[(x + 1, fila)] = True
    for zona, x, y, tipo, llave in piso.get('puertas_v', []):
        if tipo == 'llave' and llave not in llaves:
            bloqueo[(x, y)] = bloqueo[(x, y + 1)] = True
    abiertos = set()
    for (x, y, w, h), clave in piso['muros_secretos']:
        if clave in secretos_abiertos:
            abiertos |= {(xx, yy) for yy in range(y, y + h) for xx in range(x, x + w)}
    vistos, cola = {inicio}, deque([inicio])
    while cola:
        cx, cy = cola.popleft()
        for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
            if (nx, ny) in vistos or (nx, ny) in bloqueo:
                continue
            if libre(sol, nx, ny) or (nx, ny) in abiertos:
                vistos.add((nx, ny))
                cola.append((nx, ny))
    return vistos


def zona_de(piso, tx, ty):
    for zid, _n, (x, y, w, h), _s, sec in piso['zonas']:
        if x <= tx < x + w and y <= ty < y + h:
            return zid, sec
    return None, ''


def validar(piso):
    room = piso['room']
    g = gen.construir(piso)
    sol = gen.ocupacion(piso, g)
    # Objetos sólidos con sprite propio (cajas de colisión de sus sprites, en px relativos al origen).
    cajas = {'obj_cajon_llave': (-28, -13, -45, -2), 'obj_escritorio_alan': (-30, 29, -41, -2)}
    for o in piso['objetos']:
        if o[0] in cajas:
            l, r, t, b = cajas[o[0]]
            for ty in range((o[2] + t) // T, (o[2] + b) // T + 1):
                for tx in range((o[1] + l) // T, (o[1] + r) // T + 1):
                    sol[ty][tx] = True
    ix, iy = piso['inicio'][0] // T, piso['inicio'][1] // T
    check(libre(sol, ix, iy), f'{room}: inicio de Alan bloqueado')

    # Muebles dentro de una zona tallada y sin pisar muros.
    for (x, y, w, h, tipo, solido) in piso['muebles']:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                check(g[yy][xx] == '.', f'{room}: mueble {tipo} en ({xx},{yy}) pisa muro o puerta')

    # Las puertas tienen suelo libre a ambos lados.
    for zona, x, fila, tipo, llave in piso['puertas']:
        for xx in (x, x + 1):
            check(libre(sol, xx, fila - 1) and libre(sol, xx, fila + 1),
                  f'{room}: puerta {zona} en ({x},{fila}) obstruida por un mueble o muro')

    # v1.1: puertas en muros verticales (planos fieles): suelo libre a izquierda y derecha.
    for zona, x, y, tipo, llave in piso.get('puertas_v', []):
        for yy in (y, y + 1):
            check(libre(sol, x - 1, yy) and libre(sol, x + 1, yy),
                  f'{room}: puerta vertical {zona} en ({x},{y}) obstruida por un mueble o muro')
    # Progresión: las llaves que se obtienen en el piso abren las puertas correspondientes.
    llaves = set()
    cajones = [o for o in piso['objetos'] if o[0] == 'obj_cajon_llave']
    obtenibles = {o[3] if len(o) > 3 else 'llave_archivo' for o in cajones} & {'llave_archivo'}
    secretos = {e[0] for e in piso['elementos'] if e[1] == 'pared_secreta'}
    # Llaves del piso: se recogen las alcanzables y se vuelve a explorar hasta que no cambie nada.
    llaves = set(LLAVES_GLOBALES) | obtenibles
    while True:
        alcance = bfs(piso, sol, (ix, iy), llaves, set())
        nuevas = {e[5] for e in piso['elementos'] if len(e) > 5 and e[1] == 'pickup' and es_llave(e[5])
                  and (e[2] // T, e[3] // T) in alcance} - llaves
        nuevas |= {k for k, x, y in F2_LLAVES.get(room, []) if (x // T, y // T) in alcance} - llaves
        # El monumento del atrio se activa con los tres módulos de núcleo.
        if {'modulo_red', 'modulo_datos', 'modulo_logica'} <= llaves and any(
                e[1] == 'monumento' and (e[2] // T, e[3] // T) in alcance for e in piso['elementos']):
            nuevas |= {'monumento_activado'} - llaves
        # v1.1 (Piso 2): el cuadro electrico, con el fusible, da energia a la sala de servidores.
        if 'fusible_p2' in llaves and any(e[1] == 'cuadro' and (e[2] // T, e[3] // T) in alcance for e in piso['elementos']):
            nuevas |= {'energia_servidores'} - llaves
        if not nuevas:
            break
        llaves |= nuevas
    obtenibles = llaves
    for o in cajones:
        # El cajón se usa desde abajo (bbox_bottom + 3), en la vertical de su caja.
        contenido = o[3] if len(o) > 3 else 'llave_archivo'
        # Primera baldosa libre bajo la caja (bbox_bottom = y-2); Alan interactúa a <=24 px de y+1.
        check(((o[1] - 20) // T, (o[2] + 1) // T + 1) in alcance, f'{room}: el cajón ({contenido}) no se puede usar desde abajo')
    contenidos = [o[3] for o in cajones if len(o) > 3]
    check(len(contenidos) == len(set(contenidos)), f'{room}: contenido de cajón repetido')
    total = bfs(piso, sol, (ix, iy), llaves, secretos)
    if not piso.get('retirado'):   # v1.1: las llaves de un piso que ya no se visita no cuentan
        LLAVES_GLOBALES.update(llaves)

    # Cada zona no secreta se alcanza, salvo las que dependen de llaves de pisos futuros.
    # v1.1 (fase 4): las salas atrancadas ('atrancada') no se abren nunca: como las de llaves futuras.
    futuras = {p[0] for p in list(piso['puertas']) + list(piso.get('puertas_v', []))
               if p[3] == 'llave' and p[4] in LLAVES_FUTURAS | {'atrancada'}}
    for zid, nombre, (x, y, w, h), _s, sec in piso['zonas']:
        celdas = {(xx, yy) for yy in range(y, y + h) for xx in range(x, x + w)}
        if sec:
            check(not (celdas & alcance), f'{room}: la sala secreta {zid} es accesible sin descubrirla')
            check(bool(celdas & total), f'{room}: la sala secreta {zid} es inaccesible incluso tras descubrirla')
        elif zid in futuras:
            pruebas.append(f'{room}: {zid} queda cerrada hasta conseguir su llave en un piso posterior')
        else:
            check(bool(celdas & alcance), f'{room}: la zona {zid} ({nombre}) no es alcanzable')

    # Elementos: sobre suelo libre y alcanzables (con secretos abiertos si están dentro de uno).
    for e in piso['elementos']:
        clave, tipo, x, y = e[:4]
        tx, ty = x // T, y // T
        check(libre(sol, tx, ty), f'{room}: elemento {clave} sobre muro o mueble ({tx},{ty})')
        zid, sec = zona_de(piso, tx, ty)
        if zid in futuras:
            continue
        if tipo == 'pared_secreta':
            check((tx, ty) in alcance, f'{room}: la pista del secreto {clave} no es alcanzable')
        else:
            check((tx, ty) in (total if sec else alcance), f'{room}: elemento {clave} inalcanzable')
        if tipo == 'salida' and not piso.get('retirado'):   # v1.1: el P2 antiguo ya no se visita
            destino = e[7]
            req = e[10] if len(e) > 10 else ''
            if req and not req.startswith('atajo_'):
                REQUISITOS.append((room, clave, req))
            check(destino in [p['room'] for p in gen.PISOS] or destino in SALAS_ANTIGUAS,
                  f'{room}: salida {clave} hacia sala desconocida {destino}')
            otro = next((p for p in gen.PISOS if p['room'] == destino), None)
            if otro:
                osol = gen.ocupacion(otro, gen.construir(otro))
                check(libre(osol, e[8] // T, e[9] // T), f'{room}: la llegada de {clave} a {destino} está bloqueada')

    # Enemigos: sobre suelo libre, con la patrulla en el mismo componente, y nunca en salas seguras.
    check(not (piso['segura'] and piso['enemigos']), f'{room}: una sala segura no puede tener enemigos')
    if piso['segura']:
        check(any(e[1] == 'guardar' for e in piso['elementos']), f'{room}: la sala segura no tiene portátil de guardado')
    for clave, x, y, px_, py_ in piso['enemigos']:
        a, b = (x // T, y // T), (px_ // T, py_ // T)
        check(libre(sol, *a) and libre(sol, *b), f'{room}: enemigo {clave} empieza o patrulla dentro de un sólido')
        if libre(sol, *a) and libre(sol, *b):
            check(b in bfs(piso, sol, a, llaves, set()), f'{room}: la patrulla de {clave} no está conectada')

    # 0.84: infectados de la noche: en suelo libre, patrulla conectada, nunca en salas seguras ni cerca de llegadas.
    tarde = NOCHE.get(room, [])
    check(not (piso['segura'] and tarde), f'{room}: una sala segura no puede tener infectados de la noche')
    llegadas = [(e[8], e[9]) for p2 in gen.PISOS for e in p2['elementos'] if len(e) > 9 and e[7] == room and isinstance(e[8], int)]
    for clave, x, y, px_, py_, etapa in tarde:
        a, b = (x // T, y // T), (px_ // T, py_ // T)
        check(2 <= etapa <= 6, f'{room}: etapa {etapa} de {clave} fuera de rango')
        check(libre(sol, *a) and libre(sol, *b), f'{room}: {clave} empieza o patrulla dentro de un sólido')
        if libre(sol, *a) and libre(sol, *b):
            check(b in bfs(piso, sol, a, llaves, set()), f'{room}: la patrulla de {clave} no está conectada')
        for lx, ly in llegadas + [piso['inicio']]:
            cerca = min(abs(lx - x) + abs(ly - y), abs(lx - px_) + abs(ly - py_))
            check(cerca > 160, f'{room}: {clave} patrulla demasiado cerca de una llegada ({lx}, {ly})')
    # Claves únicas.
    claves = [e[0] for e in piso['elementos']] + [en[0] for en in piso['enemigos']] + [en[0] for en in tarde]
    check(len(claves) == len(set(claves)), f'{room}: claves de elementos/enemigos duplicadas')
    pruebas.append(f'{room}: {len(piso["zonas"])} zonas, {len(piso["elementos"])} elementos, {len(piso["enemigos"])} enemigos')


import os  # noqa: E402
_SOLO = [r for r in os.environ.get('MAPA_SOLO', '').split(',') if r]   # para trabajar piso a piso
for piso in gen.PISOS:
    if _SOLO and piso['room'] not in _SOLO:
        for e in piso['elementos']:
            if e[1] == 'pickup' and len(e) > 5 and es_llave(e[5]):
                LLAVES_GLOBALES.add(e[5])
        continue
    validar(piso)
if _SOLO:
    print(json.dumps({'solo': _SOLO, 'errores': errores}, ensure_ascii=False, indent=1))
    sys.exit(1 if errores else 0)

# Objetos que scr_tlc_fase2 coloca en rooms del mapa nuevo (expedientes y llaves reubicados).
import re  # noqa: E402
fase2 = (gen.WORK / 'scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text(encoding='utf-8')
for piso in gen.PISOS:
    room = piso['room']
    externos = [(int(a), int(b), 'expediente') for a, b in re.findall(rf'\["{room}", (\d+), (\d+), "', fase2)]
    externos += [(int(a), int(b), k) for k, a, b in re.findall(rf'\["{room}", "(llave_\w+)", (\d+), (\d+)', fase2)]
    if not externos:
        continue
    g = gen.construir(piso)
    sol = gen.ocupacion(piso, g)
    inicio = (piso['inicio'][0] // T, piso['inicio'][1] // T)
    todo = bfs(piso, sol, inicio, LLAVES_GLOBALES, {e[0] for e in piso['elementos'] if e[1] == 'pared_secreta'})
    for x, y, que in externos:
        check(libre(sol, x // T, y // T) and (x // T, y // T) in todo, f'{room}: {que} de fase 2 en ({x},{y}) bloqueado o inalcanzable')
    pruebas.append(f'{room}: {len(externos)} objetos de fase 2 reubicados y alcanzables')
for _room, _clave, _req in REQUISITOS:
    check(_req in LLAVES_GLOBALES, f'{_room}: la salida {_clave} exige {_req}, que no se consigue en ningún piso')
pruebas.append(f'{len(REQUISITOS)} salidas con requisito, todos obtenibles en la campaña')
# v1.1: toda puerta con llave de un piso en uso se abre con algo que se consigue en un piso en uso.
_activos = [p for p in gen.PISOS if not p.get('retirado')]
_conseguibles = {e[5] for p in _activos for e in p['elementos'] if e[1] == 'pickup' and len(e) > 5}
_conseguibles |= {k for r, ks in F2_LLAVES.items() for k, _x, _y in ks} | {'energia_servidores', 'atrancada'}
for _p in _activos:   # cajones y cajas: sin contenido dan la llave del archivo; si no, 'tipo:objeto:cantidad'
    for _o in _p.get('objetos', []):
        if _o[0] == 'obj_cajon_llave':
            _conseguibles.add(_o[3].split(':')[1] if len(_o) > 3 and ':' in _o[3] else (_o[3] if len(_o) > 3 else 'llave_archivo'))
_pedidas = {(p['room'], d[4]) for p in _activos for d in list(p['puertas']) + list(p.get('puertas_v', [])) if d[3] == 'llave'}
for _r, _k in sorted(_pedidas):
    check(_k in _conseguibles, f'{_r}: una puerta pide {_k}, que no se consigue en ningun piso en uso')
pruebas.append(f'{len(_pedidas)} puertas con llave en pisos en uso, todas con su llave conseguible')
# Las salidas de ida y vuelta entre rooms nuevas coinciden.
salas = {p['room']: p for p in gen.PISOS}
for p in gen.PISOS:
    if p.get('retirado'):
        continue
    for e in p['elementos']:
        if e[1] == 'salida' and e[7] in salas:
            vuelta = [f for f in salas[e[7]]['elementos'] if f[1] == 'salida' and f[7] == p['room']]
            check(bool(vuelta), f"{p['room']}: {e[0]} no tiene salida de vuelta desde {e[7]}")
# Momo: identificadores únicos en todo el mapa nuevo.
momos = [e[0] for p in gen.PISOS for e in p['elementos'] if len(e) > 5 and e[5] == 'momo']
check(len(momos) == len(set(momos)), 'Momo duplicados entre rooms')
check(sorted(momos) == [f'momo_{n:02d}' for n in range(1, 21)], f'Momo: deben estar momo_01 a momo_20 en el mapa ({len(momos)})')
pruebas.append('20 figuras Momo en el mapa v2 (momo_01 a momo_20)')
# v1.1: capas de las rooms generadas ordenadas de delante a atrás y con la profundidad fijada; si no, GameMaker
# las renumera por su orden al recargar y el fondo opaco tapa el suelo dibujado por obj_sector_ambiente.
for p in gen.PISOS:
    _t = (gen.WORK / 'rooms' / p['room'] / (p['room'] + '.yy')).read_text(encoding='utf-8')
    _capas = json.loads(re.sub(r',(\s*[}\]])', r'\1', _t))['layers']
    _prof = [c['depth'] for c in _capas]
    check(_prof == sorted(_prof) and all(c.get('userdefinedDepth') for c in _capas),
          f"{p['room']}: capas fuera de orden o sin profundidad fija {[(c['name'], c['depth']) for c in _capas]}")
    _amb = [c['depth'] for c in _capas if c['name'] == 'Ambiente']
    _fondo = [c['depth'] for c in _capas if c['name'] == 'Background']
    check(bool(_amb) and bool(_fondo) and _amb[0] < _fondo[0], f"{p['room']}: el fondo se dibuja encima del suelo")
pruebas.append(f'{len(gen.PISOS)} rooms generadas con capas en orden (el fondo, detrás del suelo)')
# v1.1: luces de la v2. Pilotos rojos en los pasillos de P2 (sobre suelo libre) y lámpara cálida en cada sala segura.
for p in gen.PISOS:
    _g = gen.construir(p)
    _d = gen.datos_room(p, _g)
    _tipos = [l[3] for l in _d['luces']]
    if p['segura']:
        check('calida' in _tipos, f"{p['room']}: la sala segura no tiene lámpara cálida")
    if p['room'] == 'rm_p2':
        _pil = [l for l in _d['luces'] if l[3] == 'piloto']
        check(len(_pil) >= 8, 'rm_p2: faltan pilotos rojos de emergencia en los pasillos')
        for _l in _pil:
            _tx, _ty = (_l[0] - 8) // gen.T, (_l[1] - 8) // gen.T
            check(zona_de(p, _tx, _ty)[0] in PASILLOS, f'rm_p2: piloto fuera de un pasillo en ({_tx}, {_ty})')
check((gen.WORK / 'sprites/spr_luz/spr_luz.yy').exists(), 'falta spr_luz (tools/generar_ambiente.py)')
# v1.1 (fase 4): sangre solo donde cuenta algo (escenas a mano), P5 sin energia y salas atrancadas vacias.
from mapas import decoracion as _deco  # noqa: E402
_nombre_de = {v: k for k, v in gen.DECO_INDICE.items()}
for p in gen.PISOS:
    _d = gen.datos_room(p, gen.construir(p))
    _sangre = sum(1 for e in _d['deco'] if _nombre_de[e[2]] in _deco.SANGRIENTOS)
    _escenas = sum(1 for e in _deco.ESCENAS.get(p['room'], []) if e[0] in _deco.SANGRIENTOS)
    check(_sangre <= _escenas, f"{p['room']}: {_sangre} manchas de sangre y solo {_escenas} en las escenas")
    check(len(_d['tinte']) == 3, f"{p['room']}: sin paleta")
    if p.get('sin_energia'):
        check(not _d['parpadeo'] and not any(l[3] == 'pantalla' for l in _d['luces']), f"{p['room']}: sin energia pero con luces")
    for zona, x, fila, tipo, llave in p['puertas']:
        if llave != 'atrancada':
            continue
        _z = [z for z in p['zonas'] if z[0] == zona][0]
        zx, zy, zw, zh = _z[2]
        dentro = [e[0] for e in p['elementos'] if zx * gen.T <= e[2] < (zx + zw) * gen.T and zy * gen.T <= e[3] < (zy + zh) * gen.T]
        check(not dentro, f"{p['room']}: objetos dentro de la sala atrancada {zona}: {dentro}")
pruebas.append('fase 4: sangre solo en escenas, paleta por piso, P5 sin energia y salas atrancadas vacias')
pruebas.append('luces v2: pilotos rojos en los pasillos de P2, lámpara cálida en las salas seguras y spr_luz')

print(json.dumps({'tipo': 'Validacion estatica de mapas v2 (BFS por baldosas); no GameMaker',
                  'passed': len(pruebas), 'pruebas': pruebas, 'errores': errores}, ensure_ascii=False, indent=2))
sys.exit(1 if errores else 0)
