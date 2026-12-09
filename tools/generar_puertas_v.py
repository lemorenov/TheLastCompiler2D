"""Puertas en muros verticales (v1.1, mapa fiel al plano del usuario).

Las puertas de generar_muebles.py (32 x 56) van en muros horizontales. Estas van en un muro vertical de 1 baldosa y
cubren 2 baldosas de alto: vistas desde arriba en 3/4, la hoja se ve de canto, como una tabla estrecha entre dos
jambas.
- spr_tlc_puerta_v_<tipo>  16 x 40, origen (0, 8): 0 cerrada con cerrojo, 1 cerrada sin cerrojo, 2 abierta
- spr_puerta_v_mascara     16 x 32, origen (0, 0): la colisión de la puerta cerrada (el hueco del muro)
- spr_puerta_h_mascara     32 x 56, origen (0, 0), caja manual en las filas 24-39: la colisión de la puerta horizontal
  cerrada, solo el hueco de 2 x 1 baldosas (la de spr_puerta_alan invadía 14 px el pasillo y la sala; ese sprite es
  arte provisional protegido y no se toca)
Uso: python tools/generar_puertas_v.py [--check]   (cerrar GameMaker antes: registra sprites en el .yyp)
"""
import json, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from generar_muebles import Lienzo, OUT, claro, oscuro  # noqa: E402

COLOR = {'normal': (128, 92, 60), 'electronica': (120, 128, 134), 'llave': (96, 70, 46)}
MARCO = {'normal': (70, 56, 44), 'electronica': (64, 70, 76), 'llave': (66, 54, 40)}


def puerta_v(tipo, estado):
    L = Lienzo(16, 40)
    m = MARCO[tipo]
    # Jambas: el canto del muro arriba y abajo del hueco (claras por arriba, como la parte superior del muro).
    for y0 in (0, 34):
        L.r(1, y0, 14, 6, OUT); L.r(2, y0 + 1, 12, 4, m); L.r(2, y0 + 1, 12, 1, claro(m, 40))
    if estado == 2:
        # Abierta: la hoja girada contra la jamba de arriba; el hueco queda libre.
        L.r(4, 6, 8, 3, OUT); L.r(5, 6, 6, 2, COLOR[tipo])
        return L.im
    h = COLOR[tipo]
    L.r(5, 6, 6, 28, OUT); L.r(6, 6, 4, 28, h); L.r(6, 6, 1, 28, claro(h, 30)); L.r(9, 6, 1, 28, oscuro(h, 20))
    if tipo == 'normal':
        L.r(10, 20, 2, 2, (200, 170, 90))                                      # pomo
    elif tipo == 'electronica':
        L.r(11, 16, 3, 6, (40, 42, 46))                                         # teclado
        L.r(12, 17, 1, 1, (220, 60, 50) if estado == 0 else (80, 220, 120))     # piloto: rojo con cerrojo
        L.r(6, 30, 4, 2, (230, 190, 60))                                        # franja de aviso
    else:
        L.r(6, 14, 4, 5, (190, 160, 80))                                        # placa del símbolo
        L.r(10, 21, 2, 3, (200, 170, 90))
        if estado == 0:
            L.r(10, 24, 3, 2, (60, 60, 64))                                     # pasador echado
    return L.im


def mascara():
    return Image.new('RGBA', (16, 32), (255, 255, 255, 255))


def mascara_h():
    im = Image.new('RGBA', (32, 56), (0, 0, 0, 0))
    im.paste((255, 255, 255, 255), (0, 24, 32, 40))
    return im


def fijar_caja(nombre, izq, arr, der, aba):
    """Caja de colisión manual (bboxMode 2): no depende de que GameMaker la recalcule desde la imagen."""
    import generar_alan as GA
    ruta = GA.WORK / 'sprites' / nombre / (nombre + '.yy')
    yy = json.loads(ruta.read_text(encoding='utf-8'))
    yy.update({'bboxMode': 2, 'bbox_left': izq, 'bbox_top': arr, 'bbox_right': der, 'bbox_bottom': aba})
    ruta.write_text(json.dumps(yy, indent=2) + '\n', encoding='utf-8', newline='\n')


def main():
    sprites = {f'spr_tlc_puerta_v_{t}': [puerta_v(t, e) for e in range(3)] for t in COLOR}
    if '--check' not in sys.argv:
        import generar_alan as GA
        for n, fr in sprites.items():
            GA.escribir(n, fr, 16, 40, 0, 8)
        GA.escribir('spr_puerta_v_mascara', [mascara()], 16, 32, 0, 0)
        GA.escribir('spr_puerta_h_mascara', [mascara_h()], 32, 56, 0, 0)
        fijar_caja('spr_puerta_h_mascara', 0, 24, 31, 39)
        hoja = Image.new('RGBA', (16 * 9 + 40, 48), (40, 44, 48, 255))
        for i, fr in enumerate(f for v in sprites.values() for f in v):
            hoja.alpha_composite(fr, (4 + i * 20, 4))
        hoja.resize((hoja.width * 4, hoja.height * 4), Image.NEAREST).save(HERE.parent / 'docs' / 'PUERTAS_V.png')
    print(json.dumps({'generado': '--check' not in sys.argv, 'sprites': list(sprites) + ['spr_puerta_v_mascara', 'spr_puerta_h_mascara']}))


if __name__ == '__main__':
    main()
