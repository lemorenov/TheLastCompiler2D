"""Adaptador: convierte una room del juego (tools/mapas, la fuente de verdad) en un «plano» para tools/vista_plano_piso.py.

Uso: python tools/vista_plano_piso.py rm_piso3   -> docs/planos_v5/PLANO_RM_PISO3.png
Las barricadas propuestas o aprobadas (tools/mapas/barricadas.py) se dibujan encima y cuentan como sólidas al comprobar
el recorrido.
"""
from types import SimpleNamespace

T = 16
_CLAVES = ('llave_', 'modulo_', 'tarjeta', 'pase_', 'fusible', 'libro_hackeos', 'escopeta', 'magnum')


def cargar(room):
    import generar_mapas as gen
    from mapas import barricadas
    p = next(p for p in gen.PISOS if p['room'] == room)
    clave = []
    for e in p['elementos']:
        tx, ty, tipo = e[2] // T, e[3] // T, e[1]
        if tipo == 'salida':
            clave.append(('> ' + e[4].split(' por ')[0].split(' (')[0][:22], tx, ty, 'salida'))
        elif tipo == 'ascensor':
            clave.append(('A', tx, ty, 'ascensor'))
        elif tipo == 'pared_secreta':
            clave.append(('secreto', tx, ty, 'secreto'))
        elif tipo == 'nota' and e[0].startswith('prof_'):
            clave.append(('prof.', tx, ty, 'prof'))
        elif tipo in ('cuadro', 'monumento', 'encuentro', 'auto'):
            clave.append((e[4][:24], tx, ty, 'objeto'))
        elif tipo == 'pickup' and len(e) > 5 and e[5].startswith(_CLAVES):
            clave.append((e[4].replace('Recoger ', '')[:24], tx, ty, 'objeto'))
    cerradas = [d[0] for d in list(p['puertas']) + list(p.get('puertas_v', [])) if d[3] == 'llave' and d[4] == 'atrancada']
    titulo = p['nombre'] if ' / ' in p['nombre'] else p['nombre'] + ' / ' + room
    return SimpleNamespace(
        W=p['w'], H=p['h'], NOMBRE=titulo, REGLA='Barricadas: estrechan el paso y obligan a dar rodeos.',
        ZONAS=list(p['zonas']), BLOQUES=list(p['bloques']), VANOS=list(p['vanos']), PUERTAS=list(p['puertas']),
        PUERTAS_V=list(p.get('puertas_v', [])), MUROS_SECRETOS=list(p.get('muros_secretos', [])),
        MUEBLES=[m for m in p['muebles'] if not m[4].startswith('barricada')], LUCES=list(p.get('luces', [])), CLAVE=clave,
        ENEMIGOS=[(en[1] // T, en[2] // T) for en in p['enemigos']], INICIO=(p['inicio'][0] // T, p['inicio'][1] // T),
        PLAZAS=list(p.get('plazas', [])), CERRADAS=cerradas,
        BARRICADAS=list(barricadas.BARRICADAS.get(room, [])),
        LEYENDA_EXTRA=[((150, 96, 50), 'barricada (no se pasa)')])
