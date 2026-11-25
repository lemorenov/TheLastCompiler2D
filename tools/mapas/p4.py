"""Piso 2 — Infraestructura y archivo (v1.1). Va en la room rm_p4 mientras la torre se convierte a 3 pisos: es la planta a
la que bajan las escaleras de emergencia del Piso 3 (rm_p5).

Plano aprobado por el usuario: tools/mapas_v5/p2_plano.py (docs/planos_v5/PLANO_P2_PLANO.png). Mismo edificio que el
Piso 3 (contorno, núcleo de dos ascensores, escaleras de emergencia y cuarto de seguridad en su sitio); por dentro, técnico:
sala de servidores donde arriba está la plaza, archivo general en laberinto donde arriba están juntas y presidencia y
centro de respaldo donde arriba está la terraza.
Regla: el zumbido de los servidores tapa tus pasos... y los de ellos (scr_tlc_lluvia, tlc_zumbido_*; scr_tlc_mundo).
Puzle: taller (llave #) -> almacén (llave del archivo general) -> archivo (fusible) -> cuadro eléctrico (energía) ->
sala de servidores (módulo DATOS y tarjeta) -> escaleras abajo con la tarjeta.
"""
from .plantilla import M
from mapas_v5 import p2_plano as PL

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


P4 = {
    'room': 'rm_p4', 'w': PL.W, 'h': PL.H, 'piso': 'P4', 'nombre': 'PISO 2 / INFRAESTRUCTURA Y ARCHIVO',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'tinte': (168, 196, 236),   # azul de servidores
    'oscuridad': 0.9, 'segura': False, 'padre': '',
    'inicio': P(3, 24),
    'zonas': list(PL.ZONAS),
    'bloques': list(PL.BLOQUES),
    'vanos': list(PL.VANOS),
    'puertas': list(PL.PUERTAS),
    'puertas_v': list(PL.PUERTAS_V),
    'muros_secretos': [],
    'luces': list(PL.LUCES),
    'muebles': list(PL.MUEBLES),
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p4_subir_p5', 'salida', *P(3, 18), 'Subir al Piso 3 por las escaleras de emergencia', '', 1, 'rm_p5', 56, 376, ''),
        ('p4_bajar_p3', 'salida', *P(3, 26), 'Bajar por las escaleras de emergencia (lector de tarjeta)', '', 1, 'rm_p3',
         1592, 856, 'tarjeta_p3'),
        ('p4_s2_entrada', 'salida', *P(51, 31), 'Entrar a la sala segura', '', 1, 'rm_p4_s2', 168, 136, ''),
        ('p4_ascensor', 'ascensor', *P(31, 24), 'Llamar al ascensor'),
        ('p4_cuadro', 'cuadro', *P(21, 6), 'Revisar el cuadro electrico de la sala de servidores'),
        # La cadena del piso
        ('p4_llave_numeral', 'pickup', *P(11, 33), 'Recoger llave #', 'llave_numeral', 1),
        ('p4_llave_hemeroteca', 'pickup', *P(57, 19), 'Recoger llave del archivo general', 'llave_hemeroteca', 1),
        ('p4_fusible', 'pickup', *P(55, 11), 'Recoger fusible de repuesto', 'fusible_p2', 1),
        ('p4_modulo_datos', 'pickup', *P(32, 33), 'Recoger modulo de nucleo DATOS', 'modulo_datos', 1),
        ('p4_tarjeta', 'pickup', *P(43, 34), 'Recoger tarjeta de mantenimiento', 'tarjeta_p3', 1),
        # Armas y recursos (escasos)
        ('p4_escopeta', 'pickup', *P(16, 19), 'Recoger escopeta', 'escopeta', 1),
        ('p4_cartuchos_noc', 'pickup', *P(17, 19), 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p4_balas_almacen', 'pickup', *P(50, 20), 'Recoger municion x16', 'balas', 16),
        ('p4_vendas_lso', 'pickup', *P(9, 43), 'Recoger vendas x2', 'cura', 2),
        ('p4_bateria_taller', 'pickup', *P(17, 33), 'Recoger bateria', 'bateria', 1),
        ('p4_kit_cintas', 'pickup', *P(33, 47), 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p4_disco_cintas', 'pickup', *P(43, 47), 'Recoger disco de respaldo', 'disco', 1),
        # Notas que sirven
        ('p4_noc', 'nota', *P(14, 8), 'Mirar las camaras del edificio'),
        ('p4_sysadmin', 'nota', *P(14, 13), 'Usar el PC del administrador'),
        ('p4_cintas', 'nota', *P(30, 43), 'Leer el registro de copias'),
        ('p4_cinta_0001', 'nota', *P(25, 43), 'Leer la etiqueta de la cinta 0001'),
        ('diario_tecnico_1', 'nota', *P(13, 31), 'Leer un diario olvidado en el banco de trabajo'),   # Tomas (1/4)
        # Profesores (4), cada uno detras del hackeo de su materia
        ('prof_aristizabal', 'nota', *P(17, 14), 'Leer la nota de la profesora Aristizabal'),
        ('prof_uribe', 'nota', *P(17, 43), 'Leer la nota de la profesora Uribe'),
        ('prof_tabares', 'nota', *P(43, 42), 'Leer la nota del profesor Tabares'),
        ('prof_palacios', 'nota', *P(56, 43), 'Leer la nota del profesor Palacios'),
        # Escondites
        ('p4_racks', 'escondite', *P(30, 30), 'Ocultarse entre los racks'),
        ('p4_archivo', 'escondite', *P(40, 12), 'Ocultarse entre las estanterias'),
        # Momo (mismos identificadores que en el P4 anterior)
        ('momo_04', 'pickup', *P(58, 5), 'Recoger figura Momo', 'momo', 1),
        ('momo_05', 'pickup', *P(27, 12), 'Recoger figura Momo', 'momo', 1),
        ('momo_13', 'pickup', *P(58, 34), 'Recoger figura Momo', 'momo', 1),
        ('momo_14', 'pickup', *P(10, 5), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 300, 111, 'caja:balas_magnum:6'),   # caja fuerte del NOC
        ('obj_cajon_llave', 860, 287, 'cajon:balas:8'),         # archivador del almacen
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p4_srv_01', *P(24, 30), *P(40, 30)),
        ('p4_srv_02', *P(40, 33), *P(24, 33)),
        ('p4_archivo_01', *P(30, 7), *P(30, 12)),     # el que acecha entre las estanterias
        ('p4_archivo_02', *P(52, 10), *P(44, 8)),
        ('p4_taller_01', *P(14, 31), *P(11, 28)),
        ('p4_ban_01', *P(15, 24), *P(50, 24)),
        ('p4_ps_01', *P(10, 36), *P(55, 36)),
    ],
}
# Ventanas de la fachada norte (sobre el NOC y el archivo), como en el Piso 3.
P4['pared_fija'] = (
    [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(11, 17))]
    + [[x * T, 1 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(29, 35))]
    + [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(48, 54))]
)

S2 = {
    'room': 'rm_p4_s2', 'w': 20, 'h': 11, 'piso': 'P4', 'nombre': 'SALA SEGURA / CUARTO DE SEGURIDAD DEL PISO 2',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_p4', 'marca_padre': P(51, 31),
    'inicio': (168, 136),
    'zonas': [('418', 'Cuarto de seguridad', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(2, 1, 10, 1, 'cctv'), M(3, 3, 6, 2, 'consola'), M(14, 1, 4, 2, 'servidor'), M(15, 6, 3, 3, 'sofa'),
    ],
    'elementos': [
        ('p4s2_salida', 'salida', 168, 152, 'Volver al cuarto de seguridad del Piso 2', '', 1, 'rm_p4', *P(51, 32), ''),
        ('p4s2_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p4s2_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('p4s2_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('p4s2_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P4, S2]
