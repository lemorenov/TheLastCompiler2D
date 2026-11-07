"""Update only the displayed version; never replace numeric constants globally."""
import argparse,re
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('version')
args=p.parse_args()
if not re.fullmatch(r'\d+\.\d+(?:\.\d+)?',args.version):
 p.error('Expected a numeric version such as 0.30')
path=Path('work/objects/obj_gestor_partida/Draw_64.gml')
source=path.read_text()
result,n=re.subn(r'(?<=2D \| Version )\d+\.\d+(?:\.\d+)?',lambda _:args.version,source)
if n!=1:raise SystemExit('Expected exactly one title version; no file changed')
if result!=source:path.write_text(result)
print('Display version:',args.version)
