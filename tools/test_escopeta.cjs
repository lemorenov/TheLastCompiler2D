// Actual GML functions with simulated geometry/input; not GameMaker execution.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let enemies=[],blocked=false,records=0;
const c={global:{},noone:-4,obj_infectado:1,obj_leo_jefe:2,obj_director:3,
 variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 array_create:(n,v)=>Array(n).fill(v),array_length:a=>a.length,is_undefined:v=>v===undefined,
 min:Math.min,max:Math.max,round:Math.round,abs:Math.abs,ceil:Math.ceil,
 point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),point_direction:(x,y,a,b)=>Math.atan2(y-b,a-x)*180/Math.PI,
 angle_difference:(a,b)=>((a-b+540)%360)-180,radtodeg:r=>r*180/Math.PI,arctan2:Math.atan2,
 lengthdir_x:(r,a)=>r*Math.cos(a*Math.PI/180),lengthdir_y:(r,a)=>-r*Math.sin(a*Math.PI/180),
 instance_number:()=>enemies.length,instance_find:(o,i)=>enemies[i],instance_exists:e=>e&&typeof e==='object',
 tlc_enemy_record:()=>records++,tlc_llave:()=>false};
c.tlc_sonido=()=>{};
vm.createContext(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_supervivencia/scr_tlc_supervivencia.gml','utf8'),c);
c.tlc_linea_libre=()=>!blocked;
// 0.75: la pose del arma (Alan v2) se prueba en test_alan2; aqui, modo clasico.
Object.assign(c,{variable_struct_exists:(s,k)=>Object.hasOwn(s,k),tlc_alan2_activo:()=>false,tlc_alan2_armado_visible:()=>false,array_push:(a,...v)=>a.push(...v),array_delete:(a,i,n)=>a.splice(i,n),array_resize:(a,n)=>{a.length=n;},random:n=>n/2,irandom:n=>0});
const player={x:0,y:0};function enemy(x,y,boss=false){return {x,y,vida:500,object_index:boss?2:1};}
function reset(){c.tlc_super_reset();c.global.super.escopeta=true;c.global.super.arma='escopeta';c.global.super.cartuchos_cargados=5;enemies=[];blocked=false;records=0;}
let tests=[];function test(n,f){f();tests.push(n);}
test('One shell emits five bounded rays, damage decreases with distance',()=>{
 reset();enemies=[enemy(20,0)];assert(c.tlc_escopeta_disparar(player,0));assert.equal(c.global.super.cartuchos_cargados,4);assert.equal(c.global.trazo_rayos.length,5);assert.equal(records,5);
 const close=500-enemies[0].vida;assert(close>0);assert(c.tlc_escopeta_dano(20)>c.tlc_escopeta_dano(100));
 assert(c.global.trazo_rayos.every(p=>Math.hypot(p.x,p.y)<=112.001));
});
test('Cooldown and empty weapon do not consume additional shells',()=>{
 const n=c.global.super.cartuchos_cargados;assert(!c.tlc_escopeta_disparar(player,0));assert.equal(c.global.super.cartuchos_cargados,n);
 c.global.ataque_cd=0;c.global.super.cartuchos_cargados=0;assert(!c.tlc_escopeta_disparar(player,0));
});
test('Walls block damage and all rays',()=>{
 reset();enemies=[enemy(20,0)];blocked=true;c.tlc_escopeta_disparar(player,0);assert.equal(enemies[0].vida,500);assert(c.global.trazo_rayos.every(p=>p.x===0&&p.y===0));
});
test('Each ray hits the nearest living enemy, not a second enemy behind it',()=>{
 reset();enemies=[enemy(20,0),enemy(40,0)];c.tlc_escopeta_disparar(player,0);assert(enemies[0].vida<500);assert.equal(enemies[1].vida,500);
});
test('Spread can hit distinct targets; targets outside range are unharmed',()=>{
 reset();enemies=[enemy(80,-17),enemy(80,17),enemy(160,0)];c.tlc_escopeta_disparar(player,0);
 assert(enemies[0].vida<500);assert(enemies[1].vida<500);assert.equal(enemies[2].vida,500);
});
test('Dormant Leo cannot be damaged',()=>{
 reset();enemies=[enemy(20,0,true)];c.tlc_escopeta_disparar(player,0);assert.equal(enemies[0].vida,500);
});
test('Reload transfers one shell every 36 steps and stops at capacity',()=>{
 reset();c.global.super.cartuchos_cargados=0;c.tlc_inv_add('cartuchos',8);c.tlc_recarga_iniciar();
 for(let i=0;i<35;i++)c.tlc_recarga_step();assert.equal(c.global.super.cartuchos_cargados,0);assert.equal(c.tlc_inv_count('cartuchos'),8);
 c.tlc_recarga_step();assert.equal(c.global.super.cartuchos_cargados,1);assert.equal(c.tlc_inv_count('cartuchos'),7);
 for(let i=0;i<144;i++)c.tlc_recarga_step();assert.equal(c.global.super.cartuchos_cargados,5);assert.equal(c.tlc_inv_count('cartuchos'),3);assert.equal(c.global.recarga,0);
});
test('Shooting interrupts reload without losing reserve ammunition',()=>{
 reset();c.global.super.cartuchos_cargados=1;c.tlc_inv_add('cartuchos',4);c.tlc_recarga_iniciar();
 c.tlc_escopeta_disparar(player,0);assert.equal(c.global.recarga,0);assert.equal(c.tlc_inv_count('cartuchos'),4);assert.equal(c.global.super.cartuchos_cargados,0);
});
test('Q cycles owned weapons and cancels reload without spending ammunition',()=>{
 reset();c.global.super.cuchillo=true;c.global.super.pistola=true;c.global.recarga=20;
 c.tlc_siguiente_arma();assert.equal(c.global.super.arma,'ninguna','0.75: tras la ultima arma, manos libres');assert.equal(c.global.recarga,0);
 c.tlc_siguiente_arma();assert.equal(c.global.super.arma,'cuchillo');
 c.tlc_siguiente_arma();assert.equal(c.global.super.arma,'pistola');c.tlc_siguiente_arma();assert.equal(c.global.super.arma,'escopeta');
 c.global.super.pistola=false;c.global.super.arma='cuchillo';c.tlc_siguiente_arma();assert.equal(c.global.super.arma,'escopeta');
});
test('Pistol reload remains independent from shells',()=>{
 reset();c.global.super.arma='pistola';c.global.super.pistola=true;c.global.super.cargador=2;c.tlc_inv_add('balas',10);c.tlc_inv_add('cartuchos',4);
 c.tlc_recarga_iniciar();for(let i=0;i<70;i++)c.tlc_recarga_step();assert.equal(c.global.super.cargador,8);assert.equal(c.tlc_inv_count('balas'),4);assert.equal(c.tlc_inv_count('cartuchos'),4);
});
console.log(JSON.stringify({type:'Simulated GML, not engine',passed:tests.length,tests},null,2));
