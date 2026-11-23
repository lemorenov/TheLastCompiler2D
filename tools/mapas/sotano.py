"""Sótano — Parqueadero. Especificación de mapa «La Torre» (M4).

Identidad: hormigón, asfalto, fluorescentes rotos y eco. El final de la huida.
- Se llega desde P1 por el acceso de mantenimiento del monumento, a la sala técnica que está justo debajo.
- Parqueadero A (norte) y B (sur), unidos por un paso peatonal. 0.77: los ascensores y la escalera de evacuación
  están arriba al centro, en la misma vertical que en los cinco pisos (plantilla.py).
- La garita S4 abre al parqueadero B: es la última sala segura, justo antes de Leo.
- El montacargas sube a P4. La rampa vehicular está cerrada por la cuarentena.
- Secreto: el garaje privado del director (pista en su diario, en la sala de pánico de P5).
"""
from .plantilla import M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, muebles_asc, elemento_ascensor

LEO = (584, 776)   # posición inicial de Leo (px), al oeste del parqueadero B


def auto(x, y, horizontal=False):
    return M(x, y, 5, 3, 'auto') if horizontal else M(x, y, 3, 5, 'auto')


SOTANO = {
    'room': 'rm_sotano', 'parpadeo': ['PKA', 'BOM', 'PKB'], 'w': 128, 'h': 58, 'piso': 'S1', 'nombre': 'SOTANO / PARQUEADERO',
    'tinte': (186, 186, 180),   # v1.1 (fase 4): paleta del piso: hormigon
    'oscuridad': 0.95, 'segura': False, 'padre': '',
    'inicio': (568, 440),
    'zonas': [
        ('PKA', 'Parqueadero A', (1, 1, 48, 18), 'asfalto', ''),
        ('PKAC', 'Parqueadero A (frente a los ascensores)', (49, 14, 23, 5), 'asfalto', ''),
        ('PKAE', 'Parqueadero A (este)', (72, 1, 55, 18), 'asfalto', ''),
        ZONA_ASC,
        ('BOM', 'Cuarto de bombas', (1, 20, 18, 18), 'hormigon', ''),
        ('TEC', 'Sala tecnica bajo el monumento', (20, 20, 32, 18), 'tecnico', ''),
        ('RAM', 'Rampa vehicular', (53, 20, 17, 18), 'asfalto', ''),
        ('PEA', 'Paso peatonal', (78, 20, 6, 18), 'hormigon', ''),
        ('MON', 'Montacargas', (90, 20, 14, 10), 'hormigon', ''),
        ('TRA', 'Trastero', (105, 20, 22, 8), 'hormigon', ''),
        ('GAR', 'Garaje del director', (105, 29, 22, 9), 'asfalto', 'secreto_sot_garaje'),
        ('PKB', 'Parqueadero B', (1, 39, 126, 18), 'asfalto', ''),
    ],
    'bloques': NUCLEO + [('S4', 'Garita del parqueadero', (90, 31, 14, 7), 'sala_segura')],
    'vanos': [
        *VANOS_NUCLEO,
        (78, 19, 6, 1), (78, 38, 6, 1),   # paso peatonal <-> parqueaderos A y B
        (19, 26, 1, 3),    # bombas <-> sala técnica
        (30, 19, 8, 1),    # sala técnica <-> parqueadero A
        (56, 19, 10, 1),   # rampa <-> parqueadero A
    ],
    'puertas': [
        ('MON', 96, 19, 'normal', ''), ('TRA', 115, 19, 'normal', ''),
    ],
    'muros_secretos': [((105, 28, 22, 1), 'secreto_sot_garaje')],
    'muebles': [
        # Parqueadero A: autos aparcados en batería y columnas
        auto(12, 1), auto(17, 1), auto(28, 1), auto(44, 1), auto(76, 1), auto(92, 1), auto(108, 1), auto(118, 1),
        auto(2, 14), auto(32, 14), auto(109, 14), auto(86, 14), auto(102, 14), auto(122, 14),
        M(24, 8, 2, 2, 'columna'), M(40, 8, 2, 2, 'columna'), M(74, 8, 2, 2, 'columna'),
        M(88, 8, 2, 2, 'columna'), M(104, 8, 2, 2, 'columna'),
        M(20, 7, 28, 1, 'lineas', False), M(78, 7, 32, 1, 'lineas', False),
        # 0.79: basura y barriles del parqueadero A
        M(2, 9, 2, 1, 'ref_contenedor_verde'), M(5, 9, 1, 1, 'ref_barril_oxido'), M(6, 10, 1, 1, 'ref_barril_azul'),
        M(4, 11, 1, 1, 'ref_bolsa_negra', False), M(8, 10, 2, 1, 'ref_montana_basura', False),
        M(110, 9, 2, 1, 'ref_contenedor_lleno'), M(113, 9, 1, 1, 'ref_neumatico', False), M(114, 10, 2, 1, 'ref_palet', False),
        M(55, 22, 1, 1, 'ref_cono', False), M(66, 22, 1, 1, 'ref_cono', False), M(60, 22, 2, 1, 'ref_barrera_hormigon'),
        # Cuarto de bombas
        M(2, 22, 6, 4, 'taller'), M(10, 22, 6, 4, 'taller'), M(3, 30, 14, 6, 'charco', False),
        # Sala técnica: generadores y escalerilla que baja del monumento
        M(22, 22, 4, 6, 'crac'), M(46, 22, 4, 6, 'crac'), M(28, 36, 16, 1, 'servidor'), M(33, 21, 4, 3, 'escalera', False),
        # Rampa vehicular cerrada
        M(54, 24, 15, 1, 'barrera'), M(53, 26, 17, 11, 'rampa', False),
        # Vestíbulo de ascensores (abierto al parqueadero A)
        *muebles_asc(),
        # Montacargas
        M(92, 21, 10, 6, 'montacargas'),
        # Trastero
        M(106, 21, 3, 3, 'cajas'), M(112, 21, 3, 3, 'cajas'), M(120, 21, 4, 3, 'cajas'),
        # Garaje del director
        auto(110, 31, True), M(122, 30, 1, 6, 'estante'),
        # Parqueadero B: arena de Leo (columnas como cobertura) y plaza 17
        M(12, 44, 2, 2, 'columna'), M(28, 44, 2, 2, 'columna'), M(44, 44, 2, 2, 'columna'), M(60, 44, 2, 2, 'columna'),
        M(28, 52, 2, 2, 'columna'), M(44, 52, 2, 2, 'columna'),
        auto(2, 40), auto(6, 40), auto(70, 51), auto(86, 51), auto(102, 51),
        M(114, 47, 9, 9, 'plaza17', False),
        # 0.65 arena: el auto de Alan con las luces de emergencia, bidones ardiendo, cinta y rastro de Leo
        M(115, 48, 3, 5, 'auto_alan'),
        M(50, 47, 1, 1, 'bidon_fuego'), M(90, 44, 1, 1, 'bidon_fuego'), M(20, 54, 1, 1, 'bidon_fuego'),
        M(64, 39, 1, 1, 'baliza', False),
        M(37, 49, 22, 1, 'rastro', False), M(66, 46, 12, 1, 'cinta', False), M(96, 47, 12, 1, 'cinta', False),
    ],
    'elementos': [
        ('sot_subir_p1', 'salida', 568, 392, 'Subir por el acceso de mantenimiento (P1)', '', 1, 'rm_p1', 568, 408, ''),
        ('sot_montacargas', 'salida', 1608, 456, 'Subir en el montacargas a P4', '', 1, 'rm_p4', 1880, 872, ''),
        ('sot_s4_entrada', 'salida', 1560, 632, 'Entrar a la garita del parqueadero (S4)', '', 1, 'rm_sotano_s4', 168, 136, ''),
        ('park_leo', 'encuentro', 1000, 776, 'Llamar a Leo'),
        elemento_ascensor('sot'),
        ('park_auto', 'auto', 1896, 840, 'Subir al carro / Plaza 17'),
        ('sot_tec', 'nota', 648, 488, 'Leer el panel de la sala tecnica'),
        ('sot_rampa', 'nota', 1000, 360, 'Examinar la barrera de la rampa'),
        ('secreto_sot_garaje', 'pared_secreta', 1848, 440, 'Examinar la pared del trastero', '', 1, '', 0, 0, 'leida_p5_director'),
        ('sot_garaje', 'nota', 1864, 568, 'Leer la nota en el parabrisas'),
        ('sot_balas_ak', 'pickup', 1928, 584, 'Recoger municion AK x30', 'balas_ak', 30),
        ('sot_botiquin', 'pickup', 776, 552, 'Recoger botiquin', 'botiquin', 1),
        ('sot_balas', 'pickup', 264, 552, 'Recoger municion x24', 'balas', 24),
        ('sot_balas_mp5', 'pickup', 1896, 408, 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('sot_balas_magnum', 'pickup', 1032, 152, 'Recoger municion Magnum x3', 'balas_magnum', 3),
        ('sot_cartuchos', 'pickup', 936, 344, 'Recoger cartuchos x4', 'cartuchos', 4),
        ('sot_bombas', 'escondite', 280, 360, 'Ocultarse tras las bombas'),
        ('sot_autos', 'escondite', 232, 120, 'Ocultarse entre los autos'),
        ('sot_pkb', 'escondite', 72, 776, 'Ocultarse tras un auto'),
        ('momo_09', 'pickup', 1720, 568, 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 2028, 367, 'caja:balas_ak:30'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    # (x, y, radio_px, tipo) en baldosas. Durante el combate con Leo los fluorescentes de PKB se apagan.
    'luces': [
        (116, 46, 110, 'faro'), (114, 53, 40, 'intermitente'), (118, 53, 40, 'intermitente'),
        (50, 47, 80, 'fuego'), (90, 44, 80, 'fuego'), (20, 54, 70, 'fuego'),
        (64, 40, 150, 'baliza'), (60, 48, 420, 'emergencia'),
    ],
    'enemigos': [
        ('sot_pka_01', 328, 152, 1608, 152),
        ('sot_pka_02', 1000, 200, 392, 200),
        ('sot_tec_01', 392, 520, 712, 392),
        ('sot_pkb_01', 1128, 680, 1768, 680),
    ],
}

S4 = {
    'room': 'rm_sotano_s4', 'w': 20, 'h': 11, 'piso': 'S1', 'nombre': 'SALA SEGURA / GARITA DEL PARQUEADERO',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_sotano', 'marca_padre': (1560, 632),
    'inicio': (168, 136),
    'zonas': [('S4', 'Garita del parqueadero', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [M(2, 1, 8, 1, 'cctv'), M(3, 4, 6, 2, 'mesa'), M(14, 1, 4, 2, 'taquillas'), M(15, 6, 3, 3, 'sofa')],
    'elementos': [
        ('s4_salida', 'salida', 168, 152, 'Salir al parqueadero B', '', 1, 'rm_sotano', 1560, 648, ''),
        ('s4_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('s4_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('s4_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('s4_disco', 'pickup', 248, 152, 'Recoger disco de respaldo', 'disco', 1),
        ('s4_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [SOTANO, S4]
