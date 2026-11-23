"""P3 — Administración, finanzas y archivo. Mapa v3 (0.77).

Identidad: madera, moqueta, lámparas cálidas y silencio de biblioteca. Es el piso más «comisaría».
- No hay sala segura, a propósito: es el tramo de máxima tensión entre S2 (P4) y S3 (P2).
- Atajo A1: la escalera de evacuación (núcleo superior) se desatranca desde aquí y conecta P3 con P5.
Cambios respecto a v2 (petición del usuario, 4 nov):
- Desaparece el balcón alrededor del vacío negro del atrio. En su lugar: sala de lectura, biblioteca técnica y un
  mirador con suelo de vidrio iluminado desde abajo (se ve el monumento de P1).
- Puertas electrónicas repartidas: 318 (norte), 319 (centro oeste), 307 (centro este, abre al sur) y 315 (suroeste).
"""
from .plantilla import (M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, ESCALERA_SERVICIO, VANO_SERVICIO, PASILLO_N, PASILLO_S,
                        EVAC_X, EVAC_Y, muebles_asc, elemento_ascensor)


def P(tx, ty):
    return tx * 16 + 8, ty * 16 + 8


P3 = {
    'room': 'rm_p3', 'parpadeo': ['309', '320', 'PN'], 'w': 128, 'h': 58, 'piso': 'P3', 'nombre': 'P3 / ADMINISTRACION Y ARCHIVO',
    'tinte': (226, 206, 166),   # v1.1 (fase 4): paleta del piso: ocre de archivo
    'oscuridad': 0.9, 'segura': False, 'padre': '',
    'inicio': (1592, 856),
    'zonas': [
        ('S6P', 'Camara acorazada de tesoreria', (58, 54, 16, 3), 'hormigon', 'secreto_p3_tesoreria'),
        PASILLO_N, PASILLO_S,
        # Fila norte
        ('301', 'Recursos humanos', (1, 1, 16, 13), 'madera', ''),
        ('304', 'Departamento legal', (18, 1, 14, 13), 'madera', ''),
        ('306', 'Hemeroteca', (33, 1, 16, 13), 'madera', ''),
        ZONA_ASC,
        ('312', 'Sala de juntas / prof. Sepulveda', (72, 1, 18, 13), 'madera', ''),
        ('318', 'Oficina de proyectos / prof. Cardona', (91, 1, 17, 13), 'vinilo', ''),
        ('302', 'Direccion financiera', (109, 1, 18, 13), 'moqueta_gris', ''),
        # Banda central
        ('305', 'Sala de lectura', (1, 20, 21, 18), 'moqueta_azul', ''),
        ('319', 'Biblioteca tecnica / prof. Tabares', (23, 20, 23, 18), 'madera', ''),
        ('MIR', 'Mirador del atrio', (47, 20, 24, 18), 'marmol', ''),
        ('311', 'Copisteria', (72, 20, 17, 18), 'vinilo', ''),
        ('307', 'Deposito de estanterias', (90, 20, 22, 18), 'madera', ''),
        ('S5P', 'Boveda del archivo', (113, 20, 14, 9), 'moqueta_roja', 'secreto_p3_boveda'),
        ('314', 'Contabilidad', (113, 30, 14, 8), 'moqueta_gris', ''),
        # Fila sur
        ('309', 'Sala de correo interno', (1, 44, 18, 13), 'vinilo', ''),
        ('315', 'Auditoria interna / prof. Valencia', (20, 44, 22, 13), 'moqueta_gris', ''),
        ('303', 'Sala de entrevistas', (43, 44, 14, 13), 'moqueta_gris', ''),
        ('316', 'Tesoreria', (58, 44, 16, 9), 'moqueta_roja', ''),
        ('320', 'Banos', (75, 44, 15, 13), 'baldosa', ''),
        ('524', 'Escalera de servicio', ESCALERA_SERVICIO, 'hormigon', ''),
        ('321', 'Sala de microfilm', (108, 44, 19, 13), 'moqueta_azul', ''),
    ],
    'bloques': list(NUCLEO),
    'vanos': [
        *VANOS_NUCLEO,
        (55, 19, 8, 1), (55, 38, 8, 1),   # mirador <-> pasillos norte y sur (accesos amplios)
        VANO_SERVICIO,
    ],
    'puertas': [
        ('301', 8, 14, 'normal', ''), ('304', 24, 14, 'normal', ''), ('306', 40, 14, 'llave', 'llave_hemeroteca'),
        ('312', 80, 14, 'llave', 'llave_bloque'), ('318', 98, 14, 'electronica', 'tema_proyectos'), ('302', 116, 14, 'normal', ''),
        ('305', 9, 19, 'normal', ''), ('319', 33, 19, 'electronica', 'tema_bd'), ('311', 79, 19, 'normal', ''),
        ('305', 9, 38, 'normal', ''), ('307', 100, 38, 'electronica', ''), ('314', 118, 38, 'llave', 'llave_numeral'),
        ('309', 9, 43, 'normal', ''), ('315', 30, 43, 'electronica', 'tema_auditoria'), ('303', 49, 43, 'normal', ''),
        ('316', 65, 43, 'normal', ''), ('320', 81, 43, 'normal', ''), ('321', 116, 43, 'normal', ''),
    ],
    'muros_secretos': [((64, 53, 3, 1), 'secreto_p3_tesoreria'), ((112, 22, 1, 5), 'secreto_p3_boveda')],
    'muebles': [
        # 301 RR.HH.
        M(2, 2, 6, 1, 'archivo'), M(2, 5, 6, 1, 'archivo'), M(10, 4, 5, 2, 'mesa'), M(16, 1, 1, 1, 'planta'),
        # 304 Legal
        M(19, 2, 12, 1, 'estante'), M(19, 5, 12, 1, 'estante'), M(21, 8, 8, 3, 'reunion'),
        # 306 Hemeroteca: estanterías altas en fila
        M(35, 3, 1, 9, 'estante'), M(39, 3, 1, 9, 'estante'), M(43, 3, 1, 9, 'estante'), M(47, 3, 1, 9, 'estante'),
        *muebles_asc(),
        # 312 Juntas
        M(75, 4, 12, 5, 'reunion'), M(72, 1, 1, 1, 'planta'), M(89, 1, 1, 1, 'planta'),
        # 318 Proyectos
        M(93, 3, 1, 2, 'maniqui'), M(96, 3, 1, 2, 'maniqui'), M(101, 6, 4, 2, 'mesa'), M(92, 10, 8, 1, 'pizarra', False),
        # 302 Dirección financiera
        M(113, 4, 6, 2, 'mesa'), M(124, 1, 2, 3, 'archivo'), M(110, 9, 4, 2, 'sofa'),
        # 305 Sala de lectura
        M(3, 24, 6, 2, 'mesa'), M(12, 24, 6, 2, 'mesa'), M(3, 30, 6, 2, 'mesa'), M(12, 30, 6, 2, 'mesa'),
        M(2, 35, 3, 2, 'sofa'), M(20, 21, 1, 1, 'planta'),
        # 319 Biblioteca técnica
        M(26, 22, 16, 1, 'estante'), M(26, 26, 16, 1, 'estante'), M(26, 30, 16, 1, 'estante'), M(38, 34, 4, 2, 'sofa'),
        # Mirador: suelo de vidrio sobre el atrio, iluminado desde el vestíbulo de P1
        M(51, 24, 16, 10, 'vidrio'), M(47, 20, 1, 1, 'planta'), M(70, 20, 1, 1, 'planta'),
        M(48, 28, 2, 3, 'sofa'), M(68, 28, 2, 3, 'sofa'),
        # 311 Copistería
        M(73, 21, 4, 2, 'fotocopiadora'), M(80, 26, 5, 2, 'mesa'), M(86, 34, 2, 2, 'cajas'), M(73, 34, 4, 1, 'archivo'),
        # 307 Depósito de estanterías
        *[M(92 + c * 10, 23 + f * 4, 8, 1, 'estante') for f in range(4) for c in range(2)],
        # Bóveda del archivo
        M(114, 21, 2, 6, 'archivo'), M(124, 26, 2, 2, 'cajas'),
        # 314 Contabilidad
        M(115, 31, 4, 2, 'mesa'), M(120, 31, 4, 2, 'mesa'), M(124, 35, 2, 2, 'cajas'),
        # 309 Correo
        M(2, 46, 14, 1, 'estante'), M(4, 50, 8, 2, 'mesa'),
        # 315 Auditoría
        M(22, 44, 18, 1, 'pizarra', False), M(23, 49, 6, 2, 'mesa'), M(32, 49, 6, 2, 'mesa'),
        # 303 Entrevistas
        M(47, 49, 6, 2, 'mesa'), M(55, 45, 2, 1, 'archivo'),
        # 316 Tesorería
        M(59, 45, 3, 3, 'cajas'), M(70, 45, 3, 3, 'cajas'), M(59, 50, 14, 1, 'mostrador'),
        # 320 Baños
        M(77, 45, 2, 2, 'inodoro'), M(84, 45, 2, 2, 'inodoro'), M(87, 45, 2, 2, 'inodoro'), M(77, 55, 8, 1, 'lavabo'),
        # 524 Escalera
        M(95, 48, 8, 7, 'escalera', False),
        # 321 Microfilm
        M(112, 48, 4, 3, 'consola'), M(122, 46, 1, 9, 'estante'), M(110, 44, 10, 1, 'pantalla', False),
        # Pasillos
        M(1, 15, 1, 1, 'planta'), M(126, 15, 1, 1, 'planta'), M(1, 42, 1, 1, 'planta'),
    ],
    'elementos': [
        # 0.64: profesores invitados a la jornada universidad-empresa (fragmentos de la clave).
        ('prof_valencia', 'nota', 392, 856, 'Leer la nota del profesor Valencia'),
        ('prof_sepulveda', 'nota', 1176, 184, 'Leer la nota del profesor Sepulveda'),
        ('prof_cardona', 'nota', 1608, 168, 'Leer la nota de la profesora Cardona'),
        ('prof_tabares', 'nota', *P(44, 22), 'Leer la nota de la profesora Tabares'),
        ('p3_subir_p4', 'salida', 1544, 808, 'Subir a P4 por la escalera de servicio', '', 1, 'rm_p4', 1592, 760, ''),
        ('p3_bajar_p2', 'salida', 1640, 808, 'Bajar a P2 (instalar fusible)', '', 1, 'rm_p2', 1592, 856, 'fusible_p2'),
        ('p3_evacuacion', 'salida', EVAC_X, EVAC_Y, 'Desatrancar la evacuacion y subir a P5', '', 1, 'rm_p5', EVAC_X, EVAC_Y + 16, '', 'atajo_evacuacion_p5'),
        elemento_ascensor('p3'),
        ('p3_fusible', 'pickup', *P(41, 12), 'Recoger fusible de emergencia', 'fusible_p2', 1),
        ('p3_modulo_datos', 'pickup', 1768, 584, 'Recoger modulo de nucleo DATOS', 'modulo_datos', 1),
        ('p3_guia', 'nota', 1608, 408, 'Leer ayuda SQL del administrador'),
        ('secreto_p3_boveda', 'pared_secreta', 1784, 392, 'Examinar la estanteria del fondo', '', 1, '', 0, 0, 'leida_p3_microfilm'),
        ('p3_magnum', 'pickup', 1960, 360, 'Recoger municion Magnum x6', 'balas_magnum', 6),
        ('p3_escopeta', 'pickup', 1864, 568, 'Recoger escopeta', 'escopeta', 1),
        ('p3_cartuchos', 'pickup', 1960, 568, 'Recoger cartuchos x8', 'cartuchos', 8),
        ('p3_rrhh', 'nota', 264, 168, 'Leer las fichas de personal'),
        ('p3_informe', 'nota', *P(66, 36), 'Leer registro de incidentes'),
        ('diario_tecnico_2', 'nota', 1304, 472, 'Leer una pagina junto a la fotocopiadora'),   # 0.83: diario de Tomas (2/4)
        ('p3_balcon', 'nota', *P(59, 22), 'Mirar el monumento a traves del vidrio'),
        ('p3_entrevista', 'nota', 872, 872, 'Escuchar la grabadora'),
        ('p3_microfilm', 'nota', 1992, 872, 'Mirar la proyeccion de microfilm'),
        ('p3_vendas_banos', 'pickup', 1416, 872, 'Recoger vendas x2', 'cura', 2),
        ('p3_botiquin', 'pickup', 56, 184, 'Recoger botiquin', 'botiquin', 1),
        ('p3_balas_balcon', 'pickup', *P(20, 36), 'Recoger municion x16', 'balas', 16),
        ('p3_balas_legal', 'pickup', *P(30, 12), 'Recoger municion x8', 'balas', 8),
        ('p3_bateria_biblio', 'pickup', 2008, 200, 'Recoger bateria', 'bateria', 1),
        ('p3_disco_auditoria', 'pickup', 648, 888, 'Recoger disco de respaldo', 'disco', 1),
        ('p3_kit_auditoria', 'pickup', 624, 888, 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p3_correo', 'escondite', 280, 872, 'Ocultarse tras los carros de correo'),
        ('p3_biblio', 'escondite', *P(44, 32), 'Ocultarse entre los libros'),
        ('p3_tesoreria', 'escondite', 1160, 824, 'Ocultarse tras la reja'),
        ('secreto_p3_tesoreria', 'pared_secreta', 1048, 840, 'Examinar el panel de la pared sur', '', 1, '', 0, 0, 'leida_prof_valencia'),
        ('p3_caja_b', 'nota', 968, 888, 'Leer el libro de caja B'),
        ('p3_botiquin_boveda', 'pickup', 1096, 888, 'Recoger botiquin', 'botiquin', 1),
        ('p3_balas_boveda', 'pickup', 1144, 888, 'Recoger municion x24', 'balas', 24),
        ('p3_copias', 'escondite', *P(87, 22), 'Ocultarse tras la fotocopiadora industrial'),
        ('momo_06', 'pickup', 1768, 200, 'Recoger figura Momo', 'momo', 1),
        ('momo_15', 'pickup', *P(42, 12), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 1964, 63, 'caja:balas:24'),  # 0.78: contenedor con botin (hackeo del banco)
        ('obj_cajon_llave', 1372, 367, 'cajon:cartuchos:4'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    'enemigos': [
        ('p3_mir_01', *P(48, 21), *P(69, 21)),
        ('p3_lec_01', *P(2, 27), *P(17, 37)),
        ('p3_pn_01', 648, 264, 1928, 280),
        ('p3_dep_01', 1608, 488, 1768, 344),
        ('p3_hem_01', *P(37, 12), *P(45, 2)),
        ('p3_ps_01', 168, 664, 1368, 648),
        ('p3_cop_01', *P(74, 30), *P(86, 24)),
    ],
}

PISOS = [P3]
