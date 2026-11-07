"""Adapta al estilo de The Last Compiler los objetos de las láminas compradas por el usuario (0.80).

Origen: C:\\Users\\Leonardo\\Desktop\\Objetos (paquetes comprados por el usuario; no se distribuyen con el proyecto).
El usuario pidió NO meterlos tal cual: «cámbiale cosas para que sea a nuestro estilo». Cada objeto pasa por:
  1. recorte y quitado del fondo (distancia al color de fondo de la lámina);
  2. reescalado a nuestra rejilla (16 px por baldosa; el objeto ocupa su huella + 1 baldosa de altura);
  3. paleta reducida (12 colores) y gradación de terror: menos saturación, más oscuro, tinte frío;
  4. contorno oscuro de 1 px y desgaste: suciedad, óxido y, en algunos, salpicaduras de sangre.
Salida (sprites del proyecto, ya adaptados):
  spr_tlc_ref    96 x 64, origen (0, 64): el objeto se apoya en la esquina inferior izquierda de su huella
                 (0.81: lienzo mayor para encimeras, sofás y librerías de hasta 6 x 3 baldosas).
  spr_tlc_auto   48 x 96, origen (0, 96): coches vistos desde arriba para el parqueadero (huella 3 x 5).
Script generado scr_tlc_ref_datos: tlc_ref_frame(tipo), tlc_ref_autos(), tlc_ref_unidades(tipo_de_mueble).
0.81: UNIDADES dice con qué objetos adaptados se dibuja cada tipo de mueble del mapa (escritorios, archivadores,
estanterías, sofás, camas, cocinas, mesas...): el juego rellena la huella del mueble con esas unidades.
Uso: python tools/adaptar_referencias.py [--check]
"""
import colorsys, json, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402

ORIGEN = Path(r'C:\Users\Leonardo\Desktop\Objetos')
OUT = (14, 14, 18)
SANGRE = [(96, 10, 14), (130, 18, 22)]

# (tipo, archivo, caja (x0, y0, x1, y1) en la lámina, huella (ancho, alto en baldosas), sólido, desgaste)
# desgaste: 0 nada, 1 suciedad, 2 suciedad y sangre
OBJ = [
    # Basura y escombros
    ('ref_contenedor_verde', 'b8b287a511f237277958cd871ecf8dab.jpg', (22, 52, 107, 143), (2, 1), True, 1),
    ('ref_contenedor_azul', 'b8b287a511f237277958cd871ecf8dab.jpg', (117, 52, 200, 143), (2, 1), True, 2),
    ('ref_contenedor_lleno', 'b8b287a511f237277958cd871ecf8dab.jpg', (391, 52, 474, 143), (2, 1), True, 1),
    ('ref_cubo_metal', 'b8b287a511f237277958cd871ecf8dab.jpg', (584, 58, 638, 143), (1, 1), True, 1),
    ('ref_cubo_lleno', 'b8b287a511f237277958cd871ecf8dab.jpg', (444, 151, 505, 230), (1, 1), True, 1),
    ('ref_bolsa_negra', 'b8b287a511f237277958cd871ecf8dab.jpg', (22, 151, 100, 233), (1, 1), False, 1),
    ('ref_bolsa_rota', 'b8b287a511f237277958cd871ecf8dab.jpg', (114, 151, 180, 233), (1, 1), False, 2),
    ('ref_montana_basura', 'b8b287a511f237277958cd871ecf8dab.jpg', (8, 240, 116, 325), (2, 1), False, 2),
    ('ref_cajas_rotas', 'b8b287a511f237277958cd871ecf8dab.jpg', (121, 240, 228, 325), (2, 1), True, 1),
    ('ref_escombros', 'b8b287a511f237277958cd871ecf8dab.jpg', (490, 248, 584, 322), (2, 1), False, 1),
    ('ref_botellas', 'b8b287a511f237277958cd871ecf8dab.jpg', (328, 250, 398, 318), (1, 1), False, 1),
    ('ref_neumatico', 'b8b287a511f237277958cd871ecf8dab.jpg', (590, 256, 646, 312), (1, 1), False, 1),
    ('ref_palet', 'b8b287a511f237277958cd871ecf8dab.jpg', (654, 250, 728, 318), (2, 1), False, 1),
    ('ref_caja_plastico', 'b8b287a511f237277958cd871ecf8dab.jpg', (14, 340, 80, 408), (1, 1), True, 1),
    ('ref_caja_madera', 'b8b287a511f237277958cd871ecf8dab.jpg', (96, 340, 166, 408), (1, 1), True, 1),
    ('ref_caja_carton', 'b8b287a511f237277958cd871ecf8dab.jpg', (180, 340, 250, 408), (1, 1), True, 1),
    ('ref_sillon_roto', 'b8b287a511f237277958cd871ecf8dab.jpg', (14, 628, 106, 708), (1, 1), True, 2),
    ('ref_carrito', 'b8b287a511f237277958cd871ecf8dab.jpg', (114, 630, 210, 712), (1, 1), True, 1),
    ('ref_cono', 'b8b287a511f237277958cd871ecf8dab.jpg', (314, 636, 370, 708), (1, 1), False, 1),
    ('ref_barrera', 'b8b287a511f237277958cd871ecf8dab.jpg', (382, 640, 464, 710), (2, 1), True, 1),
    ('ref_barrera_hormigon', 'b8b287a511f237277958cd871ecf8dab.jpg', (474, 630, 566, 710), (2, 1), True, 1),
    ('ref_barril_oxido', 'b8b287a511f237277958cd871ecf8dab.jpg', (576, 626, 638, 714), (1, 1), True, 1),
    ('ref_barril_azul', 'b8b287a511f237277958cd871ecf8dab.jpg', (650, 626, 712, 714), (1, 1), True, 2),
    # Máquinas expendedoras (las pequeñas de la fila superior)
    ('ref_expendedora_cola', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (211, 81, 278, 194), (1, 1), True, 1),
    ('ref_expendedora_verde', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (334, 81, 402, 194), (1, 1), True, 1),
    ('ref_expendedora_snacks', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (437, 76, 517, 194), (1, 1), True, 2),
    ('ref_botiquin_mural', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (526, 70, 628, 194), (1, 1), True, 1),
    ('ref_fuente_agua', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (653, 88, 696, 194), (1, 1), True, 0),
    ('ref_expendedora_cafe', '14ad71415c15755c6ca9a2c06011bdb4.jpg', (726, 71, 808, 194), (1, 1), True, 1),
    # Casa y oficina
    ('ref_extintor', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (345, 28, 377, 96), (1, 1), False, 1),
    ('ref_lampara', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (385, 28, 420, 102), (1, 1), False, 0),
    ('ref_planta', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (586, 88, 626, 141), (1, 1), True, 0),
    ('ref_planta_peq', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (590, 28, 626, 66), (1, 1), True, 0),
    ('ref_ordenador', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (595, 334, 657, 382), (2, 1), True, 0),
    ('ref_impresora', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (546, 344, 586, 386), (1, 1), True, 1),
    ('ref_acuario', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (590, 396, 662, 456), (2, 1), True, 1),
    # 0.81: hogar y oficina (lámina de objetos de casa)
    ('ref_silla_madera', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (185, 24, 213, 63), (1, 1), False, 1),
    ('ref_silla_azul', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (102, 24, 136, 62), (1, 1), False, 1),
    ('ref_mesita', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (59, 24, 97, 64), (1, 1), True, 1),
    ('ref_mesilla_roja', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (265, 35, 289, 61), (1, 1), True, 1),
    ('ref_sofa_verde', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (58, 106, 141, 148), (3, 1), True, 2),
    ('ref_sillon_verde', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (142, 107, 178, 148), (1, 1), True, 1),
    ('ref_sofa_verde2', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (142, 190, 221, 228), (2, 1), True, 1),
    ('ref_mesa_cristal', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (232, 110, 289, 144), (2, 1), True, 1),
    ('ref_cama', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (58, 232, 99, 299), (2, 3), True, 2),
    ('ref_armario', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (180, 230, 221, 301), (1, 1), True, 1),
    ('ref_armario_doble', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (225, 230, 298, 301), (2, 1), True, 1),
    ('ref_librero', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (302, 230, 343, 301), (1, 1), True, 1),
    ('ref_cama_doble', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (58, 310, 139, 384), (3, 2), True, 2),
    ('ref_mesa_madera', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (465, 152, 545, 188), (2, 1), True, 1),
    ('ref_mesa_mantel', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (465, 192, 545, 228), (2, 1), True, 2),
    ('ref_mesa_grande', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (587, 235, 665, 310), (2, 2), True, 1),
    ('ref_mesa_cajones', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (505, 240, 585, 310), (2, 2), True, 1),
    ('ref_escritorio_tv', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (430, 36, 498, 90), (2, 1), True, 1),
    ('ref_estante_pared', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (627, 35, 708, 60), (2, 1), True, 1),
    ('ref_monitor_viejo', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (552, 310, 580, 338), (1, 1), True, 1),
    ('ref_altavoz', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (512, 310, 540, 338), (1, 1), True, 1),
    ('ref_pecera', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (507, 352, 545, 388), (1, 1), True, 0),
    ('ref_caja_fuerte_peq', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (385, 227, 420, 270), (1, 1), True, 1),
    ('ref_botiquin', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (387, 437, 418, 468), (1, 1), False, 1),
    ('ref_lavabo', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (425, 432, 463, 505), (1, 1), True, 2),
    ('ref_nevera', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (387, 472, 420, 512), (1, 1), True, 1),
    ('ref_banera', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (505, 512, 585, 553), (3, 1), True, 2),
    ('ref_nevera_grande', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (587, 472, 625, 553), (1, 1), True, 1),
    ('ref_escoba', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (632, 495, 660, 543), (1, 1), False, 1),
    ('ref_buzon', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (677, 487, 700, 545), (1, 1), True, 1),
    ('ref_lavadora', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (425, 525, 463, 583), (1, 1), True, 1),
    ('ref_calefactor', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (385, 530, 420, 583), (1, 1), True, 1),
    ('ref_inodoro', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (467, 522, 503, 583), (1, 1), True, 2),
    ('ref_estante_libros', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (465, 637, 503, 670), (1, 1), True, 1),
    ('ref_caja_grande', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (667, 400, 708, 463), (1, 1), True, 1),
    ('ref_nevera_plata', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (262, 472, 300, 543), (1, 1), True, 1),
    ('ref_microondas', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (302, 500, 340, 540), (1, 1), True, 1),
    ('ref_cafetera2', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (345, 480, 380, 540), (1, 1), True, 1),
    ('ref_mochila', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (225, 430, 250, 468), (1, 1), False, 2),
    ('ref_trofeo', '7865bfb31c9a99b8c9b43df791049fd0.jpg', (345, 272, 375, 303), (1, 1), False, 0),
    # 0.81: oficina en escala de grises (lámina de interiores oscuros)
    ('ref_monitor_grande', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (422, 12, 470, 45), (2, 1), True, 1),
    ('ref_computador', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (476, 12, 525, 45), (2, 1), True, 1),
    ('ref_maquina_escribir', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (536, 12, 565, 45), (1, 1), False, 1),
    ('ref_fax', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (580, 15, 620, 45), (1, 1), True, 1),
    ('ref_telefono', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (642, 12, 665, 40), (1, 1), False, 1),
    ('ref_ventilador', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (582, 67, 625, 115), (1, 1), True, 1),
    ('ref_papelera', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (691, 75, 724, 113), (1, 1), False, 1),
    ('ref_libros', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (742, 62, 778, 85), (1, 1), False, 1),
    ('ref_silla_espalda', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (430, 120, 463, 165), (1, 1), False, 1),
    ('ref_sillon_negro', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (482, 120, 515, 165), (1, 1), True, 1),
    ('ref_silla_giratoria', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (430, 167, 463, 220), (1, 1), False, 1),
    ('ref_silla_giratoria2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (482, 167, 515, 220), (1, 1), False, 2),
    ('ref_silla_lado', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (535, 167, 565, 220), (1, 1), False, 1),
    ('ref_sofa_cuero_v', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (632, 120, 680, 220), (2, 3), True, 1),
    ('ref_sofa_cuero', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (732, 116, 839, 168), (3, 1), True, 1),
    ('ref_sofa_cuero2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (732, 172, 839, 220), (3, 1), True, 2),
    ('ref_lavadora2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (422, 235, 473, 315), (1, 1), True, 1),
    ('ref_inodoro2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (481, 230, 518, 305), (1, 1), True, 2),
    ('ref_urinario', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (534, 220, 570, 300), (1, 1), True, 1),
    ('ref_mesa_vidrio', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (580, 225, 626, 273), (2, 2), True, 1),
    ('ref_lavabo2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (582, 277, 623, 320), (1, 1), True, 1),
    ('ref_arcade', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (630, 542, 680, 637), (1, 1), True, 1),
    ('ref_maquina2', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (687, 542, 732, 637), (1, 1), True, 1),
    ('ref_maquina3', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (737, 542, 782, 637), (1, 1), True, 2),
    ('ref_cama_mantas', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (422, 637, 472, 742), (2, 3), True, 2),
    ('ref_cama_deshecha', '49e5646f3308a70af1b2227ccd01c4d4.jpg', (472, 637, 525, 742), (2, 3), True, 2),
    # 0.81: laboratorio
    ('ref_tubo_vidrio2', '0071d589a1a4553491d0d7a17e771a22.jpg', (225, 195, 258, 256), (1, 1), True, 2),
    ('ref_taquillas', '0071d589a1a4553491d0d7a17e771a22.jpg', (255, 450, 320, 510), (2, 1), True, 1),
]
# Coches vistos desde arriba (fila inferior de la lámina): (archivo, caja)
AUTOS = [
    ('5e75a66e12fea9bfe98309c1579007b3.jpg', (126, 849, 170, 929)), ('5e75a66e12fea9bfe98309c1579007b3.jpg', (204, 849, 250, 931)),
    ('5e75a66e12fea9bfe98309c1579007b3.jpg', (281, 849, 328, 929)), ('5e75a66e12fea9bfe98309c1579007b3.jpg', (355, 849, 405, 929)),
    ('5e75a66e12fea9bfe98309c1579007b3.jpg', (435, 849, 483, 929)), ('5e75a66e12fea9bfe98309c1579007b3.jpg', (505, 849, 549, 917)),
    ('5e75a66e12fea9bfe98309c1579007b3.jpg', (758, 849, 805, 931)),
]


def fondo(a):
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    vals, cnt = np.unique(borde // 8, axis=0, return_counts=True)
    return vals[cnt.argmax()] * 8 + 4


def recortar(archivo, caja):
    im = Image.open(ORIGEN / archivo).convert('RGB')
    a = np.asarray(im).astype(int)
    bg = fondo(a)
    c = a[caja[1]:caja[3], caja[0]:caja[2]]
    mascara = np.abs(c - bg).sum(axis=2) > 60
    mascara = ndimage.binary_opening(mascara, iterations=1)
    mascara = ndimage.binary_fill_holes(mascara)
    lab, n = ndimage.label(mascara)
    if n > 1:   # quedarse con lo grande (fuera restos de otras piezas y flechas)
        tam = ndimage.sum(mascara, lab, range(1, n + 1))
        mascara = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t >= 0.08 * tam.max()])
    rgba = np.dstack([c.astype(np.uint8), (mascara * 255).astype(np.uint8)])
    img = Image.fromarray(rgba, 'RGBA')
    return img.crop(img.getbbox())


def graduar(c):
    """Gradación de terror: menos saturación, más oscuro y un tinte frío."""
    r, g, b = [v / 255 for v in c]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    s *= 0.62
    v = v * 0.78 + 0.02
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    r, g, b = r * 0.86 + 0.02, g * 0.97 + 0.05, b * 0.93 + 0.05   # 0.86: tinte verde azulado (antes azul)
    return tuple(int(max(0, min(1, x)) * 255) for x in (r, g, b))


def estilo(img, ancho, alto, desgaste, semilla):
    """Reescala a (ancho, alto) como máximo, reduce paleta, gradúa, contorno y desgaste."""
    esc = min(ancho / img.width, alto / img.height)
    w, h = max(1, round(img.width * esc)), max(1, round(img.height * esc))
    a = img.split()[3].resize((w, h), Image.LANCZOS)
    rgb = img.convert('RGB').resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1, percent=60, threshold=2))
    q = rgb.quantize(colors=12, method=Image.MEDIANCUT).convert('RGB')
    sal = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0))
    px = sal.load()
    qa, aa = q.load(), a.load()
    for y in range(h):
        for x in range(w):
            if aa[x, y] >= 110:
                px[x + 1, y + 1] = graduar(qa[x, y]) + (255,)
    # Contorno oscuro de 1 px
    arr = np.array(sal)
    op = arr[:, :, 3] > 0
    borde = np.zeros_like(op)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        borde |= np.roll(np.roll(op, dy, 0), dx, 1)
    arr[borde & ~op] = OUT + (255,)
    sal = Image.fromarray(arr).copy()
    # Desgaste: suciedad (píxeles oscurecidos) y sangre
    R = random.Random(semilla)
    px = sal.load()
    opacos = [(x, y) for y in range(sal.height) for x in range(sal.width) if px[x, y][3] and px[x, y][:3] != OUT]
    if desgaste >= 1:
        for x, y in R.sample(opacos, max(1, len(opacos) // 18)):
            c = px[x, y]
            px[x, y] = (int(c[0] * 0.7), int(c[1] * 0.68), int(c[2] * 0.66), 255)
    if desgaste >= 2 and opacos:
        cx, cy = R.choice(opacos)
        for _ in range(R.randint(4, 9)):
            x, y = cx + R.randint(-2, 2), cy + R.randint(-2, 3)
            if 0 <= x < sal.width and 0 <= y < sal.height and px[x, y][3]:
                px[x, y] = R.choice(SANGRE) + (255,)
    return sal


def lienzo(objeto, huella, canvas):
    """Pega el objeto apoyado en la esquina inferior izquierda de su huella dentro del lienzo."""
    cw, ch = canvas
    L = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    w = huella[0] * 16
    x = (w - objeto.width) // 2
    L.alpha_composite(objeto, (max(0, x), ch - objeto.height))
    return L


def todo():
    objs, autos = [], []
    for tipo, archivo, caja, huella, _s, desgaste in OBJ:
        img = recortar(archivo, caja)
        o = estilo(img, huella[0] * 16 - 2, (huella[1] + 1) * 16 - 2, desgaste, tipo)
        objs.append(lienzo(o, huella, (96, 64)))
    for k, (archivo, caja) in enumerate(AUTOS):
        img = recortar(archivo, caja)
        o = estilo(img, 46, 94, 1, f'auto{k}')
        autos.append(lienzo(o, (3, 5), (48, 96)))
    return objs, autos


def datos_gml():
    lin = ['// GENERADO por tools/adaptar_referencias.py. No editar a mano.',
           '/// Fotograma de spr_tlc_ref para un tipo "ref_..." (objetos adaptados de las laminas del usuario), o -1.',
           'function tlc_ref_frame(_tipo) {', '    switch(_tipo) {']
    lin += [f'        case "{t}": return {k};' for k, (t, *_r) in enumerate(OBJ)]
    lin += ['    }', '    return -1;', '}', f'function tlc_ref_autos() {{ return {len(AUTOS)}; }}',
            '/// 0.81: unidades con que se dibuja un tipo de mueble: [[fotograma, ancho, alto], ...] (baldosas), o [].',
            'function tlc_ref_unidades(_tipo) {', '    switch(_tipo) {']
    idx = {t: k for k, (t, *_r) in enumerate(OBJ)}
    for tipo, lista in UNIDADES.items():
        lin.append(f'        case "{tipo}": return [' + ','.join(f'[{idx[n]},{HUELLA[n][0]},{HUELLA[n][1]}]' for n in lista) + '];')
    lin += ['    }', '    return [];', '}', '']
    return '\n'.join(lin)


HUELLA = {t: h for t, _a, _c, h, _s, _d in OBJ}
# 0.81: con qué objetos adaptados se dibuja cada tipo de mueble del mapa (el juego elige las que caben).
UNIDADES = {
    'mesa': ['ref_escritorio_tv', 'ref_computador', 'ref_monitor_grande', 'ref_mesa_cajones', 'ref_mesa_grande'],
    'mostrador': ['ref_escritorio_tv', 'ref_mesa_cajones'],
    'archivo': ['ref_armario_doble', 'ref_armario', 'ref_caja_fuerte_peq'],
    'estante': ['ref_librero'],
    'sofa': ['ref_sofa_verde', 'ref_sofa_verde2', 'ref_sofa_cuero_v'],
    'camilla': ['ref_cama_mantas', 'ref_cama_deshecha', 'ref_cama'],
    'comedor': ['ref_mesa_cristal', 'ref_mesa_grande'],
    'reunion': ['ref_mesa_grande', 'ref_mesa_cristal'],
    'cctv': ['ref_monitor_grande', 'ref_computador', 'ref_monitor_viejo'],
    'consola': ['ref_computador', 'ref_monitor_grande'],
    'capsula': ['ref_tubo_vidrio2'],
    'taquillas': ['ref_taquillas', 'ref_armario'],
    'cajas': ['ref_caja_carton', 'ref_caja_madera', 'ref_caja_plastico', 'ref_caja_grande'],
    'lavabo': ['ref_lavabo', 'ref_lavabo2'],
    'inodoro': ['ref_inodoro', 'ref_inodoro2', 'ref_urinario'],
    'recreativa': ['ref_arcade'],
}
SOLIDO = {t: s for t, _a, _c, _h, s, _d in OBJ}


def main():
    if not ORIGEN.exists():
        print(json.dumps({'error': f'No esta la carpeta de laminas {ORIGEN}; los sprites ya generados se conservan.'}))
        return
    objs, autos = todo()
    if '--check' not in sys.argv:
        GA.escribir('spr_tlc_ref', objs, 96, 64, 0, 64)
        GA.escribir('spr_tlc_auto', autos, 48, 96, 0, 96)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_ref_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_ref_datos.gml').write_text(datos_gml(), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_ref_datos')
    if '--hoja' in sys.argv or '--check' not in sys.argv:
        hoja(objs, autos, HERE.parent / 'docs' / 'REFERENCIAS_ADAPTADAS.png')
    print(json.dumps({'generado': '--check' not in sys.argv, 'objetos': len(objs), 'autos': len(autos)}))


def hoja(objs, autos, destino):
    cols = 12
    filas = (len(objs) + cols - 1) // cols
    im = Image.new('RGBA', (cols * 100 + 20, filas * 92 + 140), (40, 46, 50, 255))
    d = ImageDraw.Draw(im)
    for k, o in enumerate(objs):
        x, y = 10 + (k % cols) * 100, 10 + (k // cols) * 92
        recorte = o.crop(o.getbbox() or (0, 0, 1, 1))
        esc = max(1, min(3, 80 // max(recorte.width, recorte.height // 1 or 1)))
        im.alpha_composite(Image.new('RGBA', (96, 80), (54, 60, 64, 255)), (x, y))
        g = recorte.resize((recorte.width * esc, recorte.height * esc), Image.NEAREST)
        im.alpha_composite(g, (x + max(0, (96 - g.width) // 2), y + max(0, 80 - g.height)))
        d.text((x, y + 80), OBJ[k][0][4:20], fill=(235, 225, 200))
    for k, a in enumerate(autos):
        im.alpha_composite(a, (10 + k * 60, filas * 92 + 30))
    destino.parent.mkdir(exist_ok=True)
    im.convert('RGB').save(destino)


if __name__ == '__main__':
    main()
