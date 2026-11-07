"""Banco de hackeos: tools/hackeos/banco.py -> work/scripts/scr_tlc_banco/scr_tlc_banco.gml.

Uso (desde la carpeta que contiene work/ y tools/):
    python tools/generar_hackeos.py           valida, genera y registra el script
    python tools/generar_hackeos.py --check   solo valida el banco
    python tools/generar_hackeos.py --doc BANCO.md   escribe el listado legible por semestre

La validacion revisa estructura, longitudes (caben en la terminal de 600 px), ASCII y que las respuestas
alternativas no se confundan. No comprueba que las preguntas sean correctas: eso es revision humana.
"""
import json, sys, textwrap, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from hackeos.malla import TEMAS, TEMAS_SALA  # noqa: E402  (0.73: banco organizado por la malla)
from generar_mapas import WORK, gml, registrar_script  # noqa: E402

NIVELES = 4
POR_NIVEL = 5
ANCHO_LINEA = 70      # caracteres aproximados por linea en 560 px con la fuente por defecto
MAX_LINEAS = 6        # alto reservado para el enunciado
MAX_OPCION = 66
SIMBOLOS = ',;()=<>+-*/[]{}:!&|'


def normalizar(texto):
    """Espejo de tlc_hack_normalizar (scr_generar_hackeo.gml). Mantener ambos iguales."""
    s = ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')
    s = s.lower().strip().replace('"', "'")
    while '  ' in s:
        s = s.replace('  ', ' ')
    for c in SIMBOLOS:
        s = s.replace(' ' + c, c).replace(c + ' ', c)
    while s.endswith(';'):
        s = s[:-1].rstrip()
    return s


def lineas(texto):
    return sum(max(1, len(textwrap.wrap(p, ANCHO_LINEA))) for p in texto.split('\n'))


def validar():
    errores = []

    def check(ok, msg):
        if not ok:
            errores.append(msg)

    ids = [t['id'] for t in TEMAS]
    check(len(TEMAS) == 23, f'Se esperaban 23 materias de la malla y hay {len(TEMAS)}')
    for sem in range(1, 10):
        check(any(t['semestre'] == sem for t in TEMAS), f'El semestre {sem} no tiene materias')
    for t in TEMAS:
        check(t['nombre'].isascii() and len(t['nombre']) <= 56, f"{t['id']}: nombre no ASCII o largo")
    # Si el semestre elegido no cubre ninguna materia del piso, el juego usa cualquier materia permitida.
    check(len(ids) == len(set(ids)), 'IDs de materia repetidos')
    for sala, lista in TEMAS_SALA.items():
        for t in lista:
            check(t in ids, f'{sala}: materia desconocida {t}')
    preguntas = set()
    resumen = {}
    for t in TEMAS:
        check(len(t['niveles']) == NIVELES, f"{t['id']}: {len(t['niveles'])} niveles")
        cuenta = {'seleccion': 0, 'orden': 0, 'terminal': 0}
        for n, nivel in enumerate(t['niveles']):
            check(len(nivel) == POR_NIVEL, f"{t['id']} nivel {n}: {len(nivel)} preguntas")
            check({q['modo'] for q in nivel} == {'seleccion', 'orden', 'terminal'},
                  f"{t['id']} nivel {n}: debe mezclar seleccion, orden y terminal")
            for i, q in enumerate(nivel):
                donde = f"{t['id']}[{n}][{i}]"
                cuenta[q['modo']] += 1
                textos = [q['pregunta'], q['pista'], q['explicacion']] + q.get('opciones', []) + \
                    [q.get('solucion', '')] + q.get('acepta', [])
                for s in textos:
                    check(s.isascii(), f'{donde}: texto no ASCII: {s[:40]}')
                check(q['pista'].strip() != '' and q['explicacion'].strip() != '', f'{donde}: falta pista o explicacion')
                check(lineas(q['pregunta']) <= MAX_LINEAS, f'{donde}: enunciado demasiado largo ({lineas(q["pregunta"])} lineas)')
                check(lineas(q['explicacion']) <= 4, f'{donde}: explicacion demasiado larga')
                check(lineas(q['pista']) <= 2, f'{donde}: pista demasiado larga')
                check(q['pregunta'] not in preguntas, f'{donde}: pregunta repetida')
                preguntas.add(q['pregunta'])
                if q['modo'] == 'seleccion':
                    ops = q['opciones']
                    check(len(ops) == 4, f'{donde}: la seleccion necesita 4 opciones')
                    check(len(set(ops)) == len(ops), f'{donde}: opciones repetidas')
                    for o in ops:
                        check(len(o) <= MAX_OPCION, f'{donde}: opcion larga: {o}')
                elif q['modo'] == 'orden':
                    ops = q['opciones']
                    check(3 <= len(ops) <= 4, f'{donde}: ordenar necesita 3 o 4 pasos')
                    check(len(set(ops)) == len(ops), f'{donde}: pasos repetidos')
                    for o in ops:
                        check(len(o) <= MAX_OPCION, f'{donde}: paso largo: {o}')
                else:
                    sol = q['solucion']
                    check(0 < len(sol) <= 96, f'{donde}: solucion vacia o mayor de 96 caracteres')
                    norm = [normalizar(x) for x in [sol] + q['acepta']]
                    check(all(norm), f'{donde}: una respuesta queda vacia al normalizar')
                    check(len(norm) == len(set(norm)), f'{donde}: respuestas alternativas redundantes {norm}')
                    for a in q['acepta']:
                        check(len(a) <= 96, f'{donde}: alternativa demasiado larga')
        resumen[t['id']] = cuenta
    return errores, resumen


def a_gml(q):
    d = {'modo': q['modo'], 'pregunta': q['pregunta']}
    if q['modo'] == 'terminal':
        d['solucion'] = q['solucion']
        d['acepta'] = q['acepta']
    else:
        d['opciones'] = q['opciones']
    d['pista'] = q['pista']
    d['explicacion'] = q['explicacion']
    # Una cadena GML normal no admite saltos de linea literales: se escriben como \n.
    return '{' + ','.join(f'{k}:{gml(v)}' for k, v in d.items()).replace(chr(10), chr(92) + 'n') + '}'


def escribir():
    lin = ['// GENERADO por tools/generar_hackeos.py a partir de tools/hackeos/banco.py. No editar a mano.',
           f'// {len(TEMAS)} materias de la malla x 4 niveles (Facil, Normal, Dificil, Profesional) x 5 retos.',
           'function tlc_banco_temas() {', '    return ' + gml(TEMAS and [t['id'] for t in TEMAS]) + ';', '}',
           '/// Materias de las puertas electronicas sin profesor asignado, segun el piso.',
           'function tlc_banco_temas_sala(_sala) {', '    switch(_sala) {']
    for sala, lista in TEMAS_SALA.items():
        lin.append(f'        case "{sala}": return {gml(lista)};')
    lin += ['    }', '    return tlc_banco_temas();', '}',
            '/// Semestre de la malla en que se ve la materia (1-9).',
            'function tlc_banco_semestre(_id) {', '    switch(_id) {']
    for sem in range(1, 10):
        ids = [t['id'] for t in TEMAS if t['semestre'] == sem]
        lin.append('        ' + ' '.join(f'case "{i}":' for i in ids) + f' return {sem};')
    lin += ['    }', '    return 99;', '}',
            '/// Nombre de la materia sin construir sus preguntas (lo usa el menu de semestre en cada cuadro).',
            'function tlc_banco_nombre(_id) {', '    switch(_id) {']
    for t in TEMAS:
        lin.append(f'        case "{t["id"]}": return {gml(t["nombre"])};')
    lin += ['    }', '    return _id;', '}',
            'function tlc_banco_tema(_id) {', '    switch(_id) {']
    for t in TEMAS:
        niveles = ',\n                '.join('[' + ',\n                 '.join(a_gml(q) for q in nivel) + ']'
                                            for nivel in t['niveles'])
        lin.append(f'        case "{t["id"]}": return {{nombre:{gml(t["nombre"])},profesor:{gml(t["profesor"])},semestre:{t["semestre"]},niveles:[\n'
                   f'                {niveles}]}};')
    lin += ['    }', '    return undefined;', '}', '']
    carpeta = WORK / 'scripts' / 'scr_tlc_banco'
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / 'scr_tlc_banco.gml').write_text('\n'.join(lin), encoding='utf-8', newline='\n')
    registrar_script('scr_tlc_banco')


def documento(ruta):
    """Listado legible del banco por semestre (para revision humana de los docentes)."""
    modo = {'seleccion': 'Seleccion', 'orden': 'Ordenar', 'terminal': 'Escribir'}
    br = lambda t: t.replace(chr(10), '<br>')
    total = sum(len(n) for t in TEMAS for n in t['niveles'])
    lin = ['# Banco de hackeos por semestre (0.73)', '',
           f'{total} retos: {len(TEMAS)} materias de la malla de Administracion de Sistemas Informaticos x 4 niveles x 5.',
           'El nivel lo decide la dificultad de la partida; el semestre elegido al empezar decide que materias salen (las de los semestres 1 a N).',
           'Fuente editable: `tools/hackeos/malla.py` (materias nuevas y malla) y `tools/hackeos/banco.py` (banco original).',
           'Despues de editar: `python tools/generar_hackeos.py`.', '',
           '- **Seleccion**: la opcion en negrita es la correcta (en el juego se barajan).',
           '- **Ordenar**: los pasos estan en el orden correcto (en el juego se barajan).',
           '- **Escribir**: respuesta abierta; se aceptan las alternativas indicadas. No importan mayusculas, tildes, espacios repetidos ni el punto y coma final.', '']
    for sem in range(1, 10):
        lin += [f'# Semestre {sem}', '']
        for t in [x for x in TEMAS if x['semestre'] == sem]:
            prof = f" (prof. {t['profesor']})" if t['profesor'] else ''
            lin += [f"## {t['nombre']}{prof}", '']
            for n, nivel in enumerate(t['niveles']):
                lin += [f"### {['Facil', 'Normal', 'Dificil', 'Profesional'][n]}", '']
                for i, q in enumerate(nivel, 1):
                    if q['modo'] == 'seleccion':
                        cuerpo = ' / '.join([f"**{q['opciones'][0]}**"] + q['opciones'][1:])
                    elif q['modo'] == 'orden':
                        cuerpo = ' -> '.join(f'`{o}`' for o in q['opciones'])
                    else:
                        cuerpo = f"Respuesta: `{q['solucion']}`" + (
                            ' (tambien: ' + ', '.join(f'`{a}`' for a in q['acepta']) + ')' if q['acepta'] else '')
                    lin += [f"{i}. *{modo[q['modo']]}.* {br(q['pregunta'])}<br>{cuerpo}",
                            f"   - Pista: {q['pista']} Explicacion: {q['explicacion']}"]
                lin.append('')
    Path(ruta).write_text(chr(10).join(lin), encoding='utf-8', newline=chr(10))


def main():
    if '--doc' in sys.argv:
        documento(sys.argv[sys.argv.index('--doc') + 1])
        return
    errores, resumen = validar()
    if errores:
        print(json.dumps({'errores': errores}, indent=2, ensure_ascii=False))
        sys.exit(1)
    if '--check' not in sys.argv:
        escribir()
    total = sum(sum(c.values()) for c in resumen.values())
    print(json.dumps({'generado': '--check' not in sys.argv, 'retos': total, 'por_materia': resumen}, indent=2))


if __name__ == '__main__':
    main()
