"""Alan v2 (0.70, ajustes 0.71): animacion nueva de Alan en sus tres trajes. NO modifica los 36 sprites provisionales.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/generar_alan.py           genera 9 sprites spr_alan2_<traje>_<estado>, docs/ALAN_V2.png y GIFs
    python tools/generar_alan.py --check   solo dibuja y comprueba en memoria

Identidad conservada: la CABEZA (pelo y cara) es SIEMPRE la del traje original, en los tres trajes (0.71, peticion
del usuario): filas 0-16 del primer fotograma de spr_alan_walk_<direccion>. El CUERPO se dibuja aqui con
las mismas proporciones y colores, pero con una animacion de verdad:
    walk:   4 pasos (contacto, paso, contacto, paso): pierna adelantada / levantada, brazos opuestos, cabeceo.
    idle:   0 neutro, 1 inspiracion, 2 neutro, 3 inspiracion corta (respiracion; piernas juntas).
    armado: como walk pero sin brazos; el juego dibuja los brazos sujetando el arma (tlc_alan2_brazos).
Cada sprite: 16 fotogramas de 24 x 32, origen (12, 31); fotograma = direccion * 4 + paso,
direccion 0 abajo, 1 arriba, 2 izquierda, 3 derecha. Determinista.
"""
import json, re, sys, uuid
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
W, H = 24, 32
DIRS = ['down', 'up', 'left', 'right']
ESTADOS = ['walk', 'idle', 'armado']
TRAJES = ['original', 'elegante', 'rpd']
FUENTE = {'original': 'spr_alan_walk_{}', 'elegante': 'spr_elegante_{}', 'rpd': 'spr_rpd_{}'}
TRAJE_CABEZA = 'original'  # la misma cabeza para todos los trajes
FILAS_CABEZA = 17          # filas 0..16: pelo, cara y cuello del provisional

OUT = (0, 0, 0)
SKIN, SKIN_S = (251, 189, 136), (212, 148, 106)
# Colores medidos en los sprites provisionales (torso, brazos, piernas, zapatos).
PALETAS = {
    'original': {'torso': (26, 25, 27), 'torso_l': (50, 49, 54), 'manga': 2, 'manga_c': (26, 25, 27), 'pierna': (35, 34, 39),
                 'pierna_l': (54, 53, 60), 'zapato': (251, 251, 251), 'suela': (150, 150, 148), 'tatuaje': (150, 98, 82)},
    'elegante': {'torso': (44, 43, 43), 'torso_l': (68, 67, 66), 'manga': 6, 'manga_c': (44, 43, 43), 'pierna': (45, 44, 44),
                 'pierna_l': (62, 61, 60), 'zapato': (40, 30, 28), 'suela': (24, 18, 16), 'brillo': (124, 108, 100),
                 'calzado': 'vestir', 'camisa': (238, 238, 232), 'corbata': (138, 24, 32)},
    'rpd': {'torso': (30, 38, 66), 'torso_l': (48, 60, 98), 'manga': 6, 'manga_c': (30, 38, 66), 'guante': (26, 26, 30), 'pierna': (24, 27, 44),
            'pierna_l': (38, 43, 66), 'zapato': (34, 32, 30), 'suela': (70, 62, 54), 'brillo': (96, 90, 84), 'calzado': 'bota',
            'chaleco': (14, 14, 16), 'rotulo': (224, 224, 220),
            'cinturon': (44, 36, 28)},
}
# Colores de manga y mano para los brazos armados que dibuja el juego (scr_tlc_fase2, tlc_alan2_brazos).
BRAZO_GML = {t: PALETAS[t]['manga_c'] for t in TRAJES}


def rd(p):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', p.read_text(encoding='utf-8')))


_CABEZAS = {}


def cabeza_fuente(traje, d):
    """Filas de la cabeza del sprite provisional (primer fotograma), para pegarlas tal cual."""
    from PIL import Image
    clave = (TRAJE_CABEZA, d)
    if clave not in _CABEZAS:
        nombre = FUENTE[TRAJE_CABEZA].format(d)
        yy = rd(WORK / 'sprites' / nombre / (nombre + '.yy'))
        im = Image.open(WORK / 'sprites' / nombre / (yy['frames'][0]['name'] + '.png')).convert('RGBA')
        cab = im.crop((0, 0, W, FILAS_CABEZA))
        if d == 'down':
            # 0.72: en el provisional, el ojo izquierdo esta 1 px mas alto y con otro brillo. Se copia el derecho.
            for y in range(13, 16):
                for x in range(12, 16):
                    cab.putpixel((x - 6, y), cab.getpixel((x, y)))
        _CABEZAS[clave] = cab
    return _CABEZAS[clave]


def px(im, x, y, c):
    if 0 <= x < W and 0 <= y < H and c is not None:
        im.putpixel((int(x), int(y)), tuple(c) + (255,))


def rect(im, x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            px(im, xx, yy, c)


def caja(im, x, y, w, h, c):
    rect(im, x, y, w, h, OUT)
    if w > 2 and h > 2:
        rect(im, x + 1, y + 1, w - 2, h - 2, c)


def oscuro(c, k=22):
    return tuple(max(0, v - k) for v in c)


# --------------------------------------------------------------------------------------------
# Piernas
# --------------------------------------------------------------------------------------------
def zapato(im, p, x, y, ancho, lejos=False, punta=None):
    """Calzado de ancho x 4 segun el traje (0.72). punta: 'izq' / 'der' en las vistas laterales (hacia donde mira).
    zapatilla (original): blanca con suela gris. vestir (elegante): cuero con punta redondeada y brillo.
    bota (R.P.D.): cana alta sobre el pantalon, cordones y suela gruesa."""
    estilo = p.get('calzado', 'zapatilla')
    c = oscuro(p['zapato'], 40) if lejos else p['zapato']
    if estilo == 'zapatilla':
        caja(im, x, y, ancho, 4, c)
        rect(im, x + 1, y + 2, ancho - 2, 1, p['suela'])
        return
    brillo = oscuro(p['brillo'], 30) if lejos else p['brillo']
    if estilo == 'vestir':
        # Esquinas redondeadas: sin contorno en las dos esquinas de arriba; la del lado de la punta tambien abajo.
        rect(im, x + 1, y, ancho - 2, 1, OUT)
        for yy in (y + 1, y + 2):
            px(im, x, yy, OUT);rect(im, x + 1, yy, ancho - 2, 1, c);px(im, x + ancho - 1, yy, OUT)
        rect(im, x + 1, y + 3, ancho - 2, 1, OUT)
        if punta == 'izq': px(im, x, y + 3, None)
        px(im, x + 1 if punta != 'der' else x + ancho - 2, y + 1, brillo)      # brillo del cuero en la punta
        rect(im, x + (ancho - 2 if punta == 'izq' else 1), y + 2, 1, 1, p['suela'])  # tacon
        return
    # Bota: la cana sube una fila sobre el pantalon; cordones claros y suela gruesa.
    rect(im, x + 1, y - 1, ancho - 2, 1, c)
    px(im, x, y - 1, OUT);px(im, x + ancho - 1, y - 1, OUT)
    for yy in (y, y + 1):
        px(im, x, yy, OUT);rect(im, x + 1, yy, ancho - 2, 1, c);px(im, x + ancho - 1, yy, OUT)
    px(im, x + ancho // 2, y, brillo);px(im, x + ancho // 2, y + 1, brillo)  # cordones
    px(im, x, y + 2, OUT);rect(im, x + 1, y + 2, ancho - 2, 1, p['suela']);px(im, x + ancho - 1, y + 2, OUT)
    rect(im, x, y + 3, ancho, 1, OUT)


def pierna_frente(im, p, x0, alto):
    """Pierna de 4 px (con contorno) y zapato. alto: cuanto se levanta el pie (0 en el suelo)."""
    top, fondo = 24, 31 - alto
    caja(im, x0, top, 4, fondo - 3 - top + 1, p['pierna'])
    px(im, x0 + 1, top + 1, p['pierna_l'])
    px(im, x0 + 1, top + 2, p['pierna_l'])
    zapato(im, p, x0 - 1 if x0 < 12 else x0, fondo - 3, 5)


def piernas_frente(im, p, paso):
    # Contacto (0 y 2): un pie levantado 2 px; paso (1 y 3): ambos en el suelo, piernas juntas.
    izq, der = {0: (0, 2), 1: (0, 0), 2: (2, 0), 3: (0, 0)}[paso]
    pierna_frente(im, p, 7, izq)
    pierna_frente(im, p, 13, der)


def piernas_lado(im, p, paso, izquierda):
    s = -1 if izquierda else 1
    zancada = {0: 3, 1: 0, 2: -3, 3: 0}[paso]
    # Primero la pierna lejana (mas oscura) y despues la cercana, que queda delante.
    for k, off in reversed(list(enumerate((zancada, -zancada)))):
        lejos = k == 1
        col = oscuro(p['pierna']) if lejos else p['pierna']
        pie_x = 11 + off * s
        for y in range(24, 30):
            t = (y - 24) / 5
            x = round(11 + off * s * t)
            px(im, x - 1, y, OUT)
            rect(im, x, y, 3, 1, col)
            px(im, x + 3, y, OUT)
        zapato(im, p, pie_x - (2 if izquierda else 0), 28, 6, lejos, 'izq' if izquierda else 'der')


# --------------------------------------------------------------------------------------------
# Torso y brazos
# --------------------------------------------------------------------------------------------
def torso(im, traje, d, y0):
    p = PALETAS[traje]
    frente = d in ('down', 'up')
    x0, ancho = (6, 12) if frente else (8, 8)
    caja(im, x0, y0, ancho, 8, p['torso'])
    rect(im, x0 + 1, y0 + 1, 1, 5, p['torso_l'])
    rect(im, x0 + ancho - 2, y0 + 1, 1, 6, oscuro(p['torso'], 10))
    rect(im, x0 + 1, y0 + 6, ancho - 2, 1, oscuro(p['torso'], 8))
    if traje == 'elegante':
        if d == 'down':
            rect(im, 10, y0 + 1, 4, 3, p['camisa']);rect(im, 11, y0 + 2, 2, 5, p['corbata'])
            px(im, 9, y0 + 1, p['torso_l']);px(im, 14, y0 + 1, p['torso_l'])
        elif not frente:
            rect(im, 9 if d == 'left' else 13, y0 + 1, 2, 3, p['camisa'])
            px(im, 9 if d == 'left' else 14, y0 + 2, p['corbata'])
    if traje == 'rpd':
        if frente:
            rect(im, 7, y0 + 2, 10, 4, p['chaleco'])
            rect(im, 9, y0 + 3, 6, 1, p['rotulo'])           # franja R.P.D.
            rect(im, 7, y0 + 6, 10, 1, p['cinturon'])
            if d == 'down':
                px(im, 11, y0 + 6, (190, 170, 110))
        else:
            rect(im, 9, y0 + 2, 6, 4, p['chaleco'])
            rect(im, 9, y0 + 6, 6, 1, p['cinturon'])
            px(im, 10 if d == 'left' else 13, y0 + 3, p['rotulo'])
    if traje == 'original' and d == 'up':
        rect(im, 8, y0 + 2, 8, 1, p['torso_l'])


def brazo(im, traje, hombro, mano, tatuaje=False, lejos=False):
    """Brazo de 2 px: manga (del largo del traje), piel y mano, entre dos puntos."""
    p = PALETAS[traje]
    (x0, y0), (x1, y1) = hombro, mano
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for k in range(n + 1):
        x = round(x0 + (x1 - x0) * k / n)
        y = round(y0 + (y1 - y0) * k / n)
        c = p['manga_c'] if k < p['manga'] else p.get('guante', SKIN)
        if lejos:
            c = oscuro(c)
        px(im, x - 1, y, OUT)
        rect(im, x, y, 2, 1, c)
        px(im, x + 2, y, OUT)
        if tatuaje and p['manga'] < 3 and k in (3, 4):
            px(im, x + (k - 3), y, p['tatuaje'])     # dos pixeles en diagonal: el tatuaje del antebrazo
    mano = p.get('guante', SKIN)    # R.P.D.: guantes negros
    rect(im, x1, y1 + 1, 2, 1, oscuro(mano) if lejos else mano)
    rect(im, x1, y1 + 2, 2, 1, OUT)


# --------------------------------------------------------------------------------------------
def alan(traje, d, estado, paso):
    from PIL import Image
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    p = PALETAS[traje]
    andar = estado in ('walk', 'armado')
    cabeceo = -1 if andar and paso in (1, 3) else 0
    respira = {1: -1, 3: -1}.get(paso, 0) if estado == 'idle' and paso == 1 else 0
    sube = cabeceo + respira
    swing = {0: 2, 1: 0, 2: -2, 3: 0}[paso] if andar else 0
    brazos = estado != 'armado'
    frente = d in ('down', 'up')
    if frente:
        piernas_frente(im, p, paso if andar else 1)
        torso(im, traje, d, 17 + sube)
        if brazos:
            # De frente, el brazo izquierdo de Alan (tatuaje) queda a la derecha de la pantalla; de espaldas, a la izquierda.
            tat_derecha = d == 'down'
            brazo(im, traje, (5, 18 + sube), (5, 23 + sube - max(0, swing) // 2), tatuaje=not tat_derecha)
            brazo(im, traje, (17, 18 + sube), (17, 23 + sube - max(0, -swing) // 2), tatuaje=tat_derecha)
        else:
            rect(im, 6, 18 + sube, 1, 2, p['manga_c']);rect(im, 17, 18 + sube, 1, 2, p['manga_c'])
    else:
        izquierda = d == 'left'
        s = -1 if izquierda else 1
        piernas_lado(im, p, paso if andar else 1, izquierda)
        if brazos:
            brazo(im, traje, (12, 18 + sube), (12 - swing * s, 23 + sube), lejos=True)
        torso(im, traje, d, 17 + sube)
        if brazos:
            # De lado se ve el brazo cercano: el izquierdo (con tatuaje) mirando a la izquierda.
            brazo(im, traje, (11, 18 + sube), (11 + swing * s, 23 + sube), tatuaje=izquierda)
        else:
            rect(im, 11, 18 + sube, 2, 2, p['manga_c'])
    cab = cabeza_fuente(traje, d)
    im.alpha_composite(cab, (0, sube))
    return im


def uid(*partes):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'tlc/' + '/'.join(partes)))


def escribir(nombre, imagenes, w=W, h=H, ox=12, oy=31):
    """Escribe un sprite de GameMaker 2024. w, h, ox, oy: tamano y origen (0.75: los usa generar_armas.py)."""
    carpeta = WORK / 'sprites' / nombre
    if carpeta.exists():
        for f in sorted(carpeta.rglob('*'), reverse=True):
            f.unlink() if f.is_file() else f.rmdir()
    (carpeta / 'layers').mkdir(parents=True, exist_ok=True)
    capa = uid(nombre, 'capa')
    frames, claves = [], []
    for i, im in enumerate(imagenes):
        f = uid(nombre, str(i))
        im.save(carpeta / (f + '.png'))
        (carpeta / 'layers' / f).mkdir()
        im.save(carpeta / 'layers' / f / (capa + '.png'))
        frames.append({'$GMSpriteFrame': 'v1', '%Name': f, 'name': f, 'resourceType': 'GMSpriteFrame', 'resourceVersion': '2.0'})
        claves.append({'$Keyframe<SpriteFrameKeyframe>': '', 'Channels': {'0': {
            '$SpriteFrameKeyframe': '', 'Id': {'name': f, 'path': f'sprites/{nombre}/{nombre}.yy'},
            'resourceType': 'SpriteFrameKeyframe', 'resourceVersion': '2.0'}},
            'Disabled': False, 'id': uid(nombre, str(i), 'clave'), 'IsCreationKey': False, 'Key': float(i), 'Length': 1.0,
            'resourceType': 'Keyframe<SpriteFrameKeyframe>', 'resourceVersion': '2.0', 'Stretch': False})
    yy = {
        '$GMSprite': 'v2', '%Name': nombre, 'bboxMode': 0, 'bbox_bottom': h - 1, 'bbox_left': 0, 'bbox_right': w - 1, 'bbox_top': 0,
        'collisionKind': 1, 'collisionTolerance': 0, 'DynamicTexturePage': False, 'edgeFiltering': False, 'For3D': False,
        'frames': frames, 'gridX': 0, 'gridY': 0, 'height': h, 'HTile': False,
        'layers': [{'$GMImageLayer': '', '%Name': capa, 'blendMode': 0, 'displayName': 'default', 'isLocked': False, 'name': capa,
                    'opacity': 100.0, 'resourceType': 'GMImageLayer', 'resourceVersion': '2.0', 'visible': True}],
        'name': nombre, 'nineSlice': None, 'origin': 9,
        'parent': {'name': 'TheLastCompiler2D', 'path': 'TheLastCompiler2D.yyp'},
        'preMultiplyAlpha': False, 'resourceType': 'GMSprite', 'resourceVersion': '2.0',
        'sequence': {
            '$GMSequence': 'v1', '%Name': nombre, 'autoRecord': True, 'backdropHeight': 768, 'backdropImageOpacity': 0.5,
            'backdropImagePath': '', 'backdropWidth': 1366, 'backdropXOffset': 0.0, 'backdropYOffset': 0.0,
            'events': {'$KeyframeStore<MessageEventKeyframe>': '', 'Keyframes': [], 'resourceType': 'KeyframeStore<MessageEventKeyframe>', 'resourceVersion': '2.0'},
            'eventStubScript': None, 'eventToFunction': {}, 'length': float(len(imagenes)), 'lockOrigin': False,
            'moments': {'$KeyframeStore<MomentsEventKeyframe>': '', 'Keyframes': [], 'resourceType': 'KeyframeStore<MomentsEventKeyframe>', 'resourceVersion': '2.0'},
            'name': nombre, 'playback': 1, 'playbackSpeed': 0.0, 'playbackSpeedType': 0, 'resourceType': 'GMSequence', 'resourceVersion': '2.0',
            'showBackdrop': True, 'showBackdropImage': False, 'timeUnits': 1,
            'tracks': [{'$GMSpriteFramesTrack': '', 'builtinName': 0, 'events': [], 'inheritsTrackColour': True, 'interpolation': 1,
                        'isCreationTrack': False,
                        'keyframes': {'$KeyframeStore<SpriteFrameKeyframe>': '', 'Keyframes': claves,
                                      'resourceType': 'KeyframeStore<SpriteFrameKeyframe>', 'resourceVersion': '2.0'},
                        'modifiers': [], 'name': 'frames', 'resourceType': 'GMSpriteFramesTrack', 'resourceVersion': '2.0',
                        'spriteId': None, 'trackColour': 0, 'tracks': [], 'traits': 0}],
            'visibleRange': None, 'volume': 1.0, 'xorigin': ox, 'yorigin': oy},
        'swatchColours': None, 'swfPrecision': 0.5,
        'textureGroupId': {'name': 'Default', 'path': 'texturegroups/Default'}, 'type': 0, 'VTile': False, 'width': w,
    }
    (carpeta / (nombre + '.yy')).write_text(json.dumps(yy, indent=2) + '\n', encoding='utf-8', newline='\n')
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from generar_mapas import registrar_recurso
    registrar_recurso(nombre, f'sprites/{nombre}/{nombre}.yy')


def todos():
    return {f'spr_alan2_{t}_{e}': [alan(t, d, e, k) for d in DIRS for k in range(4)] for t in TRAJES for e in ESTADOS}


def muestras(sprites, destino):
    from PIL import Image, ImageDraw
    esc = 4
    hoja = Image.new('RGB', (150 + 16 * (W * esc + 4), len(sprites) * (H * esc + 8) + 8), (46, 50, 52))
    d = ImageDraw.Draw(hoja)
    for i, (nombre, frames) in enumerate(sprites.items()):
        y = 8 + i * (H * esc + 8)
        d.text((6, y + H * esc // 2), nombre.replace('spr_alan2_', ''), fill=(230, 225, 205))
        for j, im in enumerate(frames):
            g = im.resize((W * esc, H * esc), Image.NEAREST)
            hoja.paste(g, (150 + j * (W * esc + 4), y), g)
    destino.mkdir(exist_ok=True)
    hoja.save(destino / 'ALAN_V2.png')
    # GIF por traje: caminar (arriba) e idle (abajo) en las cuatro direcciones.
    for t in TRAJES:
        cuadros = []
        for k in range(8):
            c = Image.new('RGB', (4 * (W * 4 + 6) + 6, 2 * (H * 4 + 6) + 6), (46, 50, 52))
            for fila, est in enumerate(('walk', 'idle')):
                for di in range(4):
                    g = sprites[f'spr_alan2_{t}_{est}'][di * 4 + k % 4].resize((W * 4, H * 4), Image.NEAREST)
                    c.paste(g, (6 + di * (W * 4 + 6), 6 + fila * (H * 4 + 6)), g)
            cuadros.append(c)
        cuadros[0].save(destino / f'ALAN_V2_{t}.gif', save_all=True, append_images=cuadros[1:], duration=160, loop=0)


def main():
    sprites = todos()
    for n, fr in sprites.items():
        assert len(fr) == 16 and all(im.getbbox() for im in fr), n
    if '--check' not in sys.argv:
        for n, fr in sprites.items():
            escribir(n, fr)
        muestras(sprites, RAIZ / 'docs')
    elif '--muestra' in sys.argv:
        muestras(sprites, Path(sys.argv[sys.argv.index('--muestra') + 1]))
    print(json.dumps({'generado': '--check' not in sys.argv, 'sprites': len(sprites), 'fotogramas': 16 * len(sprites)}))


if __name__ == '__main__':
    main()
