"""Piso 1 — I+D y servicio médico. PROPUESTA de plano (aún no entra en el juego).

Mismo edificio que los pisos 3 y 2 (plano del usuario): contorno, núcleo de dos ascensores, escaleras de emergencia,
pasillos de la fachada y cuarto de seguridad en su sitio. Lo que cambia es el interior:
- El Piso 3 son despachos abiertos; el Piso 2, salas técnicas grandes. Aquí todo está COMPARTIMENTADO: salas pequeñas,
  esclusas y una unidad de cuarentena con seis celdas de aislamiento donde arriba está la plaza.
- Donde arriba está la terraza, la SALA DE CULTIVOS: el origen del brote. El tejido R.P.D. sale de ahí y se extiende por
  el pasillo sur, las últimas celdas y parte del pasillo central.
Regla: el tejido R.P.D. cruje al pisarlo: tus pasos se oyen el doble de lejos. Las rutas limpias son más largas.
Luz: roja de emergencia (pilotos) y algún aplique que parpadea en la enfermería; el resto, a oscuras.
Puzle del piso: triaje (protocolo) -> enfermería (hackeo) -> llave de cuarentena -> unidad de cuarentena -> celda 5
(pase de recepción) -> laboratorio de virología (módulo LÓGICA) -> escaleras abajo con el pase.
Rectángulos en baldosas (x, y, ancho, alto), en la misma rejilla que tools/mapas_v5/p3_fiel.py (61 x 49).
"""
from .casco import M

W, H = 61, 49
NOMBRE = 'PISO 1 / I+D Y SERVICIO MEDICO'
REGLA = 'El tejido R.P.D. cruje al pisarlo: tus pasos se oyen el doble de lejos. Las rutas limpias son mas largas.'

CELDAS_X = (20, 24, 28, 32, 36, 40)   # seis celdas de 3 x 5 (la ultima, 4 x 5), separadas por un muro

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
    # Interior propio del piso 1: salas pequeñas y esclusas
    ('TRI', 'Triaje', (10, 4, 9, 8), 'clinico', ''),
    ('ENF', 'Enfermeria', (10, 13, 9, 9), 'clinico', ''),
    ('FAR', 'Farmacia', (20, 4, 3, 10), 'clinico', ''),
    ('VIR', 'Laboratorio de virologia', (24, 2, 17, 12), 'clinico', ''),
    ('BIO', 'Biobanco', (42, 4, 8, 10), 'clinico', ''),
    ('PRT', 'Prototipos medicos / prof. M. Orozco', (51, 4, 9, 10), 'tecnico', ''),
    ('DES', 'Descontaminacion', (46, 15, 14, 7), 'baldosa', ''),
    ('RAY', 'Radiologia', (10, 27, 9, 8), 'tecnico', ''),
    ('CUP', 'Unidad de cuarentena', (20, 27, 25, 2), 'clinico', ''),
] + [
    (f'C{k + 1}', f'Celda de aislamiento {k + 1}', (x, 30, 4 if k == 5 else 3, 5), 'clinico', '') for k, x in enumerate(CELDAS_X)
] + [
    ('SEG', 'Cuarto de seguridad', (46, 27, 9, 8), 'seguridad', ''),
    ('MOR', 'Morgue', (7, 39, 12, 6), 'clinico', ''),
    ('CUL', 'Sala de cultivos R.P.D. / prof. Duque', (20, 39, 25, 9), 'tecnico', ''),
    ('ETI', 'Comite de bioetica / prof. Valencia', (46, 39, 12, 6), 'moqueta_gris', ''),
]
BLOQUES = [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')]
VANOS = []
# Puertas en muros horizontales: (zona, x, fila, tipo, llave)
PUERTAS = [
    ('FAR', 20, 14, 'normal', ''),
    ('VIR', 32, 14, 'electronica', ''),                     # reto del banco
    ('BIO', 42, 14, 'normal', ''),
    ('DES', 51, 22, 'normal', ''),
    ('CUP', 31, 26, 'llave', 'llave_cuarentena'),
] + [
    (f'C{k + 1}', x, 29, 'electronica' if k == 1 else 'normal', '') for k, x in enumerate(CELDAS_X)
] + [
    ('MOR', 12, 38, 'normal', ''),
    ('CUL', 31, 38, 'electronica', 'tema_sic'),
    ('ETI', 51, 38, 'electronica', 'tema_auditoria'),
]
# Puertas en muros verticales: (zona, x del muro, primera fila, tipo, llave)
PUERTAS_V = [
    ('TRI', 9, 7, 'normal', ''),
    ('ENF', 9, 16, 'electronica', ''),
    ('PRT', 50, 8, 'electronica', 'tema_estructuras'),     # esclusa desde el biobanco
    ('RAY', 9, 30, 'normal', ''),
    ('SEG', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]
# Solo lo que define el piso. La decoración se hará aparte.
MUEBLES = [
    # Triaje: bancos de espera; enfermería: camillas
    M(11, 5, 6, 1, 'banco'), M(11, 8, 6, 1, 'banco'),
    M(11, 14, 1, 2, 'camilla'), M(14, 14, 1, 2, 'camilla'), M(17, 14, 1, 2, 'camilla'),
    M(11, 19, 1, 2, 'camilla'), M(17, 19, 1, 2, 'camilla'),
    # Farmacia: estantería a lo largo
    M(22, 4, 1, 9, 'estante'),
    # Virología: mesas de laboratorio y campanas
    M(26, 4, 5, 2, 'mesa'), M(34, 4, 5, 2, 'mesa'), M(26, 9, 5, 2, 'mesa'), M(34, 9, 5, 2, 'mesa'),
    # Biobanco: congeladores; prototipos: banco de trabajo
    M(43, 5, 6, 1, 'archivo'), M(43, 9, 6, 1, 'archivo'), M(52, 6, 6, 2, 'mesa'),
    # Descontaminación: duchas
    M(48, 16, 2, 2, 'cabina'), M(52, 16, 2, 2, 'cabina'), M(56, 16, 2, 2, 'cabina'),
    # Radiología: escáner
    M(12, 29, 4, 3, 'capsula'),
    # Morgue: cámaras frigoríficas
    M(8, 40, 10, 1, 'archivo'),
    # Sala de cultivos: tanques
    M(23, 41, 3, 2, 'capsula'), M(29, 41, 3, 2, 'capsula'), M(35, 41, 3, 2, 'capsula'),
    M(23, 45, 3, 2, 'capsula'), M(29, 45, 3, 2, 'capsula'),
    # Bioética: mesa
    M(50, 41, 4, 2, 'mesa'),
] + [M(x + 2, 31, 1, 2, 'camilla') for x in CELDAS_X]   # una camilla en cada celda
# Tejido R.P.D. en el suelo (cruje): sale de la sala de cultivos.
TEJIDO = [(20, 39, 25, 9), (14, 36, 32, 2), (32, 30, 11, 5), (34, 27, 11, 2), (36, 23, 10, 3), (7, 41, 6, 4)]
# Luces: pilotos rojos de emergencia y apliques que parpadean en la enfermería.
LUCES = [(7, 24, 80, 'piloto'), (50, 25, 80, 'piloto'), (14, 5, 70, 'piloto'), (22, 28, 70, 'piloto'),
         (42, 28, 70, 'piloto'), (32, 43, 90, 'piloto'), (14, 17, 60, 'aplique'), (31, 7, 60, 'aplique')]
# Objetos de la historia (para el plano): (texto, x, y, tipo)
CLAVE = [
    ('protocolo de cierre', 15, 10, 'objeto'), ('llave cuarentena', 12, 20, 'objeto'),
    ('pase (baja al lobby)', 37, 33, 'objeto'), ('modulo LOGICA', 26, 12, 'objeto'),
    ('MP5', 58, 19, 'objeto'), ('diario Tomas 3', 39, 12, 'objeto'), ('diario Tomas 4', 9, 43, 'objeto'),
    ('prof.', 56, 12, 'prof'), ('prof.', 41, 46, 'prof'), ('prof.', 56, 43, 'prof'),
    ('paciente cero', 17, 33, 'secreto'), ('v Lobby (pase)', 3, 26, 'salida'), ('^ P2', 3, 18, 'salida'),
    ('sala segura', 51, 31, 'salida'), ('A', 31, 24, 'ascensor'),
]
ENEMIGOS = [(15, 24), (30, 7), (54, 19), (30, 28), (34, 33), (26, 43), (41, 44), (10, 36)]
