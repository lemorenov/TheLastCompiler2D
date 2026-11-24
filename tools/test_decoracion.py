"""0.67: decoracion de las salas (spr_tlc_deco + tools/mapas/decoracion.py). Validacion estatica; no GameMaker."""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402
import generar_decoracion as dec  # noqa: E402
from mapas import decoracion  # noqa: E402

T = 16
errores, pruebas = [], []


def check(ok, msg):
    if not ok:
        errores.append(msg)


def rd(p):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', p.read_text(encoding='utf-8')))


# Sprite: registrado, 48 x 48, un PNG por fotograma del catalogo, y regenerable sin cambios.
yy = gen.WORK / 'sprites' / dec.NOMBRE / (dec.NOMBRE + '.yy')
d = rd(yy)
check(len(d['frames']) == len(dec.CATALOGO), 'el sprite no tiene un fotograma por elemento del catalogo')
check(d['width'] == 48 and d['height'] == 48 and d['sequence']['xorigin'] == 24, 'tamano u origen inesperados')
proyecto = rd(gen.WORK / 'TheLastCompiler2D.yyp')
check(any(r['id']['name'] == dec.NOMBRE for r in proyecto['resources']), 'spr_tlc_deco sin registrar en el .yyp')
from PIL import Image  # noqa: E402
for (nombre, _c, funcion), f in zip(dec.CATALOGO, d['frames']):
    check(f['name'] == dec.uid(dec.NOMBRE, nombre), f'{nombre}: identificador no determinista')
    with Image.open(yy.parent / (f['name'] + '.png')) as guardada:
        check(guardada.convert('RGBA').tobytes() == dec.dibujar(nombre, funcion).tobytes(), f'{nombre}: el PNG no coincide con el generador')
pruebas.append(f'{len(dec.CATALOGO)} fotogramas deterministas y registrados')
check(set(decoracion.ESCALA) == set(dec.INDICE), 'cada fotograma necesita su escala base')

sangre = {dec.INDICE[n] for n in decoracion.SANGRIENTOS}
for piso in gen.PISOS:
    g = gen.construir(piso)
    sol = gen.ocupacion(piso, g)
    datos = gen.datos_room(piso, g)
    deco = datos['deco']
    room = piso['room']
    check(datos == gen.datos_room(piso, g), f'{room}: la decoracion no es determinista')
    elementos = {(e[2] // T, e[3] // T) for e in piso['elementos']}
    for x, y, frame, ang, esc, capa, secreto in deco:
        tx, ty = x // T, y // T
        check(0 <= frame < len(dec.CATALOGO), f'{room}: fotograma {frame} fuera del catalogo')
        check(not sol[ty][tx], f'{room}: decoracion sobre un solido en ({tx},{ty})')
        check((tx, ty) not in elementos, f'{room}: decoracion encima de un objeto interactivo en ({tx},{ty})')
        check(capa == dec.CATALOGO[frame][1] and 0.3 <= esc <= 1.3 and 0 <= ang < 360, f'{room}: datos de decoracion invalidos')
    if piso['segura']:
        check(not any(e[2] in sangre for e in deco), f'{room}: una sala segura no debe tener sangre')
    else:
        # v1.1: los pisos fieles al plano llevan solo las escenas a mano (la decoracion se rehara con objetos nuevos).
        check(len(deco) >= (8 if piso.get('sin_deco_auto') else 25), f'{room}: decoracion escasa ({len(deco)})')
    for zid, _n, (x, y, w, h), _s, _sec in piso['zonas']:
        if (room, zid) in decoracion.SIN_SANGRE:
            check(not any(e[2] in sangre and x <= e[0] // T < x + w and y <= e[1] // T < y + h for e in deco),
                  f'{room}: sangre en la zona {zid}')
    # Lo que cae en una sala secreta solo se dibuja al descubrirla.
    for zid, _n, (x, y, w, h), _s, sec in piso['zonas']:
        if sec:
            dentro = [e for e in deco if x <= e[0] // T < x + w and y <= e[1] // T < y + h]
            check(all(e[6] == sec for e in dentro), f'{room}: decoracion visible en la sala secreta {zid}')
    escenas = len(decoracion.ESCENAS.get(room, []))
    pruebas.append(f'{room}: {len(deco)} decorados ({escenas} de escena), {len(datos["luces"])} luces')

gml = (gen.WORK / 'scripts/scr_tlc_mapa/scr_tlc_mapa.gml').read_text(encoding='utf-8')
check('function tlc_mapa_deco(' in gml and 'tlc_mapa_deco(_d,1,' in gml and 'draw_sprite_ext(spr_tlc_deco' in gml, 'falta el dibujo de la decoracion')
print(json.dumps({'tipo': 'Decoracion 0.67: sprite y colocacion (estatico); no GameMaker', 'passed': len(pruebas),
                  'pruebas': pruebas, 'errores': errores}, indent=2, ensure_ascii=False))
sys.exit(1 if errores else 0)
