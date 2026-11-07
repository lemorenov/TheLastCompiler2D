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

let held=false,pressed=false;
Object.assign(c,{string:String,ord:s=>s.charCodeAt(0),keyboard_check_pressed:()=>false,mouse_check_button:()=>held,mouse_check_button_pressed:()=>pressed,mb_left:1,mouse_x:100,mouse_y:0});
function arm(name,n){reset();c.global.super[name]=true;c.global.super.arma=name;const cfg=c.tlc_arma_config(name);c.global.super[cfg.campo]=n;c.global.input_locked=false;held=false;pressed=false;}
let tests=[];function test(n,f){f();tests.push(n);}
test('MP5 fires repeatedly while held at six-step intervals',()=>{
 arm('mp5',24);enemies=[enemy(100,0)];held=true;
 for(let i=0;i<24;i++){pressed=i===0;if(c.global.ataque_cd>0)c.global.ataque_cd--;c.tlc_combate(player);}
 assert.equal(c.global.super.cargador_mp5,20);assert.equal(enemies[0].vida,468);assert.equal(enemies[0].aturdido,2);
});
test('Magnum fires once per click despite holding, with distinct damage and cooldown',()=>{
 arm('magnum',6);enemies=[enemy(100,0)];held=true;pressed=true;c.tlc_combate(player);
 assert.equal(c.global.super.cargador_magnum,5);assert.equal(enemies[0].vida,425);assert.equal(c.global.ataque_cd,70);
 pressed=false;for(let i=0;i<100;i++){if(c.global.ataque_cd>0)c.global.ataque_cd--;c.tlc_combate(player);}
 assert.equal(c.global.super.cargador_magnum,5);
});
test('Pistol remains semi automatic with original damage',()=>{
 arm('pistola',8);enemies=[enemy(100,0)];held=true;pressed=true;c.tlc_combate(player);assert.equal(enemies[0].vida,466);
 pressed=false;c.global.ataque_cd=0;c.tlc_combate(player);assert.equal(c.global.super.cargador,7);
});
test('MP5 and Magnum reload their own pools at 95 and 105 steps',()=>{
 arm('mp5',4);c.tlc_inv_add('balas_mp5',30);c.tlc_inv_add('balas_magnum',6);c.tlc_recarga_iniciar();
 assert.equal(c.global.recarga,95);for(let i=0;i<95;i++)c.tlc_recarga_step();assert.equal(c.global.super.cargador_mp5,24);assert.equal(c.tlc_inv_count('balas_mp5'),10);assert.equal(c.tlc_inv_count('balas_magnum'),6);
 c.global.super.magnum=true;c.global.super.arma='magnum';c.global.super.cargador_magnum=0;c.tlc_recarga_iniciar();assert.equal(c.global.recarga,105);
 for(let i=0;i<105;i++)c.tlc_recarga_step();assert.equal(c.global.super.cargador_magnum,6);assert.equal(c.tlc_inv_count('balas_mp5'),10);assert.equal(c.tlc_inv_count('balas_magnum'),0);
});
test('Q cycles all five owned weapons plus empty hands (0.75) and preserves each loaded magazine',()=>{
 arm('mp5',12);c.global.super.cuchillo=true;c.global.super.pistola=true;c.global.super.magnum=true;c.global.super.cargador_magnum=3;
 for(const expected of ['magnum','ninguna','cuchillo','pistola','escopeta','mp5']){c.tlc_siguiente_arma();assert.equal(c.global.super.arma,expected);}
 assert.equal(c.global.super.cargador_mp5,12);assert.equal(c.global.super.cargador_magnum,3);
});
test('Reload prevents automatic fire; switching cancels without spending reserve',()=>{
 arm('mp5',2);c.tlc_inv_add('balas_mp5',24);c.tlc_recarga_iniciar();held=true;pressed=true;c.tlc_combate(player);assert.equal(c.global.super.cargador_mp5,2);
 c.global.super.magnum=true;c.tlc_siguiente_arma();assert.equal(c.global.recarga,0);assert.equal(c.tlc_inv_count('balas_mp5'),24);assert.equal(c.global.super.cargador_mp5,2);
});
test('Empty MP5, locked input, walls and dormant Leo are respected',()=>{
 arm('mp5',0);held=true;pressed=true;enemies=[enemy(100,0)];c.tlc_combate(player);assert.equal(enemies[0].vida,500);assert.equal(c.global.super.cargador_mp5,0);
 c.global.super.cargador_mp5=5;c.global.input_locked=true;c.tlc_combate(player);assert.equal(c.global.super.cargador_mp5,5);
 c.global.input_locked=false;blocked=true;c.tlc_combate(player);assert.equal(enemies[0].vida,500);
 blocked=false;c.global.ataque_cd=0;enemies=[enemy(100,0,true)];c.tlc_combate(player);assert.equal(enemies[0].vida,500);
});
test('Direct keys select owned weapons, ignore missing ones and respect input lock',()=>{
 arm('mp5',10);c.global.super.magnum=true;const keys=new Set([53]);c.keyboard_check_pressed=k=>keys.has(k);
 c.tlc_combate(player);assert.equal(c.global.super.arma,'magnum');keys.clear();keys.add(50);c.tlc_combate(player);assert.equal(c.global.super.arma,'magnum');
 keys.clear();keys.add(52);c.global.input_locked=true;c.tlc_combate(player);assert.equal(c.global.super.arma,'magnum');c.keyboard_check_pressed=()=>false;
});
test('AK automatic damage, own ammunition and 30-round reload',()=>{
 arm('ak',30);enemies=[enemy(100,0)];held=true;
 for(let i=0;i<16;i++){pressed=i===0;if(c.global.ataque_cd>0)c.global.ataque_cd--;c.tlc_combate(player);}
 assert.equal(c.global.super.cargador_ak,28);assert.equal(enemies[0].vida,470);
 held=false;pressed=false;c.global.super.cargador_ak=0;c.tlc_inv_add('balas_ak',60);c.tlc_recarga_iniciar();assert.equal(c.global.recarga,100);
 for(let i=0;i<100;i++)c.tlc_recarga_step();assert.equal(c.global.super.cargador_ak,30);assert.equal(c.tlc_inv_count('balas_ak'),30);
});
test('0.75: partida nueva sin arma; con las manos libres el clic no ataca; 0 guarda el arma',()=>{
 c.tlc_super_reset();assert.equal(c.global.super.arma,'ninguna');assert.equal(c.global.super.ninguna,true);
 c.global.input_locked=false;c.global.ataque_cd=0;c.global.recarga=0;enemies=[enemy(10,0)];pressed=true;c.tlc_combate(player);
 assert.equal(enemies[0].vida,500);assert.equal(c.global.ataque_cd,0);assert.equal(c.tlc_arma_hud(),'SIN ARMA');
 c.global.super.pistola=true;c.global.super.arma='pistola';c.global.super.cargador=8;c.tlc_combate(player);
 assert.equal(enemies[0].vida,466);assert.equal(c.global.combate_fx.retroceso,6,'retroceso de la pose');
 const key=c.keyboard_check_pressed;c.keyboard_check_pressed=k=>k===48;pressed=false;c.tlc_combate(player);assert.equal(c.global.super.arma,'ninguna');c.keyboard_check_pressed=key;
});
test('0.75: casquillos: saltan, caen al suelo, rebotan y desaparecen; como mucho 16',()=>{
 c.tlc_combate_fx_reset();for(let i=0;i<20;i++)c.tlc_casquillo(100,100,1);
 const fx=c.global.combate_fx;assert.equal(fx.casquillos.length,16);assert(fx.casquillos[0].vx<0,'salen hacia atras');
 let minY=100;for(let i=0;i<10;i++){c.tlc_combate_fx_step();minY=Math.min(minY,fx.casquillos[0].y);}
 assert(minY<100,'suben');for(let i=0;i<20;i++)c.tlc_combate_fx_step();assert(fx.casquillos[0].y<=fx.casquillos[0].suelo,'no atraviesan el suelo');
 for(let i=0;i<20;i++)c.tlc_combate_fx_step();assert.equal(fx.casquillos.length,0);
 c.tlc_combate_fx_reset();
});
test('Dormant director is immune, active director takes weapon damage',()=>{
 arm('magnum',6);enemies=[{...enemy(100,0),object_index:3}];pressed=true;c.tlc_combate(player);assert.equal(enemies[0].vida,500);
 c.global.ataque_cd=0;c.tlc_llave=k=>k==='combate_director';c.tlc_combate(player);assert.equal(enemies[0].vida,425);c.tlc_llave=()=>false;
});

c.array_resize=(a,n)=>{a.length=n;};
test('Hit and miss feedback reflects real collision',()=>{
 arm('pistola',8);enemies=[enemy(100,0)];pressed=true;c.tlc_combate(player);
 assert.equal(c.global.combate_fx.impactos.length,1);assert.equal(c.global.combate_fx.disparo,3);
 arm('pistola',8);enemies=[enemy(100,0)];blocked=true;pressed=true;c.tlc_combate(player);
 assert.equal(c.global.combate_fx.impactos.length,0);assert.equal(c.global.combate_fx.disparo,3);
});
test('Fatal hit and shotgun pellets share one target marker',()=>{
 arm('escopeta',5);enemies=[enemy(20,0)];enemies[0].vida=5;pressed=true;c.tlc_combate(player);
 assert.equal(c.global.combate_fx.impactos.length,1);assert.equal(c.global.combate_fx.impactos[0].fatal,true);
});
test('Empty warning is throttled without AI noise or ammunition mutation',()=>{
 arm('pistola',0);let sounds=0;c.tlc_sonido=()=>sounds++;pressed=true;
 c.tlc_combate(player);c.tlc_combate(player);
 assert.equal(sounds,1);assert.equal(c.global.ruido.radio,0);assert.equal(c.global.super.cargador,0);
 assert.equal(c.global.combate_fx.disparo,0);assert.equal(c.tlc_arma_estado(),'SIN MUNICION');
 c.tlc_inv_add('balas',2);assert.equal(c.tlc_arma_estado(),'VACIA - R recarga');
 for(let i=0;i<30;i++)c.tlc_combate_fx_step();c.tlc_combate(player);assert.equal(sounds,2);
 c.tlc_recarga_iniciar();assert.equal(c.tlc_arma_estado(),'Recargando...');
});
test('Markers expire together, are bounded and reset between sessions',()=>{
 reset();for(let i=0;i<20;i++)c.tlc_impacto(i,20,false);
 assert.equal(c.global.combate_fx.impactos.length,12);
 for(let i=0;i<10;i++)c.tlc_combate_fx_step();assert.equal(c.global.combate_fx.impactos.length,0);
 c.tlc_impacto(1,2,false);c.tlc_super_reset();assert.equal(c.global.combate_fx.impactos.length,0);
});

test('Inventory ordering preserves selected stack and all quantities',()=>{
 reset();c.global.super.inv[5]={item:'cura',n:2};c.global.super.inv[9]={item:'balas',n:7};c.global.inv_cursor=9;
 c.tlc_inv_ordenar();assert.equal(c.global.inv_cursor,1);assert.equal(c.global.super.inv[1].item,'balas');
 assert.equal(c.tlc_inv_count('cura'),2);assert.equal(c.tlc_inv_count('balas'),7);
});
test('Inventory explains actual healing without consuming items',()=>{
 reset();c.global.super.inv[0]={item:'cura',n:2};c.global.super.vida=90;
 assert.equal(c.tlc_inv_detalle(0),'ENTER: recuperar 10 de salud.');assert.equal(c.tlc_inv_count('cura'),2);
 c.global.super.vida=100;assert(c.tlc_inv_detalle(0).includes('Salud completa'));
 assert(c.tlc_inv_detalle(11).includes('Espacio libre'));
});
test('Battery detail distinguishes missing equipment and full charge',()=>{
 reset();c.global.super.inv[0]={item:'bateria',n:1};
 assert(c.tlc_inv_detalle(0).includes('encontrar'));
 c.global.super.linterna=true;assert(c.tlc_inv_detalle(0).includes('completa'));
 c.global.super.bateria=10;assert(c.tlc_inv_detalle(0).includes('100%'));
});

test('Pickup capacity counts compatible partial stacks and empty slots',()=>{
 reset();c.global.super.inv=Array.from({length:12},()=>({item:'cura',n:3}));
 assert.equal(c.tlc_inv_capacidad('balas'),0);
 c.global.super.inv[0]={item:'balas',n:20};assert.equal(c.tlc_inv_capacidad('balas'),4);
 c.global.super.inv[1]=undefined;assert.equal(c.tlc_inv_capacidad('balas'),28);
 const before=JSON.stringify(c.global.super.inv);assert.equal(c.tlc_inv_add('balas',29),false);
 assert.equal(JSON.stringify(c.global.super.inv),before);
 assert(c.tlc_recogida_aviso('balas',29,false).includes('28'));
 assert(c.tlc_recogida_aviso('balas',16,true).includes('x16'));
 assert.equal(c.tlc_recogida_aviso('pistola',1,true),'Obtenido: Pistola');
});

test('Organize merges partial stacks, preserves totals and selected item',()=>{
 reset();c.global.super.inv[1]={item:'balas',n:20};c.global.super.inv[4]={item:'cura',n:1};
 c.global.super.inv[7]={item:'balas',n:10};c.global.super.inv[9]={item:'cura',n:2};c.global.inv_cursor=9;
 c.tlc_inv_ordenar();assert.equal(c.tlc_inv_count('balas'),30);assert.equal(c.tlc_inv_count('cura'),3);
 assert.equal(c.global.super.inv.filter(Boolean).length,3);
 assert.equal(c.global.super.inv[c.global.inv_cursor].item,'cura');
 for(const s of c.global.super.inv.filter(Boolean))assert(s.n<=c.tlc_item_limite(s.item));
 const before=JSON.stringify(c.global.super.inv);c.tlc_inv_ordenar();assert.equal(JSON.stringify(c.global.super.inv),before);
});
test('Organize empty inventory and full distinct stacks safely',()=>{
 reset();c.global.inv_cursor=11;c.tlc_inv_ordenar();assert.equal(c.global.inv_cursor,11);
 assert.equal(c.global.super.inv.filter(Boolean).length,0);
 c.global.super.inv=Array.from({length:12},()=>({item:'balas',n:24}));
 c.tlc_inv_ordenar();assert.equal(c.tlc_inv_count('balas'),288);assert.equal(c.global.super.inv.filter(Boolean).length,12);
});

test('Consumable feedback reports actual healing and preserves unused resources',()=>{
 reset();c.tlc_inv_add('cura',2);c.global.super.vida=90;c.tlc_usar_slot(0);
 assert.equal(c.global.super.vida,100);assert(c.global.aviso.includes('+10 salud'));assert.equal(c.tlc_inv_count('cura'),1);
 c.tlc_usar_slot(0);assert.equal(c.tlc_inv_count('cura'),1);
 c.tlc_usar_slot(11);assert(c.global.aviso.includes('vacia'));
});
test('Battery feedback distinguishes absent equipment, full charge and successful use',()=>{
 reset();c.tlc_inv_add('bateria',2);c.tlc_usar_slot(0);assert(c.global.aviso.includes('encontrar'));
 c.global.super.linterna=true;c.tlc_usar_slot(0);assert(c.global.aviso.includes('completa'));
 assert.equal(c.tlc_inv_count('bateria'),2);c.global.super.bateria=20;c.tlc_usar_slot(0);
 assert.equal(c.tlc_inv_count('bateria'),1);assert.equal(c.global.super.bateria,100);assert(c.global.aviso.includes('reemplazada'));
});
console.log(JSON.stringify({type:'GML combat with mocked input/geometry; not GameMaker',passed:tests.length,tests},null,2));
