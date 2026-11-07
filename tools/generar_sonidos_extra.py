"""Sonidos nuevos desde la 0.74 (0.83: papel, pagina y pitido de los documentos; 0.84: sonidos del miedo constante), en el formato de GameMaker 2024.

generate_audio.py es de una version anterior: al ejecutarlo reescribe el .yyp y los .yy de los sonidos
en un formato antiguo. Los sonidos nuevos se generan aqui: el WAV es procedural y determinista, el .yy
se copia del de snd_tlc_cuchillo y el recurso se registra conservando el formato del .yyp.

Uso (desde la carpeta que contiene work/ y tools/):  python tools/generar_sonidos_extra.py
"""
import sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from generar_mapas import WORK, registrar_recurso  # noqa: E402

RATE = 22050


def t(dur):
    return np.arange(round(RATE * dur)) / RATE


def guardar(clave, senal):
    nombre = 'snd_tlc_' + clave
    carpeta = WORK / 'sounds' / nombre
    carpeta.mkdir(parents=True, exist_ok=True)
    senal = senal - np.mean(senal)
    fade = min(220, len(senal) // 4)
    senal[:fade] *= np.linspace(0, 1, fade)
    senal[-fade:] *= np.linspace(1, 0, fade)
    senal = senal / max(1, np.max(np.abs(senal)) / .65)
    with wave.open(str(carpeta / (nombre + '.wav')), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE)
        f.writeframes((senal * 32767).astype('<i2').tobytes())
    plantilla = (WORK / 'sounds/snd_tlc_cuchillo/snd_tlc_cuchillo.yy').read_text(encoding='utf-8')
    yy = plantilla.replace('snd_tlc_cuchillo', nombre).replace('"duration":0.18,', f'"duration":{round(len(senal) / RATE, 3)},')
    (carpeta / (nombre + '.yy')).write_text(yy, encoding='utf-8', newline='\n')
    registrar_recurso(nombre, f'sounds/{nombre}/{nombre}.yy')


SONIDOS = {}


def sonido(f):
    SONIDOS[f.__name__] = f
    return f


@sonido
def papel():
    """0.83: coger un papel. Roce de papel: ruido filtrado con dos o tres crujidos."""
    x = t(.32); g = np.random.default_rng(831)
    ruido = np.convolve(g.normal(0, 1, len(x)), np.ones(3) / 3, 'same')
    env = np.exp(-((x - .08) / .06) ** 2) + .7 * np.exp(-((x - .2) / .05) ** 2)
    cruj = np.zeros(len(x))
    for c in (.05, .12, .21):
        i = int(c * RATE); cruj[i:i + 60] += g.normal(0, 1.4, 60) * np.exp(-np.arange(60) / 12)
    return (ruido * env * .5 + cruj * .6) * .7


@sonido
def pagina():
    """0.83: pasar pagina. Barrido corto de papel que sube y baja."""
    x = t(.22); g = np.random.default_rng(832)
    ruido = g.normal(0, 1, len(x)) - np.convolve(g.normal(0, 1, len(x)), np.ones(6) / 6, 'same')
    return ruido * np.sin(np.pi * x / .22) ** 2 * .55


@sonido
def pitido():
    """0.83: pantalla o movil que se enciende. Pitido electronico breve con zumbido."""
    x = t(.2)
    tono = np.sin(2 * np.pi * 1320 * x) * (x < .07) + np.sin(2 * np.pi * 1760 * x) * ((x > .09) & (x < .15))
    zumbido = np.sin(2 * np.pi * 60 * x) * .15
    return (tono * .35 + zumbido) * np.exp(-x * 4)


# ---------------------------------------------------------------------------
# 0.84: miedo constante (scr_tlc_miedo). Sustos lejanos, latido, respiracion y fallos electricos.
# ---------------------------------------------------------------------------
def _grave(x, f0, caida=0.0):
    return np.sin(2 * np.pi * (f0 * x - caida * x * x))


def _filtro(r, n):
    return np.convolve(r, np.ones(n) / n, 'same')


@sonido
def golpes():
    """Tres golpes sordos contra una puerta, lejos."""
    x = t(1.6); g = np.random.default_rng(841); s = np.zeros(len(x))
    for k, c in enumerate((.05, .5, .82)):
        i = int(c * RATE); n = int(.32 * RATE); y = np.arange(n) / RATE
        s[i:i + n] += (_grave(y, 58, 40) * .9 + _filtro(g.normal(0, 1, n), 9) * .6) * np.exp(-y * 14) * (1 - .15 * k)
    return _filtro(s, 4) * .9


@sonido
def arrastre():
    """Algo metalico que se arrastra por el suelo en otra sala."""
    x = t(2.2); g = np.random.default_rng(842)
    r = _filtro(g.normal(0, 1, len(x)), 5)
    chirr = np.sin(2 * np.pi * (310 + 40 * np.sin(x * 3)) * x) * .25
    env = np.clip(np.sin(np.pi * x / 2.2), 0, 1) ** .7 * (0.7 + 0.3 * np.sin(x * 23) ** 2)
    return (r * .6 + chirr) * env * .7


@sonido
def gemido():
    """Gemido grave y largo, sin palabras: formantes que bajan."""
    x = t(2.0); g = np.random.default_rng(843)
    f = 120 - 28 * x
    voz = np.sin(2 * np.pi * np.cumsum(f) / RATE)
    voz = voz + .5 * np.sin(2 * np.pi * np.cumsum(f * 2.02) / RATE) + .25 * np.sin(2 * np.pi * np.cumsum(f * 3.1) / RATE)
    aire = _filtro(g.normal(0, 1, len(x)), 3) * .25
    env = np.clip(x / .35, 0, 1) * np.clip((2.0 - x) / .7, 0, 1)
    return (voz * .5 + aire) * env * (1 + .2 * np.sin(x * 7)) * .6


@sonido
def cristal():
    """Un cristal que se rompe lejos y unos trozos que caen."""
    x = t(1.1); g = np.random.default_rng(844); s = g.normal(0, 1, len(x)) * np.exp(-x * 9) * .7
    for k in range(9):
        i = int((.05 + g.random() * .9) * RATE); n = int(.06 * RATE); y = np.arange(n) / RATE
        s[i:i + n] += np.sin(2 * np.pi * (2400 + g.random() * 2600) * y) * np.exp(-y * 70) * (.5 - .03 * k)
    return s * .6


@sonido
def susurro():
    """Susurro: aire con silabas moduladas, casi ininteligible."""
    x = t(1.4); g = np.random.default_rng(845)
    r = g.normal(0, 1, len(x)) - _filtro(g.normal(0, 1, len(x)), 7)
    silabas = np.clip(np.sin(2 * np.pi * 3.3 * x) * np.sin(2 * np.pi * .6 * x + .5), 0, 1)
    return r * silabas * np.clip((1.4 - x) / .4, 0, 1) * .45


@sonido
def latido():
    """Un latido (dos golpes graves): se repite mas rapido con la tension."""
    x = t(.5); s = np.zeros(len(x))
    for c, a in ((0, 1), (.17, .7)):
        i = int(c * RATE); n = int(.16 * RATE); y = np.arange(n) / RATE
        s[i:i + n] += _grave(y, 52, 60) * np.exp(-y * 22) * a
    return s * .9


@sonido
def respiracion():
    """Respiracion entrecortada de Alan: inspirar y espirar."""
    x = t(1.5); g = np.random.default_rng(846)
    r = _filtro(g.normal(0, 1, len(x)), 4)
    env = np.exp(-((x - .3) / .17) ** 2) * .8 + np.exp(-((x - .95) / .25) ** 2)
    return r * env * .5


@sonido
def zumbido():
    """Fluorescente que falla: zumbido electrico con chasquidos."""
    x = t(.9); g = np.random.default_rng(847)
    z = np.sign(np.sin(2 * np.pi * 120 * x)) * .3 + np.sin(2 * np.pi * 240 * x) * .2
    corte = (g.random(len(x) // 400 + 1) > .35).repeat(400)[:len(x)]
    clic = np.zeros(len(x))
    for c in (.0, .31, .58):
        i = int(c * RATE); clic[i:i + 90] += g.normal(0, 1, 90) * np.exp(-np.arange(90) / 15)
    return (z * corte + clic * .8) * .5


@sonido
def chirrido():
    """Una puerta que se abre sola, despacio."""
    x = t(1.3); f = 520 + 180 * np.sin(x * 2.4) + 60 * np.sin(x * 17)
    s = np.sin(2 * np.pi * np.cumsum(f) / RATE) * (0.6 + 0.4 * np.sin(x * 31) ** 2)
    return s * np.clip(x / .2, 0, 1) * np.clip((1.3 - x) / .3, 0, 1) * .35


if __name__ == '__main__':
    for clave, f in SONIDOS.items():
        guardar(clave, f())
    print('Sonidos:', ', '.join(SONIDOS))
