"""Sótano — Parqueadero. PROPUESTA de plano (aún no entra en el juego; sustituirá al sótano antiguo de rm_sotano).

Mismo edificio que la torre (plano del usuario): el contorno, el núcleo de los dos ascensores y la caja de la escalera de
emergencia están en su sitio, pero aquí abajo casi todo es una sola planta abierta de asfalto y columnas:
- Se llega por la escalerilla del acceso de mantenimiento a la SALA TÉCNICA, justo debajo del monumento del atrio.
- PARQUEADERO A (norte): coches en batería contra el muro y la rampa de salida, cerrada con una barrera (cuarentena).
- Carriles alrededor del núcleo; la escalera de emergencia está soldada desde este lado.
- La GARITA del parqueadero ocupa el sitio del cuarto de seguridad: es la última sala segura (rm_sotano_s4).
- PARQUEADERO B (sur, donde arriba está el atrio): la arena de Leo, abierta, con columnas como cobertura, bidones
  ardiendo y, al sureste, la PLAZA 17 con el carro de Alan y sus luces de emergencia.
- Secreto: el garaje privado del director (noreste), tras un muro falso del parqueadero A.
Regla: oscuridad total. Solo tu linterna, los faros del carro y el fuego de los bidones. Leo te espera entre las columnas.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'SOTANO / PARQUEADERO'
REGLA = ('Oscuridad total: solo tu linterna, los faros del carro y el fuego de los bidones. '
         'Leo te espera entre las columnas del parqueadero B.')


def auto(x, y, horizontal=False):
    return M(x, y, 5, 3, 'auto') if horizontal else M(x, y, 3, 5, 'auto')


ZONAS = [
    ('ESC', 'Escaleras de emergencia (soldadas)', (2, 17, 3, 11), 'hormigon', ''),
    # Parqueadero A y carriles alrededor del núcleo (todo asfalto: planta abierta)
    ('PKA', 'Parqueadero A', (3, 4, 48, 11), 'asfalto', ''),
    ('PKA2', 'Parqueadero A (fondo)', (24, 2, 17, 2), 'asfalto', ''),
    ('PKW', 'Carril oeste', (6, 15, 14, 8), 'asfalto', ''),
    ('PNB', 'Carril norte del nucleo', (20, 15, 25, 2), 'asfalto', ''),
    ('PCL', 'Carril oeste del nucleo', (20, 17, 3, 6), 'asfalto', ''),
    ('PCR', 'Carril este del nucleo', (42, 17, 3, 6), 'asfalto', ''),
    ('PKE', 'Carril este', (45, 15, 15, 12), 'asfalto', ''),
    ('PKC', 'Carril central', (6, 23, 39, 4), 'asfalto', ''),
    ('PL1', 'Paso oeste', (6, 27, 3, 9), 'asfalto', ''),
    ('PL2', 'Paso central oeste', (20, 27, 5, 9), 'asfalto', ''),
    ('PL3', 'Paso central este', (40, 27, 5, 9), 'asfalto', ''),
    ('PL4', 'Paso este', (56, 27, 4, 9), 'asfalto', ''),
    ('PKB', 'Parqueadero B', (3, 36, 57, 12), 'asfalto', ''),
    # Salas
    ('BOM', 'Cuarto de bombas', (10, 27, 9, 8), 'hormigon', ''),
    ('TEC', 'Sala tecnica bajo el monumento', (26, 27, 13, 8), 'tecnico', ''),
    ('GDR', 'Garaje del director', (52, 4, 8, 10), 'asfalto', 'secreto_sot_garaje'),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc'),
           ('S4', 'Garita del parqueadero', (46, 27, 9, 8), 'sala_segura')]
VANOS = []
INICIO = (32, 31)          # se llega por la escalerilla del monumento
CERRADAS = ['ESC']         # la escalera soldada no se abre desde aqui
MUROS_SECRETOS = [((51, 8, 1, 3), 'secreto_sot_garaje')]
PUERTAS = []
PUERTAS_V = [
    ('ESC', 5, 23, 'llave', 'atrancada'),        # soldada: desde el sótano no se sube por aquí
    ('BOM', 9, 30, 'normal', ''),
    ('TEC', 25, 30, 'normal', ''), ('TEC', 39, 30, 'normal', ''),
]
MUEBLES = [
    # Parqueadero A: coches en batería contra el muro norte, columnas y la rampa cerrada al oeste
    auto(10, 4), auto(14, 4), auto(18, 4), auto(26, 2), auto(30, 2), auto(34, 2), auto(44, 4),
    M(12, 11, 2, 2, 'columna'), M(22, 11, 2, 2, 'columna'), M(32, 11, 2, 2, 'columna'), M(42, 11, 2, 2, 'columna'),
    M(3, 5, 5, 7, 'rampa', False), M(3, 12, 5, 1, 'barrera'),
    # Carriles: columnas
    M(10, 18, 2, 2, 'columna'), M(50, 18, 2, 2, 'columna'),
    # Cuarto de bombas y sala técnica (la escalerilla que baja del monumento)
    M(11, 28, 3, 3, 'taller'), M(15, 28, 3, 3, 'taller'), M(27, 28, 3, 4, 'crac'), M(35, 28, 3, 4, 'crac'),
    M(31, 28, 3, 2, 'escalera', False), M(28, 34, 9, 1, 'servidor'),
    # Garaje del director
    auto(54, 6, True), M(58, 10, 1, 3, 'estante'),
    # Parqueadero B: la arena de Leo (columnas), bidones ardiendo, rastro y la plaza 17 con el carro de Alan
    M(10, 39, 2, 2, 'columna'), M(20, 39, 2, 2, 'columna'), M(30, 39, 2, 2, 'columna'), M(40, 39, 2, 2, 'columna'),
    M(15, 44, 2, 2, 'columna'), M(25, 44, 2, 2, 'columna'), M(35, 44, 2, 2, 'columna'),
    auto(4, 42), auto(44, 43),
    M(50, 39, 9, 9, 'plaza17', False), M(53, 41, 3, 5, 'auto_alan'),
    M(28, 46, 1, 1, 'bidon_fuego'), M(45, 38, 1, 1, 'bidon_fuego'), M(8, 37, 1, 1, 'bidon_fuego'),
    M(32, 36, 1, 1, 'baliza', False), M(14, 42, 20, 1, 'rastro', False), M(46, 37, 4, 1, 'cinta', False),
]
LUCES = [(54, 40, 110, 'faro'), (52, 46, 40, 'intermitente'), (56, 46, 40, 'intermitente'),
         (28, 46, 80, 'fuego'), (45, 38, 80, 'fuego'), (8, 37, 70, 'fuego'), (32, 37, 150, 'baliza')]
LEYENDA_EXTRA = [((255, 200, 120), 'fuego, faros e intermitentes'), ((200, 90, 220), 'muro secreto'),
                 ((240, 200, 60), 'escalera soldada (no se abre)')]
CLAVE = [
    ('^ lobby (escalerilla)', 32, 31, 'salida'), ('garita (sala segura)', 50, 26, 'salida'),
    ('Leo', 12, 42, 'objeto'), ('encuentro con Leo', 24, 42, 'objeto'), ('carro: plaza 17', 54, 46, 'objeto'),
    ('barrera de la rampa', 5, 14, 'objeto'), ('panel de la sala tecnica', 37, 33, 'objeto'),
    ('Magnum x3', 48, 6, 'objeto'), ('botiquin', 26, 33, 'objeto'), ('Momo', 55, 5, 'secreto'),
    ('garaje del director', 50, 9, 'secreto'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(16, 9), (40, 9), (12, 21), (52, 21), (30, 25), (14, 33)]
