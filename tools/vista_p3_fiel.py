"""Comprueba lo fiel que es el piso 3 (tools/mapas_v5/p3_fiel.py) al plano del usuario.

Uso: python tools/vista_p3_fiel.py <imagen_del_plano>
Escribe en docs/planos_v5/:
- P3_FIEL_plano.png       el piso en la rejilla del juego, a la misma escala que la imagen (1 baldosa = 20 px);
- P3_FIEL_superpuesto.png los muros del juego (rojo) y las puertas (amarillo) encima del plano original;
- P3_FIEL_comparacion.png los dos lado a lado.
Los muros salen solos: toda celda que toca suelo (también en diagonal) es muro; el resto es vacío negro,
así el contorno escalonado del edificio sigue a las salas como en el plano.
"""
import sys
from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mapas_v5 import p3_fiel as F  # noqa: E402

E = 20
SUELO = {'pasillo': (150, 140, 136), 'madera': (112, 82, 60), 'moqueta_gris': (98, 92, 92), 'marmol': (168, 160, 152),
         'hormigon': (110, 70, 60), 'baldosa': (120, 128, 134), 'exterior': (120, 110, 98)}


def rejilla():
    g = [[' '] * F.W for _ in range(F.H)]
    zona = {}
    for zid, _n, (x, y, w, h), suelo, _s in F.ZONAS:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                assert g[yy][xx] == ' ', f'{zid} pisa {zona[(xx, yy)]} en ({xx},{yy})'
                g[yy][xx] = '.'; zona[(xx, yy)] = zid
    for _z, x, fila, _t, _l in F.PUERTAS:
        for xx in (x, x + 1):
            g[fila][xx] = 'D'
    for _z, x, y in F.PUERTAS_V:
        for yy in (y, y + 1):
            g[yy][x] = 'V'
    for _b, _n, (x, y, w, h), _t in F.BLOQUES:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                assert g[yy][xx] == ' ', f'bloque pisa suelo en ({xx},{yy})'
                g[yy][xx] = 'B'
    for y in range(F.H):
        for x in range(F.W):
            if g[y][x] == ' ' and any(0 <= y + dy < F.H and 0 <= x + dx < F.W and g[y + dy][x + dx] in '.DVB'
                                      for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                g[y][x] = '#'
    return g, zona


def comprobar(g):
    errores = []
    for z, x, fila, _t, _l in F.PUERTAS:
        if not (g[fila - 1][x] in '.' and g[fila + 1][x] in '.'):
            errores.append(f'puerta horizontal de {z} en ({x},{fila}) sin suelo a ambos lados')
    for z, x, y in F.PUERTAS_V:
        if not (g[y][x - 1] == '.' and g[y][x + 1] == '.'):
            errores.append(f'puerta vertical de {z} en ({x},{y}) sin suelo a ambos lados')
    ini = (14, 8)
    vistos, cola = {ini}, deque([ini])
    while cola:
        x, y = cola.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in vistos and g[n[1]][n[0]] in '.DV':
                vistos.add(n); cola.append(n)
    for zid, _n, (x, y, w, h), _s, _sec in F.ZONAS:
        if not any((xx, yy) in vistos for yy in range(y, y + h) for xx in range(x, x + w)):
            errores.append(f'{zid} no se alcanza')
    return errores


def plano(g):
    im = Image.new('RGB', (F.W * E, F.H * E), (12, 12, 18))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype('arial.ttf', 12)
    fb = ImageFont.truetype('arialbd.ttf', 14)
    for zid, nombre, (x, y, w, h), suelo, _s in F.ZONAS:
        c = SUELO.get(suelo, (100, 100, 100))
        d.rectangle((x * E, y * E, (x + w) * E - 1, (y + h) * E - 1), fill=c)
        for k in range(x, x + w):
            for j in range(y, y + h):
                d.rectangle((k * E, j * E, k * E + E - 1, j * E + E - 1), outline=tuple(v - 14 for v in c))
    for y in range(F.H):
        for x in range(F.W):
            if g[y][x] == '#':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(214, 206, 196), outline=(60, 56, 54))
            elif g[y][x] == 'B':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(46, 48, 56))
            elif g[y][x] in 'DV':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(150, 96, 54))
    for (x, y, w, h) in F.VENTANAS:
        d.rectangle((x * E + 3, y * E + 3, (x + w) * E - 4, (y + h) * E - 4), fill=(110, 190, 240))
    # Ascensores: dos puertas metálicas en la cara sur del núcleo.
    for ex in (29, 33):
        d.rectangle((ex * E, 19 * E, (ex + 3) * E - 4, 23 * E - 2), fill=(120, 124, 132), outline=(200, 205, 215))
    for (x, y, w, h, tipo, sol) in F.MUEBLES:
        col = {'planta': (60, 120, 60), 'jardinera': (70, 120, 60), 'alfombra': (130, 120, 110), 'logo_n': (190, 180, 170),
               'mesa': (128, 84, 50), 'reunion': (140, 90, 52), 'mesa_redonda': (120, 90, 60), 'pantalla': (180, 180, 230),
               'barandilla': (150, 190, 210)}.get(tipo, (70, 60, 52))
        d.rectangle((x * E + 2, y * E + 2, (x + w) * E - 3, (y + h) * E - 3), fill=None if not sol and tipo == 'alfombra' else col,
                    outline=(30, 26, 22))
    for (x, y) in F.APLIQUES:
        d.ellipse((x * E + 6, y * E + 6, x * E + 14, y * E + 14), fill=(255, 210, 120))
    for zid, nombre, (x, y, w, h), _s, _sec in F.ZONAS:
        if zid in ('OFA', 'OFB', 'OFC', 'OFD', 'JUN', 'PRE', 'DES', 'BAH', 'BAM', 'TER', 'ESC', 'PLZ'):
            tw = d.textlength(nombre, font=fb)
            cx, cy = (x + w / 2) * E, (y + h / 2) * E
            d.rectangle((cx - tw / 2 - 6, cy - 10, cx + tw / 2 + 6, cy + 10), fill=(24, 22, 26))
            d.text((cx - tw / 2, cy - 8), nombre, fill=(240, 240, 240), font=fb)
    for z, x, y in F.PUERTAS_V:
        d.text((x * E - 2, y * E + 10), 'V', fill=(255, 230, 0), font=f)
    return im


def superpuesto(original, g):
    base = original.convert('RGBA')
    capa = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for y in range(F.H):
        for x in range(F.W):
            c = g[y][x]
            if c == '#':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(255, 30, 30, 95))
            elif c in 'DV':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(255, 230, 0, 150))
            elif c == 'B':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(40, 120, 255, 80))
    return Image.alpha_composite(base, capa).convert('RGB')


if __name__ == '__main__':
    g, _zona = rejilla()
    errores = comprobar(g)
    out = HERE.parent / 'docs' / 'planos_v5'
    out.mkdir(parents=True, exist_ok=True)
    p = plano(g)
    p.save(out / 'P3_FIEL_plano.png')
    orig = Image.open(sys.argv[1]).convert('RGB').crop((0, 0, F.W * E, F.H * E))
    s = superpuesto(orig, g)
    s.save(out / 'P3_FIEL_superpuesto.png')
    comp = Image.new('RGB', (F.W * E * 2 + 20, F.H * E), (0, 0, 0))
    comp.paste(orig, (0, 0)); comp.paste(p, (F.W * E + 20, 0))
    comp.save(out / 'P3_FIEL_comparacion.png')
    print('\n'.join(errores) if errores else 'Sin errores: todo alcanzable y puertas con suelo a ambos lados.')
