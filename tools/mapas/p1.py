"""Lobby — planta baja (v1.1). Va en la room rm_lobby: es la planta a la que bajan las escaleras de emergencia del Piso 1
(rm_piso1) con el pase de recepción.

Plano aprobado por el usuario: tools/mapas_v5/lobby_plano.py (docs/planos_v5/PLANO_LOBBY_PLANO.png). Mismo edificio que
los pisos de arriba (contorno, núcleo de dos ascensores, escaleras de emergencia y pasillos de fachada en su sitio); por
dentro, una planta baja: atrio abierto con el monumento al Primer Compilador y la fachada de vidrio al sur; salas de
servicio al norte; Vigilancia en el cuarto de seguridad (sin sala segura, a propósito: es el clímax antes del final).
Regla: los relámpagos entran por la fachada e iluminan el atrio (luces 'relampago', scr_tlc_lluvia). Los infectados del
lobby son lentos (factor 'lentos' de la room, obj_infectado), pero muchos.
Con los tres módulos se activa el monumento y se abre el acceso de mantenimiento de su base, que baja al sótano.
"""
from mapas_v5 import lobby_plano as PL

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


P1 = {
    'room': 'rm_lobby', 'w': PL.W, 'h': PL.H, 'piso': 'PB', 'nombre': 'LOBBY / PLANTA BAJA',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'tinte': (222, 214, 198),   # mármol del vestíbulo
    'oscuridad': 0.86, 'segura': False, 'padre': '',
    'lentos': 0.7,              # los infectados del lobby, al 70 % de la velocidad normal
    'presion': ['CLI'],         # v1.1: hackeo con presion (sala de clientes, prof. Cardona)
    'inicio': P(3, 20),
    'zonas': list(PL.ZONAS),
    'abiertas': list(PL.ABIERTAS),
    'bloques': list(PL.BLOQUES),
    'vanos': list(PL.VANOS),
    'puertas': list(PL.PUERTAS),
    'puertas_v': list(PL.PUERTAS_V),
    'muros_secretos': list(PL.MUROS_SECRETOS),
    'luces': list(PL.LUCES),
    'muebles': list(PL.MUEBLES),
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p1_subir_p2', 'salida', *P(3, 18), 'Subir al Piso 1 por las escaleras de emergencia', '', 1, 'rm_piso1', 56, 360, ''),
        ('p1_ascensor', 'ascensor', *P(31, 24), 'Llamar al ascensor'),
        ('p1_monumento', 'monumento', *P(32, 38), 'Examinar El Primer Compilador'),
        ('p1_mantenimiento', 'salida', *P(32, 32), 'Bajar por el acceso de mantenimiento', '', 1, 'rm_sotano', 520, 664,
         'monumento_activado'),
        ('p1_puertas', 'nota', *P(32, 46), 'Examinar las puertas principales'),
        ('p1_sofia', 'nota', *P(12, 33), 'Leer mensaje de Sofia'),
        ('p1_informe', 'nota', *P(57, 17), 'Leer ultimo mensaje de Leo'),
        ('p1_exposicion', 'nota', *P(51, 40), 'Leer la vitrina del Primer Compilador'),
        ('p1_cctv', 'nota', *P(51, 32), 'Revisar las camaras del edificio'),
        # Llaves
        ('p1_llave_punto_coma_v2', 'pickup', *P(16, 43), 'Recoger llave ;', 'llave_punto_coma', 1),
        ('p1_llave_bloque', 'pickup', *P(50, 7), 'Recoger llave { }', 'llave_bloque', 1),   # despacho del director (P3)
        # Armas y recursos
        ('p1_magnum', 'pickup', *P(13, 20), 'Recoger Magnum', 'magnum', 1),
        ('p1_balas_magnum', 'pickup', *P(14, 20), 'Recoger municion Magnum x6', 'balas_magnum', 6),
        ('p1_botiquin', 'pickup', *P(11, 29), 'Recoger botiquin', 'botiquin', 1),
        ('p1_cartuchos', 'pickup', *P(44, 30), 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p1_balas', 'pickup', *P(20, 46), 'Recoger municion x16', 'balas', 16),
        ('p1_balas_mp5', 'pickup', *P(58, 20), 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('p1_balas_banco', 'pickup', *P(58, 6), 'Recoger municion x8', 'balas', 8),
        ('p1_vendas_kiosco', 'pickup', *P(17, 10), 'Recoger vendas x2', 'cura', 2),
        ('p1_vendas_cafe', 'pickup', *P(47, 20), 'Recoger vendas x2', 'cura', 2),
        # Profesores (3), cada uno detras de su puerta
        ('prof_villegas', 'nota', *P(49, 12), 'Leer la nota del profesor Villegas'),
        ('prof_sepulveda', 'nota', *P(17, 15), 'Leer la nota del profesor Sepulveda'),
        ('prof_cardona', 'nota', *P(58, 12), 'Leer la nota de la profesora Cardona'),
        # Salas secretas: el cuarto del vigilante y la sala de profesores (el Compendio)
        ('secreto_p1_vigilante', 'pared_secreta', *P(21, 15), 'Examinar la taquilla del fondo'),
        ('p1_vigilante', 'nota', *P(21, 12), 'Leer el cuaderno del vigilante'),
        ('p1_balas_vig', 'pickup', *P(21, 10), 'Recoger municion x16', 'balas', 16),
        ('secreto_p1_profesores', 'pared_secreta', *P(52, 42), 'Examinar el panel de la pared', '', 1, '', 0, 0,
         'notas_profesores'),
        ('p1_libro_profesores', 'pickup', *P(56, 43), 'Recoger el Compendio de los profesores', 'libro_hackeos', 1),
        # Escondites
        ('p1_cocina', 'escondite', *P(39, 12), 'Ocultarse en la camara frigorifica'),
        ('p1_mostrador', 'escondite', *P(14, 31), 'Ocultarse tras el mostrador'),
        ('p1_guardarropa', 'escondite', *P(9, 43), 'Ocultarse entre los abrigos'),
        # Momo
        ('momo_08', 'pickup', *P(3, 6), 'Recoger figura Momo', 'momo', 1),
        ('momo_20', 'pickup', *P(59, 13), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 290, 100, 'caja:balas_magnum:6'),   # caja del kiosco
        ('obj_cajon_llave', 420, 180, 'cajon:bateria:1'),       # cajonera del comedor
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p1_atr_01', *P(24, 31), *P(28, 44)),
        ('p1_atr_02', *P(40, 31), *P(36, 44)),
        ('p1_atr_03', *P(26, 41), *P(22, 33)),
        ('p1_atr_04', *P(38, 42), *P(43, 34)),
        ('p1_atr_05', *P(33, 45), *P(25, 46)),
        ('p1_atr_06', *P(23, 37), *P(27, 31)),
        ('p1_atr_07', *P(42, 38), *P(38, 29)),
        ('p1_ban_01', *P(15, 24), *P(40, 24)),
        ('p1_ban_02', *P(50, 24), *P(58, 24)),
        ('p1_com_01', *P(30, 7), *P(36, 12)),
        ('p1_cof_01', *P(52, 18), *P(57, 21)),
        ('p1_psw_01', *P(10, 36), *P(4, 31)),
        ('p1_pse_01', *P(52, 36), *P(57, 29)),
    ],
}
# Ventanas de la fachada norte (sobre el kiosco y la sala de clientes).
P1['pared_fija'] = (
    [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(11, 17))]
    + [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(53, 59))]
)

PISOS = [P1]
