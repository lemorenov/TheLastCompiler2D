// Exercises the actual event source with simulated primitives, not GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let wall=false,notices=0,parentCalls=0;
const alan={x:200,y:100};
const c={global:{super:{dificultad:1},llaves:{combate_leo:true}},id:10,obj_alan:1,obj_pared:2,x:80,y:100,
 event_inherited:()=>parentCalls++,make_color_rgb:()=>0,tlc_enemy_record:()=>{},
 tlc_llave:k=>c.global.llaves[k]===true,variable_struct_set:(s,k,v)=>s[k]=v,
 tlc_aviso:()=>notices++,tlc_leo_recompensa_spawn:()=>{},tlc_cine_iniciar:()=>true,tlc_simulacion:()=>!c.paused,instance_find:()=>alan,instance_exists:v=>!!v,
 point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),point_direction:(x,y,a,b)=>Math.atan2(y-b,a-x)*180/Math.PI,
 lengthdir_x:(r,a)=>r*Math.cos(a*Math.PI/180),lengthdir_y:(r,a)=>-r*Math.sin(a*Math.PI/180),
 tlc_linea_libre:()=>true,place_meeting:()=>wall,tlc_herir:n=>c.damage=n};
c.tlc_sonido=()=>{};
vm.createContext(c);
const create=fs.readFileSync('work/objects/obj_leo_jefe/Create_0.gml','utf8');
const step=fs.readFileSync('work/objects/obj_leo_jefe/Step_0.gml','utf8').replace(/\bexit;/g,'return;');
vm.runInContext('function bossCreate(){'+create+'}\nfunction bossStep(){'+step+'}',c);
const tests=[];function test(n,f){f();tests.push(n);}
test('Health scales across four difficulties and resets partial attempts',()=>{
 for(const [d,hp] of [180,240,300,360].entries()){c.global.super.dificultad=d;c.vida=1;c.bossCreate();assert.equal(c.vida,hp);}
 c.global.super.dificultad=1;c.bossCreate();
});
test('Inactive encounter and paused game do not move or consume phase timer',()=>{
 c.global.llaves.combate_leo=false;const time=c.reloj_leo;c.bossStep();assert.equal(c.reloj_leo,time);
 c.global.llaves.combate_leo=true;c.paused=true;c.bossStep();assert.equal(c.reloj_leo,time);c.paused=false;
});
test('Combat start: one second roar without moving, then the chase',()=>{
 const x=c.x,y=c.y,calls=parentCalls;c.bossStep();assert.equal(c.fase_leo,'recuperar');assert.equal(c.reloj_leo,59);
 for(let i=0;i<59;i++)c.bossStep();assert.equal(c.x,x);assert.equal(c.y,y);assert.equal(parentCalls,calls,'sin perseguir ni agarrar');
 assert.equal(c.fase_leo,'seguir');c.bossStep();assert(c.combate_iniciado,'solo una vez por intento');assert.equal(c.fase_leo,'seguir');
});
test('Charge has 45 frame warning and locks the original direction',()=>{
 c.reloj_leo=0;c.bossStep();assert.equal(c.fase_leo,'aviso');assert.equal(c.reloj_leo,45);const dir=c.direccion_carga;
 alan.y=200;for(let i=0;i<45;i++)c.bossStep();assert.equal(c.fase_leo,'carga');assert.equal(c.direccion_carga,dir);
});
test('Wall stops charge without moving through it; recovery lasts 75 frames',()=>{
 wall=true;const x=c.x,y=c.y;c.bossStep();assert.equal(c.x,x);assert.equal(c.y,y);assert.equal(c.fase_leo,'recuperar');assert.equal(c.reloj_leo,75);
 wall=false;for(let i=0;i<75;i++)c.bossStep();assert.equal(c.fase_leo,'seguir');
});
test('Charge moves by bounded substeps and applies contact damage',()=>{
 c.fase_leo='carga';c.reloj_leo=28;c.direccion_carga=0;alan.x=c.x+2;alan.y=c.y;const old=c.x;
 c.bossStep();assert.equal(c.x-old,3);assert.equal(c.damage,22);
});
test('Defeat records narrative flag once and disables attacks',()=>{
 c.vida=0;const old=c.x;c.bossStep();c.bossStep();assert(c.global.llaves.leo_derrotado);assert.equal(notices,1);assert.equal(c.x,old);
});
console.log(JSON.stringify({type:'Boss event GML in simulated JS harness; not engine',passed:tests.length,tests},null,2));
