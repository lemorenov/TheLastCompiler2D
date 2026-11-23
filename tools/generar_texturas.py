"""Texturas de suelo y muro (0.80) adaptadas de la lámina de texturas comprada por el usuario.

Antes, cada suelo era un color plano con una variación leve y los muros, rectángulos lisos. Ahora cada tipo de
suelo tiene su textura (tablones, baldosas, mármol, chapa, hormigón...) y los muros, ladrillo y hormigón.
Adaptación propia (no tal cual): reescalado a bloques de 32 px, gradación de terror (desaturada, oscura y fría),
tinte por tipo de sala, suciedad y manchas, y dos variantes por tipo (la segunda reflejada y más sucia) para
romper la repetición.
Salida: spr_tlc_suelo (32 x 32, 2 fotogramas por tipo) y spr_tlc_muro (32 x 32, 2 fotogramas).
Script generado scr_tlc_texturas_datos: tlc_suelo_frame(tipo) -> primer fotograma o -1.
Uso: python tools/generar_texturas.py [--check]
"""
import json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_alan as GA  # noqa: E402
from adaptar_referencias import ORIGEN, graduar  # noqa: E402

LAMINA = '30a314772f6a898079d119087ce1342b.jpg'   # texturas en celdas de 48 px
# tipo de suelo -> (columna, fila) en la lámina, tinte (r, g, b) multiplicativo, brillo
SUELOS = {
    # 0.81: el usuario prefiere suelo BLANCO con textura (ver BLANCOS): terrazo en oficinas y baldosa en pasillos.
    'pasillo': ((7, 4), (0.97, 0.99, 1.02), 1.0),
    'moqueta_azul': ((2, 6), (0.97, 0.99, 1.03), 1.0),
    'moqueta_gris': ((2, 6), (1.0, 1.0, 1.0), 0.97),
    'moqueta_roja': ((4, 6), (1.15, 0.8, 0.8), 1.1),
    'madera': ((2, 2), (1.05, 0.95, 0.85), 1.05),
    'baldosa': ((1, 4), (0.95, 1.0, 1.02), 1.15),
    'vinilo': ((7, 4), (1.0, 1.01, 0.99), 1.0),
    'tecnico': ((6, 6), (0.85, 0.95, 1.1), 0.8),
    'rejilla': ((6, 6), (0.8, 0.9, 1.0), 0.7),
    'hormigon': ((5, 6), (0.95, 0.95, 0.92), 0.85),
    'seguridad': ((1, 4), (0.8, 1.05, 0.95), 1.0),
    'exterior': ((5, 2), (0.85, 0.95, 0.9), 0.85),
    'marmol': ((2, 6), (1.02, 1.01, 1.0), 1.03),
    'clinico': ((7, 4), (0.97, 1.01, 1.02), 1.04),
    'asfalto': ((3, 6), (0.8, 0.82, 0.86), 0.7),
}
# 0.81: suelos que se pintan en blanco: se conserva solo el relieve (luminancia) de la textura, en tonos claros.
BLANCOS = {'pasillo', 'moqueta_azul', 'moqueta_gris', 'vinilo', 'marmol', 'clinico'}
MUROS = [((0, 4), (0.86, 0.9, 1.0), 0.8), ((1, 6), (0.85, 0.85, 0.9), 0.75)]


def celda(lamina, col, fila):
    return lamina.crop((col * 48, fila * 48, col * 48 + 48, fila * 48 + 48))


def adaptar(img, tinte, brillo, semilla, sucia, blanco=False):
    img = img.resize((32, 32), Image.LANCZOS)
    img = ImageEnhance.Contrast(img).enhance(1.0 if blanco else 1.15)
    px = img.load()
    if blanco:   # relieve suave de la textura en una gama blanca (192-236), con el tinte del tipo de sala
        lum = sorted(sum(px[x, y][:3]) / 3 for y in range(32) for x in range(32))
        lo, hi = lum[len(lum) // 20], lum[-len(lum) // 20]
        for y in range(32):
            for x in range(32):
                n = max(0.0, min(1.0, (sum(px[x, y][:3]) / 3 - lo) / max(1.0, hi - lo)))
                v = (192 + n * 44) * brillo
                px[x, y] = tuple(int(max(0, min(255, v * t))) for t in tinte)
    for y in range(32):
        for x in range(32):
            if blanco:
                continue
            r, g, b = graduar(px[x, y])
            px[x, y] = tuple(int(max(0, min(255, v * t * brillo))) for v, t in zip((r, g, b), tinte))
    img = img.quantize(colors=16, method=Image.MEDIANCUT).convert('RGB')
    R = random.Random(semilla)
    d = ImageDraw.Draw(img)
    for _ in range(18 if sucia else 6):   # suciedad
        x, y = R.randrange(32), R.randrange(32)
        c = img.getpixel((x, y))
        d.point((x, y), fill=tuple(int(v * 0.72) for v in c))
    if sucia and R.random() < 0.6:        # una mancha
        x, y = R.randrange(4, 28), R.randrange(4, 28)
        for _ in range(9):
            xx, yy = x + R.randint(-2, 2), y + R.randint(-1, 1)
            c = img.getpixel((xx % 32, yy % 32))
            d.point((xx % 32, yy % 32), fill=tuple(int(v * 0.6) for v in c))
    return img.convert('RGBA')


def todo():
    import generar_ambiente as amb   # 0.86: baldosas verdosas y muros claros dibujados a mano (estilo de la referencia)
    lamina = Image.open(ORIGEN / LAMINA).convert('RGB')
    suelos = []
    for tipo, ((c, f), tinte, brillo) in SUELOS.items():
        if tipo in amb.BALDOSAS:
            suelos += [amb.baldosa(tipo, False), amb.baldosa(tipo, True)]
            continue
        base = celda(lamina, c, f)
        bl = tipo in BLANCOS
        suelos.append(adaptar(base, tinte, brillo, 'suelo/' + tipo, False, bl))
        suelos.append(adaptar(ImageOps.mirror(base), tinte, brillo * 0.97, 'suelo2/' + tipo, True, bl))
    muros = [amb.muro_top(0), amb.muro_top(1)]   # 0.86: parte superior clara; la cara frontal va en spr_tlc_cara
    return suelos, muros


def datos_gml():
    lin = ['// GENERADO por tools/generar_texturas.py. No editar a mano.',
           '/// Primer fotograma de spr_tlc_suelo para un tipo de suelo (2 variantes seguidas), o -1.',
           'function tlc_suelo_frame(_tipo) {', '    switch(_tipo) {']
    lin += [f'        case "{t}": return {k * 2};' for k, t in enumerate(SUELOS)]
    lin += ['    }', '    return -1;', '}', '']
    return '\n'.join(lin)


def main():
    if not (ORIGEN / LAMINA).exists():
        print(json.dumps({'error': 'falta la lamina de texturas; se conservan los sprites ya generados'}))
        return
    suelos, muros = todo()
    if '--check' not in sys.argv:
        GA.escribir('spr_tlc_suelo', suelos, 32, 32, 0, 0)
        GA.escribir('spr_tlc_muro', muros, 32, 32, 0, 0)
        carpeta = GA.WORK / 'scripts' / 'scr_tlc_texturas_datos'
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / 'scr_tlc_texturas_datos.gml').write_text(datos_gml(), encoding='utf-8', newline='\n')
        from generar_mapas import registrar_script
        registrar_script('scr_tlc_texturas_datos')
    print(json.dumps({'generado': '--check' not in sys.argv, 'suelos': len(suelos), 'muros': len(muros)}))


if __name__ == '__main__':
    main()
