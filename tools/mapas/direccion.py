"""Despacho privado del director (P5). Arena del jefe opcional Germán Augusto Osorio (0.65).

0.77 (mapa v3): se entra por la puerta doble de la antesala 520 de P5, en la esquina noreste de la planta de
dirección. Ya no hay ascensor privado dentro de otra oficina. Antes era una sala antigua de
640 x 352 con bloques sueltos; ahora usa el mapa v2: suelo, muebles, oscuridad, luces y plano.

Identidad: lujo corporativo en ruinas. Ventanal con la ciudad bajo la lluvia (relámpagos), el escritorio
desde el que el director vigilaba el edificio, el muro de cámaras y su retrato. Cuatro columnas sirven de
cobertura contra su embestida. Al empezar el combate la puerta se bloquea y se enciende la luz de
emergencia.

Compatibilidad: el director nace en (480, 96) y la figura Momo 10 está en (560, 288), como en la sala
antigua; las partidas guardadas conservan esas posiciones.
"""
from .plantilla import M

DIRECCION = {
    'room': 'rm_direccion', 'w': 40, 'h': 24, 'piso': 'P3', 'nombre': 'PISO 3 / DESPACHO PRIVADO DEL DIRECTOR',
    'tinte': (214, 198, 176),   # v1.1 (fase 4): paleta del piso: madera del despacho
    'oscuridad': 0.86, 'segura': False, 'padre': 'rm_piso3', 'marca_padre': (920, 328),
    'inicio': (72, 296),
    'zonas': [
        ('ARP', 'Archivo privado', (1, 1, 8, 7), 'madera', ''),
        ('S10', 'Caja fuerte del director', (1, 9, 8, 4), 'moqueta_roja', 'secreto_dir_caja'),
        ('ANT', 'Recibidor del despacho', (1, 14, 8, 9), 'marmol', ''),
        ('DES', 'Despacho del director', (10, 1, 29, 22), 'moqueta_roja', ''),
    ],
    'bloques': [],
    'vanos': [
        (9, 4, 1, 2),      # archivo privado <-> despacho
        (9, 17, 1, 3),     # recibidor <-> despacho
    ],
    'puertas': [],
    'muros_secretos': [((3, 8, 3, 1), 'secreto_dir_caja')],
    'muebles': [
        # Recibidor: puerta doble de nogal hacia la antesala de P5 (muro oeste)
        M(1, 15, 1, 3, 'puerta_doble', False), M(7, 21, 1, 1, 'planta'), M(1, 21, 1, 1, 'planta'), M(4, 14, 3, 1, 'estante'),
        # Archivo privado: expedientes y caja fuerte forzada
        M(2, 2, 2, 4, 'archivo'), M(6, 2, 2, 4, 'archivo'), M(6, 10, 2, 2, 'cajas'), M(1, 12, 2, 1, 'estante'),
        # Despacho: ventanal, escritorio y sillon, retrato, trofeos, maqueta, biblioteca
        M(11, 1, 27, 1, 'ventanal'),
        M(20, 4, 9, 3, 'escritorio'), M(23, 2, 3, 2, 'sillon'),
        M(10, 6, 1, 4, 'retrato', False),
        M(12, 3, 4, 1, 'estante'), M(13, 10, 3, 3, 'maqueta'),
        M(38, 3, 1, 8, 'estante'), M(38, 13, 1, 6, 'estante'),
        M(30, 2, 5, 2, 'cristales', False),
        M(20, 9, 10, 9, 'alfombra', False),
        # Cuatro columnas: cobertura frente a la embestida
        M(17, 9, 2, 2, 'columna'), M(32, 9, 2, 2, 'columna'), M(17, 16, 2, 2, 'columna'), M(32, 16, 2, 2, 'columna'),
        M(12, 19, 5, 2, 'sofa'),
        # Muro de camaras: el director vigilaba todo el edificio desde aqui
        M(20, 22, 12, 1, 'cctv'),
    ],
    # (clave, tipo, x_px, y_px, etiqueta, item, cantidad, destino, dx, dy, requiere)
    'elementos': [
        ('dir_volver', 'salida', 40, 264, 'Volver al despacho del director (Piso 3)', '', 1, 'rm_piso3', 904, 328, ''),
        ('dir_encuentro', 'director', 392, 200, 'Inspeccionar el despacho del director'),
        ('dir_nota', 'nota', 120, 248, 'Leer memorando de direccion'),   # 0.82: en el recibidor, fuera del radio del jefe
        ('dir_pistola', 'pickup', 56, 120, 'Recoger pistola de escolta', 'pistola', 1),
        ('dir_balas', 'pickup', 72, 104, 'Recoger municion x24', 'balas', 24),
        ('secreto_dir_caja', 'pared_secreta', 104, 120, 'Examinar el panel del archivo', '', 1, '', 0, 0, 'leida_dir_nota'),
        ('dir_contrato', 'nota', 56, 184, 'Leer el contrato del proyecto'),
        ('dir_botiquin_caja', 'pickup', 88, 168, 'Recoger botiquin', 'botiquin', 1),
        ('dir_disco_caja', 'pickup', 56, 168, 'Recoger disco de respaldo', 'disco', 1),
        ('dir_cura', 'pickup', 104, 296, 'Recoger botiquin', 'botiquin', 1),
        ('dir_balas_ak', 'pickup', 584, 120, 'Reclamar reserva AK x60', 'balas_ak', 60),
        # v1.1: la figura Momo 10 la ponía el sistema de las rooms antiguas (tlc_momo_spawn); ahora es del mapa.
        ('momo_10', 'pickup', 560, 288, 'Recoger figura Momo', 'momo', 1),
    ],
    'objetos': [],
    'enemigos': [],
    # (x, y, radio_px, tipo) en baldosas; ver tlc_luz_fuente en scr_tlc_mapa.
    'luces': [
        (24, 7, 72, 'calida'),        # lampara del escritorio
        (25, 21, 96, 'pantalla'),     # muro de camaras
        (24, 2, 230, 'relampago'),    # relampagos tras el ventanal
        (4, 17, 56, 'calida'),        # aplique junto a la puerta
        (24, 12, 260, 'emergencia'),  # luz roja durante el combate
    ],
}

PISOS = [DIRECCION]
