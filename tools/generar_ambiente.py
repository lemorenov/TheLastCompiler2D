"""0.86: ambientación de instalación abandonada e invadida (referencia de estilo del usuario, dibujo propio).

Pixel art generado aquí, sin copiar ninguna lámina:
- Baldosas claras verde menta con junta, bisel, grano, grietas y musgo en las juntas (por tipo de suelo).
- Parte superior de los muros: clara, gris verdosa (spr_tlc_muro).
- spr_tlc_cara: la cara frontal de los muros (vista 3/4) en baldosas de 16 px: lisa, con juntas, agrietada,
  con manchas de humedad y con hiedra colgando.
- spr_tlc_veg: vegetación que invade el suelo (matas de 32 px, matojos y musgo de 16 px). En la historia es el
  tejido del Proyecto R.P.D., que crece desde los laboratorios de P2.

generar_texturas.py usa baldosa() y muro_top(); este script escribe spr_tlc_cara, spr_tlc_veg y la vista
docs/AMBIENTE.png.  Uso (desde la carpeta que contiene work/ y tools/):  python tools/generar_ambiente.py [--check]
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

OUT = (14, 18, 18)

# tipo de suelo -> (color base, lado de la baldosa en px, variación entre baldosas, ajedrez)
BALDOSAS = {
    'pasillo':      ((150, 186, 170), 16, 6, False),
    'moqueta_azul': ((160, 198, 182), 16, 5, False),
    'moqueta_gris': ((166, 196, 184), 16, 5, False),
    'vinilo':       ((170, 204, 186), 16, 5, False),
    'marmol':       ((176, 206, 194), 16, 4, True),
    'clinico':      ((182, 214, 202), 16, 4, False),
    'baldosa':      ((158, 194, 184), 8, 5, False),
    'seguridad':    ((140, 172, 168), 16, 5, False),
}
CARA = (118, 146, 140)      # cara del muro
TOPE = (188, 204, 198)      # parte superior del muro


def _ruido(rng, w, h, s):
    return rng.normal(0, s, (h, w, 1))


def baldosa(tipo, sucia):
    """Textura de 32x32 px del tipo de suelo: baldosas con junta y bisel; la variante sucia lleva grietas y musgo."""
    base, lado, var, ajedrez = BALDOSAS[tipo]
    rng = np.random.default_rng(sum(map(ord, tipo)) * 13 + (7 if sucia else 0))
    a = np.zeros((32, 32, 3), np.float32)
    for ty in range(0, 32, lado):
        for tx in range(0, 32, lado):
            k = (tx // lado + ty // lado) % 2
            c = np.array(base, np.float32) * (0.93 if (ajedrez and k) else 1.0) + rng.normal(0, var)
            a[ty:ty + lado, tx:tx + lado] = c
            a[ty, tx:tx + lado] += 14                      # bisel claro arriba e izquierda
            a[ty:ty + lado, tx] += 10
            a[ty + lado - 1, tx:tx + lado] -= 26          # junta abajo y a la derecha
            a[ty:ty + lado, tx + lado - 1] -= 26
    a += _ruido(rng, 32, 32, 3.5)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    d = ImageDraw.Draw(im)
    if sucia:
        # Variante gastada: musgo en las juntas y manchas (las grietas van sueltas en spr_tlc_veg, para no repetirse).
        for _ in range(14):
            gx = rng.integers(0, 32); gy = (rng.integers(0, 32 // lado) + 1) * lado - 1
            d.point((int(gx), int(min(31, gy))), fill=(70, 120, 70, 255))
        for _ in range(6):   # manchas
            px, py = rng.integers(0, 32, 2)
            c = im.getpixel((int(px), int(py)))
            d.point((int(px), int(py)), fill=tuple(int(v * 0.78) for v in c[:3]) + (255,))
    return im


def muro_top(k):
    """Parte superior del muro: clara, con grano fino y alguna mancha."""
    rng = np.random.default_rng(500 + k)
    a = np.zeros((32, 32, 3), np.float32) + np.array(TOPE, np.float32)
    a += _ruido(rng, 32, 32, 3)
    if k == 1:
        for _ in range(3):
            x, y = rng.integers(4, 28, 2)
            a[y - 2:y + 2, x - 3:x + 3] *= 0.93
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


# ---------------------------------------------------------------------------
# Cara frontal del muro (16 x 16 por baldosa)
# ---------------------------------------------------------------------------
CARAS = ['lisa', 'lisa_junta', 'lisa_zocalo', 'grieta', 'grieta_larga', 'humedad', 'hiedra', 'hiedra_densa', 'hiedra_grieta', 'desconchada']


def cara(nombre):
    rng = np.random.default_rng(sum(map(ord, nombre)) * 17)
    a = np.zeros((16, 16, 3), np.float32)
    for y in range(16):
        a[y, :] = np.array(CARA) * (1.05 - y * 0.018)     # más oscura hacia abajo
    a += _ruido(rng, 16, 16, 3)
    a[0, :] = np.array(TOPE) * 0.98                       # canto de la parte superior
    a[1, :] = np.array(CARA) * 1.18
    a[14:, :] = np.array((62, 76, 74))                     # zócalo
    if nombre in ('lisa_junta', 'grieta_larga', 'hiedra_densa'):
        a[2:14, 7] *= 0.82
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    d = ImageDraw.Draw(im)
    if nombre == 'lisa_zocalo':
        d.line((0, 13, 15, 13), fill=(150, 170, 164, 255))
    if 'grieta' in nombre:
        x = int(rng.integers(3, 12)); pts = [(x, 2)]
        for y in range(4, 15, 2):
            x = int(np.clip(x + rng.integers(-2, 3), 1, 14)); pts.append((x, y))
        d.line(pts, fill=(28, 34, 34, 255))
        if nombre == 'grieta_larga':
            d.line([pts[2], (pts[2][0] + 3, pts[2][1] + 2), (pts[2][0] + 4, pts[2][1] + 5)], fill=(28, 34, 34, 255))
    if nombre == 'humedad':
        for _ in range(26):
            x, y = int(rng.integers(2, 14)), int(rng.integers(3, 14))
            c = im.getpixel((x, y)); d.point((x, y), fill=tuple(int(v * 0.8) for v in c[:3]) + (255,))
    if nombre == 'desconchada':
        d.rectangle((5, 5, 10, 9), fill=(150, 140, 120, 255)); d.rectangle((6, 6, 9, 8), fill=(110, 100, 88, 255))
    if 'hiedra' in nombre:
        n = 3 if nombre == 'hiedra' else 6
        for _ in range(n):
            x = int(rng.integers(0, 16)); largo = int(rng.integers(5, 15))
            for y in range(0, largo):
                xx = int(np.clip(x + round(np.sin(y * 0.9 + x) * 1.2), 0, 15))
                d.point((xx, y), fill=(44, 96, 54, 255))
                if y % 3 == 1:   # hojas
                    d.point((min(15, xx + 1), y), fill=(84, 150, 80, 255))
                    d.point((max(0, xx - 1), y + 1), fill=(64, 124, 66, 255))
    return im


# ---------------------------------------------------------------------------
# Vegetación del suelo
# ---------------------------------------------------------------------------
VEG = ['mata1', 'mata2', 'mata3', 'mata4', 'mata5', 'mata6', 'matojo1', 'matojo2', 'matojo3', 'matojo4', 'musgo1', 'musgo2', 'hojas',
       'grieta1', 'grieta2', 'grieta3']


def mata(rng, lado, densidad):
    """Mata de hierba irregular: máscara de ruido sobre un círculo, briznas claras y centro oscuro."""
    yy, xx = np.mgrid[0:lado, 0:lado]
    c = (lado - 1) / 2
    r = np.hypot(xx - c, yy - c) / c
    ruido = rng.random((lado // 4 + 1, lado // 4 + 1))
    ruido = np.kron(ruido, np.ones((4, 4)))[:lado, :lado]
    masc = (r + (ruido - 0.5) * 0.7) < densidad
    a = np.zeros((lado, lado, 4), np.uint8)
    oscuro, medio, claro = np.array((30, 78, 46)), np.array((52, 116, 62)), np.array((96, 168, 92))
    t = np.clip(1 - r, 0, 1)
    col = medio * (1 - t[..., None] * 0.5) + oscuro * t[..., None] * 0.5
    col += rng.normal(0, 8, (lado, lado, 1))
    a[..., :3] = np.clip(col, 0, 255).astype(np.uint8)
    a[..., 3] = np.where(masc, 255, 0)
    im = Image.fromarray(a, 'RGBA')
    d = ImageDraw.Draw(im)
    for _ in range(lado * 2):   # briznas
        x, y = int(rng.integers(0, lado)), int(rng.integers(1, lado))
        if masc[y, x]:
            d.line((x, y, x + int(rng.integers(-1, 2)), y - int(rng.integers(1, 3))), fill=tuple(claro) + (255,))
    for _ in range(lado // 8):   # alguna flor pálida o brote
        x, y = int(rng.integers(2, lado - 2)), int(rng.integers(2, lado - 2))
        if masc[y, x]:
            d.point((x, y), fill=(200, 210, 150, 255))
    return im


def grieta(rng):
    """Grieta del suelo (32 x 32): quebrada oscura con ramas y algo de musgo en ella."""
    im = Image.new('RGBA', (32, 32), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y = int(rng.integers(1, 8)), int(rng.integers(6, 26)); pts = [(x, y)]
    while x < 30:
        x, y = x + int(rng.integers(2, 6)), int(np.clip(y + rng.integers(-4, 5), 1, 30)); pts.append((x, y))
    d.line(pts, fill=(40, 54, 52, 235))
    for k in (2, 4):
        if k < len(pts):
            bx, by = pts[k]; d.line([(bx, by), (bx + int(rng.integers(-2, 3)), by + int(rng.integers(3, 7)))], fill=(48, 62, 58, 220))
    for _ in range(5):
        px, py = pts[int(rng.integers(0, len(pts)))]; d.point((px, py - 1), fill=(70, 124, 70, 230))
    return im


def veg(nombre):
    rng = np.random.default_rng(sum(map(ord, nombre)) * 29)
    if nombre.startswith('grieta'):
        return grieta(rng)
    if nombre.startswith('mata'):
        return mata(rng, 32, 0.95)
    if nombre.startswith('matojo'):
        return mata(rng, 16, 0.8)
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if nombre.startswith('musgo'):
        for _ in range(40):
            x, y = int(rng.integers(0, 16)), int(rng.integers(0, 16))
            d.point((x, y), fill=(60 + int(rng.integers(0, 30)), 120 + int(rng.integers(0, 30)), 64, 200))
        return im
    for _ in range(7):   # hojas secas
        x, y = int(rng.integers(1, 14)), int(rng.integers(1, 14))
        d.ellipse((x, y, x + 2, y + 1), fill=(120, 110, 60, 230))
    return im


def guardar_sprite(nombre, frames, w, h):
    import generar_alan as GA
    GA.escribir(nombre, frames, w, h, 0, 0)


def luz():
    """v1.1 (como la v2): degradado radial blanco para los círculos de luz; radio 64 px a escala 1, origen al centro."""
    yy, xx = np.mgrid[0:128, 0:128]
    r = np.clip(np.hypot(xx - 63.5, yy - 63.5) / 64, 0, 1)
    a = np.zeros((128, 128, 4), np.uint8)
    a[..., :3] = 255
    a[..., 3] = np.round(255 * (1 - r) ** 1.6).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')


def lienzo16(im):
    c = Image.new('RGBA', (32, 32), (0, 0, 0, 0)); c.alpha_composite(im, (8, 8)); return c


def vista():
    """docs/AMBIENTE.png: baldosas (limpia y sucia), caras de muro y vegetación, ampliadas x4."""
    tiles = [baldosa(t, s) for t in BALDOSAS for s in (False, True)]
    hoja = Image.new('RGBA', (16 * 36 + 8, 3 * 36 * 1 + 8), (20, 24, 26, 255))
    for k, t in enumerate(tiles):
        hoja.alpha_composite(t, (4 + k * 36, 4))
    for k, n in enumerate(CARAS):
        hoja.alpha_composite(cara(n), (4 + k * 36 + 8, 44 + 8))
    for k, n in enumerate(VEG):
        im = veg(n)
        hoja.alpha_composite(im if im.width == 32 else lienzo16(im), (4 + k * 36, 80))
    return hoja.resize((hoja.width * 3, hoja.height * 3), Image.NEAREST)


def main():
    caras = [cara(n) for n in CARAS]
    vegs = [veg(n) if veg(n).width == 32 else lienzo16(veg(n)) for n in VEG]
    if '--check' not in sys.argv:
        guardar_sprite('spr_tlc_cara', caras, 16, 16)
        guardar_sprite('spr_tlc_veg', vegs, 32, 32)
        import generar_alan as GA
        GA.escribir('spr_luz', [luz()], 128, 128, 64, 64)   # v1.1: luces suaves (obj_tlc_luz, scr_tlc_mapa)
        vista().convert('RGB').save(HERE.parent / 'docs' / 'AMBIENTE.png')
    print(json.dumps({'generado': '--check' not in sys.argv, 'caras': len(caras), 'vegetacion': len(vegs), 'baldosas': len(BALDOSAS)}))


if __name__ == '__main__':
    main()
