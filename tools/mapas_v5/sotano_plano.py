"""Sótano — Parqueadero. PROPUESTA de plano, v2 (aún no entra en el juego; sustituirá al sótano antiguo de rm_sotano).

Referencia del usuario: un plano de estacionamiento (plazas numeradas en batería contra los muros, un carril perimetral
de un solo sentido, una isla central de plazas espalda con espalda y las rampas de ingreso y salida a la calle). Se usa
como guía de distribución, adaptada a la rejilla del edificio (61 x 49) y a lo que pide la historia:
- La isla central rodea el núcleo de los dos ascensores (sin energía): plazas arriba y abajo, jardineras a los lados.
- Plazas en batería contra el muro norte (22 a 7, de oeste a este), los laterales (38-43 y 6-1), la isla y el sur.
  El carro de Alan está en la PLAZA 17, en la fila norte. Leo espera en el carril norte, entre los coches.
- Al sur, bajo la fila de plazas: la SALA TÉCNICA bajo el monumento (aquí se llega por la escalerilla del acceso de
  mantenimiento), el cuarto de bombas, la garita (última sala segura, junto a la rampa de ingreso) y el garaje del
  director (secreto, tras un muro falso de la sala técnica).
- RAMPA DE SALIDA (suroeste) y RAMPA DE INGRESO (sureste) a la calle, cerradas con barreras por la cuarentena. Al
  final, el carro sale por la rampa de salida.
- La escalera de emergencia sigue en su caja, soldada desde este lado.
Regla: oscuridad total. Solo tu linterna, los faros del carro y el fuego de los bidones.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'SOTANO / PARQUEADERO'
REGLA = ('Oscuridad total: solo tu linterna, los faros del carro y el fuego de los bidones. '
         'El carril es de un solo sentido; Leo espera en el carril norte, junto a la plaza 17.')


def auto(x, y, horizontal=False):
    return M(x, y, 5, 3, 'auto') if horizontal else M(x, y, 3, 5, 'auto')


ZONAS = [
    ('ESC', 'Escaleras de emergencia (soldadas)', (1, 17, 3, 11), 'hormigon', ''),
    # La planta de aparcamiento: abierta (asfalto), partida solo por el núcleo de los ascensores
    ('PKN', 'Parqueadero (norte)', (5, 4, 54, 13), 'asfalto', ''),
    ('PKW', 'Parqueadero (oeste del nucleo)', (5, 17, 18, 6), 'asfalto', ''),
    ('PKE', 'Parqueadero (este del nucleo)', (42, 17, 17, 6), 'asfalto', ''),
    ('PKS', 'Parqueadero (sur)', (5, 23, 54, 13), 'asfalto', ''),
    # Rampas a la calle y salas bajo la fila sur
    ('SAL', 'Rampa de salida', (5, 37, 4, 10), 'asfalto', ''),
    ('ING', 'Rampa de ingreso', (53, 37, 6, 10), 'asfalto', ''),
    ('BOM', 'Cuarto de bombas', (10, 37, 14, 7), 'hormigon', ''),
    ('TEC', 'Sala tecnica bajo el monumento', (26, 37, 13, 7), 'tecnico', ''),
    ('GDR', 'Garaje del director', (40, 37, 7, 7), 'asfalto', 'secreto_sot_garaje'),
]
ABIERTAS = ['PKN', 'PKW', 'PKE', 'PKS', 'SAL', 'ING']
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc'),
           ('S4', 'Garita del parqueadero', (48, 37, 4, 4), 'sala_segura')]
VANOS = [(5, 36, 4, 1), (53, 36, 6, 1)]   # las rampas se abren al carril
INICIO = (32, 41)          # se llega por la escalerilla del monumento
CERRADAS = ['ESC']         # la escalera soldada no se abre desde aquí
MUROS_SECRETOS = [((39, 39, 1, 3), 'secreto_sot_garaje')]
PUERTAS = [('BOM', 19, 36, 'normal', ''), ('TEC', 31, 36, 'normal', '')]
PUERTAS_V = [('ESC', 4, 22, 'llave', 'atrancada')]   # soldada
# Plazas pintadas en el suelo: (x, y, ancho, alto, sentido, primer número, paso). Sentido 'v': plazas de 3 de ancho
# en fila de oeste a este; 'h': plazas de 3 de alto en columna de norte a sur.
PLAZAS = [
    (5, 4, 48, 4, 'v', 22, -1),     # fila norte: 22 ... 7 (la 17 cae en la x 20)
    (5, 12, 4, 18, 'h', 38, 1),     # lado oeste: 38 ... 43
    (55, 9, 4, 18, 'h', 6, -1),     # lado este: 6 ... 1
    (13, 12, 39, 5, 'v', 90, 1),    # isla, fila de arriba: 90 ... 102
    (13, 23, 39, 5, 'v', 89, -1),   # isla, fila de abajo: 89 ... 77
    (13, 31, 39, 5, 'v', 48, 1),    # fila sur: 48 ... 60 (con el paso a la sala técnica)
]
MUEBLES = [
    # Isla central: jardineras a los lados del núcleo
    M(13, 18, 10, 3, 'jardinera'), M(42, 18, 10, 3, 'jardinera'),
    # Coches aparcados (cobertura); el de Alan en la plaza 17
    auto(8, 4), auto(29, 4), auto(41, 4), auto(47, 4), auto(16, 12), auto(28, 12), auto(46, 12),
    auto(19, 23), auto(37, 23), auto(13, 31), auto(43, 31), auto(5, 24, True), auto(54, 15, True),
    M(19, 4, 5, 5, 'plaza17', False), M(20, 4, 3, 5, 'auto_alan'),
    # Leo: rastro por el carril norte, bidones ardiendo y la baliza
    M(26, 9, 18, 1, 'rastro', False), M(12, 10, 1, 1, 'bidon_fuego'), M(44, 11, 1, 1, 'bidon_fuego'), M(52, 10, 1, 1, 'bidon_fuego'),
    M(34, 8, 1, 1, 'baliza', False),
    # Rampas cerradas (barreras) y sus caídas a la calle
    M(5, 38, 4, 8, 'rampa', False), M(5, 41, 4, 1, 'barrera'), M(53, 38, 6, 8, 'rampa', False), M(53, 41, 6, 1, 'barrera'),
    # Cuarto de bombas, sala técnica (escalerilla del monumento) y garaje del director
    M(11, 38, 3, 3, 'taller'), M(15, 38, 3, 3, 'taller'), M(27, 38, 3, 4, 'crac'), M(35, 38, 3, 4, 'crac'),
    M(31, 38, 3, 1, 'escalera', False), M(41, 38, 5, 3, 'auto'),
]
LUCES = [(21, 9, 110, 'faro'), (20, 8, 40, 'intermitente'), (23, 8, 40, 'intermitente'),
         (12, 10, 80, 'fuego'), (44, 11, 80, 'fuego'), (52, 10, 70, 'fuego'), (34, 9, 150, 'baliza'),
         (33, 10, 420, 'emergencia')]   # rojo del combate con Leo (solo durante el encuentro)
LEYENDA_EXTRA = [((255, 200, 120), 'fuego, faros e intermitentes'), ((200, 90, 220), 'muro secreto'),
                 ((240, 200, 60), 'escalera soldada (no se abre)'), ((210, 210, 210), 'plazas numeradas')]
CLAVE = [
    ('^ lobby (escalerilla)', 32, 40, 'salida'), ('garita (sala segura)', 49, 35, 'salida'),
    ('Leo', 46, 9, 'objeto'), ('encuentro con Leo', 36, 10, 'objeto'), ('carro de Alan: plaza 17', 21, 10, 'objeto'),
    ('barrera de salida', 6, 40, 'objeto'), ('barrera de ingreso', 55, 40, 'objeto'), ('panel', 36, 42, 'objeto'),
    ('Magnum x3', 57, 33, 'objeto'), ('botiquin', 28, 42, 'objeto'), ('Momo', 44, 42, 'secreto'),
    ('garaje del director', 38, 40, 'secreto'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(20, 29), (45, 29), (10, 20), (56, 20), (30, 34), (20, 41)]
