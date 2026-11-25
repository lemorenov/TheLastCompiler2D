"""P1 — Vestíbulo. Mapa v3 (0.77).

Identidad: el lobby del prólogo de las 07:40, ahora a oscuras, con la luz naranja del atardecer en la fachada de vidrio.
- En el centro del vestíbulo está el monumento «El Primer Compilador», con 3 ranuras, bajo un lucernario. Con los
  3 módulos se abre el acceso de mantenimiento de su base, que baja al sótano.
- Al norte, el comedor de la horda («no bajes al comedor»). Hacer ruido ahí es morir.
- La escalera mecánica sube a P2: es el atajo A2, que se desbloquea desde aquí.
- Sin sala segura, a propósito: es el clímax antes del final.
Cambios respecto a v2 (petición del usuario, 4 nov):
- El vestíbulo ya no ocupa medio piso vacío: es más compacto (44 x 37) y está lleno (recepción, torniquetes,
  sofás, columnas, kiosco, guardarropa). Alrededor hay salas nuevas: kiosco y prensa, guardarropa, exposiciones,
  sucursal bancaria y sala de clientes.
- Núcleo común arriba al centro (plantilla.py). El monumento conserva sus coordenadas (las usa el sótano).
"""
from .plantilla import (M, NUCLEO, ZONA_ASC, VANOS_NUCLEO, ESCALERA_SERVICIO, VANO_SERVICIO, PASILLO_N,
                        muebles_asc, elemento_ascensor)

MONUMENTO = (31, 27, 8, 5)


def P(tx, ty):
    return tx * 16 + 8, ty * 16 + 8


P1 = {
    'room': 'rm_p1', 'parpadeo': ['101', '111', 'PS'], 'w': 128, 'h': 58, 'piso': 'P1', 'nombre': 'P1 / VESTIBULO',
    'tinte': (222, 214, 198),   # v1.1 (fase 4): paleta del piso: marmol del vestibulo
    'oscuridad': 0.86, 'segura': False, 'padre': '',
    'inicio': (1592, 856),
    'zonas': [
        PASILLO_N,
        ('PS', 'Pasillo sur', (58, 39, 69, 4), 'pasillo', ''),
        # Fila norte
        ('101', 'Comedor principal', (1, 1, 34, 13), 'baldosa', ''),
        ('102', 'Cocina industrial', (36, 1, 13, 13), 'baldosa', ''),
        ZONA_ASC,
        ('105', 'Auditorio / prof. Villegas', (72, 1, 17, 13), 'moqueta_roja', ''),
        ('108', 'Guarderia corporativa', (90, 1, 16, 13), 'vinilo', ''),
        ('110', 'Seguridad fisica / prof. Sepulveda', (107, 1, 15, 13), 'moqueta_gris', ''),
        ('S12', 'Cuarto del vigilante nocturno', (123, 1, 4, 13), 'moqueta_roja', 'secreto_p1_vigilante'),
        # Vestíbulo y alas
        ('106', 'Kiosco y prensa', (1, 20, 12, 18), 'madera', ''),
        ('115', 'Guardarropa', (1, 39, 12, 18), 'moqueta_gris', ''),
        ('VES', 'Vestibulo y atrio', (14, 20, 44, 37), 'marmol', ''),
        ('107', 'Sala de exposiciones', (59, 20, 18, 18), 'marmol', ''),
        ('116', 'Sucursal bancaria / prof. Cardona', (78, 20, 11, 18), 'moqueta_azul', ''),
        ('109', 'Vigilancia / CCTV', (90, 20, 18, 18), 'tecnico', ''),
        ('104', 'Barra de cafe', (109, 20, 18, 8), 'madera', ''),
        ('112', 'Primeros auxilios', (109, 29, 18, 9), 'clinico', ''),
        # Fila sur
        ('111', 'Correo y paqueteria', (59, 44, 15, 13), 'vinilo', ''),
        ('117', 'Sala de clientes', (75, 44, 15, 13), 'moqueta_azul', ''),
        ('524', 'Escalera de servicio', ESCALERA_SERVICIO, 'hormigon', ''),
        ('113', 'Sala de visitas', (108, 44, 19, 8), 'moqueta_azul', ''),
        ('SPR', 'Sala de profesores', (108, 53, 19, 4), 'madera', 'secreto_p1_profesores'),
    ],
    'bloques': list(NUCLEO),
    'vanos': [
        *VANOS_NUCLEO,
        (35, 6, 1, 2),     # comedor <-> cocina
        (20, 19, 8, 1), (44, 19, 8, 1),   # vestíbulo <-> pasillo norte
        (13, 46, 1, 3),    # guardarropa <-> vestíbulo
        (58, 40, 1, 2),    # vestíbulo <-> pasillo sur
        VANO_SERVICIO,
    ],
    'puertas': [
        ('101', 18, 14, 'normal', ''), ('102', 42, 14, 'normal', ''), ('105', 79, 14, 'llave', 'llave_punto_coma'),
        ('108', 97, 14, 'normal', ''), ('110', 114, 14, 'electronica', 'tema_arquitectura'),
        ('106', 6, 19, 'normal', ''), ('107', 66, 19, 'normal', ''), ('116', 82, 19, 'electronica', 'tema_proyectos'),
        ('109', 98, 19, 'llave', 'llave_vigilancia'), ('104', 116, 19, 'normal', ''),
        ('107', 66, 38, 'normal', ''), ('112', 116, 38, 'normal', ''),
        ('111', 65, 43, 'normal', ''), ('117', 81, 43, 'normal', ''), ('113', 116, 43, 'normal', ''),
    ],
    'muros_secretos': [((122, 3, 1, 9), 'secreto_p1_vigilante'), ((124, 52, 3, 1), 'secreto_p1_profesores')],
    'muebles': [
        # 101 Comedor: mesas largas, bandejas por el suelo
        M(3, 3, 8, 2, 'comedor'), M(14, 3, 8, 2, 'comedor'), M(25, 3, 8, 2, 'comedor'),
        M(3, 8, 8, 2, 'comedor'), M(14, 8, 8, 2, 'comedor'), M(25, 8, 8, 2, 'comedor'),
        # 102 Cocina industrial
        M(37, 1, 11, 2, 'cocina'), M(37, 6, 5, 2, 'cocina'), M(44, 8, 4, 4, 'archivo'),
        *muebles_asc(),
        # 105 Auditorio
        M(73, 1, 15, 3, 'escenario'), M(74, 6, 12, 1, 'banco_vest'), M(74, 8, 12, 1, 'banco_vest'), M(74, 10, 12, 1, 'banco_vest'),
        # 108 Guardería
        M(92, 3, 2, 2, 'cajas'), M(101, 4, 3, 2, 'cajas'), M(93, 7, 4, 2, 'sofa'),
        # 110 Seguridad física y cuarto del vigilante
        M(108, 2, 2, 8, 'taquillas'), M(112, 4, 6, 2, 'mesa'), M(120, 2, 1, 8, 'taquillas'),
        M(123, 2, 3, 2, 'sofa'), M(123, 8, 3, 1, 'cctv'),
        # 106 Kiosco y prensa
        M(4, 21, 6, 1, 'estante'), M(2, 25, 1, 8, 'estante'), M(6, 27, 4, 2, 'mostrador'), M(9, 34, 2, 2, 'cajas'),
        # 115 Guardarropa
        M(2, 41, 1, 12, 'taquillas'), M(6, 44, 5, 1, 'mostrador'), M(6, 52, 4, 2, 'sofa'),
        # Vestíbulo: monumento bajo el lucernario, columnas, escalera mecánica, recepción, torniquetes y fachada
        M(*MONUMENTO, 'monumento'),
        M(16, 22, 2, 2, 'columna'), M(46, 22, 2, 2, 'columna'), M(16, 36, 2, 2, 'columna'), M(46, 36, 2, 2, 'columna'),
        M(52, 22, 4, 9, 'escalera_mecanica'),
        M(16, 44, 10, 2, 'mostrador'),
        M(28, 48, 5, 1, 'torniquete'), M(35, 48, 5, 1, 'torniquete'), M(42, 48, 5, 1, 'torniquete'),
        M(44, 52, 4, 2, 'sofa'), M(50, 52, 4, 2, 'sofa'), M(16, 52, 4, 2, 'sofa'), M(22, 52, 4, 2, 'sofa'),
        M(26, 38, 3, 1, 'banco_vest'), M(41, 38, 3, 1, 'banco_vest'),
        M(14, 56, 44, 1, 'fachada'), M(14, 20, 1, 1, 'planta'), M(57, 20, 1, 1, 'planta'),
        # 0.80: rincón de máquinas del vestíbulo
        M(30, 20, 1, 1, 'ref_expendedora_cola'), M(31, 20, 1, 1, 'ref_expendedora_verde'), M(32, 20, 1, 1, 'ref_expendedora_cafe'),
        M(34, 20, 1, 1, 'ref_fuente_agua'), M(35, 20, 1, 1, 'ref_cubo_metal'),
        M(57, 55, 1, 1, 'planta'), M(14, 55, 1, 1, 'planta'),
        # 107 Exposiciones: vitrinas con la historia de LabGit
        M(61, 22, 4, 2, 'estante'), M(70, 22, 4, 2, 'estante'), M(61, 30, 4, 2, 'estante'), M(70, 30, 4, 2, 'estante'),
        M(65, 26, 5, 2, 'maqueta'),
        # 116 Sucursal bancaria
        M(79, 25, 9, 1, 'mostrador'), M(85, 21, 3, 3, 'cajas'), M(79, 33, 4, 2, 'sofa'),
        # 109 Vigilancia
        M(91, 36, 16, 1, 'cctv'), M(106, 22, 1, 10, 'cctv'), M(93, 30, 10, 2, 'consola'),
        # 104 Barra de café
        M(111, 25, 9, 1, 'mostrador'), M(122, 22, 3, 2, 'comedor'),
        # 112 Primeros auxilios
        M(110, 30, 3, 4, 'camilla'), M(122, 30, 4, 1, 'archivo'),
        # 111 Correo
        M(60, 46, 3, 3, 'cajas'), M(63, 50, 3, 3, 'cajas'), M(72, 45, 1, 10, 'estante'), M(61, 54, 8, 2, 'mesa'),
        # 117 Sala de clientes
        M(77, 47, 10, 4, 'reunion'), M(76, 54, 4, 2, 'sofa'), M(88, 55, 1, 1, 'planta'),
        # 524 Escalera
        M(95, 48, 8, 7, 'escalera', False),
        # 113 Visitas
        M(111, 48, 12, 4, 'reunion'),
        # Sala de profesores (secreta): estanterias, mesa de trabajo y el Compendio
        M(109, 53, 6, 1, 'estante'), M(116, 55, 6, 1, 'mesa'), M(110, 55, 4, 1, 'sofa'), M(126, 53, 1, 1, 'planta'),
        # Pasillos
        M(1, 15, 1, 1, 'planta'), M(126, 15, 1, 1, 'planta'),
    ],
    'elementos': [
        ('p1_subir_p2', 'salida', 1544, 808, 'Subir al Piso 1 por la escalera de servicio', '', 1, 'rm_p3', 56, 360, ''),
        elemento_ascensor('p1'),
        ('p1_monumento', 'monumento', 568, 520, 'Examinar El Primer Compilador'),
        ('p1_mantenimiento', 'salida', 568, 424, 'Bajar por el acceso de mantenimiento', '', 1, 'rm_sotano', 568, 440, 'monumento_activado'),
        ('p1_sofia', 'nota', *P(17, 47), 'Leer mensaje de Sofia'),
        ('p1_llave_punto_coma_v2', 'pickup', *P(22, 47), 'Recoger llave ;', 'llave_punto_coma', 1),
        ('p1_puertas', 'nota', 568, 872, 'Examinar las puertas principales'),
        ('p1_informe', 'nota', 1928, 440, 'Leer ultimo mensaje de Leo'),
        ('p1_exposicion', 'nota', *P(67, 23), 'Leer la vitrina del Primer Compilador'),
        ('p1_cctv', 'nota', 1576, 424, 'Revisar las camaras del edificio'),
        ('p1_guarderia', 'nota', 1608, 168, 'Mirar los dibujos de la pared'),
        ('p1_magnum', 'pickup', 1768, 184, 'Recoger Magnum', 'magnum', 1),
        ('p1_balas_magnum', 'pickup', 1800, 120, 'Recoger municion Magnum x6', 'balas_magnum', 6),
        ('secreto_p1_vigilante', 'pared_secreta', 1944, 120, 'Examinar la taquilla del fondo'),
        ('p1_vigilante', 'nota', 1992, 184, 'Leer el cuaderno del vigilante'),
        ('p1_balas_vig', 'pickup', 2008, 200, 'Recoger municion x16', 'balas', 16),
        ('p1_botiquin', 'pickup', 1800, 568, 'Recoger botiquin', 'botiquin', 1),
        ('p1_cartuchos', 'pickup', 1352, 872, 'Recoger cartuchos x4', 'cartuchos', 4),
        ('p1_balas', 'pickup', *P(68, 52), 'Recoger municion x16', 'balas', 16),
        ('p1_balas_mp5', 'pickup', 1992, 744, 'Recoger municion MP5 x24', 'balas_mp5', 24),
        ('p1_balas_banco', 'pickup', *P(81, 22), 'Recoger municion x8', 'balas', 8),
        ('p1_vendas_kiosco', 'pickup', *P(4, 30), 'Recoger vendas x2', 'cura', 2),
        ('prof_villegas', 'nota', *P(86, 12), 'Leer la nota del profesor Villegas'),
        # v1.1: hasta que se rehaga el lobby, Sepulveda y Cardona esperan aqui (antes, en el P3 antiguo).
        ('prof_sepulveda', 'nota', *P(118, 10), 'Leer la nota del profesor Sepulveda'),
        ('prof_cardona', 'nota', *P(84, 30), 'Leer la nota de la profesora Cardona'),
        ('secreto_p1_profesores', 'pared_secreta', 2008, 824, 'Examinar el panel de la pared', '', 1, '', 0, 0, 'notas_profesores'),
        ('p1_libro_profesores', 'pickup', 1928, 872, 'Recoger el Compendio de los profesores', 'libro_hackeos', 1),
        ('p1_vendas_cafe', 'pickup', 1832, 440, 'Recoger vendas x2', 'cura', 2),
        ('p1_cocina', 'escondite', *P(40, 11), 'Ocultarse en la camara frigorifica'),
        ('p1_mostrador', 'escondite', *P(15, 44), 'Ocultarse tras el mostrador'),
        ('p1_guarderia_h', 'escondite', 1496, 168, 'Ocultarse en la casita de juegos'),
        ('p1_guardarropa', 'escondite', *P(4, 48), 'Ocultarse entre los abrigos'),
        ('momo_08', 'pickup', 40, 344, 'Recoger figura Momo', 'momo', 1),
        ('momo_20', 'pickup', 1992, 88, 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [
        ('obj_cajon_llave', 1276, 367, 'caja:balas_magnum:6'),  # 0.78: contenedor con botin (hackeo del banco)
        ('obj_cajon_llave', 204, 367, 'cajon:bateria:1'),  # 0.78: contenedor con botin (hackeo del banco)
    ],
    'enemigos': [
        ('p1_com_01', 88, 104, 200, 104),
        ('p1_com_02', 392, 184, 536, 184),
        ('p1_com_03', 200, 200, 88, 200),
        ('p1_com_04', 488, 104, 376, 104),
        ('p1_ves_01', *P(20, 40), *P(55, 40)),
        ('p1_ves_02', 648, 360, 648, 872),
        ('p1_ps_01', 1288, 648, 1928, 664),
        ('p1_exp_01', *P(60, 35), *P(75, 35)),
    ],
}

PISOS = [P1]
