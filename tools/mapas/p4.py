"""Piso 2 — Infraestructura y archivo (v1.1). Va en la room rm_piso2 mientras la torre se convierte a 3 pisos: es la planta a
la que bajan las escaleras de emergencia del Piso 3 (rm_piso3).

Plano aprobado por el usuario: tools/mapas_v5/p2_plano.py (docs/planos_v5/PLANO_P2_PLANO.png). Mismo edificio que el
Piso 3 (contorno, núcleo de dos ascensores, escaleras de emergencia y cuarto de seguridad en su sitio); por dentro, su propia
distribución: pasillo de mantenimiento con salas técnicas en el ala oeste, sala técnica con una jaula de racks bajo los
ascensores (la reja abre con la energía del cuadro), archivo pequeño, telecomunicaciones y centro de respaldo al norte.
Regla: el zumbido de los servidores tapa tus pasos... y los de ellos (scr_tlc_lluvia, tlc_zumbido_*; scr_tlc_mundo).
Puzle: taller (llave #) -> almacén (llave del archivo general) -> archivo (fusible) -> cuadro eléctrico (energía) ->
jaula de racks (módulo DATOS y tarjeta) -> escaleras abajo con la tarjeta.
"""
from .plantilla import M
from mapas_v5 import p2_plano as PL

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


P4 = {
    'room': 'rm_piso2', 'w': PL.W, 'h': PL.H, 'piso': 'P2', 'nombre': 'PISO 2 / INFRAESTRUCTURA Y ARCHIVO',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'tinte': (168, 196, 236),   # azul de servidores
    'presion': ['NOC'],         # v1.1: hackeo con presion (la escopeta esta dentro)
    'oscuridad': 0.9, 'segura': False, 'padre': '',
    'inicio': P(3, 24),
    'zonas': list(PL.ZONAS),
    'bloques': list(PL.BLOQUES),
    'vanos': list(PL.VANOS),
    # La reja de la jaula de racks es una puerta con llave en medio de la sala técnica (sin energía, no abre).
    'puertas': list(PL.PUERTAS) + [('SRV', x, y, 'llave', llave) for x, y, _w, _h, llave in PL.REJAS],
    'puertas_v': list(PL.PUERTAS_V),
    'muros_secretos': [],
    'luces': list(PL.LUCES),
    'muebles': list(PL.MUEBLES),
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere, atajo)
    'elementos': [
        ('p4_subir_p5', 'salida', *P(3, 18), 'Subir al Piso 3 por las escaleras de emergencia', '', 1, 'rm_piso3', 56, 376, ''),
        ('p4_bajar_p3', 'salida', *P(3, 26), 'Bajar al Piso 1 por las escaleras de emergencia (lector de tarjeta)', '', 1,
         'rm_piso1', *P(3, 22), 'tarjeta_p3'),
        ('p4_s2_entrada', 'salida', *P(51, 31), 'Entrar a la sala segura', '', 1, 'rm_piso2_segura', 168, 136, ''),
        ('p4_ascensor', 'ascensor', *P(31, 24), 'Llamar al ascensor'),
        ('p4_cuadro', 'cuadro', *P(15, 6), 'Revisar el cuadro electrico de la jaula de racks'),
        # La cadena del piso
        ('p4_llave_numeral', 'pickup', *P(11, 33), 'Recoger llave #', 'llave_numeral', 1),
        ('p4_llave_hemeroteca', 'pickup', *P(57, 19), 'Recoger llave del archivo general', 'llave_hemeroteca', 1),
        ('p4_fusible', 'pickup', *P(31, 12), 'Recoger fusible de emergencia', 'fusible_p2', 1),
        ('p4_modulo_datos', 'pickup', *P(33, 30), 'Recoger modulo de nucleo DATOS', 'modulo_datos', 1),
        ('p4_tarjeta', 'pickup', *P(38, 32), 'Recoger tarjeta de mantenimiento', 'tarjeta_p3', 1),
        # Armas y recursos (escasos)
        ('p4_escopeta', 'pickup', *P(4, 13), 'Recoger escopeta', 'escopeta', 1),
        ('p4_cartuchos_noc', 'pickup', *P(6, 13), 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p4_balas_almacen', 'pickup', *P(50, 20), 'Recoger municion x16', 'balas', 16),
        ('p4_vendas_lso', 'pickup', *P(9, 43), 'Recoger vendas x2', 'cura', 2),
        ('p4_bateria_taller', 'pickup', *P(17, 33), 'Recoger bateria', 'bateria', 1),
        ('p4_kit_cintas', 'pickup', *P(23, 47), 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p4_disco_cintas', 'pickup', *P(30, 47), 'Recoger disco de respaldo', 'disco', 1),
        # Notas que sirven
        ('p4_noc', 'nota', *P(6, 8), 'Mirar las camaras del edificio'),
        ('p4_sysadmin', 'nota', *P(15, 13), 'Usar el PC del administrador'),
        ('p4_cintas', 'nota', *P(27, 43), 'Leer el registro de copias'),
        ('p4_cinta_0001', 'nota', *P(30, 43), 'Leer la etiqueta de la cinta 0001'),
        ('diario_tecnico_1', 'nota', *P(13, 31), 'Leer un diario olvidado en el banco de trabajo'),   # Tomas (1/4)
        # Profesores (4), cada uno detras del hackeo de su materia
        ('prof_aristizabal', 'nota', *P(7, 5), 'Leer la nota de la profesora Aristizabal'),
        ('prof_uribe', 'nota', *P(17, 43), 'Leer la nota de la profesora Uribe'),
        ('prof_tabares', 'nota', *P(58, 11), 'Leer la nota del profesor Tabares'),
        ('prof_palacios', 'nota', *P(56, 43), 'Leer la nota del profesor Palacios'),
        # Escondites
        ('p4_racks', 'escondite', *P(21, 33), 'Ocultarse junto a la jaula de racks'),
        ('p4_archivo', 'escondite', *P(25, 8), 'Ocultarse entre las estanterias'),
        # Momo (mismos identificadores que en el P4 anterior)
        ('momo_04', 'pickup', *P(58, 5), 'Recoger figura Momo', 'momo', 1),
        ('momo_05', 'pickup', *P(27, 12), 'Recoger figura Momo', 'momo', 1),
        ('momo_13', 'pickup', *P(58, 34), 'Recoger figura Momo', 'momo', 1),
        ('momo_14', 'pickup', *P(3, 5), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 290, 175, 'caja:balas_magnum:6'),   # caja fuerte del administrador
        ('obj_cajon_llave', 860, 287, 'cajon:balas:8'),         # archivador del almacen
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p4_srv_01', *P(29, 30), *P(36, 30)),        # encerrado en la jaula
        ('p4_srv_02', *P(22, 30), *P(42, 33)),        # rodea la jaula
        ('p4_srv_03', *P(42, 33), *P(22, 27)),
        ('p4_archivo_01', *P(27, 8), *P(31, 4)),      # el que acecha entre las estanterias
        ('p4_respaldo_01', *P(52, 10), *P(43, 5)),
        ('p4_taller_01', *P(14, 31), *P(11, 33)),
        ('p4_ban_01', *P(15, 24), *P(50, 24)),
        ('p4_mant_01', *P(10, 12), *P(11, 21)),       # pasillo de mantenimiento
        ('p4_deposito_01', *P(40, 44), *P(35, 46)),
    ],
}
# Ventanas de la fachada norte (sobre el NOC y el archivo), como en el Piso 3.
P4['pared_fija'] = (
    [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(4, 8))]
    + [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(48, 54))]
)

S2 = {
    'room': 'rm_piso2_segura', 'w': 20, 'h': 11, 'piso': 'P2', 'nombre': 'SALA SEGURA / CUARTO DE SEGURIDAD DEL PISO 2',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_piso2', 'marca_padre': P(51, 31),
    'inicio': (168, 136),
    'zonas': [('418', 'Cuarto de seguridad', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(2, 1, 10, 1, 'cctv'), M(3, 3, 6, 2, 'consola'), M(14, 1, 4, 2, 'servidor'), M(15, 6, 3, 3, 'sofa'),
    ],
    'elementos': [
        ('p4s2_salida', 'salida', 168, 152, 'Volver al cuarto de seguridad del Piso 2', '', 1, 'rm_piso2', *P(51, 32), ''),
        ('p4s2_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p4s2_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('p4s2_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('p4s2_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P4, S2]
