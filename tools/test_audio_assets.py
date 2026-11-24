"""Verify physical WAV samples and GameMaker sound references; not engine compilation."""
from pathlib import Path
import json,re,wave
# GameMaker guarda .yy con comas finales: lector tolerante como en validate_project.py.
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
import numpy as np
project=rd(Path('work/TheLastCompiler2D.yyp'))
resources={r['id']['name']:r['id']['path'] for r in project['resources']}
report=[]
for p in sorted(Path('work/sounds').glob('snd_tlc_*/*.yy')):
    d=rd(p);assert d['resourceType']=='GMSound'
    assert next(iter(d))=='$GMSound',str(p)+': falta cabecera inicial de tipo'
    assert d['%Name']==d['name'] and d['resourceVersion']=='2.0'
    assert resources[d['name']]==p.relative_to('work').as_posix()
    assert d['audioGroupId']['name'] in [x['name'] for x in project['AudioGroups']]
    with wave.open(str(p.parent/d['soundFile'])) as w:
        assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,22050)
        s=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)/32767
        assert abs(len(s)/22050-d['duration'])<1e-6
    assert len(s)>1000 and np.max(np.abs(s))<.66
    assert np.sqrt(np.mean(s*s))>.005
    if d['name'] in ('snd_tlc_lluvia_dentro','snd_tlc_lluvia_fuera'):
        assert abs(s[0]-s[-1])<.03,d['name']+': el bucle salta al empalmar'   # v1.1: bucles sin fundido
    else:
        assert abs(s[0])<.001 and abs(s[-1])<.001
    assert abs(np.mean(s))<.01
    report.append({'asset':d['name'],'seconds':d['duration'],'peak':round(float(np.max(np.abs(s))),4),'rms':round(float(np.sqrt(np.mean(s*s))),4)})
assert len(report)==33   # v1.1: lluvia dentro/fuera y tres truenos; 0.83: papel, pagina, pitido; 0.84: 9 sonidos del miedo (generar_sonidos_extra.py)
print(json.dumps({'type':'33 WAV resources, format/duration/headroom/fades/references; not listening or engine', 'passed':33,'assets':report},indent=2))
