"""Plantilla común del mapa v3 «La Torre» (0.77).

Petición del usuario (4 nov):
- Ascensores en la parte central superior de los 5 pisos.
- Oficinas que se hackean repartidas por el piso, no juntas.
- Sin el gran vacío negro del atrio.
- Planta baja con contenido y despacho del director en un lugar natural.

Todos los pisos miden 128 x 58 baldosas (16 px) y comparten la estructura vertical, como un edificio real:
    filas 1-13   oficinas norte (fachada)          | núcleo arriba al centro (x 50-70)
    filas 15-18  pasillo norte
    filas 20-37  banda central (cada piso con su topología)
    filas 39-42  pasillo sur
    filas 44-56  oficinas sur (fachada) | escalera de servicio 524 (x 91-106) en la misma caja en todos los pisos

Núcleo superior central:
    EVAC  (50, 1, 6, 13)  escalera de evacuación (bloque), puerta al pasillo norte.
    ASC   (57, 4, 14, 10) vestíbulo de ascensores, abierto al pasillo norte; batería de 3 ascensores en el muro norte.
"""


def M(x, y, w, h, tipo, solido=True):
    return (x, y, w, h, tipo, solido)


W, H = 128, 58
NUCLEO = [
    ('EVAC', 'Escalera de evacuacion', (50, 1, 6, 13), 'evacuacion_s'),
    ('ASCB', 'Ascensores A1-A3', (57, 1, 14, 3), 'ascensores_n'),
]
ZONA_ASC = ('ASC', 'Vestibulo de ascensores', (57, 4, 14, 10), 'marmol', '')
VANOS_NUCLEO = [(59, 14, 10, 1)]           # vestíbulo de ascensores <-> pasillo norte (abierto)
ESCALERA_SERVICIO = (91, 44, 16, 13)       # misma caja de escalera en cada piso
VANO_SERVICIO = (95, 43, 6, 1)
PASILLO_N = ('PN', 'Pasillo norte', (1, 15, 126, 4), 'pasillo', '')
PASILLO_S = ('PS', 'Pasillo sur', (1, 39, 126, 4), 'pasillo', '')
# Llamar al ascensor (sin energía) y escalera de evacuación: elementos en el vestíbulo y en el pasillo norte.
ASC_X, ASC_Y = 64 * 16, 5 * 16 + 8        # frente a la batería de ascensores
EVAC_X, EVAC_Y = 52 * 16 + 8, 16 * 16      # frente a la puerta de la evacuación, en el pasillo norte


def muebles_asc():
    """Vestíbulo de ascensores: bancos, plantas, pantalla de planta y papelera."""
    return [M(58, 11, 1, 1, 'planta'), M(69, 11, 1, 1, 'planta'), M(60, 9, 3, 1, 'banco_vest'), M(65, 9, 3, 1, 'banco_vest')]


def elemento_ascensor(piso):
    return (f'{piso}_ascensor', 'ascensor', ASC_X, ASC_Y, 'Llamar al ascensor')
