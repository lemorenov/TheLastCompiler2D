"""Tamaño de pantalla de la v1.1, igual que la v2: ventana de 1152 x 648 (16:9).

- Salas de juego (las del mapa, la cámara sigue a Alan): vista de 384 x 216 ampliada 3x, sin decimales: el pixel art
  se ve nítido.
- Salas de pantalla completa (título, prólogo y final, dibujadas en la interfaz): vista de 640 x 360.
- Interfaz (GUI): 640 x 360 (obj_gestor_partida la fija con display_set_gui_size). Es el 640 x 352 de siempre con
  8 px más abajo, para que toda la interfaz compuesta a mano siga en su sitio; en la ventana queda a 1,8x.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/pantalla.py          ajusta las salas que no genera tools/generar_mapas.py
Las salas del mapa las ajusta tools/generar_mapas.py al generarlas (usa vistas_juego).
"""
import json, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'

VENTANA = (1152, 648)
VISTA_JUEGO = (384, 216)
VISTA_COMPLETA = (640, 360)
GUI = (640, 360)
# Salas de pantalla completa (no siguen a Alan).
SALAS_COMPLETAS = ['rm_inicio', 'rm_prologo', 'rm_final']


def rd(path):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', path.read_text(encoding='utf-8')))


def _vista(v, ancho, alto):
    v['wview'], v['hview'] = ancho, alto
    v['wport'], v['hport'] = VENTANA
    v['xport'] = v['yport'] = 0
    if v.get('objectId'):
        # La cámara sigue a Alan centrado: el borde es media vista.
        v['hborder'], v['vborder'] = ancho // 2, alto // 2


def vistas_juego(d):
    """Vista 0 de una sala del mapa: 384 x 216 en la ventana de 1152 x 648 (3x)."""
    _vista(d['views'][0], *VISTA_JUEGO)
    for v in d['views'][1:]:
        v['wport'], v['hport'] = VENTANA


def vistas_completas(d):
    _vista(d['views'][0], *VISTA_COMPLETA)
    for v in d['views'][1:]:
        v['wport'], v['hport'] = VENTANA


def main():
    for sala in SALAS_COMPLETAS:
        ruta = WORK / 'rooms' / sala / (sala + '.yy')
        d = rd(ruta)
        antes = json.dumps(d['views'])
        vistas_completas(d)
        if json.dumps(d['views']) != antes:
            ruta.write_text(json.dumps(d, indent=2) + '\n', encoding='utf-8', newline='\n')
            print('ajustada', sala)
        else:
            print('sin cambios', sala)


if __name__ == '__main__':
    main()
