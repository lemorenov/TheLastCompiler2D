"""Piso 3 FIEL al plano del usuario («Piso 5 / Dirección Ejecutiva», imagen de 1536 x 1024).

Medido sobre la imagen con una rejilla: 1 baldosa del juego (16 px) = 20 px de la imagen, con el origen en su esquina.
Así el plano del juego se puede superponer al original (tools/vista_p3_fiel.py) y comprobar muro a muro.
Rectángulos en baldosas (x, y, ancho, alto). Las puertas en muros verticales van aparte (puertas_v): el motor aún no
las tiene y hay que añadirlas para ser fiel al plano.
"""
from .casco import M

W, H = 61, 49

ZONAS = [
    # Ala oeste: pasillo ancho junto a la fachada y la escalera de emergencia
    ('TO_N', 'Pasillo oeste', (3, 5, 6, 11), 'pasillo', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    # Oficinas A y B
    ('OFA', 'Oficina A', (10, 4, 9, 8), 'madera', ''),
    ('OFB', 'Oficina B', (10, 13, 9, 9), 'madera', ''),
    # Pasillos alrededor de la sala de juntas y del núcleo
    ('PAJ', 'Pasillo entre oficinas y juntas', (20, 5, 3, 10), 'pasillo', ''),
    ('JUN', 'Sala de juntas', (24, 2, 17, 12), 'moqueta_gris', ''),
    ('PJP', 'Pasillo entre juntas y presidencia', (42, 6, 3, 9), 'pasillo', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    # Presidencia y despacho del director
    ('PRE', 'Presidencia', (46, 4, 14, 10), 'madera', ''),
    ('DES', 'Despacho del Director', (46, 15, 14, 7), 'madera', ''),
    # Banda central, plaza con el logo y pasillos laterales
    ('BAN', 'Pasillo central', (9, 23, 51, 3), 'pasillo', ''),
    ('PLZ', 'Plaza de los ascensores', (24, 26, 17, 9), 'marmol', ''),
    ('PLS', 'Salida de la plaza', (30, 35, 5, 1), 'marmol', ''),
    ('VC1', 'Paso entre oficina C y la plaza', (20, 27, 3, 8), 'pasillo', ''),
    ('VC2', 'Paso entre la plaza y oficina D', (42, 27, 3, 8), 'pasillo', ''),
    ('OFC', 'Oficina C', (10, 27, 9, 8), 'madera', ''),
    ('OFD', 'Oficina D', (46, 27, 9, 8), 'madera', ''),
    ('TE', 'Pasillo este', (56, 26, 4, 10), 'pasillo', ''),
    # Pasillo sur, baños y terraza
    ('PS', 'Pasillo sur', (3, 36, 57, 2), 'pasillo', ''),
    ('BAH', 'Banos H', (7, 39, 12, 6), 'baldosa', ''),
    ('TER', 'Terraza', (20, 39, 25, 9), 'exterior', ''),
    ('BAM', 'Banos M', (46, 39, 12, 6), 'baldosa', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'ascensores_n')]
# Puertas en muros horizontales: (zona, x, fila, tipo, llave) — 2 baldosas de ancho, como en el motor.
PUERTAS = [
    ('OFB', 14, 22, 'normal', ''),
    ('JUN', 25, 14, 'normal', ''), ('JUN', 38, 14, 'normal', ''),
    ('PRE', 54, 14, 'normal', ''),          # presidencia <-> despacho del director
    ('DES', 51, 22, 'normal', ''),
    ('VC1', 21, 26, 'normal', ''), ('VC2', 43, 26, 'normal', ''),
    ('BAH', 12, 38, 'normal', ''), ('BAM', 51, 38, 'normal', ''),
    ('TER', 30, 38, 'normal', ''), ('TER', 32, 38, 'normal', ''),   # puertas dobles de cristal
]
# Puertas en muros verticales (x del muro, primera fila, 2 de alto). Hoy el motor no las tiene.
PUERTAS_V = [
    ('OFA', 9, 9), ('OFB', 9, 18), ('PRE', 45, 9), ('DES', 45, 18),
    ('OFC', 9, 30), ('OFC', 19, 31), ('OFD', 45, 31), ('OFD', 55, 30), ('ESC', 5, 23),
]
MUEBLES = [
    # Oficina A / B / C / D: escritorio frente a la pared norte, estanterías y plantas en las esquinas
    M(13, 5, 4, 2, 'mesa'), M(10, 4, 3, 1, 'estante'), M(16, 4, 3, 1, 'estante'), M(17, 10, 1, 1, 'planta'),
    M(13, 15, 4, 2, 'mesa'), M(10, 13, 3, 1, 'estante'), M(16, 13, 3, 1, 'estante'), M(17, 20, 1, 1, 'planta'),
    M(13, 28, 4, 2, 'mesa'), M(10, 27, 3, 1, 'estante'), M(16, 27, 3, 1, 'estante'), M(17, 33, 1, 1, 'planta'),
    M(49, 28, 4, 2, 'mesa'), M(46, 27, 3, 1, 'estante'), M(52, 27, 3, 1, 'estante'), M(46, 33, 1, 1, 'planta'),
    # Sala de juntas: mesa larga, pantalla con el logo, librerías en las esquinas, plantas
    M(28, 6, 9, 5, 'reunion'), M(30, 2, 5, 2, 'pantalla', False), M(25, 2, 3, 1, 'estante'), M(37, 2, 3, 1, 'estante'),
    M(24, 5, 1, 1, 'planta'), M(40, 5, 1, 1, 'planta'), M(24, 12, 1, 1, 'planta'), M(40, 12, 1, 1, 'planta'),
    # Presidencia: librería, escritorio, alfombra, sofá, archivadores en la pared este, plantas
    M(46, 4, 4, 2, 'estante'), M(51, 6, 4, 2, 'mesa'), M(49, 9, 9, 3, 'alfombra', False), M(48, 12, 4, 1, 'sofa'),
    M(58, 7, 1, 4, 'archivo'), M(46, 12, 1, 1, 'planta'), M(58, 12, 1, 1, 'planta'),
    # Despacho del director
    M(46, 15, 4, 1, 'estante'), M(51, 17, 4, 2, 'mesa'), M(50, 19, 6, 2, 'alfombra', False), M(58, 16, 1, 4, 'archivo'),
    M(46, 20, 1, 1, 'planta'),
    # Núcleo: estanterías a los lados de los ascensores y jardineras delante
    M(24, 26, 2, 2, 'jardinera'), M(39, 26, 2, 2, 'jardinera'), M(26, 31, 2, 2, 'jardinera'), M(37, 31, 2, 2, 'jardinera'),
    M(30, 28, 5, 5, 'logo_n', False),
    # Pasillo oeste: estanterías contra la fachada, plantas
    M(3, 7, 1, 6, 'estante'), M(3, 29, 1, 6, 'estante'), M(4, 14, 1, 1, 'planta'),
    # Baños: inodoros y lavabos
    M(9, 42, 1, 2, 'inodoro'), M(16, 42, 1, 2, 'inodoro'), M(11, 42, 4, 1, 'lavabo'),
    M(48, 42, 1, 2, 'inodoro'), M(55, 42, 1, 2, 'inodoro'), M(50, 42, 4, 1, 'lavabo'),
    # Terraza: dos mesas redondas con sillas, jardineras, barandilla con cristal
    M(24, 43, 3, 2, 'mesa_redonda'), M(37, 43, 3, 2, 'mesa_redonda'), M(21, 40, 3, 1, 'jardinera'),
    M(41, 40, 3, 1, 'jardinera'), M(27, 39, 2, 2, 'jardinera'), M(35, 39, 2, 2, 'jardinera'),
    M(20, 47, 25, 1, 'barandilla'), M(22, 46, 4, 1, 'jardinera'), M(30, 46, 5, 1, 'jardinera'), M(39, 46, 4, 1, 'jardinera'),
]
# Apliques de pared (los puntos de luz cálida del plano). En el juego: apagados por el apagón, o con parpadeo.
APLIQUES = [(8, 11), (8, 30), (27, 15), (37, 15), (14, 23), (25, 21), (39, 21), (51, 23), (18, 35), (28, 35),
            (37, 35), (46, 35), (55, 30), (25, 14), (39, 14), (26, 40), (38, 40), (50, 15), (55, 15), (48, 5), (53, 3)]
# Ventanas en la fachada (azul en el plano): (x, y, ancho, alto) sobre muro exterior.
VENTANAS = [(10, 3, 7, 1), (29, 1, 7, 1), (48, 3, 6, 1), (2, 8, 1, 4), (2, 29, 1, 4), (60, 7, 1, 4), (60, 16, 1, 4),
            (60, 29, 1, 4), (9, 45, 8, 1), (48, 45, 8, 1), (21, 48, 23, 1)]
