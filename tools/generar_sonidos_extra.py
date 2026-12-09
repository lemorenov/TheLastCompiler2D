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
    if clave not in BUCLES:   # v1.1: los bucles (lluvia) ya empalman sin cortes; un fundido haria un bache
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



# ---------------------------------------------------------------------------------------------------------------
# v1.1: tormenta. La lluvia suena distinta dentro del edificio (apagada, tras los ventanales) y fuera (terraza).
# Los truenos se oyen en los dos sitios; el relampago lo dibuja obj_tlc_luz (scr_tlc_lluvia).
BUCLES = {'zumbido_servidores'}   # v1.1: el zumbido de los servidores (Piso 2) suena en bucle


def _paso_bajo(x, a):
    """Filtro paso bajo de un polo (a cerca de 1 = mas apagado)."""
    y = np.empty_like(x); v = 0.0
    for i in range(len(x)):
        v = a * v + (1 - a) * x[i]; y[i] = v
    return y


def _bucle(senal, xf):
    """Empalma el final con el principio (fundido cruzado de xf muestras): el bucle no se nota."""
    n = len(senal) - xf
    out = senal[:n].copy()
    r = np.linspace(0, 1, xf)
    out[:xf] = senal[:xf] * r + senal[n:] * (1 - r)
    return out


def _gotas(g, n, cuantas, dur_gota, fuerza):
    s = np.zeros(n)
    for _ in range(cuantas):
        i = int(g.integers(0, n - dur_gota)); k = np.arange(dur_gota)
        s[i:i + dur_gota] += g.normal(0, 1, dur_gota) * np.exp(-k / (dur_gota / 5)) * g.uniform(.2, 1) * fuerza
    return s


# v1.1: la lluvia es ahora una grabacion real (tools/agregar_lluvia.py); aqui quedan los truenos.


def _rumor(g, x, ataque, caida, a):
    r = _paso_bajo(_paso_bajo(g.normal(0, 1, len(x)), a), a)
    am = 1 + .6 * np.abs(_paso_bajo(g.normal(0, 1, len(x)), .9995) * 40)   # el retumbar que va y viene
    env = np.clip(x / ataque, 0, 1) * np.exp(-np.clip(x - ataque, 0, None) / caida)
    return r * am * env


@sonido
def trueno_cerca():
    """Rayo cercano: un chasquido seco y el retumbar largo."""
    g = np.random.default_rng(1201); x = t(6.0)
    chasquido = g.normal(0, 1, len(x)) * np.exp(-x / .05)
    chasquido = chasquido - _paso_bajo(chasquido, .8)
    return chasquido * .9 + _rumor(g, x, .25, 1.6, .985) * 30


@sonido
def trueno_lejos():
    """Trueno lejano: solo el rumor grave que crece y se apaga."""
    g = np.random.default_rng(1202); x = t(5.0)
    return _rumor(g, x, .9, 1.3, .992) * 30


@sonido
def trueno_largo():
    """Trueno que rueda de un lado a otro del cielo."""
    g = np.random.default_rng(1203); x = t(7.0)
    return _rumor(g, x, .6, 2.4, .99) * 30 + _rumor(g, x, 2.2, 1.2, .99) * 20



@sonido
def zumbido_servidores():
    """v1.1 (Piso 2): la sala de servidores. Zumbido electrico grave (50 y 100 Hz), soplido de los ventiladores y un
    pitido agudo muy bajo. Bucle de 6 s que empalma sin cortes."""
    g = np.random.default_rng(1301); n = round(RATE * 7); xf = RATE; x = np.arange(n) / RATE
    hum = np.sin(2 * np.pi * 50 * x) * .5 + np.sin(2 * np.pi * 100 * x) * .35 + np.sin(2 * np.pi * 150 * x) * .12
    hum *= 1 + .08 * np.sin(2 * np.pi * .5 * x)
    aire = _paso_bajo(g.normal(0, 1, n), .9) * 1.6
    aire *= 1 + .2 * np.sin(2 * np.pi * 7.3 * x)            # las aspas de los ventiladores
    pitido = np.sin(2 * np.pi * 3150 * x) * .03
    return _bucle(hum * .7 + aire * .5 + pitido, xf)



@sonido
def sensor_clic():
    """v1.1 (Piso 1): luz con sensor de presencia. El rele hace clic, el fluorescente parpadea con un tic-tic y arranca con
    un zumbido corto."""
    g = np.random.default_rng(1401); x = t(0.46)
    s = np.zeros(len(x))
    for ini, a in ((0.0, 1.0), (0.09, .45), (0.15, .35)):   # clic del rele y dos tics del cebador
        i = int(ini * RATE); k = np.arange(min(300, len(x) - i))
        s[i:i + len(k)] += g.normal(0, 1, len(k)) * np.exp(-k / 40) * a
    zumb = (np.sin(2 * np.pi * 100 * x) * .5 + np.sin(2 * np.pi * 200 * x) * .25) * np.clip((x - .15) / .05, 0, 1) * np.exp(-np.clip(x - .2, 0, None) / .12)
    return s * .9 + zumb * .4


@sonido
def reja_abre():
    """v1.1 (Piso 2): la reja de la jaula de racks. Golpe seco de la cerradura electrica, chirrido metalico de la reja
    al correrse y el traqueteo de la malla."""
    g = np.random.default_rng(1402); x = t(1.8)
    golpe = g.normal(0, 1, len(x)) * np.exp(-x / .03) + np.sin(2 * np.pi * 90 * x) * np.exp(-x / .08) * .8
    f = 700 + 500 * np.sin(2 * np.pi * .9 * x) + 120 * np.sin(2 * np.pi * 13 * x)      # chirrido que sube y baja
    fase = 2 * np.pi * np.cumsum(f) / RATE
    env = np.clip((x - .25) / .1, 0, 1) * np.exp(-np.clip(x - .35, 0, None) / .6)
    chirrido = (np.sin(fase) + .4 * np.sin(2.01 * fase)) * env * .35
    traqueteo = _gotas(g, len(x), 14, 220, .6) * np.clip((x - .3) / .2, 0, 1) * np.exp(-np.clip(x - .4, 0, None) / .7)
    return golpe * .9 + chirrido + traqueteo


@sonido
def paso_eco():
    """v1.1 (parqueadero): el eco de un paso en el hormigon. Empieza tras un silencio corto y repite el golpe tres
    veces, cada vez mas lejos y mas apagado (se suma al paso normal)."""
    g = np.random.default_rng(1403); x = t(0.9)
    golpe = _paso_bajo(g.normal(0, 1, 900) * np.exp(-np.arange(900) / 120), .6)
    s = np.zeros(len(x))
    for ini, a, filtro in ((0.11, .55, .75), (0.27, .32, .85), (0.46, .18, .92)):
        i = int(ini * RATE); s[i:i + len(golpe)] += _paso_bajo(golpe, filtro) * a
    return s


@sonido
def gota():
    """v1.1 (parqueadero): una gota que cae en un charco, con su pequeno eco."""
    g = np.random.default_rng(1404); x = t(0.7)
    f = 1100 + 1500 * np.clip(x / .04, 0, 1)                   # el «plic» sube de tono
    plic = np.sin(2 * np.pi * np.cumsum(f) / RATE) * np.exp(-x / .025)
    s = plic.copy()
    for ret, a in ((.12, .35), (.25, .15)):
        i = int(ret * RATE); s[i:] += plic[:len(x) - i] * a
    return s + g.normal(0, 1, len(x)) * np.exp(-x / .01) * .1



@sonido
def leo_grito():
    """v1.1 (Piso 1): el grito de Leo que sube por el hueco del ascensor. Una voz que se rompe: tono que sube y se
    quiebra, aspera, con el eco metalico del hueco."""
    g = np.random.default_rng(1501); x = t(2.2)
    f0 = 220 + 260 * np.clip(x / .6, 0, 1) - 140 * np.clip((x - 1.0) / .8, 0, 1) + 18 * np.sin(2 * np.pi * 7 * x)
    fase = 2 * np.pi * np.cumsum(f0) / RATE
    voz = sum(np.sin(k * fase) / k for k in range(1, 9))                       # rica en armonicos, como una garganta
    voz *= 1 + .5 * _paso_bajo(g.normal(0, 1, len(x)), .97) * 8                # aspereza
    env = np.clip(x / .15, 0, 1) * np.exp(-np.clip(x - 1.2, 0, None) / .35)
    seco = _paso_bajo(voz * env, .55)
    s = seco.copy()
    for ret, a in ((.09, .45), (.19, .3), (.31, .18)):                         # el hueco del ascensor
        i = int(ret * RATE); s[i:] += _paso_bajo(seco[:len(x) - i], .8) * a
    return s


@sonido
def leo_grunido():
    """v1.1 (lobby): el gruñido que sube por el acceso de mantenimiento al activar el monumento. Grave, largo y
    entrecortado, con la respiración rasposa."""
    g = np.random.default_rng(1502); x = t(2.6)
    f0 = 70 + 12 * np.sin(2 * np.pi * 1.3 * x) + 6 * g.normal(0, 1, len(x)).cumsum() / np.sqrt(len(x))
    fase = 2 * np.pi * np.cumsum(f0) / RATE
    tono = sum(np.sin(k * fase) / k for k in range(1, 7))
    raspa = _paso_bajo(g.normal(0, 1, len(x)), .9) * 3
    am = .6 + .4 * np.abs(np.sin(2 * np.pi * 2.2 * x))                         # entrecortado
    env = np.clip(x / .3, 0, 1) * np.exp(-np.clip(x - 1.8, 0, None) / .4)
    return _paso_bajo((tono + raspa) * am * env, .7)


if __name__ == '__main__':
    for clave, f in SONIDOS.items():
        guardar(clave, f())
    print('Sonidos:', ', '.join(SONIDOS))
