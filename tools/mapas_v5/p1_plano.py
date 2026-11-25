"""Piso 1 — Desarrollo de software. PROPUESTA de plano (aún no entra en el juego).

Mismo edificio que los pisos 3 y 2 (plano del usuario): el contorno, el núcleo de dos ascensores, las escaleras de
emergencia, el pasillo sur y el cuarto de seguridad siguen en su sitio. La distribución interior cambia de verdad:
- Sin el pasillo oeste de los otros pisos: el ala oeste es un OPEN SPACE de desarrollo de una pieza.
- Donde arriba están la sala de juntas y el archivo, una ZONA DE ESTUDIO: un pasillo interior con seis cubículos
  cerrados a los dos lados.
- El noreste es un AUDITORIO de formación con filas de asientos.
- La CAFETERÍA ocupa el ala este entera y corta el pasillo central: para llegar al cuarto de seguridad hay que cruzarla.
- La franja central se parte en dos salas (mesa de ayuda y sala de descanso) en vez de una sala grande.
Regla: sensores de presencia. Las luces de las salas se encienden cuando te mueves: caminar te ilumina y te ven;
quieto, la sala vuelve a quedar a oscuras.
Puzle del piso: mesa de ayuda (ticket) -> sala de QA (hackeo) -> llave de la zona de estudio -> cubículo 5 (pase de
recepción) -> open space (módulo LÓGICA) -> escaleras abajo con el pase.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'PISO 1 / DESARROLLO DE SOFTWARE'
REGLA = ('Sensores de presencia: las luces de las salas se encienden cuando te mueves. Caminar te ilumina y te ven; '
         'quieto, la sala vuelve a quedar a oscuras.')

NORTE_X = (24, 28, 32, 36)   # cubículos 1-4, al norte del pasillo de estudio (3 x 5)

ZONAS = [
    # Lo que no cambia: escaleras, pasillos del núcleo, pasillo junto a la escalera, pasillo sur y cuarto de seguridad.
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    ('BAN', 'Pasillo central', (9, 23, 36, 3), 'pasillo', ''),
    ('TE', 'Pasillo este', (56, 27, 4, 9), 'pasillo', ''),
    ('PS', 'Pasillo sur', (3, 36, 57, 2), 'pasillo', ''),
    ('SEG', 'Cuarto de seguridad', (46, 27, 9, 8), 'seguridad', ''),
    # Distribución propia del piso 1
    ('OPS', 'Open space de desarrollo', (3, 4, 16, 11), 'moqueta_gris', ''),
    ('MAT', 'Cuarto de material', (20, 4, 3, 10), 'hormigon', ''),
] + [
    (f'C{k + 1}', f'Cubiculo de estudio {k + 1}', (x, 2, 3, 5), 'moqueta_azul', '') for k, x in enumerate(NORTE_X)
] + [
    ('EST', 'Zona de estudio', (24, 8, 17, 2), 'moqueta_gris', ''),
    ('ENT', 'Zona de estudio (entrada)', (32, 10, 3, 4), 'moqueta_gris', ''),
    ('C5', 'Cubiculo de estudio 5', (25, 11, 5, 3), 'moqueta_azul', ''),
    ('C6', 'Cubiculo de estudio 6', (36, 11, 5, 3), 'moqueta_azul', ''),
    ('AUD', 'Auditorio de formacion / prof. Valencia', (42, 4, 18, 10), 'madera', ''),
    ('DEM', 'Sala de demos', (10, 17, 9, 5), 'moqueta_azul', ''),
    ('COC', 'Cafeteria', (46, 15, 14, 11), 'baldosa', ''),
    ('QA', 'Sala de QA y pruebas', (10, 27, 9, 8), 'vinilo', ''),
    ('AYU', 'Mesa de ayuda', (20, 27, 12, 8), 'moqueta_azul', ''),
    ('DSC', 'Sala de descanso', (33, 27, 12, 8), 'vinilo', ''),
    ('PRT', 'Prototipos de hardware / prof. M. Orozco', (7, 39, 12, 6), 'tecnico', ''),
    ('IDL', 'Laboratorio de I+D / prof. Duque', (20, 39, 25, 9), 'tecnico', ''),
    ('SCR', 'Sala Scrum', (46, 39, 12, 6), 'madera', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = []
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('OPS', 6, 15, 'electronica', ''),                        # reto del banco
    ('MAT', 20, 14, 'normal', ''),
    ('ENT', 32, 14, 'llave', 'llave_estudio'),
] + [
    (f'C{k + 1}', x, 7, 'electronica' if k == 1 else 'normal', '') for k, x in enumerate(NORTE_X)
] + [
    ('C5', 26, 10, 'normal', ''), ('C6', 37, 10, 'normal', ''),
    ('AUD', 42, 14, 'electronica', 'tema_auditoria'),
    ('TE', 57, 26, 'normal', ''),
    ('AYU', 25, 26, 'normal', ''), ('DSC', 38, 26, 'normal', ''),
    ('PRT', 12, 38, 'electronica', 'tema_estructuras'),
    ('IDL', 31, 38, 'electronica', 'tema_sic'),
    ('SCR', 51, 38, 'normal', ''),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('DEM', 9, 18, 'normal', ''),
    ('COC', 45, 23, 'normal', ''),
    ('QA', 9, 30, 'electronica', ''),
    ('SEG', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]
# Solo lo que define el piso. La decoración se hará aparte.
MUEBLES = [
    # Open space: islas de puestos en tres filas
    M(5, 6, 4, 1, 'escritorio'), M(11, 6, 4, 1, 'escritorio'), M(5, 9, 4, 1, 'escritorio'), M(11, 9, 4, 1, 'escritorio'),
    M(5, 12, 4, 1, 'escritorio'), M(11, 12, 4, 1, 'escritorio'),
    M(22, 4, 1, 9, 'estante'),
    # Cubículos: un escritorio al fondo de cada uno
    *[M(x, 2, 3, 1, 'escritorio') for x in NORTE_X], M(25, 13, 2, 1, 'escritorio'), M(39, 13, 2, 1, 'escritorio'),
    # Auditorio: pantalla y filas de asientos
    M(44, 4, 14, 1, 'pantalla', False), M(44, 6, 14, 1, 'banco'), M(44, 8, 14, 1, 'banco'), M(44, 10, 14, 1, 'banco'),
    # Sala de demos
    M(11, 17, 7, 1, 'pantalla', False), M(12, 19, 5, 1, 'mesa'),
    # Cafetería: barra y mesas
    M(47, 16, 6, 1, 'mostrador'), M(48, 20, 3, 2, 'mesa'), M(53, 20, 3, 2, 'mesa'), M(48, 23, 3, 1, 'mesa'),
    # QA: puestos de prueba; mesa de ayuda: dos filas de cabinas
    M(11, 28, 3, 1, 'escritorio'), M(15, 28, 3, 1, 'escritorio'), M(11, 32, 3, 1, 'escritorio'), M(15, 32, 3, 1, 'escritorio'),
    M(21, 29, 10, 1, 'escritorio'), M(21, 32, 10, 1, 'escritorio'),
    # Sala de descanso: sofás y mesa
    M(34, 28, 4, 1, 'sofa'), M(40, 28, 4, 1, 'sofa'), M(37, 31, 3, 2, 'mesa'),
    # Prototipos, I+D y Scrum
    M(9, 41, 8, 2, 'mesa'),
    M(23, 41, 3, 2, 'servidor'), M(29, 41, 3, 2, 'servidor'), M(35, 41, 3, 2, 'servidor'),
    M(23, 45, 3, 2, 'servidor'), M(29, 45, 3, 2, 'servidor'),
    M(48, 41, 6, 2, 'mesa'),
]
# Luces: las de sensor de presencia (se encienden al moverse dentro) y los pilotos rojos.
LUCES = [(10, 9, 90, 'sensor'), (32, 8, 70, 'sensor'), (50, 9, 90, 'sensor'), (26, 30, 80, 'sensor'),
         (38, 30, 80, 'sensor'), (14, 19, 60, 'sensor'), (52, 18, 90, 'sensor'), (14, 30, 70, 'sensor'),
         (7, 24, 80, 'piloto'), (50, 30, 70, 'piloto'), (32, 43, 90, 'piloto')]
LEYENDA_EXTRA = [((255, 236, 170), 'luz con sensor de presencia')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('ticket de soporte', 22, 34, 'objeto'), ('llave zona de estudio', 12, 34, 'objeto'),
    ('pase (baja al lobby)', 29, 12, 'objeto'), ('modulo LOGICA', 17, 13, 'objeto'),
    ('MP5', 58, 19, 'objeto'), ('diario Tomas 3', 43, 33, 'objeto'), ('diario Tomas 4', 8, 43, 'objeto'),
    ('prof.', 17, 43, 'prof'), ('prof.', 41, 46, 'prof'), ('prof.', 58, 12, 'prof'),
    ('expediente', 21, 12, 'secreto'), ('v Lobby (pase)', 3, 26, 'salida'), ('^ P2', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(12, 8), (30, 8), (52, 18), (26, 30), (38, 33), (26, 43), (10, 36), (50, 12), (15, 24)]
