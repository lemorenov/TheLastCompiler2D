"""P5 — Desarrollo de software (piso de Alan). Mapa v3 (0.77).

Cambios respecto a v2 (petición del usuario, 4 nov):
- Ascensores arriba al centro (núcleo común, ver plantilla.py). El vestíbulo abre al pasillo norte.
- Puertas electrónicas repartidas: 501 (noroeste), 519 (centro), 513 (suroeste), 512 (sur) y 516 (sureste).
- El despacho del director ya no está dentro de otra oficina: la antesala 520 (secretaría) tiene la puerta doble
  del despacho, en la esquina noreste, como en cualquier planta de dirección.
Unidades: baldosas de 16 px. Rectángulos (x, y, ancho, alto).
"""
from .plantilla import (M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, ESCALERA_SERVICIO, VANO_SERVICIO, PASILLO_N, PASILLO_S,
                        EVAC_X, EVAC_Y, muebles_asc, elemento_ascensor)


def cubiculos(x0, y0, cols, filas, paso_x=6, paso_y=7):
    return [M(x0 + c * paso_x, y0 + f * paso_y, 4, 3, 'cubiculo') for c in range(cols) for f in range(filas)]


P5 = {
    # v1.1 (fase 4): la regla de P5 es el apagon total (el primer contacto): sin fluorescentes ni pantallas;
    # solo la linterna, el circulo de Alan y dos pilotos rojos que marcan la sala segura y la escalera.
    'sin_energia': True,
    'luces': [(81, 41, 90, 'piloto'), (99, 41, 90, 'piloto')],
    'room': 'rm_p5', 'parpadeo': [], 'w': 128, 'h': 58, 'piso': 'P5', 'nombre': 'P5 / DESARROLLO DE SOFTWARE',
    'tinte': (186, 202, 222),   # v1.1 (fase 4): paleta del piso: gris frio de oficina
    'oscuridad': 0.82, 'segura': False, 'padre': '',
    'inicio': (120, 144),
    'zonas': [
        PASILLO_N, PASILLO_S,
        ('TO', 'Pasillo transversal oeste', (16, 19, 4, 20), 'pasillo', ''),
        ('TE', 'Pasillo transversal este', (122, 19, 4, 20), 'pasillo', ''),
        # Fila norte
        ('501', 'Oficina de Alan', (1, 1, 18, 13), 'moqueta_azul', ''),
        ('502', 'Despacho de Leo', (20, 1, 14, 13), 'moqueta_azul', ''),
        ('510', 'Cocina P5', (35, 1, 14, 13), 'baldosa', ''),
        ZONA_ASC,
        ('511', 'Reuniones Lovelace / prof. Bermon', (72, 1, 16, 13), 'madera', ''),
        ('522', 'Bano ejecutivo', (89, 1, 9, 8), 'baldosa', ''),
        ('S2P', 'Sala de panico', (89, 10, 9, 4), 'moqueta_roja', 'secreto_p5_panico'),
        ('520', 'Antesala de direccion', (99, 1, 18, 13), 'moqueta_gris', ''),
        # Banda central
        ('505', 'Impresoras y copias', (1, 20, 14, 8), 'vinilo', ''),
        ('S1P', 'Cuarto del primer servidor', (1, 29, 14, 9), 'tecnico', 'secreto_p5_servidor'),
        ('517', 'Banos', (21, 20, 12, 18), 'baldosa', ''),
        ('507', 'Open plan de desarrollo', (34, 20, 40, 18), 'moqueta_gris', ''),
        ('519', 'Comunicaciones IDF', (75, 20, 14, 9), 'tecnico', ''),
        ('523', 'Archivo de proyectos', (90, 20, 16, 18), 'madera', ''),
        ('515', 'Sala de videoconferencia', (107, 20, 14, 18), 'moqueta_azul', ''),
        # Fila sur
        ('513', 'Sala de capacitacion / prof. A. Orozco', (1, 44, 22, 13), 'vinilo', ''),
        ('514', 'Jefe de desarrollo', (24, 44, 16, 13), 'moqueta_gris', ''),
        ('512', 'Sala de descanso / prof. Zapata', (41, 44, 22, 13), 'moqueta_azul', ''),
        ('516', 'Estudio web y UX / prof. Montes', (64, 44, 26, 13), 'vinilo', ''),
        ('524', 'Escalera de servicio', ESCALERA_SERVICIO, 'hormigon', ''),
        ('535', 'Terraza', (108, 44, 19, 13), 'exterior', ''),
    ],
    'bloques': NUCLEO + [
        ('518', 'Cuarto de seguridad', (75, 30, 14, 8), 'sala_segura'),
        ('521', 'Despacho del director', (118, 1, 9, 13), 'despacho'),
    ],
    'vanos': [
        *VANOS_NUCLEO,
        (98, 3, 1, 2),     # bano ejecutivo <-> antesala
        (20, 27, 1, 2),    # banos <-> pasillo transversal oeste
        VANO_SERVICIO,
    ],
    # (zona, x, fila_muro, tipo, llave)
    'puertas': [
        ('501', 9, 14, 'electronica', ''), ('502', 26, 14, 'normal', ''), ('510', 41, 14, 'normal', ''),
        ('511', 79, 14, 'llave', 'llave_punto_coma'), ('520', 107, 14, 'normal', ''),
        ('505', 7, 19, 'normal', ''), ('507', 42, 19, 'normal', ''), ('507', 64, 19, 'normal', ''),
        ('519', 81, 19, 'electronica', ''), ('523', 97, 19, 'llave', 'llave_archivo'),
        ('507', 54, 38, 'normal', ''), ('515', 113, 38, 'llave', 'atrancada'),
        ('513', 10, 43, 'electronica', 'tema_fundamentos'), ('514', 31, 43, 'normal', ''),
        ('512', 51, 43, 'electronica', 'tema_poo'), ('516', 76, 43, 'electronica', 'tema_web'),
        ('535', 116, 43, 'llave', 'atrancada'),   # v1.1 (fase 4): atrancada desde fuera
    ],
    'muros_secretos': [
        ((1, 28, 14, 1), 'secreto_p5_servidor'),
        ((89, 9, 9, 1), 'secreto_p5_panico'),
    ],
    'muebles': [
        # 501 Alan (escritorio, PC y los tres cajones son objetos propios). 0.79: decorada a mano.
        M(5, 7, 7, 4, 'alfombra', False),
        M(1, 1, 1, 1, 'planta'), M(7, 1, 4, 1, 'estante'), M(11, 1, 1, 1, 'cafetera'), M(12, 1, 1, 1, 'nevera_mini'),
        M(1, 13, 2, 1, 'ref_armario_doble'),
        # 0.81: más objetos de las láminas: archivo, rincón de reuniones, segundo puesto con computador y detalles.
        M(13, 1, 1, 1, 'ref_trofeo'), M(13, 2, 1, 1, 'ref_ventilador', False),
        M(1, 3, 1, 1, 'ref_armario'), M(1, 4, 1, 1, 'ref_estante_libros'), M(1, 5, 1, 1, 'ref_librero'),
        M(6, 3, 1, 1, 'ref_mochila', False), M(12, 4, 1, 1, 'ref_libros', False),
        M(2, 9, 2, 2, 'ref_mesa_vidrio'), M(2, 11, 1, 1, 'silla_oficina', False), M(3, 11, 1, 1, 'silla_oficina', False),
        M(4, 9, 1, 1, 'silla_oficina', False),
        M(15, 6, 2, 1, 'ref_computador'), M(15, 7, 1, 1, 'silla_oficina', False), M(17, 6, 1, 1, 'ref_telefono'),
        M(14, 6, 1, 1, 'ref_papelera', False), M(18, 8, 1, 1, 'ref_caja_carton'),
        M(13, 10, 3, 2, 'sofa'), M(13, 12, 2, 1, 'mesa_centro'), M(16, 11, 1, 1, 'sillon_club'),
        M(18, 13, 1, 1, 'maceta_grande'), M(1, 7, 1, 1, 'planta'),
        M(17, 9, 1, 1, 'lampara_pie', False), M(8, 12, 1, 1, 'perchero', False), M(6, 6, 1, 1, 'papelera', False),
        M(5, 12, 2, 1, 'escritorio_alan'),
        # 502 Leo
        M(23, 3, 5, 2, 'mesa'), M(20, 1, 2, 3, 'archivo'), M(33, 1, 1, 1, 'planta'), M(27, 9, 4, 2, 'sofa'),
        # 510 Cocina
        M(35, 1, 10, 2, 'cocina'), M(37, 6, 5, 2, 'comedor'), M(37, 10, 5, 2, 'comedor'), M(47, 1, 2, 2, 'agua'),
        M(37, 12, 1, 1, 'ref_expendedora_cola'), M(38, 12, 1, 1, 'ref_expendedora_snacks'),
        M(44, 12, 1, 1, 'ref_expendedora_cafe'), M(45, 12, 1, 1, 'ref_fuente_agua'),
        # Vestíbulo de ascensores
        *muebles_asc(),
        # 511 Lovelace
        M(75, 4, 10, 4, 'reunion'), M(76, 1, 8, 1, 'pizarra', False), M(72, 1, 1, 1, 'planta'), M(87, 1, 1, 1, 'planta'),
        # 522 Baño ejecutivo y sala de pánico
        M(89, 1, 3, 1, 'lavabo'), M(93, 1, 2, 2, 'inodoro'), M(89, 10, 2, 1, 'archivo'), M(92, 10, 4, 1, 'cctv'),
        # 520 Antesala (secretaría)
        M(102, 4, 6, 2, 'mesa'), M(100, 9, 4, 2, 'sofa'), M(110, 1, 3, 1, 'archivo'), M(116, 1, 1, 1, 'planta'),
        M(116, 11, 1, 1, 'planta'),
        # 505 Copias y primer servidor
        M(2, 20, 4, 2, 'fotocopiadora'), M(10, 20, 4, 1, 'archivo'), M(12, 25, 2, 2, 'cajas'),
        M(2, 30, 2, 6, 'servidor'), M(6, 36, 4, 1, 'cctv'), M(11, 30, 2, 2, 'cajas'),
        # 517 Baños
        M(22, 21, 2, 2, 'inodoro'), M(25, 21, 2, 2, 'inodoro'), M(28, 21, 2, 2, 'inodoro'), M(23, 35, 6, 1, 'lavabo'),
        # 507 Open plan
        *cubiculos(37, 23, 6, 2), M(46, 20, 10, 1, 'pizarra', False), M(72, 20, 2, 2, 'agua'),
        # 519 IDF
        M(76, 21, 2, 5, 'servidor'), M(85, 21, 2, 5, 'servidor'), M(86, 27, 2, 1, 'cajas'),
        # 523 Archivo de proyectos
        M(92, 23, 5, 1, 'archivo'), M(99, 23, 5, 1, 'archivo'), M(92, 27, 5, 1, 'archivo'), M(99, 27, 5, 1, 'archivo'),
        M(92, 31, 5, 1, 'archivo'), M(99, 31, 5, 1, 'archivo'),
        # 515 Videoconferencia
        M(109, 23, 10, 3, 'reunion'), M(109, 20, 10, 1, 'pantalla', False), M(120, 36, 1, 1, 'planta'),
        # 513 Aula
        M(3, 48, 7, 1, 'mesa'), M(13, 48, 7, 1, 'mesa'), M(3, 51, 7, 1, 'mesa'), M(13, 51, 7, 1, 'mesa'),
        M(5, 56, 12, 1, 'pizarra', False),
        # 514 Jefe de desarrollo
        M(26, 48, 5, 2, 'mesa'), M(36, 44, 3, 1, 'archivo'), M(33, 53, 4, 2, 'sofa'),
        # 512 Descanso
        M(43, 46, 6, 2, 'sofa'), M(52, 48, 5, 3, 'futbolin'), M(60, 44, 2, 2, 'recreativa'), M(43, 53, 5, 2, 'sofa'),
        # 516 Web y UX
        M(66, 46, 1, 2, 'maniqui'), M(69, 46, 1, 2, 'maniqui'), M(72, 46, 1, 2, 'maniqui'), M(79, 49, 8, 3, 'mesa'),
        M(66, 53, 4, 2, 'mesa'),
        # 524 Escalera
        M(95, 48, 8, 7, 'escalera', False),
        # 535 Terraza
        M(108, 56, 19, 1, 'barandilla'), M(111, 48, 3, 2, 'sofa'), M(125, 44, 1, 1, 'planta'), M(108, 44, 1, 1, 'planta'),
        # Pasillos
        M(1, 15, 1, 1, 'planta'), M(126, 15, 1, 1, 'planta'), M(1, 42, 1, 1, 'planta'), M(126, 42, 1, 1, 'planta'),
    ],
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p5_s1_entrada', 'salida', 1304, 632, 'Entrar al cuarto de seguridad 518', '', 1, 'rm_p5_s1', 168, 136, ''),
        ('p5_escalera_servicio', 'salida', 1576, 808, 'Bajar a P4 por la escalera de servicio', '', 1, 'rm_p4', 1608, 856, ''),
        ('p5_evacuacion', 'salida', EVAC_X, EVAC_Y, 'Escalera de evacuacion (bajar a P3)', '', 1, 'rm_p3', EVAC_X, EVAC_Y + 16, 'atajo_evacuacion_p5'),
        ('p5_despacho_director', 'salida', 1864, 120, 'Entrar al despacho del director', '', 1, 'rm_direccion', 72, 296, 'llave_bloque'),
        elemento_ascensor('p5'),
        # v1.1 (fase 4): fuera las notas de relleno (videollamada, post-its, recreativa); quedan las que sirven.
        ('p5_leo', 'nota', 504, 72, 'Leer nota en el escritorio de Leo'),
        ('p5_pizarra', 'nota', 1080, 344, 'Leer la pizarra del open plan'),
        ('p5_kanban', 'nota', 968, 584, 'Leer el tablero kanban'),
        ('p5_nevera', 'escondite', 744, 136, 'Ocultarse tras la nevera'),
        ('p5_botiquin', 'pickup', 712, 168, 'Recoger botiquin', 'botiquin', 1),
        ('p5_balas_lovelace', 'pickup', 1208, 168, 'Recoger municion x16', 'balas', 16),
        ('secreto_p5_panico', 'pared_secreta', 1496, 136, 'Examinar el espejo', '', 1, '', 0, 0, 'leida_p5_agenda'),
        ('p5_linterna_plus', 'pickup', 1464, 200, 'Recoger linterna tactica', 'linterna_plus', 1),
        ('p5_director', 'nota', 1528, 184, 'Leer el diario del director'),
        ('p5_balas_panico', 'pickup', 1496, 184, 'Recoger municion x16', 'balas', 16),
        ('p5_agenda', 'nota', 1672, 120, 'Leer la agenda de la secretaria'),
        ('secreto_p5_servidor', 'pared_secreta', 120, 440, 'Examinar la pared'),
        ('p5_banos', 'escondite', 488, 488, 'Ocultarse en un cubiculo'),
        ('p5_vendas_banos', 'pickup', 392, 488, 'Recoger vendas x2', 'cura', 2),
        ('p5_bateria_banos', 'pickup', 504, 584, 'Recoger bateria', 'bateria', 1),
        ('p5_vendas_open', 'pickup', 568, 344, 'Recoger vendas x2', 'cura', 2),
        ('p5_balas_open', 'pickup', 1048, 584, 'Recoger municion x8', 'balas', 8),
        ('pas_nota', 'nota', 1304, 664, 'Leer nota de evacuacion'),
        ('p5_pistola', 'pickup', 1272, 360, 'Recoger pistola', 'pistola', 1),
        ('p5_balas_idf', 'pickup', 1288, 392, 'Recoger municion x16', 'balas', 16),
        ('p5_bateria_idf', 'pickup', 1320, 392, 'Recoger bateria', 'bateria', 1),
        ('p5_disco_archivo', 'pickup', 1640, 568, 'Recoger disco de respaldo', 'disco', 1),
        ('p5_planos', 'nota', 1528, 568, 'Leer los planos de la torre'),
        ('p5_aula', 'nota', 328, 744, 'Leer la pizarra del aula'),
        ('p5_balas_aula', 'pickup', 344, 776, 'Recoger municion x8', 'balas', 8),
        ('p5_maniquies', 'escondite', 1128, 760, 'Ocultarse entre los maniquies'),
        ('p5_jefe', 'nota', 584, 776, 'Leer nota del jefe de desarrollo'),
        # 0.64: profesores invitados a la jornada universidad-empresa (fragmentos de la clave).
        ('prof_aorozco', 'nota', 360, 872, 'Leer la nota de la profesora Orozco'),
        ('prof_montes', 'nota', 1288, 888, 'Leer la nota del profesor Montes'),
        ('prof_zapata', 'nota', 968, 872, 'Leer la nota del profesor Zapata'),
        ('prof_bermon', 'nota', 1352, 168, 'Leer la nota del profesor Bermon'),
        ('p5_armario_jefe', 'escondite', 616, 872, 'Ocultarse en el armario'),
        ('p5_bateria_jefe', 'pickup', 1208, 744, 'Recoger bateria', 'bateria', 1),
        # Momo (mismos identificadores que en v2).
        ('momo_16', 'pickup', 1320, 56, 'Recoger figura Momo', 'momo', 1),
        ('momo_11', 'pickup', 1144, 888, 'Recoger figura Momo', 'momo', 1),
        ('momo_03', 'pickup', 1976, 344, 'Recoger figura Momo', 'momo', 1),   # v1.1: fuera de la 515 atrancada
        ('momo_12', 'pickup', 200, 584, 'Recoger figura Momo', 'momo', 1),
        ('momo_02', 'pickup', 792, 888, 'Recoger figura Momo', 'momo', 1),
        ('momo_01', 'pickup', 1992, 664, 'Recoger figura Momo', 'momo', 1),   # v1.1: fuera de la terraza atrancada
    ],
    # (objeto, x_px, y_px[, contenido]) — los tres cajones son el tutorial de los tres tipos de hackeo.
    'objetos': [
        ('obj_escritorio_alan', 64, 88), ('obj_pc_alan', 80, 80),
        # 0.81: los tres cajones del tutorial, en fila contra la pared norte, esquina noreste (sprite de 24 px).
        ('obj_cajon_llave', 264, 63, 'linterna'),
        ('obj_cajon_llave', 288, 63, 'cuchillo'),
        ('obj_cajon_llave', 312, 63, 'llave_archivo'),
        ('obj_cajon_llave', 1852, 63, 'caja:balas:16'),  # 0.78: contenedor con botin (hackeo del banco)
        ('obj_cajon_llave', 1692, 367, 'cajon:cura:2'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p5_pasillo_01', 648, 264, 968, 280),
        ('p5_openplan_01', 680, 440, 1080, 584),
        ('p5_openplan_02', 872, 552, 584, 552),
        ('p5_cocina_01', 616, 136, 744, 72),
        ('p5_ux_01', 1064, 776, 1352, 856),
        ('p5_pasillo_02', 968, 648, 1416, 664),
        ('p5_terraza_01', 1976, 376, 1976, 600),   # v1.1: la terraza esta atrancada; ronda el pasillo este
    ],
}

S1 = {
    'room': 'rm_p5_s1', 'w': 20, 'h': 11, 'piso': 'P5', 'nombre': 'SALA SEGURA / 518 CUARTO DE SEGURIDAD',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_p5', 'marca_padre': (1304, 632),
    'inicio': (168, 136),
    'zonas': [('518', 'Cuarto de seguridad', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(3, 1, 8, 1, 'cctv'), M(14, 1, 4, 1, 'archivo'), M(2, 5, 4, 2, 'mesa'), M(16, 4, 2, 4, 'taquillas'),
        M(12, 7, 4, 2, 'sofa'),
    ],
    'elementos': [
        ('p5s1_salida', 'salida', 168, 152, 'Salir al pasillo sur de P5', '', 1, 'rm_p5', 1304, 648, ''),
        ('sec_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p5s1_baul', 'baul', 232, 56, 'Abrir el baul de suministros'),
        ('sec_mapa', 'pickup', 184, 72, 'Recoger plano de P5', 'mapa', 1),
        ('sec_vendas', 'pickup', 216, 104, 'Recoger vendas x3', 'cura', 3),
        ('p5s1_disco', 'pickup', 280, 136, 'Recoger disco de respaldo', 'disco', 1),
        ('sec_sofa', 'sofa', 184, 136, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P5, S1]
