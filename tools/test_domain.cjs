// Ejecuta las funciones GML compatibles sintacticamente con JS con primitivas
// simuladas. NO es una compilacion GML ni una prueba de GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let files=new Map(),handles=new Map(),hid=1,failRename=false;
const c={global:{},variable_global_exists:k=>Object.hasOwn(c.global,k),noone:-4,rm_piso3_segura:10,rm_inicio:11,rm_piso2:12,rm_piso3:13,rm_piso2_segura:14,obj_alan:1,
 array_create:(n,v)=>Array(n).fill(v),is_undefined:v=>v===undefined,is_ptr:v=>typeof v==='symbol',is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),is_array:Array.isArray,
 is_nan:Number.isNaN,is_infinity:v=>v===Infinity||v===-Infinity,is_real:v=>typeof v==='number',is_bool:v=>typeof v==='boolean',is_string:v=>typeof v==='string',array_length:v=>v.length,
 variable_struct_exists:(v,k)=>Object.hasOwn(v,k),variable_struct_get:(v,k)=>v[k],variable_struct_set:(v,k,x)=>v[k]=x,variable_struct_get_names:Object.keys,
 date_current_datetime:()=>45000,date_datetime_string:()=> '25/10/2026 10:30:00',string_copy:(s,a,n)=>s.slice(a-1,a-1+n),string_replace_all:(s,a,b)=>s.split(a).join(b),min:Math.min,max:Math.max,ceil:Math.ceil,floor:Math.floor,string:String,string_length:s=>s.length,string_pos:(q,s)=>s.indexOf(q)+1,
 file_exists:f=>files.has(f),file_delete:f=>files.delete(f),
 file_rename:(a,b)=>{if(failRename&&a.endsWith('.tmp'))return false;if(!files.has(a)||files.has(b))return false;files.set(b,files.get(a));files.delete(a);return true;},
 file_text_open_write:f=>{const h=hid++;handles.set(h,{f,text:'',write:true});return h;},
 file_text_write_string:(h,s)=>handles.get(h).text+=s,
 file_text_close:h=>{const x=handles.get(h);if(x.write)files.set(x.f,x.text);handles.delete(h);},
 file_text_open_read:f=>{const h=hid++;handles.set(h,{f,text:files.get(f),done:false});return h;},
 file_text_eof:h=>handles.get(h).done,file_text_read_string:h=>handles.get(h).text,file_text_readln:h=>handles.get(h).done=true,
 json_stringify:JSON.stringify,json_parse:s=>JSON.parse(s,(k,v)=>v===null?undefined:v),
 instance_find:()=>({x:112,y:208}),instance_exists:v=>v!==null&&typeof v==='object',room:10,room_goto:r=>c.loadedRoom=r,
 tlc_snapshot_enemies:()=>{},tlc_init:()=>{}
};
c.tlc_sonido=()=>{};
// v1.1: sin rooms antiguas; las salas seguras del mapa v2 son el refugio (rm_piso3_segura=10, rm_piso2_segura=14).
Object.assign(c,{tlc_mapa_get:n=>(n==='rm_piso3_segura'||n==='rm_piso2_segura')?{piso:n==='rm_piso3_segura'?'P5':'P4',segura:true}:undefined,tlc_mapa_segura:()=>c.room===10||c.room===14,tlc_sala_guardado_valida:n=>n==='rm_piso3_segura'||n==='rm_piso2_segura',tlc_mapa_es_nombre:n=>['rm_piso3','rm_piso3_segura','rm_piso2','rm_piso2_segura','rm_sotano'].includes(n)});
vm.createContext(c);require('./mapa_mocks.cjs')(c);require('./f2_harness.cjs')(c);
for(const file of ['scr_tlc_supervivencia','scr_tlc_guardado','scr_tlc_perfil','scr_tlc_audio'])vm.runInContext(fs.readFileSync('work/scripts/'+file+'/'+file+'.gml','utf8').replace(/\bmod\b/g,'%'),c,{filename:file+'.gml'});
let tests=[];function test(name,fn){fn();tests.push(name);}
function reset(){c.tlc_super_reset();Object.assign(c.global,{estado_puertas:{},estado_contenedores:{},llaves:{},hack_bolsa:[1,2],hack_ultimo:3,ui_owner:-4});}
reset();
test('Inventario: apila y conserva cantidades',()=>{assert(c.tlc_inv_add('balas',50));assert.equal(c.tlc_inv_count('balas'),50);assert.equal(c.global.super.inv.filter(Boolean).length,3);});
test('Inventario lleno: rechazo atomico, sin recogida parcial',()=>{reset();assert(c.tlc_inv_add('balas',288));const before=JSON.stringify(c.global.super.inv);assert.equal(c.tlc_inv_add('cura',1),false);assert.equal(JSON.stringify(c.global.super.inv),before);});
test('Retirada insuficiente no pierde municion',()=>{reset();c.tlc_inv_add('balas',5);assert.equal(c.tlc_inv_take('balas',6),false);assert.equal(c.tlc_inv_count('balas'),5);assert(c.tlc_inv_take('balas',5));assert.equal(c.global.super.inv.filter(Boolean).length,0);});
test('Curaciones: no gastar a salud maxima; tres vendas recuperan desde 1',()=>{reset();c.tlc_inv_add('cura',3);c.tlc_usar_slot(0);assert.equal(c.tlc_inv_count('cura'),3);c.global.super.vida=1;for(let i=0;i<3;i++)c.tlc_usar_slot(0);assert.equal(c.global.super.vida,100);assert.equal(c.tlc_inv_count('cura'),0);});
test('Bateria: no consumir sin equipo o con carga llena',()=>{reset();c.tlc_inv_add('bateria',2);c.tlc_usar_slot(0);assert.equal(c.tlc_inv_count('bateria'),2);c.global.super.linterna=true;c.global.super.bateria=20;c.tlc_usar_slot(0);assert.equal(c.global.super.bateria,100);assert.equal(c.tlc_inv_count('bateria'),1);});
test('Salud: invulnerabilidad evita dano repetido y refugio evita dano',()=>{reset();c.room=13;c.tlc_herir(14);assert.equal(c.global.super.vida,86);c.tlc_herir(14);assert.equal(c.global.super.vida,86);c.global.invulnerable=0;c.room=10;c.tlc_herir(14);assert.equal(c.global.super.vida,86);});
test('Muerte: detiene recarga y cierra interfaz',()=>{reset();c.room=13;c.global.super.vida=1;c.global.recarga=40;const ui={terminal_abierta:true};c.global.ui_owner=ui;c.tlc_herir(14);assert(c.global.muerto);assert.equal(c.global.recarga,0);assert.equal(ui.terminal_abierta,false);assert.equal(c.global.ui_owner,-4);c.room=10;});
let data;
test('Guardar y leer conserva inventario, equipo y enemigo derrotado',()=>{reset();c.global.super.linterna=true;c.global.super.pistola=true;c.global.super.arma='pistola';c.global.super.cargador=6;c.global.super.vida=47;c.tlc_inv_add('balas',30);c.global.recogidos.sec_pistola=true;c.global.enemigos.sec_infectado_01={vida:0,x:416,y:240,room:'rm_piso3_segura'};assert(c.tlc_guardar(1));data=c.tlc_read_save(c.tlc_slot_file(1));assert.equal(data.super.vida,47);assert.equal(data.super.cargador,6);assert.equal(data.enemigos.sec_infectado_01.vida,0);assert(c.tlc_save_valid(data));assert.equal(handles.size,0);});
test('Cargar restaura snapshot sin residuos de sesion',()=>{c.global.super.vida=2;c.global.recogidos.extra=true;assert(c.tlc_cargar(1));assert.equal(c.global.super.vida,47);assert.equal(c.tlc_inv_count('balas'),30);assert.equal(c.global.recogidos.extra,undefined);assert.equal(c.loadedRoom,10);});
test('Cuarentena de esquema: version, HP, ranuras, cantidades y enums invalidos',()=>{const cases=[d=>d.version=99,d=>d.super.vida=-1,d=>d.super.inv=[],d=>d.super.inv[0].n=999,d=>d.super.arma='laser',d=>d.super.dificultad=1.5,d=>d.room='rm_no_existe',d=>d.x=600,d=>d.enemigos.sec_infectado_01.vida='muerto',d=>d.bolsa=[2,2]];for(const mutate of cases){const d=JSON.parse(JSON.stringify(data));mutate(d);assert.equal(c.tlc_save_valid(d),false);}});
test('Guardado corrupto no muta la sesion actual',()=>{files.set(c.tlc_slot_file(2),'{');const before=c.global.super;assert.equal(c.tlc_cargar(2),false);assert.strictEqual(c.global.super,before);assert.equal(handles.size,0);});
test('Fallo al instalar temporal conserva el guardado anterior',()=>{c.global.super.vida=20;failRename=true;assert.equal(c.tlc_guardar(1),false);failRename=false;assert.equal(c.tlc_read_save(c.tlc_slot_file(1)).super.vida,47);assert.equal(handles.size,0);});
test('Backup recuperable si archivo principal se corrompe',()=>{c.global.super.vida=20;assert(c.tlc_guardar(1));files.set(c.tlc_slot_file(1),'corrupto');assert(c.tlc_cargar(1));assert.equal(c.global.super.vida,47);assert(c.global.aviso.includes('copia anterior'));});
test('Nueva sesion limpia equipo, pickups, enemigos y mochila',()=>{reset();assert.equal(c.global.super.vida,100);assert.equal(c.tlc_inv_count('balas'),0);assert.equal(Object.keys(c.global.recogidos).length,0);assert.equal(Object.keys(c.global.enemigos).length,0);assert.equal(c.global.super.pistola,false);});
test('P4: tarjeta, enemigo derrotado y puerta hackeada sobreviven guardar/cargar',()=>{
 reset();c.global.llaves.tarjeta_p3=true;c.global.recogidos.p4_tarjeta=true;
 c.global.enemigos.p4_tecnico_01={vida:0,x:224,y:96,room:'rm_piso2'};
 c.global.estado_puertas['rm_piso2:obj_puerta_electronica:312:150']={abierta:true,desbloqueada:true,reto:{pregunta:'Prueba',opciones:['A','B','C'],correcta:1,errores:['','B no','C no']}};
 assert(c.tlc_guardar(2));reset();assert(c.tlc_cargar(2));
 assert(c.global.llaves.tarjeta_p3);assert(c.global.recogidos.p4_tarjeta);assert.equal(c.global.enemigos.p4_tecnico_01.vida,0);
 assert(c.global.estado_puertas['rm_piso2:obj_puerta_electronica:312:150'].desbloqueada);
});
test('P3: fusible y enemigos conservados en guardado',()=>{
 reset();c.global.llaves.fusible_p2=true;c.global.recogidos.p3_fusible=true;
 c.global.enemigos.p3_operador_01={vida:0,x:256,y:128,room:'rm_piso2'};
 assert(c.tlc_guardar(3));reset();assert(c.tlc_cargar(3));
 assert(c.global.llaves.fusible_p2);assert(c.global.recogidos.p3_fusible);assert.equal(c.global.enemigos.p3_operador_01.vida,0);
});
test('P1 checkpoint: guardar/cargar restaura la sala correcta y la llave final',()=>{
 reset();c.room=14;c.global.llaves.llave_parqueadero=true;c.global.llaves.pase_recepcion=true;
 c.global.enemigos.p1_guardia_01={vida:0,x:256,y:80,room:'rm_piso2_segura'};
 assert(c.tlc_guardar(3));const save=c.tlc_read_save(c.tlc_slot_file(3));assert.equal(save.room,'rm_piso2_segura');
 reset();c.room=10;assert(c.tlc_cargar(3));assert.equal(c.loadedRoom,14);assert(c.global.llaves.llave_parqueadero);
 assert.equal(c.global.enemigos.p1_guardia_01.vida,0);
});
test('P1 refugio: inmune dentro del limite, guardado exterior rechazado',()=>{
 reset();c.room=14;assert(c.tlc_seguro(191,208));assert(c.tlc_seguro(400,208));   // v1.1: toda la sala segura protege
 c.tlc_herir(99);assert.equal(c.global.super.vida,100);
 const save=c.tlc_read_save(c.tlc_slot_file(3));save.x=9999;assert(!c.tlc_save_valid(save));   // v1.1: fuera de la sala
 c.room=10;
});
test('Leo health up to 400 accepted only for boss in parking; defeated boss persists',()=>{
 reset();c.room=14;c.global.enemigos.leo_boss={vida:360,x:480,y:96,room:'rm_sotano'};
 assert(c.tlc_guardar(3));let save=c.tlc_read_save(c.tlc_slot_file(3));assert.equal(save.enemigos.leo_boss.vida,360);
 save.enemigos.leo_boss.room='rm_piso2_segura';assert(!c.tlc_save_valid(save));
 save.enemigos.leo_boss.room='rm_sotano';save.enemigos.normal={vida:101,x:200,y:200,room:'rm_sotano'};assert(!c.tlc_save_valid(save));
 c.global.enemigos.leo_boss.vida=0;assert(c.tlc_guardar(3));reset();assert(c.tlc_cargar(3));assert.equal(c.global.enemigos.leo_boss.vida,0);c.room=10;
});
test('Escopeta: cargador y cartuchos sobreviven guardar/cargar',()=>{
 reset();c.room=14;c.global.super.escopeta=true;c.global.super.arma='escopeta';c.global.super.cartuchos_cargados=3;
 assert(c.tlc_inv_add('cartuchos',7));assert(c.tlc_guardar(2));reset();assert(c.tlc_cargar(2));
 assert(c.global.super.escopeta);assert.equal(c.global.super.arma,'escopeta');assert.equal(c.global.super.cartuchos_cargados,3);assert.equal(c.tlc_inv_count('cartuchos'),7);c.room=10;
});
test('Migracion de partida antigua sin campos de escopeta',()=>{
 reset();assert(c.tlc_guardar(2));let legacy=c.tlc_read_save(c.tlc_slot_file(2));delete legacy.super.escopeta;delete legacy.super.cartuchos_cargados;
 assert(c.tlc_save_valid(legacy));files.set(c.tlc_slot_file(2),JSON.stringify(legacy));assert(c.tlc_cargar(2));
 assert.equal(c.global.super.escopeta,false);assert.equal(c.global.super.cartuchos_cargados,0);assert.equal(c.global.super.arma,'ninguna');
});
test('Esquema rechaza cargador imposible, campos parciales y pilas excesivas',()=>{
 reset();assert(c.tlc_guardar(2));const data=c.tlc_read_save(c.tlc_slot_file(2));
 for(const mutate of [s=>s.cartuchos_cargados=6,s=>s.cartuchos_cargados=0.5,s=>delete s.escopeta,s=>s.arma='escopeta',s=>s.cartuchos_cargados=1,s=>s.inv[0]={item:'cartuchos',n:9}]) {
  const d=JSON.parse(JSON.stringify(data));d.super.inv=d.super.inv.map(v=>v===null?undefined:v);mutate(d.super);assert(!c.tlc_save_valid(d));
 }
});
test('MP5/Magnum: guardado conserva propiedad, cargadores y reservas independientes',()=>{
 reset();c.global.super.mp5=true;c.global.super.magnum=true;c.global.super.arma='mp5';c.global.super.cargador_mp5=17;c.global.super.cargador_magnum=4;
 c.tlc_inv_add('balas_mp5',30);c.tlc_inv_add('balas_magnum',5);assert(c.tlc_guardar(2));reset();assert(c.tlc_cargar(2));
 assert(c.global.super.mp5&&c.global.super.magnum);assert.equal(c.global.super.arma,'mp5');assert.equal(c.global.super.cargador_mp5,17);assert.equal(c.global.super.cargador_magnum,4);assert.equal(c.tlc_inv_count('balas_mp5'),30);assert.equal(c.tlc_inv_count('balas_magnum'),5);
});
test('Migracion de partida 0.10 no agrega armas ni municion gratis',()=>{
 reset();c.global.super.escopeta=true;c.global.super.arma='escopeta';c.global.super.cartuchos_cargados=2;assert(c.tlc_guardar(2));
 const legacy=c.tlc_read_save(c.tlc_slot_file(2));for(const k of ['mp5','magnum','cargador_mp5','cargador_magnum'])delete legacy.super[k];
 assert(c.tlc_save_valid(legacy));files.set(c.tlc_slot_file(2),JSON.stringify(legacy));assert(c.tlc_cargar(2));
 assert.equal(c.global.super.mp5,false);assert.equal(c.global.super.magnum,false);assert.equal(c.global.super.cargador_mp5,0);assert.equal(c.global.super.cargador_magnum,0);assert.equal(c.global.super.cartuchos_cargados,2);assert.equal(c.global.super.arma,'escopeta');
});
test('Arsenal: rechaza cargadores imposibles, campos parciales y arma no poseida',()=>{
 reset();assert(c.tlc_guardar(2));const data=c.tlc_read_save(c.tlc_slot_file(2));
 for(const mutate of [s=>s.cargador_mp5=25,s=>s.cargador_magnum=7,s=>s.cargador_mp5=0.5,s=>delete s.mp5,s=>delete s.cargador_magnum,s=>s.arma='mp5',s=>s.arma='magnum',s=>s.inv[0]={item:'balas_magnum',n:7},s=>s.inv[0]={item:'balas_mp5',n:49}]) {
  const d=JSON.parse(JSON.stringify(data));d.super.inv=d.super.inv.map(v=>v===null?undefined:v);mutate(d.super);assert(!c.tlc_save_valid(d));
 }
});
test('Momo: solo veinte IDs canonicos cuentan, sin duplicados',()=>{
 reset();delete c.global.perfil;c.tlc_perfil_init();
 c.global.recogidos.momo_01=true;c.global.recogidos.momo_01=true;c.global.recogidos.momo_21=true;c.global.recogidos.momo_02=false;
 assert.equal(c.tlc_momo_total(),1);assert(!c.tlc_armadura_activa());
});
test('Momo: desbloqueo 20/20 persiste en perfil y nueva sesion',()=>{
 reset();for(let i=1;i<=20;i++)c.global.recogidos[c.tlc_momo_id(i)]=true;
 c.tlc_momo_revisar();assert(c.tlc_armadura_activa());assert(files.has('tlc_perfil_v1.json'));assert(files.has('tlc_perfil_v1.json.bak'));
 reset();assert.equal(c.tlc_momo_total(),0);assert(c.tlc_armadura_activa());
 delete c.global.perfil;c.tlc_perfil_init();assert(c.tlc_armadura_activa());
});
test('Armadura reduce daño normal de 14 a 10 y respeta invulnerabilidad',()=>{
 reset();c.room=13;c.global.perfil.armadura=true;c.tlc_herir(14);assert.equal(c.global.super.vida,90);c.tlc_herir(14);assert.equal(c.global.super.vida,90);c.room=10;
});
test('Perfil corrupto recupera copia; esquema invalido no se acepta',()=>{
 files.set('tlc_perfil_v1.json','invalido');delete c.global.perfil;c.tlc_perfil_init();assert(c.tlc_armadura_activa());
 assert(!c.tlc_perfil_valido({version:1,armadura:'true'}));assert(!c.tlc_perfil_valido({version:'1',armadura:true}));
});
test('Fallo de escritura conserva desbloqueo en memoria y permite reintento',()=>{
 failRename=true;assert(!c.tlc_perfil_guardar());assert(c.global.perfil_pendiente);assert(c.tlc_armadura_activa());assert(c.tlc_perfil_leer("tlc_perfil_v1.json").armadura);
 failRename=false;c.tlc_momo_revisar();assert(!c.global.perfil_pendiente);assert(c.tlc_perfil_leer('tlc_perfil_v1.json').armadura);
});
test('Guardar/cargar conserva figuras y no vuelve a bloquear el perfil',()=>{
 reset();c.global.recogidos.momo_04=true;c.global.recogidos.momo_19=true;assert(c.tlc_guardar(2));reset();assert(c.tlc_cargar(2));assert.equal(c.tlc_momo_total(),2);assert(c.tlc_armadura_activa());
});
test('Director: derrota concede AK y traje, conserva armadura y persiste al reiniciar perfil',()=>{
 reset();c.global.perfil.armadura=true;c.global.enemigos.director_boss={vida:0,x:480,y:96,room:'rm_direccion'};
 c.tlc_momo_revisar();assert(c.global.perfil.ak&&c.global.perfil.elegante&&c.global.perfil.armadura);assert(c.global.super.ak);assert.equal(c.global.super.cargador_ak,0);
 delete c.global.perfil;c.tlc_perfil_init();assert(c.global.perfil.ak&&c.global.perfil.elegante&&c.global.perfil.armadura);
 reset();c.tlc_perfil_aplicar();assert(c.global.super.ak);assert.equal(c.global.super.cargador_ak,0);assert.equal(c.tlc_inv_count('balas_ak'),0);
});
test('Traje alterna, persiste y no permite equipar elegante bloqueado',()=>{
 assert(c.tlc_traje_cambiar());assert.equal(c.global.perfil.traje,'elegante');delete c.global.perfil;c.tlc_perfil_init();assert.equal(c.global.perfil.traje,'elegante');
 assert(c.tlc_traje_cambiar());assert.equal(c.global.perfil.traje,'original');
 assert(!c.tlc_perfil_valido({version:1,armadura:true,ak:false,elegante:false,traje:'elegante'}));
 assert(!c.tlc_perfil_valido({version:1,armadura:true,ak:true}));
});
test('Perfil 0.12 migra sin perder Momo ni regalar recompensas del director',()=>{
 files.set('tlc_perfil_v1.json',JSON.stringify({version:1,armadura:true}));delete c.global.perfil;c.tlc_perfil_init();assert(c.global.perfil.armadura);assert(!c.global.perfil.ak);assert(!c.global.perfil.elegante);assert.equal(c.global.perfil.traje,'original');assert(!c.tlc_traje_cambiar());
});
test('AK y director: guardar/cargar valida cargador, reserva y salud del jefe',()=>{
 reset();c.global.super.ak=true;c.global.super.arma='ak';c.global.super.cargador_ak=20;c.tlc_inv_add('balas_ak',55);
 c.global.enemigos.director_boss={vida:460,x:480,y:96,room:'rm_direccion'};assert(c.tlc_guardar(2));const saved=c.tlc_read_save(c.tlc_slot_file(2));
 reset();assert(c.tlc_cargar(2));assert.equal(c.global.super.cargador_ak,20);assert.equal(c.tlc_inv_count('balas_ak'),55);
 saved.super.cargador_ak=31;assert(!c.tlc_save_valid(saved));saved.super.cargador_ak=20;saved.enemigos.director_boss.room='rm_sotano';assert(!c.tlc_save_valid(saved));
});
test('Derrota guardada recupera recompensas si se pierde el perfil',()=>{
 reset();c.global.enemigos.director_boss={vida:0,x:480,y:96,room:'rm_direccion'};assert(c.tlc_guardar(2));
 files.delete('tlc_perfil_v1.json');files.delete('tlc_perfil_v1.json.bak');delete c.global.perfil;reset();assert(c.tlc_cargar(2));assert(c.global.perfil.ak&&c.global.perfil.elegante);assert(c.global.super.ak);
});
test('Audio settings persist alongside permanent rewards',()=>{
 c.tlc_perfil_init();c.global.perfil.audio={general:.3,efectos:.6,ambiente:.2,silencio:true};assert(c.tlc_perfil_guardar());delete c.global.perfil;c.tlc_perfil_init();assert.equal(c.global.perfil.audio.general,.3);assert(c.global.perfil.audio.silencio);
});
test('Legacy profile receives default mixer without losing armor',()=>{
 files.set('tlc_perfil_v1.json',JSON.stringify({version:1,armadura:true}));delete c.global.perfil;c.tlc_perfil_init();assert(c.global.perfil.armadura);assert.equal(c.global.perfil.audio.general,.7);assert.equal(c.global.perfil.audio.silencio,false);
});
test('Invalid audio settings are rejected by profile validation',()=>{
 const p=JSON.parse(JSON.stringify(c.global.perfil));for(const n of [-1,1.1,NaN,Infinity,'1']){p.audio.general=n;assert(!c.tlc_perfil_valido(p));}p.audio.general=.5;p.audio.silencio='false';assert(!c.tlc_perfil_valido(p));
});
test('New saves carry a date; legacy saves still validate and preview',()=>{
 reset();c.room=10;files.clear();assert(c.tlc_guardar(1));let d=c.tlc_read_save(c.tlc_slot_file(1));assert.equal(d.fecha,'25/10/2026 10:30:00');delete d.fecha;assert(c.tlc_save_valid(d));files.set(c.tlc_slot_file(1),JSON.stringify(d));assert(c.tlc_ranura_info(1).detalle.includes('Sin fecha'));
});
test('Slot previews distinguish empty, invalid and recovered copy',()=>{
 assert.equal(c.tlc_ranura_info(2).estado,'vacia');files.set(c.tlc_slot_file(2),'{');assert.equal(c.tlc_ranura_info(2).estado,'invalida');files.set(c.tlc_slot_file(2)+'.bak',files.get(c.tlc_slot_file(1)));assert.equal(c.tlc_ranura_info(2).estado,'copia');assert(c.tlc_ranura_info(2).cargable);
});
test('Valid primary takes priority over an older backup',()=>{
 reset();c.global.super.vida=77;assert(c.tlc_guardar(1));const info=c.tlc_ranura_info(1);assert.equal(info.estado,'principal');assert(info.titulo.includes('77'));
});
test('Slot preview uses saved state and canonical Momo IDs without mutating session',()=>{
 reset();c.room=14;c.global.super.dificultad=3;c.global.super.vida=56;c.tlc_inv_add('disco',1);c.global.recogidos={momo_01:true,momo_02:false,momo_fake:true};assert(c.tlc_guardar(3));c.global.super.vida=99;const before=JSON.stringify(c.global);const info=c.tlc_ranura_info(3);assert(info.titulo.includes('Sala segura / P4'));assert.equal(c.tlc_ranura_lugar('rm_sotano_segura','S1'),'Garita del parqueadero');assert.equal(c.tlc_ranura_lugar('rm_piso2_segura','P2'),'Sala segura / Piso 2');assert(info.titulo.includes('Profesional'));assert(info.titulo.includes('56'));assert(info.detalle.includes('1/20'));assert.equal(JSON.stringify(c.global),before);assert.equal(handles.size,0);c.room=10;
});
test('Date metadata is optional, bounded and sanitized in display',()=>{
 const d=c.tlc_read_save(c.tlc_slot_file(3));d.fecha=123;files.set(c.tlc_slot_file(3),JSON.stringify(d));assert(c.tlc_ranura_info(3).detalle.includes('Sin fecha'));d.fecha='bad#date\n'+ 'x'.repeat(100);files.set(c.tlc_slot_file(3),JSON.stringify(d));const text=c.tlc_ranura_info(3).detalle;assert(!text.includes('#')&&!text.includes('\n'));assert(text.length<60);
});
test('Saving over corrupt primary preserves valid backup bytes',()=>{
 reset();c.global.super.vida=66;assert(c.tlc_guardar(1));const valid=files.get(c.tlc_slot_file(1));files.set(c.tlc_slot_file(1)+'.bak',valid);files.set(c.tlc_slot_file(1),'broken');c.global.super.vida=88;assert(c.tlc_guardar(1));assert.equal(files.get(c.tlc_slot_file(1)+'.bak'),valid);assert.equal(c.tlc_read_save(c.tlc_slot_file(1)).super.vida,88);
});
test('Failed install after corrupt primary restores recoverable save',()=>{
 const valid=files.get(c.tlc_slot_file(1)+'.bak');files.set(c.tlc_slot_file(1),'broken');failRename=true;assert.equal(c.tlc_guardar(1),false);failRename=false;assert.equal(files.get(c.tlc_slot_file(1)),valid);assert.equal(c.tlc_read_save(c.tlc_slot_file(1)).super.vida,66);
});
test('Selecting a slot does not confirm; Enter confirms only a selection',()=>{
 c.global.pending_slot=0;c.ord=s=>s.charCodeAt(0);c.vk_enter=13;let pressed=new Set([13]);c.keyboard_check_pressed=k=>pressed.has(k);assert(!c.tlc_ranuras_input());pressed=new Set([50]);assert(!c.tlc_ranuras_input());assert.equal(c.global.pending_slot,2);pressed=new Set([13]);assert(c.tlc_ranuras_input());
});

test('Death populates slot cards and clears previous selection',()=>{
 reset();c.room=13;c.global.super.vida=1;c.global.pending_slot=3;c.tlc_herir(14);
 assert.equal(c.global.pending_slot,0);assert.equal(c.global.ranuras_info.length,3);c.room=10;
});

test('Read notes survive save/load, backup recovery and reset for new campaign',()=>{
 vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_diario/scr_tlc_diario.gml','utf8'),c);
 reset();c.room=10;files.clear();c.tlc_nota_registrar('pas_nota');c.tlc_nota_registrar('p4_sysadmin');
 assert(c.global.aviso.includes('archivada'));assert.equal(c.tlc_notas_leidas().length,2);
 c.tlc_nota_registrar('pas_nota');assert(c.global.aviso.includes('ya archivado'));
 assert(c.tlc_guardar(1));assert(c.tlc_guardar(1));
 reset();assert.equal(c.tlc_notas_leidas().length,0);
 assert(c.tlc_cargar(1));assert.equal(c.tlc_notas_leidas().length,2);
 files.set(c.tlc_slot_file(1),'broken');reset();assert(c.tlc_cargar(1));
 assert(c.tlc_nota_leida('p4_sysadmin'));assert(!c.tlc_nota_leida('dir_nota'));
 reset();assert.equal(c.tlc_notas_leidas().length,0);
});

test('Refuge message: whole safe room, nothing elsewhere, never modifies state',()=>{
 // v1.1: sin refugios antiguos (franja de 192 px); toda la sala segura del mapa v2 protege.
 c.global.mapa_actual={nombre:'SALA SEGURA / 518',segura:true};
 reset();const before=JSON.stringify(c.global);
 c.room=10;assert(c.tlc_refugio_mensaje(191,100).includes('SALA SEGURA / 518'));
 assert(c.tlc_refugio_mensaje(300,100).includes('E: portatil y baul'));
 c.room=13;assert.equal(c.tlc_refugio_mensaje(100,200),'');
 c.room=13;assert.equal(c.tlc_refugio_mensaje(50,100),'');
 assert.equal(JSON.stringify(c.global),before);c.room=10;
});
console.log(JSON.stringify({tipo:'Pruebas de dominio sobre fuente GML en harness JS; primitivas simuladas; no runtime GameMaker',passed:tests.length,tests},null,2));
