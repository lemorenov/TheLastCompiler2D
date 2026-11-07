"""Feet-mask BFS and reachable interaction approaches; not GameMaker execution."""
import json,re,math,collections
from pathlib import Path
P=Path('work')
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
plans=rd((Path(__file__).resolve().parent.parent/'docs/plano_manifest.json'))
targets={n:[] for n in plans}
enemies={n:[] for n in plans}
room=None
for line in (P/'scripts/scr_tlc_mundo/scr_tlc_mundo.gml').read_text().split('function tlc_cambiar_room')[0].splitlines():
 m=re.search(r'(?:if|else if)\s*\(room\s*==\s*(rm_\w+)\)',line)
 if m:room=m[1]
 m=re.search(r'tlc_spawn_element\("([^"]+)","([^"]+)",(\d+),(\d+)',line)
 if m and room in targets:targets[room].append((m[1],int(m[3]),int(m[4])))
 m=re.search(r'tlc_spawn_enemy\("([^"]+)",(\d+),(\d+),(\d+),(\d+)',line)
 if m and room in enemies:
  enemies[room].extend([(m[1]+"_spawn",int(m[2]),int(m[3])),(m[1]+"_patrol",int(m[4]),int(m[5]))])
targets['rm_oficina_alan'] += [('PC_Alan_frente',176,116),('cajon_frente',96,244)]
for name,raw in re.findall(r'case (rm_\w+):_p=(\[.*?\]);break;',(P/'scripts/scr_tlc_perfil/scr_tlc_perfil.gml').read_text()):
 for i,x,y in json.loads(raw):targets[name].append((f'momo_{i}',x,y))
checks=[];errors=[];maps={}
for name in plans:
 d=rd(P/f'rooms/{name}/{name}.yy');instances=[i for l in d['layers'] for i in l.get('instances',[])]
 obstacles=[]
 for i in instances:
  obj=rd(P/ i['objectId']['path']);parent=obj.get('parentObjectId')
  if not parent or parent['name']!='obj_pared':continue
  sp=rd(P/obj['spriteId']['path']);seq=sp['sequence'];sx=i.get('scaleX',1);sy=i.get('scaleY',1)
  obstacles.append((i['x']+(sp['bbox_left']-seq['xorigin'])*sx,i['y']+(sp['bbox_top']-seq['yorigin'])*sy,i['x']+(sp['bbox_right']-seq['xorigin']+1)*sx-1,i['y']+(sp['bbox_bottom']-seq['yorigin']+1)*sy-1))
 def valid(x,y):return 8<=x<=632 and 22<=y<=334 and not any(x-4<=r and x+3>=l and y-3<=b and y>=t for l,t,r,b in obstacles)
 start=(160,144) if name=='rm_oficina_alan' else (64,272)
 if not valid(*start):errors.append([name,'spawn blocked',start]);continue
 q=collections.deque([start]);seen={start}
 while q:
  x,y=q.popleft()
  for a in [(x+2,y),(x-2,y),(x,y+2),(x,y-2)]:
   if a not in seen and valid(*a):seen.add(a);q.append(a)
 def los(x,y,tx,ty):
  steps=max(1,math.ceil(math.hypot(tx-x,ty-y)))
  return all(not any(l<=x+(tx-x)*j/steps<=r and t<=y+(ty-y)*j/steps<=b for l,t,r,b in obstacles) for j in range(steps+1))
 for key,tx,ty in enemies[name]:
  ok=valid(tx,ty);checks.append([name,key,ok])
  if not ok:errors.append([name,key,tx,ty])
 for key,tx,ty in targets[name]:
  candidates=[(x,y) for x in range(max(8,tx-24)//2*2,min(632,tx+24)+1,2) for y in range(max(22,ty-24)//2*2,min(334,ty+24)+1,2) if (x,y) in seen and math.hypot(x-tx,y-ty)<=24]
  ok=any(los(x,y,tx,ty) for x,y in candidates)
  checks.append([name,key,ok])
  if not ok:errors.append([name,key,tx,ty])
 maps[name]={'solids':obstacles,'targets':targets[name],'reachable':len(seen),'start':start}
(Path(__file__).resolve().parent.parent/'docs/geometria_detallada.json').write_text(json.dumps(maps,indent=2))
print(json.dumps({'type':'All static solids incl. original furniture and interaction footprints, gates opened','passed':sum(c[2] for c in checks),'errors':errors,'checks':checks},indent=2))
assert not errors,errors
