"""v1.1, fase 3: quita las 21 rooms antiguas (las de 640 x 352 de la 0.57 y las de pruebas).

Todo el recorrido es el mapa v2 (tools/mapas): P5-P1, sótano, despacho del director y salas seguras. Las rooms
antiguas ya no se alcanzaban desde ninguna salida y solo sumaban código muerto (scr_tlc_visual, scr_tlc_mundo,
scr_tlc_fase2...). El código GML que las nombraba se limpió aparte; este script quita los recursos:
- sus entradas en el .yyp (resources y RoomOrderNodes) y en el .resource_order;
- sus carpetas en work/rooms.

Cerrar GameMaker antes de ejecutarlo. Uso: python tools/quitar_rooms_antiguas.py [--check]
"""
import json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
ANTIGUAS = ['rm_almacen', 'rm_cafeteria', 'rm_cuarentena', 'rm_datos', 'rm_enfermeria', 'rm_escaleras',
            'rm_hemeroteca', 'rm_infraestructura', 'rm_laboratorio', 'rm_mantenimiento', 'rm_oficina_alan',
            'rm_parqueadero', 'rm_pasillo', 'rm_pruebas', 'rm_recepcion', 'rm_reuniones', 'rm_security',
            'rm_vestuarios', 'rm_vigilancia', 'rm_prototipo', 'rm_revision_alan']


def leer(p):
    return json.loads(re.sub(r',(\s*[}\]])', r'\1', p.read_text(encoding='utf-8')))


def main():
    check = '--check' in sys.argv
    yyp_p = WORK / 'TheLastCompiler2D.yyp'
    yyp = leer(yyp_p)
    antes = len(yyp['resources'])
    yyp['resources'] = [r for r in yyp['resources'] if r['id']['name'] not in ANTIGUAS]
    yyp['RoomOrderNodes'] = [n for n in yyp['RoomOrderNodes'] if n['roomId']['name'] not in ANTIGUAS]
    assert yyp['RoomOrderNodes'][0]['roomId']['name'] == 'rm_inicio', 'la primera room debe ser rm_inicio'
    quitados = antes - len(yyp['resources'])
    orden_p = WORK / 'TheLastCompiler2D.resource_order'
    orden = leer(orden_p) if orden_p.exists() else None
    if orden is not None:
        for k, v in orden.items():
            if isinstance(v, list):
                orden[k] = [e for e in v if not (isinstance(e, dict) and e.get('name') in ANTIGUAS)]
    carpetas = [WORK / 'rooms' / r for r in ANTIGUAS if (WORK / 'rooms' / r).exists()]
    if not check:
        yyp_p.write_text(json.dumps(yyp, indent=2) + '\n', encoding='utf-8', newline='\n')
        if orden is not None:
            orden_p.write_text(json.dumps(orden, indent=2) + '\n', encoding='utf-8', newline='\n')
        for c in carpetas:
            shutil.rmtree(c)
    print(json.dumps({'generado': not check, 'recursos_quitados': quitados, 'carpetas': len(carpetas),
                      'rooms_que_quedan': [n['roomId']['name'] for n in yyp['RoomOrderNodes']]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
