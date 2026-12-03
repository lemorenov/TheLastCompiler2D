"""v1.1, consolidación de la torre de 3 pisos: quita el piso antiguo rm_p2 y renombra las rooms a sus pisos reales.

Hasta ahora los pisos nuevos vivían en las rooms de la torre antigua de 5 pisos (rm_p5 era el Piso 3, rm_p4 el Piso 2,
etc.). Este script:
- quita rm_p2 (el antiguo «I+D y servicio médico», que ya no se visita): .yyp, .resource_order y su carpeta;
- renombra en su sitio (sin cambiar el orden de las rooms) RENOMBRAR: entradas del .yyp y del .resource_order,
  carpeta y archivo .yy de cada room;
- sustituye los nombres en el código y las herramientas (palabra completa: rm_p5_s1 no se confunde con rm_p5).
Después hay que regenerar las rooms (tools/generar_mapas.py) y el banco (tools/generar_hackeos.py).
Las partidas guardadas con los nombres antiguos se migran al cargar (tlc_save_migrar, scr_tlc_guardado).
Cerrar GameMaker antes de ejecutarlo. Uso: python tools/consolidar_torre.py [--check]
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
QUITAR = ['rm_p2']
RENOMBRAR = {
    'rm_p5': 'rm_piso3', 'rm_p5_s1': 'rm_piso3_segura',
    'rm_p4': 'rm_piso2', 'rm_p4_s2': 'rm_piso2_segura',
    'rm_p3': 'rm_piso1', 'rm_p2_s3': 'rm_piso1_segura',
    'rm_p1': 'rm_lobby',
    'rm_sotano_s4': 'rm_sotano_segura',
}
# Archivos de texto donde se sustituyen los nombres (no este script ni el histórico de rooms quitadas).
PATRONES = [(WORK / 'scripts', '*.gml'), (WORK / 'objects', '*.gml'), (RAIZ / 'tools', '*.py'), (RAIZ / 'tools', '*.cjs'),
            (RAIZ / 'tools', '*.js')]
EXCLUIR = {'consolidar_torre.py', 'quitar_rooms_antiguas.py', 'banco.py'}
_RE = re.compile(r'\b(' + '|'.join(sorted(RENOMBRAR, key=len, reverse=True)) + r')\b')


def leer(p):
    return json.loads(re.sub(r',(\s*[}\]])', r'\1', p.read_text(encoding='utf-8')))


def nuevo(nombre):
    return RENOMBRAR.get(nombre, nombre)


def ruta(nombre):
    return f'rooms/{nombre}/{nombre}.yy'


def main():
    check = '--check' in sys.argv
    yyp_p = WORK / 'TheLastCompiler2D.yyp'
    yyp = leer(yyp_p)
    yyp['resources'] = [r for r in yyp['resources'] if r['id']['name'] not in QUITAR]
    yyp['RoomOrderNodes'] = [n for n in yyp['RoomOrderNodes'] if n['roomId']['name'] not in QUITAR]
    for r in yyp['resources']:
        if r['id']['name'] in RENOMBRAR:
            r['id'] = {'name': nuevo(r['id']['name']), 'path': ruta(nuevo(r['id']['name']))}
    for n in yyp['RoomOrderNodes']:
        if n['roomId']['name'] in RENOMBRAR:
            n['roomId'] = {'name': nuevo(n['roomId']['name']), 'path': ruta(nuevo(n['roomId']['name']))}
    assert yyp['RoomOrderNodes'][0]['roomId']['name'] == 'rm_inicio', 'la primera room debe ser rm_inicio'
    orden_p = WORK / 'TheLastCompiler2D.resource_order'
    orden = leer(orden_p) if orden_p.exists() else None
    if orden is not None:
        for k, v in orden.items():
            if isinstance(v, list):
                v = [e for e in v if not (isinstance(e, dict) and e.get('name') in QUITAR)]
                for e in v:
                    if isinstance(e, dict) and e.get('name') in RENOMBRAR:
                        e['path'] = ruta(nuevo(e['name']))
                        e['name'] = nuevo(e['name'])
                orden[k] = v
    textos = []
    for carpeta, patron in PATRONES:
        for f in carpeta.rglob(patron):
            if f.name in EXCLUIR:
                continue
            t = f.read_text(encoding='utf-8')
            t2 = _RE.sub(lambda m: RENOMBRAR[m.group(1)], t)
            if t2 != t:
                textos.append((f, t2))
    if not check:
        yyp_p.write_text(json.dumps(yyp, indent=2) + '\n', encoding='utf-8', newline='\n')
        if orden is not None:
            orden_p.write_text(json.dumps(orden, indent=2) + '\n', encoding='utf-8', newline='\n')
        for q in QUITAR:
            c = WORK / 'rooms' / q
            if c.exists():
                for f in sorted(c.rglob('*'), reverse=True):
                    f.unlink() if f.is_file() else f.rmdir()
                c.rmdir()
        for viejo, n in RENOMBRAR.items():
            c = WORK / 'rooms' / viejo
            if c.exists():
                (c / f'{viejo}.yy').rename(c / f'{n}.yy')
                c.rename(WORK / 'rooms' / n)
        for f, t in textos:
            f.write_text(t, encoding='utf-8', newline='\n')
    print(json.dumps({'generado': not check, 'quitadas': QUITAR, 'renombradas': RENOMBRAR,
                      'archivos_de_texto': len(textos),
                      'rooms': [n['roomId']['name'] for n in yyp['RoomOrderNodes']]}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
