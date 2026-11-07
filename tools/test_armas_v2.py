"""0.75: sprites de armas de Alan v2 (estilo run and gun clasico). Estructura y coherencia; no GameMaker."""
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_armas as GAR  # noqa: E402
import generar_alan as GA  # noqa: E402

WORK = HERE.parent / 'work'
pruebas = []


def prueba(nombre):
    def deco(f):
        f(); pruebas.append(nombre)
    return deco


def rd(p):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', p.read_text(encoding='utf-8')))


sprites, puntos = GAR.todo()


@prueba('18 sprites (3 trajes x 6 armas) + fogonazo registrados, 56 x 56 con origen en los pies (28, 48)')
def _():
    yyp = (WORK / 'TheLastCompiler2D.yyp').read_text(encoding='utf-8')
    assert len(sprites) == 18
    for n in list(sprites) + ['spr_tlc_fogonazo']:
        assert f'sprites/{n}/{n}.yy' in yyp, n
    for n in sprites:
        d = rd(WORK / 'sprites' / n / (n + '.yy'))
        assert (d['width'], d['height'], d['sequence']['xorigin'], d['sequence']['yorigin']) == (56, 56, 28, 48), n
        assert len(d['frames']) == 30 and d['sequence']['length'] == 30.0, n
    f = rd(WORK / 'sprites/spr_tlc_fogonazo/spr_tlc_fogonazo.yy')
    assert (f['width'], f['height'], len(f['frames'])) == (14, 10, 3)


@prueba('Los PNG del proyecto son exactamente lo que dibuja el generador (determinista)')
def _():
    for n, fr in sprites.items():
        d = rd(WORK / 'sprites' / n / (n + '.yy'))
        for k in (0, 7, 16, 29):
            from PIL import Image
            im = Image.open(WORK / 'sprites' / n / (d['frames'][k]['name'] + '.png')).convert('RGBA')
            assert im.tobytes() == fr[k].tobytes(), (n, k)


@prueba('Cada pose tiene arma visible; apuntando arriba todo va detras del cuerpo y el canon asoma sobre la cabeza')
def _():
    for n, fr in sprites.items():
        for b in range(5):
            for anim in range(3):
                assert fr[b * 3 + anim].getbbox() or fr[15 + b * 3 + anim].getbbox(), (n, b, anim)
        assert fr[2 * 3].getbbox() is None, n + ': arriba, la capa de delante va vacia'
        if not n.endswith('cuchillo'):
            assert fr[15 + 2 * 3].getbbox()[1] < GAR.CUERPO[1] + 3, n + ': el canon sobresale de la cabeza'


@prueba('Agarres como en los clasicos: pistola a una mano extendida; largas a la cadera con dos manos')
def _():
    p = puntos
    # De lado (base der): la boca de la pistola queda a la altura del pecho; la de las largas, a la cadera.
    assert p['pistola']['der']['m'][1] < p['ak']['der']['m'][1]
    for a in ('escopeta', 'mp5', 'ak'):
        g, f = p[a]['der']['g'], p[a]['der']['f']
        assert f[0] > g[0] + 4, a + ': la mano de delante va bajo el canon'
        assert g[1] >= 40, a + ': empunadura a la cadera'
    assert 'f' not in p['pistola']['der']
    largo = {a: GAR.plantilla(a)[0].width for a in GAR.ARMAS_ORDEN}
    assert largo['cuchillo'] < largo['pistola'] < largo['magnum'] < largo['mp5'] < largo['ak']
    assert largo['ak'] >= 20, 'las largas miden unos 2/3 de Alan (32 px)'


@prueba('Script de datos: boca de cada arma y base, dentro del lienzo; casquillos donde el arma los expulsa')
def _():
    g = (WORK / 'scripts/scr_tlc_armas_datos/scr_tlc_armas_datos.gml').read_text(encoding='utf-8')
    assert g == GAR.datos_gml(puntos)
    for a in GAR.ARMAS_ORDEN:
        for b in range(5):
            m = re.search(rf'case "{a}_{b}_boca": return \[(-?[\d.]+),(-?[\d.]+)\]', g)
            assert m, (a, b)
            x, y = float(m.group(1)), float(m.group(2))
            assert -GAR.OX <= x <= GAR.CW - GAR.OX and -GAR.OY <= y <= GAR.CH - GAR.OY, (a, b, x, y)
    assert 'case "magnum_0_casquillo"' not in g, 'el revolver no expulsa casquillos'
    assert 'case "ak_0_casquillo"' in g


@prueba('Los 36 sprites provisionales y los cuerpos spr_alan2_* no cambian de forma')
def _():
    for t in GA.TRAJES:
        for e in GA.ESTADOS:
            d = rd(WORK / 'sprites' / f'spr_alan2_{t}_{e}' / f'spr_alan2_{t}_{e}.yy')
            assert (d['width'], d['height'], len(d['frames'])) == (24, 32, 16)


print(json.dumps({'passed': len(pruebas), 'type': 'Armas v2 0.75: estructura de sprites y datos; no GameMaker', 'tests': pruebas}, indent=1))
