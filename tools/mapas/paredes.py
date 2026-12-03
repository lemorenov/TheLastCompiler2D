"""Decoración de pared (0.79): ventanas en la fachada, cuadros, relojes, pizarras, rejillas, señales y sangre.

Se coloca sobre la cara de los muros que quedan encima de cada sala (fila y-1) y se dibuja DESPUÉS de los
muros (spr_tlc_pared). Determinista. Nunca encima de puertas ni vanos. Devuelve [x_px, y_px, nombre].
"""
import random

T = 16
# Orden de spr_tlc_pared (lo dibuja tools/generar_objetos.py): solo añadir al final.
PARED = ['ventana_i', 'ventana_d', 'cuadro', 'cuadro_torcido', 'reloj', 'pizarra_codigo', 'corcho', 'rejilla', 'extintor',
         'salida', 'grieta', 'sangre_pared', 'mano_pared', 'aplique', 'persiana', 'senal_bio']
POR_SUELO = {
    'moqueta_azul': ['cuadro', 'reloj', 'corcho', 'pizarra_codigo', 'aplique', 'cuadro_torcido'],
    'moqueta_gris': ['cuadro', 'reloj', 'corcho', 'aplique', 'cuadro_torcido', 'persiana'],
    'moqueta_roja': ['cuadro', 'aplique', 'cuadro_torcido', 'reloj'],
    'madera': ['cuadro', 'aplique', 'reloj', 'cuadro_torcido'],
    'vinilo': ['corcho', 'pizarra_codigo', 'reloj', 'cuadro', 'extintor'],
    'tecnico': ['rejilla', 'extintor', 'senal_bio', 'rejilla'],
    'rejilla': ['rejilla', 'extintor'],
    'clinico': ['senal_bio', 'corcho', 'extintor', 'reloj'],
    'baldosa': ['rejilla', 'extintor'],
    'hormigon': ['rejilla', 'extintor', 'grieta', 'senal_bio'],
    'asfalto': ['rejilla', 'extintor', 'grieta', 'salida'],
    'marmol': ['cuadro', 'aplique', 'reloj', 'salida'],
    'pasillo': ['extintor', 'aplique', 'cuadro', 'salida', 'rejilla', 'cuadro_torcido'],
    'exterior': ['aplique'],
    'seguridad': ['reloj', 'corcho'],
}
HORROR = ['sangre_pared', 'mano_pared', 'grieta']
SIN_HORROR = {('rm_piso3', 'OFA')}   # v1.1: la oficina de Alan (plano fiel)


def paredes(piso, g):
    w, h = piso['w'], piso['h']
    prohibido = set()
    for _z, x, fila, _t, _l in piso['puertas']:
        prohibido |= {(xx, fila) for xx in range(x - 1, x + 3)}
    for (vx, vy, vw, vh) in piso['vanos']:
        prohibido |= {(xx, yy) for yy in range(vy - 1, vy + vh + 1) for xx in range(vx - 1, vx + vw + 1)}
    sal, usados = [], set()
    for zid, _n, (zx, zy, zw, zh), suelo, sec in piso['zonas']:
        if sec or suelo not in POR_SUELO or zy < 1:
            continue
        R = random.Random(f"pared/{piso['room']}/{zid}")
        fila = zy - 1
        fachada = fila == 0 and piso['piso'] != 'S1'   # el sotano no tiene ventanas
        horror = (piso['room'], zid) not in SIN_HORROR and not piso['segura']
        x = zx + R.randint(0, 2)
        while x < zx + zw:
            ok = lambda xx: 0 <= xx < w and g[fila][xx] == '#' and (xx, fila) not in prohibido and (xx, fila) not in usados
            if fachada and x + 1 < zx + zw and ok(x) and ok(x + 1) and R.random() < 0.7:
                sal += [[x * T, fila * T, 'ventana_i'], [(x + 1) * T, fila * T, 'ventana_d']]
                usados |= {(x, fila), (x + 1, fila)}
                x += R.randint(4, 6)
                continue
            if ok(x) and R.random() < 0.5:
                lista = POR_SUELO[suelo] + (HORROR if horror and R.random() < 0.25 else [])
                sal.append([x * T, fila * T, lista[R.randrange(len(lista))]])
                usados.add((x, fila))
                x += R.randint(3, 6)
            else:
                x += 1
    return sal
