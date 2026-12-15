"""v1.1: decoración sala por sala para la entrega (lista en docs/DECORACION_v1_1.md).

Cada sala recibe muebles según su función, colocados a mano en baldosas (16 px). Se añaden DESPUÉS del
amueblado propio de cada nivel (tools/mapas/p5.py, p4.py...), sin tocar lo que ya había.

Reglas que comprueba tools/revisar_decorado.py (y, en lo esencial, tools/test_mapa_v2.py):
- solo sobre suelo de la sala, nunca sobre muros, puertas ni otros muebles;
- una baldosa de margen alrededor de notas, objetos, escondites, salidas y enemigos;
- la entrada de cada puerta libre (dos baldosas hacia dentro);
- nada en la ruta de los infectados de la noche ni en la arena de Leo;
- el Piso 1 es una oficina de software: sin tejido ni material de laboratorio biológico.

Formato de cada pieza:
    ('ref_nombre', x, y)            objeto adaptado: huella y solidez de tools/adaptar_referencias.py
    ('tipo', x, y, w, h)            mueble modular (mesa, archivo, cctv, servidor, cajas, estante...)
"""
from .plantilla import M

T = 16

# Huella (ancho, alto) y solidez de los objetos adaptados (copiada de tools/adaptar_referencias.py:OBJ).
REF = {
    'contenedor_verde': (2, 1, 1), 'contenedor_azul': (2, 1, 1), 'contenedor_lleno': (2, 1, 1), 'cubo_metal': (1, 1, 1),
    'cubo_lleno': (1, 1, 1), 'bolsa_negra': (1, 1, 0), 'bolsa_rota': (1, 1, 0), 'montana_basura': (2, 1, 0),
    'cajas_rotas': (2, 1, 1), 'escombros': (2, 1, 0), 'botellas': (1, 1, 0), 'neumatico': (1, 1, 0), 'palet': (2, 1, 0),
    'caja_plastico': (1, 1, 1), 'caja_madera': (1, 1, 1), 'caja_carton': (1, 1, 1), 'sillon_roto': (1, 1, 1),
    'carrito': (1, 1, 1), 'cono': (1, 1, 0), 'barrera': (2, 1, 1), 'barrera_hormigon': (2, 1, 1), 'barril_oxido': (1, 1, 1),
    'barril_azul': (1, 1, 1), 'expendedora_cola': (1, 1, 1), 'expendedora_verde': (1, 1, 1),
    'expendedora_snacks': (1, 1, 1), 'botiquin_mural': (1, 1, 1), 'fuente_agua': (1, 1, 1), 'expendedora_cafe': (1, 1, 1),
    'extintor': (1, 1, 0), 'lampara': (1, 1, 0), 'planta': (1, 1, 1), 'planta_peq': (1, 1, 1), 'ordenador': (2, 1, 1),
    'impresora': (1, 1, 1), 'acuario': (2, 1, 1), 'silla_madera': (1, 1, 0), 'silla_azul': (1, 1, 0), 'mesita': (1, 1, 1),
    'mesilla_roja': (1, 1, 1), 'sofa_verde': (3, 1, 1), 'sillon_verde': (1, 1, 1), 'sofa_verde2': (2, 1, 1),
    'mesa_cristal': (2, 1, 1), 'cama': (2, 3, 1), 'armario': (1, 1, 1), 'armario_doble': (2, 1, 1), 'librero': (1, 1, 1),
    'cama_doble': (3, 2, 1), 'mesa_madera': (2, 1, 1), 'mesa_mantel': (2, 1, 1), 'mesa_grande': (2, 2, 1),
    'mesa_cajones': (2, 2, 1), 'escritorio_tv': (2, 1, 1), 'estante_pared': (2, 1, 1), 'monitor_viejo': (1, 1, 1),
    'altavoz': (1, 1, 1), 'pecera': (1, 1, 1), 'caja_fuerte_peq': (1, 1, 1), 'botiquin': (1, 1, 0), 'lavabo': (1, 1, 1),
    'nevera': (1, 1, 1), 'banera': (3, 1, 1), 'nevera_grande': (1, 1, 1), 'escoba': (1, 1, 0), 'buzon': (1, 1, 1),
    'lavadora': (1, 1, 1), 'calefactor': (1, 1, 1), 'inodoro': (1, 1, 1), 'estante_libros': (1, 1, 1),
    'caja_grande': (1, 1, 1), 'nevera_plata': (1, 1, 1), 'microondas': (1, 1, 1), 'cafetera2': (1, 1, 1),
    'mochila': (1, 1, 0), 'trofeo': (1, 1, 0), 'monitor_grande': (2, 1, 1), 'computador': (2, 1, 1),
    'maquina_escribir': (1, 1, 0), 'fax': (1, 1, 1), 'telefono': (1, 1, 0), 'ventilador': (1, 1, 1), 'papelera': (1, 1, 0),
    'libros': (1, 1, 0), 'silla_espalda': (1, 1, 0), 'sillon_negro': (1, 1, 1), 'silla_giratoria': (1, 1, 0),
    'silla_giratoria2': (1, 1, 0), 'silla_lado': (1, 1, 0), 'sofa_cuero_v': (2, 3, 1), 'sofa_cuero': (3, 1, 1),
    'sofa_cuero2': (3, 1, 1), 'lavadora2': (1, 1, 1), 'inodoro2': (1, 1, 1), 'urinario': (1, 1, 1), 'mesa_vidrio': (2, 2, 1),
    'lavabo2': (1, 1, 1), 'arcade': (1, 1, 1), 'maquina2': (1, 1, 1), 'maquina3': (1, 1, 1), 'cama_mantas': (2, 3, 1),
    'cama_deshecha': (2, 3, 1), 'tubo_vidrio2': (1, 1, 1), 'taquillas': (2, 1, 1),
}

# Salas de oficina comunes a los tres pisos (cuarto de seguridad junto a la escalera de servicio).
_SEG = [('cctv', 47, 27, 6, 1), ('ref_silla_giratoria', 49, 28), ('ref_taquillas', 46, 34), ('archivo', 51, 34, 2, 1)]
_SEGURA = [('ref_planta', 1, 1), ('ref_nevera', 18, 1), ('ref_lampara', 1, 8), ('ref_papelera', 7, 5)]

# room -> zona -> piezas
SALAS = {
    'rm_piso3': {
        # Oficina de Alan: tranquila (sin sangre), su sofá y una planta; el escritorio y los cajones ya están.
        'OFA': [('ref_sofa_cuero', 14, 11), ('ref_lampara', 17, 11), ('ref_planta', 18, 9)],
        # Leo: escritorio con su silla, su cafetera y la nevera pequeña; rincón con sofá.
        'OFB': [('mesa', 11, 14, 4, 1), ('ref_silla_giratoria', 12, 15), ('ref_cafetera2', 17, 13), ('ref_nevera', 18, 13),
                ('ref_sofa_verde2', 10, 16), ('ref_mesita', 10, 17), ('ref_papelera', 15, 15)],
        'OFC': [('archivo', 15, 27, 4, 1), ('ref_estante_libros', 14, 34), ('ref_caja_carton', 18, 33),
                ('ref_caja_grande', 18, 34)],
        'OFD': _SEG,
        'PRE': [('ref_sillon_negro', 51, 4), ('mesa', 50, 5, 4, 1), ('ref_mesa_cristal', 48, 10), ('ref_sillon_negro', 51, 10),
                ('ref_sofa_cuero', 48, 12), ('ref_planta', 46, 13), ('ref_estante_libros', 59, 9), ('ref_librero', 59, 10),
                ('ref_acuario', 57, 13), ('ref_planta', 59, 13)],
        'DES': [('ref_silla_giratoria', 51, 15), ('mesa', 50, 16, 3, 1), ('ref_sofa_cuero2', 57, 15), ('ref_mesita', 57, 17),
                ('ref_planta', 46, 15), ('archivo', 46, 21, 2, 1)],
        'JUN': [('reunion', 28, 6, 8, 2), ('ref_silla_espalda', 29, 5), ('ref_silla_espalda', 31, 5), ('ref_silla_espalda', 33, 5),
                ('ref_silla_giratoria', 29, 8), ('ref_silla_giratoria', 31, 8),
                ('ref_silla_giratoria', 33, 8), ('ref_silla_giratoria', 35, 8), ('ref_estante_pared', 25, 2),
                ('ref_planta', 24, 2), ('ref_planta', 40, 2), ('ref_fuente_agua', 40, 4)],
        'PLZ': [('ref_papelera', 25, 33), ('ref_papelera', 39, 33)],
        'TER': [('ref_silla_madera', 23, 43), ('ref_silla_madera', 27, 43), ('ref_silla_madera', 37, 43),
                ('ref_silla_madera', 41, 43)],
        'BAH': [('ref_urinario', 15, 39), ('ref_urinario', 16, 39), ('ref_urinario', 17, 39), ('ref_papelera', 18, 44)],
        'BAM': [('ref_papelera', 46, 39), ('ref_escoba', 48, 39)],
        'TE': [('ref_expendedora_cafe', 59, 27), ('ref_expendedora_snacks', 59, 28)],
        'TO_N': [('ref_planta', 8, 5)],
    },
    'rm_piso3_segura': {'518': [('ref_planta', 1, 1), ('ref_nevera', 18, 1), ('ref_lampara', 1, 8), ('ref_papelera', 7, 5)]},
    'rm_direccion': {
        'ARP': [('ref_caja_carton', 8, 1)],
        'DES': [('ref_planta', 37, 21), ('ref_planta', 37, 2)],
    },
    'rm_piso2': {
        'NOC': [('ref_silla_giratoria', 4, 7), ('ref_silla_giratoria', 4, 11), ('servidor', 8, 11, 1, 2)],
        'CEL': [('cajas', 17, 4, 2, 1), ('ref_extintor', 13, 8), ('ref_caja_madera', 18, 7)],
        'SYS': [('ref_estante_libros', 18, 13), ('ref_planta_peq', 18, 14), ('ref_papelera', 13, 14)],
        'UPS': [('servidor', 15, 21, 4, 1), ('ref_extintor', 13, 16), ('ref_barril_azul', 18, 16)],
        'DEP': [('ref_caja_carton', 20, 4), ('ref_caja_plastico', 20, 5), ('ref_cubo_metal', 20, 6)],
        'ARN': [('archivo', 32, 7, 1, 3), ('ref_caja_carton', 24, 2), ('ref_estante_libros', 24, 12)],
        'TEL': [('ref_ventilador', 34, 2), ('servidor', 40, 2, 1, 4), ('ref_caja_plastico', 34, 12), ('ref_extintor', 40, 12)],
        'RES': [('ref_ordenador', 52, 4), ('ref_ventilador', 59, 13)],
        'ALM': [('cajas', 46, 21, 3, 1), ('ref_palet', 58, 15), ('ref_caja_madera', 58, 21), ('ref_barril_oxido', 59, 21)],
        'TAL': [('estante', 18, 27, 1, 3), ('ref_neumatico', 10, 27), ('ref_barril_oxido', 10, 28), ('ref_caja_madera', 14, 34)],
        'LSO': [('mesa', 8, 40, 3, 1), ('mesa', 15, 40, 4, 1), ('ref_silla_giratoria', 9, 41), ('ref_silla_giratoria', 16, 41),
                ('mesa', 12, 43, 3, 1)],
        'CIN': [('ref_caja_plastico', 31, 39), ('ref_caja_plastico', 31, 40)],
        'DEQ': [('ref_caja_carton', 33, 39), ('ref_caja_plastico', 33, 40), ('ref_cajas_rotas', 41, 47),
                ('ref_monitor_viejo', 44, 47)],
        'PRO': [('mesa', 47, 41, 4, 1), ('ref_silla_giratoria', 48, 42), ('mesa', 54, 40, 3, 1),
                ('ref_silla_giratoria', 55, 41), ('ref_planta', 46, 39), ('ref_estante_libros', 57, 39),
                ('ref_sofa_verde', 47, 44)],
        'SEG': _SEG,
        'TE': [('ref_expendedora_cola', 59, 27)],
    },
    'rm_piso2_segura': {'418': _SEGURA},
    'rm_piso1': {
        'OPS': [('ref_silla_giratoria', 6, 7), ('ref_silla_giratoria', 14, 7), ('ref_silla_giratoria', 6, 10),
                ('ref_silla_giratoria', 12, 10), ('ref_silla_giratoria', 12, 13), ('ref_impresora', 16, 4),
                ('ref_fuente_agua', 17, 4)],
        'MAT': [('ref_caja_carton', 20, 10), ('ref_caja_plastico', 20, 9)],
        'C1': [('ref_silla_giratoria', 25, 3)],
        'C2': [('ref_silla_giratoria', 29, 3)],
        'C4': [('ref_silla_giratoria', 37, 3)],
        'AUD': [('ref_altavoz', 43, 4)],
        'DEM': [('ref_silla_espalda', 14, 18), ('ref_silla_espalda', 16, 18), ('ref_silla_espalda', 15, 20)],
        'COC': [('ref_cafetera2', 48, 15), ('ref_microondas', 50, 15), ('ref_nevera_plata', 52, 15),
                ('ref_expendedora_snacks', 58, 15), ('ref_expendedora_cola', 59, 15), ('ref_silla_madera', 47, 20),
                ('ref_silla_madera', 47, 21), ('ref_silla_madera', 56, 20), ('ref_silla_madera', 56, 21),
                ('ref_silla_madera', 49, 22), ('ref_planta', 59, 17)],
        'QA': [('ref_silla_giratoria', 12, 29), ('ref_silla_giratoria', 16, 33), ('ref_estante_libros', 18, 27)],
        'AYU': [('ref_silla_giratoria', 22, 30), ('ref_silla_giratoria', 28, 30), ('ref_silla_giratoria', 28, 33),
                ('ref_fuente_agua', 31, 27), ('ref_planta', 20, 27)],
        'DSC': [('ref_arcade', 33, 33), ('ref_expendedora_cafe', 44, 28), ('ref_nevera', 33, 28), ('ref_planta', 33, 27)],
        'PRT': [('ref_estante_pared', 7, 39), ('ref_ordenador', 15, 39), ('ref_caja_plastico', 17, 39)],
        'IDL': [('ref_ordenador', 20, 39), ('ref_monitor_viejo', 36, 39), ('ref_computador', 38, 39)],
        'SCR': [('ref_silla_giratoria', 49, 43), ('ref_silla_giratoria', 50, 43), ('ref_planta', 57, 39),
                ('ref_estante_libros', 57, 44)],
        'SEG': _SEG,
        'TE': [('ref_expendedora_cafe', 59, 34)],
    },
    'rm_piso1_segura': {'418': _SEGURA},
    'rm_lobby': {
        'KIO': [('ref_expendedora_snacks', 10, 11), ('ref_libros', 12, 8), ('ref_caja_carton', 15, 11), ('ref_mochila', 13, 11)],
        'SFI': [('ref_silla_giratoria', 13, 15), ('ref_taquillas', 10, 20), ('ref_armario', 18, 21)],
        'SVG': [('ref_mochila', 22, 8), ('ref_lampara', 22, 4)],
        'COM': [('ref_silla_madera', 25, 4), ('ref_silla_madera', 25, 5), ('ref_silla_madera', 30, 4),
                ('ref_silla_madera', 30, 5), ('ref_silla_madera', 31, 4), ('ref_silla_madera', 31, 5),
                ('ref_silla_madera', 36, 4), ('ref_silla_madera', 36, 5), ('ref_silla_madera', 25, 8), ('ref_silla_madera', 36, 8),
                ('ref_nevera_grande', 40, 3), ('ref_cafetera2', 40, 5), ('ref_microondas', 40, 6), ('ref_nevera_plata', 40, 8),
                ('ref_expendedora_cola', 24, 2), ('ref_expendedora_snacks', 25, 2), ('ref_fuente_agua', 33, 2)],
        'AUD': [('ref_altavoz', 42, 4), ('ref_planta', 42, 11)],
        'CLI': [('ref_sillon_negro', 53, 9), ('ref_sillon_negro', 57, 9), ('ref_planta', 52, 4), ('ref_acuario', 54, 4)],
        'COF': [('ref_cafetera2', 47, 15), ('ref_microondas', 49, 15), ('ref_nevera_plata', 51, 15),
                ('ref_silla_madera', 49, 20), ('ref_silla_madera', 55, 20), ('ref_silla_madera', 54, 18)],
        'REC': [('ref_silla_giratoria', 17, 30), ('ref_planta', 10, 27), ('ref_telefono', 18, 28), ('ref_planta', 18, 34)],
        'ATR': [('ref_expendedora_snacks', 43, 46), ('ref_expendedora_cola', 44, 46), ('ref_fuente_agua', 22, 46)],
        'VIG': [('ref_silla_giratoria', 49, 30), ('ref_silla_giratoria', 51, 30), ('ref_taquillas', 46, 34)],
        'GUA': [('ref_taquillas', 13, 44), ('ref_mochila', 12, 42)],
        'EXP': [('ref_planta', 46, 39)],
        'SPR': [('ref_estante_libros', 55, 39), ('ref_estante_libros', 56, 39)],
    },
    'rm_sotano': {
        'PKN': [('ref_contenedor_verde', 56, 4), ('ref_bolsa_negra', 58, 5), ('ref_neumatico', 6, 13), ('ref_barril_oxido', 5, 15)],
        'PKE': [('ref_cono', 58, 21), ('ref_barril_azul', 58, 22)],
        'PKS': [('ref_contenedor_lleno', 5, 34), ('ref_carrito', 58, 30)],
        'BOM': [('ref_barril_azul', 22, 43), ('ref_barril_oxido', 23, 43)],
        'TEC': [('ref_extintor', 26, 37), ('ref_caja_plastico', 34, 43)],
        'GDR': [('ref_neumatico', 46, 38)],
    },
    'rm_sotano_segura': {'S4': [('ref_planta', 1, 1), ('ref_nevera', 18, 1), ('ref_lampara', 1, 8), ('ref_cafetera2', 10, 1)]},
}

# Decoración de pared extra: room -> [(x, fila del muro, nombre)] (fila = la del muro norte de la sala).
PAREDES = {
    'rm_piso3': [(26, 1, 'cuadro'), (37, 1, 'cuadro'), (12, 12, 'cuadro'), (16, 26, 'corcho'), (49, 26, 'reloj'),
                 (57, 3, 'cuadro'), (48, 14, 'cuadro'), (58, 14, 'reloj')],
    'rm_piso2': [(15, 3, 'rejilla'), (36, 1, 'rejilla'), (45, 3, 'rejilla'), (57, 3, 'rejilla'),
                 (14, 26, 'rejilla'), (9, 38, 'pizarra_codigo'), (16, 38, 'pizarra_codigo'), (49, 26, 'reloj'),
                 (55, 38, 'corcho')],
    'rm_piso1': [(10, 16, 'pizarra_codigo'), (13, 26, 'pizarra_codigo'), (30, 26, 'corcho'), (42, 26, 'reloj'),
                 (54, 38, 'corcho'), (48, 14, 'reloj'), (9, 38, 'pizarra_codigo'), (49, 26, 'reloj')],
    'rm_lobby': [(27, 1, 'cuadro'), (34, 1, 'reloj'), (15, 26, 'reloj'), (49, 26, 'reloj')],
}


def muebles(room):
    """Muebles de decoración de la room (tuplas M), en el orden de SALAS."""
    salida = []
    for piezas in SALAS.get(room, {}).values():
        for p in piezas:
            if p[0].startswith('ref_'):
                w, h, s = REF[p[0][4:]]
                salida.append(M(p[1], p[2], w, h, p[0], bool(s)))
            else:
                salida.append(M(p[1], p[2], p[3], p[4], p[0]))
    return salida


def paredes(room):
    return [[x * T, fila * T, nombre] for x, fila, nombre in PAREDES.get(room, [])]
