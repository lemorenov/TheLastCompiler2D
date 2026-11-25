"""Piso 2 — Infraestructura y archivo. PROPUESTA de plano (aún no entra en el juego).

Mismo edificio que el Piso 3 (plano del usuario): el contorno exterior, el núcleo de los dos ascensores, las escaleras de
emergencia al oeste, los pasillos de la fachada y el cuarto de seguridad en el mismo sitio. Lo que cambia es el interior:
- El Piso 3 son despachos y salas de reunión; aquí todo es técnico y más cerrado.
- Donde arriba están la plaza y los pasos laterales, una SALA DE SERVIDORES con pasillos entre racks.
- Donde arriba están la sala de juntas y la presidencia, el ARCHIVO GENERAL: estanterías altas en laberinto.
- Donde arriba está la terraza (al aire libre), el CENTRO DE RESPALDO, cerrado y sin ventanas.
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

ZONAS = [
    # Lo que no cambia de un piso a otro: pasillos de la fachada, escaleras, pasillos del núcleo y pasillo sur.
    ('TO_N', 'Pasillo oeste', (3, 5, 6, 11), 'pasillo', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    ('BAN', 'Pasillo central', (9, 23, 51, 3), 'pasillo', ''),
    ('TE', 'Pasillo este', (56, 26, 4, 10), 'pasillo', ''),
    ('PS', 'Pasillo sur', (3, 36, 57, 2), 'pasillo', ''),
    # Interior propio del piso 2
    ('NOC', 'Centro de operaciones (NOC) / prof. Aristizabal', (10, 4, 9, 18), 'tecnico', ''),
    ('CEL', 'Cuadro electrico', (20, 4, 3, 10), 'tecnico', ''),
    ('ARN', 'Archivo general', (24, 2, 17, 12), 'madera', ''),
    ('ARE', 'Archivo general (ala este)', (42, 4, 18, 10), 'madera', ''),
    ('ALM', 'Almacen', (46, 15, 14, 7), 'hormigon', ''),
    ('TAL', 'Taller de mantenimiento', (10, 27, 9, 8), 'tecnico', ''),
    ('SRV', 'Sala de servidores', (20, 27, 25, 8), 'rejilla', ''),
    ('SEG', 'Cuarto de seguridad', (46, 27, 9, 8), 'seguridad', ''),
    ('LSO', 'Lab. de sistemas operativos / prof. Uribe', (7, 39, 12, 6), 'vinilo', ''),
    ('RES', 'Centro de respaldo / prof. Tabares', (20, 39, 25, 9), 'tecnico', ''),
    ('PRO', 'Gestion de proyectos / prof. Sepulveda', (46, 39, 12, 6), 'moqueta_gris', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = [(41, 6, 1, 7)]   # el archivo general es una sola nave: norte y ala este unidas
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('CEL', 20, 14, 'normal', ''),
    ('ARN', 32, 14, 'llave', 'llave_hemeroteca'),            # llave del archivo general
    ('ALM', 51, 22, 'llave', 'llave_numeral'),
    ('SRV', 31, 26, 'llave', 'energia_servidores'),           # sin energía hasta poner el fusible
    ('LSO', 12, 38, 'electronica', 'tema_so'),
    ('RES', 31, 38, 'electronica', 'tema_bd'),
    ('PRO', 51, 38, 'electronica', 'tema_proyectos'),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('NOC', 9, 9, 'electronica', 'tema_redes'),
    ('TAL', 9, 30, 'normal', ''),
    ('SEG', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]
# Solo lo que define el piso (racks y estanterías: son el laberinto). La decoración se hará aparte.
MUEBLES = [
    # Sala de servidores: dos filas de racks a cada lado de un pasillo central
    M(21, 28, 8, 2, 'servidor'), M(36, 28, 8, 2, 'servidor'), M(21, 31, 8, 2, 'servidor'), M(36, 31, 8, 2, 'servidor'),
    # Archivo general: estanterías altas que forman pasillos en zigzag
    M(26, 3, 1, 8, 'estante'), M(29, 5, 1, 8, 'estante'), M(32, 3, 1, 8, 'estante'), M(35, 5, 1, 8, 'estante'),
    M(38, 3, 1, 8, 'estante'),
    M(43, 6, 7, 1, 'estante'), M(52, 6, 7, 1, 'estante'), M(45, 9, 8, 1, 'estante'), M(43, 12, 6, 1, 'estante'),
    M(51, 12, 6, 1, 'estante'),
    # Centro de respaldo: armarios de cintas
    M(22, 41, 6, 1, 'servidor'), M(37, 41, 6, 1, 'servidor'), M(22, 45, 6, 1, 'servidor'), M(37, 45, 6, 1, 'servidor'),
    # NOC: consolas de monitorización
    M(11, 6, 6, 1, 'consola'), M(11, 12, 6, 1, 'consola'),
    # Almacén y taller
    M(47, 16, 3, 2, 'cajas'), M(55, 16, 3, 2, 'cajas'), M(12, 28, 5, 2, 'taller'),
]
# Luces: LED de los racks (pantalla), pilotos rojos (escaleras, cuarto de seguridad y cuadro eléctrico).
LUCES = [(25, 30, 60, 'pantalla'), (40, 30, 60, 'pantalla'), (25, 33, 60, 'pantalla'), (40, 33, 60, 'pantalla'),
         (14, 7, 50, 'pantalla'), (7, 24, 80, 'piloto'), (50, 25, 80, 'piloto'), (21, 13, 60, 'piloto')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('llave #', 11, 33, 'objeto'), ('llave archivo gral.', 57, 19, 'objeto'), ('fusible', 55, 11, 'objeto'),
    ('cuadro: poner fusible', 21, 6, 'objeto'), ('modulo DATOS', 32, 33, 'objeto'), ('tarjeta (baja a P1)', 43, 34, 'objeto'),
    ('escopeta', 16, 19, 'objeto'), ('kit de puenteo', 33, 47, 'objeto'),
    ('prof.', 17, 14, 'prof'), ('prof.', 17, 43, 'prof'), ('prof.', 43, 42, 'prof'), ('prof.', 56, 43, 'prof'),
    ('expediente', 22, 47, 'secreto'), ('v P1 (tarjeta)', 3, 26, 'salida'), ('^ P3', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(24, 30), (40, 33), (30, 7), (52, 10), (14, 31), (15, 24), (10, 36)]
