// 0.65: arenas de jefe (despacho del director y parqueadero B de Leo). GML real con primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const c={global:{llaves:{},muerto:false,panel:''},rm_direccion:30,rm_sotano:31,rm_parqueadero:32,room:30,current_time:0,
 obj_director:1,obj_leo_jefe:2,instancias:{},array_length:a=>a.length,make_color_rgb:(r,g,b)=>[r,g,b],sin:Math.sin,max:Math.max,
 is_undefined:v=>v===undefined,variable_struct_exists:(s,k)=>Object.hasOwn(s,k)};
c.instance_find=o=>c.instancias[o];c.instance_exists=v=>!!v;c.tlc_llave=k=>c.global.llaves[k]===true;
c.variable_global_exists=c.variable_global_exists||(k=>false);   // v1.1: el relampago mira la tormenta (scr_tlc_lluvia)
vm.createContext(c);
// Extrae funciones concretas de un script (las demas necesitarian todo el motor).
function cargar(script,nombres){
 const text=fs.readFileSync('work/scripts/'+script+'/'+script+'.gml','utf8');
 for(const name of nombres){
  const start=text.indexOf('function '+name+'(');if(start<0)throw Error(name);
  let i=text.indexOf('{',start)+1,level=1,quote=null;
  for(;level;i++){const ch=text[i];if(quote){if(ch==='\\'){i++;continue;}if(ch===quote)quote=null;continue;}if(ch==='"'){quote=ch;continue;}if(ch==='{')level++;if(ch==='}')level--;}
  vm.runInContext(text.slice(start,i).replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c,{filename:script+'.gml'});
 }
}
vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8'),c);
cargar('scr_tlc_mapa',['tlc_luz_fuente','tlc_luz_color','tlc_jefe_apagon']);
cargar('scr_tlc_hud',['tlc_jefe_activo']);
const tests=[];function test(n,f){f();tests.push(n);}
const T=16,dir=c.tlc_mapa_datos('rm_direccion');
const libre=(d,x,y)=>!d.muros.some(m=>x>=m[0]&&x<m[0]+m[2]&&y>=m[1]&&y<m[1]+m[3])&&!d.muebles.some(m=>m[5]&&x>=m[0]&&x<m[0]+m[2]&&y>=m[1]&&y<m[1]+m[3]);

test('El despacho del director es una sala del mapa v2 colgada de P5',()=>{
 assert.equal(dir.w,640);assert.equal(dir.h,384);assert.equal(dir.padre,'rm_piso3');assert(c.tlc_mapa_salas().includes('rm_direccion'));
 const tipos=dir.muebles.map(m=>m[4]);for(const t of ['ventanal','escritorio','retrato','maqueta','cctv','columna','alfombra'])assert(tipos.includes(t),t);
 assert.equal(dir.muebles.filter(m=>m[4]==='columna').length,4,'cuatro columnas de cobertura');
});
test('Compatibilidad: el director nace en (480, 96) y la figura Momo 10 sigue en (560, 288) sobre suelo libre',()=>{
 assert(libre(dir,480,96));assert(libre(dir,560,288));
 const mundo=fs.readFileSync('work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml','utf8');assert(mundo.includes('instance_create_depth(480,96,-96,obj_director)'));
 assert(!mundo.includes('"dir_volver","salida",48,304'),'los objetos antiguos ya no se crean por codigo');
});
test('Ida y vuelta entre P5 y el despacho llegan a suelo libre',()=>{
 const p5=c.tlc_mapa_datos('rm_piso3'),ida=p5.elementos.find(e=>e[0]==='p5_despacho_director');
 assert.equal(ida[7],'rm_direccion');assert(libre(dir,ida[8],ida[9]));
 const vuelta=dir.elementos.find(e=>e[0]==='dir_volver');assert.equal(vuelta[7],'rm_piso3');assert(libre(p5,vuelta[8],vuelta[9]));
 for(const k of ['dir_encuentro','dir_nota','dir_pistola','dir_balas','dir_cura','dir_balas_ak'])assert(dir.elementos.some(e=>e[0]===k),k);
});
test('Fuentes de luz: tipos conocidos en el despacho y en la arena de Leo',()=>{
 const sot=c.tlc_mapa_datos('rm_sotano');
 for(const d of [dir,sot])for(const l of d.luces)assert(c.tlc_luz_color(l[3])!==undefined&&typeof c.tlc_luz_fuente(l[3],0)==='number',l[3]);
 const tipos=new Set(sot.luces.map(l=>l[3]));for(const t of ['baliza','emergencia','faro','fuego','intermitente'])assert(tipos.has(t),t);   // 0.67: mas el brillo de las pantallas
 assert(sot.muebles.some(m=>m[4]==='auto_alan'));assert.equal(sot.muebles.filter(m=>m[4]==='bidon_fuego').length,3);
});
test('Sin combate no hay jefe ni luz de emergencia; con el director en pie, si',()=>{
 c.room=c.rm_direccion;c.global.llaves={};c.instancias={1:{vida:300,vida_maxima:300}};
 assert.equal(c.tlc_jefe_activo(),undefined);assert.equal(c.tlc_luz_fuente('emergencia',0),0);
 c.global.llaves.combate_director=true;const j=c.tlc_jefe_activo();
 assert.equal(j.nombre,'GERMAN AUGUSTO OSORIO');assert(j.titulo.includes('LabGit'));assert(c.tlc_luz_fuente('emergencia',0)>0);
 c.instancias[1].vida=0;assert.equal(c.tlc_jefe_activo(),undefined,'derrotado: termina el ambiente de combate');
});
test('Relampagos mas seguidos durante el combate con el director',()=>{
 const cuenta=()=>{let n=0;for(let t=0;t<600000;t+=110){c.current_time=t;if(c.tlc_luz_fuente('relampago',0)>0)n++;}return n;};
 c.global.llaves={};const calma=cuenta();
 c.global.llaves.combate_director=true;c.instancias={1:{vida:300,vida_maxima:300}};const combate=cuenta();
 assert(calma>0&&combate>calma*2,calma+' / '+combate);
});
test('Leo: barra y apagon de los fluorescentes del parqueadero B solo durante su combate',()=>{
 c.room=c.rm_sotano;c.global.llaves={};c.instancias={2:{vida:240,vida_maxima:240}};
 assert(!c.tlc_jefe_apagon('PKN'));
 c.global.llaves.combate_leo=true;assert.equal(c.tlc_jefe_activo().nombre,'LEO');
 assert(c.tlc_jefe_apagon('PKN'));assert(!c.tlc_jefe_apagon('PKS'));   // v1.1: Leo, en el carril norte
 c.global.muerto=true;assert.equal(c.tlc_jefe_activo(),undefined);c.global.muerto=false;
});
test('Intermitentes del auto de Alan: encendido y apagado alternos',()=>{
 const v=new Set();for(let t=0;t<2000;t+=150){c.current_time=t;v.add(c.tlc_luz_fuente('intermitente',0)>0);}assert.equal(v.size,2);
});
test('Al empezar el combate: presentacion del jefe; el ascensor privado queda sellado',()=>{
 const hud=fs.readFileSync('work/scripts/scr_tlc_hud/scr_tlc_hud.gml','utf8');
 const cine=fs.readFileSync('work/scripts/scr_tlc_cine/scr_tlc_cine.gml','utf8');   // 0.82: el combate empieza al terminar la cinematica
 assert(cine.includes('global.jefe_intro=current_time;tlc_sonido("jefe");')&&hud.includes('tlc_jefe_hud();'));
 assert(!hud.includes('"DIRECTOR",0.8'),'la barra antigua se sustituye por la comun');
 const paso=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');
 assert(paso.includes('room==rm_direccion && tlc_llave("combate_director") && !tlc_director_derrotado()'));
 const luz=fs.readFileSync('work/objects/obj_tlc_luz/Draw_64.gml','utf8');assert(luz.includes('tlc_mapa_resplandor(_cx,_cy,_sx,_sy);'));
});
console.log(JSON.stringify({passed:tests.length,type:'Arenas de jefe 0.65 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
