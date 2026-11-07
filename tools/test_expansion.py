"""Actual room geometry, dependency graph and image-resource inspection. Not engine execution."""
import json,re,math,collections,hashlib
from pathlib import Path
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parents[1];P=ROOT/'work';M=json.loads((ROOT/'docs/fase2_manifest.json').read_text())
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
targets={r:[] for r in M['allrooms']};positions={r:[] for r in targets};errors=[];count=0
for i,r in enumerate(M['allrooms']):targets[r].append((f'Momo {i+1}',*M['momos'][i],18))
for a,b,x,y,k in M['edges']:
 targets[a].append(('entrada '+b,x,y,26));targets[b].append(('retorno '+a,48,304,26));positions[a].append(('retorno exacto',x,y+16));positions[b].append(('entrada exacta',64,272))
for r,k,x,y,label in M['keys']:targets[r].append((k,x,y,26))
for r,x,y,title,body in M['secrets']:targets[r].append((title,x,y,18))
for r,items in {'rm_hemeroteca':[('fusible',560,288)],'rm_cuarentena':[('pase',400,272)],'rm_vigilancia':[('llave parking',560,176),('atajo',96,272)],'rm_vestuarios':[('atajo',96,272)],'rm_enfermeria':[('atajo',96,288)],'rm_security':[('atajo',176,288)]}.items():
 for k,x,y in items:targets[r].append((k,x,y,26))
# Read literal spawned new enemies and pickups; symbolic keys/edges covered above.
source=(P/'scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text()
for r,key,x,y,px,py in re.findall(r'if\(room==(rm_\w+)\)tlc_spawn_enemy\("([^"]+)",(\d+),(\d+),(\d+),(\d+)\)',source):
 positions[r]+=[(key,int(x),int(y)),(key+' patrol',int(px),int(py))]
for r,key,x,y in re.findall(r'if\(room==(rm_\w+)\)tlc_spawn_element\("([^"]+)","pickup",(\d+),(\d+)',source):targets[r].append((key,int(x),int(y),26))
geo={}
for room in M['allrooms']:
 d=rd(P/f'rooms/{room}/{room}.yy');instances=[i for l in d['layers'] for i in l.get('instances',[])];rects=[]
 for i in instances:
  obj=rd(P/i['objectId']['path']);par=obj.get('parentObjectId')
  if not par or par['name']!='obj_pared':continue
  spr=rd(P/obj['spriteId']['path']);sq=spr['sequence'];sx=i.get('scaleX',1);sy=i.get('scaleY',1)
  rects.append((i['x']+(spr['bbox_left']-sq['xorigin'])*sx,i['y']+(spr['bbox_top']-sq['yorigin'])*sy,i['x']+(spr['bbox_right']-sq['xorigin']+1)*sx-1,i['y']+(spr['bbox_bottom']-sq['yorigin']+1)*sy-1))
 yy,xx=np.mgrid[0:353:2,0:641:2];free=(xx>=8)&(xx<=632)&(yy>=22)&(yy<=334)
 for l,t,r,b in rects:free&=~((xx-4<=r)&(xx+3>=l)&(yy-3<=b)&(yy>=t))
 start=(160,144) if room=='rm_oficina_alan' else (64,272)
 q=collections.deque([(start[0]//2,start[1]//2)]);seen=set(q)
 while q:
  x,y=q.popleft()
  for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
   if 0<=b<free.shape[0] and 0<=a<free.shape[1] and free[b,a] and (a,b) not in seen:seen.add((a,b));q.append((a,b))
 def los(x,y,tx,ty):
  steps=max(1,math.ceil(math.hypot(tx-x,ty-y)))
  return all(not any(l<=x+(tx-x)*j/steps<=r and t<=y+(ty-y)*j/steps<=b for l,t,r,b in rects) for j in range(steps+1))
 for key,x,y in positions[room]:
  count+=1
  if not free[round(y/2),round(x/2)] or (round(x/2),round(y/2)) not in seen:errors.append((room,key,x,y,'spawn/patrol inaccessible'))
 for key,tx,ty,radius in targets[room]:
  count+=1;ok=False
  for x in range(max(8,int(tx-radius))//2*2,min(632,int(tx+radius))+1,2):
   for y in range(max(22,int(ty-radius))//2*2,min(334,int(ty+radius))+1,2):
    if (x//2,y//2) in seen and math.hypot(x-tx,y-ty)<=radius and los(x,y,tx,ty):ok=True;break
   if ok:break
  if not ok:errors.append((room,key,tx,ty,'no interaction approach'))
 geo[room]={'solids':rects,'targets':targets[room],'reachable_cells':len(seen)}
# Fixed-point progression: no key requires itself, with independent main floor prerequisites.
edges=[('rm_oficina_alan','rm_security',''),('rm_security','rm_pasillo',''),('rm_pasillo','rm_escaleras',''),('rm_escaleras','rm_infraestructura',''),('rm_escaleras','rm_datos','tarjeta_p3'),('rm_escaleras','rm_laboratorio','fusible_p2'),('rm_laboratorio','rm_recepcion','pase_recepcion'),('rm_recepcion','rm_parqueadero','llave_parqueadero'),('rm_escaleras','rm_direccion','tarjeta_p3')]+[(a,b,k) for a,b,x,y,k in M['edges']]
pickups=[(r,k) for r,k,*_ in M['keys']]+[('rm_infraestructura','tarjeta_p3'),('rm_hemeroteca','fusible_p2'),('rm_cuarentena','pase_recepcion'),('rm_vigilancia','llave_parqueadero')]
reached={'rm_oficina_alan'};keys=set();stages=[]
while True:
 before=(len(reached),len(keys));keys|={k for r,k in pickups if r in reached}
 for a,b,k in edges:
  if a in reached and (not k or k in keys):reached.add(b)
 stages.append(sorted(reached))
 if before==(len(reached),len(keys)):break
assert len(reached)==20, sorted(set(M['allrooms'])-reached)
# Sprite frame files: distinct directional walk images, exact transparent canvas and stable origin.
for prefix in ('alan_walk','elegante','rpd','director','mutante','infectado'):
 for direction in ('down','left','right','up'):
  n=f'spr_{prefix}_{direction}';d=rd(P/f'sprites/{n}/{n}.yy');hashes=[]
  for f in d['frames']:
   im=Image.open(P/f'sprites/{n}/{f["name"]}.png').convert('RGBA');assert im.getextrema()[3][0]==0;assert im.getbbox();hashes.append(hashlib.sha256(im.tobytes()).hexdigest())
  assert len(set(hashes))>=3,(n,'fewer than three distinct poses');count+=1
assert len({i for i in range(1,len(M['momos'])+1)})==20
report={'geometry_checks':count,'errors':errors,'reachable_rooms':len(reached),'key_stages':stages,'limits':'Static geometry and dependency model; no GameMaker runtime.'}
(ROOT/'docs/validation_expansion.json').write_text(json.dumps(report,indent=2));(ROOT/'docs/geometry_f2.json').write_text(json.dumps(geo,indent=2))
print(json.dumps(report,indent=2));assert not errors,errors
