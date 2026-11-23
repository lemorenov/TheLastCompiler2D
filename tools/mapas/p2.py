"""P2 — I+D y servicio médico. Mapa v3 (0.77).

Identidad: blanco clínico y luz roja de emergencia. Aquí empezó el brote.
Cambios respecto a v2 (petición del usuario, 4 nov):
- Núcleo común arriba al centro (plantilla.py).
- La galería alrededor del vacío negro del atrio pasa a ser una sala de espera y triaje real; la escalera mecánica
  sigue bajando a P1 (atajo A2, se abre desde P1).
- Puertas electrónicas repartidas: 201 (noroeste), 203 (centro) y 219 (sureste).
- Easter egg: en la sala de rayos sellada (secreta) vaga un fantasma.
- Sala segura S3: consultorio médico, con puerta al pasillo norte.
"""
from .plantilla import (M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, ESCALERA_SERVICIO, VANO_SERVICIO, PASILLO_N,
                        muebles_asc, elemento_ascensor)


def P(tx, ty):
    return tx * 16 + 8, ty * 16 + 8


P2 = {
    'room': 'rm_p2', 'parpadeo': ['210', 'GAL', '215'], 'w': 128, 'h': 58, 'piso': 'P2', 'nombre': 'P2 / I+D Y SERVICIO MEDICO',
    'tinte': (206, 232, 222),   # v1.1 (fase 4): paleta del piso: blanco clinico
    'oscuridad': 0.92, 'segura': False, 'padre': '',
    'inicio': (1592, 856),
    # v1.1: pilotos rojos de emergencia en los pasillos (la identidad del piso); con batería, siguen en los apagones.
    'luces': [(8, 16, 80, 'piloto'), (30, 16, 80, 'piloto'), (52, 16, 80, 'piloto'), (84, 16, 80, 'piloto'),
              (104, 16, 80, 'piloto'), (124, 16, 80, 'piloto'), (78, 40, 80, 'piloto'), (98, 40, 80, 'piloto'),
              (118, 40, 80, 'piloto'), (123, 28, 80, 'piloto')],
    'zonas': [
        ('S9P', 'Sala de rayos sellada', (71, 54, 19, 3), 'clinico', 'secreto_p2_rayos'),
        PASILLO_N,
        ('PS', 'Pasillo sur', (71, 39, 56, 4), 'pasillo', ''),
        ('TE', 'Pasillo transversal este', (122, 19, 4, 20), 'pasillo', ''),
        # Fila norte
        ('201', 'Laboratorio de pruebas', (1, 1, 22, 13), 'clinico', ''),
        ('202', 'Laboratorio de usabilidad', (24, 1, 14, 13), 'vinilo', ''),
        ('S7P', 'Sala de observacion', (39, 1, 10, 13), 'moqueta_gris', 'secreto_p2_observacion'),
        ZONA_ASC,
        ('204', 'Sala limpia', (72, 1, 16, 13), 'clinico', ''),
        ('205', 'Sala de pruebas', (89, 1, 18, 13), 'clinico', ''),
        ('206', 'Biobanco', (108, 1, 19, 13), 'clinico', ''),
        # Banda central
        ('GAL', 'Sala de espera y triaje', (1, 20, 40, 18), 'clinico', ''),
        ('203', 'Prototipos de hardware / prof. M. Orozco', (42, 20, 16, 18), 'tecnico', ''),
        ('208', 'Laboratorio de virologia', (59, 20, 30, 18), 'clinico', ''),
        ('210', 'Enfermeria', (90, 20, 20, 18), 'clinico', ''),
        ('212', 'Farmacia', (111, 29, 10, 9), 'clinico', ''),
        # Fila sur
        ('215', 'Unidad de cuarentena', (1, 39, 30, 18), 'clinico', ''),
        ('216', 'Descontaminacion', (32, 39, 14, 18), 'baldosa', ''),
        ('217', 'Gimnasio corporativo', (47, 39, 23, 18), 'vinilo', ''),
        ('213', 'Radiologia', (71, 44, 19, 9), 'tecnico', ''),
        ('524', 'Escalera de servicio', ESCALERA_SERVICIO, 'hormigon', ''),
        ('219', 'Servidores de I+D / prof. Duque', (108, 44, 19, 13), 'tecnico', ''),
    ],
    'bloques': NUCLEO + [('211', 'Consultorio medico', (111, 20, 10, 8), 'sala_segura_n')],
    'vanos': [
        *VANOS_NUCLEO,
        (14, 19, 8, 1),    # sala de espera <-> pasillo norte
        VANO_SERVICIO,
    ],
    'puertas': [
        ('201', 11, 14, 'electronica', ''), ('202', 30, 14, 'normal', ''),
        ('204', 79, 14, 'normal', ''), ('205', 97, 14, 'llave', 'llave_numeral'), ('206', 117, 14, 'normal', ''),
        ('203', 49, 19, 'electronica', 'tema_estructuras'), ('208', 72, 19, 'normal', ''), ('210', 98, 19, 'normal', ''),
        ('208', 80, 38, 'normal', ''), ('210', 100, 38, 'normal', ''), ('212', 115, 38, 'normal', ''),
        ('215', 14, 38, 'llave', 'llave_cuarentena'), ('216', 37, 38, 'normal', ''), ('217', 62, 38, 'normal', ''),
        ('213', 79, 43, 'normal', ''), ('219', 116, 43, 'electronica', 'tema_sic'),
    ],
    'muros_secretos': [((76, 53, 3, 1), 'secreto_p2_rayos'), ((38, 3, 1, 9), 'secreto_p2_observacion')],
    'muebles': [
        # 201 Laboratorio de pruebas (origen del brote)
        M(3, 3, 8, 2, 'banco'), M(14, 3, 8, 2, 'banco'), M(3, 8, 8, 2, 'banco'), M(14, 8, 6, 2, 'banco'),
        M(21, 9, 2, 3, 'capsula'),
        # 202 Usabilidad: el «espejo» de la pared este es unidireccional
        M(26, 4, 6, 2, 'mesa'), M(25, 1, 8, 1, 'pantalla', False), M(37, 3, 1, 9, 'espejo', False),
        # Sala de observación
        M(40, 2, 7, 1, 'cctv'), M(41, 6, 4, 2, 'mesa'),
        *muebles_asc(),
        # 204 Sala limpia: trajes colgados que parecen personas
        M(73, 2, 2, 3, 'capsula'), M(76, 2, 2, 3, 'capsula'), M(84, 2, 2, 3, 'capsula'), M(74, 8, 12, 2, 'banco'),
        # 205 Sala de pruebas
        M(92, 3, 4, 3, 'capsula'), M(99, 3, 5, 2, 'consola'), M(104, 8, 2, 4, 'servidor'),
        # 206 Biobanco
        M(110, 2, 16, 1, 'archivo'), M(110, 6, 6, 1, 'archivo'), M(120, 6, 6, 1, 'archivo'), M(124, 10, 2, 2, 'cajas'),
        # Sala de espera: filas de asientos, triaje y la escalera mecánica a P1
        M(3, 24, 12, 1, 'banco_vest'), M(3, 28, 12, 1, 'banco_vest'), M(3, 32, 12, 1, 'banco_vest'),
        M(20, 24, 8, 1, 'banco_vest'), M(20, 28, 8, 1, 'banco_vest'), M(20, 32, 3, 3, 'mostrador'),
        M(36, 24, 3, 8, 'escalera_mecanica'), M(1, 20, 1, 1, 'planta'), M(40, 37, 1, 1, 'planta'),
        M(25, 21, 1, 1, 'ref_expendedora_cola'), M(26, 21, 1, 1, 'ref_expendedora_verde'), M(28, 21, 1, 1, 'ref_fuente_agua'),
        M(29, 21, 1, 1, 'ref_botiquin_mural'),
        # 203 Prototipos
        M(43, 22, 10, 2, 'taller'), M(54, 31, 3, 3, 'cajas'), M(43, 28, 6, 2, 'banco'), M(43, 35, 5, 1, 'estante'),
        # 208 Virología: campanas, centrífugas y cápsulas rotas
        M(61, 22, 8, 2, 'banco'), M(72, 22, 8, 2, 'banco'), M(84, 22, 3, 4, 'capsula'), M(61, 30, 2, 5, 'capsula'),
        M(70, 30, 10, 2, 'banco'), M(83, 33, 4, 2, 'cajas'),
        # 210 Enfermería
        M(91, 23, 3, 4, 'camilla'), M(103, 23, 3, 4, 'camilla'), M(91, 31, 3, 4, 'camilla'), M(106, 31, 3, 4, 'camilla'),
        M(96, 28, 6, 2, 'mesa'),
        # 212 Farmacia
        M(112, 30, 1, 7, 'estante'), M(119, 30, 1, 7, 'estante'), M(113, 33, 4, 1, 'mostrador'),
        # 215 Cuarentena: celdas acristaladas
        M(3, 42, 4, 4, 'capsula'), M(9, 42, 4, 4, 'capsula'), M(16, 42, 4, 4, 'capsula'),
        M(22, 48, 3, 4, 'camilla'), M(26, 48, 3, 4, 'camilla'),
        # 216 Descontaminación
        M(33, 50, 12, 1, 'lavabo'), M(34, 44, 8, 1, 'banco_vest'),
        # 217 Gimnasio
        M(49, 42, 4, 2, 'taller'), M(55, 42, 3, 2, 'taller'), M(65, 42, 4, 2, 'taller'),
        M(50, 48, 6, 1, 'banco_vest'), M(60, 48, 6, 1, 'banco_vest'), M(48, 55, 20, 1, 'espejo', False),
        # 213 Radiología
        M(73, 46, 4, 2, 'consola'), M(82, 48, 4, 5, 'camilla'), M(72, 44, 6, 1, 'pantalla', False),
        # 524 Escalera
        M(95, 48, 8, 7, 'escalera', False),
        # 219 Servidores de I+D
        M(110, 46, 2, 8, 'servidor'), M(114, 46, 2, 8, 'servidor'), M(120, 46, 2, 8, 'servidor'), M(124, 46, 2, 8, 'servidor'),
        # Pasillo norte
        M(1, 15, 1, 1, 'planta'), M(126, 15, 1, 1, 'planta'),
    ],
    'elementos': [
        # 0.64: profesores invitados a la jornada universidad-empresa (fragmentos de la clave).
        ('prof_morozco', 'nota', *P(51, 26), 'Leer la nota del profesor Orozco'),
        ('prof_duque', 'nota', 1768, 728, 'Leer la nota del profesor Duque'),
        ('p2_subir_p3', 'salida', 1544, 808, 'Subir a P3 por la escalera de servicio', '', 1, 'rm_p3', 1592, 760, ''),
        ('p2_bajar_p1', 'salida', 1640, 808, 'Bajar a P1 (control de pase)', '', 1, 'rm_p1', 1592, 856, 'pase_recepcion'),
        ('p2_s3_entrada', 'salida', 1848, 280, 'Entrar al consultorio medico 211', '', 1, 'rm_p2_s3', 168, 136, ''),
        ('p2_mecanica', 'salida', *P(37, 33), 'Escalera mecanica (bajar a P1)', '', 1, 'rm_p1', *P(53, 33), 'atajo_mecanica'),
        elemento_ascensor('p2'),
        ('p2_modulo_logica', 'pickup', 136, 184, 'Recoger modulo de nucleo LOGICA', 'modulo_logica', 1),
        ('p2_llave_bloque_v2', 'pickup', *P(20, 11), 'Recoger llave { }', 'llave_bloque', 1),
        ('p2_nota', 'nota', *P(12, 6), 'Leer protocolo de cierre'),
        ('p2_usabilidad', 'nota', *P(30, 8), 'Leer el informe de la sesion'),
        ('secreto_p2_observacion', 'pared_secreta', *P(36, 7), 'Examinar el espejo', '', 1, '', 0, 0, 'leida_p2_usabilidad'),
        ('p2_observacion', 'nota', *P(44, 10), 'Revisar las grabaciones'),
        ('diario_tecnico_3', 'nota', 1192, 456, 'Leer el diario del tecnico'),   # 0.83: diario de Tomas (3/4)
        ('diario_tecnico_4', 'nota', 280, 776, 'Leer el diario manchado de sangre'),   # 0.83: diario de Tomas (4/4)
        ('p2_balas_mp5_obs', 'pickup', *P(46, 4), 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('p2_mp5', 'pickup', 1960, 888, 'Recoger MP5', 'mp5', 1),
        ('p2_balas_mp5', 'pickup', 1896, 888, 'Recoger municion MP5 x48', 'balas_mp5', 48),
        ('p2_llave_cuarentena', 'pickup', 1736, 360, 'Recoger llave de cuarentena', 'llave_cuarentena', 1),
        ('p2_botiquin', 'pickup', 1496, 584, 'Recoger botiquin', 'botiquin', 1),
        ('p2_pase', 'pickup', 456, 872, 'Recoger pase de recepcion', 'pase_recepcion', 1),
        ('p2_magnum_ammo', 'pickup', 1480, 168, 'Recoger municion Magnum x6', 'balas_magnum', 6),
        ('p2_vendas_gym', 'pickup', 1048, 872, 'Recoger vendas x2', 'cura', 2),
        ('p2_cartuchos', 'pickup', 1416, 824, 'Recoger cartuchos x4', 'cartuchos', 4),
        ('secreto_p2_rayos', 'pared_secreta', 1240, 840, 'Examinar la puerta plomada', '', 1, '', 0, 0, ''),
        ('p2_paciente_cero', 'nota', 1192, 888, 'Mirar la radiografia del negatoscopio'),
        ('p2_fantasma', 'fantasma', *P(80, 55), 'Hay alguien en la sala'),
        ('p2_mp5_rayos', 'pickup', 1320, 888, 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('p2_vendas_rayos', 'pickup', 1384, 888, 'Recoger vendas x2', 'cura', 2),
        ('p2_bateria', 'pickup', 1800, 168, 'Recoger bateria', 'bateria', 1),
        ('p2_vendas_desc', 'pickup', 712, 872, 'Recoger vendas x2', 'cura', 2),
        ('p2_disco', 'pickup', *P(80, 11), 'Recoger disco de respaldo', 'disco', 1),
        ('p2_kit', 'pickup', *P(82, 11), 'Recoger kit de puenteo', 'kit_puenteo', 1),
        ('p2_biobanco', 'nota', 1928, 168, 'Leer la alarma del congelador'),
        ('p2_virologia', 'escondite', *P(87, 30), 'Ocultarse tras la campana de flujo'),
        ('p2_cuarentena', 'escondite', 392, 680, 'Ocultarse tras una camilla'),
        ('p2_gym', 'escondite', 1096, 648, 'Ocultarse tras las maquinas'),
        ('p2_radiologia', 'escondite', 1400, 744, 'Ocultarse en la cabina de rayos X'),
        ('momo_07', 'pickup', 40, 200, 'Recoger figura Momo', 'momo', 1),
        ('momo_17', 'pickup', 1736, 584, 'Recoger figura Momo', 'momo', 1),
        ('momo_18', 'pickup', 40, 888, 'Recoger figura Momo', 'momo', 1),
        ('momo_19', 'pickup', 1704, 200, 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 1708, 63, 'caja:balas_mp5:24'),  # 0.78: contenedor con botin (hackeo del banco)
        ('obj_cajon_llave', 924, 367, 'cajon:cura:2'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    'enemigos': [
        ('p2_gal_01', *P(17, 22), *P(33, 22)),
        ('p2_gal_02', *P(17, 34), *P(33, 35)),
        ('p2_pn_01', 648, 264, 1928, 280),
        ('p2_cuar_01', 168, 808, 328, 872),
        ('p2_enf_01', 1608, 536, 1608, 344),
        ('p2_gym_01', 808, 840, 1064, 744),
        ('p2_vir_01', *P(64, 26), *P(81, 35)),
    ],
}

S3 = {
    'room': 'rm_p2_s3', 'w': 20, 'h': 11, 'piso': 'P2', 'nombre': 'SALA SEGURA / 211 CONSULTORIO MEDICO',
    'oscuridad': 0.3, 'segura': True, 'padre': 'rm_p2', 'marca_padre': (1848, 280),
    'inicio': (168, 136),
    'zonas': [('211', 'Consultorio medico', (1, 1, 18, 9), 'seguridad', '')],
    'bloques': [], 'vanos': [], 'puertas': [], 'muros_secretos': [],
    'muebles': [M(2, 2, 3, 4, 'camilla'), M(14, 2, 4, 2, 'mesa'), M(15, 7, 3, 1, 'archivo'), M(7, 1, 5, 1, 'estante')],
    'elementos': [
        ('p2s3_salida', 'salida', 168, 152, 'Salir al pasillo norte de P2', '', 1, 'rm_p2', 1848, 264, ''),
        ('p2s3_guardar', 'guardar', 72, 120, 'Guardar partida (portatil)'),
        ('p2s3_baul', 'baul', 200, 56, 'Abrir el baul de suministros'),
        ('p2s3_vendas', 'pickup', 120, 136, 'Recoger vendas x2', 'cura', 2),
        ('p2s3_sofa', 'sofa', 232, 120, 'Descansar / revisar objetivo'),
    ],
    'objetos': [], 'enemigos': [],
}

PISOS = [P2, S3]
