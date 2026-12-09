"""P5 — Dirección y desarrollo (piso de Alan). v1.1: FIEL al plano del usuario «Piso 5 / Dirección Ejecutiva».

La distribución sale de tools/mapas_v5/p3_fiel.py, medida sobre la imagen (1 baldosa = 20 px del plano) y comprobada
superponiéndola al original (tools/vista_p3_fiel.py). Cuando la torre pase a 3 pisos, esta será la planta de arriba.
Regla: APAGÓN TOTAL. Los apliques de pared están sin corriente y solo chisporrotean de vez en cuando; la luz es la
linterna (en un cajón de la oficina de Alan) y dos pilotos rojos (sala segura y escaleras). Terraza al aire libre.

Recorrido: oficina A (Alan; tres cajones = tutorial de los tres tipos de hackeo) -> llave del archivo -> archivo de
proyectos (oficina C: llave de vigilancia y planos) -> cuarto de seguridad (oficina D: pistola y sala segura) ->
escaleras de emergencia (ala oeste) hacia P4.
Opcional: despacho de Leo (oficina B, hackeo web), sala de juntas (hackeo POO), presidencia (hackeo de fundamentos),
despacho del director (llave { }, desde P2) y la terraza bajo la lluvia.
"""
from .plantilla import M
from mapas_v5.p3_fiel import ZONAS, APLIQUES, W, H

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


# Tipo de suelo de cada sala (el plano: madera en las oficinas, baldosa en pasillos y baños, mármol en la plaza).
SUELO = {'OFA': 'moqueta_azul', 'OFB': 'moqueta_azul', 'OFC': 'madera', 'OFD': 'seguridad', 'JUN': 'madera',
         'PRE': 'madera', 'DES': 'madera'}
NOMBRE = {'OFA': 'Oficina A / Alan', 'OFB': 'Oficina B / Leo / prof. Montes', 'OFC': 'Oficina C / archivo de proyectos',
          'OFD': 'Oficina D / cuarto de seguridad', 'JUN': 'Sala de juntas / prof. Zapata y prof. Bermon',
          'PRE': 'Presidencia / prof. A. Orozco',
          'DES': 'Despacho del director', 'ESC': 'Escaleras de emergencia', 'TER': 'Terraza'}
# v1.1 (revision del usuario): los pasos junto a la plaza son pasillos abiertos de arriba abajo (sin puerta en medio
# del pasillo): van desde el pasillo central hasta el pasillo sur.
RECT = {'VC1': (20, 26, 3, 10), 'VC2': (42, 26, 3, 10)}
ZONAS_P5 = [(z, NOMBRE.get(z, n), RECT.get(z, r), SUELO.get(z, s), sec) for z, n, r, s, sec in ZONAS]

# Puertas: las del plano, con su tipo según la historia.
PUERTAS = [
    ('OFB', 14, 22, 'electronica', 'tema_web'),   # su unica puerta, al pasillo central
    ('JUN', 25, 14, 'electronica', 'tema_poo'), ('JUN', 38, 14, 'electronica', ''),
    ('PRE', 54, 14, 'llave', 'llave_bloque'),          # presidencia <-> despacho del director
    ('DES', 51, 22, 'llave', 'llave_bloque'),
    ('BAH', 12, 38, 'normal', ''), ('BAM', 51, 38, 'normal', ''),
    ('TER', 30, 38, 'normal', ''), ('TER', 32, 38, 'normal', ''),   # puertas dobles de cristal
]
# Puertas en muros verticales. v1.1 (revision del usuario): una puerta por oficina, la que da al pasillo principal;
# fuera las segundas puertas sin sentido (oficina B por el oeste, C por el este, D por el oeste, despacho por el oeste).
PUERTAS_V = [
    ('OFA', 9, 9, 'electronica', ''),                    # oficina de Alan: tutorial
    ('PRE', 45, 9, 'electronica', 'tema_fundamentos'),
    ('OFC', 9, 30, 'llave', 'llave_archivo'),
    ('OFD', 55, 30, 'normal', ''),
    ('ESC', 5, 23, 'normal', ''),
]


def silla(x, y):
    return M(x, y, 1, 1, 'silla_oficina', False)


P5 = {
    'room': 'rm_piso3', 'w': W, 'h': H, 'piso': 'P3', 'nombre': 'PISO 3 / DIRECCION Y DESARROLLO',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'abiertas': ['PLZ', 'PLS'],   # la plaza de los ascensores y su salida son paso, no habitacion
    'tinte': (186, 202, 222),   # v1.1 (fase 4): paleta del piso: gris frio de oficina
    'oscuridad': 0.86, 'segura': False, 'padre': '',
    'inicio': P(14, 9),
    'zonas': ZONAS_P5,
    'bloques': [('ASCB', 'Ascensores (2)', (23, 17, 19, 6), 'nucleo_2asc')],
    'vanos': [],
    'puertas': PUERTAS,
    'puertas_v': PUERTAS_V,
    'muros_secretos': [],
    # Apliques sin corriente (chisporrotean) y dos pilotos rojos que guían: sala segura y escaleras.
    'luces': [(x, y, 70, 'aplique') for x, y in APLIQUES] + [(50, 25, 80, 'piloto'), (7, 24, 80, 'piloto')],
    # v1.1 (revision del usuario): oficinas vacias, solo con lo necesario (escritorio y PC de Alan, cajones y cajas
    # son objetos); la decoracion de las salas se rehara con objetos nuevos. Quedan banos, plaza y terraza.
    'muebles': [
        # Plaza: el logo N en el marmol y las jardineras
        M(29, 28, 7, 6, 'logo_n', False), M(24, 23, 2, 2, 'jardinera'), M(39, 23, 2, 2, 'jardinera'),
        M(26, 31, 2, 2, 'jardinera'), M(37, 31, 2, 2, 'jardinera'),
        # Banos: inodoros y lavabos
        M(8, 42, 2, 2, 'inodoro'), M(16, 42, 2, 2, 'inodoro'), M(11, 43, 4, 1, 'lavabo'),
        M(47, 42, 2, 2, 'inodoro'), M(55, 42, 2, 2, 'inodoro'), M(50, 43, 4, 1, 'lavabo'),
        # Terraza: dos mesas redondas, jardineras y la barandilla de cristal
        M(24, 42, 3, 3, 'mesa_redonda'), M(38, 42, 3, 3, 'mesa_redonda'), M(21, 39, 3, 1, 'jardinera'),
        M(41, 39, 3, 1, 'jardinera'), M(27, 39, 2, 2, 'jardinera'), M(35, 39, 2, 2, 'jardinera'),
        M(22, 46, 4, 1, 'jardinera'), M(30, 46, 5, 1, 'jardinera'), M(39, 46, 4, 1, 'jardinera'),
        M(20, 47, 25, 1, 'barandilla'),
    ],
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p5_s1_entrada', 'salida', *P(51, 31), 'Entrar a la sala segura', '', 1, 'rm_piso3_segura', 168, 136, ''),
        ('p5_escalera_servicio', 'salida', *P(3, 26), 'Bajar al Piso 2 por las escaleras de emergencia', '', 1, 'rm_piso2', 56, 376, ''),
        ('p5_despacho_director', 'salida', *P(57, 20), 'Pasar al despacho privado del director', '', 1, 'rm_direccion', 72, 296, ''),
        ('p5_ascensor', 'ascensor', *P(32, 24), 'Llamar al ascensor'),
        # Notas que sirven (historia, ruta o aprendizaje)
        ('p5_leo', 'nota', *P(15, 18), 'Leer la nota de Leo'),
        ('p5_pizarra', 'nota', *P(32, 3), 'Leer la pizarra de la sala de juntas'),
        ('p5_planos', 'nota', *P(15, 30), 'Leer los planos de la torre'),
        ('p5_aula', 'nota', *P(17, 31), 'Leer las notas de la capacitacion'),
        ('p5_agenda', 'nota', *P(53, 8), 'Leer la agenda de la secretaria'),
        ('p5_jefe', 'nota', *P(51, 30), 'Leer la nota del jefe de seguridad'),
        ('pas_nota', 'nota', *P(7, 21), 'Leer el aviso de evacuacion'),
        ('p5_director', 'nota', *P(53, 20), 'Leer el diario del director'),
        # Profesores (4)
        ('prof_zapata', 'nota', *P(26, 11), 'Leer la nota del profesor Zapata'),
        ('prof_bermon', 'nota', *P(38, 11), 'Leer la nota del profesor Bermon'),
        ('prof_montes', 'nota', *P(11, 20), 'Leer la nota del profesor Montes'),
        ('prof_aorozco', 'nota', *P(47, 6), 'Leer la nota de la profesora Orozco'),
        # Recursos (escasos)
        ('p5_pistola', 'pickup', *P(48, 30), 'Recoger pistola', 'pistola', 1),
        ('p5_balas_idf', 'pickup', *P(48, 31), 'Recoger municion x16', 'balas', 16),
        ('p5_balas_lovelace', 'pickup', *P(39, 7), 'Recoger municion x16', 'balas', 16),
        ('p5_botiquin', 'pickup', *P(34, 45), 'Recoger botiquin', 'botiquin', 1),
        ('p5_vendas_banos', 'pickup', *P(13, 41), 'Recoger vendas x2', 'cura', 2),
        ('p5_bateria_banos', 'pickup', *P(52, 41), 'Recoger bateria', 'bateria', 1),
        ('p5_disco_archivo', 'pickup', *P(12, 33), 'Recoger disco de respaldo', 'disco', 1),
        ('p5_linterna_plus', 'pickup', *P(48, 17), 'Recoger linterna tactica', 'linterna_plus', 1),
        # v1.1: el modulo RED pasa al Piso 3 (en el Piso 2 va el de DATOS).
        ('p5_modulo_red', 'pickup', *P(56, 11), 'Recoger modulo de nucleo RED', 'modulo_red', 1),
        # Escondites
        ('p5_banos', 'escondite', *P(9, 40), 'Ocultarse en un cubiculo'),
        ('p5_banos_m', 'escondite', *P(56, 40), 'Ocultarse en un cubiculo'),
        # Momo (mismos identificadores; se reducen cuando la torre pase a 3 pisos)
        ('momo_16', 'pickup', *P(17, 21), 'Recoger figura Momo', 'momo', 1),
        ('momo_11', 'pickup', *P(58, 4), 'Recoger figura Momo', 'momo', 1),
        ('momo_03', 'pickup', *P(58, 34), 'Recoger figura Momo', 'momo', 1),
        ('momo_12', 'pickup', *P(10, 34), 'Recoger figura Momo', 'momo', 1),
        ('momo_02', 'pickup', *P(43, 45), 'Recoger figura Momo', 'momo', 1),
        ('momo_01', 'pickup', *P(3, 5), 'Recoger figura Momo', 'momo', 1),
    ],
    # (objeto, x_px, y_px[, contenido]) — los tres cajones del tutorial, en fila contra la pared norte de la oficina A.
    'objetos': [
        ('obj_escritorio_alan', 200, 121), ('obj_pc_alan', 216, 113),
        ('obj_cajon_llave', 268, 111, 'linterna'),
        ('obj_cajon_llave', 292, 111, 'cuchillo'),
        ('obj_cajon_llave', 316, 111, 'llave_archivo'),
        ('obj_cajon_llave', 924, 111, 'caja:balas:16'),   # caja fuerte de la presidencia
        ('obj_cajon_llave', 196, 479, 'cajon:cura:2'),     # archivador del archivo de proyectos (dentro de la sala)
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p5_pasillo_01', *P(20, 24), *P(50, 24)),
        ('p5_openplan_01', *P(28, 32), *P(37, 29)),
        ('p5_openplan_02', *P(30, 12), *P(35, 4)),
        ('p5_cocina_01', *P(10, 36), *P(55, 36)),
        ('p5_terraza_01', *P(30, 44), *P(33, 44)),
    ],
}

# Decoración de pared fija (px): ventanas en la fachada norte (como las azules del plano) y un reloj parado.
P5['pared_fija'] = (
    [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(11, 17))]
    + [[x * T, 1 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(29, 35))]
    + [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(48, 54))]
    + [[32 * T, 1 * T, 'reloj']]
    + [[x * T, (y - 1) * T, 'aplique'] for x, y in APLIQUES]
)

S1 = {
    'room': 'rm_piso3_segura', 'w': 20, 'h': 11, 'piso': 'P3', 'nombre': 'SALA SEGURA / CUARTO DE SEGURIDAD',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_piso3', 'marca_padre': P(51, 31),
    'inicio': (168, 136),
    'zonas': [('518', 'Cuarto de seguridad', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(3, 1, 8, 1, 'cctv'), M(14, 1, 4, 1, 'archivo'), M(2, 5, 4, 2, 'mesa'), M(16, 4, 2, 4, 'taquillas'),
        M(12, 7, 4, 2, 'sofa'),
    ],
    'elementos': [
        ('p5s1_salida', 'salida', 168, 152, 'Volver al cuarto de seguridad del Piso 3', '', 1, 'rm_piso3', *P(51, 32), ''),
        ('sec_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p5s1_baul', 'baul', 232, 56, 'Abrir el baul de suministros'),
        ('sec_mapa', 'pickup', 184, 72, 'Recoger plano del Piso 3', 'mapa', 1),
        ('sec_vendas', 'pickup', 216, 104, 'Recoger vendas x3', 'cura', 3),
        ('p5s1_disco', 'pickup', 280, 136, 'Recoger disco de respaldo', 'disco', 1),
        ('sec_sofa', 'sofa', 184, 136, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P5, S1]
