"""Planos del mapa v5 (propuesta): docs/planos_v5/PLANO_<nivel>.png y una comprobación de recorrido.

Uso: python tools/vista_plano_v5.py
Es una vista de diseño (no una captura de GameMaker). Comprueba también que las zonas no se pisan, que cada puerta
tiene suelo a ambos lados y que todo el nivel (salvo la sala secreta) se alcanza desde el inicio.
"""
import sys
from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402
from mapas_v5.niveles import NIVELES  # noqa: E402

E = 16
PANEL = 330
SUELO = {'pasillo': (74, 72, 70), 'moqueta_azul': (54, 66, 92), 'moqueta_gris': (78, 78, 82), 'moqueta_roja': (100, 50, 52),
         'madera': (108, 80, 56), 'baldosa': (112, 118, 120), 'vinilo': (84, 98, 92), 'tecnico': (56, 70, 82),
         'hormigon': (90, 88, 82), 'seguridad': (52, 98, 86), 'exterior': (66, 84, 70), 'marmol': (130, 126, 122),
         'rejilla': (58, 66, 74), 'clinico': (120, 134, 138), 'asfalto': (60, 62, 66)}
PUERTA = {'normal': (196, 140, 80), 'electronica': (60, 220, 230), 'llave': (240, 200, 60)}
CLAVES = {'tarjeta_p3': 'tarjeta', 'fusible_p2': 'fusible', 'pase_recepcion': 'pase', 'modulo_red': 'RED',
          'modulo_datos': 'DATOS', 'modulo_logica': 'LOGICA', 'llave_archivo': 'llave archivo',
          'llave_vigilancia': 'llave vigil.', 'llave_numeral': 'llave #', 'llave_hemeroteca': 'llave archivo gral.',
          'llave_cuarentena': 'llave cuarent.', 'llave_punto_coma': 'llave ;', 'llave_bloque': 'llave { }',
          'pistola': 'pistola', 'escopeta': 'escopeta', 'magnum': 'Magnum', 'libro_hackeos': 'Compendio',
          'kit_puenteo': 'kit', 'momo': 'Momo'}


def fuente(n, negrita=False):
    try:
        return ImageFont.truetype('arialbd.ttf' if negrita else 'arial.ttf', n)
    except OSError:
        return ImageFont.load_default()


def comprobar(p):
    g = gen.construir(p)
    errores = []
    celdas = {}
    for z in p['zonas']:
        x, y, w, h = z[2]
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                if (xx, yy) in celdas:
                    errores.append(f"{p['room']}: {z[0]} pisa {celdas[(xx, yy)]} en ({xx},{yy})")
                celdas[(xx, yy)] = z[0]
    for zona, x, fila, tipo, llave in p['puertas']:
        for xx in (x, x + 1):
            if g[fila - 1][xx] != '.' or g[fila + 1][xx] != '.':
                errores.append(f"{p['room']}: puerta de {zona} en ({x},{fila}) sin suelo a ambos lados")
    ix, iy = p['inicio'][0] // 16, p['inicio'][1] // 16
    vistos, cola = {(ix, iy)}, deque([(ix, iy)])
    while cola:
        x, y = cola.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in vistos and g[n[1]][n[0]] == '.':
                vistos.add(n)
                cola.append(n)
    for z in p['zonas']:
        x, y, w, h = z[2]
        dentro = any((xx, yy) in vistos for yy in range(y, y + h) for xx in range(x, x + w))
        if z[4] and dentro:
            errores.append(f"{p['room']}: la secreta {z[0]} se alcanza sin descubrirla")
        if not z[4] and not dentro:
            errores.append(f"{p['room']}: {z[0]} no se alcanza")
    for e in p['elementos']:
        tx, ty = e[2] // 16, e[3] // 16
        if g[ty][tx] != '.':
            errores.append(f"{p['room']}: {e[0]} sobre un muro ({tx},{ty})")
    return g, errores


def plano(p, destino):
    g, errores = comprobar(p)
    w, h = p['w'], p['h']
    im = Image.new('RGB', (w * E + PANEL, h * E), (16, 18, 22))
    d = ImageDraw.Draw(im)
    f, fb, ft, fg = fuente(11), fuente(12, True), fuente(26, True), fuente(15, True)
    for y in range(h):
        for x in range(w):
            if g[y][x] in '#S':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(44, 46, 52))
    for zid, nombre, (x, y, zw, zh), suelo, sec in p['zonas']:
        c = SUELO.get(suelo, (70, 70, 70)) if not sec else (110, 40, 110)
        d.rectangle((x * E, y * E, (x + zw) * E - 1, (y + zh) * E - 1), fill=c)
        for k in range(x, x + zw, 2):   # textura de baldosa
            d.line((k * E, y * E, k * E, (y + zh) * E - 1), fill=tuple(max(0, v - 8) for v in c))
    for bid, nombre, (x, y, bw, bh), tipo in p['bloques']:
        d.rectangle((x * E, y * E, (x + bw) * E - 1, (y + bh) * E - 1), fill=(40, 44, 54), outline=(120, 130, 150))
        for k in range(2):
            ex = x * E + 14 + k * (bw * E // 2)
            d.rectangle((ex, (y + 1) * E, ex + bw * E // 2 - 28, (y + bh) * E - 3), fill=(90, 96, 108), outline=(160, 170, 190))
    for (x, y, mw, mh, tipo, sol) in p['muebles']:
        d.rectangle((x * E + 2, y * E + 2, (x + mw) * E - 3, (y + mh) * E - 3), fill=(26, 28, 30) if sol else None,
                    outline=(150, 140, 120))
    for zona, x, fila, tipo, llave in p['puertas']:
        d.rectangle((x * E, fila * E + 4, (x + 2) * E - 1, fila * E + E - 5), fill=PUERTA[tipo])
        if tipo != 'normal':
            d.text((x * E + 2, fila * E - 12 if fila > 1 else fila * E + 14),
                   (llave.replace('tema_', '') if tipo == 'electronica' else CLAVES.get(llave, llave)) or 'hackeo',
                   fill=PUERTA[tipo], font=f)
    for (x, y, sw, sh), _c in p['muros_secretos']:
        d.rectangle((x * E, y * E, (x + sw) * E - 1, (y + sh) * E - 1), fill=(220, 60, 200))
    for (x, y, r, tipo) in p.get('luces', []):
        d.ellipse((x * E + 3, y * E + 3, x * E + 13, y * E + 13), fill=(230, 40, 30) if tipo == 'piloto' else (255, 200, 120))
    for zid, nombre, (x, y, zw, zh), suelo, sec in p['zonas']:
        if zid in ('PN', 'PS', 'TO', 'TE', 'CL', 'CR'):
            continue
        d.text((x * E + 4, y * E + 3), zid, fill=(255, 240, 190), font=fb)
        palabras, linea, yy = nombre.split(' / ')[0].split(), '', y * E + 18
        for pal in palabras:
            if d.textlength(linea + ' ' + pal, font=f) > zw * E - 8 and linea:
                d.text((x * E + 4, yy), linea, fill=(235, 235, 235), font=f); yy += 12; linea = pal
            else:
                linea = (linea + ' ' + pal).strip()
        d.text((x * E + 4, yy), linea, fill=(235, 235, 235), font=f)
    for e in p['elementos']:
        x, y = e[2], e[3]
        t = e[1]
        if t == 'salida':
            d.polygon([(x - 6, y - 6), (x + 6, y), (x - 6, y + 6)], fill=(255, 255, 255))
            dest = {'rm_p3': 'sube P3', 'rm_p2': 'P2', 'rm_p1': 'P1', 'rm_lobby': 'lobby', 'rm_direccion': 'despacho',
                    'rm_parqueadero': 'parqueadero'}.get(e[7], 'sala segura' if '_s' in e[7] else e[7])
            if e[7] in ('rm_p3', 'rm_p2', 'rm_p1', 'rm_lobby') and e[2] < 100:
                dest = ('^ ' if e[0].endswith('subir') else 'v ') + dest.replace('sube ', '')
            tw = d.textlength(dest, font=f)
            d.text((x + 8, y - 6) if x + 8 + tw < w * E - 4 else (x - 8 - tw, y + 6), dest, fill=(255, 255, 255), font=f)
        elif t == 'pickup':
            col = (255, 230, 90) if e[5] in CLAVES else (255, 140, 60)
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col)
            if e[5] in CLAVES:
                d.text((x + 7, y - 6), CLAVES[e[5]], fill=col, font=f)
        elif t == 'nota':
            col = (150, 255, 160) if e[0].startswith('prof_') else (200, 225, 255)
            d.rectangle((x - 4, y - 5, x + 4, y + 5), fill=col)
            if e[0].startswith('prof_'):
                d.text((x + 6, y - 6), 'prof.', fill=col, font=f)
        elif t == 'escondite':
            d.text((x - 4, y - 8), 'H', fill=(150, 255, 150), font=fg)
        elif t == 'pared_secreta':
            d.text((x - 4, y - 8), '?', fill=(255, 90, 220), font=fg)
        elif t in ('ascensor',):
            d.text((x - 4, y - 8), 'A', fill=(255, 255, 140), font=fg)
        elif t in ('monumento', 'encuentro', 'auto', 'secreto'):
            d.text((x - 4, y - 8), {'monumento': 'M', 'encuentro': 'LEO', 'auto': 'CARRO', 'secreto': 'X'}[t],
                   fill=(255, 120, 120) if t != 'secreto' else (255, 90, 220), font=fg)
    for en in p['enemigos']:
        d.text((en[1] - 5, en[2] - 9), 'Z', fill=(255, 60, 60), font=fg)
    ix, iy = p['inicio']
    if p['room'] == 'rm_p3':
        d.text((ix - 5, iy - 9), '@', fill=(120, 255, 255), font=fg)
    # Panel derecho (como el plano del usuario): título, regla, leyenda y salas.
    px = w * E + 18
    d.rectangle((w * E, 0, w * E + PANEL, h * E), fill=(24, 26, 32))
    titulo, sub = p['nombre'].split(' / ', 1)
    d.text((px, 16), titulo, fill=(255, 255, 255), font=ft)
    d.text((px, 50), sub.title(), fill=(200, 205, 215), font=fg)
    yy = 80
    for linea in partir(d, 'Regla: ' + p['regla'], f, PANEL - 30):
        d.text((px, yy), linea, fill=(255, 210, 120), font=f); yy += 14
    yy += 10
    d.text((px, yy), 'Leyenda', fill=(255, 255, 255), font=fg); yy += 22
    ley = [((196, 140, 80), 'puerta normal'), ((60, 220, 230), 'puerta de hackeo (tema)'), ((240, 200, 60), 'puerta con llave'),
           ((255, 230, 90), 'objeto clave'), ((255, 140, 60), 'recurso'), ((150, 255, 160), 'nota de profesor'),
           ((200, 225, 255), 'nota'), ((255, 60, 60), 'Z infectado'), ((150, 255, 150), 'H escondite'),
           ((255, 90, 220), '? / X secreto y expediente'), ((230, 40, 30), 'piloto rojo de emergencia'),
           ((255, 255, 255), '> salida / escalera')]
    for col, txt in ley:
        d.rectangle((px, yy + 2, px + 10, yy + 12), fill=col); d.text((px + 16, yy), txt, fill=(220, 220, 220), font=f); yy += 16
    yy += 10
    d.text((px, yy), 'Salas', fill=(255, 255, 255), font=fg); yy += 22
    for zid, nombre, rect, suelo, sec in p['zonas']:
        if zid in ('PN', 'PS', 'TO', 'TE', 'CL', 'CR'):
            continue
        for k, linea in enumerate(partir(d, f'{zid}  {nombre}', f, PANEL - 30)):
            d.text((px + (12 if k else 0), yy), linea, fill=(255, 120, 230) if sec else (215, 215, 215), font=f); yy += 13
    yy += 8
    d.text((px, yy), f"Infectados: {len(p['enemigos'])}   Profesores: {sum(e[0].startswith('prof_') for e in p['elementos'])}",
           fill=(255, 150, 150), font=f)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino)
    return errores


def partir(d, texto, f, ancho):
    out, linea = [], ''
    for pal in texto.split():
        if d.textlength((linea + ' ' + pal).strip(), font=f) > ancho and linea:
            out.append(linea); linea = pal
        else:
            linea = (linea + ' ' + pal).strip()
    return out + [linea]


if __name__ == '__main__':
    todos = []
    for i, p in enumerate(NIVELES):
        nombre = p['room'].replace('rm_', '').upper()
        todos += plano(p, gen.RAIZ / 'docs' / 'planos_v5' / f'PLANO_{i + 1}_{nombre}.png')
    print('\n'.join(todos) if todos else 'Planos sin errores de recorrido.')
