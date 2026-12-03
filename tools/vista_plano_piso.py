"""Plano de un piso propuesto (tools/mapas_v5/<modulo>.py), al estilo del plano del usuario: piso a la izquierda y panel
con el nombre, la regla, la leyenda y las salas a la derecha. También comprueba el recorrido.

Uso: python tools/vista_plano_piso.py p2_plano       -> docs/planos_v5/PLANO_<modulo>.png
Es una vista de diseño, no una captura de GameMaker. Los muros salen solos (lo que toca el suelo); fuera, vacío negro.
"""
import importlib, sys
from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

E = 16
PANEL = 340
SUELO = {'pasillo': (150, 140, 136), 'madera': (112, 82, 60), 'moqueta_gris': (98, 92, 96), 'moqueta_azul': (70, 84, 112),
         'marmol': (168, 160, 152), 'hormigon': (104, 100, 94), 'baldosa': (120, 128, 134), 'exterior': (120, 110, 98),
         'tecnico': (66, 80, 96), 'rejilla': (58, 70, 86), 'seguridad': (60, 110, 96), 'vinilo': (90, 104, 98),
         'clinico': (140, 154, 158), 'asfalto': (62, 64, 70)}
PUERTA = {'normal': (196, 140, 80), 'electronica': (60, 220, 230), 'llave': (240, 200, 60)}
COLOR_CLAVE = {'objeto': (255, 230, 90), 'prof': (150, 255, 160), 'secreto': (255, 90, 220), 'salida': (255, 255, 255),
               'ascensor': (255, 255, 140)}
MUEBLE = {'servidor': (40, 52, 70), 'estante': (70, 50, 34), 'consola': (40, 60, 70), 'cajas': (110, 84, 56),
          'taller': (80, 70, 60), 'camilla': (200, 206, 210), 'capsula': (70, 120, 110), 'mesa': (150, 156, 160),
          'archivo': (120, 130, 140), 'cabina': (90, 140, 170), 'banco': (90, 96, 110),
          'escritorio': (132, 104, 78), 'mostrador': (150, 120, 92), 'sofa': (120, 60, 64), 'pantalla': (40, 70, 110),
          'monumento': (60, 62, 60), 'jardinera': (60, 110, 60),
          'auto': (70, 80, 96), 'auto_alan': (150, 40, 40), 'plaza17': (90, 80, 40), 'rampa': (80, 80, 84),
          'barrera': (220, 180, 40), 'crac': (150, 156, 154), 'escalera': (120, 120, 120), 'columna': (110, 110, 112)}


def fuente(n, negrita=False):
    try:
        return ImageFont.truetype('arialbd.ttf' if negrita else 'arial.ttf', n)
    except OSError:
        return ImageFont.load_default()


def rejilla(F):
    g = [[' '] * F.W for _ in range(F.H)]
    for zid, _n, (x, y, w, h), _s, _sec in F.ZONAS:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                assert g[yy][xx] == ' ', f'{zid} pisa otra zona en ({xx},{yy})'
                g[yy][xx] = '.'
    for (x, y, w, h) in getattr(F, 'VANOS', []):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                g[yy][xx] = '.'
    for (x, y, w, h), _clave in getattr(F, 'MUROS_SECRETOS', []):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                g[yy][xx] = 'S'
    for _z, x, fila, _t, _l in F.PUERTAS:
        g[fila][x] = g[fila][x + 1] = 'D'
    for _z, x, y, _t, _l in F.PUERTAS_V:
        g[y][x] = g[y + 1][x] = 'X' if _l == 'atrancada' else 'V'   # atrancada: no se abre
    for _b, _n, (x, y, w, h), _t in F.BLOQUES:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                assert g[yy][xx] == ' ', f'bloque pisa suelo en ({xx},{yy})'
                g[yy][xx] = 'B'
    for y in range(F.H):
        for x in range(F.W):
            if g[y][x] == ' ' and any(0 <= y + dy < F.H and 0 <= x + dx < F.W and g[y + dy][x + dx] in '.DVBSX'
                                      for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                g[y][x] = '#'
    return g


def comprobar(F, g):
    errores = []
    for z, x, fila, _t, _l in F.PUERTAS:
        for xx in (x, x + 1):
            if g[fila - 1][xx] != '.' or g[fila + 1][xx] != '.':
                errores.append(f'puerta de {z} en ({x},{fila}) sin suelo a ambos lados')
    for z, x, y, _t, _l in F.PUERTAS_V:
        for yy in (y, y + 1):
            if g[yy][x - 1] != '.' or g[yy][x + 1] != '.':
                errores.append(f'puerta vertical de {z} en ({x},{y}) sin suelo a ambos lados')
    solido = {(xx, yy) for (x, y, w, h, _t, s) in F.MUEBLES if s for yy in range(y, y + h) for xx in range(x, x + w)}
    solido |= {(xx, yy) for (x, y, w, h, *_m) in getattr(F, 'BARRICADAS', []) for yy in range(y, y + h) for xx in range(x, x + w)}
    ini = getattr(F, 'INICIO', (3, 24))
    vistos, cola = {ini}, deque([ini])
    while cola:
        x, y = cola.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in vistos and n not in solido and g[n[1]][n[0]] in '.DVS':
                vistos.add(n); cola.append(n)
    for zid, _n, (x, y, w, h), _s, _sec in F.ZONAS:
        if zid in getattr(F, 'CERRADAS', []):
            continue
        if not any((xx, yy) in vistos for yy in range(y, y + h) for xx in range(x, x + w)):
            errores.append(f'{zid} no se alcanza')
    for txt, x, y, _t in F.CLAVE:
        if (x, y) not in vistos:
            errores.append(f'{txt} en ({x},{y}) no se alcanza o esta sobre un mueble')
    for x, y in F.ENEMIGOS:
        if (x, y) not in vistos:
            errores.append(f'infectado en ({x},{y}) dentro de un solido')
    return errores


def partir(d, texto, f, ancho):
    out, linea = [], ''
    for pal in texto.split():
        if d.textlength((linea + ' ' + pal).strip(), font=f) > ancho and linea:
            out.append(linea); linea = pal
        else:
            linea = (linea + ' ' + pal).strip()
    return out + [linea]


def dibujar(F, g):
    im = Image.new('RGB', (F.W * E + PANEL, F.H * E), (12, 12, 18))
    d = ImageDraw.Draw(im)
    f, fb, fg, ft = fuente(11), fuente(12, True), fuente(14, True), fuente(26, True)
    for zid, nombre, (x, y, w, h), suelo, _s in F.ZONAS:
        c = SUELO.get(suelo, (100, 100, 100))
        for k in range(x, x + w):
            for j in range(y, y + h):
                d.rectangle((k * E, j * E, k * E + E - 1, j * E + E - 1), fill=c, outline=tuple(max(0, v - 14) for v in c))
    for (x, y, w, h) in getattr(F, 'VANOS', []):
        d.rectangle((x * E, y * E, (x + w) * E - 1, (y + h) * E - 1), fill=SUELO['pasillo'])
    # Plazas de aparcamiento pintadas y numeradas (parqueadero)
    for (x, y, w, h, sentido, n0, paso) in getattr(F, 'PLAZAS', []):
        if sentido == 'v':
            for k in range(w // 3):
                px = (x + 3 * k) * E
                d.line((px, y * E, px, (y + h) * E - 1), fill=(210, 210, 210))
                d.text((px + 12, y * E + 2), str(n0 + paso * k), fill=(210, 210, 210), font=fuente(10))
            d.line(((x + 3 * (w // 3)) * E, y * E, (x + 3 * (w // 3)) * E, (y + h) * E - 1), fill=(210, 210, 210))
        else:
            for k in range(h // 3):
                py = (y + 3 * k) * E
                d.line((x * E, py, (x + w) * E - 1, py), fill=(210, 210, 210))
                d.text((x * E + 4, py + 14), str(n0 + paso * k), fill=(210, 210, 210), font=fuente(10))
            d.line((x * E, (y + 3 * (h // 3)) * E, (x + w) * E - 1, (y + 3 * (h // 3)) * E), fill=(210, 210, 210))
    for y in range(F.H):
        for x in range(F.W):
            if g[y][x] == '#':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(214, 206, 196), outline=(60, 56, 54))
            elif g[y][x] == 'S':   # muro secreto: parece muro, con una marca
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(214, 206, 196), outline=(200, 90, 220), width=2)
            elif g[y][x] == 'B':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(46, 48, 56))
    for ex in (29, 33):
        d.rectangle((ex * E, 19 * E, (ex + 3) * E - 4, 23 * E - 2), fill=(120, 124, 132), outline=(200, 205, 215))
    for (x, y, w, h) in getattr(F, 'VENTANALES', []):   # fachada de vidrio
        d.rectangle((x * E, y * E + 3, (x + w) * E - 1, y * E + E - 4), fill=(120, 200, 230))
    for z, x, fila, t, l in F.PUERTAS:
        d.rectangle((x * E, fila * E + 3, (x + 2) * E - 1, fila * E + E - 4), fill=PUERTA[t])
    for z, x, y, t, l in F.PUERTAS_V:
        d.rectangle((x * E + 3, y * E, x * E + E - 4, (y + 2) * E - 1), fill=PUERTA[t])
    for (x, y, w, h, tipo, s) in F.MUEBLES:
        if tipo == 'malla':   # malla de la jaula: se ve a través
            for k in range(0, E, 4):
                d.line((x * E + k, y * E, x * E + k, y * E + E - 1), fill=(150, 160, 172))
                d.line((x * E, y * E + k, x * E + E - 1, y * E + k), fill=(150, 160, 172))
            continue
        d.rectangle((x * E + 2, y * E + 2, (x + w) * E - 3, (y + h) * E - 3), fill=MUEBLE.get(tipo, (70, 60, 52)), outline=(20, 20, 24))
        if tipo == 'servidor':
            for k in range(x * E + 5, (x + w) * E - 4, 6):
                d.rectangle((k, y * E + 5, k + 1, y * E + 6), fill=(80, 170, 255))
    for (x, y, w, h, _l) in getattr(F, 'REJAS', []):
        d.rectangle((x * E, y * E + 5, (x + w) * E - 1, y * E + E - 6), fill=PUERTA['llave'])
    for (x, y, w, h, *_m) in getattr(F, 'BARRICADAS', []):   # barricadas: tablones cruzados
        d.rectangle((x * E + 1, y * E + 1, (x + w) * E - 2, (y + h) * E - 2), fill=(150, 96, 50), outline=(60, 34, 16), width=2)
        d.line((x * E + 2, y * E + 2, (x + w) * E - 3, (y + h) * E - 3), fill=(80, 46, 20), width=2)
        d.line((x * E + 2, (y + h) * E - 3, (x + w) * E - 3, y * E + 2), fill=(80, 46, 20), width=2)
    for (x, y, r, tipo) in F.LUCES:
        col = {'piloto': (230, 40, 30), 'pantalla': (90, 170, 255), 'led': (90, 170, 255), 'sensor': (255, 236, 170), 'relampago': (150, 170, 255)}.get(tipo, (255, 200, 120))
        d.ellipse((x * E + 4, y * E + 4, x * E + 12, y * E + 12), fill=col)
    for zid, nombre, (x, y, w, h), _s, _sec in F.ZONAS:
        if zid in ('TO_N', 'TO_M', 'TO_S', 'PNB', 'PCL', 'PCR', 'BAN', 'TE', 'PS', 'ARE', 'ENT', 'PW', 'PSW', 'PSE', 'PKA2', 'PL1', 'PL2', 'PL3', 'PL4', 'PKC', 'PKW', 'PKE'):
            continue
        celda = zid[0] == 'C' and zid[1:].isdigit()      # celdas de aislamiento: solo el número
        lineas = [zid[1:]] if celda else partir(d, nombre.split(' / ')[0], fb, w * E - 10)
        alto = 16 * len(lineas)
        cx, cy = (x + w / 2) * E, (y + h / 2) * E - alto / 2
        for k, lin in enumerate(lineas):
            tw = d.textlength(lin, font=fb)
            d.rectangle((cx - tw / 2 - 5, cy + k * 16 - 2, cx + tw / 2 + 5, cy + k * 16 + 14), fill=(24, 22, 26))
            d.text((cx - tw / 2, cy + k * 16), lin, fill=(240, 240, 240), font=fb)
    for txt, x, y, tipo in F.CLAVE:
        col = COLOR_CLAVE[tipo]
        if tipo == 'salida':
            d.polygon([(x * E + 2, y * E + 2), (x * E + 14, y * E + 8), (x * E + 2, y * E + 14)], fill=col)
        elif tipo == 'ascensor':
            d.text((x * E + 3, y * E), 'A', fill=col, font=fg); continue
        else:
            d.ellipse((x * E + 3, y * E + 3, x * E + 13, y * E + 13), fill=col)
        tw = d.textlength(txt, font=f)
        tx = x * E + 16 if x * E + 16 + tw < (F.W - 1) * E else x * E - tw - 2
        d.text((tx, y * E + 2), txt, fill=col, font=f)
    for x, y in F.ENEMIGOS:
        d.text((x * E + 3, y * E - 1), 'Z', fill=(255, 60, 60), font=fg)
    # Panel
    px = F.W * E + 18
    d.rectangle((F.W * E, 0, F.W * E + PANEL, F.H * E), fill=(24, 26, 32))
    titulo, sub = F.NOMBRE.split(' / ', 1)
    d.text((px, 16), titulo, fill=(255, 255, 255), font=ft)
    d.text((px, 50), sub, fill=(200, 205, 215), font=fg)
    yy = 80
    for lin in partir(d, 'Regla: ' + F.REGLA, f, PANEL - 34):
        d.text((px, yy), lin, fill=(255, 210, 120), font=f); yy += 14
    yy += 10
    d.text((px, yy), 'Leyenda', fill=(255, 255, 255), font=fg); yy += 22
    leyenda = [((196, 140, 80), 'puerta normal'), ((60, 220, 230), 'puerta de hackeo (tema)'),
               ((240, 200, 60), 'puerta con llave o sin energia'), ((255, 230, 90), 'objeto de la historia'),
               ((150, 255, 160), 'nota de profesor'), ((255, 90, 220), 'expediente secreto'),
               ((255, 60, 60), 'Z infectado'), ((90, 170, 255), 'LED de servidores (luz)'),
               ((230, 40, 30), 'piloto rojo de emergencia'), ((255, 255, 255), '> escaleras / salidas')]
    leyenda += getattr(F, 'LEYENDA_EXTRA', [])
    if getattr(F, 'REJAS', None):
        leyenda += [((150, 160, 172), 'malla de la jaula (se ve a traves)')]
    for col, txt in leyenda:
        d.rectangle((px, yy + 2, px + 10, yy + 12), fill=col); d.text((px + 16, yy), txt, fill=(220, 220, 220), font=f); yy += 16
    yy += 10
    d.text((px, yy), 'Salas', fill=(255, 255, 255), font=fg); yy += 22
    for zid, nombre, _r, _s, _sec in F.ZONAS:
        if zid in ('TO_N', 'TO_M', 'TO_S', 'PNB', 'PCL', 'PCR', 'BAN', 'TE', 'PS', 'ARE', 'ENT', 'PW', 'PSW', 'PSE', 'PKA2', 'PL1', 'PL2', 'PL3', 'PL4', 'PKC', 'PKW', 'PKE'):
            continue
        if zid[0] == 'C' and zid[1:].isdigit():
            if zid != 'C1':
                continue
            nombre = nombre.rsplit(' ', 1)[0] + ' 1-6'
        for k, lin in enumerate(partir(d, nombre, f, PANEL - 34)):
            d.text((px + (12 if k else 0), yy), lin, fill=(215, 215, 215), font=f); yy += 13
    yy += 8
    d.text((px, yy), f'Infectados: {len(F.ENEMIGOS)}   Profesores: {sum(1 for c in F.CLAVE if c[3] == "prof")}',
           fill=(255, 150, 150), font=f)
    return im


if __name__ == '__main__':
    nombre = sys.argv[1] if len(sys.argv) > 1 else 'p2_plano'
    if nombre.startswith('rm_'):   # una room del juego (con sus barricadas)
        from mapas_v5 import desde_juego
        F = desde_juego.cargar(nombre)
    else:
        F = importlib.import_module('mapas_v5.' + nombre)
    g = rejilla(F)
    errores = comprobar(F, g)
    destino = HERE.parent / 'docs' / 'planos_v5' / f'PLANO_{nombre.upper()}.png'
    dibujar(F, g).save(destino)
    print('\n'.join(errores) if errores else f'Sin errores de recorrido. {destino.name}')
