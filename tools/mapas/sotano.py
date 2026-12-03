"""Sótano — Parqueadero (v1.1). Va en la room rm_sotano; su sala segura es rm_sotano_segura (la garita).

Plano aprobado por el usuario: tools/mapas_v5/sotano_plano.py (docs/planos_v5/PLANO_SOTANO_PLANO.png), hecho a partir
de un plano de estacionamiento que aportó el usuario como referencia: plazas numeradas en batería contra los muros,
carril perimetral, isla central de plazas alrededor del núcleo de ascensores y rampas de salida e ingreso a la calle
(cerradas). Se llega desde el lobby por el acceso de mantenimiento del monumento, a la sala técnica. Leo espera en el
carril norte; el carro de Alan está en la plaza 17 de la fila norte. Oscuridad total.
"""
from .plantilla import M
from mapas_v5 import sotano_plano as PL

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


SOTANO = {
    'room': 'rm_sotano', 'w': PL.W, 'h': PL.H, 'piso': 'S1', 'nombre': 'SOTANO / PARQUEADERO',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'tinte': (186, 186, 180),   # hormigón
    'oscuridad': 0.95, 'segura': False, 'padre': '',
    'inicio': P(32, 41),
    'leo': P(46, 9),            # Leo, en el carril norte (scr_tlc_mundo)
    'zonas': list(PL.ZONAS),
    'abiertas': list(PL.ABIERTAS),
    'bloques': list(PL.BLOQUES),
    'vanos': list(PL.VANOS),
    'puertas': list(PL.PUERTAS),
    'puertas_v': list(PL.PUERTAS_V),
    'muros_secretos': list(PL.MUROS_SECRETOS),
    'luces': list(PL.LUCES),
    'plazas': list(PL.PLAZAS),
    'muebles': list(PL.MUEBLES),
    'elementos': [
        ('sot_subir_p1', 'salida', *P(32, 40), 'Subir por el acceso de mantenimiento (lobby)', '', 1, 'rm_lobby', 520, 504, ''),
        ('sot_s4_entrada', 'salida', *P(49, 35), 'Entrar a la garita del parqueadero', '', 1, 'rm_sotano_segura', 168, 136, ''),
        ('park_leo', 'encuentro', *P(36, 10), 'Llamar a Leo'),
        ('sot_ascensor', 'ascensor', *P(31, 24), 'Llamar al ascensor'),
        ('park_auto', 'auto', *P(21, 9), 'Subir al carro / Plaza 17'),
        ('sot_tec', 'nota', *P(36, 42), 'Leer el panel de la sala tecnica'),
        ('sot_rampa', 'nota', *P(6, 40), 'Examinar la barrera de la rampa'),
        ('sot_escalera', 'nota', *P(6, 22), 'Examinar la puerta de la escalera'),
        ('secreto_sot_garaje', 'pared_secreta', *P(38, 40), 'Examinar la pared de la sala tecnica', '', 1, '', 0, 0,
         'leida_p5_director'),
        ('sot_garaje', 'nota', *P(43, 42), 'Leer la nota en el parabrisas'),
        ('sot_balas_ak', 'pickup', *P(45, 42), 'Recoger municion AK x30', 'balas_ak', 30),
        ('sot_botiquin', 'pickup', *P(28, 42), 'Recoger botiquin', 'botiquin', 1),
        ('sot_balas', 'pickup', *P(12, 42), 'Recoger municion x24', 'balas', 24),
        ('sot_balas_mp5', 'pickup', *P(10, 33), 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('sot_balas_magnum', 'pickup', *P(57, 33), 'Recoger municion Magnum x3', 'balas_magnum', 3),
        ('sot_cartuchos', 'pickup', *P(50, 29), 'Recoger cartuchos x4', 'cartuchos', 4),
        ('sot_bombas', 'escondite', *P(20, 42), 'Ocultarse tras las bombas'),
        ('sot_autos', 'escondite', *P(11, 8), 'Ocultarse entre los autos'),
        ('sot_isla', 'escondite', *P(12, 21), 'Ocultarse tras la jardinera'),
        ('momo_09', 'pickup', *P(41, 42), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 368, 645, 'caja:balas_ak:30'),   # caja del cuarto de bombas
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('sot_pks_01', *P(20, 29), *P(40, 29)),
        ('sot_pks_02', *P(45, 29), *P(30, 34)),
        ('sot_pkw_01', *P(10, 20), *P(10, 32)),
        ('sot_pke_01', *P(56, 20), *P(53, 30)),
        ('sot_pks_03', *P(30, 34), *P(14, 29)),
        ('sot_bom_01', *P(20, 41), *P(12, 42)),
    ],
}

S4 = {
    'room': 'rm_sotano_segura', 'w': 20, 'h': 11, 'piso': 'S1', 'nombre': 'SALA SEGURA / GARITA DEL PARQUEADERO',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_sotano', 'marca_padre': P(49, 35),
    'inicio': (168, 136),
    'zonas': [('S4', 'Garita del parqueadero', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [M(2, 1, 8, 1, 'cctv'), M(3, 4, 6, 2, 'mesa'), M(14, 1, 4, 2, 'taquillas'), M(15, 6, 3, 3, 'sofa')],
    'elementos': [
        ('s4_salida', 'salida', 168, 152, 'Salir al parqueadero', '', 1, 'rm_sotano', *P(49, 34), ''),
        ('s4_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('s4_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('s4_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('s4_disco', 'pickup', 248, 152, 'Recoger disco de respaldo', 'disco', 1),
        ('s4_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [SOTANO, S4]
