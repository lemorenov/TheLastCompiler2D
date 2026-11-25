"""Piso 1 — Desarrollo de software e I+D. PROPUESTA de plano (aún no entra en el juego).

Mismo edificio que los pisos 3 y 2 (plano del usuario): contorno, núcleo de dos ascensores, escaleras de emergencia,
pasillos de la fachada y cuarto de seguridad en su sitio. Sigue siendo una oficina de software; lo que cambia es el interior:
- El Piso 3 son despachos de dirección; el Piso 2, salas técnicas grandes. Aquí es donde trabajan los equipos: un open space
  de desarrollo, salas pequeñas (mesa de ayuda, QA, Scrum, demos, formación) y, donde arriba está la plaza, una ZONA DE
  ESTUDIO con seis cubículos cerrados (el antiguo planteamiento de la cuarentena, ahora cubículos).
- Donde arriba está la terraza, el LABORATORIO DE I+D: donde empezó todo. El tejido R.P.D. sale de ahí y se extiende por
  el pasillo sur, los últimos cubículos y parte del pasillo central.
Regla: el tejido R.P.D. cruje al pisarlo: tus pasos se oyen el doble de lejos. Las rutas limpias son más largas.
Luz: pilotos rojos de emergencia y algún aplique que parpadea; el resto, a oscuras.
Puzle del piso: mesa de ayuda (ticket) -> sala de QA (hackeo) -> llave de la zona de estudio -> cubículo 5 (pase de
recepción) -> open space (módulo LÓGICA) -> escaleras abajo con el pase.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'PISO 1 / DESARROLLO DE SOFTWARE E I+D'
REGLA = 'El tejido R.P.D. cruje al pisarlo: tus pasos se oyen el doble de lejos. Las rutas limpias son mas largas.'

CUBICULOS_X = (20, 24, 28, 32, 36, 40)   # seis cubículos de 3 x 5 (el último, 4 x 5), separados por un muro

ZONAS = [
    # Lo que no cambia de un piso a otro.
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
    # Interior propio del piso 1: los equipos de desarrollo
    ('AYU', 'Mesa de ayuda', (10, 4, 9, 8), 'moqueta_azul', ''),
    ('QA', 'Sala de QA y pruebas', (10, 13, 9, 9), 'vinilo', ''),
    ('MAT', 'Cuarto de material', (20, 4, 3, 10), 'hormigon', ''),
    ('DEV', 'Open space de desarrollo', (24, 2, 17, 12), 'moqueta_gris', ''),
    ('SCR', 'Sala Scrum', (42, 4, 8, 10), 'madera', ''),
    ('PRT', 'Prototipos de hardware / prof. M. Orozco', (51, 4, 9, 10), 'tecnico', ''),
    ('COC', 'Cocina y cafeteria', (46, 15, 14, 7), 'baldosa', ''),
    ('DEM', 'Sala de demos', (10, 27, 9, 8), 'moqueta_azul', ''),
    ('EST', 'Zona de estudio', (20, 27, 25, 2), 'moqueta_gris', ''),
] + [
    (f'C{k + 1}', f'Cubiculo de estudio {k + 1}', (x, 30, 4 if k == 5 else 3, 5), 'moqueta_gris', '')
    for k, x in enumerate(CUBICULOS_X)
] + [
    ('SEG', 'Cuarto de seguridad', (46, 27, 9, 8), 'seguridad', ''),
    ('DSC', 'Sala de descanso', (7, 39, 12, 6), 'vinilo', ''),
    ('IDL', 'Laboratorio de I+D / prof. Duque', (20, 39, 25, 9), 'tecnico', ''),
    ('FOR', 'Sala de formacion / prof. Valencia', (46, 39, 12, 6), 'moqueta_gris', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = []
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('MAT', 20, 14, 'normal', ''),
    ('DEV', 32, 14, 'electronica', ''),                      # reto del banco
    ('SCR', 42, 14, 'normal', ''),
    ('COC', 51, 22, 'normal', ''),
    ('EST', 31, 26, 'llave', 'llave_estudio'),
] + [
    (f'C{k + 1}', x, 29, 'electronica' if k == 1 else 'normal', '') for k, x in enumerate(CUBICULOS_X)
] + [
    ('DSC', 12, 38, 'normal', ''),
    ('IDL', 31, 38, 'electronica', 'tema_sic'),
    ('FOR', 51, 38, 'electronica', 'tema_auditoria'),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('AYU', 9, 7, 'normal', ''),
    ('QA', 9, 16, 'electronica', ''),
    ('PRT', 50, 8, 'electronica', 'tema_estructuras'),     # se entra desde la sala Scrum
    ('DEM', 9, 30, 'normal', ''),
    ('SEG', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]
# Solo lo que define el piso. La decoración se hará aparte.
MUEBLES = [
    # Mesa de ayuda: mostrador; QA: puestos de prueba
    M(11, 5, 7, 1, 'mostrador'),
    M(11, 14, 3, 1, 'escritorio'), M(15, 14, 3, 1, 'escritorio'), M(11, 18, 3, 1, 'escritorio'), M(15, 18, 3, 1, 'escritorio'),
    # Cuarto de material: estantería a lo largo
    M(22, 4, 1, 9, 'estante'),
    # Open space: tres filas dobles de puestos
    M(25, 4, 7, 1, 'escritorio'), M(33, 4, 7, 1, 'escritorio'), M(25, 7, 7, 1, 'escritorio'), M(33, 7, 7, 1, 'escritorio'),
    M(25, 10, 7, 1, 'escritorio'), M(33, 10, 7, 1, 'escritorio'),
    # Sala Scrum: mesa y tablero; prototipos: banco de trabajo
    M(43, 6, 6, 3, 'mesa'), M(52, 6, 6, 2, 'mesa'),
    # Cocina: barra y mesas
    M(47, 16, 6, 1, 'mostrador'), M(49, 19, 3, 1, 'mesa'), M(54, 19, 3, 1, 'mesa'),
    # Sala de demos: pantalla grande y mesa
    M(11, 28, 7, 1, 'pantalla', False), M(12, 31, 5, 2, 'mesa'),
    # Sala de descanso: sofás y mesa baja
    M(8, 40, 4, 1, 'sofa'), M(14, 40, 4, 1, 'sofa'), M(12, 42, 3, 2, 'mesa'),
    # Laboratorio de I+D: racks de prueba invadidos por el tejido
    M(23, 41, 3, 2, 'servidor'), M(29, 41, 3, 2, 'servidor'), M(35, 41, 3, 2, 'servidor'),
    M(23, 45, 3, 2, 'servidor'), M(29, 45, 3, 2, 'servidor'),
    # Sala de formación: filas de pupitres
    M(48, 40, 8, 1, 'escritorio'), M(48, 42, 8, 1, 'escritorio'),
] + [M(x, 34, 3, 1, 'escritorio') for x in CUBICULOS_X]   # un escritorio al fondo de cada cubículo
# Tejido R.P.D. en el suelo (cruje): sale del laboratorio de I+D.
TEJIDO = [(20, 39, 25, 9), (14, 36, 32, 2), (32, 30, 11, 5), (34, 27, 11, 2), (36, 23, 10, 3), (7, 41, 6, 4)]
# Luces: pilotos rojos de emergencia y apliques que parpadean.
LUCES = [(7, 24, 80, 'piloto'), (50, 25, 80, 'piloto'), (14, 6, 70, 'piloto'), (22, 28, 70, 'piloto'),
         (42, 28, 70, 'piloto'), (32, 43, 90, 'piloto'), (14, 16, 60, 'aplique'), (32, 8, 60, 'aplique')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('ticket de soporte', 15, 10, 'objeto'), ('llave zona de estudio', 12, 20, 'objeto'),
    ('pase (baja al lobby)', 37, 33, 'objeto'), ('modulo LOGICA', 26, 12, 'objeto'),
    ('MP5', 58, 19, 'objeto'), ('diario Tomas 3', 39, 12, 'objeto'), ('diario Tomas 4', 9, 43, 'objeto'),
    ('prof.', 56, 12, 'prof'), ('prof.', 41, 46, 'prof'), ('prof.', 56, 43, 'prof'),
    ('expediente', 17, 33, 'secreto'), ('v Lobby (pase)', 3, 26, 'salida'), ('^ P2', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(15, 24), (30, 8), (54, 18), (30, 28), (34, 33), (26, 43), (41, 44), (10, 36)]
