// Source-level harness with simulated GameMaker primitives, not engine execution.
// 0.64: banco por materia, nivel segun la dificultad, pistas progresivas. 0.73: 23 materias de la malla (460 retos) y semestre.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let seed=7; const pressed=new Set(),noise=[];
const c={global:{hack_bolsa:{},hack_ultimo:-1,super:{dificultad:1},llaves:{}},tlc_init:()=>{},
 variable_global_exists:k=>Object.hasOwn(c.global,k),
 array_length:a=>a.length,array_push:(a,...v)=>a.push(...v),array_create:(n,v)=>Array(n).fill(v),array_resize:(a,n)=>a.length=n,
 irandom:n=>{seed=(seed*1664525+1013904223)>>>0;return seed%(n+1);},
 variable_instance_exists:(o,k)=>typeof o==='object'&&o!==null&&k in o,variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 variable_struct_get_names:Object.keys,is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),
 is_string:v=>typeof v==='string',is_array:Array.isArray,is_real:v=>typeof v==='number',is_undefined:v=>v===undefined,
 floor:Math.floor,clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),chr:n=>String.fromCharCode(n),
 string:String,string_length:s=>s.length,string_lower:s=>s.toLowerCase(),string_trim:s=>s.trim(),
 string_pos:(q,s)=>s.indexOf(q)+1,string_replace_all:(s,a,b)=>s.split(a).join(b),string_copy:(s,a,n)=>s.substr(a-1,n),
 string_char_at:(s,i)=>s.charAt(i-1),string_delete:(s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n),
 ord:s=>s.charCodeAt(0),max:Math.max,min:Math.min,noone:-4,id:10,obj_cajon_llave:20,object_index:20,
 vk_escape:27,vk_enter:13,vk_backspace:8,current_time:1000,
 tlc_ruido:(...a)=>noise.push(a),tlc_aviso:()=>{},tlc_puerta_sync:()=>{},x:0,y:0};
c.tlc_sonido=()=>{};c.tlc_llave=k=>c.global.llaves[k]===true;
// 0.76: kit de puenteo y registro de repaso.
let kits=0;Object.assign(c,{tlc_inv_count:i=>i==='kit_puenteo'?kits:0,tlc_inv_take:(i,n)=>{kits-=n;return true;},array_delete:(a,i,n)=>a.splice(i,n),real:Number,string_upper:s=>s.toUpperCase()});c.global.hack_registro=[];
vm.createContext(c);const raton=require("./raton_mock.cjs")(c);
for(const name of ['scr_tlc_banco','scr_generar_hackeo','scr_tlc_interaccion','scr_tlc_guardado'])
 vm.runInContext(fs.readFileSync(`work/scripts/${name}/${name}.gml`,'utf8'),c,{filename:name+'.gml'});
c.tlc_take=(id,key)=>{if(!pressed.has(key))return false;pressed.delete(key);return true;};
c.tlc_ui_close=()=>c.closed=true;
const tests=[];function test(name,fn){fn();tests.push(name);}
const temas=[...c.tlc_banco_temas()];
// Todas las preguntas del banco, preparadas como las prepararia una puerta.
const todas=[];
for(const t of temas){const b=c.tlc_banco_tema(t);b.niveles.forEach((nivel,n)=>nivel.forEach(q=>todas.push({q,t,n,r:c.tlc_hack_preparar(q,b.nombre,t,n)})));}

const MALLA={1:['fundamentos'],2:['poo','tao','economia'],3:['estructuras','arqcomp','si'],4:['algoritmos','bd','psi'],
 5:['ingsoft','web','finanzas'],6:['ingsoft2','so','sic'],7:['auditoria','redes'],8:['mgti','fepi','tendencias'],9:['arquitectura','proyectos']};
test('23 materias de la malla, 4 niveles de 5 retos (460)',()=>{
 assert.equal(temas.length,23);assert.equal(todas.length,460);
 for(const t of temas){const b=c.tlc_banco_tema(t);assert.equal(b.niveles.length,4);b.niveles.forEach(n=>assert.equal(n.length,5));assert.equal(typeof b.profesor,'string');}
 for(const [sala,n] of [['rm_piso3',6],['rm_piso2',5],['rm_piso1',6]])assert.equal(c.tlc_banco_temas_sala(sala).length,n);
 assert.equal(c.tlc_banco_temas_sala('rm_lobby').length,23,'sin lista propia: cualquier materia');
 for(const t of ['videojuegos','mineria','nube'])assert(!temas.includes(t),t+' no esta en la malla');
});
test('Cada materia esta en su semestre de la malla',()=>{
 for(const [s,ids] of Object.entries(MALLA))for(const t of ids){assert.equal(c.tlc_banco_semestre(t),Number(s),t);assert.equal(c.tlc_banco_tema(t).semestre,Number(s));}
 assert.deepEqual(Object.values(MALLA).flat().sort(),[...temas].sort());
 assert.equal(c.tlc_banco_semestre('desconocida'),99);assert.equal(c.tlc_banco_nombre('bd'),'Bases de datos I');
});
test('Semestre N: solo salen materias de los semestres 1 a N',()=>{
 for(let s=1;s<=9;s++){
  c.global.super.semestre=s;c.global.hack_bolsa={};
  for(let i=0;i<60;i++){const r=c.scr_generar_hackeo('');assert(c.tlc_banco_semestre(r.materia)<=s,'semestre '+s+': '+r.materia);}
  for(const sala of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby'])for(let i=0;i<20;i++){const t=c.tlc_hack_elegir_tema('',sala);assert(c.tlc_banco_semestre(t)<=s,sala+' '+t);}
 }
 c.global.super.semestre=1;
 assert.equal(c.tlc_hack_elegir_tema('bd','rm_piso1'),'fundamentos','profesor de 4.o semestre con semestre 1: otra materia');
 assert.equal(c.scr_generar_hackeo('redes').materia,'fundamentos');
 c.global.super.semestre=4;assert.equal(c.tlc_hack_elegir_tema('bd','rm_piso1'),'bd');
 const p1=new Set();for(let i=0;i<60;i++)p1.add(c.tlc_hack_elegir_tema('','rm_piso1'));assert(p1.size>=2&&[...p1].every(t=>c.tlc_banco_temas_sala('rm_piso1').includes(t)),'el Piso 1 pide sus materias');
 delete c.global.super.semestre;assert.equal(c.tlc_hack_semestre(),9,'partida sin semestre: todas');
 c.global.super.semestre=9;
});
test('Los 280 retos validan y sobreviven al guardado JSON',()=>{
 for(const {r} of todas)assert(c.tlc_reto_valid(JSON.parse(JSON.stringify(r))),r.pregunta);
 for(const modo of ['seleccion','orden','terminal'])assert(todas.filter(x=>x.r.modo===modo).length>=56,modo);
});
test('Seleccion: la opcion marcada como correcta es la del banco, en cualquier posicion',()=>{
 const pos=new Set();
 for(const {q,r} of todas.filter(x=>x.r.modo==='seleccion')){assert.equal(r.opciones[r.correcta-1],q.opciones[0]);assert.equal(r.opciones.length,4);pos.add(r.correcta);}
 assert.equal(pos.size,4,'el barajado reparte la respuesta correcta');
});
test('Ordenar: la solucion reconstruye los pasos del banco y nunca llega ya resuelto',()=>{
 for(const {q,r} of todas.filter(x=>x.r.modo==='orden')){
  assert.deepEqual([...r.solucion].map(i=>r.opciones[Number(i)-1]),q.opciones);
  assert.notEqual(r.solucion,'1234'.slice(0,q.opciones.length));
 }
});
test('Escribir: acepta la solucion y cada alternativa; tolera mayusculas, tildes, espacios y ; final',()=>{
 for(const {q,r} of todas.filter(x=>x.r.modo==='terminal')){
  for(const a of [q.solucion,...q.acepta])assert(c.tlc_hack_evaluar(r,0,a),a);
  assert(c.tlc_hack_evaluar(r,0,'  '+q.solucion.toUpperCase()+' ;'),q.solucion);
  assert(!c.tlc_hack_evaluar(r,0,'respuesta inventada'),q.pregunta);
 }
 const sql=todas.find(x=>x.q.solucion==='SELECT nombre FROM empleados ORDER BY nombre').r;
 assert(c.tlc_hack_evaluar(sql,0,'select   nombre from empleados order by nombre;'));
 assert(c.tlc_hack_evaluar(sql,0,'SELECT nombre FROM empleados ORDER BY nombre ASC'));
 assert(!c.tlc_hack_evaluar(sql,0,'SELECT nombre FROM empleados'));
 const avg=todas.find(x=>x.q.solucion==='SELECT AVG(salario) FROM empleados').r;
 assert(c.tlc_hack_evaluar(avg,0,'select avg( salario ) from empleados'));
 const comp=todas.find(x=>x.q.solucion==='composicion').r;
 assert(c.tlc_hack_evaluar(comp,0,'Composici'+String.fromCharCode(243)+'n'),'tilde escrita por el jugador');
});
test('El nivel de los retos sigue la dificultad de la partida',()=>{
 for(const d of [0,1,2,3]){c.global.super.dificultad=d;c.global.hack_bolsa={};const r=c.scr_generar_hackeo('redes');assert.equal(r.nivel,d);assert.equal(r.materia,'redes');
  assert(c.tlc_banco_tema('redes').niveles[d].some(q=>q.pregunta===r.pregunta));}
 c.global.super.dificultad=1;
});
test('Bolsa por materia y nivel: 5 retos distintos antes de repetir',()=>{
 c.global.hack_bolsa={};const vistos=new Set();
 for(let i=0;i<5;i++)vistos.add(c.scr_generar_hackeo('bd').pregunta);
 assert.equal(vistos.size,5);assert.deepEqual(c.global.hack_bolsa.bd_1,[]);
 c.scr_generar_hackeo('bd');assert.equal(c.global.hack_bolsa.bd_1.length,4,'se rellena al agotarse');
 c.global.hack_bolsa=[3,1];c.scr_generar_hackeo('so');assert(c.is_struct(c.global.hack_bolsa),'bolsa antigua (arreglo) se reinicia');
 const r=c.scr_generar_hackeo('desconocida');assert(temas.includes(r.materia));
});
function setup(r){Object.assign(c,{reto_hack:r,pantalla_hack:0,respuesta_hack:'',opcion_hack:0,keyboard_string:'old',mensaje_hack:'',fallos:0,ultimo_fallo:0,closed:false,registro_contenedor:{desbloqueado:false}});pressed.clear();}
function key(k){pressed.clear();if(k!==undefined)pressed.add(k);c.tlc_hack_step();pressed.clear();}
test('Cuatro opciones: teclas 1-4 y orden de 4 pasos completo antes de validar',()=>{
 const s=todas.find(x=>x.r.modo==='seleccion').r;setup(s);key(13);key(52);assert.equal(c.opcion_hack,4);
 const o=todas.find(x=>x.r.modo==='orden'&&x.r.opciones.length===4).r;setup(JSON.parse(JSON.stringify(o)));key(13);
 key(49);key(50);key(51);key(13);assert.equal(c.fallos,0,'3 de 4 pasos: incompleto, sin alarma');assert(c.mensaje_hack.includes('Completa'));
 c.respuesta_hack='';for(const d of c.reto_hack.solucion)key(d.charCodeAt(0));key(13);assert.equal(c.pantalla_hack,2);
});
test('Pistas progresivas: aviso, pista y, desde el 4o fallo, la solucion explicada (persisten en el reto)',()=>{
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='terminal'&&x.t==='redes').r));setup(r);key(13);
 c.keyboard_string='mal';key(13);assert.equal(c.mensaje_hack,'Respuesta incorrecta.');assert.equal(r.intentos,1);
 key(13);assert(c.mensaje_hack.includes('Pista: '+r.pista));
 // 0.76: el 3er fallo simplifica la pregunta: la escrita pasa a seleccion multiple con la respuesta dentro.
 key(13);assert(c.mensaje_hack.startsWith('AYUDA: ahora puedes elegir'));assert.equal(r.modo,'seleccion');assert.equal(r.original,'terminal');
 assert.equal(r.opciones.length,4);assert.equal(r.opciones[r.correcta-1],r.solucion);assert(c.tlc_reto_valid(r),'el reto simplificado sigue siendo valido para guardar');
 const norm=r.opciones.map(o=>c.tlc_hack_normalizar(o));assert.equal(new Set(norm).size,4,'alternativas distintas');
 for(const a of r.acepta)assert(!norm.slice(0).filter((x,i)=>i!==r.correcta-1).includes(c.tlc_hack_normalizar(a)),'ninguna alternativa es una respuesta aceptada');
 const mala=r.correcta%4+1;key(48+mala);key(13);assert(c.mensaje_hack.startsWith('Solucion: '+r.correcta+') '+r.solucion));assert.equal(r.intentos,4);
 assert.equal(noise.at(-1)[2],240,'los fallos siguen haciendo ruido');
 key(48+r.correcta);key(13);assert.equal(c.pantalla_hack,2);
 const o=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='orden').r));setup(o);key(13);
 const mal=o.solucion.split('').reverse().join('');for(const d of mal)key(d.charCodeAt(0));key(13);assert(c.mensaje_hack.startsWith('Revisa el paso 1.'));
});
test('0.76: tercer fallo en seleccion: se descartan dos incorrectas (no se pueden elegir)',()=>{
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='seleccion').r));setup(r);key(13);
 const mala=r.correcta%4+1;for(let i=0;i<3;i++){key(48+mala);key(13);}
 assert(c.mensaje_hack.startsWith('AYUDA: se descartaron'));assert.equal(r.descartadas.length,2);assert(!r.descartadas.includes(r.correcta));
 key(48+r.descartadas[0]);assert.equal(c.opcion_hack,0,'una descartada no se puede elegir');
 assert(c.tlc_reto_valid(r));key(48+r.correcta);key(13);assert.equal(c.pantalla_hack,2);
});
test('0.76: tercer fallo al ordenar: el primer paso queda colocado y no se puede borrar',()=>{
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='orden'&&x.r.opciones.length===4).r));setup(r);key(13);
 const mal=r.solucion.split('').reverse().join('');
 for(let i=0;i<3;i++){c.respuesta_hack=c.tlc_hack_fijar(r,'');for(const d of mal)key(d.charCodeAt(0));key(13);}
 assert(c.mensaje_hack.startsWith('AYUDA: el primer paso'));assert.equal(c.respuesta_hack,r.solucion[0]);
 key(8);assert.equal(c.respuesta_hack,r.solucion[0],'retroceso no quita el paso fijado');
 for(const d of r.solucion.slice(1))key(d.charCodeAt(0));key(13);assert.equal(c.pantalla_hack,2);
 assert.equal(c.tlc_hack_fijar(r,'4321'.slice(0,r.solucion.length)).slice(0,1),r.solucion[0]);
});
test('0.76: registro de repaso: una entrada por pregunta fallada, con respuesta y explicacion (maximo 60)',()=>{
 c.global.hack_registro=[];
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='terminal'&&x.t==='bd').r));setup(r);key(13);
 c.keyboard_string='mal';key(13);key(13);assert.equal(c.global.hack_registro.length,1,'no se repite la misma pregunta');
 const e=c.global.hack_registro[0];assert.equal(e.p,r.pregunta);assert.equal(e.s,r.solucion);assert.equal(e.e,r.explicacion);assert.equal(e.t,r.tema);
 for(const x of todas.slice(0,70))c.tlc_hack_registrar(x.r);assert.equal(c.global.hack_registro.length,60);
 c.global.hack_registro=[];
});
test('0.76: kit de puenteo: K abre la cerradura, gasta un kit y guarda la respuesta en el repaso',()=>{
 c.global.hack_registro=[];
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='terminal').r));setup(r);
 kits=0;key(75);assert.equal(c.pantalla_hack,0,'sin kits no pasa nada');
 kits=2;key(75);assert.equal(c.pantalla_hack,2);assert.equal(kits,1);assert.equal(r.puenteada,true);assert.equal(c.global.hack_registro.length,1);
 const t=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='terminal').r));setup(t);key(13);c.keyboard_string='k';key(75);
 assert.equal(c.pantalla_hack,1,'escribiendo, la K es una letra');assert.equal(kits,1);
 const s=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='seleccion').r));setup(s);key(13);key(75);assert.equal(c.pantalla_hack,2,'en seleccion se puede usar');
 kits=0;c.global.hack_registro=[];
});
test('Los cajones del tutorial conservan su ayuda inmediata',()=>{
 const t=c.tlc_reto_cajon('llave_archivo');setup(t);key(13);c.keyboard_string='9';key(13);assert(c.mensaje_hack.includes('guarda 2'));
 const l=c.tlc_reto_cajon('linterna');setup(l);key(13);key(49);key(13);assert(c.mensaje_hack.includes('OR'));
});
test('Compendio: la respuesta en texto de cada modalidad',()=>{
 const s=todas.find(x=>x.r.modo==='seleccion');assert.equal(c.tlc_hack_respuesta(s.r),s.r.correcta+') '+s.q.opciones[0]);
 const o=todas.find(x=>x.r.modo==='orden').r;assert.equal(c.tlc_hack_respuesta(o),o.solucion.split('').join(' - '));
 const t=todas.find(x=>x.r.modo==='terminal').r;assert.equal(c.tlc_hack_respuesta(t),t.solucion);
});
test('Guardado: retos de 3 y 4 opciones, bolsa nueva y antigua; datos corruptos rechazados',()=>{
 const o=todas.find(x=>x.r.modo==='orden'&&x.r.opciones.length===4).r;
 assert(!c.tlc_reto_valid({...o,solucion:'1123'}));assert(!c.tlc_reto_valid({...o,solucion:'123'}));
 assert(!c.tlc_reto_valid({...o,acepta:[7]}));assert(!c.tlc_reto_valid({...o,modo:'unknown'}));
 assert(c.tlc_reto_valid({pregunta:'Antigua',opciones:['a','b','c'],errores:['','',''],correcta:2}),'reto de una partida 0.63');
 assert(c.tlc_reto_valid(c.tlc_reto_cajon('cuchillo')));
 // La validacion de la bolsa vive en tlc_guardado_valido: se comprueba por texto para no simular todo el guardado.
 const g=fs.readFileSync('work/scripts/scr_tlc_guardado/scr_tlc_guardado.gml','utf8');
 assert(g.includes('is_struct(_d.bolsa)')&&g.includes('tlc_num(_b[_i],0,4)'));
});
test('v1.1: un hackeo de seleccion se resuelve solo con el raton (iniciar, elegir, validar, continuar)',()=>{
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='seleccion').r));setup(r);
 const mc=c.tlc_hack_marco(),clic=(x,y)=>{raton.mover(x,y);raton.clic=true;c.tlc_hack_step();raton.clic=false;};
 const centro=b=>[(b[0]+b[2])/2,(b[1]+b[3])/2];
 clic(...centro(mc.principal));assert.equal(c.pantalla_hack,1,'boton Iniciar');
 const fila=k=>[mc.tx+40,mc.py+154+(k-1)*19+8];
 clic(...fila(r.correcta));assert.equal(c.opcion_hack,r.correcta,'clic en la opcion la elige');assert.equal(c.pantalla_hack,1);
 clic(...fila(r.correcta));assert.equal(c.pantalla_hack,2,'clic otra vez en la misma: valida');
 clic(320,100);assert.equal(c.closed,true,'en ACCESO AUTORIZADO, un clic continua');
});
test('v1.1: clic derecho o el boton Cerrar cierran la terminal',()=>{
 const r=JSON.parse(JSON.stringify(todas.find(x=>x.r.modo==='seleccion').r));setup(r);
 raton.derecho=true;c.tlc_hack_step();raton.derecho=false;assert.equal(c.closed,true);
 setup(r);const mc=c.tlc_hack_marco();raton.mover(mc.cerrar[0]+5,mc.cerrar[1]+5);raton.clic=true;c.tlc_hack_step();raton.clic=false;assert.equal(c.closed,true);
 raton.mover(-1,-1);
});
test('v1.1: hackeo con presion: el reloj depende de la dificultad, los errores restan y, si se acaba, llega el infectado',()=>{
 const sons=[],spawns=[];let cerrada=null;
 Object.assign(c,{game_get_speed:()=>60,gamespeed_fps:0,clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),round:Math.round,
  tlc_sonido_vol:(s,v)=>sons.push(s),tlc_ui_close:o=>{cerrada=o;},room_width:2000,room_height:2000,obj_alan:1,
  instance_find:()=>({x:300,y:300}),instance_exists:o=>!!o,point_direction:(x1,y1,x2,y2)=>Math.atan2(-(y2-y1),x2-x1)*180/Math.PI,
  lengthdir_x:(d,a)=>d*Math.cos(a*Math.PI/180),lengthdir_y:(d,a)=>-d*Math.sin(a*Math.PI/180),collision_rectangle:()=>-4,obj_pared:3,room:33,
  tlc_seguro:()=>false,room_get_name:()=>'rm_piso1',irandom:n=>7,tlc_spawn_enemy:(k,x,y)=>{const e={x,y};spawns.push(e);return e;},
  tlc_aviso:()=>{}});
 c.global.super.dificultad=1;
 const p={presion:true,pantalla_hack:1,x:300,y:200,object_index:1};
 c.tlc_presion_iniciar(p);assert.equal(p.presion_t,45*60,'Normal: 45 s');assert(c.tlc_presion_en_curso(p));
 for(let i=0;i<60*10;i++)assert(!c.tlc_presion_step(p));assert(sons.filter(s=>s==='paso').length>=5,'pasos que se acercan');
 p.presion_t=60*7;assert(!c.tlc_presion_step(p));assert(sons.includes('gemido'),'gemido al final');
 p.presion_t=1;assert(c.tlc_presion_step(p),'se acaba el tiempo');assert.equal(cerrada,p);assert.equal(spawns.length,1);
 assert(spawns[0].y>300,'aparece detras de Alan (la puerta queda delante)');assert.equal(spawns[0].estado,'perseguir');assert(!c.tlc_presion_en_curso(p));
 c.global.super.dificultad=3;c.tlc_presion_iniciar(p);assert.equal(p.presion_t,30*60,'Profesional: 30 s');
 const q={presion:false,pantalla_hack:1,x:0,y:0,object_index:1};c.tlc_presion_iniciar(q);assert(!c.tlc_presion_en_curso(q),'las demas puertas, sin presion');
 c.global.super.dificultad=1;
 const datos=fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8');
 for(const [r,z] of [['rm_piso2','NOC'],['rm_piso1','QA'],['rm_lobby','CLI']]){const i=datos.indexOf('case "'+r+'"'),j=datos.indexOf('case "',i+5);assert(datos.slice(i,j).includes('presion:["'+z+'"]'),r);}
});
console.log(JSON.stringify({passed:tests.length,type:'Banco de hackeos 0.64 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
