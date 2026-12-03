// Source-level state-machine checks; not a GameMaker runtime test. 0.85: prologo y epilogo con guion (escenas, cortes, elecciones).
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const keys=new Set(),held=new Set();let target=null;
const c={global:{},variable_global_exists:k=>Object.hasOwn(c.global,k),room:3,rm_final:4,rm_oficina_alan:1,rm_inicio:2,vk_enter:13,vk_space:32,vk_escape:27,vk_tab:9,vk_up:38,vk_down:40,
 keyboard_check_pressed:k=>keys.has(k),keyboard_check:k=>held.has(k),ord:s=>s.charCodeAt(0),room_goto:r=>target=r,
 array_length:a=>a.length,string_length:s=>s.length,string_char_at:(s,i)=>s.charAt(i-1),string_delete:(s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n),
 string_pos:(q,s)=>s.indexOf(q)+1,variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_set:(s,k,v)=>{s[k]=v;},is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),
 clamp:(v,a,b)=>Math.min(Math.max(v,a),b),min:Math.min,max:Math.max,abs:Math.abs,point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b)};
c.tlc_sonido=()=>{};vm.createContext(c);require('./mapa_mocks.cjs')(c);
require('./f2_harness.cjs')(c,['tlc_walk_advance']);
for(const n of ['scr_tlc_casa','scr_tlc_lobby','scr_tlc_prologo'])vm.runInContext(fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c);
const P=()=>c.global.prologo;
function step(key){keys.clear();if(key!==undefined)keys.add(key);c.tlc_prologo_step();keys.clear();}
function ready(){P().espera=0;P().trans=0;}
function leer(eleccion=0){ready();step(13);ready();for(let i=0;i<eleccion;i++)step(40);step(13);}   // completa la linea y avanza (con eleccion)
function talk(){const h=P().casa;h.x=416;h.y=186;ready();step(69);}
function hasta(cond,max=200,eleccion=0){for(let i=0;i<max&&!cond();i++)leer(eleccion);assert(cond(),'no se alcanzo el estado esperado');}
function terminarCasa(eleccion=0){talk();hasta(()=>!P().casa.dialogo,40,eleccion);const h=P().casa;h.x=96;h.y=260;ready();step(69);step(13);h.x=560;h.y=270;ready();step(69);}
function terminarLobby(){const l=P().lobby;l.x=328;l.y=210;ready();step(69);hasta(()=>!l.dialogo,40);l.x=560;l.y=266;ready();step(69);}
function alCasa(){c.room=3;target=null;c.tlc_prologo_iniciar();hasta(()=>P().casa.activa,10);}
function alLobby(){alCasa();terminarCasa();hasta(()=>P().lobby.activa,40);}
const passed=[];function test(n,f){f();passed.push(n);}

test('Empieza con el despertador y un corte a negro; ENTER heredado no salta nada',()=>{c.tlc_prologo_iniciar();const p=P();assert(p.trans>0,'corte a negro con la hora');
 assert.equal(p.lineas[0].escena,'alarma');assert(!p.casa.activa,'la casa aun no');step(13);assert.equal(p.indice,0);assert.equal(p.letras,0);});
test('El corte a negro dura unos segundos y ENTER lo acorta',()=>{c.tlc_prologo_iniciar();const p=P();p.espera=0;const t=p.trans;step();assert.equal(p.trans,t-1);step(13);assert(p.trans<=12);});
test('Tras el despertador la casa se juega; ENTER no salta la exploracion; E con Sofia abre su dialogo',()=>{alCasa();const p=P();assert(p.casa.activa);assert.equal(p.lineas[p.indice].escena,'casa');
 ready();step(13);assert.equal(p.letras,0);talk();assert(p.casa.dialogo);assert.equal(p.indice,c.tlc_prologo_rango(p,'casa')[0]);});
test('Eleccion con Sofia: cinco minutos (marca) o llegar tarde; cada rama tiene sus lineas y ambas acaban en la despedida',()=>{
 for(const [el,marca,frase] of [[0,true,'Los mejores'],[1,false,'te lo compenso']]){
  alCasa();talk();const p=P(),vistas=[];
  for(let i=0;i<30&&p.casa.dialogo;i++){vistas.push(p.lineas[p.indice].texto);leer(el);}
  assert.equal(!!p.marcas.desayuno,marca);assert(vistas.some(t=>t.includes(frase)),frase);assert(vistas.some(t=>t.includes('pero vuelve')),'despedida');
  assert(!vistas.some(t=>t.includes(el===0?'te lo compenso':'Los mejores')),'la otra rama no se ve');assert(p.casa.hablo);}
});
test('Salir de casa pide hablar con Sofia y las llaves; el cafe y la television son opcionales',()=>{alCasa();const h=P().casa;h.x=560;h.y=270;ready();step(69);assert(h.nota.includes('Sofia'));step(13);
 h.x=232;h.y=112;ready();step(69);assert(h.nota.includes('television'));step(13);h.hablo=true;h.siguiente=c.tlc_prologo_rango(P(),'casa')[1]+1;h.x=560;h.y=270;ready();step(69);assert(h.nota.includes('llaves'));step(13);
 h.llaves=true;ready();step(69);assert(!h.activa);assert(h.salida);assert.equal(P().lineas[P().indice].escena,'viaje');assert(P().trans>0,'corte al viaje');});
test('Viaje: elegir musica corta la cancion con el mensaje oficial; la radio del tablero cambia',()=>{alCasa();terminarCasa();const p=P();
 hasta(()=>c.tlc_guion_opciones(p.lineas[p.indice]).length>1&&p.lineas[p.indice].escena==='viaje',20);
 ready();step(13);step(40);step(13);assert(p.marcas.musica);assert(p.lineas[p.indice].texto.includes('cancion vieja'));leer();assert(p.lineas[p.indice].texto.includes('mensaje oficial'));});
test('Garita: el vigilante de la noche; despues el lobby se juega',()=>{alLobby();const p=P();assert(p.lobby.activa);
 const r=c.tlc_prologo_rango(p,'parqueadero'),v=p.lineas.slice(r[0],r[1]+1);assert(v.some(l=>l.voz==='Don Rafael'));});
test('Lobby: Leo pide el carro, Alan le da las llaves de la plaza diecisiete y el director cruza el lobby',()=>{alLobby();const p=P(),r=c.tlc_prologo_rango(p,'lobby'),t=p.lineas.slice(r[0],r[1]+1).map(l=>l.texto).join(' ');
 assert(t.includes('me prestas el carro')&&t.includes('Toma las llaves')&&t.includes('plaza diecisiete')&&t.includes('director'));
 terminarLobby();assert(p.lobby.hecho);assert.equal(p.lineas[p.indice].escena,'trabajo');});
test('El ascensor exige hablar con Leo; las notas opcionales no cuentan',()=>{alLobby();const l=P().lobby;l.x=560;l.y=266;ready();step(69);assert(l.nota.includes('Leo'));assert(l.activa);step(13);
 l.x=460;l.y=170;ready();step(69);assert(l.nota.includes('Registro'));assert(!l.hablo);});
test('11:00 simulacro y 11:24 Leo trae cafe y tose (enlaza con el diario de Tomas); 15:00 el brote; termina en la oficina',()=>{alLobby();terminarLobby();const p=P(),vistas=[];
 for(let i=0;i<80&&P();i++){vistas.push(P().lineas[P().indice]);leer();}
 assert.equal(c.global.prologo,undefined);assert.equal(target,c.rm_piso3);assert(c.global.cambio_room);
 const t=vistas.map(l=>l.texto).join(' ');assert(t.includes('simulacro')&&t.includes('tose')&&t.includes('ventilacion')&&t.includes('protocolo de contencion'.replace('p','P')));
 assert(vistas.some(l=>l.hora==='11:24')&&vistas.some(l=>l.hora==='15:00'));});
test('La eleccion del desayuno se recuerda en la partida para el epilogo',()=>{c.global.llaves={};alCasa();talk();hasta(()=>!P().casa.dialogo,40,0);const p=P();assert(p.marcas.desayuno);
 c.tlc_prologo_fin();assert(c.global.llaves.prologo_desayuno);});
test('Omitir pide confirmacion y se puede cancelar; la pausa congela',()=>{c.room=3;target=null;c.tlc_prologo_iniciar();ready();step(27);assert(P().pausa);step(13);assert.equal(P().letras,0);step(27);
 step(9);assert(P().saltar);step(27);assert(!P().saltar);assert.equal(target,null);step(9);step(13);assert.equal(target,c.rm_piso3);});
test('Pausa al titulo limpia el prologo; una partida nueva vuelve a empezar',()=>{c.tlc_prologo_iniciar();ready();step(27);step(77);assert.equal(target,2);assert.equal(c.global.prologo,undefined);
 c.tlc_prologo_iniciar();assert(!P().casa.hablo);assert(!P().casa.llaves);assert.equal(P().indice,0);});
test('Todas las lineas en ASCII, con voz, hora y lugar; los saltos apuntan a etiquetas existentes',()=>{for(const datos of [c.tlc_prologo_datos(),c.tlc_epilogo_datos()]){const p={lineas:datos,marcas:{}};
 for(const l of datos){assert(/^[\x20-\x7e]+$/.test(l.texto+l.voz+l.hora+l.lugar),l.texto);
  if(l.ir)assert(c.tlc_guion_indice(p,l.ir)>=0,l.ir);for(const o of (l.opciones||[]))assert(c.tlc_guion_indice(p,o.ir)>=0,o.ir);}}});

// --- Epilogo ---
function epilogo(llaves,enemigos,eleccion=0){c.room=4;target=null;c.global.llaves=llaves;c.global.enemigos=enemigos;c.tlc_epilogo_iniciar();const v=[];
 for(let i=0;i<60&&!P().fin;i++){v.push(P().lineas[P().indice]);leer(eleccion);}assert(P().fin);return v;}
test('Epilogo: el carro se resiste (dos intentos), la reja, la llamada, el control y la casa; acaba en el resumen y vuelve al titulo',()=>{
 const v=epilogo({},{});const t=v.map(l=>l.texto).join(' ');
 for(const f of ['tose y se apaga','y arranca','reja','Cierra con llave','Viene de la zona de LabGit','Sofia lo abraza','Proyecto COMPILA'])assert(t.includes(f),f);
 assert.equal(target,null);step(13);assert.equal(target,2);assert.equal(c.global.prologo,undefined);c.room=3;});
test('Epilogo: credencial de Leo, desayuno y director cambian lineas',()=>{
 let t=epilogo({credencial_leo:true,prologo_desayuno:true},{director_boss:{vida:0}}).map(l=>l.texto).join(' ');
 assert(t.includes('su credencial')&&t.includes('cinco minutos')&&t.includes('hallado sin vida'));assert(!t.includes('no ha sido localizado'));
 t=epilogo({},{director_boss:{vida:300}}).map(l=>l.texto).join(' ');
 assert(!t.includes('su credencial')&&t.includes('cerrar la puerta')&&t.includes('me debes una cena')&&t.includes('no ha sido localizado'));
 const a=epilogo({},{},0).map(l=>l.texto).join(' '),b=epilogo({},{},1).map(l=>l.texto).join(' ');
 assert(a.includes('No estoy herido')&&!a.includes('suegra'));assert(b.includes('suegra')&&!b.includes('No estoy herido'));c.room=3;});
test('Epilogo: no se juega la casa ni el lobby',()=>{c.room=4;c.global.llaves={};c.tlc_epilogo_iniciar();const v=[];for(let i=0;i<60&&!P().fin;i++){assert(!P().casa.activa&&!P().lobby.activa);leer();}c.room=3;});
console.log(JSON.stringify({type:'Simulated input on GML source; not GameMaker',passed:passed.length,tests:passed},null,2));
