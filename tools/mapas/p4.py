"""P4 — Infraestructura y TI. Mapa v3 (0.77).

Identidad: piso técnico, frío azulado, ruido de ventiladores y LEDs de racks.
Cambios respecto a v2 (petición del usuario, 4 nov):
- Núcleo común arriba al centro (plantilla.py). El centro de datos ocupa ahora el ala noroeste.
- Ya no hay un gran vidrio negro sobre el atrio: la sala de operaciones conserva un lucernario pequeño
  (vidrio iluminado, se ve el vestíbulo de P1 debajo).
- Puertas electrónicas repartidas: 401 NOC (norte), 407 cuarto eléctrico (centro oeste), 415 sysadmin (centro este).
Unidades: baldosas de 16 px.
"""
from .plantilla import (M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, ESCALERA_SERVICIO, VANO_SERVICIO, PASILLO_N, PASILLO_S,
                        muebles_asc, elemento_ascensor)


def P(tx, ty):
    return tx * 16 + 8, ty * 16 + 8


P4 = {
    'room': 'rm_p4', 'parpadeo': ['411', '421', 'PS'], 'w': 128, 'h': 58, 'piso': 'P4', 'nombre': 'P4 / INFRAESTRUCTURA Y TI',
    'tinte': (168, 196, 236),   # v1.1 (fase 4): paleta del piso: azul de servidores
    'oscuridad': 0.9, 'segura': False, 'padre': '',
    'inicio': (1608, 856),
    'zonas': [
        ('S8P', 'Boveda de cintas antiguas', (58, 53, 18, 4), 'tecnico', 'secreto_p4_cintas'),
        PASILLO_N, PASILLO_S,
        # Fila norte
        ('411', 'Centro de datos / prof. Palacios', (1, 1, 48, 13), 'tecnico', ''),
        ZONA_ASC,
        ('401', 'NOC / Centro de monitoreo / prof. Aristizabal', (72, 1, 28, 13), 'tecnico', ''),
        ('402', 'Help desk', (101, 1, 26, 13), 'vinilo', ''),
        # Banda central
        ('410', 'Sala de operaciones', (1, 20, 38, 18), 'rejilla', ''),
        ('407', 'Cuarto electrico', (40, 20, 14, 10), 'tecnico', ''),
        ('412', 'Sala de baterias UPS', (55, 20, 24, 18), 'tecnico', ''),
        ('413', 'Laboratorio de redes', (80, 20, 24, 18), 'vinilo', ''),
        ('415', 'Administrador de sistemas / prof. Uribe', (105, 20, 22, 8), 'moqueta_gris', ''),
        ('419', 'Servidores antiguos', (105, 29, 11, 9), 'tecnico', ''),
        ('S3P', 'Laboratorio R.P.D.', (117, 29, 10, 9), 'moqueta_roja', 'secreto_p4_rpd'),
        # Fila sur
        ('406', 'Taller de mantenimiento', (1, 44, 22, 13), 'hormigon', ''),
        ('404', 'Almacen de hardware', (24, 44, 16, 13), 'hormigon', ''),
        ('409', 'Vestuarios tecnicos', (41, 44, 16, 13), 'baldosa', ''),
        ('416', 'Cintoteca', (58, 44, 18, 8), 'tecnico', ''),
        ('421', 'Banos inundados', (77, 44, 13, 13), 'baldosa', ''),
        ('524', 'Escalera de servicio', ESCALERA_SERVICIO, 'hormigon', ''),
        ('420', 'Montacargas', (108, 44, 19, 13), 'hormigon', ''),
    ],
    'bloques': NUCLEO + [('418', 'Oficina del turno de TI', (40, 31, 14, 7), 'sala_segura')],
    'vanos': [*VANOS_NUCLEO, VANO_SERVICIO],
    'puertas': [
        ('411', 24, 14, 'normal', ''), ('401', 85, 14, 'electronica', 'tema_redes'), ('402', 112, 14, 'normal', ''),
        ('410', 10, 19, 'normal', ''), ('407', 46, 19, 'electronica', ''), ('412', 66, 19, 'normal', ''),
        ('413', 90, 19, 'normal', ''), ('415', 112, 19, 'electronica', 'tema_so'),
        ('410', 26, 38, 'normal', ''), ('412', 70, 38, 'normal', ''), ('419', 109, 38, 'normal', ''),
        ('406', 10, 43, 'normal', ''), ('404', 31, 43, 'llave', 'llave_numeral'),
        ('409', 48, 43, 'llave', 'llave_punto_coma'), ('416', 66, 43, 'normal', ''),
        ('421', 82, 43, 'normal', ''), ('420', 116, 43, 'normal', ''),
    ],
    'muros_secretos': [((74, 52, 2, 1), 'secreto_p4_cintas'), ((116, 29, 1, 9), 'secreto_p4_rpd')],
    'muebles': [
        # 411 Centro de datos: filas de racks con pasillos fríos y calientes; climatizador al fondo
        M(4, 3, 18, 2, 'servidor'), M(26, 3, 18, 2, 'servidor'), M(4, 7, 18, 2, 'servidor'),
        M(26, 7, 18, 2, 'servidor'), M(4, 11, 18, 2, 'servidor'), M(26, 11, 18, 2, 'servidor'),
        M(46, 1, 3, 4, 'crac'),
        *muebles_asc(),
        # 401 NOC
        M(72, 1, 28, 1, 'cctv'), M(74, 5, 10, 2, 'consola'), M(86, 5, 10, 2, 'consola'), M(74, 9, 10, 2, 'consola'),
        # 402 Help desk
        M(104, 8, 12, 1, 'mostrador'), M(120, 2, 1, 9, 'estante'), M(103, 2, 2, 2, 'cajas'), M(106, 2, 2, 2, 'cajas'),
        M(110, 3, 6, 2, 'mesa'),
        # 410 Sala de operaciones: consolas, mesa de planos y un lucernario pequeño sobre el atrio
        M(14, 26, 10, 6, 'vidrio'), M(3, 21, 8, 2, 'consola'), M(28, 21, 8, 2, 'consola'), M(3, 34, 6, 2, 'mesa'),
        M(30, 33, 5, 3, 'cajas'), M(1, 20, 1, 1, 'planta'),
        # 407 Cuarto eléctrico
        M(41, 27, 12, 2, 'servidor'), M(51, 21, 2, 4, 'servidor'),
        # 412 Sala de baterías UPS
        M(57, 22, 2, 14, 'servidor'), M(62, 22, 2, 14, 'servidor'), M(74, 22, 3, 3, 'crac'), M(73, 33, 4, 3, 'cajas'),
        # 413 Laboratorio de redes
        M(82, 23, 8, 2, 'mesa'), M(93, 23, 8, 2, 'mesa'), M(82, 30, 8, 2, 'mesa'), M(101, 28, 2, 6, 'servidor'),
        M(93, 34, 6, 1, 'estante'),
        # 415 Administrador de sistemas
        M(108, 22, 5, 2, 'mesa'), M(122, 21, 2, 5, 'servidor'), M(117, 25, 4, 2, 'sofa'),
        # 419 Servidores antiguos y laboratorio R.P.D.
        M(106, 30, 2, 6, 'servidor'), M(110, 30, 2, 5, 'servidor'),
        M(119, 30, 4, 3, 'capsula'), M(118, 36, 6, 1, 'cctv'),
        # 406 Taller
        M(2, 45, 8, 2, 'taller'), M(13, 45, 8, 2, 'taller'), M(2, 53, 3, 3, 'cajas'), M(21, 47, 1, 8, 'estante'),
        # 404 Almacén
        M(26, 47, 1, 8, 'estante'), M(30, 47, 1, 7, 'estante'), M(34, 47, 1, 8, 'estante'), M(38, 47, 1, 8, 'estante'),
        # 409 Vestuarios técnicos
        M(42, 45, 2, 8, 'taquillas'), M(54, 45, 2, 8, 'taquillas'), M(46, 50, 6, 1, 'banco_vest'),
        # 416 Cintoteca
        M(60, 46, 14, 3, 'servidor'), M(60, 53, 14, 1, 'estante'),
        # 421 Baños inundados
        M(78, 45, 2, 2, 'inodoro'), M(85, 45, 2, 2, 'inodoro'), M(88, 45, 2, 2, 'inodoro'), M(78, 55, 6, 1, 'lavabo'),
        M(79, 49, 9, 5, 'charco', False),
        # 524 Escalera
        M(95, 48, 8, 7, 'escalera', False),
        # 420 Montacargas
        M(118, 45, 8, 8, 'montacargas'), M(110, 46, 3, 3, 'cajas'),
        # Pasillos
        M(1, 15, 1, 1, 'planta'), M(126, 15, 1, 1, 'planta'),
    ],
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p4_subir_p5', 'salida', 1544, 808, 'Subir a P5 por la escalera de servicio', '', 1, 'rm_p5', 1608, 856, ''),
        ('p4_bajar_p3', 'salida', 1640, 808, 'Bajar a P3 (lector de tarjeta)', '', 1, 'rm_p3', 1592, 856, 'tarjeta_p3'),
        ('p4_s2_entrada', 'salida', 752, 632, 'Entrar a la oficina del turno de TI 418', '', 1, 'rm_p4_s2', 168, 136, ''),
        elemento_ascensor('p4'),
        ('p4_tarjeta', 'pickup', *P(48, 24), 'Recoger tarjeta de mantenimiento', 'tarjeta_p3', 1),
        ('p4_modulo_red', 'pickup', 1256, 184, 'Recoger modulo de nucleo RED', 'modulo_red', 1),
        ('p4_noc', 'nota', 1528, 56, 'Mirar las camaras del atrio'),
        ('p4_llave_numeral', 'pickup', 264, 840, 'Recoger llave #', 'llave_numeral', 1),
        ('p4_llave_hemeroteca', 'pickup', 456, 872, 'Recoger llave de hemeroteca', 'llave_hemeroteca', 1),
        ('p4_balas_almacen', 'pickup', 584, 728, 'Recoger municion x16', 'balas', 16),
        ('p4_vendas_almacen', 'pickup', 520, 888, 'Recoger vendas x2', 'cura', 2),
        ('p4_cartuchos_vest', 'pickup', 712, 888, 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p4_disco_cintas', 'pickup', 1032, 808, 'Recoger disco de respaldo', 'disco', 1),
        ('p4_kit_cintas', 'pickup', 1056, 808, 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p4_cintas', 'nota', 952, 808, 'Leer el registro de copias'),
        ('diario_tecnico_1', 'nota', 792, 840, 'Leer un diario olvidado en la banca'),   # 0.83: diario de Tomas (1/4)
        ('secreto_p4_cintas', 'pared_secreta', 1208, 824, 'Examinar el panel del fondo', '', 1, '', 0, 0, 'leida_p4_cintas'),
        ('p4_cinta_0001', 'nota', 1000, 888, 'Leer la etiqueta de la cinta 0001'),
        ('p4_magnum_boveda', 'pickup', 1160, 888, 'Recoger municion Magnum x6', 'balas_magnum', 6),
        ('p4_banos', 'escondite', 1272, 840, 'Ocultarse en un cubiculo'),
        ('p4_bateria_banos', 'pickup', 1416, 872, 'Recoger bateria', 'bateria', 1),
        ('p4_balas_help', 'pickup', 1960, 200, 'Recoger municion x8', 'balas', 8),
        ('p4_helpdesk', 'nota', 1704, 104, 'Leer los tickets pendientes'),
        ('p4_sysadmin', 'nota', 1768, 408, 'Usar el PC del administrador'),
        ('prof_aristizabal', 'nota', 1528, 136, 'Leer la nota de la profesora Aristizabal'),
        ('prof_uribe', 'nota', 1992, 424, 'Leer la nota de la profesora Uribe'),
        ('prof_palacios', 'nota', *P(46, 12), 'Leer la nota del profesor Palacios'),
        ('secreto_p4_rpd', 'pared_secreta', 1848, 536, 'Examinar el rack 7', '', 1, '', 0, 0, 'leida_p4_sysadmin'),
        ('p4_lucernario', 'nota', *P(18, 24), 'Mirar hacia abajo a traves del vidrio'),
        ('p4_racks', 'escondite', *P(24, 9), 'Ocultarse entre los racks'),
        ('p4_vendas_dc', 'pickup', *P(45, 6), 'Recoger vendas x2', 'cura', 2),
        ('p4_bateria_dc', 'pickup', *P(2, 13), 'Recoger bateria', 'bateria', 1),
        ('p4_balas_ups', 'pickup', *P(67, 34), 'Recoger municion x8', 'balas', 8),
        ('p4_redes', 'escondite', *P(97, 36), 'Ocultarse tras el armario de red'),
        ('p4_montacargas', 'salida', 1944, 872, 'Bajar en el montacargas al sotano', '', 1, 'rm_sotano', 1560, 440, 'monumento_activado'),
        ('momo_04', 'pickup', 2008, 200, 'Recoger figura Momo', 'momo', 1),
        ('momo_05', 'pickup', *P(35, 29), 'Recoger figura Momo', 'momo', 1),
        ('momo_13', 'pickup', 2008, 488, 'Recoger figura Momo', 'momo', 1),
        ('momo_14', 'pickup', *P(60, 21), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 2012, 63, 'caja:balas_magnum:6'),  # 0.78: contenedor con botin (hackeo del banco)
        ('obj_cajon_llave', 1660, 367, 'cajon:balas:8'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    'enemigos': [
        ('p4_dc_01', *P(24, 6), *P(24, 16)),
        ('p4_dc_02', *P(2, 9), *P(65, 17)),
        ('p4_luc_01', *P(4, 25), *P(36, 30)),
        ('p4_ps_01', 328, 648, 1416, 664),
        ('p4_noc_01', 1448, 200, 1208, 200),
        ('p4_taller_01', 88, 808, 296, 888),
        ('p4_redes_01', *P(84, 27), *P(99, 32)),
    ],
}

S2 = {
    'room': 'rm_p4_s2', 'w': 20, 'h': 11, 'piso': 'P4', 'nombre': 'SALA SEGURA / 418 OFICINA DEL TURNO DE TI',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_p4', 'marca_padre': (752, 632),
    'inicio': (168, 136),
    'zonas': [('418', 'Oficina del turno de TI', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(2, 1, 10, 1, 'cctv'), M(3, 3, 6, 2, 'consola'), M(14, 1, 4, 2, 'servidor'), M(15, 6, 3, 3, 'sofa'),
    ],
    'elementos': [
        ('p4s2_salida', 'salida', 168, 152, 'Salir al pasillo de servicio de P4', '', 1, 'rm_p4', 752, 648, ''),
        ('p4s2_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p4s2_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('p4s2_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('p4s2_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P4, S2]
