"""0.69 (M5): coherencia final. Secretos (12, con pista y recompensa), documentos y textos sin restos del mapa antiguo."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generar_mapas as gen  # noqa: E402

T = 16
errores, pruebas = [], []


def check(ok, msg):
    if not ok:
        errores.append(msg)


scripts = gen.WORK / 'scripts'
diario = (scripts / 'scr_tlc_diario/scr_tlc_diario.gml').read_text(encoding='utf-8')
notas_todas = {e[0] for p in gen.PISOS for e in p['elementos'] if e[1] == 'nota'}

# Salas secretas: 12, cada una con su pared, una pista alcanzable (la valida test_mapa_v2) y algo dentro.
secretos = [(p, z) for p in gen.PISOS for z in p['zonas'] if z[4]]
check(len(secretos) == 4, f'se esperaban 4 salas secretas y hay {len(secretos)}')   # v1.1: los pisos fieles al plano no tienen
for p, (zid, nombre, (x, y, w, h), _s, clave) in secretos:
    paredes = [e for e in p['elementos'] if e[1] == 'pared_secreta' and e[0] == clave]
    check(len(paredes) == 1, f'{p["room"]}: {clave} sin elemento pared_secreta unico')
    check(any(c == clave for _r, c in p['muros_secretos']), f'{p["room"]}: {clave} sin muro secreto')
    if paredes and len(paredes[0]) > 10 and paredes[0][10]:
        req = paredes[0][10]
        check(req.startswith('leida_') and (req[6:] in notas_todas or req[6:].startswith('prof_')) or req == 'notas_profesores',
              f'{clave}: la pista {req} no corresponde a ninguna nota')
    dentro = [e for e in p['elementos'] if e[1] in ('pickup', 'nota') and x <= e[2] // T < x + w and y <= e[3] // T < y + h]
    check(dentro, f'{p["room"]}: la sala secreta {zid} ({nombre}) esta vacia')
pruebas.append(f'{len(secretos)} salas secretas con muro, pista y contenido')

# Documentos: cada nota del mapa tiene texto propio y aparece en el archivo (ARCHIVOS / J).
ids = re.search(r'var _ids=\[([^\]]*)\]', diario).group(1)
for k in ['p4_cinta_0001', 'p3_ticket', 'sot_escalera', 'dir_contrato', 'leo_credencial']:
    check(f'_clave=="{k}"' in diario, f'{k}: sin texto')
    check(f'"{k}"' in ids, f'{k}: no aparece en ARCHIVOS')
check("junto al armario del fondo" in diario and "garaje privado del sotano" in diario and "caja fuerte del archivo privado" in diario,
      'faltan las pistas de los secretos nuevos en sus notas')
pruebas.append('documentos de los secretos nuevos, con pista en otra nota')

# Contadores y textos: nada fijo ni del mapa antiguo.
datos = (scripts / 'scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml').read_text(encoding='utf-8')
lista = re.search(r'function tlc_mapa_secretos_lista\(\) \{\s*return (\[[^\]]*\]);', datos)
check(lista and len(json.loads(lista.group(1))) == 4, 'tlc_mapa_secretos_lista no tiene las 4 salas')
check(datos.count('function tlc_mapa_secretos_lista') == 1, 'tlc_mapa_secretos_lista duplicada')
for rel in ['scr_tlc_hud/scr_tlc_hud.gml', 'scr_tlc_mapa/scr_tlc_mapa.gml']:
    t = (scripts / rel).read_text(encoding='utf-8')
    check(not re.search(r'[Ss]ecretos[^\n]*/ ?12', t) and not re.search(r'SECRETOS[^\n]*/12', t), f'{rel}: total de secretos fijo en 12')
check('Sectores visitados' not in diario and 'recepcion P1.' not in diario, 'el diario aun habla del mapa antiguo')
pausa = (gen.WORK / 'objects/obj_gestor_partida/Draw_64.gml').read_text(encoding='utf-8')
check('recepcion P1' not in pausa and 'sala segura de cada piso' in pausa, 'la pausa aun indica guardar en recepcion P1')
check('Seleccionalo en Otros' not in (scripts / 'scr_tlc_fase2/scr_tlc_fase2.gml').read_text(encoding='utf-8'), 'texto del menu antiguo (Otros)')
pruebas.append('contadores calculados y textos actualizados')

print(json.dumps({'tipo': 'Limpieza M5 0.69 (estatico); no GameMaker', 'passed': len(pruebas), 'pruebas': pruebas, 'errores': errores},
                 indent=2, ensure_ascii=False))
sys.exit(1 if errores else 0)
