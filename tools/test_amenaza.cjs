// v1.1, fase 2 (la amenaza): velocidades, ruido al correr y el agarre, con el GML real (scr_tlc_mundo y
// scr_tlc_supervivencia) y primitivas simuladas. NO sustituye jugar en GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let ruidos=[],heridas=[];
const c={global:{ruido:{x:0,y:0,radio:0,tiempo:0,serial:0},invulnerable:0,muerto:false,super:{dificultad:1}},noone:-4,
 clamp:(v,l,h)=>Math.max(l,Math.min(h,v)),is_undefined:v=>v===undefined,instance_exists:e=>!!e&&typeof e==='object',
 variable_global_exists:k=>Object.hasOwn(c.global,k),tlc_sonido:()=>{},
 floor:Math.floor,min:Math.min,max:Math.max};
c.tlc_zumbido_factor=()=>0;   // v1.1: el zumbido del Piso 2 se prueba en test_lluvia.cjs
c.room=1;c.rm_sotano=99;   // v1.1: el eco de los pasos solo suena en el parqueadero
vm.createContext(c);
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
vm.runInContext(leer('scr_tlc_mundo'),c);
vm.runInContext(leer('scr_tlc_supervivencia'),c);
vm.runInContext(leer('scr_tlc_miedo').split(' div ').join(' / ').split(' mod ').join(' % '),c);
c.tlc_ruido=(x,y,r,d)=>{ruidos.push(r);c.global.ruido={x,y,radio:r,tiempo:d,serial:1};};
c.tlc_herir=n=>heridas.push(n);
const tests=[];function test(n,f){f();tests.push(n);}

test('Alan camina mas rapido que un infectado que patrulla, y apenas mas que uno que persigue',()=>{
 const camina=c.tlc_alan_velocidad(false,false),corre=c.tlc_alan_velocidad(false,true),sigilo=c.tlc_alan_velocidad(true,true);
 assert.equal(camina,1.7);assert.equal(corre,2.6);assert.equal(sigilo,0.9,'Shift manda aunque tambien pulse Espacio');
 const persigue=c.tlc_enemy_velocidad(1,'perseguir'),patrulla=c.tlc_enemy_velocidad(1,'patrulla');
 assert(persigue<camina && camina-persigue<0.4,'caminando se escapa a duras penas');
 assert(patrulla<persigue && c.tlc_enemy_velocidad(1,'investigar')<persigue);
 assert(c.tlc_enemy_velocidad(3,'perseguir')>camina,'en Profesional hay que correr');
 assert(c.tlc_enemy_velocidad(0,'perseguir')<c.tlc_enemy_velocidad(3,'perseguir'));
});
test('Correr hace mas ruido y mas seguido que caminar; el sigilo no hace ruido',()=>{
 const a={x:0,y:0,paso_reloj:0};
 c.tlc_pasos(a,true,true,false);assert.equal(ruidos.length,0);
 c.global.ruido.tiempo=0;c.tlc_pasos(a,true,false,false);assert.equal(ruidos.pop(),96);assert.equal(a.paso_reloj,18);
 c.global.ruido.tiempo=0;a.paso_reloj=0;c.tlc_pasos(a,true,false,true);assert.equal(ruidos.pop(),176);assert.equal(a.paso_reloj,12);
});
test('El agarre: pulsar a tiempo suelta a Alan (aranazo) y aturde al infectado',()=>{
 const e={aturdido:0,enfriamiento:0,golpe:5,arremetida:3};
 assert(c.tlc_agarre_iniciar(e));assert(c.tlc_agarre_activo());assert.equal(c.tlc_agarre_enemigo(),e);
 assert(!c.tlc_agarre_iniciar({}),'otro infectado no puede agarrarlo a la vez');
 let r='';for(let i=0;i<6;i++)r=c.tlc_agarre_paso(true);
 assert.equal(r,'suelto');assert(!c.tlc_agarre_activo());assert.equal(heridas.pop(),6);
 assert.equal(e.aturdido,70);assert.equal(e.golpe,0);assert.equal(e.arremetida,0);assert(e.enfriamiento>=150 && e.arremetida_cd>=180,'tarda en volver');assert(c.global.invulnerable>=90);c.global.invulnerable=0;
});
test('El agarre: forcejeando poco, a los 80 fotogramas (Normal) muerde',()=>{
 const e={};c.tlc_agarre_iniciar(e);let r='';
 for(let i=0;i<79;i++){r=c.tlc_agarre_paso(i%20===0);assert.equal(r,'','4 pulsaciones no bastan');}
 r=c.tlc_agarre_paso(false);assert.equal(r,'mordido');assert.equal(heridas.pop(),28);assert(!c.tlc_agarre_activo());c.global.invulnerable=0;
});
test('No hay agarre si Alan es invulnerable o esta muerto; la dificultad pide mas pulsaciones',()=>{
 c.global.invulnerable=30;assert(!c.tlc_agarre_iniciar({}));c.global.invulnerable=0;
 c.global.muerto=true;assert(!c.tlc_agarre_iniciar({}));c.global.muerto=false;
 assert(c.tlc_agarre_reglas(0)[0]<c.tlc_agarre_reglas(3)[0]);assert(c.tlc_agarre_reglas(0)[1]>c.tlc_agarre_reglas(3)[1]);
});
test('Sustos con consecuencia: uno de cada cuatro golpes, pasos o apagones trae un infectado (dos como mucho)',()=>{
 for(const t of ['golpes','arrastre','gemido','pasos','apagon']){assert(c.tlc_miedo_trae_infectado(t,0.1,0),t);assert(!c.tlc_miedo_trae_infectado(t,0.3,0),t+' casi siempre no');}
 for(const t of ['sombra','linterna','susurro','cristal','chirrido'])assert(!c.tlc_miedo_trae_infectado(t,0.0,0),t+' nunca trae a nadie');
 assert(!c.tlc_miedo_trae_infectado('golpes',0.0,2),'como mucho dos por sala');
});
// v1.1 (HU-19, SCRUM-24): reaparecer en un punto seguro conservando el avance de la sesion.
{
 const rooms={rm_piso3:3,rm_piso2_segura:12,rm_sotano_segura:20};let destino=null,avisos=[];
 c.asset_get_index=n=>rooms[n]??-1;c.room_goto=r=>{destino=r;};c.tlc_aviso=t=>avisos.push(t);c.string=String;
 c.instance_number=()=>0;c.instance_find=()=>undefined;c.obj_infectado=1;
 c.tlc_mapa_get=n=>({rm_piso2_segura:{piso:'P2',segura:true},rm_sotano_segura:{piso:'S1',segura:true}})[n];
 c.tlc_ranura_lugar=(r,p)=>r==='rm_sotano_segura'?'Garita del parqueadero':'Sala segura / Piso '+p.slice(1);
 const alan={x:120,y:90};
 test('HU-19: sin sala segura visitada, el punto es la oficina del Piso 3; despues, la ultima sala segura',()=>{
  c.global.punto_recuperacion=undefined;
  assert(!c.tlc_recuperacion_registrar(alan,'rm_piso2',false),'un piso normal no es punto de recuperacion');
  assert(!c.tlc_recuperacion_hay());
  assert(c.tlc_recuperacion_registrar(alan,'rm_piso3',false));assert.equal(c.tlc_recuperacion_lugar(),'tu oficina del Piso 3');
  assert(c.tlc_recuperacion_registrar({x:40,y:60},'rm_piso2_segura',true));
  assert.deepEqual({...c.global.punto_recuperacion},{room:'rm_piso2_segura',x:40,y:60});
  assert(!c.tlc_recuperacion_registrar(alan,'rm_piso3',false),'volver al Piso 3 no borra la sala segura');
  assert.equal(c.tlc_recuperacion_lugar(),'Sala segura / Piso 2');
  assert(!c.tlc_recuperacion_registrar(undefined,'rm_sotano_segura',true),'sin Alan no se registra');
 });
 test('HU-19: al morir y reaparecer se conservan llaves, puertas y objetos; vuelve con 50 de salud',()=>{
  c.global.punto_recuperacion={room:'rm_sotano_segura',x:150,y:100};
  c.global.llaves={tarjeta_p3:true,modulo_datos:true};c.global.estado_puertas={'rm_piso1:qa':{abierta:true,desbloqueada:true}};
  c.global.recogidos={momo_03:true};c.global.super.vida=0;c.global.muerto=true;c.global.agarre={};c.global.panel='inventario';
  assert(c.tlc_reaparecer());
  assert.equal(destino,20);assert.deepEqual({...c.global.destino},{x:150,y:100});
  assert.equal(c.global.super.vida,50);assert(!c.global.muerto);assert.equal(c.global.agarre,undefined);assert.equal(c.global.panel,'');
  assert(c.global.llaves.tarjeta_p3 && c.global.llaves.modulo_datos,'las llaves siguen');
  assert(c.global.estado_puertas['rm_piso1:qa'].abierta,'la puerta hackeada sigue abierta');
  assert(c.global.recogidos.momo_03,'lo recogido sigue recogido');
  assert(avisos.pop().includes('Garita del parqueadero'));
 });
 test('HU-19: no se reaparece sin punto ni estando vivo',()=>{
  destino=null;c.global.muerto=false;assert(!c.tlc_reaparecer());
  c.global.muerto=true;c.global.punto_recuperacion=undefined;assert(!c.tlc_reaparecer());assert.equal(destino,null);
  c.global.muerto=false;
 });
 test('HU-19: Room Start registra el punto y la pantalla de muerte ofrece C - Reaparecer',()=>{
  const s=fs.readFileSync('work/objects/obj_gestor_partida/Other_4.gml','utf8');
  assert(s.indexOf('tlc_recuperacion_registrar(_alan')>s.indexOf('global.destino=undefined'),'despues de colocar a Alan');
  const h=fs.readFileSync('work/scripts/scr_tlc_hud/scr_tlc_hud.gml','utf8');
  assert(h.includes('"C - Reaparecer"') && h.includes('tlc_reaparecer()'));
  const sv=fs.readFileSync('work/scripts/scr_tlc_supervivencia/scr_tlc_supervivencia.gml','utf8');
  assert(/global\.punto_recuperacion=undefined;/.test(sv),'una partida nueva o cargada empieza sin punto');
 });
}
console.log(JSON.stringify({passed:tests.length,type:'v1.1 amenaza sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
