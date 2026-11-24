"""Los cinco niveles del mapa v5 (propuesta): Piso 3, Piso 2, Piso 1, Lobby y Parqueadero.

Cadena de la historia (los mismos objetos que hoy, en menos pisos):
    P3  oficina de Alan (cajones: linterna, cuchillo, llave del archivo) -> terraza: tarjeta de la escalera -> baja a P2
    P2  taller (llave #) -> almacén (llave del archivo general) -> archivo general: fusible -> baja a P1
    P1  enfermería (llave de cuarentena) -> cuarentena: pase -> baja al lobby
    Módulos del Primer Compilador: RED en P3, DATOS en P2, LÓGICA en P1 -> monumento del lobby -> parqueadero y Leo.
Opcional: llave ; (lobby) abre juntas de P3 y la biblioteca; llave { } (P1) abre el despacho del director en P3.
Profesores (14): P3 4, P2 4, P1 4, lobby 2; cada hackeo con tema guarda la nota de su profesor.
Una sala secreta por nivel (con un expediente); una figura Momo por nivel y otra en el despacho.
"""
from .casco import M, P, piso, escalera, ASCENSOR

DOOR_E, DOOR_K, DOOR_N = 'electronica', 'llave', 'normal'

# ---------------------------------------------------------------------------------------------------------------
P3 = piso('rm_p3', 'PISO 3 / DIRECCION Y DESARROLLO', 'P3', 'Apagon total: solo la linterna. Terraza al aire libre.',
          (186, 202, 222), {
              'NO': ('301', 'Oficina de Alan', 'moqueta_azul', DOOR_E, ''),
              'NC': ('302', 'Sala de juntas / prof. Zapata', 'madera', DOOR_E, 'tema_poo'),
              'NE': ('303', 'Presidencia / prof. Bermon', 'moqueta_gris', DOOR_N, ''),
              'MO1': ('304', 'Despacho de Leo / prof. Montes', 'moqueta_azul', DOOR_E, 'tema_web'),
              'MO2': ('305', 'Archivo de proyectos', 'madera', DOOR_K, 'llave_archivo'),
              'ME1': ('306', 'Despacho del director', 'madera', DOOR_K, 'llave_bloque'),
              'ME2': ('307', 'Cuarto de seguridad', 'seguridad', DOOR_N, ''),
              'SO': ('308', 'Banos', 'baldosa', DOOR_N, ''),
              'SC': ('309', 'Terraza', 'exterior', DOOR_N, ''),
              'SE': ('310', 'Aula / prof. A. Orozco', 'vinilo', DOOR_E, 'tema_fundamentos'),
          }, secreta=('S3P', 'Sala de panico', 'moqueta_roja', 'secreto_p3_panico'),
          oscuridad=0.86, sin_energia=True, inicio=P(15, 5),
          luces=[(3, 21, 80, 'piloto'), (47, 32, 80, 'piloto')])
P3['muebles'] = [
    M(12, 2, 4, 2, 'mesa'), M(26, 3, 12, 4, 'reunion'), M(30, 1, 4, 1, 'pantalla', False), M(44, 2, 5, 2, 'mesa'),
    M(12, 16, 5, 2, 'mesa'), M(11, 27, 9, 1, 'archivo'), M(11, 30, 9, 1, 'archivo'), M(44, 16, 5, 2, 'mesa'),
    M(43, 26, 8, 1, 'cctv'), M(7, 39, 2, 2, 'inodoro'), M(10, 39, 2, 2, 'inodoro'), M(25, 40, 3, 3, 'mesa'),
    M(35, 40, 3, 3, 'mesa'), M(23, 44, 18, 1, 'barandilla'), M(46, 40, 4, 1, 'mesa'), M(51, 40, 4, 1, 'mesa'),
    M(26, 22, 2, 2, 'planta'), M(36, 22, 2, 2, 'planta'),
]
P3['elementos'] = [
    *escalera('p3', abajo=('rm_p2', 'P2 (escalera de emergencia)'), requiere='tarjeta_p3'),
    ('p3_ascensor', 'ascensor', *ASCENSOR, 'Llamar al ascensor'),
    ('p3_s1_entrada', 'salida', *P(52, 30), 'Entrar a la sala segura', '', 1, 'rm_p3_s1', 168, 136, ''),
    ('p3_despacho', 'salida', *P(52, 17), 'Pasar al despacho privado', '', 1, 'rm_direccion', 72, 296, ''),
    ('p3_tarjeta', 'pickup', *P(38, 42), 'Recoger tarjeta de la escalera', 'tarjeta_p3', 1),
    ('p3_modulo_red', 'pickup', *P(52, 42), 'Recoger modulo de nucleo RED', 'modulo_red', 1),
    ('p3_pistola', 'pickup', *P(44, 30), 'Recoger pistola', 'pistola', 1),
    ('p3_llave_vigilancia', 'pickup', *P(19, 31), 'Recoger llave de vigilancia', 'llave_vigilancia', 1),
    ('p5_leo', 'nota', *P(15, 17), 'Leer nota en el escritorio de Leo'),
    ('p5_planos', 'nota', *P(12, 31), 'Leer los planos de la torre'),
    ('p5_agenda', 'nota', *P(50, 5), 'Leer la agenda de la secretaria'),
    ('prof_zapata', 'nota', *P(37, 8), 'Leer la nota del profesor Zapata'),
    ('prof_bermon', 'nota', *P(43, 8), 'Leer la nota del profesor Bermon'),
    ('prof_montes', 'nota', *P(20, 21), 'Leer la nota del profesor Montes'),
    ('prof_aorozco', 'nota', *P(56, 43), 'Leer la nota de la profesora Orozco'),
    ('p3_banos', 'escondite', *P(13, 40), 'Ocultarse en un cubiculo'),
    ('secreto_p3_panico', 'pared_secreta', *P(53, 5), 'Examinar el espejo', '', 1, '', 0, 0, 'leida_p5_agenda'),
    ('p5_director', 'nota', *P(56, 3), 'Leer el diario del director'),
    ('p3_expediente', 'secreto', *P(56, 7), 'Inspeccionar recuerdo oculto'),
    ('momo_01', 'pickup', *P(21, 18), 'Recoger figura Momo', 'momo', 1),
]
P3['objetos'] = [('obj_cajon_llave', 200, 63, 'linterna'), ('obj_cajon_llave', 224, 63, 'cuchillo'),
                 ('obj_cajon_llave', 248, 63, 'llave_archivo')]
P3['enemigos'] = [('p3_plaza', *P(28, 28), *P(36, 30)), ('p3_pn', *P(20, 12), *P(50, 12)),
                  ('p3_terraza', *P(30, 42), *P(36, 41)), ('p3_juntas', *P(28, 8), *P(36, 8)),
                  ('p3_ps', *P(10, 35), *P(54, 35))]

# ---------------------------------------------------------------------------------------------------------------
P2 = piso('rm_p2', 'PISO 2 / INFRAESTRUCTURA Y ARCHIVO', 'P2',
          'Los servidores tapan tus pasos... y los suyos. El archivo es un laberinto.', (168, 196, 236), {
              'NO': ('201', 'Centro de datos / prof. Aristizabal', 'tecnico', DOOR_E, 'tema_redes'),
              'NC': ('202', 'Sala de servidores', 'rejilla', DOOR_N, ''),
              'NE': ('203', 'Archivo general', 'madera', DOOR_K, 'llave_hemeroteca'),
              'MO1': ('204', 'Lab. de sistemas operativos / prof. Uribe', 'vinilo', DOOR_E, 'tema_so'),
              'MO2': ('205', 'Taller de mantenimiento', 'tecnico', DOOR_N, ''),
              'ME1': ('206', 'Almacen', 'hormigon', DOOR_K, 'llave_numeral'),
              'ME2': ('207', 'Cuarto de seguridad', 'seguridad', DOOR_N, ''),
              'SO': ('208', 'Bases de datos / prof. Tabares', 'tecnico', DOOR_E, 'tema_bd'),
              'SC': ('209', 'Copias de seguridad', 'tecnico', DOOR_N, ''),
              'SE': ('210', 'Gestion de proyectos / prof. Sepulveda', 'moqueta_gris', DOOR_E, 'tema_proyectos'),
          }, secreta=('S2P', 'Boveda de cintas 0001', 'tecnico', 'secreto_p2_cintas'),
          oscuridad=0.9, inicio=P(3, 24))
P2['muebles'] = [
    M(26, 2, 2, 7, 'servidor'), M(30, 2, 2, 7, 'servidor'), M(34, 2, 2, 7, 'servidor'),
    M(43, 2, 1, 6, 'archivo'), M(46, 3, 1, 6, 'archivo'), M(49, 2, 1, 6, 'archivo'), M(52, 3, 1, 6, 'archivo'),
    M(11, 2, 2, 5, 'servidor'), M(16, 2, 2, 5, 'servidor'), M(12, 27, 6, 2, 'taller'), M(44, 27, 8, 1, 'cctv'),
    M(43, 16, 3, 3, 'cajas'), M(49, 18, 3, 3, 'cajas'), M(8, 40, 4, 2, 'servidor'), M(26, 40, 12, 1, 'servidor'),
    M(46, 40, 8, 2, 'mesa'),
]
P2['elementos'] = [
    *escalera('p2', arriba=('rm_p3', 'P3 (escalera de emergencia)'), abajo=('rm_p1', 'P1 (escalera de emergencia)'),
              requiere='fusible_p2'),
    ('p2_ascensor', 'ascensor', *ASCENSOR, 'Llamar al ascensor'),
    ('p2_s2_entrada', 'salida', *P(52, 30), 'Entrar a la sala segura', '', 1, 'rm_p2_s2', 168, 136, ''),
    ('p2_llave_numeral', 'pickup', *P(18, 31), 'Recoger llave #', 'llave_numeral', 1),
    ('p2_llave_archivo_general', 'pickup', *P(50, 21), 'Recoger llave del archivo general', 'llave_hemeroteca', 1),
    ('p2_fusible', 'pickup', *P(53, 7), 'Recoger fusible de emergencia', 'fusible_p2', 1),
    ('p2_modulo_datos', 'pickup', *P(17, 43), 'Recoger modulo de nucleo DATOS', 'modulo_datos', 1),
    ('p2_escopeta', 'pickup', *P(55, 42), 'Recoger escopeta', 'escopeta', 1),
    ('p2_kit', 'pickup', *P(39, 43), 'Recoger kit de puenteo', 'kit_puenteo', 1),
    ('prof_aristizabal', 'nota', *P(20, 7), 'Leer la nota del profesor Aristizabal'),
    ('prof_uribe', 'nota', *P(20, 20), 'Leer la nota del profesor Uribe'),
    ('prof_tabares', 'nota', *P(18, 42), 'Leer la nota del profesor Tabares'),
    ('prof_sepulveda', 'nota', *P(56, 39), 'Leer la nota del profesor Sepulveda'),
    ('p4_cintas', 'nota', *P(32, 42), 'Leer la etiqueta de la cinta 0001'),
    ('p2_racks', 'escondite', *P(28, 7), 'Ocultarse entre los racks'),
    ('secreto_p2_cintas', 'pared_secreta', *P(53, 4), 'Examinar el armario de cintas', '', 1, '', 0, 0, 'leida_p4_cintas'),
    ('p2_expediente', 'secreto', *P(56, 5), 'Inspeccionar recuerdo oculto'),
    ('momo_02', 'pickup', *P(39, 31), 'Recoger figura Momo', 'momo', 1),
]
P2['enemigos'] = [('p2_servidores_1', *P(28, 4), *P(36, 8)), ('p2_servidores_2', *P(33, 8), *P(25, 3)),
                  ('p2_archivo', *P(48, 6), *P(51, 2)), ('p2_plaza', *P(26, 25), *P(37, 31)),
                  ('p2_taller', *P(16, 30), *P(11, 26)), ('p2_ps', *P(40, 35), *P(10, 35))]

# ---------------------------------------------------------------------------------------------------------------
P1 = piso('rm_p1', 'PISO 1 / I+D Y SERVICIO MEDICO', 'P1',
          'Aqui empezo todo: cuarentena, tejido R.P.D. y solo la luz roja de emergencia.', (206, 232, 222), {
              'NO': ('101', 'Laboratorio de pruebas', 'clinico', DOOR_E, ''),
              'NC': ('102', 'Laboratorio de virologia', 'clinico', DOOR_N, ''),
              'NE': ('103', 'Enfermeria', 'clinico', DOOR_N, ''),
              'MO1': ('104', 'Prototipos de hardware / prof. M. Orozco', 'tecnico', DOOR_E, 'tema_estructuras'),
              'MO2': ('105', 'Unidad de cuarentena', 'clinico', DOOR_K, 'llave_cuarentena'),
              'ME1': ('106', 'Servidores de I+D / prof. Duque', 'tecnico', DOOR_E, 'tema_sic'),
              'ME2': ('107', 'Consultorio medico', 'seguridad', DOOR_N, ''),
              'SO': ('108', 'Descontaminacion', 'baldosa', DOOR_N, ''),
              'SC': ('109', 'Auditoria medica / prof. Cardona', 'vinilo', DOOR_E, 'tema_auditoria'),
              'SE': ('110', 'Radiologia / prof. Valencia', 'tecnico', DOOR_N, ''),
          }, secreta=('S1P', 'Sala de observacion sellada', 'clinico', 'secreto_p1_observacion'),
          oscuridad=0.92, inicio=P(3, 24),
          luces=[(10, 12, 80, 'piloto'), (30, 12, 80, 'piloto'), (50, 12, 80, 'piloto'), (10, 35, 80, 'piloto'),
                 (50, 35, 80, 'piloto'), (7, 24, 80, 'piloto')])
P1['muebles'] = [
    M(11, 2, 3, 2, 'camilla'), M(26, 2, 4, 2, 'mesa'), M(33, 2, 4, 2, 'mesa'), M(26, 6, 4, 2, 'mesa'),
    M(43, 2, 2, 3, 'camilla'), M(47, 2, 2, 3, 'camilla'), M(11, 26, 2, 3, 'camilla'), M(15, 26, 2, 3, 'camilla'),
    M(43, 16, 2, 5, 'servidor'), M(49, 16, 2, 5, 'servidor'), M(44, 26, 4, 2, 'camilla'), M(46, 41, 3, 2, 'mesa'),
]
P1['elementos'] = [
    *escalera('p1', arriba=('rm_p2', 'P2 (escalera de emergencia)'), abajo=('rm_lobby', 'el lobby (escalera de emergencia)'),
              requiere='pase_recepcion'),
    ('p1_ascensor', 'ascensor', *ASCENSOR, 'Llamar al ascensor'),
    ('p1_s3_entrada', 'salida', *P(52, 30), 'Entrar a la sala segura', '', 1, 'rm_p1_s3', 168, 136, ''),
    ('p1_modulo_logica', 'pickup', *P(18, 6), 'Recoger modulo de nucleo LOGICA', 'modulo_logica', 1),
    ('p1_llave_cuarentena', 'pickup', *P(51, 7), 'Recoger llave de cuarentena', 'llave_cuarentena', 1),
    ('p1_pase', 'pickup', *P(19, 31), 'Recoger pase de recepcion', 'pase_recepcion', 1),
    ('p1_llave_bloque', 'pickup', *P(18, 21), 'Recoger llave { }', 'llave_bloque', 1),
    ('p1_kit', 'pickup', *P(16, 43), 'Recoger kit de puenteo', 'kit_puenteo', 1),
    ('prof_morozco', 'nota', *P(20, 17), 'Leer la nota del profesor M. Orozco'),
    ('prof_duque', 'nota', *P(52, 21), 'Leer la nota del profesor Duque'),
    ('prof_cardona', 'nota', *P(38, 43), 'Leer la nota del profesor Cardona'),
    ('prof_valencia', 'nota', *P(55, 43), 'Leer la nota de la profesora Valencia'),
    ('p2_paciente_cero', 'nota', *P(52, 39), 'Mirar la radiografia del paciente cero'),
    ('p1_cuarentena_escondite', 'escondite', *P(11, 31), 'Ocultarse bajo una camilla'),
    ('secreto_p1_observacion', 'pared_secreta', *P(53, 5), 'Examinar el cristal ahumado', '', 1, '', 0, 0, 'leida_p2_paciente_cero'),
    ('p1_expediente', 'secreto', *P(56, 5), 'Inspeccionar recuerdo oculto'),
    ('momo_03', 'pickup', *P(39, 27), 'Recoger figura Momo', 'momo', 1),
]
P1['enemigos'] = [('p1_virologia_1', *P(28, 4), *P(36, 8)), ('p1_virologia_2', *P(34, 7), *P(25, 3)),
                  ('p1_enfermeria', *P(45, 7), *P(51, 3)), ('p1_cuarentena_1', *P(13, 30), *P(19, 27)),
                  ('p1_cuarentena_2', *P(17, 28), *P(12, 31)), ('p1_plaza', *P(30, 26), *P(35, 31)),
                  ('p1_pn', *P(40, 12), *P(12, 12))]

# ---------------------------------------------------------------------------------------------------------------
LOBBY = piso('rm_lobby', 'LOBBY / PLANTA BAJA', 'L',
             'Amplio y abierto, lleno de lentos: hay que cruzarlo sin correr.', (222, 214, 198), {
                 'NO': ('L01', 'Comedor', 'baldosa', DOOR_N, ''),
                 'NC': ('L02', 'Recepcion y control de acceso', 'marmol', DOOR_N, ''),
                 'NE': ('L03', 'Vigilancia / CCTV', 'seguridad', DOOR_K, 'llave_vigilancia'),
                 'MO1': ('L04', 'Biblioteca tecnica / prof. Villegas', 'madera', DOOR_K, 'llave_punto_coma'),
                 'MO2': ('L05', 'Guardarropa', 'moqueta_gris', DOOR_N, ''),
                 'ME1': ('L06', 'Sala de exposicion', 'marmol', DOOR_E, ''),
                 'ME2': ('L07', 'Sala de prensa / prof. Palacios', 'moqueta_azul', DOOR_N, ''),
                 'SO': ('L08', 'Banos', 'baldosa', DOOR_N, ''),
                 'SC': ('L09', 'Entrada principal (cerrada por la cuarentena)', 'marmol', DOOR_N, ''),
                 'SE': ('L10', 'Cafeteria', 'baldosa', DOOR_N, ''),
             }, secreta=('SPR', 'Sala de profesores', 'madera', 'secreto_lobby_profesores'),
             oscuridad=0.86, inicio=P(3, 24), abiertas=['L09'])
LOBBY['muebles'] = [
    M(29, 23, 6, 5, 'monumento'), M(11, 2, 8, 2, 'comedor'), M(11, 6, 8, 2, 'comedor'), M(26, 5, 12, 2, 'mostrador'),
    M(43, 2, 8, 1, 'cctv'), M(11, 16, 1, 6, 'archivo'), M(14, 16, 1, 6, 'archivo'), M(11, 27, 1, 5, 'taquillas'),
    M(44, 17, 2, 2, 'expositor'), M(49, 17, 2, 2, 'expositor'), M(44, 27, 8, 1, 'banco_vest'),
    M(23, 44, 18, 1, 'cristalera', False), M(46, 40, 3, 2, 'mesa'), M(51, 40, 3, 2, 'mesa'),
]
LOBBY['elementos'] = [
    *escalera('lobby', arriba=('rm_p1', 'P1 (escalera de emergencia)')),
    ('lobby_monumento', 'monumento', *P(32, 29), 'Examinar El Primer Compilador'),
    ('lobby_mantenimiento', 'salida', *P(32, 22), 'Bajar por el acceso de mantenimiento', '', 1, 'rm_parqueadero',
     *P(15, 6), 'monumento_activado'),
    ('lobby_llave_punto_coma', 'pickup', *P(37, 3), 'Recoger llave ;', 'llave_punto_coma', 1),
    ('lobby_magnum', 'pickup', *P(52, 20), 'Recoger Magnum', 'magnum', 1),
    ('prof_villegas', 'nota', *P(20, 21), 'Leer la nota de la profesora Villegas'),
    ('prof_palacios', 'nota', *P(52, 31), 'Leer la nota del profesor Palacios'),
    ('lobby_guardarropa', 'escondite', *P(20, 29), 'Ocultarse entre los abrigos'),
    ('secreto_lobby_profesores', 'pared_secreta', *P(53, 5), 'Examinar la vitrina de los profesores', '', 1, '', 0, 0,
     'notas_profesores'),
    ('lobby_libro_profesores', 'pickup', *P(56, 4), 'Recoger el Compendio de los profesores', 'libro_hackeos', 1),
    ('lobby_expediente', 'secreto', *P(56, 7), 'Inspeccionar recuerdo oculto'),
    ('momo_04', 'pickup', *P(16, 30), 'Recoger figura Momo', 'momo', 1),
]
LOBBY['enemigos'] = [('lobby_comedor_1', *P(13, 5), *P(19, 8)), ('lobby_comedor_2', *P(18, 3), *P(12, 8)),
                     ('lobby_plaza_1', *P(25, 20), *P(38, 20)), ('lobby_plaza_2', *P(38, 31), *P(25, 31)),
                     ('lobby_ps', *P(10, 35), *P(54, 35)), ('lobby_pn', *P(54, 12), *P(10, 12)),
                     ('lobby_entrada', *P(28, 41), *P(36, 41))]

# ---------------------------------------------------------------------------------------------------------------
PARQUEADERO = piso('rm_parqueadero', 'PARQUEADERO / SOTANO', 'S1',
                   'Oscuridad total y Leo. Tu carro esta en la plaza 17.', (186, 186, 180), {
                       'NO': ('P01', 'Cuarto de maquinas', 'tecnico', DOOR_N, ''),
                       'NC': ('P02', 'Rampa vehicular (cerrada por la cuarentena)', 'asfalto', DOOR_K, 'atrancada'),
                       'NE': ('P03', 'Garita', 'seguridad', DOOR_N, ''),
                   }, secreta=('S0P', 'Garaje privado del director', 'asfalto', 'secreto_parq_garaje'),
                   extra_zonas=[('PKO', 'Parqueadero oeste', (9, 14, 14, 20), 'asfalto', ''),
                                ('PKE', 'Parqueadero este (plaza 17)', (41, 14, 14, 20), 'asfalto', ''),
                                ('PKS', 'Parqueadero sur', (6, 37, 52, 8), 'asfalto', '')],
                   oscuridad=0.95, bajo_tierra=True, inicio=P(15, 6))
PARQUEADERO['muebles'] = [
    M(11, 16, 3, 5, 'auto'), M(16, 16, 3, 5, 'auto'), M(11, 26, 3, 5, 'auto'), M(45, 16, 3, 5, 'auto'),
    M(50, 26, 3, 5, 'auto'), M(10, 39, 5, 3, 'auto'), M(22, 39, 5, 3, 'auto'), M(36, 39, 5, 3, 'auto'),
    M(26, 2, 12, 1, 'barandilla'), M(43, 3, 6, 2, 'mesa'),
]
PARQUEADERO['elementos'] = [
    ('parq_subir', 'salida', *P(13, 3), 'Subir al lobby por el acceso de mantenimiento', '', 1, 'rm_lobby', *P(32, 21), ''),
    ('parq_s4_entrada', 'salida', *P(48, 7), 'Entrar a la garita (sala segura)', '', 1, 'rm_parqueadero_s4', 168, 136, ''),
    ('park_leo', 'encuentro', *P(15, 24), 'Llamar a Leo'),
    ('park_auto', 'auto', *P(51, 22), 'Subir al carro / Plaza 17'),
    ('secreto_parq_garaje', 'pared_secreta', *P(53, 5), 'Examinar la persiana metalica', '', 1, '', 0, 0, 'leida_p5_director'),
    ('parq_expediente', 'secreto', *P(56, 5), 'Inspeccionar recuerdo oculto'),
    ('momo_05', 'pickup', *P(56, 8), 'Recoger figura Momo', 'momo', 1),
]
PARQUEADERO['enemigos'] = [('parq_1', *P(30, 40), *P(50, 41)), ('parq_2', *P(45, 30), *P(45, 17)),
                           ('parq_3', *P(20, 35), *P(40, 35))]

NIVELES = [P3, P2, P1, LOBBY, PARQUEADERO]
