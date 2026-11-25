"""Piso 2 — Infraestructura y archivo. Plano (v2 de la propuesta, para aprobar antes de rehacer rm_p4).

Mismo edificio que el Piso 3 (plano del usuario): el contorno, el núcleo de los dos ascensores, las escaleras de
emergencia, el pasillo central y el cuarto de seguridad siguen en su sitio. La distribución interior es propia:
- Ala oeste: un pasillo de mantenimiento norte-sur con salas técnicas pequeñas a los dos lados (NOC, cuadro eléctrico,
  despacho del administrador y sala de baterías), en vez del pasillo de fachada con dos oficinas.
- La SALA DE SERVIDORES es una nave estrecha en el centro sur que corta el pasillo sur en dos: para ir del oeste al
  este por abajo hay que cruzarla entre los racks (y ahí el zumbido lo tapa todo). A sus lados, salas pequeñas:
  climatización, cableado, cuarto de cintas y depósito de equipos.
- El archivo general es más pequeño y comparte el norte con la sala de telecomunicaciones; el centro de respaldo
  (cintas) pasa al noreste, como sala aparte.
Regla: el zumbido de los servidores tapa tus pasos... y los de ellos (cerca de la sala de servidores no se oye a nadie).
Luz: solo los LED azules de los racks (energía de respaldo) y los pilotos rojos; el resto, a oscuras.
Puzle del piso: taller (llave #) -> almacén (llave del archivo general) -> archivo (fusible) -> cuadro eléctrico (devuelve
la energía a la sala de servidores) -> servidores (módulo DATOS y tarjeta de mantenimiento) -> escaleras abajo.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'PISO 2 / INFRAESTRUCTURA Y ARCHIVO'
REGLA = 'El zumbido de los servidores tapa tus pasos... y los de ellos.'

RACKS_Y = (29, 32, 35, 38, 41, 44)   # filas de racks de la sala de servidores

ZONAS = [
    # Lo que no cambia: escaleras, pasillos del núcleo, pasillo central y cuarto de seguridad.
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    ('BAN', 'Pasillo central', (9, 23, 51, 3), 'pasillo', ''),
    ('TE', 'Pasillo este', (56, 26, 4, 10), 'pasillo', ''),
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
    ('SRV', 'Sala de servidores', (27, 27, 11, 21), 'rejilla', ''),
    ('CLI', 'Climatizacion', (20, 27, 6, 8), 'hormigon', ''),
    ('CAB', 'Sala de cableado', (39, 27, 6, 8), 'tecnico', ''),
    ('PSW', 'Pasillo sur (oeste)', (3, 36, 23, 2), 'pasillo', ''),
    ('PSE', 'Pasillo sur (este)', (39, 36, 21, 2), 'pasillo', ''),
    ('CIN', 'Cuarto de cintas', (20, 39, 6, 9), 'tecnico', ''),
    ('DEQ', 'Deposito de equipos', (39, 39, 6, 9), 'hormigon', ''),
    ('LSO', 'Lab. de sistemas operativos / prof. Uribe', (7, 39, 12, 6), 'vinilo', ''),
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
    ('SRV', 31, 26, 'llave', 'energia_servidores'),           # sin energía hasta poner el fusible
    ('CLI', 22, 26, 'normal', ''), ('CAB', 40, 26, 'normal', ''),
    ('CIN', 22, 38, 'normal', ''), ('DEQ', 40, 38, 'normal', ''),
    ('LSO', 12, 38, 'electronica', 'tema_so'),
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
    ('SRV', 26, 36, 'llave', 'energia_servidores'),          # la sala corta el pasillo sur: puertas a los dos lados
    ('SRV', 38, 36, 'llave', 'energia_servidores'),
]
# Solo lo que define el piso (racks y estanterías: son el laberinto). La decoración se hará aparte.
MUEBLES = [
    # Sala de servidores: seis filas de racks a cada lado de un pasillo central
    *[M(28, y, 3, 1, 'servidor') for y in RACKS_Y], *[M(34, y, 3, 1, 'servidor') for y in RACKS_Y],
    # Telecomunicaciones, climatización, cableado, cintas y depósito
    M(36, 4, 4, 1, 'servidor'), M(36, 8, 4, 1, 'servidor'), M(21, 28, 4, 2, 'cajas'), M(40, 28, 4, 1, 'consola'),
    M(21, 41, 1, 5, 'servidor'), M(43, 41, 1, 5, 'cajas'),
    # Archivo general: estanterías altas que forman pasillos en zigzag
    M(26, 3, 1, 8, 'estante'), M(28, 5, 1, 8, 'estante'), M(30, 3, 1, 8, 'estante'), M(22, 4, 1, 7, 'estante'),
    # Centro de respaldo: armarios de cintas
    M(44, 6, 14, 1, 'servidor'), M(44, 9, 14, 1, 'servidor'), M(44, 12, 12, 1, 'servidor'),
    # NOC: consolas; sala de baterías; administrador
    M(4, 6, 4, 1, 'consola'), M(4, 10, 4, 1, 'consola'), M(15, 17, 3, 3, 'cajas'), M(14, 11, 4, 1, 'escritorio'),
    # Almacén y taller
    M(47, 16, 3, 2, 'cajas'), M(55, 16, 3, 2, 'cajas'), M(12, 28, 5, 2, 'taller'),
]
# Luces: LED de los racks y de las cintas, pilotos rojos (escaleras, cuarto de seguridad y cuadro eléctrico).
LUCES = [(29, 30, 60, 'led'), (35, 30, 60, 'led'), (29, 36, 60, 'led'), (35, 36, 60, 'led'), (29, 42, 60, 'led'),
         (35, 42, 60, 'led'), (38, 6, 50, 'led'), (50, 7, 60, 'led'), (5, 8, 50, 'led'),
         (7, 24, 80, 'piloto'), (50, 25, 80, 'piloto'), (15, 6, 60, 'piloto')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('llave #', 11, 33, 'objeto'), ('llave archivo gral.', 57, 19, 'objeto'), ('fusible', 31, 12, 'objeto'),
    ('cuadro: poner fusible', 15, 6, 'objeto'), ('modulo DATOS', 32, 40, 'objeto'), ('tarjeta (baja a P1)', 36, 46, 'objeto'),
    ('escopeta', 4, 13, 'objeto'), ('kit de puenteo', 23, 43, 'objeto'),
    ('prof.', 7, 5, 'prof'), ('prof.', 17, 43, 'prof'), ('prof.', 58, 11, 'prof'), ('prof.', 56, 43, 'prof'),
    ('expediente', 21, 12, 'secreto'), ('v P1 (tarjeta)', 3, 26, 'salida'), ('^ P3', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(29, 30), (32, 37), (35, 46), (27, 8), (52, 10), (14, 31), (15, 24), (10, 12), (50, 37)]
