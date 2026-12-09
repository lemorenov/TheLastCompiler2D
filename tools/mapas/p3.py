"""Piso 1 — Desarrollo de software (v1.1). Va en la room rm_piso1 mientras la torre se convierte a 3 pisos: es la planta a la
que bajan las escaleras de emergencia del Piso 2 (rm_piso2). Su sala segura usa la room rm_piso1_segura.

Plano aprobado por el usuario: tools/mapas_v5/p1_plano.py (docs/planos_v5/PLANO_P1_PLANO.png). Mismo edificio que los
pisos 3 y 2 (contorno, núcleo de dos ascensores, escaleras de emergencia, pasillo sur y cuarto de seguridad en su sitio);
por dentro, la planta de los equipos: open space de una pieza al oeste, zona de estudio con seis cubículos al norte,
auditorio al noreste, cafetería que corta el pasillo central y la franja central partida en mesa de ayuda y descanso.
Regla: sensores de presencia. Las luces de las salas se encienden cuando Alan se mueve cerca (con sigilo, no) y entonces
los infectados lo ven desde más lejos (scr_tlc_lluvia, tlc_sensor_*; scr_tlc_mundo, tlc_enemy_detecta).
Puzle: mesa de ayuda (ticket) -> sala de QA (hackeo) -> llave de la zona de estudio -> cubículo 5 (pase de recepción)
-> open space (módulo LÓGICA) -> escaleras abajo con el pase.
"""
from .plantilla import M
from mapas_v5 import p1_plano as PL

T = 16


def P(tx, ty):
    return tx * T + 8, ty * T + 8


P3 = {
    'room': 'rm_piso1', 'w': PL.W, 'h': PL.H, 'piso': 'P1', 'nombre': 'PISO 1 / DESARROLLO DE SOFTWARE',
    'a_mano': True, 'contorno': True, 'sin_energia': True, 'parpadeo': [], 'sin_deco_auto': True,
    'tinte': (236, 222, 196),   # luz cálida de oficina, apagada
    'presion': ['QA'],          # v1.1: hackeo con presion (la llave de la zona de estudio esta dentro)
    'oscuridad': 0.9, 'segura': False, 'padre': '',
    'inicio': P(3, 22),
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
        ('p3_subir_p4', 'salida', *P(3, 18), 'Subir al Piso 2 por las escaleras de emergencia', '', 1, 'rm_piso2', 56, 376, ''),
        ('p3_bajar_p1', 'salida', *P(3, 26), 'Bajar al lobby por las escaleras de emergencia (control de pase)', '', 1,
         'rm_lobby', 56, 328, 'pase_recepcion'),
        ('p3_s3_entrada', 'salida', *P(51, 31), 'Entrar a la sala segura', '', 1, 'rm_piso1_segura', 168, 136, ''),
        ('p3_ascensor', 'ascensor', *P(31, 24), 'Llamar al ascensor'),
        # La cadena del piso
        ('p3_ticket', 'nota', *P(22, 34), 'Leer el ultimo ticket de soporte'),
        ('p3_llave_estudio', 'pickup', *P(12, 34), 'Recoger llave de la zona de estudio', 'llave_estudio', 1),
        ('p3_pase', 'pickup', *P(29, 12), 'Recoger pase de recepcion', 'pase_recepcion', 1),
        ('p3_modulo_logica', 'pickup', *P(17, 13), 'Recoger modulo de nucleo LOGICA', 'modulo_logica', 1),
        # Recursos (escasos)
        ('p3_balas_cafeteria', 'pickup', *P(58, 19), 'Recoger municion x16', 'balas', 16),
        ('p3_vendas_descanso', 'pickup', *P(35, 33), 'Recoger vendas x2', 'cura', 2),
        ('p3_botiquin_qa', 'pickup', *P(17, 30), 'Recoger botiquin', 'botiquin', 1),
        ('p3_bateria_material', 'pickup', *P(21, 6), 'Recoger bateria', 'bateria', 1),
        ('p3_cartuchos_scrum', 'pickup', *P(53, 44), 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p3_kit_demos', 'pickup', *P(11, 21), 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p3_disco_demos', 'pickup', *P(13, 21), 'Recoger disco de respaldo', 'disco', 1),
        # v1.1: Leo antes del final: su panuelo en la escalera de emergencia
        ('p3_panuelo', 'nota', *P(2, 20), 'Examinar un panuelo en el suelo'),
        # Diario de Tomas (2-4/4)
        ('diario_tecnico_2', 'nota', *P(17, 20), 'Leer una pagina olvidada en la sala de demos'),
        ('diario_tecnico_3', 'nota', *P(43, 33), 'Leer el diario del tecnico'),
        ('diario_tecnico_4', 'nota', *P(8, 43), 'Leer el diario manchado de sangre'),
        # Profesores (3), cada uno detras del hackeo de su materia
        ('prof_morozco', 'nota', *P(17, 43), 'Leer la nota del profesor Orozco'),
        ('prof_duque', 'nota', *P(41, 46), 'Leer la nota del profesor Duque'),
        ('prof_valencia', 'nota', *P(58, 12), 'Leer la nota del profesor Valencia'),
        # Escondites
        ('p3_open_space', 'escondite', *P(9, 7), 'Ocultarse bajo las mesas del open space'),
        ('p3_cubiculo', 'escondite', *P(33, 4), 'Ocultarse en el cubiculo'),
        ('p3_cafeteria', 'escondite', *P(58, 24), 'Ocultarse tras la barra'),
        # Momo
        ('momo_06', 'pickup', *P(4, 5), 'Recoger figura Momo', 'momo', 1),
        ('momo_07', 'pickup', *P(40, 12), 'Recoger figura Momo', 'momo', 1),
        ('momo_15', 'pickup', *P(21, 4), 'Recoger figura Momo', 'momo', 1),
        ('momo_17', 'pickup', *P(59, 5), 'Recoger figura Momo', 'momo', 1),
        ('momo_18', 'pickup', *P(44, 47), 'Recoger figura Momo', 'momo', 1),
        ('momo_19', 'pickup', *P(12, 44), 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 940, 175, 'caja:balas:16'),     # caja fuerte del auditorio
        ('obj_cajon_llave', 764, 640, 'cajon:cura:2'),      # cajonera de la sala Scrum
    ],
    # (clave, x, y, patrulla_x, patrulla_y) en px
    'enemigos': [
        ('p3_ops_01', *P(12, 8), *P(4, 13)),
        ('p3_est_01', *P(30, 8), *P(39, 9)),
        ('p3_coc_01', *P(52, 18), *P(57, 24)),
        ('p3_ayu_01', *P(26, 30), *P(21, 34)),
        ('p3_dsc_01', *P(38, 33), *P(43, 30)),
        ('p3_idl_01', *P(26, 43), *P(40, 44)),
        ('p3_ps_01', *P(10, 36), *P(40, 36)),
        ('p3_aud_01', *P(50, 12), *P(58, 7)),
        ('p3_ban_01', *P(15, 24), *P(40, 24)),
    ],
}
# Ventanas de la fachada norte (sobre el open space y el auditorio).
P3['pared_fija'] = (
    [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(5, 17))]
    + [[x * T, 3 * T, 'ventana_i' if k % 2 == 0 else 'ventana_d'] for k, x in enumerate(range(48, 54))]
)

S3 = {
    'room': 'rm_piso1_segura', 'w': 20, 'h': 11, 'piso': 'P1', 'nombre': 'SALA SEGURA / CUARTO DE SEGURIDAD DEL PISO 1',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_piso1', 'marca_padre': P(51, 31),
    'inicio': (168, 136),
    'zonas': [('418', 'Cuarto de seguridad', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [
        M(2, 1, 10, 1, 'cctv'), M(3, 3, 6, 2, 'consola'), M(14, 1, 4, 2, 'servidor'), M(15, 6, 3, 3, 'sofa'),
    ],
    'elementos': [
        ('p2s3_salida', 'salida', 168, 152, 'Volver al cuarto de seguridad del Piso 1', '', 1, 'rm_piso1', *P(51, 32), ''),
        ('p2s3_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p2s3_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('p2s3_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('p2s3_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P3, S3]
