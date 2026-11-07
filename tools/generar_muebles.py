"""Muebles, accesorios, puertas y caja fuerte en pixel art (0.78). Sustituye a los muebles estirados.

Problema de la 0.77 (reportado por el usuario: «objetos mal hechos, cortados, poca ambientación»):
cada mueble era un sprite de 64 x 48 estirado al tamaño de su hueco (una estantería de 1 x 9 baldosas quedaba
aplastada; una planta de 1 x 1, diminuta). Ahora cada tipo se dibuja en MÓDULOS de 16 x 16 que se repiten sin
deformarse, como un 9-slice:
    0-8   bloque (3 x 3): esquinas, bordes y centro       9-11 fila (1 de alto): izquierda, centro, derecha
    12-14 columna (1 de ancho): arriba, centro, abajo       15   pieza suelta (1 x 1)
Cada tipo se pinta entero a 48x48, 48x16, 16x48 y 16x16 y se corta en módulos; los motivos del interior
tienen periodo de 16 px, así que el centro se repite sin costuras. Vista cenital 3/4: cara frontal más oscura
abajo, contorno oscuro y sombra (la sombra la pone el juego).

Sprites generados (no tocan los provisionales):
    spr_tlc_mueble       16 x 16, 16 fotogramas por tipo (orden de TIPOS; solo añadir al final)
    spr_tlc_accesorio    16 x 16, objetos sobre mesas y bancos (monitor, papeles, taza...)
    spr_tlc_puerta_<tipo>  32 x 56, origen (0, 0): 0 cerrada con cerrojo, 1 cerrada sin cerrojo, 2 abierta
    spr_tlc_caja_fuerte  24 x 48, origen (32, 47) como spr_archivador_alan: 0 cerrada, 1 abierta
Script generado scr_tlc_muebles_datos: tlc_mueble_base(tipo) y tlc_mueble_accesorios(tipo).

Uso: python tools/generar_muebles.py [--check]
"""
import json, math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402

RAIZ = HERE.parent
OUT = (16, 16, 20)


def oscuro(c, k=30):
    return tuple(max(0, v - k) for v in c)


def claro(c, k=30):
    return tuple(min(255, v + k) for v in c)


class Lienzo:
    def __init__(self, w, h):
        self.im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.w, self.h = w, h

    def r(self, x, y, w, h, c, a=255):
        if w <= 0 or h <= 0:
            return
        x0, y0, x1, y1 = max(0, x), max(0, y), min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            for xx in range(x0, x1):
                self.im.putpixel((xx, yy), tuple(c) + (a,))

    def p(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.im.putpixel((x, y), tuple(c) + (255,))

    def borde(self, c=OUT):
        self.r(0, 0, self.w, 1, c); self.r(0, self.h - 1, self.w, 1, c)
        self.r(0, 0, 1, self.h, c); self.r(self.w - 1, 0, 1, self.h, c)


def caja(L, tapa, frente, alto_frente=4, brillo=True):
    """Volumen base: tapa, cara frontal oscura abajo, brillo arriba y contorno."""
    L.r(0, 0, L.w, L.h, tapa)
    L.r(0, L.h - alto_frente, L.w, alto_frente, frente)
    if brillo:
        L.r(1, 1, L.w - 2, 1, claro(tapa, 26))
    L.r(1, L.h - alto_frente - 1, L.w - 2, 1, oscuro(tapa, 18))
    L.borde()


# ------------------------------------------------------------------------------------------------
# Pintores (L = lienzo con el objeto entero). Motivos interiores con periodo de 16 px.
# ------------------------------------------------------------------------------------------------
def mesa(L):
    caja(L, (120, 86, 58), (78, 54, 36))
    for x in range(L.w):
        if x % 16 == 15 and 0 < x < L.w - 1:
            L.r(x, 1, 1, L.h - 6, (104, 72, 48))
    for y in range(3, L.h - 5, 5):
        for x in range(2, L.w - 2):
            if (x + y) % 7 == 0:
                L.p(x, y, (132, 96, 66))


def mostrador(L):
    caja(L, (150, 146, 138), (92, 88, 84), 6)
    L.r(1, 2, L.w - 2, 1, (176, 172, 164))
    for x in range(16, L.w - 1, 16):
        L.r(x, L.h - 6, 1, 5, (70, 66, 64))


def archivo(L):
    caja(L, (112, 118, 120), (74, 80, 84), 6)
    for x in range(L.w):
        if x % 16 == 15 and 0 < x < L.w - 1:
            L.r(x, 1, 1, L.h - 2, (86, 92, 94))
        if x % 16 in (6, 7, 8, 9) and L.h >= 8:
            L.r(x, L.h - 4, 1, 1, (186, 190, 186))
    for y in range(4, L.h - 7, 6):
        L.r(2, y, L.w - 4, 1, (98, 104, 106))


def servidor(L):
    caja(L, (34, 38, 44), (22, 24, 28), 5)
    for y in range(3, L.h - 6, 3):
        for x in range(2, L.w - 2, 2):
            L.p(x, y, (52, 58, 66))
    for x in range(L.w):
        if x % 16 == 3:
            L.p(x, L.h - 3, (80, 220, 120))
        if x % 16 == 6:
            L.p(x, L.h - 3, (230, 170, 60))
        if x % 16 == 10:
            L.p(x, L.h - 3, (80, 220, 120))


def banco(L):
    caja(L, (176, 184, 182), (108, 116, 116))
    for x in range(L.w):
        if x % 16 == 15 and 0 < x < L.w - 1:
            L.r(x, 1, 1, L.h - 6, (156, 164, 162))
    for y in range(8, L.h - 5, 8):
        L.r(2, y, L.w - 4, 1, (160, 168, 166))


def consola(L):
    caja(L, (46, 52, 58), (28, 32, 36), 5)
    for x0 in range(0, L.w, 16):
        L.r(x0 + 2, 2, 12, min(7, L.h - 8), (24, 40, 52))
        L.r(x0 + 3, 3, 10, min(5, L.h - 10), (60, 140, 170))
        L.r(x0 + 3, 4, 10, 1, (100, 190, 210))
        L.p(x0 + 4, L.h - 3, (220, 70, 60)); L.p(x0 + 7, L.h - 3, (240, 200, 70)); L.p(x0 + 10, L.h - 3, (80, 200, 120))


def comedor(L):
    caja(L, (176, 140, 96), (120, 92, 60))
    for x0 in range(0, L.w, 16):
        L.r(x0 + 5, 0, 6, 2, (60, 60, 66))                 # respaldo de silla (borde norte)
        L.r(x0 + 4, 4, 8, 5, (196, 196, 190)) if L.h >= 16 else None   # bandeja
        L.r(x0 + 6, 5, 4, 3, (150, 110, 70)) if L.h >= 16 else None


def cocina(L):
    caja(L, (150, 156, 158), (98, 104, 106), 5)
    for x0 in range(0, L.w, 16):
        if (x0 // 16) % 2 == 0:
            for cx, cy in ((x0 + 5, 5), (x0 + 11, 5)):
                if cy + 3 < L.h - 5:
                    ImageDraw.Draw(L.im).ellipse((cx - 3, cy - 3, cx + 3, cy + 3), outline=(40, 40, 44, 255))
        else:
            L.r(x0 + 3, 3, 10, 6, (120, 140, 150)); L.r(x0 + 4, 4, 8, 4, (90, 110, 120))   # fregadero
        L.r(x0 + 2, L.h - 4, 12, 1, (150, 150, 150))


def taquillas(L):
    caja(L, (74, 96, 88), (52, 70, 64), 8)
    for x in range(L.w):
        if x % 8 == 7 and 0 < x < L.w - 1:
            L.r(x, 1, 1, L.h - 2, (40, 56, 52))
        if x % 8 == 3:
            for y in range(L.h - 7, L.h - 2, 2):
                L.p(x, y, (110, 130, 122))


def banco_vest(L):
    L.r(0, 0, L.w, L.h, (140, 104, 66))
    for y in range(2, L.h, 4):
        L.r(1, y, L.w - 2, 1, (110, 80, 50))
    for x in range(L.w):
        if x % 16 in (2, 13):
            L.r(x, L.h - 2, 1, 2, (40, 36, 34))
    L.borde()


LIBROS = [(150, 40, 40), (40, 80, 140), (60, 120, 70), (190, 160, 70), (120, 60, 120), (200, 200, 190), (90, 60, 40)]


def estante(L):
    L.r(0, 0, L.w, L.h, (70, 52, 36))
    vertical = L.h > L.w
    largo = L.h if vertical else L.w
    for k in range(2, largo - 2):
        c = LIBROS[(k * 5 + (k // 3)) % len(LIBROS)] if k % 16 not in (0, 15) else (54, 40, 28)
        if vertical:
            L.r(2, k, L.w - 4, 1, c)
        else:
            L.r(k, 2, 1, L.h - 4, c)
    L.borde()


def cajas(L):
    for y0 in range(0, L.h, 16):
        for x0 in range(0, L.w, 16):
            L.r(x0 + 1, y0 + 1, 14, 14, (160, 124, 80))
            L.r(x0 + 1, y0 + 11, 14, 4, (120, 90, 58))
            L.r(x0 + 7, y0 + 1, 2, 10, (196, 170, 120))
            L.r(x0 + 1, y0 + 1, 14, 1, OUT); L.r(x0 + 1, y0 + 14, 14, 1, OUT)
            L.r(x0 + 1, y0 + 1, 1, 14, OUT); L.r(x0 + 14, y0 + 1, 1, 14, OUT)


def taller(L):
    caja(L, (104, 80, 56), (64, 48, 34))
    for x0 in range(0, L.w, 16):
        L.r(x0 + 2, 3, 3, 3, (120, 124, 128))     # tornillo de banco / herramientas
        L.r(x0 + 9, 6, 5, 1, (150, 150, 150))
    L.r(1, 1, L.w - 2, 1, (128, 100, 72))


def cctv(L):
    L.r(0, 0, L.w, L.h, (28, 30, 34))
    for y0 in range(0, L.h, 16):
        for x0 in range(0, L.w, 16):
            L.r(x0 + 2, y0 + 2, 12, min(10, L.h - y0 - 4), (54, 60, 66))
            for yy in range(y0 + 3, y0 + min(11, L.h - y0 - 3)):
                for xx in range(x0 + 3, x0 + 13):
                    v = 70 + ((xx * 13 + yy * 7) % 5) * 12
                    L.p(xx, yy, (v - 10, v + 4, v + 14))
    L.borde()


def camilla(L):
    L.r(0, 0, L.w, L.h, (150, 156, 160))
    L.r(2, 2, L.w - 4, L.h - 4, (210, 214, 214))
    L.r(2, 2, L.w - 4, min(5, L.h - 4), (232, 234, 234))
    for y in range(9, L.h - 3, 6):
        L.r(3, y, L.w - 6, 1, (190, 194, 196))
    L.borde()


def capsula(L):
    L.r(0, 0, L.w, L.h, (70, 80, 86))
    L.r(2, 2, L.w - 4, L.h - 4, (70, 150, 160))
    for y0 in range(0, L.h, 16):
        for x0 in range(0, L.w, 16):
            ImageDraw.Draw(L.im).ellipse((x0 + 4, y0 + 3, x0 + 11, y0 + 12), fill=(36, 54, 58, 255))
            L.p(x0 + 12, y0 + 4, (180, 230, 230)); L.p(x0 + 3, y0 + 12, (160, 220, 220))
    L.r(2, 2, 2, L.h - 4, (130, 200, 210))
    L.borde()


def reunion(L):
    caja(L, (78, 52, 36), (52, 34, 24))
    for x in range(3, L.w - 3):
        if x % 16 in (4, 5):
            L.p(x, 2, (120, 86, 60))
    for x0 in range(0, L.w, 16):
        L.r(x0 + 5, 0, 6, 2, (40, 40, 44))
        L.r(x0 + 5, L.h - 2, 6, 2, (40, 40, 44))


def sofa(L):
    L.r(0, 0, L.w, L.h, (52, 92, 96))
    L.r(0, 0, L.w, min(5, L.h), (36, 70, 74))
    for x in range(L.w):
        if x % 16 == 15 and 0 < x < L.w - 1:
            L.r(x, 5, 1, L.h - 6, (40, 76, 80))
    L.r(0, 0, 3, L.h, (40, 76, 80)); L.r(L.w - 3, 0, 3, L.h, (40, 76, 80))
    L.borde()


def planta(L):
    for y0 in range(0, L.h, 16):
        for x0 in range(0, L.w, 16):
            d = ImageDraw.Draw(L.im)
            d.ellipse((x0 + 3, y0 + 4, x0 + 12, y0 + 13), fill=(110, 70, 50, 255), outline=OUT + (255,))
            for cx, cy, rr, c in ((x0 + 6, y0 + 6, 4, (50, 110, 60)), (x0 + 10, y0 + 7, 4, (60, 126, 70)),
                                  (x0 + 8, y0 + 4, 3, (76, 146, 84)), (x0 + 7, y0 + 9, 3, (44, 96, 54))):
                d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c + (255,))


def agua(L):
    for y0 in range(0, L.h, 16):
        for x0 in range(0, L.w, 16):
            L.r(x0 + 3, y0 + 3, 10, 11, (210, 214, 214)); L.r(x0 + 3, y0 + 11, 10, 3, (170, 174, 176))
            ImageDraw.Draw(L.im).ellipse((x0 + 4, y0 + 2, x0 + 11, y0 + 9), fill=(90, 150, 210, 255), outline=OUT + (255,))
            L.p(x0 + 6, y0 + 4, (180, 220, 250))


TIPOS = [('mesa', mesa), ('mostrador', mostrador), ('archivo', archivo), ('servidor', servidor), ('banco', banco),
         ('consola', consola), ('comedor', comedor), ('cocina', cocina), ('taquillas', taquillas),
         ('banco_vest', banco_vest), ('estante', estante), ('cajas', cajas), ('taller', taller), ('cctv', cctv),
         ('camilla', camilla), ('capsula', capsula), ('reunion', reunion), ('sofa', sofa), ('planta', planta), ('agua', agua)]


def modulos(pintor):
    """16 módulos de 16 x 16 a partir del objeto pintado a 48x48, 48x16, 16x48 y 16x16."""
    sal = []
    for (w, h), celdas in (((48, 48), [(c, f) for f in range(3) for c in range(3)]), ((48, 16), [(0, 0), (1, 0), (2, 0)]),
                           ((16, 48), [(0, 0), (0, 1), (0, 2)]), ((16, 16), [(0, 0)])):
        L = Lienzo(w, h)
        pintor(L)
        for c, f in celdas:
            sal.append(L.im.crop((c * 16, f * 16, c * 16 + 16, f * 16 + 16)))
    return sal


# ------------------------------------------------------------------------------------------------
# Accesorios (16 x 16): se colocan sobre mesas, bancos, mostradores y mesas de reuniones.
# ------------------------------------------------------------------------------------------------
def acc(nombre):
    L = Lienzo(16, 16)
    d = ImageDraw.Draw(L.im)
    if nombre == 'monitor':
        L.r(3, 2, 10, 7, OUT); L.r(4, 3, 8, 5, (60, 120, 150)); L.r(4, 3, 8, 1, (110, 170, 190)); L.r(7, 9, 2, 2, OUT)
    elif nombre == 'monitor_roto':
        L.r(3, 2, 10, 7, OUT); L.r(4, 3, 8, 5, (30, 34, 40)); d.line((5, 3, 10, 7), fill=(170, 180, 190, 255)); L.r(7, 9, 2, 2, OUT)
    elif nombre == 'teclado':
        L.r(2, 9, 12, 4, (40, 42, 46)); [L.r(3 + k * 2, 10, 1, 2, (110, 112, 116)) for k in range(6)]
    elif nombre == 'papeles':
        L.r(3, 5, 7, 8, (214, 210, 194)); L.r(6, 3, 7, 8, (230, 226, 210)); [L.r(7, 5 + k * 2, 5, 1, (140, 136, 120)) for k in range(3)]
    elif nombre == 'papeles_sangre':
        L.r(4, 4, 8, 8, (220, 214, 198)); [L.r(5, 6 + k * 2, 6, 1, (140, 136, 120)) for k in range(3)]; d.ellipse((7, 7, 12, 11), fill=(120, 16, 20, 255))
    elif nombre == 'taza':
        d.ellipse((5, 6, 10, 11), fill=(230, 230, 224, 255), outline=OUT + (255,)); L.r(6, 7, 4, 3, (90, 56, 34)); L.r(10, 8, 2, 2, (230, 230, 224))
    elif nombre == 'telefono':
        L.r(4, 6, 8, 6, (40, 42, 46)); L.r(4, 5, 8, 2, (60, 62, 66)); [L.p(6 + k, 9, (150, 150, 150)) for k in range(0, 4, 2)]
    elif nombre == 'lampara':
        d.ellipse((4, 4, 11, 11), fill=(70, 74, 70, 255)); d.ellipse((6, 6, 9, 9), fill=(250, 230, 160, 255))
    elif nombre == 'portatil':
        L.r(3, 3, 10, 6, (60, 64, 70)); L.r(4, 4, 8, 4, (70, 150, 170)); L.r(2, 9, 12, 4, (90, 94, 100))
    elif nombre == 'carpetas':
        L.r(3, 4, 9, 7, (60, 90, 140)); L.r(4, 3, 9, 7, (170, 60, 50)); L.r(5, 2, 9, 7, (200, 170, 70))
    elif nombre == 'bandeja':
        L.r(3, 4, 10, 8, (190, 190, 186)); d.ellipse((5, 5, 10, 10), fill=(220, 220, 214, 255)); L.r(6, 7, 3, 2, (150, 110, 60))
    elif nombre == 'microscopio':
        L.r(5, 10, 7, 3, (60, 62, 66)); L.r(7, 3, 3, 8, (210, 212, 214)); L.r(6, 2, 4, 2, (40, 42, 46))
    elif nombre == 'frascos':
        for cx, c in ((5, (90, 180, 120)), (9, (200, 80, 80)), (12, (90, 140, 210))):
            L.r(cx - 1, 5, 3, 7, c); L.p(cx, 4, (220, 220, 220))
    elif nombre == 'herramientas':
        L.r(2, 6, 9, 2, (150, 150, 156)); L.r(10, 5, 3, 4, (60, 62, 66)); L.r(4, 10, 8, 2, (170, 70, 40))
    elif nombre == 'mano_sangre':
        d.ellipse((5, 6, 11, 12), fill=(120, 16, 20, 230)); [L.r(5 + k * 2, 3, 1, 4, (120, 16, 20)) for k in range(4)]
    elif nombre == 'botella':
        L.r(7, 3, 3, 9, (60, 120, 70)); L.r(8, 1, 1, 2, (60, 120, 70)); L.p(8, 5, (150, 200, 160))
    return L.im


ACCESORIOS = ['monitor', 'monitor_roto', 'teclado', 'papeles', 'papeles_sangre', 'taza', 'telefono', 'lampara', 'portatil',
              'carpetas', 'bandeja', 'microscopio', 'frascos', 'herramientas', 'mano_sangre', 'botella']
# Qué accesorios pueden aparecer sobre cada tipo (el juego elige por posición, de forma determinista).
REGLAS_ACC = {
    'mesa': ['monitor', 'teclado', 'papeles', 'taza', 'telefono', 'lampara', 'portatil', 'carpetas', 'monitor_roto', 'papeles_sangre'],
    'mostrador': ['papeles', 'telefono', 'monitor', 'carpetas', 'taza', 'mano_sangre'],
    'reunion': ['papeles', 'taza', 'portatil', 'carpetas', 'botella', 'papeles_sangre'],
    'comedor': ['taza', 'botella', 'papeles'],
    'banco': ['microscopio', 'frascos', 'papeles', 'monitor', 'frascos', 'mano_sangre'],
    'taller': ['herramientas', 'botella', 'papeles'],
}


# ------------------------------------------------------------------------------------------------
# Puertas (32 x 56, origen 0,0; la hoja ocupa y 10-53 como el sprite provisional) y caja fuerte
# ------------------------------------------------------------------------------------------------
def puerta(tipo, estado):
    """estado: 0 cerrada con cerrojo, 1 cerrada sin cerrojo, 2 abierta."""
    L = Lienzo(32, 56)
    marco = {'normal': (70, 56, 44), 'electronica': (64, 70, 76), 'llave': (66, 54, 40)}[tipo]
    if estado == 2:
        # Abierta: solo el marco (dintel y jambas) y la hoja recogida contra la jamba izquierda. El hueco queda
        # transparente para que Alan y los infectados se vean al cruzar.
        L.r(1, 9, 30, 5, OUT); L.r(2, 10, 28, 3, marco); L.r(2, 10, 28, 1, claro(marco, 30))
        L.r(1, 9, 4, 46, OUT); L.r(2, 10, 2, 44, marco); L.r(27, 9, 4, 46, OUT); L.r(28, 10, 2, 44, marco)
        if tipo == 'electronica':
            L.r(4, 13, 2, 41, (110, 118, 124))
        else:
            L.r(4, 13, 3, 41, claro(marco, 40)); L.r(5, 30, 1, 3, (200, 170, 90))
        return L.im
    L.r(1, 9, 30, 46, OUT); L.r(2, 10, 28, 44, marco); L.r(2, 10, 28, 1, claro(marco, 30))
    if tipo == 'normal':
        hoja = (128, 92, 60)
        L.r(5, 13, 22, 41, hoja); L.r(5, 13, 22, 1, claro(hoja, 26))
        L.r(8, 16, 16, 14, oscuro(hoja, 18)); L.r(8, 34, 16, 16, oscuro(hoja, 18))
        L.r(22, 31, 3, 2, (200, 170, 90))
    elif tipo == 'electronica':
        hoja = (120, 128, 134)
        L.r(5, 13, 22, 41, hoja); L.r(15, 13, 2, 41, (84, 90, 96))
        L.r(7, 18, 6, 6, (70, 120, 140)); L.r(19, 18, 6, 6, (70, 120, 140))      # visores
        L.r(26, 26, 4, 10, (40, 42, 46))                                        # teclado lateral
        L.r(27, 27, 2, 2, (220, 60, 50) if estado == 0 else (80, 220, 120))
        for k in range(3):
            L.r(27, 30 + k * 2, 2, 1, (130, 134, 140))
        L.r(5, 50, 22, 2, (230, 190, 60)); [L.r(6 + k * 4, 50, 2, 2, (40, 40, 40)) for k in range(6)]
    else:
        hoja = (96, 70, 46)
        L.r(5, 13, 22, 41, hoja); L.r(5, 13, 22, 1, claro(hoja, 26))
        for y in range(16, 52, 6):
            L.r(6, y, 20, 1, oscuro(hoja, 16))
        L.r(11, 24, 10, 8, (190, 160, 80)); L.r(12, 25, 8, 6, (150, 120, 56))    # placa del símbolo
        L.r(22, 33, 3, 4, (200, 170, 90)); L.p(23, 35, OUT)
        if estado == 0:
            L.r(21, 38, 5, 3, (60, 60, 64))
    return L.im


def caja_fuerte(abierta):
    """24 x 48 con el origen fuera del lienzo (32, 47), igual que spr_archivador_alan (misma colisión)."""
    L = Lienzo(24, 48)
    L.r(3, 14, 18, 32, OUT); L.r(4, 15, 16, 30, (70, 76, 82)); L.r(4, 15, 16, 2, (110, 116, 120))
    L.r(4, 41, 16, 4, (46, 50, 54))
    if abierta:
        L.r(6, 18, 12, 20, (16, 18, 20)); L.r(4, 18, 3, 20, (96, 100, 106)); L.r(8, 34, 8, 3, (90, 70, 40))
    else:
        L.r(6, 18, 12, 20, (86, 92, 98)); L.r(6, 18, 12, 1, (120, 126, 130))
        ImageDraw.Draw(L.im).ellipse((9, 22, 15, 28), fill=(40, 42, 46, 255), outline=(150, 154, 158, 255))
        L.p(12, 23, (200, 200, 200)); L.r(10, 31, 4, 3, (40, 120, 60)); L.p(11, 32, (90, 230, 120))
    return L.im


def datos_gml():
    lin = ['// GENERADO por tools/generar_muebles.py. No editar a mano.',
           '/// Primer fotograma de spr_tlc_mueble para el tipo (16 modulos por tipo) o -1 si no es modular.',
           'function tlc_mueble_base(_tipo) {', '    switch(_tipo) {']
    for k, (t, _p) in enumerate(TIPOS):
        lin.append(f'        case "{t}": return {k * 16};')
    lin += ['    }', '    return -1;', '}',
            '/// Fotogramas de spr_tlc_accesorio que pueden ir encima de un tipo de mueble.',
            'function tlc_mueble_accesorios(_tipo) {', '    switch(_tipo) {']
    for t, lista in REGLAS_ACC.items():
        lin.append(f'        case "{t}": return [{",".join(str(ACCESORIOS.index(a)) for a in lista)}];')
    lin += ['    }', '    return [];', '}', '']
    return '\n'.join(lin)


def todo():
    frames = []
    for _t, pintor in TIPOS:
        frames += modulos(pintor)
    accs = [acc(a) for a in ACCESORIOS]
    puertas = {t: [puerta(t, e) for e in range(3)] for t in ('normal', 'electronica', 'llave')}
    caja = [caja_fuerte(False), caja_fuerte(True)]
    return frames, accs, puertas, caja


def hoja(destino):
    """docs/MUEBLES_078.png: catálogo de muebles modulares, puertas, caja fuerte y accesorios."""
    import vista_sala
    frames, accs, puertas, caja = todo()
    im = Image.new('RGBA', (1000, 770), (58, 62, 60, 255)); d = ImageDraw.Draw(im)
    x, y = 8, 8
    for k, (t, _p) in enumerate(TIPOS):
        cel = Image.new('RGBA', (80, 48), (70, 74, 72, 255))
        w, h = {'estante': (16, 48), 'planta': (32, 16), 'agua': (32, 16)}.get(t, (64, 16) if t in ('banco_vest', 'archivo', 'servidor', 'taquillas') else (64, 32))
        vista_sala.modular(cel, 4, 4, w, h, k * 16, frames, accs, [ACCESORIOS.index(a) for a in REGLAS_ACC.get(t, [])])
        im.alpha_composite(cel.resize((160, 96), Image.NEAREST), (x, y)); d.text((x + 2, y + 96), t, fill=(240, 230, 200))
        x += 170
        if x > 830:
            x, y = 8, y + 116
    y += 10; x = 8
    for t, fr in puertas.items():
        for f in fr:
            im.alpha_composite(f.resize((64, 112), Image.NEAREST), (x, y)); x += 70
        d.text((x - 210, y + 114), 'puerta ' + t + ' (cerrojo / libre / abierta)', fill=(240, 230, 200)); x += 20
    for f in caja:
        im.alpha_composite(f.resize((48, 96), Image.NEAREST), (x, y + 10)); x += 54
    d.text((x - 110, y + 114), 'caja fuerte', fill=(240, 230, 200))
    y += 140; x = 8
    for k, a in enumerate(accs):
        im.alpha_composite(a.resize((48, 48), Image.NEAREST), (x, y)); d.text((x, y + 50), ACCESORIOS[k][:9], fill=(220, 220, 220)); x += 60
    im.convert('RGB').save(destino)


def main():
    frames, accs, puertas, caja = todo()
    assert len(frames) == 16 * len(TIPOS)
    if '--check' not in sys.argv:
        GA.escribir('spr_tlc_mueble', frames, 16, 16, 0, 0)
        GA.escribir('spr_tlc_accesorio', accs, 16, 16, 8, 8)
        for t, fr in puertas.items():
            GA.escribir(f'spr_tlc_puerta_{t}', fr, 32, 56, 0, 0)
        GA.escribir('spr_tlc_caja_fuerte', caja, 24, 48, 32, 47)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_muebles_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_muebles_datos.gml').write_text(datos_gml(), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_muebles_datos')
        hoja(RAIZ / 'docs' / 'MUEBLES_078.png')
    print(json.dumps({'generado': '--check' not in sys.argv, 'tipos': len(TIPOS), 'modulos': len(frames),
                      'accesorios': len(accs), 'puertas': 3, 'caja_fuerte': 2}))


if __name__ == '__main__':
    main()
