"""Regression: reject the exact missing-type-tag defect and verify regenerated assets."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,tempfile
# GameMaker guarda .yy con comas finales: lector tolerante como en validate_project.py.
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
tools=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp);shutil.copytree('work',root/'work');shutil.copytree(tools,root/'tools',ignore=shutil.ignore_patterns('__pycache__'))
    sounds=list((root/'work/sounds').glob('*/*.yy'))
    hashes={p.relative_to(root/'work'):hashlib.sha256(p.read_bytes()).hexdigest() for p in (root/'work/sounds').glob('*/*.wav')}
    for p in sounds:
        d=rd(p);d.pop('$GMSound');d.pop('%Name');d['resourceVersion']='1.0';p.write_text(json.dumps(d))
    bad=subprocess.run([sys.executable,str(tools/'validate_project.py'),str(root/'work')],capture_output=True,text=True)
    errors=json.loads(bad.stdout)['errores']
    assert bad.returncode!=0 and len([e for e in errors if 'Etiqueta de tipo' in e])==32,errors   # v1.1: tormenta (3 truenos y la grabacion de lluvia)
    subprocess.run([sys.executable,str(tools/'generate_audio.py')],cwd=root,check=True,capture_output=True)
    # 0.83: los sonidos nuevos (papel, pagina, pitido) los genera generar_sonidos_extra.py; se ejecuta la copia temporal.
    subprocess.run([sys.executable,str(root/'tools'/'generar_sonidos_extra.py')],cwd=root,check=True,capture_output=True)
    # v1.1: la lluvia grabada se regenera desde su propia copia en el proyecto.
    subprocess.run([sys.executable,str(root/'tools'/'agregar_lluvia.py'),str(root/'work/sounds/snd_tlc_lluvia/snd_tlc_lluvia.mp3')],cwd=root,check=True,capture_output=True)
    good=subprocess.run([sys.executable,str(tools/'validate_project.py'),str(root/'work')],capture_output=True,text=True)
    assert good.returncode==0,good.stdout+good.stderr
    for p,h in hashes.items():assert hashlib.sha256((root/'work'/p).read_bytes()).hexdigest()==h,p
print(json.dumps({'passed':3,'type':'Metadata regression, not GameMaker import','tests':['Missing tags rejected in all 32 sounds','Generator produces valid type-first resources','WAV data unchanged by regeneration']},indent=2))
