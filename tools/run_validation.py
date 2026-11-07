from pathlib import Path
import subprocess,json,sys
R=Path(__file__).resolve().parents[1]
reports=[]
# Superseded modular-art assertions are not applicable to the 0.50 visual rollback.
excluded={'test_cast054.cjs','test_coherence055.cjs','test_idle053.cjs','test_rig.cjs'}
commands=[[sys.executable,'tools/validate_project.py','work'],[sys.executable,'tools/test_expansion.py'],[sys.executable,'tools/test_sector.py'],[sys.executable,'tools/test_audio_headers.py'],[sys.executable,'tools/test_audio_assets.py'],[sys.executable,'tools/test_mapa_v2.py'],[sys.executable,'tools/test_decoracion.py'],[sys.executable,'tools/test_limpieza.py'],[sys.executable,'tools/test_alan2.py'],[sys.executable,'tools/test_armas_v2.py']]+[['node',str(p.relative_to(R))] for p in sorted((R/'tools').glob('test_*.cjs')) if p.name not in excluded]
# Old 0.54 registration metrics do not describe restored 0.50 assets.
for cmd in commands:
 r=subprocess.run(cmd,cwd=R,text=True,capture_output=True)
 try:data=json.loads(r.stdout)
 except:data={'output':r.stdout[-1500:]}
 reports.append({'command':cmd,'ok':r.returncode==0,'result':data,'error':r.stderr})
 print(('PASS ' if r.returncode==0 else 'FAIL ')+cmd[1])
 if r.returncode:print(r.stderr[-1200:])
(R/'docs/VALIDACION_FINAL.json').write_text(json.dumps(reports,indent=2))
print('Suites:',len(reports),'Passed:',sum(r['ok'] for r in reports))
sys.exit(not all(r['ok'] for r in reports))
