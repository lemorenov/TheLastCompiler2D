"""Vista de una sala con muebles modulares, accesorios, decoración y puertas (0.78).

Reproduce el mismo algoritmo que tlc_mueble_modular (scr_tlc_mapa) para revisar el aspecto sin GameMaker.
No hay oscuridad ni luces: es una vista de trabajo.
Uso: python tools/vista_sala.py rm_piso3 x0 y0 ancho alto [escala]   (en baldosas) -> docs/SALA_<room>.png
"""
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402
import generar_decoracion as dec  # noqa: E402
import generar_muebles as mue  # noqa: E402
import generar_objetos as gob  # noqa: E402
import adaptar_referencias as ref  # noqa: E402
import generar_texturas as tex  # noqa: E402
import generar_ambiente as amb  # noqa: E402

T = 16
SUELO = {'pasillo': (60, 68, 70), 'moqueta_azul': (44, 56, 76), 'moqueta_gris': (64, 66, 70), 'moqueta_roja': (78, 42, 44),
         'madera': (92, 70, 50), 'baldosa': (96, 102, 102), 'vinilo': (74, 84, 80), 'tecnico': (50, 60, 68),
         'hormigon': (74, 74, 70), 'seguridad': (46, 80, 70), 'exterior': (46, 52, 50), 'marmol': (100, 100, 106),
         'rejilla': (52, 60, 64), 'clinico': (108, 118, 120), 'asfalto': (50, 52, 56)}


def modular(im, x, y, w, h, base, frames, accs, acc_lista):
    tw, th = w // T, h // T
    sombra = Image.new('RGBA', (w, h), (0, 0, 0, 90))
    im.alpha_composite(sombra, (x + 3, y + 3))
    for j in range(th):
        for i in range(tw):
            if tw == 1 and th == 1:
                f = 15
            elif th == 1:
                f = 9 + (0 if i == 0 else 2 if i == tw - 1 else 1)
            elif tw == 1:
                f = 12 + (0 if j == 0 else 2 if j == th - 1 else 1)
            else:
                f = (0 if j == 0 else 2 if j == th - 1 else 1) * 3 + (0 if i == 0 else 2 if i == tw - 1 else 1)
            im.alpha_composite(frames[base + f], (x + i * T, y + j * T))
    if acc_lista:
        for j in range(th if th == 1 else th - 1):
            for i in range(tw):
                hsh = (x // T + i) * 7 + (y // T + j) * 13
                if hsh % 5 < 2:
                    a = accs[acc_lista[hsh % len(acc_lista)]]
                    im.alpha_composite(a, (x + i * T, y + j * T - 1))


def sprite_objeto(obj, _cache={}):
    """Primer fotograma y origen del sprite de un objeto GameMaker, o None."""
    if obj not in _cache:
        _cache[obj] = None
        oy = gen.RAIZ / 'work' / 'objects' / obj / f'{obj}.yy'
        if oy.exists():
            m = re.search(r'"spriteId"\s*:\s*\{\s*"name"\s*:\s*"([^"]+)"', oy.read_text(encoding='utf-8'))
            if m:
                sd = gen.RAIZ / 'work' / 'sprites' / m.group(1)
                t = (sd / f'{m.group(1)}.yy').read_text(encoding='utf-8')
                fr = re.search(r'"GMSpriteFrame"[^}]*?"name"\s*:\s*"([^"]+)"', t) or re.search(r'"frames"\s*:\s*\[\s*\{[^}]*?"name"\s*:\s*"([^"]+)"', t)
                xo = int(re.search(r'"xorigin"\s*:\s*(-?\d+)', t).group(1))
                yo = int(re.search(r'"yorigin"\s*:\s*(-?\d+)', t).group(1))
                if fr and (sd / f'{fr.group(1)}.png').exists():
                    _cache[obj] = (Image.open(sd / f'{fr.group(1)}.png').convert('RGBA'), xo, yo)
    return _cache[obj]


def fotogramas(nombre):
    """Fotogramas de un sprite del proyecto, en orden (v1.1: si las laminas originales ya no estan en Desktop/Objetos)."""
    import json
    sd = gen.RAIZ / 'work' / 'sprites' / nombre
    yy = json.loads((sd / f'{nombre}.yy').read_text(encoding='utf-8'))
    return [Image.open(sd / f"{f['name']}.png").convert('RGBA') for f in yy['frames']]


def vista(room, x0, y0, tw, th, esc=3, luz=None):
    piso = next(p for p in gen.PISOS if p['room'] == room)
    g = gen.construir(piso)
    d = gen.datos_room(piso, g)
    im = Image.new('RGBA', (d['w'], d['h']), (43, 58, 62, 255))
    dr = ImageDraw.Draw(im)
    try:
        suelos, muros_t = tex.todo()
    except FileNotFoundError:
        suelos, muros_t = fotogramas('spr_tlc_suelo'), fotogramas('spr_tlc_muro')
    stipos = list(tex.SUELOS)
    for zx, zy, zw, zh, _z, _n, suelo, sec in d['zonas']:
        if suelo in stipos and not sec:
            for yy in range(zy, zy + zh, 32):
                for xx in range(zx, zx + zw, 32):
                    v = ((xx // 32) * 7 + (yy // 32) * 11) % 5
                    t = suelos[stipos.index(suelo) * 2 + v % 2].crop((0, 0, min(32, zx + zw - xx), min(32, zy + zh - yy)))
                    im.alpha_composite(t, (xx, yy))
            continue
        c = SUELO.get(suelo, (60, 60, 60))
        for yy in range(zy, zy + zh, 32):
            for xx in range(zx, zx + zw, 32):
                v = ((xx // 32) * 7 + (yy // 32) * 11) % 5
                dr.rectangle((xx, yy, min(zx + zw, xx + 32) - 1, min(zy + zh, yy + 32) - 1), fill=tuple(k + v for k in c),
                             outline=tuple(k - 10 for k in c))
    deco_fr = [dec.dibujar(n, f) for n, _c, f in dec.CATALOGO]

    def deco(capa):
        for x, y, fr, ang, e, c, sec in d['deco']:
            if c != capa or sec:
                continue
            s = max(4, round(48 * e))
            spr = deco_fr[fr].resize((s, s), Image.NEAREST).rotate(-ang, expand=True, resample=Image.NEAREST)
            im.alpha_composite(spr, (x - spr.width // 2, y - spr.height // 2))
    frames, accs, puertas, _caja = mue.todo()
    bases = {t: k * 16 for k, (t, _p) in enumerate(mue.TIPOS)}
    vegs = [amb.veg(n) if amb.veg(n).width == 32 else amb.lienzo16(amb.veg(n)) for n in amb.VEG]
    for x, y, f in d.get('veg', []):   # 0.86
        im.alpha_composite(vegs[f], (x, y)) if 0 <= x and 0 <= y and x + 32 <= im.width and y + 32 <= im.height else None
    deco(0)
    objs, pars = gob.todo()
    obj_idx = {o[0]: k for k, o in enumerate(gob.OBJETOS)}
    try:
        refs, autos = ref.todo()
    except FileNotFoundError:
        refs, autos = fotogramas('spr_tlc_ref'), fotogramas('spr_tlc_auto')
    ref_idx = {o[0]: k for k, o in enumerate(ref.OBJ)}
    altos = []
    unid = {tipo: [(ref_idx[n], ref.HUELLA[n][0], ref.HUELLA[n][1]) for n in lista] for tipo, lista in ref.UNIDADES.items()}

    def alto_unid(w, h, tipo):
        tw, th, bh = w // T, h // T, 0
        for _f, uw, uh in unid.get(tipo, []):
            if uw <= tw and uh <= th and uh > bh:
                bh = uh
        return bh

    for x, y, w, h, tipo, sol in d['muebles']:
        if tipo in ref_idx or (tipo == 'auto' and h > w) or alto_unid(w, h, tipo) > 0:
            altos.append((x, y, w, h, tipo, sol))
            continue
        if tipo in obj_idx:
            if sol:
                im.alpha_composite(Image.new('RGBA', (w, h), (0, 0, 0, 90)), (x + 2, y + 2))
            im.alpha_composite(objs[obj_idx[tipo]], (x, y))
        elif tipo in bases:
            modular(im, x, y, w, h, bases[tipo], frames, accs, [mue.ACCESORIOS.index(a) for a in mue.REGLAS_ACC.get(tipo, [])])
        elif sol:
            dr.rectangle((x, y, x + w - 1, y + h - 1), fill=(84, 90, 92), outline=(20, 20, 20))
    deco(1)
    for x, y, w, h in d['muros']:
        for yy in range(y, y + h, 32):
            for xx in range(x, x + w, 32):
                im.alpha_composite(muros_t[((xx // 32) + (yy // 32)) % 2].crop((0, 0, min(32, x + w - xx), min(32, y + h - yy))), (xx, yy))
        dr = ImageDraw.Draw(im)
        dr.rectangle((x, y, x + w - 1, y + h - 1), outline=(74, 92, 88))
    caras = [amb.cara(n) for n in amb.CARAS]   # 0.86: cara frontal de los muros
    for x, y, f in d.get('caras', []):
        im.alpha_composite(caras[f], (x, y))
    for x, y, f in d.get('pared', []):
        im.alpha_composite(pars[f], (x, y))
    for x, y, w, h, tipo, sol in altos:
        if sol:
            im.alpha_composite(Image.new('RGBA', (w - 2, 7), (0, 0, 0, 82)), (x + 2, y + h - 6))
        if tipo != 'auto' and tipo not in ref_idx:
            u, uw_t, uh_t = unid[tipo], w // T, h // T
            bh = alto_unid(w, h, tipo)
            filas = uh_t // bh
            oy = y + ((uh_t - filas * bh) * 16) // 2
            for f in range(filas):
                resto, piezas, k = uw_t, [], (x // 16) * 3 + (y // 16) * 5 + f * 7
                while resto > 0:
                    mejor = max([uw for _fr, uw, uh in u if uh == bh and uw <= resto], default=0)
                    if mejor == 0:
                        break
                    cand = [fr for fr, uw, uh in u if uh == bh and uw == mejor]
                    piezas.append((cand[(k + len(piezas)) % len(cand)], mejor))
                    resto -= mejor
                cx, fy = x + (resto * 16) // 2, oy + (f + 1) * bh * 16
                for fr, uw in piezas:
                    spr = refs[fr]
                    im.alpha_composite(spr, (cx, fy - spr.height))
                    cx += uw * 16
            continue
        spr = autos[((x // 16) * 3 + (y // 16) * 7) % len(autos)] if tipo == 'auto' else refs[ref_idx[tipo]]
        im.alpha_composite(spr, (x, y + h - spr.height))
    for p in d['puertas']:
        px, py, tipo = p[0], p[1], p[2]
        if len(p) > 5 and p[5] == 1:   # v1.1: puerta en muro vertical (16 x 40, origen (0, 8))
            im.alpha_composite(fotogramas('spr_tlc_puerta_v_' + tipo)[0 if tipo != 'normal' else 1], (px, py - 8))
        else:
            im.alpha_composite(puertas[tipo][0 if tipo != 'normal' else 1], (px, py))
    # 0.81: instancias con sprite propio (escritorio, PC y cajones de Alan, cajas de munición...).
    for o in d['objetos']:
        spr = sprite_objeto(o[0])
        if spr:
            img, ox, oy = spr
            im.alpha_composite(img, (o[1] - ox, o[2] - oy))
    for e in d['elementos']:
        dr.ellipse((e[2] - 3, e[3] - 3, e[2] + 3, e[3] + 3), outline=(120, 200, 255))
    if luz is not None:   # 0.86: como en el juego: gradacion verdosa, oscuridad verde azulada y circulo de luz
        import numpy as np
        a = np.array(im.convert('RGB')).astype(np.float32) * (np.array((196, 228, 214)) / 255)
        yy, xx = np.mgrid[0:im.height, 0:im.width]
        lx, ly = luz
        dist = np.hypot(xx - lx, (yy - ly) / 0.85)
        claridad = np.clip(1 - dist / 150, 0, 1) ** 0.8 * 0.9 + 0.1
        oscuro = np.array((2, 12, 12), np.float32)
        a = a * claridad[..., None] + oscuro * (1 - claridad[..., None])
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    im = im.crop((x0 * T, y0 * T, (x0 + tw) * T, (y0 + th) * T)).resize((tw * T * esc, th * T * esc), Image.NEAREST)
    destino = gen.RAIZ / 'docs' / f'SALA_{room}.png'
    im.convert('RGB').save(destino)
    return destino


if __name__ == '__main__':
    a = sys.argv[1:]
    luz = (int(a[6]), int(a[7])) if len(a) >= 8 else None   # x y del circulo de luz, en px del mapa
    print(vista(a[0], *(int(v) for v in a[1:5]), *(int(v) for v in a[5:6]), luz=luz))
