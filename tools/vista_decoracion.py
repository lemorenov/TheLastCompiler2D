"""Vista aproximada de una sala con su decoracion (Pillow). NO es una captura de GameMaker: sin oscuridad ni luces.

Uso: python tools/vista_decoracion.py rm_piso3 [x0 y0 ancho alto en baldosas]
Escribe docs/VISTA_<room>.png. Sirve para revisar densidad y colocacion de la decoracion.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402
import generar_decoracion as dec  # noqa: E402

COLORES = {'pasillo': (44, 52, 56), 'moqueta_azul': (34, 45, 62), 'moqueta_gris': (52, 55, 58), 'moqueta_roja': (62, 34, 36),
           'madera': (70, 52, 38), 'baldosa': (74, 80, 80), 'vinilo': (58, 66, 62), 'tecnico': (40, 48, 54), 'hormigon': (56, 56, 52),
           'seguridad': (36, 62, 56), 'exterior': (34, 38, 40), 'marmol': (72, 72, 76), 'rejilla': (38, 44, 48), 'clinico': (78, 86, 88),
           'asfalto': (40, 42, 44)}
room = sys.argv[1] if len(sys.argv) > 1 else 'rm_piso3'
piso = next(p for p in gen.PISOS if p['room'] == room)
g = gen.construir(piso)
datos = gen.datos_room(piso, g)
T = 16
im = Image.new('RGB', (datos['w'], datos['h']), (43, 58, 62))
d = ImageDraw.Draw(im)
for x, y, w, h, _z, _n, suelo, sec in datos['zonas']:
    if not sec:
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=COLORES.get(suelo, (48, 52, 54)))
frames = [dec.dibujar(n, f) for n, _c, f in dec.CATALOGO]


def pegar(capa):
    for x, y, frame, ang, esc, c, sec in datos['deco']:
        if c != capa or sec:
            continue
        s = max(4, round(48 * esc))
        spr = frames[frame].resize((s, s), Image.NEAREST).rotate(-ang, expand=True, resample=Image.NEAREST)
        im.paste(spr, (x - spr.width // 2, y - spr.height // 2), spr)


pegar(0)
for x, y, w, h, tipo, solido in datos['muebles']:
    if solido:
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=(96, 82, 64), outline=(30, 30, 30))
pegar(1)
for x, y, w, h in datos['muros']:
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=(43, 58, 62))
for e in datos['elementos']:
    d.ellipse((e[2] - 3, e[3] - 3, e[2] + 3, e[3] + 3), outline=(90, 160, 220))
if len(sys.argv) > 5:
    x0, y0, w, h = (int(v) * T for v in sys.argv[2:6])
    im = im.crop((x0, y0, x0 + w, y0 + h))
im.save(gen.RAIZ / 'docs' / f'VISTA_{room}.png')
print('docs/VISTA_' + room + '.png', im.size)
