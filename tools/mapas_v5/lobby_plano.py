"""Lobby (planta baja). PROPUESTA de plano (aún no entra en el juego; sustituirá al vestíbulo antiguo de rm_lobby).

Mismo edificio que los pisos 3, 2 y 1 (plano del usuario): contorno, núcleo de dos ascensores, escaleras de emergencia y
pasillos de fachada en su sitio. La distribución es la de una planta baja:
- Toda la mitad sur central es un ATRIO abierto de doble altura (donde arriba están la plaza y la terraza), con el
  monumento al Primer Compilador en el centro y la FACHADA DE VIDRIO al sur, con las puertas principales cerradas.
  Sin pasillo sur por el medio: el atrio se abre al pasillo central, a la recepción y a los dos pasillos laterales.
- Al norte, salas de servicio del edificio: kiosco, seguridad física, comedor, auditorio, sala de clientes y la barra
  de café, donde arriba están los despachos.
- Vigilancia (CCTV) ocupa el cuarto de seguridad: aquí no hay sala segura; se abre con la llave de vigilancia del
  Piso 3 y sus cámaras dicen qué módulos faltan.
- Dos salas secretas: el cuarto del vigilante nocturno y la sala de profesores (el Compendio).
- En el auditorio, la llave { } del despacho del director (Piso 3, opcional): obliga a volver arriba.
Regla: los relámpagos entran por la fachada de vidrio e iluminan el atrio un instante: lo ves todo... y ellos a ti.
Los infectados del lobby son lentos, pero muchos.
Puzle: con los tres módulos (RED, DATOS, LÓGICA) se activa el monumento y se abre el acceso de mantenimiento de su base,
que baja al parqueadero.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'LOBBY / PLANTA BAJA'
REGLA = ('Los relampagos entran por la fachada de vidrio e iluminan el atrio un instante: lo ves todo... y ellos a ti. '
         'Los infectados del lobby son lentos, pero muchos.')

ZONAS = [
    # Lo que no cambia: escaleras, pasillos de fachada, pasillos del núcleo y pasillo central.
    ('TO_N', 'Pasillo oeste', (3, 5, 6, 11), 'pasillo', ''),
    ('TO_M', 'Pasillo oeste (junto a la escalera)', (6, 16, 3, 13), 'pasillo', ''),
    ('TO_S', 'Pasillo oeste (sur)', (3, 29, 6, 7), 'pasillo', ''),
    ('ESC', 'Escaleras de emergencia', (2, 17, 3, 11), 'hormigon', ''),
    ('PNB', 'Pasillo norte del nucleo', (20, 15, 25, 2), 'pasillo', ''),
    ('PCL', 'Pasillo oeste del nucleo', (20, 17, 3, 6), 'pasillo', ''),
    ('PCR', 'Pasillo este del nucleo', (42, 17, 3, 6), 'pasillo', ''),
    ('BAN', 'Pasillo central', (9, 23, 51, 3), 'pasillo', ''),
    ('TE', 'Pasillo este', (56, 26, 4, 10), 'pasillo', ''),
    ('PSW', 'Pasillo sur (oeste)', (3, 36, 16, 2), 'pasillo', ''),
    ('PSE', 'Pasillo sur (este)', (46, 36, 14, 2), 'pasillo', ''),
    # Planta baja
    ('KIO', 'Kiosco y prensa', (10, 4, 9, 8), 'madera', ''),
    ('SFI', 'Seguridad fisica / prof. Sepulveda', (10, 13, 9, 9), 'moqueta_gris', ''),
    ('SVG', 'Cuarto del vigilante nocturno', (20, 4, 3, 10), 'moqueta_roja', 'secreto_p1_vigilante'),
    ('COM', 'Comedor', (24, 2, 17, 12), 'baldosa', ''),
    ('AUD', 'Auditorio / prof. Villegas', (42, 4, 9, 10), 'moqueta_roja', ''),
    ('CLI', 'Sala de clientes / prof. Cardona', (52, 4, 8, 10), 'moqueta_azul', ''),
    ('COF', 'Barra de cafe', (46, 15, 14, 7), 'madera', ''),
    ('REC', 'Recepcion', (10, 27, 9, 8), 'marmol', ''),
    ('ATR', 'Atrio y vestibulo', (20, 27, 25, 21), 'marmol', ''),
    ('VIG', 'Vigilancia / CCTV', (46, 27, 9, 8), 'tecnico', ''),
    ('GUA', 'Guardarropa', (7, 39, 12, 6), 'moqueta_gris', ''),
    ('EXP', 'Sala de exposiciones', (46, 39, 7, 6), 'marmol', ''),
    ('SPR', 'Sala de profesores', (54, 39, 4, 6), 'madera', 'secreto_p1_profesores'),
]
ABIERTAS = ['ATR']   # el atrio es el centro de la planta: no es una «habitación» para la vista de sala
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = [
    (24, 26, 17, 1),   # el pasillo central se abre al atrio
    (19, 28, 1, 6),    # recepción <-> atrio
    (19, 36, 1, 2), (45, 36, 1, 2),   # pasillos sur <-> atrio
]
MUROS_SECRETOS = [((20, 14, 2, 1), 'secreto_p1_vigilante'), ((53, 41, 1, 2), 'secreto_p1_profesores')]
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('COM', 28, 14, 'normal', ''), ('COM', 36, 14, 'normal', ''),
    ('AUD', 43, 14, 'llave', 'llave_punto_coma'),
    ('CLI', 55, 14, 'electronica', 'tema_proyectos'),
    ('COF', 51, 22, 'normal', ''),
    ('GUA', 12, 38, 'normal', ''),
    ('EXP', 49, 38, 'normal', ''),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('KIO', 9, 7, 'normal', ''),
    ('SFI', 9, 16, 'electronica', 'tema_arquitectura'),
    ('REC', 9, 30, 'normal', ''),
    ('VIG', 55, 30, 'llave', 'llave_vigilancia'),
    ('ESC', 5, 23, 'normal', ''),
]
# Solo lo que define la planta. La decoración se hará aparte.
MUEBLES = [
    # Atrio: el monumento y cuatro jardineras
    M(29, 33, 8, 5, 'monumento'),
    M(20, 47, 25, 1, 'fachada'),   # la fachada de vidrio, por dentro: lluvia, relampagos y las puertas principales
    M(22, 29, 2, 2, 'jardinera'), M(41, 29, 2, 2, 'jardinera'), M(22, 44, 2, 2, 'jardinera'), M(41, 44, 2, 2, 'jardinera'),
    # Recepción: mostrador frente al atrio
    M(16, 28, 1, 6, 'mostrador'),
    # Kiosco y seguridad física
    M(11, 5, 6, 1, 'estante'), M(11, 9, 4, 1, 'mostrador'), M(11, 14, 6, 1, 'consola'), M(16, 19, 2, 2, 'cajas'),
    # Comedor: mesas y barra de la cocina
    M(26, 4, 4, 2, 'mesa'), M(32, 4, 4, 2, 'mesa'), M(26, 8, 4, 2, 'mesa'), M(32, 8, 4, 2, 'mesa'), M(38, 3, 1, 8, 'mostrador'),
    # Auditorio, sala de clientes y barra de café
    M(43, 4, 7, 1, 'pantalla', False), M(44, 6, 6, 1, 'banco'), M(44, 8, 6, 1, 'banco'), M(44, 10, 6, 1, 'banco'),
    M(53, 6, 3, 1, 'sofa'), M(54, 9, 3, 2, 'mesa'),
    M(47, 16, 6, 1, 'mostrador'), M(48, 19, 3, 1, 'mesa'), M(54, 19, 3, 1, 'mesa'),
    # Vigilancia: muro de pantallas y consola
    M(47, 27, 7, 1, 'pantalla', False), M(47, 29, 6, 1, 'consola'),
    # Guardarropa, exposiciones, sala de profesores y cuarto del vigilante
    M(8, 40, 10, 1, 'estante'), M(48, 41, 3, 2, 'mesa'), M(55, 41, 2, 2, 'mesa'), M(21, 5, 1, 2, 'cajas'),
]
# Fachada de vidrio al sur del atrio (muro de la fila 48): por ahí entran la lluvia y los relámpagos.
VENTANALES = [(20, 48, 25, 1)]
LUCES = [(24, 45, 90, 'relampago'), (32, 45, 90, 'relampago'), (40, 45, 90, 'relampago'),
         (7, 24, 80, 'piloto'), (50, 25, 70, 'piloto'), (50, 28, 60, 'led'), (32, 36, 70, 'piloto')]
LEYENDA_EXTRA = [((150, 170, 255), 'relampago (fachada de vidrio)'), ((120, 200, 230), 'fachada de vidrio'),
                 ((200, 90, 220), 'muro secreto')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('monumento: 3 ranuras', 32, 38, 'objeto'), ('v parqueadero (monumento activo)', 32, 32, 'salida'),
    ('puertas principales (cerradas)', 32, 46, 'objeto'), ('llave ;', 16, 43, 'objeto'), ('llave { } (direccion P3)', 50, 7, 'objeto'),
    ('mensaje de Sofia', 12, 33, 'objeto'), ('camaras: modulos', 51, 32, 'objeto'), ('Magnum', 13, 20, 'objeto'),
    ('ultimo mensaje de Leo', 57, 17, 'objeto'),
    ('prof.', 49, 12, 'prof'), ('prof.', 17, 15, 'prof'), ('prof.', 58, 12, 'prof'),
    ('Compendio', 56, 43, 'secreto'), ('vigilante', 21, 12, 'secreto'), ('expediente', 47, 44, 'secreto'),
    ('^ P1', 3, 18, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(24, 31), (40, 31), (26, 41), (38, 42), (33, 45), (23, 37), (42, 38),
            (15, 24), (50, 24), (30, 7), (52, 18), (10, 36), (52, 36)]
