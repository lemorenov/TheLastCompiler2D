"""Static feet-mask navigation and hack-gate checks; not engine execution."""
import json,re,collections
from pathlib import Path
def rd(p):return json.loads(re.sub(r',\s*([}\]])',r'\1',p.read_text()))
results=[]
def explore(name,start,closed):
 r=rd(Path(f'work/rooms/{name}/{name}.yy'))
 ins=[i for layer in r['layers'] for i in layer.get('instances',[])]
 blocks=[]
 for i in ins:
  obj=i['objectId']['name'];x=i['x'];y=i['y']
  if obj=='obj_tlc_bloque':blocks.append((x,y,x+15,y+15))
  if obj=='obj_puerta_electronica' and closed:blocks.append((x+2,y+10,x+29,y+53))
 def valid(x,y):return 8<=x<=632 and 22<=y<=350 and not any(x-4<=r and x+3>=l and y-3<=b and y>=t for l,t,r,b in blocks)
 assert valid(*start)
 q=collections.deque([start]);seen={start}
 while q:
  x,y=q.popleft()
  for p in [(x+2,y),(x-2,y),(x,y+2),(x,y-2)]:
   if p not in seen and valid(*p):seen.add(p);q.append(p)
 return seen
stairs=explore('rm_escaleras',(64,112),False)
for p in [(48,80),(552,272),(288,96),(528,272)]:
 assert p in stairs, ("stairs",p);results.append(['Escaleras accesibles',p])
pas=explore('rm_pasillo',(48,272),False)
for p in [(592,288),(560,288)]:assert p in pas, ("pas",p);results.append(['Conexion pasillo',p])
closed=explore('rm_infraestructura',(64,272),True)
for p in [(48,304),(64,208),(240,288),(80,80),(300,180),(224,96),(256,272)]:
 assert p in closed, ("closed",p);results.append(['P4 antes del hackeo',p])
assert (560,80) not in closed;results.append(['Tarjeta bloqueada',True])
opened=explore('rm_infraestructura',(64,272),False)
for p in [(560,80),(560,208),(560,288),(400,288),(560,256),(400,80),(48,304)]:
 assert p in opened, ("opened",p);results.append(['P4 despues del hackeo y retorno',p])
p3closed=explore('rm_datos',(64,272),True)
p3open=explore('rm_datos',(64,272),False)
for p in [(48,304),(64,208),(80,80),(240,288),(240,96),(300,180)]:
 assert p in p3closed, ("p3closed",p);results.append(['P3 acceso y ayuda antes del hack',p])
assert (560,80) not in p3closed;results.append(['P3 fusible bloqueado',True])
for p in [(560,80),(560,288),(400,288),(48,304),(592,240),(400,80)]:
 assert p in p3open, ("p3open",p);results.append(['P3 despues del hack',p])
for p in [(552,96),(528,96)]:assert p in stairs, ("stairs",p);results.append(['Escalera P3 ida y vuelta',p])
p2closed=explore('rm_laboratorio',(64,272),True)
p2open=explore('rm_laboratorio',(64,272),False)
for p in [(48,304),(240,96),(64,208),(80,80),(240,288),(300,180)]:
 assert p in p2closed, ("p2closed",p);results.append(['P2 antes del hack',p])
assert (560,80) not in p2closed;results.append(['P2 pase bloqueado',True])
for p in [(560,80),(560,288),(560,272),(400,80),(416,288),(592,240),(48,304)]:
 assert p in p2open, ("p2open",p);results.append(['P2 despues del hack y retorno',p])
p1closed=explore('rm_recepcion',(64,272),True)
p1open=explore('rm_recepcion',(64,272),False)
for p in [(48,304),(80,208),(80,144),(80,80),(144,80),(240,288),(432,272),(460,180),(256,80),(432,80)]:
 assert p in p1closed, ("p1closed",p);results.append(['P1 refugio y acceso al hack',p])
assert (560,80) not in p1closed;results.append(['P1 llave bloqueada',True])
for p in [(560,80),(560,288),(560,256),(560,112),(80,208)]:
 assert p in p1open, ("p1open",p);results.append(['P1 llave y regreso al refugio',p])
for p in [(48,272),(80,272)]:assert p in stairs, ("stairs",p);results.append(['Escalera P2',p])
park=explore('rm_parqueadero',(64,272),False)
for p in [(48,304),(64,80),(112,80),(80,128),(80,176),(192,272),(560,288),(480,96)]:
 assert p in park, ("park",p);results.append(['Parqueadero equipo, jefe, carro y retorno',p])
assert (592,288) in p1open;results.append(['Salida de recepcion al parqueadero',True])
for p in [(400,80),(400,112)]:
 assert p in p3open and p not in p3closed;results.append(['Escopeta y cartuchos detras del hack P3',p])
assert (560,224) in p2open;results.append(['Cartuchos P2',(560,224)])
assert (112,112) in p1closed;results.append(['Cartuchos refugio P1',(112,112)])
for p in [(448,272),(432,304)]:
 assert p in p2open and p not in p2closed;results.append(['MP5 y municion detras del hack P2',p])
for p in [(560,112),(560,144)]:
 assert p in p1open and p not in p1closed;results.append(['Magnum y municion detras del hack P1',p])
assert (112,176) in p1closed;results.append(['Municion MP5 refugio',True])
for p in [(144,128),(144,176)]:assert p in park, ("park",p);results.append(['Municiones parqueadero',p])
source=Path('work/scripts/scr_tlc_perfil/scr_tlc_perfil.gml').read_text()
sets={'rm_oficina_alan':explore('rm_oficina_alan',(160,144),False),'rm_security':explore('rm_security',(64,272),False),'rm_pasillo':pas,'rm_escaleras':stairs,'rm_infraestructura':opened,'rm_datos':p3open,'rm_laboratorio':p2open,'rm_recepcion':p1open,'rm_parqueadero':park}
f2=Path('work/scripts/scr_tlc_fase2/scr_tlc_fase2.gml').read_text()
rooms=json.loads(re.search(r'function tlc_f2_rooms\(\) \{return (\[.*?\]);',f2)[1])
positions=json.loads(re.search(r'function tlc_f2_momos\(\) \{return (\[.*?\]);',f2)[1])
assert len(rooms)==len(set(rooms))==len(positions)==20
assert 'tlc_momo_id(_i+1)' in source
for index,(name,(x,y)) in enumerate(zip(rooms,positions),1):
 if name not in sets:sets[name]=explore(name,(64,272),False)
 assert (x,y) in sets[name],(name,index,x,y)
 results.append(['Momo accesible con puertas abiertas',index,name,[x,y]])
results.append(['20 IDs unicos por indice estable de sector',True])
director=explore('rm_direccion',(64,272),False)
for p in [(48,304),(192,272),(112,80),(80,128),(80,176),(560,96),(80,80),(480,96)]:
 assert p in director, ("director",p);results.append(['Direccion opcional: jefe, equipo y retorno',p])
for p in [(552,208),(528,208)]:assert p in stairs, ("stairs",p);results.append(['Acceso y retorno direccion',p])
sec=explore('rm_security',(64,272),False);assert (144,304) in sec;results.append(['Reserva AK en refugio',True])
print(json.dumps({'type':'Static BFS, no GameMaker','passed':len(results),'tests':results},indent=2))
