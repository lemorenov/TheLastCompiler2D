"""Objetos sueltos y decoración de pared en pixel art (0.79).

El usuario dejó en C:\\Users\\Leonardo\\Desktop\\Objetos 25 imágenes de referencia (tilesets de oficina,
laboratorio, hospital, basura, máquinas expendedoras, puertas, salas oscuras...). Muchas son paquetes con autor
o licencia, así que NO se copia ningún píxel: sirven de guía de qué objetos hacen falta y de la paleta (azules
fríos, metal sucio, madera oscura, sangre). Todo se dibuja aquí desde cero.

Sprites generados:
    spr_tlc_objeto  32 x 32, origen (0, 0). Cada objeto ocupa su huella (ancho x alto en baldosas) desde la
                    esquina superior izquierda y no sobresale (los muros, que se dibujan después, no lo cortan).
    spr_tlc_pared   16 x 16, origen (0, 0). Se dibuja SOBRE la cara de los muros: ventanas, cuadros, relojes,
                    pizarras, rejillas, extintores, señales, grietas y sangre.
Script generado scr_tlc_objetos_datos: tlc_objeto_frame(tipo) y tlc_pared_frame(nombre).
Orden de OBJETOS y PARED = índice del fotograma: solo añadir al final.

Uso: python tools/generar_objetos.py [--check]
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402
from generar_muebles import Lienzo, OUT, oscuro, claro  # noqa: E402

RAIZ = HERE.parent


def el(L, box, fill, outline=OUT):
    ImageDraw.Draw(L.im).ellipse(box, fill=tuple(fill) + (255,), outline=(tuple(outline) + (255,)) if outline else None)


# ------------------------------------------------------------------------------------------------
# Objetos (huella en baldosas, sólido) — pintores sobre un lienzo de 32 x 32
# ------------------------------------------------------------------------------------------------
def silla_oficina(L):
    el(L, (3, 9, 12, 15), (30, 30, 34)); L.r(4, 2, 8, 7, OUT); L.r(5, 3, 6, 5, (46, 50, 60)); L.r(6, 4, 4, 1, (70, 76, 90))
    L.r(7, 9, 2, 3, OUT)


def papelera(L):
    el(L, (3, 4, 12, 14), (70, 76, 80)); el(L, (5, 6, 10, 12), (30, 32, 34), None)
    L.r(6, 7, 3, 2, (214, 210, 194)); L.p(9, 9, (190, 60, 50))


def expendedora_refresco(L):
    L.r(1, 0, 30, 16, OUT); L.r(2, 1, 28, 11, (160, 30, 36)); L.r(2, 12, 28, 3, (110, 18, 24))
    L.r(4, 3, 14, 7, (40, 30, 34)); [L.r(5 + k * 3, 4, 2, 5, c) for k, c in enumerate([(220, 60, 60), (240, 240, 240), (60, 160, 220), (240, 200, 60)])]
    L.r(21, 3, 6, 7, (200, 200, 200)); L.r(22, 4, 4, 1, (60, 220, 120)); L.r(23, 6, 2, 3, (40, 40, 40))


def expendedora_snacks(L):
    L.r(1, 0, 30, 16, OUT); L.r(2, 1, 28, 11, (40, 44, 50)); L.r(2, 12, 28, 3, (26, 28, 32))
    L.r(4, 2, 18, 9, (90, 130, 140))
    for fy in range(3):
        for fx in range(4):
            L.r(5 + fx * 4, 3 + fy * 3, 3, 2, [(220, 180, 60), (200, 60, 60), (80, 160, 80), (230, 120, 40)][(fx + fy) % 4])
    L.r(24, 3, 4, 6, (60, 64, 70)); L.p(25, 4, (240, 60, 60)); L.r(24, 10, 4, 1, (20, 20, 20))


def cafetera(L):
    L.r(2, 2, 12, 13, OUT); L.r(3, 3, 10, 11, (50, 52, 58)); L.r(4, 4, 8, 3, (120, 124, 130)); L.r(6, 9, 4, 3, (30, 30, 30))
    L.r(7, 10, 2, 2, (240, 240, 230)); L.p(11, 5, (240, 60, 60))


def impresora(L):
    L.r(1, 3, 14, 11, OUT); L.r(2, 4, 12, 9, (200, 202, 200)); L.r(3, 5, 10, 3, (120, 124, 126)); L.r(4, 10, 8, 2, (240, 240, 236))
    L.p(12, 5, (80, 220, 120))


def lampara_pie(L):
    el(L, (5, 10, 11, 14), (40, 40, 44)); L.r(7, 5, 2, 7, (60, 60, 64)); el(L, (2, 1, 13, 8), (230, 210, 160)); el(L, (5, 3, 10, 6), (255, 240, 200), None)


def perchero(L):
    el(L, (5, 11, 11, 15), (50, 40, 32)); L.r(7, 2, 2, 11, (80, 60, 44)); L.r(4, 3, 8, 6, (40, 50, 70)); L.r(5, 4, 3, 4, (60, 70, 90))


def sillon(L):
    L.r(0, 1, 16, 14, OUT); L.r(1, 2, 14, 12, (110, 40, 40)); L.r(1, 2, 14, 4, (84, 28, 28)); L.r(1, 2, 3, 12, (84, 28, 28))
    L.r(12, 2, 3, 12, (84, 28, 28)); L.r(5, 7, 6, 5, (130, 52, 50))


def mesa_centro(L):
    L.r(1, 3, 30, 11, OUT); L.r(2, 4, 28, 8, (90, 62, 42)); L.r(2, 12, 28, 1, (60, 40, 28)); L.r(3, 4, 26, 1, (120, 86, 60))
    L.r(5, 6, 6, 4, (200, 60, 50)); L.r(8, 5, 6, 4, (230, 226, 210)); el(L, (20, 6, 25, 10), (230, 230, 224)); L.r(21, 7, 3, 2, (90, 56, 34))


def nevera_mini(L):
    L.r(2, 1, 12, 14, OUT); L.r(3, 2, 10, 12, (200, 204, 206)); L.r(3, 7, 10, 1, (150, 154, 156)); L.r(11, 3, 1, 3, (110, 110, 110))
    L.r(11, 9, 1, 3, (110, 110, 110))


def tv(L):
    L.r(1, 8, 30, 8, OUT); L.r(2, 9, 28, 6, (70, 52, 38))
    L.r(4, 0, 24, 10, OUT); L.r(5, 1, 22, 8, (30, 36, 44))
    for yy in range(2, 8):
        for xx in range(6, 26):
            v = 60 + ((xx * 17 + yy * 11) % 7) * 14
            L.p(xx, yy, (v, v, v + 6))
    L.r(10, 11, 8, 3, (40, 40, 44)); L.p(16, 12, (240, 60, 60))


def contenedor_basura(L):
    L.r(0, 1, 32, 15, OUT); L.r(1, 2, 30, 10, (46, 86, 56)); L.r(1, 12, 30, 3, (30, 60, 38))
    for x in range(3, 30, 4):
        L.r(x, 2, 1, 10, (36, 70, 44))
    L.r(5, 4, 8, 4, (30, 30, 30)); L.r(16, 5, 10, 3, (214, 210, 194)); L.p(20, 6, (120, 16, 20))


def cubo_basura(L):
    el(L, (3, 3, 13, 14), (110, 114, 116)); el(L, (5, 5, 11, 12), (60, 62, 64), None)
    for k in range(3):
        L.r(5 + k * 2, 6, 1, 6, (86, 90, 92))


def bolsas_basura(L):
    el(L, (1, 5, 10, 14), (24, 26, 28)); el(L, (6, 3, 15, 12), (34, 36, 40)); L.p(10, 4, (90, 90, 96)); L.p(4, 7, (80, 80, 86))


def barril(L):
    el(L, (2, 2, 14, 14), (60, 70, 120)); el(L, (4, 4, 12, 12), (40, 50, 96), None); L.r(4, 7, 9, 1, (90, 100, 150))
    el(L, (6, 6, 10, 10), (30, 34, 60), None)


def palet(L):
    L.r(0, 2, 32, 12, OUT); L.r(1, 3, 30, 10, (150, 116, 74))
    for y in (5, 8, 11):
        L.r(1, y, 30, 1, (100, 76, 50))
    L.r(4, 3, 9, 6, (170, 130, 86)); L.r(5, 4, 7, 4, (196, 160, 110)); L.r(18, 4, 10, 7, (160, 124, 80)); L.r(22, 4, 2, 7, (196, 170, 120))


def neumatico(L):
    el(L, (1, 2, 15, 14), (26, 26, 28)); el(L, (5, 5, 11, 11), (60, 62, 66)); el(L, (7, 7, 9, 9), (26, 26, 28), None)


def barrera(L):
    L.r(0, 4, 32, 12, OUT); L.r(1, 5, 30, 7, (180, 180, 172)); L.r(1, 12, 30, 3, (130, 130, 124))
    for x in range(1, 31, 6):
        L.r(x, 6, 3, 5, (220, 180, 40))
        L.r(x + 3, 6, 3, 5, (30, 30, 30))


def suero(L):
    el(L, (4, 11, 12, 15), (100, 104, 110)); L.r(7, 2, 2, 11, (170, 174, 180)); L.r(3, 1, 10, 1, (170, 174, 180))
    L.r(10, 2, 3, 5, (210, 230, 240)); L.r(11, 3, 1, 3, (200, 60, 60)); L.r(11, 7, 1, 4, (200, 60, 60))


def biombo(L):
    L.r(0, 3, 32, 12, OUT)
    for k in range(4):
        L.r(1 + k * 8, 4, 7, 9, (196, 210, 206) if k % 2 == 0 else (176, 190, 186)); L.r(1 + k * 8, 13, 7, 1, (120, 130, 130))
    L.r(18, 7, 4, 3, (120, 16, 20))


def tubo_especimen(L):
    el(L, (1, 1, 15, 15), (60, 70, 76)); el(L, (3, 3, 13, 13), (70, 160, 150), None)
    el(L, (5, 5, 11, 12), (40, 60, 56), None); L.p(6, 4, (190, 240, 230)); L.p(11, 10, (190, 240, 230)); L.p(7, 6, (200, 40, 40))


def caja_madera(L):
    L.r(1, 1, 14, 14, OUT); L.r(2, 2, 12, 12, (150, 110, 64)); L.r(2, 2, 12, 2, (176, 132, 82))
    for k in (5, 9):
        L.r(2, k, 12, 1, (110, 80, 46))
    L.r(2, 2, 1, 12, (110, 80, 46)); L.r(13, 2, 1, 12, (110, 80, 46))
    for k in range(2, 14):
        L.p(k, k, (120, 88, 52))


def maceta_grande(L):
    el(L, (3, 6, 13, 15), (90, 60, 44))
    for cx, cy, r, c in ((6, 5, 5, (40, 96, 52)), (11, 6, 5, (54, 116, 62)), (8, 2, 4, (70, 140, 80)), (9, 8, 4, (34, 84, 44))):
        el(L, (cx - r, cy - r, cx + r, cy + r), c, None)


def escritorio_alan(L):
    """Mesa auxiliar de Alan (2 x 1): portátil, figura de Battle City y foto de Sofía."""
    L.r(0, 2, 32, 14, OUT); L.r(1, 3, 30, 9, (120, 86, 58)); L.r(1, 12, 30, 3, (78, 54, 36))
    L.r(3, 4, 9, 6, (60, 64, 70)); L.r(4, 5, 7, 4, (70, 150, 170))
    L.r(15, 5, 4, 5, (180, 160, 110)); L.r(16, 6, 2, 3, (150, 100, 120))     # foto de Sofía
    L.r(22, 5, 6, 4, (230, 190, 60)); L.r(23, 4, 4, 2, (60, 120, 60))         # tanque de Battle City


def maquina_escribir(L):
    L.r(2, 5, 12, 9, OUT); L.r(3, 6, 10, 7, (60, 40, 40)); L.r(4, 2, 8, 5, (230, 226, 210)); L.r(4, 10, 8, 2, (180, 170, 160))


OBJETOS = [('silla_oficina', 1, 1, silla_oficina, False), ('papelera', 1, 1, papelera, False),
           ('expendedora_refresco', 2, 1, expendedora_refresco, True), ('expendedora_snacks', 2, 1, expendedora_snacks, True),
           ('cafetera', 1, 1, cafetera, True), ('impresora', 1, 1, impresora, True), ('lampara_pie', 1, 1, lampara_pie, False),
           ('perchero', 1, 1, perchero, False), ('sillon_club', 1, 1, sillon, True), ('mesa_centro', 2, 1, mesa_centro, True),
           ('nevera_mini', 1, 1, nevera_mini, True), ('tv', 2, 1, tv, True), ('contenedor_basura', 2, 1, contenedor_basura, True),
           ('cubo_basura', 1, 1, cubo_basura, False), ('bolsas_basura', 1, 1, bolsas_basura, False), ('barril', 1, 1, barril, True),
           ('palet', 2, 1, palet, False), ('neumatico', 1, 1, neumatico, False), ('barrera_jersey', 2, 1, barrera, True),
           ('suero', 1, 1, suero, False), ('biombo', 2, 1, biombo, True), ('tubo_especimen', 1, 1, tubo_especimen, True),
           ('caja_madera', 1, 1, caja_madera, True), ('maceta_grande', 1, 1, maceta_grande, True),
           ('escritorio_alan', 2, 1, escritorio_alan, True), ('maquina_escribir', 1, 1, maquina_escribir, False)]
SOLIDO = {n: s for n, _w, _h, _p, s in OBJETOS}
HUELLA = {n: (w, h) for n, w, h, _p, _s in OBJETOS}


# ------------------------------------------------------------------------------------------------
# Pared (16 x 16 sobre la cara del muro)
# ------------------------------------------------------------------------------------------------
def pared(nombre):
    L = Lienzo(16, 16)
    if nombre in ('ventana_i', 'ventana_d'):
        izq = nombre == 'ventana_i'
        L.r(0, 2, 16, 12, OUT); L.r(0 if izq else 0, 3, 16, 10, (30, 40, 58))
        L.r(1 if izq else 0, 3, 15, 10, (36, 50, 72))
        for k in range(4):
            L.p(3 + k * 3, 4 + k, (90, 110, 140))                                  # lluvia en el cristal
        L.r(15 if izq else 0, 2, 1, 12, (70, 74, 80))                              # parteluz
        L.r(0, 12, 16, 2, (90, 94, 100))
    elif nombre == 'cuadro':
        L.r(3, 3, 10, 9, (110, 80, 40)); L.r(4, 4, 8, 7, (60, 90, 110)); L.r(4, 8, 8, 3, (50, 80, 50)); el(L, (8, 5, 10, 7), (230, 210, 120), None)
    elif nombre == 'cuadro_torcido':
        d = ImageDraw.Draw(L.im); d.polygon([(3, 4), (12, 2), (14, 11), (5, 13)], fill=(110, 80, 40, 255)); d.polygon([(5, 5), (11, 4), (12, 10), (6, 11)], fill=(70, 50, 60, 255))
        L.p(8, 7, (140, 20, 24))
    elif nombre == 'reloj':
        el(L, (3, 2, 13, 12), (220, 220, 214)); L.r(8, 4, 1, 4, OUT); L.r(8, 7, 3, 1, OUT)
    elif nombre == 'pizarra_codigo':
        L.r(0, 2, 16, 11, (180, 184, 180)); L.r(1, 3, 14, 9, (232, 236, 232))
        for k, c in enumerate([(60, 90, 160), (60, 140, 80), (180, 60, 60), (60, 90, 160)]):
            L.r(2 + (k % 2) * 2, 4 + k * 2, 8 - k, 1, c)
    elif nombre == 'corcho':
        L.r(1, 2, 14, 11, (120, 84, 50)); L.r(2, 3, 12, 9, (180, 140, 90))
        for x, y, c in ((3, 4, (240, 230, 120)), (8, 5, (230, 230, 230)), (5, 8, (150, 200, 240)), (10, 8, (240, 160, 160))):
            L.r(x, y, 4, 3, c)
    elif nombre == 'rejilla':
        L.r(3, 4, 10, 8, OUT); L.r(4, 5, 8, 6, (70, 74, 78))
        for y in range(6, 11, 2):
            L.r(4, y, 8, 1, (30, 32, 34))
    elif nombre == 'extintor':
        L.r(6, 2, 4, 11, (190, 40, 40)); L.r(6, 2, 4, 2, (60, 60, 60)); L.r(9, 4, 3, 1, (40, 40, 40)); L.r(7, 6, 2, 3, (230, 230, 230))
    elif nombre == 'salida':
        L.r(1, 4, 14, 7, (30, 130, 70)); L.r(2, 5, 12, 5, (60, 190, 110)); L.r(4, 6, 2, 3, (240, 255, 240)); L.r(7, 7, 5, 1, (240, 255, 240))
    elif nombre == 'grieta':
        d = ImageDraw.Draw(L.im); d.line([(2, 2), (6, 6), (5, 9), (9, 13)], fill=(14, 16, 18, 255)); d.line([(6, 6), (11, 5)], fill=(14, 16, 18, 255))
    elif nombre == 'sangre_pared':
        el(L, (3, 1, 13, 7), (120, 14, 18), None)
        for x, l in ((4, 8), (7, 12), (10, 9), (12, 6)):
            L.r(x, 4, 1, l, (110, 12, 16))
    elif nombre == 'mano_pared':
        el(L, (5, 7, 11, 13), (120, 14, 18), None)
        for k in range(4):
            L.r(5 + k * 2, 2 + (k % 2), 1, 6, (120, 14, 18))
        L.r(11, 8, 3, 1, (120, 14, 18))
    elif nombre == 'aplique':
        L.r(5, 4, 6, 3, (70, 70, 74)); el(L, (4, 6, 11, 11), (250, 230, 170), None)
    elif nombre == 'persiana':
        L.r(0, 2, 16, 12, OUT)
        for y in range(3, 13, 2):
            L.r(1, y, 14, 1, (150, 150, 144))
        L.r(6, 9, 5, 3, (20, 24, 30))                                              # lama rota
    elif nombre == 'senal_bio':
        d = ImageDraw.Draw(L.im); d.polygon([(8, 2), (15, 14), (1, 14)], fill=(230, 190, 40, 255), outline=(20, 20, 20, 255))
        L.r(7, 7, 2, 4, (20, 20, 20)); L.p(7, 12, (20, 20, 20)); L.p(8, 12, (20, 20, 20))
    return L.im


from mapas.paredes import PARED  # noqa: E402  (orden compartido con el generador de mapas)


def objeto(nombre):
    n, w, h, pintor, _s = next(o for o in OBJETOS if o[0] == nombre)
    L = Lienzo(32, 32)
    pintor(L)
    # recorte a la huella: nada sobresale de su hueco
    huella = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    huella.paste(L.im.crop((0, 0, w * 16, h * 16)), (0, 0))
    return huella


def datos_gml():
    lin = ['// GENERADO por tools/generar_objetos.py. No editar a mano.',
           '/// Fotograma de spr_tlc_objeto para un tipo de mueble que es un objeto suelto, o -1.',
           'function tlc_objeto_frame(_tipo) {', '    switch(_tipo) {']
    lin += [f'        case "{n}": return {k};' for k, (n, *_r) in enumerate(OBJETOS)]
    lin += ['    }', '    return -1;', '}',
            '/// Fotograma de spr_tlc_pared por nombre, o -1.', 'function tlc_pared_frame(_n) {', '    switch(_n) {']
    lin += [f'        case "{n}": return {k};' for k, n in enumerate(PARED)]
    lin += ['    }', '    return -1;', '}', '']
    return '\n'.join(lin)


def todo():
    return [objeto(o[0]) for o in OBJETOS], [pared(n) for n in PARED]


def main():
    objs, pars = todo()
    if '--check' not in sys.argv:
        GA.escribir('spr_tlc_objeto', objs, 32, 32, 0, 0)
        GA.escribir('spr_tlc_pared', pars, 16, 16, 0, 0)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_objetos_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_objetos_datos.gml').write_text(datos_gml(), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_objetos_datos')
    print(json.dumps({'generado': '--check' not in sys.argv, 'objetos': len(objs), 'pared': len(pars)}))


if __name__ == '__main__':
    main()
