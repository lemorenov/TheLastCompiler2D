"""Verificacion estructural; NO compila ni ejecuta GML."""
import json,re,sys,hashlib
from pathlib import Path
from PIL import Image
P=Path(sys.argv[1] if len(sys.argv)>1 else 'work'); errors=[];checks=0

def check(ok,msg):
 global checks
 checks+=1
 if not ok: errors.append(msg)
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
proj=rd(P/'TheLastCompiler2D.yyp'); names=[r['id']['name'] for r in proj['resources']]
check(len(names)==len(set(names)),'Recursos duplicados')
virtual={'audiogroups/'+a['name'] for a in proj['AudioGroups']}|{f['folderPath'] for f in proj['Folders']}|{'texturegroups/'+t['name'] for t in proj['TextureGroups']}
def walk(v,src):
 if isinstance(v,dict):
  if '%Name' in v and 'name' in v:
   check(v['%Name']==v['name'], f'Identidad interna inconsistente {src}: {v["name"]}')
  path=v.get('path')
  if path:check(path in virtual or (P/path).is_file(),f'Referencia ausente {src}: {path}')
  for x in v.values():walk(x,src)
 elif isinstance(v,list):
  for x in v:walk(x,src)
for p in list(P.rglob('*.yy'))+[P/'TheLastCompiler2D.yyp']:
 d=rd(p);walk(d,p)
 if d.get("resourceType"):
  check(next(iter(d),None)=="$"+d["resourceType"],f"Etiqueta de tipo ausente o fuera del inicio: {p}")
 if d.get('resourceType')=='GMSprite':
  for f in d['frames']:
   fp=p.parent/(f['name']+'.png');check(fp.is_file(),f'Frame ausente {fp}')
   if fp.exists():
    with Image.open(fp) as im:check(im.size==(d['width'],d['height']),f'Dimensiones {fp}')
   for l in d['layers']:check((p.parent/'layers'/f['name']/(l['name']+'.png')).is_file(),f'Capa sprite ausente {p}')
 if d.get('resourceType')=='GMObject':
  eventnames={0:'Create',3:'Step',7:'Other',8:'Draw',12:'CleanUp'}
  for e in d['eventList']:
   check((p.parent/(eventnames[e['eventType']]+'_'+str(e['eventNum'])+'.gml')).is_file(),f'Evento sin codigo {p}')
 if d.get('resourceType')=='GMRoom':
  instances=[i for l in d['layers'] for i in l.get('instances',[])];ins=[i['name'] for i in instances];order=[i['name'] for i in d['instanceCreationOrder']]
  check(len(ins)==len(set(ins)),f'Instancias duplicadas {p}')
  internal=[i.get('%Name',i['name']) for i in instances]
  check(len(internal)==len(set(internal)),f'Identidades internas duplicadas {p}')
  check(set(order)==set(ins) and len(order)==len(ins),f'Orden incompleto {p}')
  if p.parent.name=='rm_revision_alan':
   check(not instances and not order,'Laboratorio debe crear controlador por codigo')
   check((p.parent/'RoomCreationCode.gml').read_text().strip()=='instance_create_layer(0,0,"Instances",obj_revision_alan);','Inicializacion de laboratorio invalida')
  else:
   first=next(i for i in instances if i['name']==order[0]);check(first['objectId']['name']=='obj_gestor_partida',f'Controlador inicial incorrecto {p}')
  keys=[(i['objectId']['name'],i['x'],i['y']) for i in instances if i['objectId']['name'] in ['obj_cajon_llave','obj_puerta_alan','obj_puerta_llave','obj_puerta_electronica']]
  check(len(keys)==len(set(keys)),f'Clave de estado duplicada {p}')
  for l in d['layers']:
   if l['resourceType']=='GMRTileLayer':
    t=l['tiles'];arr=t['TileCompressedData'];idx=0;count=0
    while idx<len(arr):
     n=arr[idx];idx+=1
     if n<0:count-=n;idx+=1
     else:count+=n;idx+=n
    check(count==t['SerialiseHeight']*t['SerialiseWidth'],f'Tiles mal comprimidos {p}')
# Delimitadores y referencias de recursos en GML, excluyendo comentarios y strings.
allcode=''
for p in P.rglob('*.gml'):
 text=p.read_text();allcode+=text+'\n'
 clean=re.sub(r'//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '', text)
 stack=[];pairs={')':'(',']':'[','}':'{'}
 for char in clean:
  if char in '([{':stack.append(char)
  elif char in pairs:
   if not stack or stack.pop()!=pairs[char]:errors.append(f'Delimitador {p}');break
 check(not stack,f'Delimitadores pendientes {p}')
 for resource in set(re.findall(r'\b(?:obj|spr|rm|scr|tls)_\w+',clean)):
  check(resource in names,f'Recurso GML desconocido {resource} en {p}')
functions=set(re.findall(r'function\s+(tlc_\w+)\s*\(',allcode))
for call in set(re.findall(r'\b(tlc_\w+)\s*\(',allcode)):check(call in functions,'Funcion TLC ausente '+call)
# Verify unchanged assets outside the explicitly redesigned Alan sprites.
fixture=Path(__file__).resolve().parent.parent/'docs/preserved_assets.json'
for relative,digest in json.loads(fixture.read_text()).items():
 path=P/relative
 check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==digest,'Arte fuera del alcance modificado '+relative)
# Oficina redisenada por autorizacion expresa del usuario.
print(json.dumps({'tipo':'revision estatica; no compilacion GML','comprobaciones':checks,'errores':errors,'recursos':len(names)},ensure_ascii=False,indent=2))
sys.exit(bool(errors))
