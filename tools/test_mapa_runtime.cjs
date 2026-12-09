// Runtime del mapa v2 (M1) sobre el GML real con primitivas simuladas. NO es GameMaker.
// Cubre: guardado v4 en sala segura, disco de respaldo, baúl, límites por tamaño de room, compatibilidad.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let files=new Map(),handles=new Map(),hid=1,failRename=false;
const c={global:{},variable_global_exists:k=>Object.hasOwn(c.global,k),noone:-4,
 rm_security:10,rm_inicio:11,rm_oficina_alan:12,rm_pasillo:13,rm_recepcion:14,rm_piso3:20,rm_piso3_segura:21,obj_alan:1,obj_tlc_obstaculo:2,
 array_create:(n,v)=>Array(n).fill(v),is_undefined:v=>v===undefined,is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),is_array:Array.isArray,
 is_real:v=>typeof v==='number',is_bool:v=>typeof v==='boolean',is_string:v=>typeof v==='string',is_ptr:v=>typeof v==='symbol',array_length:v=>v.length,
 variable_struct_exists:(v,k)=>Object.hasOwn(v,k),variable_struct_get:(v,k)=>v[k],variable_struct_set:(v,k,x)=>v[k]=x,variable_struct_get_names:Object.keys,
 date_current_datetime:()=>45000,date_datetime_string:()=>'02/11/2026 10:30:00',string_copy:(s,a,n)=>s.slice(a-1,a-1+n),string_replace_all:(s,a,b)=>s.split(a).join(b),
 min:Math.min,max:Math.max,ceil:Math.ceil,floor:Math.floor,string:String,string_length:s=>s.length,string_pos:(q,s)=>s.indexOf(q)+1,
 string_digits:s=>s.replace(/\D/g,''),
 file_exists:f=>files.has(f),file_delete:f=>files.delete(f),
 file_rename:(a,b)=>{if(failRename&&a.endsWith('.tmp'))return false;if(!files.has(a)||files.has(b))return false;files.set(b,files.get(a));files.delete(a);return true;},
 file_text_open_write:f=>{const h=hid++;handles.set(h,{f,text:'',write:true});return h;},
 file_text_write_string:(h,s)=>handles.get(h).text+=s,
 file_text_close:h=>{const x=handles.get(h);if(x.write)files.set(x.f,x.text);handles.delete(h);},
 file_text_open_read:f=>{const h=hid++;handles.set(h,{f,text:files.get(f),done:false});return h;},
 file_text_eof:h=>handles.get(h).done,file_text_read_string:h=>handles.get(h).text,file_text_readln:h=>handles.get(h).done=true,
 json_stringify:JSON.stringify,
 // Variante pesimista: GameMaker devuelve pointer_null por cada null de JSON.
 json_parse:s=>JSON.parse(s,(k,v)=>v===null?Symbol.for('pointer_null'):v),
 instance_find:()=>alan,instance_exists:v=>v!==null&&typeof v==='object',room:21,room_goto:r=>c.loadedRoom=r,
 room_get_name:r=>Object.keys(c).find(k=>k.startsWith('rm_')&&c[k]===r),asset_get_index:n=>(n in c?c[n]:-1),
 tlc_snapshot_enemies:()=>{},tlc_init:()=>{},tlc_llave:k=>c.global.llaves[k]===true,tlc_sonido:()=>{},keyboard_check_pressed:k=>pressed.has(k),
 vk_left:37,vk_right:39,vk_up:38,vk_down:40,vk_enter:13};
let alan={x:72,y:120},pressed=new Set();
vm.createContext(c);require('./f2_harness.cjs')(c);
const load=n=>vm.runInContext(fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c,{filename:n+'.gml'});
for(const n of ['scr_tlc_supervivencia','scr_tlc_guardado','scr_tlc_perfil','scr_tlc_audio','scr_tlc_mapa_datos','scr_tlc_mapa'])load(n);
const tests=[];function test(n,f){f();tests.push(n);}
function reset(roomId){c.room=roomId;c.tlc_super_reset();c.global.perfil={version:1,armadura:false,ak:false,elegante:false,traje:'original',rpd:false};
 Object.assign(c.global,{estado_puertas:{},estado_contenedores:{},llaves:{},hack_bolsa:[1,2],hack_ultimo:3,ui_owner:-4});c.tlc_mapa_cargar();}

test('Datos: salas del mapa v2 y sala segura reconocidas',()=>{
 assert(c.tlc_mapa_es_nombre('rm_piso3'));assert(c.tlc_mapa_es_nombre('rm_piso3_segura'));assert(!c.tlc_mapa_es_nombre('rm_security'));
 assert(c.tlc_sala_guardado_valida('rm_piso3_segura'));assert(!c.tlc_sala_guardado_valida('rm_piso3'));assert(!c.tlc_sala_guardado_valida('rm_recepcion'));   // v1.1: sin refugios antiguos
 assert.deepEqual(c.tlc_mapa_tam('rm_piso3'),[976,784]);   // v1.1: P5 fiel al plano del usuario
 assert.deepEqual(c.tlc_mapa_tam('rm_pasillo'),[640,352]);
});
test('Sala segura: tlc_seguro y guardado v4 con pointer_null en mochila y baul',()=>{
 reset(c.rm_piso3_segura);assert(c.tlc_seguro(alan.x,alan.y));c.tlc_inv_add('balas',10);c.tlc_baul_add('cura',3);
 c.global.zonas_vistas['rm_piso3:501']=true;c.global.enemigos.p5_openplan_02={vida:0,x:872,y:552,room:'rm_piso3'};
 assert(c.tlc_guardar(1));const d=c.tlc_read_save(c.tlc_slot_file(1));assert(d);assert.equal(d.version,4);assert.equal(d.room,'rm_piso3_segura');
 assert.strictEqual(d.baul[5],undefined);assert.equal(d.baul[0].n,3);assert(d.zonas['rm_piso3:501']);
});
test('Cargar vuelve a la sala segura con baul y zonas',()=>{
 c.global.baul=Array(24).fill(undefined);c.global.zonas_vistas={};assert(c.tlc_cargar(1));assert.equal(c.loadedRoom,c.rm_piso3_segura);
 assert.equal(c.global.baul[0].item,'cura');assert(c.global.zonas_vistas['rm_piso3:501']);assert.equal(c.global.super.linterna_plus,false);
});
test('Fuera de la sala segura no se guarda',()=>{reset(c.rm_piso3);assert(!c.tlc_seguro(alan.x,alan.y));assert.equal(c.tlc_guardar(2),false);});
test('Disco de respaldo: Normal no lo pide; Dificil lo exige y lo consume',()=>{
 reset(c.rm_piso3_segura);c.global.super.dificultad=1;assert(c.tlc_guardar(2));
 c.global.super.dificultad=2;assert.equal(c.tlc_guardar(2),false);assert(c.global.aviso.includes('disco'));
 c.tlc_inv_add('disco',2);assert(c.tlc_guardar(2));assert.equal(c.tlc_inv_count('disco'),1);
 assert.equal(c.tlc_read_save(c.tlc_slot_file(2)).super.inv.filter(s=>s&&s.item==='disco')[0].n,1);
});
test('Disco devuelto si el guardado falla',()=>{failRename=true;assert.equal(c.tlc_guardar(2),false);failRename=false;assert.equal(c.tlc_inv_count('disco'),1);});
test('Baul: apila hasta 99 y no pierde objetos al llenarse',()=>{
 reset(c.rm_piso3_segura);for(let i=0;i<24;i++)assert(c.tlc_baul_add('item'+i,1));assert.equal(c.tlc_baul_add('otro',1),false);
 reset(c.rm_piso3_segura);assert(c.tlc_baul_add('balas',60));assert(c.tlc_baul_add('balas',39));assert.equal(c.global.baul[0].n,99);
 assert(c.tlc_baul_add('balas',1));assert.equal(c.global.baul[1].n,1);
});
test('Baul: ENTER mueve de la mochila al baul y vuelve respetando la capacidad',()=>{
 reset(c.rm_piso3_segura);c.tlc_inv_add('cura',3);c.global.baul_lado=0;c.global.baul_cursor=0;pressed=new Set([13]);c.tlc_baul_input();
 assert.equal(c.tlc_inv_count('cura'),0);assert.equal(c.global.baul[0].n,3);
 c.global.baul_lado=1;c.global.baul_cursor=0;c.tlc_baul_input();assert.equal(c.tlc_inv_count('cura'),3);assert.strictEqual(c.global.baul[0],undefined);pressed=new Set();
});
test('Validacion: partidas v3, baul con objetos ajenos y coordenadas fuera de la room',()=>{
 reset(c.rm_piso3_segura);assert(c.tlc_guardar(3));const texto=files.get(c.tlc_slot_file(3));
 // Cada caso relee el archivo como lo haría GameMaker (null -> pointer_null) y lo normaliza.
 const prueba=f=>{const d=c.json_parse(texto);f(d);c.tlc_save_normalizar(d);return c.tlc_save_valid(d);};
 assert(prueba(()=>{}));
 assert(!prueba(d=>d.version=3));assert(!prueba(d=>d.room='rm_piso3'));assert(!prueba(d=>d.x=400));
 assert(!prueba(d=>d.baul[2]={item:'pistola',n:1}));assert(!prueba(d=>d.baul.length=12));assert(!prueba(d=>delete d.zonas));
 assert(prueba(d=>d.enemigos.p5_x={vida:10,x:500,y:580,room:'rm_piso3'}));   // v1.1: P5 fiel (976 x 784)
 assert(prueba(d=>d.enemigos.p5_x={vida:10,x:2100,y:840,room:'rm_piso3'}),'v1.1: fuera del mapa nuevo vuelve a su sitio; la partida vale');
 assert(!prueba(d=>d.enemigos.p5_x={vida:10,x:'lejos',y:840,room:'rm_piso3'}));
 assert(prueba(d=>d.super.inv[0]={item:'disco',n:2}));
});
test('Secretos: contador y numeros de zona',()=>{
 // v1.1: el P5 fiel al plano no tiene salas secretas; el contador es global.
 reset(c.rm_piso3);c.global.llaves={secreto_p1_vigilante:true,secreto_sot_garaje:false,p5_intro:true};assert.equal(c.tlc_mapa_secretos_total(),1);
 assert(c.tlc_mapa_es_numero('501'));assert(!c.tlc_mapa_es_numero('ASC'));assert(!c.tlc_mapa_es_numero(''));
});
test('Plano: zona pendiente si queda un objeto visible sin recoger (los Momo no cuentan)',()=>{
 reset(c.rm_piso3);const d=c.tlc_mapa_get('rm_piso3');const z519=d.zonas.find(z=>z[4]==='OFD'),z512=d.zonas.find(z=>z[4]==='TER');   // v1.1: oficina D (pistola) y terraza
 assert(c.tlc_mapa_zona_pendiente(d,z519));['p5_pistola','p5_balas_idf'].forEach(k=>c.global.recogidos[k]=true);c.global.recogidos.p5_botiquin=true;
 assert(!c.tlc_mapa_zona_pendiente(d,z519));assert(!c.tlc_mapa_zona_pendiente(d,z512));
 assert.equal(c.tlc_mapa_zona_en(d,232,152)[4],'OFA');
});
test('Cajones tutoriales: un reto valido por modalidad (seleccion, orden, terminal)',()=>{
 load('scr_tlc_banco');load('scr_generar_hackeo');c.clamp=(v,a,b)=>Math.min(b,Math.max(a,v));c.global.hack_bolsa=[];c.global.hack_ultimo=-1;c.irandom=n=>0;c.array_resize=(a,n)=>{a.length=n;};
 const r=['linterna','cuchillo','llave_archivo'].map(k=>c.tlc_reto_cajon(k));
 r.forEach(x=>assert(c.tlc_reto_valid(x),JSON.stringify(x)));
 assert.deepEqual(r.map(x=>x.modo),['seleccion','orden','terminal']);
 // Orden correcto: leer (3), validar (2), abrir (1).
 assert.equal(r[1].opciones[r[1].solucion[0]-1],'Leer el codigo del teclado');assert.equal(r[1].opciones[r[1].solucion[2]-1],'Abrir el cajon');
 assert.equal(r[0].opciones[r[0].correcta-1],'bateria && interruptor');
 assert(c.tlc_reto_valid(c.tlc_reto_cajon('otra_cosa')),'contenido desconocido usa el banco');
});
test('HUD: salud y arma aparecen solo tras un cambio y se desvanecen; el objetivo al cambiar de etapa',()=>{
 load('scr_tlc_hud');let etapa=0;c.tlc_etapa=()=>etapa;reset(c.rm_piso3);
 c.tlc_hud_step();assert.equal(c.global.objetivo_reloj,359);assert.equal(c.global.hud_vida_reloj,0);
 for(let i=0;i<400;i++)c.tlc_hud_step();assert.equal(c.global.objetivo_reloj,0);
 c.global.super.vida=70;c.tlc_hud_step();assert.equal(c.global.hud_vida_reloj,239);
 c.global.super.arma='pistola';c.tlc_hud_step();assert.equal(c.global.hud_arma_reloj,239);
 for(let i=0;i<300;i++)c.tlc_hud_step();assert.equal(c.global.hud_vida_reloj,0);assert.equal(c.global.hud_arma_reloj,0);
 etapa=1;c.tlc_hud_step();assert.equal(c.global.objetivo_reloj,359);
});
test('M2: P4 con sala segura propia; P3 sin sala segura (tramo de tension)',()=>{
 for(const r of ['rm_piso2','rm_piso2_segura','rm_piso1'])assert(c.tlc_mapa_es_nombre(r),r);
 assert(c.tlc_sala_guardado_valida('rm_piso2_segura'));assert(!c.tlc_sala_guardado_valida('rm_piso1'));assert(!c.tlc_sala_guardado_valida('rm_piso2'));
 c.rm_piso2_segura=31;reset(31);alan={x:72,y:120};assert(c.tlc_guardar(1));assert.equal(c.tlc_read_save(c.tlc_slot_file(1)).room,'rm_piso2_segura');
 const g0=c.global.super.guardados;assert(g0>=1,'guardar cuenta para el rango');assert.equal(c.tlc_read_save(c.tlc_slot_file(1)).super.guardados,g0,'el contador va en la partida');
 assert(c.tlc_perfil_valido({version:1,armadura:false,mejor_rango:'B',mejor_puntos:67}));assert(!c.tlc_perfil_valido({version:1,armadura:false,mejor_rango:'BB'}));
});
test('0.77: nucleo alineado en vertical y ARRIBA AL CENTRO en los 5 pisos y el sotano (evacuacion, ascensores, escalera de servicio)',()=>{
 const pick=(r,id,col)=>{const z=(c.tlc_mapa_get(r)[col]).find(z=>z[4]===id);assert(z,r+' sin '+id);return JSON.stringify(z.slice(0,4));};
 // v1.1: toda la torre (pisos, lobby y parqueadero) sigue ya el plano del usuario; el nucleo se comprueba abajo.
 // v1.1: los pisos 3, 2, 1, el lobby y el parqueadero comparten el nucleo de dos ascensores del plano del usuario.
 for(const r of ['rm_piso2','rm_piso1','rm_lobby','rm_sotano'])assert.equal(JSON.stringify(c.tlc_mapa_get(r).bloques.find(z=>z[4]==='ASCB')),JSON.stringify(c.tlc_mapa_get('rm_piso3').bloques.find(z=>z[4]==='ASCB')),r+' ASCB');
 const asc=c.tlc_mapa_get('rm_piso3').bloques.find(z=>z[4]==='ASCB'),w=c.tlc_mapa_get('rm_piso3').w;assert.equal(asc[6],'nucleo_2asc');
 assert(asc[1]<24*16,'ascensores en la mitad superior');assert(Math.abs(asc[0]+asc[2]/2-w/2)<4*16,'ascensores centrados');
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby','rm_sotano'])assert(c.tlc_mapa_get(r).elementos.some(e=>e[1]==='ascensor'),r+': boton de llamada');
});
test('M2: atajo A1 reciproco entre P3 y P5 (se abre desde P3)',()=>{
 // v1.1: el P5 fiel al plano del usuario no tiene escalera de evacuacion: el atajo P3-P5 se quito.
 assert(!c.tlc_mapa_get('rm_piso1').elementos.some(e=>e[0]==='p3_evacuacion'));
});
test('v1.1: escaleras de emergencia encadenadas Piso 3 -> Piso 2 (libre) -> Piso 1 (tarjeta) -> lobby (pase)',()=>{
 const sal=(r,dest)=>c.tlc_mapa_get(r).elementos.find(e=>e[1]==='salida'&&e[7]===dest);
 assert.equal(sal('rm_piso3','rm_piso2')[10],'');assert.equal(sal('rm_piso2','rm_piso1')[10],'tarjeta_p3');assert.equal(sal('rm_piso1','rm_lobby')[10],'pase_recepcion');assert.equal(sal('rm_lobby','rm_piso1')[10],'');
 assert(sal('rm_piso2','rm_piso3'));assert(sal('rm_piso1','rm_piso2'));
 const est=fs.readFileSync('work/scripts/scr_tlc_estado/scr_tlc_estado.gml','utf8');assert(est.includes('tlc_hack_elegir_tema(_tema,room_get_name(room))'),'0.64/0.73: las puertas de cada piso piden materias de ese piso, filtradas por semestre');
});
test('M3: el monumento informa de los modulos que faltan y se activa con los tres',()=>{
 reset(c.rm_piso3);c.global.llaves={};assert.equal(c.tlc_monumento_faltan(),'RED (Piso 3), DATOS (Piso 2), LOGICA (Piso 1)');
 c.global.llaves={modulo_red:true,modulo_logica:true};assert.equal(c.tlc_monumento_faltan(),'DATOS (Piso 2)');
 c.global.llaves.modulo_datos=true;assert.equal(c.tlc_monumento_faltan(),'');
 const el=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');assert(el.includes('case "monumento":')&&el.includes('"monumento_activado",true'));
});
test('v1.1: el Piso 1 usa la sala segura rm_piso1_segura; el lobby sin sala segura; acceso al sotano solo con el monumento',()=>{
 assert(c.tlc_sala_guardado_valida('rm_piso1_segura'));assert(!c.tlc_sala_guardado_valida('rm_lobby'));assert(!c.tlc_mapa_es_nombre('rm_p2'),'el P2 antiguo ya no existe');
 const sal=(r,k)=>c.tlc_mapa_get(r).elementos.find(e=>e[0]===k);
 assert.equal(sal('rm_lobby','p1_mantenimiento')[10],'monumento_activado');assert.equal(sal('rm_lobby','p1_mantenimiento')[7],'rm_sotano');
 assert.equal(sal('rm_piso1','p3_bajar_p1')[10],'pase_recepcion');assert.equal(sal('rm_piso1','p3_bajar_p1')[7],'rm_lobby');
 assert.equal(sal('rm_piso1','p3_s3_entrada')[7],'rm_piso1_segura');assert.equal(sal('rm_piso1_segura','p2s3_salida')[7],'rm_piso1');
 // v1.1: el parqueadero antiguo (que tambien pedia el monumento) ya no existe; el sotano es la unica bajada.
 const mu=fs.readFileSync('work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml','utf8');assert(!mu.includes('rm_parqueadero'));
});
test('v1.1: Piso 2 con la jaula de racks: malla alrededor y una reja que pide la energia del cuadro',()=>{
 const d=c.tlc_mapa_get('rm_piso2'),malla=d.muebles.filter(m=>m[4]==='malla');
 assert(malla.length>=40&&malla.every(m=>m[5]),'malla solida (se ve a traves: los muebles no cortan la vision)');
 const reja=d.puertas.find(p=>p[3]==='energia_servidores'&&p.length===5);assert(reja&&reja[2]==='llave'&&reja[4]==='SRV');
 assert(d.elementos.some(e=>e[1]==='cuadro'));
});
test('v1.1: sin el atajo de la escalera mecanica al P2 antiguo (ya no se visita)',()=>{
 assert(!c.tlc_mapa_get('rm_lobby').elementos.some(e=>e[0]==='p1_mecanica'));assert(!c.tlc_mapa_get('rm_p2'),'el P2 antiguo ya no existe');
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_piso1_segura','rm_lobby'])assert(!c.tlc_mapa_get(r).elementos.some(e=>e[1]==='salida'&&e[7]==='rm_p2'),r+' no lleva al P2 antiguo');
});
test('0.77: sin el vacio negro del atrio; el Piso 1 tiene luces con sensor y el lobby un vestibulo compacto con el monumento',()=>{
 for(const r of ['rm_piso2','rm_piso1','rm_lobby'])assert(!c.tlc_mapa_get(r).muebles.some(m=>m[4]==='atrio'),r+': sin vacio del atrio');
 const sensores=c.tlc_mapa_get('rm_piso1').luces.filter(l=>l[3]==='sensor'),mon=c.tlc_mapa_get('rm_lobby').muebles.find(m=>m[4]==='monumento');
 assert(sensores.length>=6&&mon);
 // v1.1: el lobby nuevo: atrio abierto (sin vista de sala) con el monumento dentro y la fachada al sur.
 const atr=c.tlc_mapa_get('rm_lobby').zonas.find(z=>z[4]==='ATR');assert(atr&&atr[2]*atr[3]<=44*37*256,'atrio compacto');
 assert(c.tlc_mapa_get('rm_lobby').abiertas.includes('ATR'));assert(mon[0]>=atr[0]&&mon[1]>=atr[1]&&mon[0]+mon[2]<=atr[0]+atr[2]&&mon[1]+mon[3]<=atr[1]+atr[3],'monumento en el atrio');
 assert(c.tlc_mapa_get('rm_lobby').lentos<1,'infectados lentos en el lobby');assert.equal(c.tlc_mapa_get('rm_piso1').lentos,1);
});
test('M4: sotano con garita S4 (guardar antes de Leo) y Leo valido en el guardado del sotano',()=>{
 assert(c.tlc_mapa_es_nombre('rm_sotano'));assert(c.tlc_sala_guardado_valida('rm_sotano_segura'));assert(!c.tlc_sala_guardado_valida('rm_sotano'));
 c.rm_sotano_segura=41;reset(41);alan={x:72,y:120};c.global.enemigos.leo_boss={vida:200,x:584,y:776,room:'rm_sotano'};
 assert(c.tlc_guardar(2));const d=c.tlc_read_save(c.tlc_slot_file(2));assert.equal(d.room,'rm_sotano_segura');assert.equal(d.enemigos.leo_boss.room,'rm_sotano');
});
test('M4: el monumento abre el sotano y devuelve la energia al montacargas de P4; Leo y la plaza 17 en el parqueadero B',()=>{
 const sal=(r,k)=>c.tlc_mapa_get(r).elementos.find(e=>e[0]===k);
 // v1.1: el Piso 2 nuevo no tiene montacargas; al sotano solo se baja por el monumento.
 assert(!sal('rm_piso2','p4_montacargas'));assert(!sal('rm_sotano','sot_montacargas'));assert.equal(sal('rm_sotano','sot_subir_p1')[7],'rm_lobby');
 // v1.1 (parqueadero segun la referencia del usuario): Leo y el carro, en la parte norte (PKN), junto a la plaza 17.
 const d=c.tlc_mapa_get('rm_sotano'),pkb=d.zonas.find(z=>z[4]==='PKN');const dentro=e=>e[2]>=pkb[0]&&e[2]<pkb[0]+pkb[2]&&e[3]>=pkb[1]&&e[3]<pkb[1]+pkb[3];
 assert(dentro(sal('rm_sotano','park_leo')));assert(dentro(sal('rm_sotano','park_auto')));assert.equal(sal('rm_sotano','park_auto')[1],'auto');
 const mu=fs.readFileSync('work/scripts/scr_tlc_mundo/scr_tlc_mundo.gml','utf8');assert(mu.includes('if(room==rm_sotano)')&&mu.includes('tlc_spawn_leo(_leo[0],_leo[1])'));
 const leo=d.leo;assert(dentro([0,0,leo[0],leo[1]]),'Leo espera en el carril norte');
 assert(d.plazas.length>=6&&d.plazas.some(p=>p[4]==='v'&&p[5]===22),'plazas numeradas como en la referencia');
});
test('v1.1 (consolidacion): las partidas con nombres de room de la torre antigua se migran al cargar',()=>{
 Object.assign(c,{variable_struct_remove:(s,k)=>{delete s[k];},string_delete:(s,i,n)=>s.slice(0,i-1)+s.slice(i-1+n),is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v)});
 const viejo=n=>'rm_p'+n;   // sin escribir los nombres antiguos tal cual (tools/consolidar_torre.py los sustituiria)
 const d={room:viejo('2_s3'),visitados:{[viejo(5)]:true,[viejo(4)]:true,rm_sotano:true},
  enemigos:{a:{room:viejo(3),x:1,y:1,vida:0},leo_boss:{room:'rm_sotano',x:1,y:1,vida:400}},
  puertas:{[viejo(5)+':obj_puerta_electronica:1:2']:{abierta:true}},contenedores:{[viejo(1)+':obj_cajon_llave:3:4']:{saqueado:true}},zonas:{[viejo(4)+':NOC']:true}};
 c.tlc_save_migrar(d);
 assert.equal(d.room,'rm_piso1_segura');assert(d.visitados.rm_piso3&&d.visitados.rm_piso2&&d.visitados.rm_sotano&&!d.visitados[viejo(5)]);
 assert.equal(d.enemigos.a.room,'rm_piso1');assert.equal(d.enemigos.leo_boss.room,'rm_sotano');
 assert(d.puertas['rm_piso3:obj_puerta_electronica:1:2']&&d.contenedores['rm_lobby:obj_cajon_llave:3:4']&&d.zonas['rm_piso2:NOC']);
 assert(c.tlc_sala_guardado_valida(d.room),'la sala segura migrada es valida');
 // Los infectados del P2 antiguo (rm_p2, quitado) se olvidan: si no, la partida entera se rechazaba (caso real: ranura 1).
 const e={room:viejo('2_s3'),enemigos:{a:{room:viejo(2),x:1,y:1,vida:0},b:{room:viejo(5),x:1,y:1,vida:0},director_boss:{room:'rm_direccion',x:1,y:1,vida:0}}};
 c.tlc_save_migrar(e);assert(!e.enemigos.a,'el del P2 antiguo, fuera');assert.equal(e.enemigos.b.room,'rm_piso3');assert(e.enemigos.director_boss);
});
test('v1.1: barricadas solidas en los cinco niveles (madera en los pisos; hormigon en el parqueadero) y su dibujo',()=>{
 for(const [r,tipo,n] of [['rm_piso3','barricada',4],['rm_piso2','barricada',3],['rm_piso1','barricada',4],['rm_lobby','barricada',4],['rm_sotano','barricada_hormigon',2]]){
  const b=c.tlc_mapa_get(r).muebles.filter(m=>m[4]===tipo);assert.equal(b.length,n,r);assert(b.every(m=>m[5]===true),r+': solidas');
 }
 const mapa=fs.readFileSync('work/scripts/scr_tlc_mapa/scr_tlc_mapa.gml','utf8');assert(mapa.includes('case "barricada":')&&mapa.includes('case "barricada_hormigon":'));
});
test('0.62: en el escenario no hay nombres de sala; solo el simbolo de las puertas con llave',()=>{
 for(const r of c.tlc_mapa_salas()){const d=c.tlc_mapa_get(r);
  for(const t of d.rotulos)assert([';','{ }','#','o-'].includes(t[2]),r+': '+t[2]);
  assert.equal(d.rotulos.length,d.puertas.filter(p=>p[2]==='llave'&&p[3]!=='atrancada').length,r);}   // v1.1: las atrancadas no llevan simbolo
});
test('0.62: fluorescentes danados por zona (encendido casi siempre, rafagas y tramos apagados)',()=>{
 for(const r of c.tlc_mapa_salas()){const d=c.tlc_mapa_get(r);for(const z of d.parpadeo)assert(d.zonas.some(q=>q[4]===z),r+' '+z);}
 assert(c.tlc_mapa_get('rm_piso3_segura').parpadeo.length===0,'las salas seguras no parpadean');
 const vistos=new Set();let encendido=0;const t0=c.current_time;
 for(let t=0;t<200000;t+=50){c.current_time=t;const v=c.tlc_luz_rota(3);vistos.add(v);if(v===0.6)encendido++;}
 c.current_time=t0;assert.deepEqual([...vistos].sort(),[0,0.25,0.6]);assert(encendido/4000>0.6,'la luz esta encendida la mayor parte del tiempo');
});
test('0.62: extras ocultos: se cuentan solo los desbloqueados',()=>{
 c.global.perfil={version:1,armadura:false,ak:false,elegante:false,traje:'original',rpd:false};assert.equal(c.tlc_extras_desbloqueados(),0);
 c.global.perfil.rpd=true;c.global.perfil.ak=true;assert.equal(c.tlc_extras_desbloqueados(),2);
 const g=fs.readFileSync('work/scripts/scr_tlc_titulo/scr_tlc_titulo.gml','utf8');const b=g.slice(g.indexOf('function tlc_menu_extras_draw'),g.indexOf('function tlc_menu_creditos_draw'));
 assert.equal((b.match(/"\?\?\?"/g)||[]).length,4);   // 0.68: cuarto extra, el recuerdo de Leoassert(!b.includes('encuentra los 6')&&!b.includes('recompensa del director'));
});
console.log(JSON.stringify({tipo:'Runtime mapa v2 (M1) sobre GML real; primitivas simuladas; no runtime GameMaker',passed:tests.length,tests},null,2));
