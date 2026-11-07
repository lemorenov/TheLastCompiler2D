"""0.70: sprites de Alan v2. Reproducibles, con la cabeza de los provisionales intacta y animacion real. Estatico; no GameMaker."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as ga  # noqa: E402

errores, pruebas = [], []


def check(ok, msg):
    if not ok:
        errores.append(msg)


from PIL import Image  # noqa: E402
sprites = ga.todos()
check(len(sprites) == 9, 'se esperaban 9 sprites')
for nombre, frames in sprites.items():
    yy = ga.rd(ga.WORK / 'sprites' / nombre / (nombre + '.yy'))
    check(yy['width'] == 24 and yy['height'] == 32 and yy['sequence']['xorigin'] == 12 and yy['sequence']['yorigin'] == 31,
          f'{nombre}: tamano u origen distintos de los provisionales')
    check(len(yy['frames']) == 16, f'{nombre}: 16 fotogramas')
    for i, (f, im) in enumerate(zip(yy['frames'], frames)):
        with Image.open(ga.WORK / 'sprites' / nombre / (f['name'] + '.png')) as g:
            check(g.convert('RGBA').tobytes() == im.tobytes(), f'{nombre}[{i}]: el PNG no coincide con el generador')
pruebas.append('9 sprites x 16 fotogramas, 24 x 32, origen (12, 31), regenerables sin cambios')

# Identidad: en los fotogramas sin cabeceo, la cabeza es pixel a pixel la del provisional.
for t in ga.TRAJES:
    for di, d in enumerate(ga.DIRS):
        cab = ga.cabeza_fuente(t, d)
        im = sprites[f'spr_alan2_{t}_walk'][di * 4 + 0]
        for y in range(ga.FILAS_CABEZA):
            for x in range(ga.W):
                p = cab.getpixel((x, y))
                if p[3] == 255:
                    check(im.getpixel((x, y)) == p, f'{t} {d}: la cabeza no coincide con la del provisional en ({x},{y})')
# 0.71: la misma cabeza (la del traje original) en los tres trajes.
for di, d in enumerate(ga.DIRS):
    cabezas = {sprites[f'spr_alan2_{t}_walk'][di * 4].crop((0, 0, ga.W, ga.FILAS_CABEZA)).tobytes() for t in ga.TRAJES}
    check(len(cabezas) == 1, f'{d}: los trajes no comparten la cabeza del original')
check(ga.PALETAS['rpd']['manga'] >= 6 and 'guante' in ga.PALETAS['rpd'], 'R.P.D.: manga larga y guantes')
# 0.72: ojos iguales de frente (el izquierdo es copia del derecho) y calzado con detalle, no un bloque negro.
for t in ga.TRAJES:
    for e in ga.ESTADOS:
        im = sprites[f'spr_alan2_{t}_{e}'][0]
        check(all(im.getpixel((x - 6, y)) == im.getpixel((x, y)) for y in range(13, 16) for x in range(12, 16)),
              f'{t} {e}: los ojos no son iguales')
for t in ('elegante', 'rpd'):
    for di in range(4):
        im = sprites[f'spr_alan2_{t}_idle'][di * 4]
        colores = {im.getpixel((x, y))[:3] for y in range(26, 32) for x in range(24) if im.getpixel((x, y))[3] and im.getpixel((x, y))[:3] != (0, 0, 0)}
        zap = {c for c in colores if c in (ga.PALETAS[t]['zapato'], ga.PALETAS[t]['brillo'], ga.PALETAS[t]['suela'])}
        check(len(zap) >= 2, f'{t} dir {di}: el calzado sigue siendo de un solo color')
pruebas.append('cabeza del traje original en los tres trajes, ojos iguales; R.P.D. con manga larga y guantes; calzado con detalle')

# Animacion: los 4 pasos son distintos; el paso 1 y 3 suben 1 px (cabeceo); el idle respira; armado no tiene manos.
for t in ga.TRAJES:
    for di, d in enumerate(ga.DIRS):
        walk = [sprites[f'spr_alan2_{t}_walk'][di * 4 + k] for k in range(4)]
        check(len({im.tobytes() for im in walk}) >= 3, f'{t} {d}: caminar necesita al menos 3 poses distintas')
        check(walk[0].getbbox()[1] - walk[1].getbbox()[1] == 1, f'{t} {d}: sin cabeceo en el paso')
        idle = [sprites[f'spr_alan2_{t}_idle'][di * 4 + k] for k in range(4)]
        check(idle[0].tobytes() != idle[1].tobytes(), f'{t} {d}: el idle no respira')
        arm = sprites[f'spr_alan2_{t}_armado'][di * 4 + 0]
        piel = tuple(ga.PALETAS[t].get('guante', ga.SKIN)) + (255,)   # R.P.D.: guantes
        manos_walk = sum(1 for y in range(22, 27) for x in range(24) if walk[0].getpixel((x, y)) == piel)
        manos_arm = sum(1 for y in range(22, 27) for x in range(24) if arm.getpixel((x, y)) == piel)
        check(manos_arm < manos_walk, f'{t} {d}: el cuerpo armado conserva las manos')
pruebas.append('caminar con poses distintas y cabeceo, idle con respiracion, cuerpo armado sin manos')

# Los 36 provisionales no se tocan (validate_project lo comprueba con preserved_assets.json).
check(json.loads((ga.RAIZ / 'docs/preserved_assets.json').read_text()) is not None, 'falta preserved_assets.json')
print(json.dumps({'tipo': 'Alan v2 0.70: sprites (estatico); no GameMaker', 'passed': len(pruebas), 'pruebas': pruebas, 'errores': errores[:20]},
                 indent=2, ensure_ascii=False))
sys.exit(1 if errores else 0)
