"""Plano legible de un piso (0.77): zonas con su número, puertas por tipo, muebles, objetos y enemigos.

Uso: python tools/vista_plano.py rm_piso3 [rm_piso2 ...]      escribe docs/PLANO_<room>.png
Es una vista de diseño (no una captura de GameMaker): sirve para revisar la distribución.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402

E = 9   # px por baldosa en el plano
SUELO = {'pasillo': (58, 66, 70), 'moqueta_azul': (46, 62, 92), 'moqueta_gris': (70, 74, 78), 'moqueta_roja': (96, 46, 48),
         'madera': (104, 78, 54), 'baldosa': (110, 118, 118), 'vinilo': (80, 96, 88), 'tecnico': (52, 66, 78),
         'hormigon': (86, 86, 80), 'seguridad': (46, 96, 82), 'exterior': (50, 64, 56), 'marmol': (124, 124, 130),
         'rejilla': (56, 64, 70), 'clinico': (118, 132, 136), 'asfalto': (58, 60, 64), 'alfombra': (110, 40, 40)}
PUERTA = {'normal': (170, 120, 70), 'electronica': (60, 220, 230), 'llave': (240, 200, 60)}
ICONO = {'salida': ((255, 255, 255), '>'), 'pickup': ((255, 140, 60), '*'), 'nota': ((200, 230, 255), 'n'),
         'escondite': ((150, 255, 150), 'H'), 'guardar': ((120, 255, 200), 'G'), 'baul': ((120, 255, 200), 'U'),
         'pared_secreta': ((255, 80, 200), '?'), 'ascensor': ((255, 255, 120), 'A'), 'fantasma': ((220, 220, 255), 'F')}


def plano(room):
    piso = next(p for p in gen.PISOS if p['room'] == room)
    g = gen.construir(piso)
    w, h = piso['w'], piso['h']
    im = Image.new('RGB', (w * E, h * E + 22), (22, 26, 28))
    d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype('arial.ttf', 10)
        fg = ImageFont.truetype('arialbd.ttf', 14)
    except OSError:
        f = fg = ImageFont.load_default()
    for y in range(h):
        for x in range(w):
            if g[y][x] == '#':
                d.rectangle((x * E, y * E, x * E + E - 1, y * E + E - 1), fill=(34, 40, 44))
    for zid, nombre, (x, y, zw, zh), suelo, sec in piso['zonas']:
        c = SUELO.get(suelo, (70, 70, 70))
        if sec:
            c = tuple(min(255, v + 40) for v in (90, 30, 90))
        d.rectangle((x * E, y * E, (x + zw) * E - 1, (y + zh) * E - 1), fill=c)
    for bid, nombre, (x, y, bw, bh), tipo in piso['bloques']:
        d.rectangle((x * E, y * E, (x + bw) * E - 1, (y + bh) * E - 1), fill=(70, 52, 90) if 'segura' not in tipo else (40, 120, 90))
        d.text((x * E + 3, y * E + 2), bid, fill=(255, 255, 255), font=f)
    for (x, y, mw, mh, tipo, sol) in piso['muebles']:
        d.rectangle((x * E + 1, y * E + 1, (x + mw) * E - 2, (y + mh) * E - 2), outline=(20, 20, 20),
                    fill=(150, 150, 140) if sol else None)
    for zona, x, fila, tipo, llave in piso['puertas']:
        d.rectangle((x * E, fila * E, (x + 2) * E - 1, fila * E + E - 1), fill=PUERTA[tipo])
    for (x, y, sw, sh), _c in piso['muros_secretos']:
        d.rectangle((x * E, y * E, (x + sw) * E - 1, (y + sh) * E - 1), fill=(200, 60, 170))
    for e in piso['elementos']:
        col, ch = ICONO.get(e[1], ((255, 255, 255), '@'))
        d.text((e[2] // 16 * E, e[3] // 16 * E - 2), ch, fill=col, font=fg)
    for en in piso['enemigos']:
        d.text((en[1] // 16 * E, en[2] // 16 * E - 2), 'Z', fill=(255, 60, 60), font=fg)
    for zid, nombre, (x, y, zw, zh), suelo, sec in piso['zonas']:
        if zid in ('PN', 'PS', 'TO', 'TE'):
            continue
        corto = nombre.split(' / ')[0]
        d.text((x * E + 3, y * E + 2), zid, fill=(255, 255, 210), font=fg)
        if zw * E > 70:
            d.text((x * E + 3, y * E + 18), corto[: max(6, zw * E // 6)], fill=(230, 230, 230), font=f)
    d.text((6, h * E + 4), f"{piso['nombre']}   |   puertas: marron normal, cian electronica (hackeo), oro llave   "
                            f"|   * objeto  n nota  H escondite  A ascensor  ? secreto  Z infectado", fill=(220, 220, 220), font=f)
    destino = gen.RAIZ / 'docs' / f'PLANO_{room}.png'
    im.save(destino)
    return destino


if __name__ == '__main__':
    for r in sys.argv[1:] or ['rm_piso3']:
        print(plano(r))
