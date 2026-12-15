"""Piso 2 — Infraestructura y archivo. Plano (v3 de la propuesta, para aprobar antes de rehacer rm_piso2).

Mismo edificio que el Piso 3 (plano del usuario): el contorno, el núcleo de los dos ascensores, las escaleras de
emergencia, el pasillo central, el pasillo sur y el cuarto de seguridad siguen en su sitio. La distribución es propia:
- Ala oeste: un pasillo de mantenimiento norte-sur con salas técnicas pequeñas a los dos lados (NOC, cuadro eléctrico,
  despacho del administrador y sala de baterías), en vez del pasillo de fachada con dos oficinas.
- Bajo los ascensores, la SALA TÉCNICA con la JAULA DE RACKS: una jaula de malla en medio de la sala. Desde fuera se ven
  los racks y lo que hay dentro, pero solo se entra por la reja, que no abre sin energía.
- El archivo general es pequeño y comparte el norte con telecomunicaciones; el centro de respaldo (cintas) está al
  noreste. En el sur, cuarto de cintas y depósito de equipos.
Regla: el zumbido de los servidores tapa tus pasos... y los de ellos (en la sala técnica no se oye a nadie).
Luz: solo los LED azules de los racks (energía de respaldo) y los pilotos rojos; el resto, a oscuras.
Puzle del piso: taller (llave #) -> almacén (llave del archivo general) -> archivo (fusible) -> cuadro eléctrico (devuelve
la energía y abre la reja de la jaula) -> jaula (módulo DATOS y tarjeta de mantenimiento) -> escaleras abajo.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'PISO 2 / INFRAESTRUCTURA Y ARCHIVO'
REGLA = 'El zumbido de los servidores tapa tus pasos... y los de ellos.'

ZONAS = [
    # Lo que no cambia: escaleras, pasillos del núcleo, pasillo central, pasillo sur y cuarto de seguridad.
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    ('BAN', 'Pasillo central', (9, 23, 51, 3), 'pasillo', ''),
    ('TE', 'Pasillo este', (56, 26, 4, 10), 'pasillo', ''),
    ('PS', 'Pasillo sur', (3, 36, 57, 2), 'pasillo', ''),
    ('SEG', 'Cuarto de seguridad', (46, 27, 9, 8), 'seguridad', ''),
    # Distribución propia del piso 2
    ('PW', 'Pasillo de mantenimiento', (10, 4, 2, 19), 'pasillo', ''),
    ('NOC', 'Centro de operaciones (NOC) / prof. Aristizabal', (3, 4, 6, 11), 'tecnico', ''),
    ('CEL', 'Cuadro electrico', (13, 4, 6, 5), 'tecnico', ''),
    ('SYS', 'Despacho del administrador', (13, 10, 6, 5), 'moqueta_gris', ''),
    ('UPS', 'Sala de baterias (SAI)', (13, 16, 6, 6), 'hormigon', ''),
    ('DEP', 'Deposito', (20, 4, 3, 10), 'hormigon', ''),
    ('ARN', 'Archivo general', (24, 2, 9, 12), 'madera', ''),
    ('TEL', 'Sala de telecomunicaciones', (34, 2, 7, 12), 'tecnico', ''),
    ('RES', 'Centro de respaldo / prof. Tabares', (42, 4, 18, 10), 'tecnico', ''),
    ('ALM', 'Almacen', (46, 15, 14, 7), 'hormigon', ''),
    ('TAL', 'Taller de mantenimiento', (10, 27, 9, 8), 'tecnico', ''),
    ('SRV', 'Sala tecnica (jaula de racks)', (20, 27, 25, 8), 'rejilla', ''),
    ('LSO', 'Lab. de sistemas operativos / prof. Uribe', (7, 39, 12, 6), 'vinilo', ''),
    ('CIN', 'Cuarto de cintas', (20, 39, 12, 9), 'tecnico', ''),
    ('DEQ', 'Deposito de equipos', (33, 39, 12, 9), 'hormigon', ''),
    ('PRO', 'Innovacion y tendencias / prof. Palacios', (46, 39, 12, 6), 'moqueta_gris', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = []
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('DEP', 20, 14, 'normal', ''),
    ('ARN', 28, 14, 'llave', 'llave_hemeroteca'),            # llave del archivo general
    ('TEL', 36, 14, 'normal', ''),
    ('RES', 42, 14, 'electronica', 'tema_bd'),
    ('ALM', 51, 22, 'llave', 'llave_numeral'),
    ('SRV', 31, 26, 'normal', ''),                            # la sala se puede recorrer; la jaula, no
    ('LSO', 12, 38, 'electronica', 'tema_so'),
    ('CIN', 25, 38, 'normal', ''), ('DEQ', 38, 38, 'normal', ''),
    ('PRO', 51, 38, 'electronica', 'tema_tendencias'),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('NOC', 9, 8, 'electronica', 'tema_redes'),
    ('CEL', 12, 5, 'normal', ''),
    ('SYS', 12, 11, 'normal', ''),
    ('UPS', 12, 18, 'normal', ''),
    ('TAL', 9, 30, 'normal', ''),
    ('SEG', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]
# Jaula de racks: malla que se ve a través (sólida) alrededor de x 24-40, filas 28-33, con una reja en el lado norte.
JAULA = (24, 28, 17, 6)
REJAS = [(31, 33, 2, 1, 'energia_servidores')]   # (x, y, ancho, alto, llave): sin energía hasta poner el fusible.
# v1.1 (14 dic): la reja va en el lado sur de la jaula; en el norte quedaba pegada a la puerta de la sala.


def _malla():
    x, y, w, h = JAULA
    celdas = [(k, y) for k in range(x, x + w)] + [(k, y + h - 1) for k in range(x, x + w)]
    celdas += [(x, j) for j in range(y + 1, y + h - 1)] + [(x + w - 1, j) for j in range(y + 1, y + h - 1)]
    rejas = {(rx + i, ry + j) for rx, ry, rw, rh, _l in REJAS for i in range(rw) for j in range(rh)}
    return [M(k, j, 1, 1, 'malla') for k, j in celdas if (k, j) not in rejas]


# Solo lo que define el piso (racks, jaula y estanterías). La decoración se hará aparte.
MUEBLES = [
    # Dentro de la jaula: cuatro filas cortas de racks con un pasillo desde la reja
    M(26, 29, 4, 1, 'servidor'), M(35, 29, 4, 1, 'servidor'), M(26, 31, 4, 1, 'servidor'), M(35, 31, 4, 1, 'servidor'),
    *_malla(),
    # Archivo general: estanterías altas en zigzag; depósito
    M(26, 3, 1, 8, 'estante'), M(28, 5, 1, 8, 'estante'), M(30, 3, 1, 8, 'estante'), M(22, 4, 1, 7, 'estante'),
    # Telecomunicaciones y centro de respaldo
    M(36, 4, 4, 1, 'servidor'), M(36, 8, 4, 1, 'servidor'),
    M(44, 6, 14, 1, 'servidor'), M(44, 9, 14, 1, 'servidor'), M(44, 12, 12, 1, 'servidor'),
    # NOC: consolas; sala de baterías; administrador
    M(4, 6, 4, 1, 'consola'), M(4, 10, 4, 1, 'consola'), M(15, 17, 3, 3, 'cajas'), M(14, 11, 4, 1, 'escritorio'),
    # Almacén, taller, cintas y depósito de equipos
    M(47, 16, 3, 2, 'cajas'), M(55, 16, 3, 2, 'cajas'), M(12, 28, 5, 2, 'taller'),
    M(21, 41, 1, 5, 'servidor'), M(24, 41, 6, 1, 'servidor'), M(24, 45, 6, 1, 'servidor'),
    M(35, 41, 4, 2, 'cajas'), M(43, 41, 1, 5, 'cajas'),
]
# Luces: LED de los racks y de las cintas, pilotos rojos (escaleras, cuarto de seguridad y cuadro eléctrico).
LUCES = [(28, 30, 60, 'led'), (37, 30, 60, 'led'), (32, 32, 50, 'led'), (38, 6, 50, 'led'), (50, 7, 60, 'led'),
         (5, 8, 50, 'led'), (26, 43, 50, 'led'),
         (7, 24, 80, 'piloto'), (50, 25, 80, 'piloto'), (15, 6, 60, 'piloto')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('llave #', 11, 33, 'objeto'), ('llave archivo gral.', 57, 19, 'objeto'), ('fusible', 31, 12, 'objeto'),
    ('cuadro: poner fusible', 15, 6, 'objeto'), ('modulo DATOS', 33, 30, 'objeto'), ('tarjeta (baja a P1)', 38, 32, 'objeto'),
    ('escopeta', 4, 13, 'objeto'), ('kit de puenteo', 23, 47, 'objeto'),
    ('prof.', 7, 5, 'prof'), ('prof.', 17, 43, 'prof'), ('prof.', 58, 11, 'prof'), ('prof.', 56, 43, 'prof'),
    ('expediente', 21, 12, 'secreto'), ('v P1 (tarjeta)', 3, 26, 'salida'), ('^ P3', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(29, 30), (22, 30), (42, 33), (27, 8), (52, 10), (14, 31), (15, 24), (10, 12), (40, 44)]
