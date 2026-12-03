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
console.log(JSON.stringify({passed:tests.length,type:'v1.1 amenaza sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
