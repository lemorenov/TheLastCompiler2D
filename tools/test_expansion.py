"""Fotogramas de los sprites de caminar: imágenes distintas por dirección, lienzo transparente. No es GameMaker.

v1.1: la parte de geometría y dependencias de las 20 rooms antiguas (fase 2) se quitó con esas rooms; el mapa v2
lo valida tools/test_mapa_v2.py.
"""
import json, re, hashlib
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / 'work'


def rd(p):
    return json.loads(re.sub(r',\s*([}\]])', r'\1', p.read_text(encoding='utf-8')))


count = 0
for prefix in ('alan_walk', 'elegante', 'rpd', 'director', 'mutante', 'infectado'):
    for direction in ('down', 'left', 'right', 'up'):
        n = f'spr_{prefix}_{direction}'
        d = rd(P / f'sprites/{n}/{n}.yy')
        hashes = []
        for f in d['frames']:
            im = Image.open(P / f'sprites/{n}/{f["name"]}.png').convert('RGBA')
            assert im.getextrema()[3][0] == 0, (n, 'sin transparencia')
            assert im.getbbox(), (n, 'fotograma vacío')
            hashes.append(hashlib.sha256(im.tobytes()).hexdigest())
        assert len(set(hashes)) >= 3, (n, 'menos de tres poses distintas')
        count += 1
print(json.dumps({'tipo': 'Fotogramas de sprites de caminar; no GameMaker', 'sprites': count}, ensure_ascii=False))
