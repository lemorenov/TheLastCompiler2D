"""v1.1: la lluvia del juego pasa a ser una grabación real aportada por el usuario.

Copia el MP3 (15 min, estéreo, 44,1 kHz) como snd_tlc_lluvia, en streaming comprimido (no se carga entero en
memoria), y quita del proyecto los dos bucles procedurales que sustituye (snd_tlc_lluvia_dentro y _fuera). Dentro del
edificio el juego apaga la grabación con un filtro paso bajo (scr_tlc_lluvia), así que basta un solo archivo.
Cerrar GameMaker antes: toca el .yyp.
Uso: python tools/agregar_lluvia.py <ruta_del_mp3>
"""
import json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WORK = RAIZ / 'work'
sys.path.insert(0, str(RAIZ / 'tools'))
from generar_mapas import registrar_recurso  # noqa: E402

NOMBRE = 'snd_tlc_lluvia'
QUITAR = ['snd_tlc_lluvia_dentro', 'snd_tlc_lluvia_fuera']


def duracion_mp3(datos):
    """Duración contando las tramas MPEG-1 capa III (sin decodificar)."""
    i = 0
    if datos[:3] == b'ID3':
        i = 10 + ((datos[6] & 127) << 21 | (datos[7] & 127) << 14 | (datos[8] & 127) << 7 | (datos[9] & 127))
    tasas = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320]
    muestreo = [44100, 48000, 32000]
    total, sr = 0.0, 44100
    while i < len(datos) - 4:
        if datos[i] == 0xFF and (datos[i + 1] & 0xE0) == 0xE0:
            ver, capa = (datos[i + 1] >> 3) & 3, (datos[i + 1] >> 1) & 3
            bri, sri, pad = (datos[i + 2] >> 4) & 15, (datos[i + 2] >> 2) & 3, (datos[i + 2] >> 1) & 1
            if ver == 3 and capa == 1 and 0 < bri < 15 and sri < 3:
                sr = muestreo[sri]
                i += 144 * tasas[bri] * 1000 // sr + pad
                total += 1152 / sr
                continue
        i += 1
    return round(total, 3), sr


def main():
    origen = Path(sys.argv[1])
    datos = origen.read_bytes()
    dur, sr = duracion_mp3(datos)
    carpeta = WORK / 'sounds' / NOMBRE
    carpeta.mkdir(parents=True, exist_ok=True)
    if origen.resolve() != (carpeta / (NOMBRE + '.mp3')).resolve():   # regenerar desde la copia del proyecto
        shutil.copyfile(origen, carpeta / (NOMBRE + '.mp3'))
    yy = (WORK / 'sounds/snd_tlc_cuchillo/snd_tlc_cuchillo.yy').read_text(encoding='utf-8')
    yy = yy.replace('snd_tlc_cuchillo', NOMBRE).replace('"duration":0.18,', f'"duration":{dur},')
    yy = yy.replace('"channelFormat":0,', '"channelFormat":1,').replace('"compression":0,', '"compression":3,')
    yy = yy.replace('"sampleRate":22050,', f'"sampleRate":{sr},').replace(f'"soundFile":"{NOMBRE}.wav",', f'"soundFile":"{NOMBRE}.mp3",')
    (carpeta / (NOMBRE + '.yy')).write_text(yy, encoding='utf-8', newline='\n')
    registrar_recurso(NOMBRE, f'sounds/{NOMBRE}/{NOMBRE}.yy')
    # Fuera los bucles procedurales.
    yyp_p = WORK / 'TheLastCompiler2D.yyp'
    yyp = json.loads(re.sub(r',(\s*[}\]])', r'\1', yyp_p.read_text(encoding='utf-8')))
    yyp['resources'] = [r for r in yyp['resources'] if r['id']['name'] not in QUITAR]
    yyp_p.write_text(json.dumps(yyp, indent=2) + '\n', encoding='utf-8', newline='\n')
    for n in QUITAR:
        if (WORK / 'sounds' / n).exists():
            shutil.rmtree(WORK / 'sounds' / n)
    print(json.dumps({'sonido': NOMBRE, 'duracion_s': dur, 'muestreo': sr, 'quitados': QUITAR}))


if __name__ == '__main__':
    main()
