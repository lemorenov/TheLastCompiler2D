const fs=require('fs'),vm=require('vm'),assert=require('assert');
let clear=true,safe=false,noiseCalls=0;const a={x:0,y:8,paso_reloj:0};
const e={x:100,y:0,mirada:0,sentido:'luz',vida:66,clave:'p4_tecnico_02',estado:'patrulla'};
const c={global:{oculto:false,super:{linterna:true,luz:true,dificultad:1,bateria:100},ruido:{x:0,y:0,radio:96,tiempo:0,serial:0}},mouse_x:200,mouse_y:0,
 tlc_seguro:()=>safe,tlc_linea_libre:()=>clear,abs:Math.abs,
 point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),point_direction:(x,y,a,b)=>Math.atan2(y-b,a-x)*180/Math.PI,
 angle_difference:(a,b)=>((a-b+540)%360)-180,
 obj_alan:1,obj_infectado:2,instance_exists:()=>true,instance_number:()=>1,instance_find:obj=>obj===1?a:e,
 tlc_llave:()=>false,tlc_ruido:(x,y,radio,tiempo)=>{noiseCalls++;c.global.ruido={x,y,radio,tiempo,serial:noiseCalls};}};
c.tlc_sonido=()=>{};
c.tlc_zumbido_factor=()=>0;   // v1.1: el zumbido del Piso 2 se prueba en test_lluvia.cjs
c.room=1;c.rm_sotano=99;   // v1.1: el eco de los pasos solo suena en el parqueadero
let sf=0;c.tlc_sensor_factor=()=>sf;   // v1.1: luces con sensor del Piso 1 (paso probado en test_lluvia.cjs)
vm.createContext(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml','utf8'),c);
c.tlc_llave=()=>false;
const tests=[];function test(n,f){f();tests.push(n);}
test('Stable identities assign four variants and keep bosses normal',()=>{for(const k of ['p4_tecnico_02','p2_tecnico_02'])assert.equal(c.tlc_enemy_tipo(k),'luz');for(const k of ['p3_operador_02','p1_guardia_01'])assert.equal(c.tlc_enemy_tipo(k),'oido');for(const k of ['leo_boss','director_boss','sec_infectado_01'])assert.equal(c.tlc_enemy_tipo(k),'normal');});
test('Beam attracts blue enemy even facing away',()=>assert(c.tlc_enemy_detecta(e,a)));
test('Beam pointing away does not attract',()=>{c.mouse_x=-200;assert(!c.tlc_enemy_detecta(e,a));c.mouse_x=200;});
test('Off flashlight and empty Professional battery do not attract',()=>{c.global.super.luz=false;assert(!c.tlc_enemy_detecta(e,a));c.global.super.luz=true;c.global.super.dificultad=3;c.global.super.bateria=0;assert(!c.tlc_enemy_detecta(e,a));c.global.super.dificultad=1;assert(c.tlc_enemy_detecta(e,a));});
test('Beam range bounded at 144 pixels',()=>{e.x=145;assert(!c.tlc_enemy_detecta(e,a));e.x=100;});
test('Walls, hiding and refuge suppress detection',()=>{clear=false;assert(!c.tlc_enemy_detecta(e,a));clear=true;c.global.oculto=true;assert(!c.tlc_enemy_detecta(e,a));c.global.oculto=false;safe=true;assert(!c.tlc_enemy_detecta(e,a));safe=false;});
test('Amber ignores distant sight and light but detects proximity',()=>{e.sentido='oido';e.mirada=180;assert(!c.tlc_enemy_detecta(e,a));e.x=20;assert(c.tlc_enemy_detecta(e,a));e.x=100;});
test('Hearing multiplier and boundary, including noise through walls',()=>{clear=false;e.x=140;assert(c.tlc_enemy_oye(e));e.x=145;assert(!c.tlc_enemy_oye(e));e.x=100;e.sentido='normal';assert(!c.tlc_enemy_oye(e));clear=true;});
test('Normal enemy retains sight range and angle',()=>{assert(c.tlc_enemy_detecta(e,a));e.mirada=0;assert(!c.tlc_enemy_detecta(e,a));e.mirada=180;});
test('Still and stealth movement emit no steps',()=>{c.tlc_pasos(a,false,false);c.tlc_pasos(a,true,true);assert.equal(noiseCalls,0);});
test('Walking emits once per 18 moving steps',()=>{c.tlc_pasos(a,true,false);assert.equal(noiseCalls,1);for(let i=0;i<17;i++)c.tlc_pasos(a,true,false);assert.equal(noiseCalls,1);c.tlc_pasos(a,true,false);assert.equal(noiseCalls,2);});
test('Footsteps preserve active shot or alarm',()=>{c.global.ruido.radio=340;c.global.ruido.tiempo=90;a.paso_reloj=0;c.tlc_pasos(a,true,false);assert.equal(noiseCalls,2);assert.equal(c.global.ruido.radio,340);c.global.ruido.tiempo=0;a.paso_reloj=0;c.tlc_pasos(a,true,false);assert.equal(noiseCalls,3);});
test('Hiding check respects amber perception and active pursuit',()=>{e.sentido='oido';assert(!c.tlc_visto());e.estado='perseguir';assert(c.tlc_visto());clear=false;assert(!c.tlc_visto());clear=true;e.estado='patrulla';});
test('Dormant bosses do not block hiding',()=>{e.sentido='normal';e.clave='director_boss';assert(!c.tlc_visto());e.clave='leo_boss';assert(!c.tlc_visto());});
// Exercise the actual enemy Step with path movement disabled in the harness.
Object.assign(c,{id:c,x:100,y:0,vida:66,sentido:'oido',estado:'patrulla',mirada:0,
 enfriamiento:0,aturdido:0,golpe:0,ruido_visto:-1,memoria:0,dest_x:200,dest_y:0,
 arremetida:0,arremetida_dir:0,arremetida_cd:0,tlc_agarre_enemigo:()=>-4,tlc_agarre_iniciar:()=>{c.hit=true;return true;},
 replan:10,ruta:1,ruta_indice:0,path_get_number:()=>0,tlc_simulacion:()=>!c.paused,
 tlc_enemy_grid:()=>{},mp_grid_path:()=>false,path_clear_points:()=>{},path_add_point:()=>{},nav:1,
 tlc_herir:()=>{c.hit=true;}});
vm.runInContext('function enemyStep(){'+fs.readFileSync('work/objects/obj_infectado/Step_0.gml','utf8').replace(/\bexit;/g,'return;')+'}',c);
test('Enemy Step investigates heard origin without magically tracking player',()=>{
 c.global.ruido={x:140,y:0,radio:96,tiempo:20,serial:10};c.enemyStep();assert.equal(c.estado,'investigar');assert.equal(c.dest_x,140);assert.equal(c.ruido_visto,10);
 c.global.ruido.x=200;c.enemyStep();assert.equal(c.dest_x,140);
});
test('Enemy Step ignores noise originating inside refuge',()=>{
 safe=true;c.global.ruido.serial=11;c.enemyStep();assert.equal(c.dest_x,140);safe=false;
});
test('Hidden player cannot be hit by pending melee attack',()=>{
 c.global.oculto=true;c.x=10;c.golpe=1;c.enemyStep();assert(!c.hit);assert.equal(c.golpe,0);c.global.oculto=false;
});
test('Paused Step preserves attack timer',()=>{
 c.paused=true;c.golpe=12;c.enemyStep();assert.equal(c.golpe,12);c.paused=false;
});
test('Piso 1: bajo una luz de sensor encendida los infectados ven a Alan desde mas lejos',()=>{
 const en={x:a.x-200,y:a.y,sentido:'',mirada:0};
 sf=0;assert(!c.tlc_enemy_detecta(en,a),'a 200 px, a oscuras, no lo ve');
 sf=1;assert(c.tlc_enemy_detecta(en,a),'con la luz de sensor encendida, si');
 en.mirada=100;assert(c.tlc_enemy_detecta(en,a),'y con mas angulo');sf=0;assert(!c.tlc_enemy_detecta(en,a));
});
console.log(JSON.stringify({type:'GML perception functions in JS simulation; not engine',passed:tests.length,tests},null,2));
