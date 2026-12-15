"""v1.1: revisa la decoración de tools/mapas/decorado.py (estático; NO es GameMaker).

Para cada pieza comprueba que:
- cae dentro de la sala que dice y sobre suelo (no muro, puerta ni otro mueble);
- deja una baldosa de margen con notas, objetos, escondites, salidas, enemigos y puntos de llegada;
- deja libre la entrada de las puertas y la ruta de los infectados de la noche;
- la decoración de pared no pisa ventanas, puertas ni otra decoración.
Uso: py -3.13 tools/revisar_decorado.py   (sale con 1 si hay errores)
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generar_mapas as gen  # noqa: E402
from mapas import decorado  # noqa: E402
from mapas.noche import NOCHE  # noqa: E402

T = gen.T
errores = []
F2 = (gen.WORK / 'scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text(encoding='utf-8')


def linea(a, b):
    """Baldosas de la recta entre a y b (patrullas)."""
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return {(round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)) for k in range(n + 1)}


for piso in gen.PISOS:
    room = piso['room']
    if room not in decorado.SALAS:
        continue
    g = gen.construir(piso)
    nuevos = decorado.muebles(room)
    previos = [m for m in piso['muebles'] if m not in [gen._adaptado(n) for n in nuevos]]
    ocupado = {(xx, yy) for (x, y, w, h, *_r) in previos for yy in range(y, y + h) for xx in range(x, x + w)}
    margen = set()

    def rodear(tx, ty, r=1):
        margen.update((tx + dx, ty + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1))

    for e in piso['elementos']:
        rodear(e[2] // T, e[3] // T)
    for o in piso['objetos']:
        rodear(o[1] // T, o[2] // T, 2)
    for _k, x, y, px, py in piso['enemigos']:
        rodear(x // T, y // T)
        rodear(px // T, py // T)
    for _k, x, y, px, py, _e in NOCHE.get(room, []):
        for tx, ty in linea((x // T, y // T), (px // T, py // T)):
            rodear(tx, ty)
    for a, b in re.findall(rf'\["{room}", (\d+), (\d+), "', F2):
        rodear(int(a) // T, int(b) // T)
    for _k, a, b in re.findall(rf'\["{room}", "(llave_\w+)", (\d+), (\d+)', F2):
        rodear(int(a) // T, int(b) // T)
    for p2 in gen.PISOS:
        for e in p2['elementos']:
            if len(e) > 9 and e[7] == room and isinstance(e[8], int):
                rodear(e[8] // T, e[9] // T)
    rodear(piso['inicio'][0] // T, piso['inicio'][1] // T)
    for _z, x, fila, _t, _l in piso['puertas']:
        margen.update((x + dx, fila + dy) for dx in (-1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2))
    for _z, x, y, _t, _l in piso.get('puertas_v', []):
        margen.update((x + dx, y + dy) for dx in (-2, -1, 0, 1, 2) for dy in (-1, 0, 1, 2))
    zonas = {z[0]: z for z in piso['zonas']}
    puestas = set()
    for zid, piezas in decorado.SALAS[room].items():
        if zid not in zonas:
            errores.append(f'{room}: zona {zid} desconocida')
            continue
        zx, zy, zw, zh = zonas[zid][2]
        for p in piezas:
            x, y = p[1], p[2]
            w, h = (decorado.REF[p[0][4:]][:2] if p[0].startswith('ref_') else (p[3], p[4]))
            for yy in range(y, y + h):
                for xx in range(x, x + w):
                    c = (xx, yy)
                    if not (zx <= xx < zx + zw and zy <= yy < zy + zh):
                        errores.append(f'{room}/{zid}: {p[0]} ({x},{y}) se sale de la sala en {c}')
                    elif g[yy][xx] != '.':
                        errores.append(f'{room}/{zid}: {p[0]} ({x},{y}) pisa muro o puerta en {c}')
                    elif c in ocupado or c in puestas:
                        errores.append(f'{room}/{zid}: {p[0]} ({x},{y}) pisa otro mueble en {c}')
                    elif c in margen:
                        errores.append(f'{room}/{zid}: {p[0]} ({x},{y}) demasiado cerca de algo interactivo en {c}')
            puestas.update((xx, yy) for yy in range(y, y + h) for xx in range(x, x + w))
    # Pared: sobre muro, sin puertas cerca y sin repetir sitio con lo que ya había.
    base = piso.get('pared_fija', [])
    sitios = {(x // T, y // T) for x, y, _n in base}
    for x, fila, nombre in decorado.PAREDES.get(room, []):
        if g[fila][x] != '#':
            errores.append(f'{room}: {nombre} de pared en ({x},{fila}) no está sobre un muro')
        if (x, fila) in sitios:
            errores.append(f'{room}: {nombre} de pared en ({x},{fila}) tapa otra decoración de pared')
        for _z, px, pf, _t, _l in piso['puertas']:
            if pf == fila and px - 1 <= x <= px + 2:
                errores.append(f'{room}: {nombre} de pared en ({x},{fila}) junto a una puerta')
        sitios.add((x, fila))

print('\n'.join(errores) if errores else 'Decoración correcta: ' + ', '.join(
    f'{r} {len(decorado.muebles(r))}' for r in decorado.SALAS))
sys.exit(1 if errores else 0)
