"""v1.1, fase 2 (la amenaza): munición y curación escasas. Se aplica al generar los pisos (generar_mapas.py).

Antes había unas 520 balas para unos 50 infectados que caen con dos tiros: sobraba casi todo y el juego era de
acción. Ahora cada piso trae entre el 80 % y el 140 % de lo que haría falta para matar a sus infectados (dos
tiros de pistola, uno de escopeta o de Magnum), sin contar lo que piden el director y Leo: hay que elegir a quién
disparar y esquivar, correr o esconderse del resto.

- El MP5 y el AK salen de la campaña (el AK sigue como extra tras el final). Su munición pasa a balas de pistola,
  en mucha menor cantidad.
- Las curas sueltas se quedan en una por sitio; los botiquines no cambian.
Los identificadores de cada objeto no cambian: las partidas guardadas siguen sabiendo qué se recogió.
"""

# Fracción que se conserva de cada munición (redondeando, con un mínimo).
FACTOR = {'balas': 0.17, 'cartuchos': 0.34, 'balas_magnum': 0.25}
MINIMO = {'balas': 2, 'cartuchos': 1, 'balas_magnum': 1}
# Munición de armas que ya no están en la campaña: se convierte en balas de pistola.
CONVERTIR = {'balas_mp5': ('balas', 0.06), 'balas_ak': ('balas', 0.06)}
QUITAR = {'mp5', 'ak'}

ETIQUETA = {'balas': 'Recoger municion x{n}', 'cartuchos': 'Recoger cartuchos x{n}',
            'balas_magnum': 'Recoger municion Magnum x{n}', 'cura': 'Recoger venda'}


def cantidad(item, n):
    """(item, n) tras aplicar la escasez; None si el objeto sale del juego."""
    if item in QUITAR:
        return None
    if item in CONVERTIR:
        item, f = CONVERTIR[item]
        return item, max(MINIMO[item], round(n * f))
    if item in FACTOR:
        return item, max(MINIMO[item], round(n * FACTOR[item]))
    if item == 'cura':
        return item, 1
    return item, n


def elemento(e):
    """Un elemento del piso (tupla de tools/mapas/*.py). Devuelve la tupla ajustada o None si se quita."""
    e = list(e)
    if len(e) < 7 or e[1] != 'pickup':
        return tuple(e)
    r = cantidad(e[5], e[6])
    if r is None:
        return None
    item, n = r
    if (item, n) != (e[5], e[6]):
        e[5], e[6] = item, n
        if item in ETIQUETA:
            e[4] = ETIQUETA[item].format(n=n)
    return tuple(e)


def objeto(o):
    """Un contenedor (obj_cajon_llave) con botín 'caja:item:n' o 'cajon:item:n'."""
    o = list(o)
    if len(o) >= 4 and isinstance(o[3], str) and o[3].count(':') == 2:
        tipo, item, n = o[3].split(':')
        r = cantidad(item, int(n))
        if r is None:
            r = ('balas', MINIMO['balas'])
        o[3] = f'{tipo}:{r[0]}:{r[1]}'
    return tuple(o)
