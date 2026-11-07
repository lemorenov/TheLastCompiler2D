"""Sprites de decoracion (pixel art procedural): genera spr_tlc_deco y una hoja de muestra.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/generar_decoracion.py           genera el sprite, lo registra y escribe docs/DECORACION.png
    python tools/generar_decoracion.py --check   solo dibuja en memoria y comprueba el catalogo

Cada fotograma es de 48 x 48 px con origen en el centro. Todo se dibuja con Pillow y una semilla fija:
volver a generar produce exactamente los mismos PNG (identificadores deterministas, sin cambios espurios).
El orden de CATALOGO es el indice del fotograma; NO reordenar: solo anadir al final.
"""
import json, math, random, sys, uuid
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
S = 48
NOMBRE = 'spr_tlc_deco'

# Paleta comun (apagada, de terror): sangre seca, papel sucio, metal, plastico.
SANGRE = [(70, 6, 10), (104, 12, 16), (140, 22, 24), (176, 46, 44)]
PAPEL = [(150, 146, 128), (188, 184, 166), (214, 210, 194)]
METAL = [(52, 58, 62), (86, 94, 98), (130, 138, 140), (176, 184, 184)]
NEGRO = (16, 18, 20)


def rng(nombre):
    return random.Random(nombre)


def blob(d, cx, cy, r, color, R, puntos=14, irregular=0.35, alfa=255):
    pts = []
    for i in range(puntos):
        a = 2 * math.pi * i / puntos
        rr = r * (1 - irregular / 2 + irregular * R.random())
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.8))
    d.polygon(pts, fill=color + (alfa,))


def gotas(d, cx, cy, n, dist, color, R, tam=(1, 2)):
    for _ in range(n):
        a = R.random() * 2 * math.pi
        rr = dist * (0.4 + 0.6 * R.random())
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        t = R.randint(*tam)
        d.ellipse((x - t, y - t, x + t, y + t), fill=color + (235,))


def rect(d, x, y, w, h, color, alfa=255):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=color + (alfa,))


def charco_sangre(d, R, grande=True):
    r = 15 if grande else 11
    blob(d, 24, 25, r + 2, SANGRE[0], R, alfa=230)
    blob(d, 24, 24, r, SANGRE[1], R, alfa=235)
    blob(d, 21, 21, r * 0.45, SANGRE[2], R, alfa=220)
    d.point((18, 18), fill=SANGRE[3] + (255,))
    d.point((19, 18), fill=SANGRE[3] + (255,))
    gotas(d, 24, 24, 6, r + 6, SANGRE[1], R)


def salpicadura(d, R):
    blob(d, 24, 24, 7, SANGRE[1], R, alfa=235)
    for _ in range(7):
        a = R.random() * 2 * math.pi
        L = 8 + R.random() * 12
        x2, y2 = 24 + math.cos(a) * L, 24 + math.sin(a) * L
        d.line((24, 24, x2, y2), fill=SANGRE[1] + (230,), width=2)
        d.ellipse((x2 - 1.5, y2 - 1.5, x2 + 1.5, y2 + 1.5), fill=SANGRE[2] + (240,))
    gotas(d, 24, 24, 12, 20, SANGRE[2], R, (0, 1))


def arrastre(d, R):
    for i in range(4, 44):
        w = 5 + 3 * math.sin(i / 5) + R.random() * 2
        a = 200 - abs(i - 24) * 3
        d.line((i, 24 - w / 2, i, 24 + w / 2), fill=SANGRE[1] + (max(80, int(a)),))
        if R.random() < 0.25:
            d.point((i, 24 - w / 2 - 1), fill=SANGRE[0] + (200,))
    blob(d, 40, 24, 5, SANGRE[0], R, alfa=220)
    for i in range(6, 40, 6):
        d.line((i, 22, i + 3, 23), fill=SANGRE[2] + (160,))


def huellas(d, R):
    for k, (x, y) in enumerate([(10, 34), (18, 24), (26, 32), (34, 20), (40, 28)]):
        a = 220 - k * 30
        d.ellipse((x - 2, y - 4, x + 2, y + 2), fill=SANGRE[1] + (a,))
        d.ellipse((x - 2, y + 3, x + 1, y + 6), fill=SANGRE[1] + (a,))


def huella_mano(d, R):
    blob(d, 24, 28, 6, SANGRE[1], R, irregular=0.2, alfa=235)
    for k, (dx, L) in enumerate([(-6, 7), (-2, 9), (2, 9), (6, 7)]):
        d.line((24 + dx, 24, 24 + dx * 1.2, 24 - L), fill=SANGRE[1] + (235,), width=2)
    d.line((18, 28, 13, 24), fill=SANGRE[1] + (235,), width=2)
    for i in range(4):
        x = 20 + i * 3
        d.line((x, 34, x + R.randint(-1, 1), 34 + R.randint(3, 8)), fill=SANGRE[0] + (220,))


def hoja(d, x, y, ang, R, sucia=False):
    c, s = math.cos(ang), math.sin(ang)
    pts = [(x + c * dx - s * dy, y + s * dx + c * dy) for dx, dy in [(-5, -7), (5, -7), (5, 7), (-5, 7)]]
    d.polygon(pts, fill=R.choice(PAPEL) + (255,), outline=(110, 106, 92, 255))
    for k in range(-4, 5, 3):
        a = (x + c * -3 - s * k, y + s * -3 + c * k)
        b = (x + c * 3 - s * k, y + s * 3 + c * k)
        d.line((a, b), fill=(96, 98, 110, 200))
    if sucia:
        d.ellipse((x - 2, y + 1, x + 2, y + 4), fill=SANGRE[1] + (200,))


def papeles(d, R, n=5, sucia=False):
    for i in range(n):
        hoja(d, 10 + R.random() * 28, 10 + R.random() * 28, R.random() * math.pi, R, sucia and i == 0)


def folletos(d, R):
    for i in range(4):
        x, y = 12 + R.random() * 24, 12 + R.random() * 24
        a = R.random() * math.pi
        c, s = math.cos(a), math.sin(a)
        pts = [(x + c * dx - s * dy, y + s * dx + c * dy) for dx, dy in [(-4, -6), (4, -6), (4, 6), (-4, 6)]]
        d.polygon(pts, fill=(40, 120, 110, 255), outline=(20, 60, 56, 255))
        d.line(((x - s * -3), (y + c * -3), (x - s * -1), (y + c * -1)), fill=(220, 214, 190, 255))


def cristales(d, R):
    for _ in range(18):
        x, y = 8 + R.random() * 32, 8 + R.random() * 32
        a = R.random() * 6.28
        L = 2 + R.random() * 4
        pts = [(x, y), (x + math.cos(a) * L, y + math.sin(a) * L), (x + math.cos(a + 1.9) * L * 0.6, y + math.sin(a + 1.9) * L * 0.6)]
        d.polygon(pts, fill=(170, 196, 206, 190), outline=(220, 236, 240, 230))


def charco_agua(d, R):
    blob(d, 24, 25, 17, (40, 58, 70), R, alfa=170)
    blob(d, 24, 24, 13, (64, 88, 104), R, alfa=150)
    d.line((15, 19, 24, 18), fill=(180, 200, 210, 160))
    d.line((26, 29, 31, 28), fill=(150, 170, 184, 130))


def aceite(d, R):
    blob(d, 24, 25, 15, (12, 12, 14), R, alfa=210)
    blob(d, 22, 23, 6, (40, 30, 60), R, alfa=120)
    blob(d, 28, 27, 4, (30, 56, 52), R, alfa=110)


def casquillos(d, R):
    for _ in range(9):
        x, y = 10 + R.random() * 28, 10 + R.random() * 28
        a = R.random() * 6.28
        c, s = math.cos(a) * 2.5, math.sin(a) * 2.5
        d.line((x - c, y - s, x + c, y + s), fill=(196, 160, 72, 255), width=2)
        d.point((x + c, y + s), fill=(240, 214, 130, 255))


def vendas(d, R):
    for _ in range(3):
        x, y = 12 + R.random() * 24, 14 + R.random() * 20
        pts = [(x + i * 2, y + math.sin(i / 1.5 + R.random()) * 3) for i in range(9)]
        d.line(pts, fill=(214, 210, 196, 255), width=3)
        d.ellipse((x + 4, y - 2, x + 10, y + 3), fill=SANGRE[1] + (220,))


def jeringas(d, R):
    for _ in range(3):
        x, y = 12 + R.random() * 22, 12 + R.random() * 22
        a = R.random() * 6.28
        c, s = math.cos(a), math.sin(a)
        d.line((x, y, x + c * 10, y + s * 10), fill=(220, 226, 230, 255), width=2)
        d.line((x + c * 10, y + s * 10, x + c * 14, y + s * 14), fill=(150, 160, 170, 255))
        d.point((x + c * 4, y + s * 4), fill=SANGRE[2] + (255,))
    for _ in range(6):
        x, y = 10 + R.random() * 28, 10 + R.random() * 28
        d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=R.choice([(220, 220, 220), (200, 120, 90), (120, 160, 200)]) + (255,))


def cables(d, R):
    for color in [(30, 30, 34), (60, 40, 30), (40, 70, 110), (120, 40, 30)]:
        pts, x, y = [], 4, 10 + R.random() * 28
        for i in range(10):
            pts.append((x, y))
            x += 4 + R.random() * 2
            y += R.uniform(-6, 6)
            y = max(6, min(42, y))
        d.line(pts, fill=color + (255,), width=2)
    d.rectangle((20, 20, 27, 25), fill=(70, 74, 78, 255), outline=NEGRO + (255,))


def escombros(d, R):
    blob(d, 24, 26, 16, (90, 90, 86), R, alfa=90)
    for _ in range(4):
        x, y = 10 + R.random() * 26, 10 + R.random() * 26
        w, h = R.randint(6, 12), R.randint(5, 9)
        rect(d, x, y, w, h, (176, 174, 164))
        d.rectangle((x, y, x + w - 1, y + h - 1), outline=(120, 118, 110, 255))
        d.point((x + 2, y + 2), fill=(140, 138, 130, 255))
    for _ in range(14):
        x, y = 6 + R.random() * 36, 6 + R.random() * 36
        d.point((x, y), fill=(150, 148, 140, 255))


def neumaticos(d, R):
    for off in (-7, 7):
        pts = [(2 + i * 4, 24 + off + math.sin(i / 3) * 5) for i in range(12)]
        d.line(pts, fill=(14, 14, 16, 170), width=4)


def quemadura(d, R):
    blob(d, 24, 25, 17, (20, 18, 16), R, alfa=170)
    blob(d, 24, 24, 9, (8, 8, 8), R, alfa=210)
    for _ in range(8):
        x, y = 12 + R.random() * 24, 12 + R.random() * 24
        d.point((x, y), fill=(200, 90, 30, 200))


def silla_volcada(d, R):
    d.ellipse((12, 30, 36, 40), fill=(28, 30, 34, 255))
    for a in range(5):
        ang = a * 2 * math.pi / 5
        d.line((24, 35, 24 + math.cos(ang) * 11, 35 + math.sin(ang) * 4), fill=METAL[1] + (255,), width=2)
    d.line((24, 34, 24, 24), fill=METAL[2] + (255,), width=2)
    d.rounded_rectangle((11, 10, 37, 24), radius=4, fill=(34, 38, 44, 255), outline=NEGRO + (255,))
    d.rounded_rectangle((14, 12, 34, 20), radius=3, fill=(52, 56, 64, 255))
    d.line((15, 13, 30, 13), fill=(80, 86, 96, 255))


def monitor_roto(d, R):
    d.rectangle((8, 12, 40, 34), fill=(22, 24, 28, 255), outline=NEGRO + (255,))
    d.rectangle((11, 15, 37, 31), fill=(18, 30, 38, 255))
    for _ in range(5):
        x, y = 24 + R.uniform(-3, 3), 23 + R.uniform(-3, 3)
        a = R.random() * 6.28
        d.line((x, y, x + math.cos(a) * 14, y + math.sin(a) * 8), fill=(170, 196, 206, 220))
    d.rectangle((20, 34, 28, 38), fill=METAL[1] + (255,))
    d.rectangle((16, 38, 32, 40), fill=METAL[0] + (255,))


def caja_carton(d, R):
    d.rectangle((10, 12, 36, 34), fill=(130, 96, 60, 255), outline=(70, 50, 30, 255))
    d.polygon([(10, 12), (4, 6), (16, 6), (22, 12)], fill=(150, 112, 72, 255), outline=(70, 50, 30, 255))
    d.polygon([(36, 12), (42, 4), (32, 6), (26, 12)], fill=(150, 112, 72, 255), outline=(70, 50, 30, 255))
    d.rectangle((14, 15, 32, 31), fill=(70, 50, 32, 255))
    for i in range(3):
        rect(d, 15 + i * 6, 16 + i, 5, 12, PAPEL[1])
    hoja(d, 38, 38, 0.6, R)
    hoja(d, 30, 41, 1.9, R)


def bolsa_basura(d, R):
    blob(d, 24, 28, 14, (14, 16, 18), R, irregular=0.25)
    blob(d, 22, 26, 11, (30, 32, 36), R, irregular=0.25)
    d.line((17, 20, 23, 24), fill=(60, 64, 70, 255))
    d.line((27, 22, 30, 30), fill=(54, 58, 64, 255))
    d.polygon([(22, 12), (26, 12), (28, 17), (20, 17)], fill=(24, 26, 30, 255))
    d.point((18, 24), fill=(90, 96, 104, 255))


def senal_mojado(d, R):
    d.polygon([(24, 6), (40, 40), (8, 40)], fill=(214, 182, 30, 255), outline=(110, 90, 10, 255))
    d.polygon([(24, 14), (34, 36), (14, 36)], fill=(232, 204, 50, 255))
    d.rectangle((22, 20, 25, 30), fill=NEGRO + (255,))
    d.ellipse((21, 31, 26, 35), fill=NEGRO + (255,))


def cono(d, R):
    d.rectangle((10, 34, 38, 40), fill=(30, 30, 32, 255))
    d.polygon([(24, 6), (34, 36), (14, 36)], fill=(214, 92, 30, 255), outline=(110, 40, 10, 255))
    d.polygon([(20, 18), (28, 18), (30, 24), (18, 24)], fill=(220, 220, 214, 255))


def biorriesgo(d, R):
    d.rounded_rectangle((12, 10, 36, 38), radius=3, fill=(150, 24, 24, 255), outline=(70, 8, 8, 255))
    d.rectangle((12, 10, 36, 15), fill=(110, 16, 16, 255))
    d.ellipse((19, 20, 29, 30), outline=(240, 220, 60, 255), width=2)
    d.ellipse((22, 23, 26, 27), fill=(240, 220, 60, 255))
    for a in range(3):
        ang = a * 2.094 - 1.57
        d.line((24, 25, 24 + math.cos(ang) * 7, 25 + math.sin(ang) * 7), fill=(240, 220, 60, 255), width=2)


def hazmat(d, R):
    blob(d, 24, 26, 14, (180, 160, 40), R, irregular=0.3)
    blob(d, 22, 24, 9, (210, 190, 60), R, irregular=0.3)
    d.ellipse((16, 10, 30, 22), fill=(190, 170, 50, 255), outline=(110, 96, 20, 255))
    d.ellipse((19, 13, 27, 19), fill=(40, 60, 70, 255))
    d.line((20, 14, 24, 13), fill=(150, 180, 190, 255))
    d.line((8, 30, 14, 26), fill=(180, 160, 40, 255), width=4)
    d.line((34, 26, 42, 34), fill=(180, 160, 40, 255), width=4)
    d.ellipse((30, 32, 36, 37), fill=SANGRE[1] + (210,))


def maletin(d, R):
    d.rectangle((8, 16, 40, 36), fill=(66, 40, 26, 255), outline=(30, 18, 12, 255))
    d.rectangle((8, 16, 40, 21), fill=(86, 54, 34, 255))
    d.rectangle((20, 12, 28, 16), outline=(30, 18, 12, 255), width=2)
    rect(d, 12, 23, 10, 12, PAPEL[2])
    rect(d, 24, 24, 12, 10, PAPEL[1])
    d.point((36, 18), fill=(200, 180, 100, 255))


def planta_muerta(d, R):
    d.polygon([(14, 30), (26, 24), (32, 36), (20, 42)], fill=(110, 70, 50, 255), outline=(60, 36, 24, 255))
    blob(d, 33, 22, 8, (52, 44, 30), R, alfa=230)
    for _ in range(6):
        x, y = 26 + R.random() * 16, 12 + R.random() * 14
        d.line((30, 26, x, y), fill=(90, 80, 40, 255))
        d.ellipse((x - 2, y - 1, x + 2, y + 1), fill=(110, 100, 50, 255))
    blob(d, 14, 38, 6, (50, 40, 30), R, alfa=200)


def dispensador(d, R):
    d.rectangle((6, 18, 30, 30), fill=(200, 204, 206, 255), outline=(90, 94, 96, 255))
    d.ellipse((28, 16, 42, 32), fill=(70, 120, 170, 200), outline=(40, 80, 120, 255))
    blob(d, 18, 38, 9, (50, 74, 94), R, alfa=150)
    d.rectangle((10, 21, 14, 26), fill=(60, 64, 68, 255))


def cpu(d, R):
    d.rectangle((14, 8, 34, 40), fill=(36, 38, 42, 255), outline=NEGRO + (255,))
    d.rectangle((17, 11, 31, 16), fill=(60, 64, 70, 255))
    d.ellipse((22, 30, 26, 34), fill=(120, 30, 30, 255))
    for i in range(4):
        d.line((17, 20 + i * 2, 31, 20 + i * 2), fill=(24, 26, 28, 255))


def extintor(d, R):
    d.rounded_rectangle((18, 12, 30, 40), radius=5, fill=(170, 24, 22, 255), outline=(80, 10, 10, 255))
    d.rectangle((20, 8, 28, 12), fill=(40, 40, 44, 255))
    d.line((28, 10, 38, 20), fill=(30, 30, 32, 255), width=2)
    d.rectangle((20, 20, 28, 28), fill=(220, 214, 190, 255))
    d.line((15, 16, 21, 16), fill=(40, 40, 44, 255), width=2)


def camilla(d, R):
    d.rectangle((6, 14, 42, 34), fill=(150, 156, 160, 255), outline=METAL[0] + (255,))
    d.rectangle((8, 16, 40, 32), fill=(200, 206, 204, 255))
    d.rectangle((8, 16, 16, 32), fill=(214, 218, 216, 255))
    blob(d, 26, 24, 7, SANGRE[1], R, alfa=230)
    blob(d, 30, 27, 4, SANGRE[0], R, alfa=220)
    for x in (6, 42):
        for y in (14, 34):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=NEGRO + (255,))
    d.line((40, 30, 44, 42), fill=SANGRE[1] + (200,), width=2)


def bolsa_cadaver(d, R):
    d.rounded_rectangle((6, 16, 42, 32), radius=7, fill=(20, 22, 24, 255), outline=(6, 6, 8, 255))
    d.line((10, 24, 38, 24), fill=(70, 74, 78, 255))
    d.ellipse((8, 19, 16, 29), fill=(28, 30, 34, 255))
    d.line((14, 20, 34, 21), fill=(40, 44, 48, 255))
    d.rectangle((36, 22, 39, 26), fill=(170, 170, 160, 255))


def cadaver_cubierto(d, R):
    blob(d, 26, 28, 16, SANGRE[0], R, alfa=210)
    d.rounded_rectangle((6, 14, 40, 32), radius=6, fill=(196, 194, 182, 255), outline=(120, 118, 106, 255))
    d.ellipse((6, 15, 16, 29), fill=(206, 204, 192, 255))
    blob(d, 22, 22, 5, SANGRE[1], R, alfa=200)
    blob(d, 30, 27, 3, SANGRE[2], R, alfa=200)
    d.line((38, 24, 44, 23), fill=(150, 120, 100, 255), width=3)
    d.point((44, 22), fill=(130, 100, 84, 255))


def barricada(d, R):
    for i, y in enumerate((12, 21, 30)):
        a = R.uniform(-0.25, 0.25)
        c, s = math.cos(a), math.sin(a)
        pts = [(24 + c * dx - s * dy, y + s * dx + c * dy) for dx, dy in [(-20, -3), (20, -3), (20, 3), (-20, 3)]]
        d.polygon(pts, fill=(118, 86, 52, 255), outline=(60, 40, 22, 255))
        d.point((24 - 16 * c, y - 16 * s), fill=(160, 160, 160, 255))
        d.point((24 + 16 * c, y + 16 * s), fill=(160, 160, 160, 255))
    d.rectangle((6, 36, 20, 42), fill=(70, 74, 78, 255))


def teclado(d, R):
    d.rectangle((6, 22, 34, 32), fill=(40, 42, 46, 255), outline=NEGRO + (255,))
    for yy in (24, 27, 30):
        for xx in range(8, 33, 3):
            d.point((xx, yy), fill=(90, 94, 100, 255))
    d.ellipse((34, 10, 42, 18), fill=(220, 214, 200, 255), outline=(120, 110, 100, 255))
    d.ellipse((36, 12, 40, 16), fill=(60, 36, 20, 255))
    blob(d, 30, 16, 5, (60, 36, 20), R, alfa=160)


def carrito(d, R):
    d.rectangle((8, 14, 32, 36), fill=(60, 70, 120, 255), outline=(30, 34, 60, 255))
    d.ellipse((30, 16, 42, 30), fill=(170, 160, 40, 255), outline=(90, 84, 20, 255))
    d.line((36, 10, 36, 22), fill=METAL[2] + (255,), width=2)
    rect(d, 12, 18, 6, 6, (200, 200, 210))
    rect(d, 20, 18, 6, 8, (60, 160, 80))
    blob(d, 20, 40, 7, (50, 74, 94), R, alfa=140)


# Orden = indice del fotograma. NO reordenar; anadir solo al final.
# (nombre, capa) — capa 0: en el suelo, bajo los muebles; capa 1: objeto, sobre los muebles.
CATALOGO = [
    ('sangre_charco', 0, lambda d, R: charco_sangre(d, R, True)),
    ('sangre_charco_p', 0, lambda d, R: charco_sangre(d, R, False)),
    ('sangre_salpicadura', 0, salpicadura),
    ('sangre_arrastre', 0, arrastre),
    ('huellas_sangre', 0, huellas),
    ('papeles', 0, lambda d, R: papeles(d, R)),
    ('papeles_sangre', 0, lambda d, R: papeles(d, R, 4, True)),
    ('cristales', 0, cristales),
    ('charco_agua', 0, charco_agua),
    ('mancha_aceite', 0, aceite),
    ('casquillos', 0, casquillos),
    ('vendas_sangre', 0, vendas),
    ('jeringas', 0, jeringas),
    ('cables', 0, cables),
    ('escombros', 0, escombros),
    ('marcas_neumatico', 0, neumaticos),
    ('huella_mano', 0, huella_mano),
    ('folletos', 0, folletos),
    ('quemadura', 0, quemadura),
    ('silla_volcada', 1, silla_volcada),
    ('monitor_roto', 1, monitor_roto),
    ('caja_carton', 1, caja_carton),
    ('bolsa_basura', 1, bolsa_basura),
    ('senal_mojado', 1, senal_mojado),
    ('cono', 1, cono),
    ('biorriesgo', 1, biorriesgo),
    ('traje_hazmat', 1, hazmat),
    ('maletin', 1, maletin),
    ('planta_muerta', 1, planta_muerta),
    ('dispensador_volcado', 1, dispensador),
    ('cpu', 1, cpu),
    ('extintor', 1, extintor),
    ('camilla_sangre', 1, camilla),
    ('bolsa_cadaver', 1, bolsa_cadaver),
    ('cadaver_cubierto', 1, cadaver_cubierto),
    ('barricada', 1, barricada),
    ('teclado_cafe', 1, teclado),
    ('carrito_limpieza', 1, carrito),
]
INDICE = {n: i for i, (n, _c, _f) in enumerate(CATALOGO)}
CAPA = {n: c for n, c, _f in CATALOGO}


def dibujar(nombre, funcion):
    from PIL import Image, ImageDraw   # solo al dibujar: generar_mapas importa el catalogo sin Pillow
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    funcion(ImageDraw.Draw(im), rng(nombre))
    return im


def uid(*partes):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'tlc/' + '/'.join(partes)))


def escribir_sprite(imagenes):
    carpeta = WORK / 'sprites' / NOMBRE
    if carpeta.exists():
        for p in sorted(carpeta.rglob('*'), reverse=True):
            p.unlink() if p.is_file() else p.rmdir()
    (carpeta / 'layers').mkdir(parents=True, exist_ok=True)
    capa = uid(NOMBRE, 'capa')
    frames, claves = [], []
    for i, (nombre, im) in enumerate(imagenes):
        f = uid(NOMBRE, nombre)
        im.save(carpeta / (f + '.png'))
        (carpeta / 'layers' / f).mkdir()
        im.save(carpeta / 'layers' / f / (capa + '.png'))
        frames.append({'$GMSpriteFrame': 'v1', '%Name': f, 'name': f, 'resourceType': 'GMSpriteFrame', 'resourceVersion': '2.0'})
        claves.append({'$Keyframe<SpriteFrameKeyframe>': '', 'Channels': {'0': {
            '$SpriteFrameKeyframe': '', 'Id': {'name': f, 'path': f'sprites/{NOMBRE}/{NOMBRE}.yy'},
            'resourceType': 'SpriteFrameKeyframe', 'resourceVersion': '2.0'}},
            'Disabled': False, 'id': uid(NOMBRE, nombre, 'clave'), 'IsCreationKey': False, 'Key': float(i), 'Length': 1.0,
            'resourceType': 'Keyframe<SpriteFrameKeyframe>', 'resourceVersion': '2.0', 'Stretch': False})
    yy = {
        '$GMSprite': 'v2', '%Name': NOMBRE, 'bboxMode': 0, 'bbox_bottom': S - 1, 'bbox_left': 0, 'bbox_right': S - 1, 'bbox_top': 0,
        'collisionKind': 1, 'collisionTolerance': 0, 'DynamicTexturePage': False, 'edgeFiltering': False, 'For3D': False,
        'frames': frames, 'gridX': 0, 'gridY': 0, 'height': S, 'HTile': False,
        'layers': [{'$GMImageLayer': '', '%Name': capa, 'blendMode': 0, 'displayName': 'default', 'isLocked': False, 'name': capa,
                    'opacity': 100.0, 'resourceType': 'GMImageLayer', 'resourceVersion': '2.0', 'visible': True}],
        'name': NOMBRE, 'nineSlice': None, 'origin': 4,
        'parent': {'name': 'TheLastCompiler2D', 'path': 'TheLastCompiler2D.yyp'},
        'preMultiplyAlpha': False, 'resourceType': 'GMSprite', 'resourceVersion': '2.0',
        'sequence': {
            '$GMSequence': 'v1', '%Name': NOMBRE, 'autoRecord': True, 'backdropHeight': 768, 'backdropImageOpacity': 0.5,
            'backdropImagePath': '', 'backdropWidth': 1366, 'backdropXOffset': 0.0, 'backdropYOffset': 0.0,
            'events': {'$KeyframeStore<MessageEventKeyframe>': '', 'Keyframes': [], 'resourceType': 'KeyframeStore<MessageEventKeyframe>', 'resourceVersion': '2.0'},
            'eventStubScript': None, 'eventToFunction': {}, 'length': float(len(imagenes)), 'lockOrigin': False,
            'moments': {'$KeyframeStore<MomentsEventKeyframe>': '', 'Keyframes': [], 'resourceType': 'KeyframeStore<MomentsEventKeyframe>', 'resourceVersion': '2.0'},
            'name': NOMBRE, 'playback': 1, 'playbackSpeed': 0.0, 'playbackSpeedType': 0, 'resourceType': 'GMSequence', 'resourceVersion': '2.0',
            'showBackdrop': True, 'showBackdropImage': False, 'timeUnits': 1,
            'tracks': [{'$GMSpriteFramesTrack': '', 'builtinName': 0, 'events': [], 'inheritsTrackColour': True, 'interpolation': 1,
                        'isCreationTrack': False,
                        'keyframes': {'$KeyframeStore<SpriteFrameKeyframe>': '', 'Keyframes': claves,
                                      'resourceType': 'KeyframeStore<SpriteFrameKeyframe>', 'resourceVersion': '2.0'},
                        'modifiers': [], 'name': 'frames', 'resourceType': 'GMSpriteFramesTrack', 'resourceVersion': '2.0',
                        'spriteId': None, 'trackColour': 0, 'tracks': [], 'traits': 0}],
            'visibleRange': None, 'volume': 1.0, 'xorigin': S // 2, 'yorigin': S // 2},
        'swatchColours': None, 'swfPrecision': 0.5,
        'textureGroupId': {'name': 'Default', 'path': 'texturegroups/Default'}, 'type': 0, 'VTile': False, 'width': S,
    }
    (carpeta / (NOMBRE + '.yy')).write_text(json.dumps(yy, indent=2) + '\n', encoding='utf-8', newline='\n')
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from generar_mapas import registrar_recurso
    registrar_recurso(NOMBRE, f'sprites/{NOMBRE}/{NOMBRE}.yy')


def hoja_muestra(imagenes):
    """Hoja con todos los fotogramas a escala 3 sobre suelo oscuro, con su indice y nombre."""
    from PIL import Image, ImageDraw
    col, esc = 8, 3
    filas = math.ceil(len(imagenes) / col)
    hoja = Image.new('RGB', (col * (S * esc + 12) + 12, filas * (S * esc + 28) + 12), (20, 24, 26))
    d = ImageDraw.Draw(hoja)
    for i, (nombre, im) in enumerate(imagenes):
        x, y = 12 + (i % col) * (S * esc + 12), 12 + (i // col) * (S * esc + 28)
        d.rectangle((x, y, x + S * esc - 1, y + S * esc - 1), fill=(48, 52, 54))
        hoja.paste(im.resize((S * esc, S * esc), Image.NEAREST), (x, y), im.resize((S * esc, S * esc), Image.NEAREST))
        d.text((x, y + S * esc + 4), f'{i} {nombre}', fill=(210, 205, 185))
    (RAIZ / 'docs').mkdir(exist_ok=True)
    hoja.save(RAIZ / 'docs' / 'DECORACION.png')


def main():
    nombres = [n for n, _c, _f in CATALOGO]
    assert len(nombres) == len(set(nombres)), 'nombres repetidos en el catalogo'
    imagenes = [(n, dibujar(n, f)) for n, _c, f in CATALOGO]
    for n, im in imagenes:
        assert im.getbbox() is not None, f'{n}: fotograma vacio'
    if '--check' not in sys.argv:
        escribir_sprite(imagenes)
        hoja_muestra(imagenes)
    print(json.dumps({'generado': '--check' not in sys.argv, 'sprite': NOMBRE, 'fotogramas': len(imagenes)}))


if __name__ == '__main__':
    main()
