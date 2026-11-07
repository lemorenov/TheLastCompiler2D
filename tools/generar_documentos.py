"""0.83: documentos estilo survival horror clásico (Resident Evil): soportes dibujados en pixel art.

Cada nota del juego se lee sobre su soporte: hoja, cuaderno, post-it, ficha de personal, pantalla, placa
metálica, transcripción de una grabadora, móvil, pizarra, diario o expediente. Algunas llevan sangre.

Genera:
- spr_tlc_documento: un fotograma por soporte (320 x 272, origen arriba a la izquierda) y dos de manchas de
  sangre que se superponen al papel.
- scr_tlc_documentos_datos: tlc_doc_soporte(soporte) y tlc_doc_meta(clave) (soporte, autor, fecha y sangre
  de cada nota). Los textos siguen en scr_tlc_diario (tlc_nota_texto).
- docs/DOCUMENTOS_RE.png: vista previa de todos los soportes.

Uso (desde la carpeta que contiene work/ y tools/):  python tools/generar_documentos.py [--check]
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402

W, H = 320, 272
OUT = (14, 14, 18)

# soporte -> (area de texto x, y, ancho, alto), tinta (r, g, b), separacion entre lineas, escala del texto,
#            manuscrito (1: lineas ligeramente torcidas), pantalla (1: texto luminoso con cursor)
SOPORTES = {
    'papel':      ((62, 24, 196, 228), (40, 36, 34), 15, 0.8, 0, 0),
    'cuaderno':   ((78, 25, 186, 232), (34, 46, 112), 16, 0.8, 1, 0),
    'postit':     ((86, 70, 148, 142), (44, 40, 60), 16, 0.8, 1, 0),
    'ficha':      ((56, 112, 208, 136), (40, 38, 36), 15, 0.78, 0, 0),
    'pantalla':   ((50, 34, 220, 168), (128, 232, 148), 14, 0.78, 0, 1),
    'placa':      ((54, 64, 212, 148), (36, 38, 42), 16, 0.82, 0, 0),
    'grabadora':  ((70, 76, 180, 182), (52, 52, 64), 15, 0.78, 0, 0),
    'movil':      ((98, 40, 124, 192), (226, 232, 236), 14, 0.7, 0, 1),
    'pizarra':    ((32, 36, 256, 180), (226, 230, 218), 17, 0.85, 1, 0),
    'diario':     ((64, 24, 192, 232), (52, 36, 30), 16, 0.8, 1, 0),
    'expediente': ((60, 66, 200, 188), (32, 32, 38), 15, 0.78, 0, 0),
    'examen':     ((70, 96, 180, 120), (226, 214, 170), 17, 0.85, 0, 0),   # sin soporte: lo que Alan observa
}
ORDEN = list(SOPORTES)
SANGRE = ['sangre1', 'sangre2']

# clave -> (soporte, autor, fecha, sangre 0/1/2). Sin entrada: prof_* cuaderno, f2_secreto_* expediente, papel.
META = {
    'leo_credencial': ('ficha', '', '', 1),
    'p4_cinta_0001': ('papel', 'Etiqueta de la cinta', '', 0),
    'p3_caja_b': ('expediente', 'Tesoreria / contabilidad B', '', 0),
    'p2_paciente_cero': ('expediente', 'Radiologia, enfermeria P2', 'Hace tres dias', 1),
    'dir_contrato': ('expediente', 'German Augusto Osorio', '', 0),
    'sot_tec': ('pantalla', '', '', 0), 'sot_rampa': ('examen', '', '', 0), 'sot_garaje': ('postit', '', '', 0),
    'p2_usabilidad': ('expediente', 'Laboratorio de usabilidad', '', 0), 'p2_observacion': ('grabadora', '', 'Hoy, 15:01', 1),
    'p2_biobanco': ('pantalla', '', '', 2),
    'p1_puertas': ('examen', '', '', 0), 'p1_exposicion': ('placa', '', '', 0), 'p1_cctv': ('pantalla', '', '', 0),
    'p1_guarderia': ('papel', '', '', 0), 'p1_vigilante': ('diario', 'R. Castano, vigilante nocturno', '', 1),
    'p4_noc': ('pantalla', '', '', 0), 'p4_lucernario': ('examen', '', '', 0), 'p4_helpdesk': ('pantalla', '', '', 0),
    'p4_sysadmin': ('pantalla', '', '', 0), 'p4_cintas': ('papel', 'Equipo de sistemas', '', 0), 'p4_montacargas': ('placa', '', '', 0),
    'p3_rrhh': ('ficha', 'Recursos humanos', '', 0), 'p3_balcon': ('examen', '', '', 0), 'p3_entrevista': ('grabadora', '', '', 0),
    'p3_microfilm': ('pantalla', '', '', 0),
    'p5_leo': ('cuaderno', 'Leo', '', 0), 'p5_pizarra': ('pizarra', '', '', 0), 'p5_recreativa': ('postit', 'L.', '', 0),
    'p5_agenda': ('cuaderno', 'Secretaria de direccion', 'Hoy', 0), 'p5_director': ('diario', 'G. A. O.', 'Dia 3 del despliegue', 0),
    'p5_planos': ('papel', '', '', 0), 'p5_ux': ('postit', '', '', 0), 'p5_jefe': ('postit', 'Jefe de desarrollo', '', 0),
    'p5_video': ('pantalla', '', 'Hoy, 15:00', 0), 'p5_kanban': ('pizarra', '', '', 0), 'p5_aula': ('pizarra', '', '', 0),
    'pas_nota': ('cuaderno', 'Leo', '', 0), 'esc_nota': ('placa', '', '', 0), 'p4_informe': ('expediente', 'Seguridad de LabGit', '', 0),
    'p3_guia': ('papel', 'Administracion de bases de datos', '', 0), 'p3_informe': ('papel', 'Seguridad P3', 'Hoy', 1),
    'p2_nota': ('papel', 'Laboratorio de I+D', '', 0), 'p1_sofia': ('movil', '', 'Hoy, 15:42', 0),
    'p1_informe': ('movil', '', 'Borrador sin enviar', 0), 'dir_nota': ('expediente', 'Secretaria de direccion', '', 0),
    # 0.83: el diario del tecnico de I+D (cuatro entradas que se degradan)
    'diario_tecnico_1': ('diario', 'Tomas R., tecnico de I+D', '2 de noviembre', 0),
    'diario_tecnico_2': ('diario', 'Tomas R.', '3 de noviembre', 0),
    'diario_tecnico_3': ('diario', 'Tomas R.', '4 de noviembre', 1),
    'diario_tecnico_4': ('diario', '', '5 de noviembre, 11:40', 2),
}


def rgb(c, a=255):
    return (int(c[0]), int(c[1]), int(c[2]), a)


class Lienzo:
    def __init__(self, semilla):
        self.im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.rng = np.random.default_rng(semilla)

    def capa(self):
        """Capa transparente para dibujar con alfa: se mezcla con fusion() (ImageDraw no mezcla, sustituye)."""
        c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        return c, ImageDraw.Draw(c)

    def fusion(self, c):
        self.im.alpha_composite(c)
        self.d = ImageDraw.Draw(self.im)

    def sombra(self, x0, y0, x1, y1, dx=5, dy=6, r=0):
        s = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(s).rounded_rectangle((x0 + dx, y0 + dy, x1 + dx, y1 + dy), r, fill=(0, 0, 0, 120))
        self.im.alpha_composite(s)

    def superficie(self, x0, y0, x1, y1, base, ruido=6, fibras=0.0, r=0):
        """Rectangulo con grano: ruido por pixel y fibras mas oscuras."""
        mascara = Image.new('L', (W, H), 0)
        ImageDraw.Draw(mascara).rounded_rectangle((x0, y0, x1, y1), r, fill=255)
        a = np.zeros((H, W, 4), np.float32)
        a[..., :3] = base
        a[..., :3] += self.rng.normal(0, ruido, (H, W, 1))
        if fibras:
            f = self.rng.random((H, W)) < fibras
            a[f, :3] *= 0.9
        a[..., 3] = 255
        capa = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
        self.im.paste(capa, (0, 0), mascara)

    def borde(self, x0, y0, x1, y1, color=OUT, r=0):
        self.d.rounded_rectangle((x0, y0, x1, y1), r, outline=rgb(color))

    def vineta(self, x0, y0, x1, y1, fuerza=0.22):
        """Oscurece los bordes de la superficie (papel viejo, pantalla curva)."""
        a = np.array(self.im).astype(np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
        dist = np.clip(np.maximum(np.abs(xx - cx) / rx, np.abs(yy - cy) / ry), 0, 1)
        dentro = (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1) & (a[..., 3] > 0)
        f = 1 - fuerza * np.clip((dist - 0.6) / 0.4, 0, 1) ** 2
        a[dentro, :3] *= f[dentro, None]
        self.im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
        self.d = ImageDraw.Draw(self.im)

    def mancha(self, cx, cy, radio, color, alfa=70, anillo=False):
        """Mancha de cafe o agua: borde irregular; con anillo, solo el cerco."""
        c, d = self.capa()
        for k in range(28):
            ang = k / 28 * 2 * np.pi
            rr = radio * (0.85 + 0.25 * self.rng.random())
            x, y = cx + np.cos(ang) * rr, cy + np.sin(ang) * rr
            if anillo:
                d.point((x, y), fill=rgb(color, alfa))
                d.point((x + 1, y), fill=rgb(color, alfa // 2))
            else:
                d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=rgb(color, alfa // 3))
        if not anillo:
            d.ellipse((cx - radio * 0.7, cy - radio * 0.7, cx + radio * 0.7, cy + radio * 0.7), fill=rgb(color, alfa // 3))
        self.fusion(c)

    def pliegue(self, y, x0, x1, base):
        self.d.line((x0 + 1, y, x1 - 1, y), fill=rgb(np.array(base) * 0.86))
        self.d.line((x0 + 1, y + 1, x1 - 1, y + 1), fill=rgb(np.minimum(255, np.array(base) * 1.06)))

    def esquina_doblada(self, x1, y0, t, base):
        self.d.polygon([(x1 - t, y0), (x1, y0 + t), (x1, y0)], fill=(0, 0, 0, 0))
        self.d.polygon([(x1 - t, y0), (x1 - t, y0 + t), (x1, y0 + t)], fill=rgb(np.array(base) * 0.82), outline=rgb(OUT))

    def cinta(self, cx, cy, w, h, ang=0):
        s = Image.new('RGBA', (w + 8, h + 8), (0, 0, 0, 0))
        ImageDraw.Draw(s).rectangle((4, 4, w + 3, h + 3), fill=(214, 212, 196, 150), outline=(150, 148, 136, 160))
        s = s.rotate(ang, expand=True, resample=Image.NEAREST)
        self.im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def hoja(L, x0, y0, x1, y1, base, lineas=0, margen=None, agujeros=False, pliegues=(), manchas=1, doblada=0):
    L.sombra(x0, y0, x1, y1)
    L.superficie(x0, y0, x1, y1, base, 5, 0.015)
    c, d = L.capa()
    if lineas:
        for y in range(y0 + 24, y1 - 6, lineas):
            d.line((x0 + 3, y, x1 - 3, y), fill=(150, 168, 196, 150))
    if margen:
        d.line((margen, y0 + 2, margen, y1 - 2), fill=(200, 104, 100, 170))
    L.fusion(c)
    for y in pliegues:
        L.pliegue(y, x0, x1, base)
    for _ in range(manchas):
        L.mancha(L.rng.integers(x0 + 30, x1 - 30), L.rng.integers(y0 + 30, y1 - 30), L.rng.integers(12, 22), (120, 86, 50), 90, anillo=True)
    L.vineta(x0, y0, x1, y1, 0.18)
    L.borde(x0, y0, x1, y1)
    if agujeros:
        for y in range(y0 + 12, y1 - 6, 18):
            L.d.ellipse((x0 + 6, y, x0 + 12, y + 6), fill=(30, 30, 34, 255))
            L.d.arc((x0 - 4, y - 2, x0 + 10, y + 8), 200, 340, fill=(160, 164, 170, 255), width=2)
    if doblada:
        L.esquina_doblada(x1, y0, doblada, base)


def soporte(nombre):
    L = Lienzo(sum(map(ord, nombre)) * 7)
    if nombre == 'papel':
        hoja(L, 44, 6, 276, 266, (222, 214, 192), pliegues=(92, 180), manchas=1, doblada=14)
    elif nombre == 'cuaderno':
        hoja(L, 42, 6, 278, 266, (226, 228, 222), lineas=16, margen=70, agujeros=True, manchas=1)
    elif nombre == 'postit':
        L.sombra(72, 48, 248, 226, 4, 6)
        L.superficie(72, 48, 248, 226, (226, 204, 92), 6, 0.01)
        L.d.polygon([(248, 206), (228, 226), (248, 226)], fill=(0, 0, 0, 0))
        L.d.polygon([(248, 206), (228, 226), (232, 210)], fill=(196, 172, 70, 255), outline=rgb(OUT))
        L.vineta(72, 48, 248, 226, 0.15)
        L.d.line((72, 48, 248, 48), fill=rgb(OUT)); L.d.line((72, 48, 72, 226), fill=rgb(OUT))
        L.d.line((72, 226, 228, 226), fill=rgb(OUT)); L.d.line((248, 48, 248, 206), fill=rgb(OUT))
        L.d.rectangle((72, 48, 247, 60), fill=(212, 190, 82, 255))
        L.cinta(160, 46, 70, 14, 3)
    elif nombre == 'ficha':
        hoja(L, 40, 10, 280, 262, (214, 204, 176), manchas=0)
        L.d.rectangle((56, 26, 120, 102), fill=(70, 74, 78, 255), outline=rgb(OUT))
        L.d.ellipse((76, 38, 100, 64), fill=(120, 116, 110, 255)); L.d.rectangle((70, 66, 106, 102), fill=(110, 106, 100, 255))
        for y in (34, 50, 66, 82):
            L.d.line((132, y, 264, y), fill=(160, 150, 126, 255))
        L.d.rectangle((132, 24, 200, 30), fill=(150, 40, 36, 255))
        L.d.rectangle((84, 4, 96, 30), outline=(150, 156, 164, 255), width=2)   # clip
    elif nombre == 'pantalla':
        L.sombra(20, 8, 300, 252)
        L.superficie(20, 8, 300, 250, (122, 124, 116), 4, 0, r=10)
        L.borde(20, 8, 300, 250, r=10)
        L.d.rounded_rectangle((34, 20, 286, 216), 8, fill=(46, 48, 46, 255))
        L.superficie(42, 26, 278, 208, (10, 26, 18), 3, 0, r=6)
        a = np.array(L.im)
        a[26:208:2, 42:279, :3] = (a[26:208:2, 42:279, :3] * 0.8).astype(np.uint8)   # lineas de barrido
        L.im = Image.fromarray(a, 'RGBA'); L.d = ImageDraw.Draw(L.im)
        L.vineta(42, 26, 278, 208, 0.5)
        L.d.rectangle((250, 226, 270, 232), fill=(60, 180, 90, 255))     # piloto
        L.d.rectangle((120, 250, 200, 268), fill=(96, 98, 92, 255), outline=rgb(OUT))
    elif nombre == 'placa':
        L.sombra(30, 40, 290, 232)
        L.superficie(30, 40, 290, 232, (148, 152, 154), 3, 0)
        c, d = L.capa()
        for y in range(42, 231, 3):
            d.line((32, y, 288, y), fill=(170, 174, 176, 60))
        L.fusion(c)
        L.vineta(30, 40, 290, 232, 0.25)
        L.borde(30, 40, 290, 232)
        L.d.line((32, 42, 288, 42), fill=(200, 204, 206, 255))
        for x, y in ((40, 50), (278, 50), (40, 220), (278, 220)):
            L.d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(110, 112, 116, 255), outline=rgb(OUT)); L.d.line((x - 3, y, x + 3, y), fill=rgb(OUT))
        L.mancha(250, 200, 18, (120, 70, 40), 120)    # oxido
    elif nombre == 'grabadora':
        hoja(L, 54, 40, 266, 268, (230, 230, 222), manchas=0)
        c, d = L.capa()
        for y in range(48, 266, 4):
            d.line((56, y, 264, y), fill=(190, 190, 180, 70))
        L.fusion(c)
        L.sombra(108, 4, 212, 62, 3, 4)
        L.superficie(108, 4, 212, 62, (40, 40, 44), 3, 0, r=4); L.borde(108, 4, 212, 62, r=4)
        L.d.rectangle((118, 12, 202, 30), fill=(200, 190, 150, 255))
        for cx in (134, 186):
            L.d.ellipse((cx - 11, 30, cx + 11, 52), fill=(26, 26, 28, 255), outline=(120, 120, 124, 255))
            L.d.ellipse((cx - 4, 37, cx + 4, 45), fill=(200, 200, 204, 255))
        L.d.rectangle((150, 38, 170, 46), fill=(70, 50, 40, 255))
    elif nombre == 'movil':
        L.sombra(84, 4, 236, 268, r=14)
        L.superficie(84, 4, 236, 268, (24, 24, 28), 2, 0, r=14); L.borde(84, 4, 236, 268, r=14)
        L.superficie(92, 26, 228, 246, (18, 24, 34), 3, 0, r=3)
        L.d.rectangle((92, 26, 228, 36), fill=(30, 40, 56, 255))
        L.d.line((140, 14, 180, 14), fill=(70, 70, 76, 255), width=3)
        L.d.ellipse((152, 250, 168, 264), outline=(70, 70, 76, 255), width=2)
        c, d = L.capa(); d.line((108, 60, 200, 30), fill=(200, 210, 220, 30)); L.fusion(c)   # reflejo
    elif nombre == 'pizarra':
        L.sombra(10, 18, 310, 244)
        L.superficie(10, 18, 310, 244, (98, 66, 40), 6, 0.02); L.borde(10, 18, 310, 244)
        L.superficie(20, 28, 300, 220, (40, 64, 50), 5, 0)
        for _ in range(9):
            L.mancha(L.rng.integers(40, 280), L.rng.integers(50, 200), L.rng.integers(10, 24), (200, 210, 200), 40)
        L.vineta(20, 28, 300, 220, 0.25)
        L.d.rectangle((20, 222, 300, 232), fill=(80, 54, 34, 255), outline=rgb(OUT))
        L.d.rectangle((60, 216, 76, 221), fill=(230, 230, 220, 255)); L.d.rectangle((90, 217, 98, 221), fill=(200, 120, 110, 255))
    elif nombre == 'diario':
        L.sombra(34, 2, 286, 270, r=6)
        L.superficie(34, 2, 286, 270, (78, 46, 30), 7, 0.03, r=6); L.borde(34, 2, 286, 270, r=6)
        hoja(L, 46, 8, 274, 264, (220, 204, 168), lineas=16, manchas=1)
        L.d.rectangle((236, 230, 244, 270), fill=(140, 30, 30, 255), outline=rgb(OUT))   # cinta marcapaginas
    elif nombre == 'expediente':
        L.sombra(30, 8, 290, 268)
        L.superficie(30, 8, 120, 26, (186, 156, 94), 5, 0.02); L.borde(30, 8, 120, 26)
        L.superficie(30, 20, 290, 268, (190, 160, 96), 5, 0.02); L.borde(30, 20, 290, 268)
        hoja(L, 44, 30, 276, 262, (228, 226, 216), manchas=0)
        sello = Image.new('RGBA', (120, 28), (0, 0, 0, 0))
        ds = ImageDraw.Draw(sello)
        ds.rectangle((1, 1, 118, 26), outline=(170, 40, 36, 210), width=2)
        ds.text((10, 8), 'CONFIDENCIAL', fill=(170, 40, 36, 220))
        sello = sello.resize((180, 34), Image.NEAREST).rotate(-4, expand=True, resample=Image.NEAREST)
        L.im.alpha_composite(sello, (70, 30))
    elif nombre == 'examen':
        pass   # sin soporte: se dibuja una franja oscura desde GML
    return L.im


def sangre(n):
    L = Lienzo(900 + n)
    puntos = [(262, 22, 22), (50, 254, 16)] if n == 0 else [(236, 214, 32), (282, 70, 12), (52, 150, 9)]   # en los margenes: no tapan los renglones
    for cx, cy, r in puntos:
        for _ in range(int(r * 1.6)):
            ang, d = L.rng.random() * 2 * np.pi, L.rng.random() ** 1.6 * r
            x, y, rr = cx + np.cos(ang) * d, cy + np.sin(ang) * d, L.rng.integers(1, 4)
            L.d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(110 + L.rng.integers(0, 30), 12, 14, 200))
        L.d.ellipse((cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45), fill=(96, 10, 12, 210))
        for _ in range(3):   # chorretones
            x = cx + L.rng.integers(-r // 2, r // 2)
            L.d.line((x, cy, x, cy + L.rng.integers(10, 30)), fill=(100, 10, 12, 200), width=2)
    if n == 1:   # huella de dedos
        for k in range(4):
            L.d.ellipse((150 + k * 12, 236 - (k % 2) * 4, 158 + k * 12, 248 - (k % 2) * 4), fill=(120, 14, 16, 150))
    return L.im


def datos_gml():
    lin = ['// GENERADO por tools/generar_documentos.py. No editar a mano.',
           '/// 0.83: soporte de un documento: [fotograma, x, y, ancho, alto, r, g, b, separacion, escala, manuscrito, pantalla].',
           '/// fotograma -1: sin soporte (lo que Alan observa). Coordenadas dentro del sprite spr_tlc_documento (320 x 272).',
           'function tlc_doc_soporte(_s) {', '    switch(_s) {']
    for k, (s, ((x, y, w, h), (r, g, b), sep, esc, man, pan)) in enumerate(SOPORTES.items()):
        fr = -1 if s == 'examen' else k
        lin.append(f'        case "{s}": return [{fr},{x},{y},{w},{h},{r},{g},{b},{sep},{esc},{man},{pan}];')
    lin += ['    }', '    return tlc_doc_soporte("papel");', '}',
            f'/// Fotogramas de las manchas de sangre que se superponen: {len(ORDEN)} y {len(ORDEN) + 1}.',
            f'function tlc_doc_sangre_frame(_n) {{ return {len(ORDEN)} + clamp(_n - 1, 0, 1); }}',
            '/// Soporte, autor, fecha y sangre (0, 1 o 2) de cada nota, por su clave.',
            'function tlc_doc_meta(_clave) {', '    switch(_clave) {']
    for c, (s, a, f, sg) in META.items():
        lin.append(f'        case "{c}": return ["{s}","{a}","{f}",{sg}];')
    lin += ['    }',
            '    if(string_pos("prof_",_clave)==1)return ["cuaderno","","",0];',
            '    if(string_pos("f2_secreto_",_clave)==1)return ["expediente","","",0];',
            '    if(string_pos("repaso:",_clave)==1)return ["cuaderno","Apuntes de Alan","",0];',
            '    return ["papel","","",0];', '}', '']
    return '\n'.join(lin)


def todo():
    return [soporte(s) for s in ORDEN] + [sangre(0), sangre(1)]


def vista(frames):
    cols = 5
    filas = (len(ORDEN) + cols - 1) // cols
    hoja_im = Image.new('RGBA', (cols * (W + 10) + 10, filas * (H + 26) + 10), (24, 26, 30, 255))
    d = ImageDraw.Draw(hoja_im)
    for k, s in enumerate(ORDEN):
        x, y = 10 + (k % cols) * (W + 10), 10 + (k // cols) * (H + 26)
        hoja_im.alpha_composite(frames[k], (x, y))
        if s in ('papel', 'diario', 'pantalla'):
            hoja_im.alpha_composite(frames[len(ORDEN) + (k % 2)], (x, y))
        (ax, ay, aw, ah), tinta, sep, _e, _m, _p = SOPORTES[s]
        d.rectangle((x + ax, y + ay, x + ax + aw, y + ay + ah), outline=(255, 80, 80, 120))
        for i in range(min(4, ah // sep)):
            d.text((x + ax + 2, y + ay + 2 + i * sep), 'Texto de ejemplo ' * 1, fill=rgb(tinta))
        d.text((x + 4, y + H + 6), s, fill=(220, 220, 220, 255))
    return hoja_im


def main():
    frames = todo()
    if '--check' not in sys.argv:
        GA.escribir('spr_tlc_documento', frames, W, H, 0, 0)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_documentos_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_documentos_datos.gml').write_text(datos_gml(), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_documentos_datos')
        vista(frames).convert('RGB').save(GA.WORK.parent / 'docs' / 'DOCUMENTOS_RE.png')
    print(json.dumps({'generado': '--check' not in sys.argv, 'soportes': len(ORDEN), 'fotogramas': len(frames), 'notas': len(META)}))


if __name__ == '__main__':
    main()
