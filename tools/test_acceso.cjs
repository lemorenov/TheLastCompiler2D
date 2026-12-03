const fs=require('fs'),vm=require('vm'),assert=require('assert');
let target=null,snapshots=0;
const c={noone:-4,global:{enemigos:{},llaves:{},destino:undefined,cambio_room:false},rm_oficina_alan:1,rm_security:2,rm_pasillo:3,rm_escaleras:4,rm_infraestructura:5,rm_datos:6,rm_laboratorio:7,rm_recepcion:8,rm_parqueadero:9,rm_final:10,rm_direccion:11,
 asset_get_index:s=>c[s]??-1,variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_set:(s,k,v)=>s[k]=v,variable_struct_get:(s,k)=>s[k],tlc_aviso:()=>{},room_goto:r=>target=r};
c.tlc_sonido=()=>{};
vm.createContext(c);require('./mapa_mocks.cjs')(c);require('./f2_harness.cjs')(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml','utf8'),c);
c.tlc_snapshot_enemies=()=>snapshots++;
// v1.1: las rooms antiguas se quitaron; solo se viaja a salas del mapa v2 (y al despacho, con sus llaves).
for(const r of ['rm_datos','rm_escaleras','rm_laboratorio','rm_recepcion','rm_parqueadero']){c.tlc_cambiar_room(r,64,272);assert.equal(target,null,r);}
assert.equal(snapshots,0);assert.equal(c.global.destino,undefined);
c.tlc_cambiar_room('rm_piso3_segura',168,136);assert.equal(target,901);assert.equal(snapshots,1);assert.equal(c.global.destino.x,168);assert(c.global.cambio_room);
let blocked=[];c.room=8;c.obj_pared=100;c.obj_puerta_alan=101;c.instance_number=()=>0;c.room_height=352;
c.mp_grid_clear_all=()=>{};c.mp_grid_add_rectangle=(...args)=>blocked.push(args);
c.tlc_enemy_grid({nav:11});assert.deepEqual(blocked,[],'sin el refugio antiguo de 192 px');
target=null;assert.equal(c.tlc_salir_auto(),false);assert.equal(target,null);
c.global.enemigos.leo_boss={vida:10,room:'rm_sotano'};assert.equal(c.tlc_salir_auto(),false);assert.equal(target,null);
c.global.enemigos.leo_boss.vida=0;assert(c.tlc_salir_auto());assert.equal(target,10);assert(c.global.llaves.campana_completada);
let spawned=0;c.obj_leo_jefe=99;c.instance_create_depth=()=>spawned++;
c.tlc_spawn_leo();assert.equal(spawned,0);
c.global.enemigos.leo_boss.vida=30;c.tlc_spawn_leo();assert.equal(spawned,1);
target=null;c.tlc_cambiar_room('rm_direccion',64,272);assert.equal(target,null);
c.global.llaves.llave_archivo=true;c.global.llaves.tarjeta_p3=false;c.tlc_cambiar_room('rm_direccion',64,272);assert.equal(target,null);
c.global.llaves.tarjeta_p3=true;c.tlc_cambiar_room('rm_direccion',64,272);assert.equal(target,11);
let rewards=0;c.tlc_momo_revisar=()=>rewards++;c.obj_director=98;
c.global.enemigos.director_boss={vida:0,room:'rm_direccion'};let oldSpawn=spawned;c.tlc_spawn_director();assert.equal(spawned,oldSpawn);assert.equal(rewards,1);
c.global.enemigos.director_boss.vida=10;c.tlc_spawn_director();assert.equal(spawned,oldSpawn+1);

let restored=null,obstructed=true;
Object.assign(c,{is_undefined:v=>v===undefined,obj_infectado:90,room_get_name:()=> 'rm_pasillo',
 collision_rectangle:()=>obstructed?123:-4,instance_create_depth:(x,y,d,o,props)=>{restored=props.restore;return props;}});
c.global.enemigos.compat={vida:17,x:432,y:272,room:'rm_pasillo'};
c.room_width=640;c.room_height=352;c.tlc_spawn_enemy('compat',448,272,560,272);assert.equal(restored.x,448);assert.equal(restored.vida,17);
obstructed=false;c.global.enemigos.compat={vida:17,x:1900,y:840,room:'rm_pasillo'};c.tlc_spawn_enemy('compat',448,272,560,272);assert.equal(restored.x,448,'v1.1: fuera de la sala vuelve a su sitio');obstructed=true;c.global.enemigos.compat={vida:17,x:432,y:272,room:'rm_pasillo'};
obstructed=false;c.tlc_spawn_enemy('compat',448,272,560,272);assert.equal(restored.x,432);
c.global.enemigos.compat.vida=0;restored=null;c.tlc_spawn_enemy('compat',448,272,560,272);assert.equal(restored,null);
console.log(JSON.stringify({type:'Simulated GML, not engine',passed:24,tests:['Rooms antiguas rechazadas; salas del mapa v2 aceptadas','Sin refugio antiguo en la rejilla de la IA','Finale checks','Director requires archive key','Director requires maintenance card','Both keys permit entry','Defeated director gives rewards without respawn','Living director starts new attempt','Obstructed legacy enemy repositions preserving HP','Clear legacy position retained','Dead enemy never respawns']},null,2));
