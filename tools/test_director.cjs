const fs=require('fs'),vm=require('vm'),assert=require('assert');
let rewards=0,clear=true,wall=Infinity;const alan={x:200,y:100};
const c={global:{super:{dificultad:1},llaves:{combate_director:true},oculto:false},id:10,obj_alan:1,obj_pared:2,obj_puerta_alan:3,noone:-4,x:80,y:100,
 event_inherited:()=>{},tlc_cine_vista:()=>true,tlc_cine_iniciar:()=>true,make_color_rgb:()=>0,tlc_enemy_record:()=>{},tlc_momo_revisar:()=>rewards++,
 tlc_llave:k=>c.global.llaves[k]===true,tlc_simulacion:()=>!c.paused,
 instance_find:()=>alan,instance_exists:v=>!!v,point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),
 point_direction:(x,y,a,b)=>(Math.atan2(y-b,a-x)*180/Math.PI+360)%360,
 lengthdir_x:(r,a)=>r*Math.cos(a*Math.PI/180),lengthdir_y:(r,a)=>-r*Math.sin(a*Math.PI/180),
 place_meeting:(x,y)=>x>=wall,instance_place:()=>-4,
 tlc_linea_libre:()=>clear,tlc_herir:n=>c.damage=(c.damage||0)+n};
c.tlc_sonido=()=>{};vm.createContext(c);
for(const [name,file] of [['create','Create_0'],['step','Step_0']])vm.runInContext('function '+name+'(){'+fs.readFileSync('work/objects/obj_director/'+file+'.gml','utf8').replace(/\bexit;/g,'return;')+'}',c);
const tests=[];function test(n,f){f();tests.push(n);}
test('Health scales across four difficulties',()=>{for(const [d,hp] of [220,300,380,460].entries()){c.global.super.dificultad=d;c.create();assert.equal(c.vida,hp);}});
test('Dormant and paused encounter freezes timers',()=>{c.global.llaves.combate_director=false;c.step();assert.equal(c.reloj_director,100);c.global.llaves.combate_director=true;c.paused=true;c.step();assert.equal(c.reloj_director,100);c.paused=false;});
test('Warning locks target; sidestep avoids entire rush',()=>{c.reloj_director=0;c.step();assert.equal(c.fase_director,'marca');assert.equal(c.reloj_director,48);alan.y=180;for(let i=0;i<48+18;i++)c.step();assert.equal(c.area_y,100);assert(!c.damage);assert.equal(c.fase_director,'recuperar');assert.equal(c.reloj_director,72);});
test('Full recovery window and shorter delay below half health',()=>{c.vida=1;for(let i=0;i<72;i++)c.step();assert.equal(c.fase_director,'seguir');assert.equal(c.reloj_director,65);});
test('Swept dash stops at a one-pixel obstacle',()=>{c.x=80;c.y=100;wall=96;c.fase_director='rafaga';c.reloj_director=18;c.dash_dir=0;for(let i=0;i<3;i++)c.step();assert(c.x<96);assert.equal(c.fase_director,'recuperar');wall=Infinity;});
test('Rush deals damage at most once and requires line of sight',()=>{for(const blocked of [true,false]){c.x=80;c.y=100;alan.x=96;alan.y=100;c.damage=0;c.fase_director='rafaga';c.reloj_director=18;c.dash_dir=0;c.dash_hit=false;clear=!blocked;for(let i=0;i<18;i++)c.step();assert.equal(c.damage,blocked?0:26);}});
test('Death grants rewards exactly once',()=>{c.vida=0;c.step();c.step();assert.equal(rewards,1);assert.equal(c.damage,26);});
console.log(JSON.stringify({type:'Actual director events with simulated collision primitives; not GameMaker',passed:tests.length,tests},null,2));
