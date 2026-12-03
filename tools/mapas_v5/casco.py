"""Mapa v5 (propuesta, 23 nov 2026): la torre con 3 pisos, lobby y parqueadero, todos sobre el casco del plano del
piso 5 que aportó el usuario («Piso 5 / Dirección Ejecutiva»). AÚN NO ENTRA EN EL JUEGO: primero se aprueban los planos
(propuesta inicial, ya sustituida por los planos de cada nivel: tools/vista_plano_piso.py).

Casco común (60 x 46 baldosas de 16 px, unas 2,5 x 3,4 pantallas), igual en todos los niveles como en un edificio real:

    NO  oficina noroeste      NC  sala grande norte (juntas)      NE  esquina noreste (presidencia)   [SEC] secreta
    ---------------------------- pasillo norte (PN) ----------------------------------------------------------
    TO  MO1 oficina oeste     CL [ASCENSORES] CR                  ME1 oficina este                     TE
    ESC MO2 oficina suroeste     PLAZA central (logo, plantas)    ME2 oficina sureste
    ---------------------------- pasillo sur (PS) ------------------------------------------------------------
        SO  baños / sala      SC  terraza o sala sur               SE  baños / sala

- ESC: escalera de emergencia, en el ala oeste (como en el plano). Es la única que funciona: no hay energía.
- La plaza central se abre al pasillo sur; en el piso 3 sus puertas de cristal dan a la terraza al aire libre.
- Las puertas van en los muros horizontales (filas 10, 14, 33 y 37); las del ascensor, en el muro norte de la plaza.
"""
T = 16
W, H = 60, 46


def M(x, y, w, h, tipo, solido=True):
    return (x, y, w, h, tipo, solido)


def P(tx, ty):
    return tx * T + 8, ty * T + 8


# Huecos de sala: rectángulo y puerta (x, fila) por defecto.
HUECOS = {
    'NO': ((10, 1, 12, 9), (15, 10)),
    'NC': ((24, 1, 16, 9), (31, 10)),
    'NE': ((42, 1, 12, 9), (47, 10)),
    'MO1': ((10, 15, 12, 8), (15, 14)),
    'MO2': ((10, 25, 12, 8), (15, 33)),
    'ME1': ((42, 15, 12, 8), (47, 14)),
    'ME2': ((42, 25, 12, 8), (47, 33)),
    'SO': ((6, 38, 14, 7), (12, 37)),
    'SC': ((23, 38, 18, 7), (31, 37)),
    'SE': ((44, 38, 14, 7), (50, 37)),
}
SECRETA = (55, 1, 3, 9)            # detrás del muro este de NE
MURO_SECRETO = (54, 4, 1, 2)
PASILLOS = [
    ('PN', 'Pasillo norte', (6, 11, 52, 3), 'pasillo', ''),
    ('TO', 'Pasillo oeste', (6, 14, 3, 20), 'pasillo', ''),
    ('TE', 'Pasillo este', (55, 14, 3, 20), 'pasillo', ''),
    ('PS', 'Pasillo sur', (6, 34, 52, 3), 'pasillo', ''),
    ('CL', 'Paso oeste de los ascensores', (23, 14, 3, 4), 'pasillo', ''),
    ('CR', 'Paso este de los ascensores', (38, 14, 3, 4), 'pasillo', ''),
]
PLAZA = ('PLZ', 'Plaza de los ascensores', (23, 18, 18, 16), 'marmol', '')
ESCALERA = ('ESC', 'Escalera de emergencia', (1, 20, 4, 8), 'hormigon', '')
ASCENSORES = ('ASCB', 'Ascensores A1-A2', (27, 15, 10, 3), 'ascensores_n')
VANOS = [(5, 22, 1, 3)]            # escalera de emergencia <-> pasillo oeste
SUBIR, BAJAR = P(2, 21), P(3, 26)
LLEGA_DE_ARRIBA, LLEGA_DE_ABAJO = P(2, 23), P(3, 24)
ASCENSOR = P(31, 19)


def piso(room, nombre, piso_id, regla, tinte, salas, extra_zonas=(), puertas_extra=(), secreta=None, **resto):
    """salas: {hueco: (id, nombre, suelo, tipo_puerta, llave)}; tipo_puerta None = sin puerta (sala abierta o atrancada)."""
    zonas = list(PASILLOS) + [PLAZA, ESCALERA] + list(extra_zonas)
    puertas = []
    for hueco, (zid, zn, suelo, tipo, llave) in salas.items():
        rect, (dx, fila) = HUECOS[hueco]
        zonas.append((zid, zn, rect, suelo, ''))
        if tipo:
            puertas.append((zid, dx, fila, tipo, llave))
    muros_secretos = []
    if secreta:
        sid, sn, suelo, clave = secreta
        zonas.append((sid, sn, SECRETA, suelo, clave))
        muros_secretos.append((MURO_SECRETO, clave))
    d = {'room': room, 'w': W, 'h': H, 'piso': piso_id, 'nombre': nombre, 'regla': regla, 'tinte': tinte,
         'segura': False, 'padre': '', 'zonas': zonas, 'bloques': [ASCENSORES] + list(resto.pop('bloques', [])),
         'vanos': list(VANOS), 'puertas': puertas + list(puertas_extra), 'muros_secretos': muros_secretos,
         'muebles': [], 'elementos': [], 'objetos': [], 'enemigos': [], 'luces': []}
    d.update(resto)
    return d


def escalera(prefijo, arriba=None, abajo=None, requiere=''):
    out = []
    if arriba:
        out.append((f'{prefijo}_subir', 'salida', *SUBIR, f'Subir a {arriba[1]}', '', 1, arriba[0], *LLEGA_DE_ABAJO, ''))
    if abajo:
        out.append((f'{prefijo}_bajar', 'salida', *BAJAR, f'Bajar a {abajo[1]}', '', 1, abajo[0], *LLEGA_DE_ARRIBA, requiere))
    return out
