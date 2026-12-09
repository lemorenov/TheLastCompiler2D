// 0.68: cinematicas (scr_tlc_cine), llaves de Alan a Leo, recompensa de Leo y epilogo. GML real con primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),sonidos=[],avisos=[],creados=[],guardados=0,destino=null;
const c={global:{llaves:{},enemigos:{},perfil:{version:1,armadura:false,rpd:false,ak:false,elegante:false,traje:'original',leo:false},panel:''},
 string_pos:(q,s)=>s.indexOf(q)+1,vk_enter:13,vk_space:32,vk_tab:9,current_time:1234,room:5,rm_sotano:5,rm_final:6,rm_parqueadero:7,string_length:s=>s.length,array_length:a=>a.length,
 is_undefined:v=>v===undefined,is_bool:v=>typeof v==='boolean',is_real:v=>typeof v==='number',is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),
 variable_global_exists:k=>Object.hasOwn(c.global,k),variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 keyboard_check_pressed:k=>keys.has(k),array_insert:(a,i,...v)=>a.splice(i,0,...v),
 tlc_sonido:s=>sonidos.push(s),tlc_aviso:t=>avisos.push(t),tlc_perfil_init:()=>{},tlc_perfil_guardar:()=>{guardados++;return true;},
 tlc_spawn_element:(...a)=>creados.push(a),tlc_snapshot_enemies:()=>{},room_goto:r=>destino=r,
 tlc_casa_iniciar:()=>({activa:true}),tlc_lobby_iniciar:()=>({activa:false,hecho:false})};
c.tlc_llave=k=>c.global.llaves[k]===true;
vm.createContext(c);
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
function cargar(script,nombres){
 const text=leer(script);
 for(const name of nombres){
  const start=text.indexOf('function '+name+'(');if(start<0)throw Error(name);
  let i=text.indexOf('{',start)+1,level=1,quote=null;
  for(;level;i++){const ch=text[i];if(quote){if(ch==='\\'){i++;continue;}if(ch===quote)quote=null;continue;}if(ch==='"'){quote=ch;continue;}if(ch==='{')level++;if(ch==='}')level--;}
  vm.runInContext(text.slice(start,i),c,{filename:script+'.gml'});
 }
}
cargar('scr_tlc_cine',['tlc_cine_datos','tlc_cine_iniciar','tlc_cine_vista','tlc_cine_fin','tlc_cine_step','tlc_jefe_radio','tlc_jefe_disparador_step']);
cargar('scr_tlc_mundo',['tlc_leo_recompensa_spawn','tlc_leo_credencial','tlc_salir_auto']);
cargar('scr_tlc_perfil',['tlc_perfil_valido','tlc_extras_desbloqueados']);
cargar('scr_tlc_prologo',['tlc_prologo_datos','tlc_epilogo_datos','tlc_prologo_rango','tlc_guion_indice','tlc_prologo_director','tlc_guion_cumple','tlc_guion_desde','tlc_guion_siguiente','tlc_prologo_trans_total','tlc_prologo_iniciar','tlc_epilogo_iniciar']);
c.string_char_at=(s,i)=>s.charAt(i-1);c.string_delete=(s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n);
c.tlc_armadura_activa=()=>false;c.tlc_leo_derrotado=()=>c.global.llaves.leo_derrotado===true;
const tests=[];function test(n,f){f();tests.push(n);}
function pulsar(k){keys=new Set([k]);c.tlc_cine_step();keys=new Set();}
const IDS=['camaras','director','director_final','leo','leo_final'];

test('Cinco cinematicas con texto ASCII, voces conocidas y escena propia',()=>{
 for(const id of IDS){const d=c.tlc_cine_datos(id);assert(d&&d.lineas.length>=4,id);
  for(const l of d.lineas){assert(['Sistema','Alan','Leo','Director'].includes(l.voz),l.voz);assert(/^[\x20-\x7e]+$/.test(l.texto),id+': '+l.texto);}}
 assert.equal(c.tlc_cine_datos('nada'),undefined);
 assert(c.tlc_cine_datos('director').lineas.some(l=>l.texto.includes('German Augusto Osorio')));
 assert(c.tlc_cine_datos('camaras').lineas.some(l=>l.texto.includes('llaves')),'Leo tiene las llaves que Alan le presto');
});
test('ENTER completa el texto y luego avanza; al terminar el combate empieza solo (0.82) y no se repite',()=>{
 c.global.llaves={};sonidos=[];avisos=[];assert(c.tlc_cine_iniciar('leo','combate_leo'));assert.equal(c.global.panel,'cine');
 const n=c.global.cine.lineas.length;pulsar(13);assert.equal(c.global.cine.indice,0,'primero completa la linea');
 for(let i=0;i<n*2 && c.global.panel==="cine";i++)pulsar(13);
 assert.equal(c.global.cine,undefined);assert.equal(c.global.panel,'','sin panel de eleccion: ENTER/ESC desaparece');
 assert(c.tlc_llave('combate_leo'),'el combate empieza');assert.equal(c.global.jefe_intro,c.current_time);
 assert.equal(sonidos.at(-1),'jefe');assert(avisos.at(-1).includes('linea roja'));assert(c.tlc_cine_vista('leo'));
});
test('TAB omite la escena entera y tambien cuenta como vista',()=>{
 c.global.llaves={};c.tlc_cine_iniciar('camaras','nota');pulsar(9);assert.equal(c.global.panel,'nota');assert(c.tlc_cine_vista('camaras'));
});
test('Disparadores: el jefe empieza al acercarse (sin E ni circulo); camaras del NOC una vez',()=>{
 const e=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');
 assert(e.includes('if(tipo=="director" || tipo=="encuentro"){tlc_jefe_disparador_step(id);exit;}'));
 assert(!e.includes('case "director":')&&!e.includes('case "encuentro":'),'ya no se activan con E');
 const dr=fs.readFileSync('work/objects/obj_tlc_elemento/Draw_0.gml','utf8');
 assert(dr.includes('if(tipo=="director" || tipo=="encuentro")exit;')&&!dr.includes('c_yellow'),'sin circulo amarillo');
 assert(leer('scr_tlc_interaccion').includes('if(_inst.tipo=="director" || _inst.tipo=="encuentro")return 1000000;'),'sin aviso de E');
 assert(!leer('scr_tlc_hud').includes('Enfrentarlo'),'sin panel ENTER/ESC');
 assert(e.includes('if(clave=="p4_noc" && !tlc_cine_vista("camaras")){tlc_cine_iniciar("camaras","nota");break;}'));
 assert(fs.readFileSync('work/objects/obj_leo_jefe/Step_0.gml','utf8').includes('tlc_leo_recompensa_spawn(x,y);\n        tlc_cine_iniciar("leo_final");'));
 assert(fs.readFileSync('work/objects/obj_director/Step_0.gml','utf8').includes('tlc_cine_iniciar("director_final")'));
 const h=leer('scr_tlc_hud');assert(h.includes('if(global.panel=="cine"){global.input_locked=true;global.entrada_usada=true;tlc_cine_step();return true;}'));
 assert(h.includes('if(global.panel=="cine"){tlc_cine_draw();return;}'));
});
test('0.82: aviso al acercarse, cinematica completa la primera vez y corta en los reintentos, y nunca durante el combate',()=>{
 const alan={x:0,y:0},leo={x:584,y:776},elem={tipo:'encuentro',x:1000,y:776};let libre=true;
 Object.assign(c,{obj_alan:'A',obj_leo_jefe:'L',obj_director:'D',noone:-4,
  instance_find:o=>o==='A'?alan:(o==='L'?leo:null),instance_exists:i=>!!i,point_distance:(a,b,x,y)=>Math.hypot(x-a,y-b),
  tlc_linea_libre:()=>libre,variable_instance_exists:(o,k)=>k in o,tlc_simulacion:()=>c.global.panel==='',tlc_director_derrotado:()=>false});
 Object.assign(c.global,{oculto:false,muerto:false,cambio_room:false,ui_owner:-4,panel:''});c.global.llaves={};c.global.cines_sesion={};avisos=[];
 const r=c.tlc_jefe_radio('encuentro');
 alan.x=584+r*2;alan.y=776;assert(!c.tlc_jefe_disparador_step(elem));assert.equal(avisos.length,0,'lejos: nada');
 alan.x=584+r*1.4;assert(!c.tlc_jefe_disparador_step(elem));assert.equal(avisos.length,1,'cerca: un aviso para prepararse');
 c.tlc_jefe_disparador_step(elem);assert.equal(avisos.length,1,'el aviso no se repite');
 alan.x=584+r*0.8;libre=false;assert(!c.tlc_jefe_disparador_step(elem),'tras un muro no empieza');
 libre=true;assert(c.tlc_jefe_disparador_step(elem));assert.equal(c.global.panel,'cine');assert.equal(c.global.cine.id,'leo');
 pulsar(9);assert(c.tlc_llave('combate_leo'));assert.equal(c.global.panel,'');
 assert(!c.tlc_jefe_disparador_step(elem),'durante el combate no se repite');
 c.global.llaves.combate_leo=false;assert(c.tlc_jefe_disparador_step(elem));assert.equal(c.global.cine.id,'leo_reintento','reintento: escena corta');
 assert(c.global.cine.lineas.length<=3&&c.global.cine.base>0,'el jefe ya aparece transformado');pulsar(9);
 // v1.1: morir y cargar restaura las llaves del guardado (sin cine_leo), pero el reintento sigue siendo corto.
 c.global.llaves={};c.global.panel='';assert(c.tlc_jefe_disparador_step(elem));assert.equal(c.global.cine.id,'leo_reintento','tras cargar: escena corta');pulsar(9);
 assert(c.tlc_llave('combate_leo'),'el combate empieza');
 assert(leer('scr_tlc_estado').includes('global.cines_sesion = {};'),'partida nueva: escenas completas otra vez');
 assert(!leer('scr_tlc_guardado').includes('cines_sesion'),'cargar no borra las escenas vistas en la sesion');
 assert(leer('scr_tlc_diario').includes('El monumento ya esta activo'),'CCTV: no pide modulos con el monumento activo');
 c.global.llaves={leo_derrotado:true};assert(!c.tlc_jefe_disparador_step(elem),'derrotado: nada');
 const dir={tipo:'director',x:392,y:200};c.global.llaves={};c.global.cines_sesion={};c.global.panel='';alan.x=392;alan.y=230;
 assert(c.tlc_jefe_disparador_step(dir));assert.equal(c.global.cine.id,'director');pulsar(9);
 assert(c.tlc_llave('combate_director'));assert(avisos.at(-1).includes('violeta'));
 for(const id of ['leo_reintento','director_reintento'])for(const l of c.tlc_cine_datos(id).lineas)assert(/^[ -~]+$/.test(l.texto),id);
});
test('Leo suelta las llaves y su credencial donde cae',()=>{
 creados=[];c.tlc_leo_recompensa_spawn(600,780);
 assert.deepEqual(creados.map(a=>a[5]),['llaves_auto','credencial_leo']);assert(creados.every(a=>Math.abs(a[2]-600)<=10&&a[3]===780));
 const m=leer('scr_tlc_mundo');assert(m.includes('tlc_leo_recompensa_spawn(_ok?_l.x:_leo[0],_ok?_l.y:_leo[1]);'),'si no las recogiste, siguen alli al volver');
 assert(m.includes('global.mapa_actual.leo'),'v1.1: Leo espera donde dice el mapa');
});
test('La credencial es la recompensa: documento y cuarto extra permanente',()=>{
 c.global.llaves={};guardados=0;c.tlc_leo_credencial();
 assert(c.tlc_llave('credencial_leo')&&c.tlc_llave('leida_leo_credencial'));assert(c.global.perfil.leo);assert.equal(guardados,1);
 c.tlc_leo_credencial();assert.equal(guardados,1,'no vuelve a guardar el perfil');
 assert.equal(c.tlc_extras_desbloqueados(),1);
 assert(c.tlc_perfil_valido({version:1,armadura:false,leo:true}));assert(!c.tlc_perfil_valido({version:1,armadura:false,leo:'si'}));
});
test('Sin las llaves el carro no arranca; con ellas termina la campana',()=>{
 c.room=c.rm_sotano;c.global.llaves={leo_derrotado:true};avisos=[];destino=null;
 assert.equal(c.tlc_salir_auto(),false);assert(avisos.at(-1).includes('llaves'));assert.equal(destino,null);
 c.global.llaves.llaves_auto=true;assert(c.tlc_salir_auto());assert.equal(destino,c.rm_final);assert(c.tlc_llave('campana_completada'));
});
test('Prologo: en el lobby Alan le presta las llaves a Leo (plaza 17)',()=>{
 c.tlc_prologo_iniciar();const p=c.global.prologo,[a,b]=c.tlc_prologo_rango(p,'lobby');
 assert.equal(b-a+1,8);const lobby=p.lineas.slice(a,b+1).map(l=>l.texto).join(' ');
 assert(lobby.includes('me prestas el carro')&&lobby.includes('Toma las llaves')&&lobby.includes('plaza diecisiete'));
});
test('Epilogo (0.85): con la credencial, Alan se la ensena a Sofia; sin ella, Sofia le pide cerrar la puerta',()=>{
 const visibles=()=>{const p=c.global.prologo;return p.lineas.filter(l=>c.tlc_guion_cumple(p,l));};
 c.global.llaves={};c.tlc_epilogo_iniciar();let v=visibles();
 assert(!v.some(l=>l.texto.includes('su credencial')));assert(v.some(l=>l.texto.includes('cerrar la puerta')));
 c.global.llaves={credencial_leo:true};c.tlc_epilogo_iniciar();v=visibles();
 const i=v.findIndex(l=>l.texto.includes('No pude traer a Leo'));assert(i>=0);assert(v[i+1].texto.includes('credencial'));assert.equal(v[i+2].voz,'Sofia');
});
test('Script registrado y extras sobre 4',()=>{
 assert(fs.readFileSync('work/TheLastCompiler2D.yyp','utf8').includes('scripts/scr_tlc_cine/scr_tlc_cine.yy'));
 const t=leer('scr_tlc_titulo');assert(t.includes('" / 4");')&&t.includes('"Recuerdo de Leo"'));
});
test('v1.1: Leo antes del final: mensaje al salir de la oficina, grito por el hueco del ascensor y la camara del lobby',()=>{
 cargar('scr_tlc_cine',['tlc_leo_presagios_step','tlc_cine_datos']);
 const alan={x:100,y:100},zonas=[[0,0,200,200,'OFA'],[200,0,400,400,'PNB']];
 Object.assign(c,{rm_piso3:31,rm_piso1:33,obj_alan:1,instance_find:()=>alan,instance_exists:o=>!!o,tlc_mapa_activo:()=>true,
  point_distance:(a,b,x,y)=>Math.hypot(x-a,y-b),tlc_nota_registrar:k=>{c.global.llaves['leida_'+k]=true;},
  tlc_sonido_vol:(s,v)=>sonidos.push(s),tlc_mapa_zona_en:(d,x,y)=>zonas.find(z=>x>=z[0]&&x<z[0]+z[2]&&y>=z[1]&&y<z[1]+z[3])});
 c.global.panel='';c.global.muerto=false;c.global.super={linterna:true};c.global.llaves={};
 c.global.mapa_actual={elementos:[['p3_ascensor','ascensor',504,392]]};
 c.room=31;avisos=[];sonidos=[];c.tlc_leo_presagios_step();assert.equal(avisos.length,0,'dentro de la oficina, nada');
 alan.x=300;c.tlc_leo_presagios_step();assert(avisos[0].includes('Mensaje de Leo'));assert(c.global.llaves.leo_mensaje&&c.global.llaves.leida_leo_mensaje);
 c.tlc_leo_presagios_step();assert.equal(avisos.length,1,'una sola vez');
 c.room=33;alan.x=100;alan.y=100;c.tlc_leo_presagios_step();assert(!c.global.llaves.leo_grito,'lejos del ascensor, nada');
 alan.x=500;alan.y=400;c.tlc_leo_presagios_step();assert(c.global.llaves.leo_grito&&sonidos.includes('leo_grito'));
 const d=c.tlc_cine_datos('camaras_lobby');assert.equal(d.escena,'cctv_vigilancia');assert(d.lineas.some(l=>l.texto.includes('mira a la camara')));
 assert(!JSON.stringify(c.tlc_cine_datos('camaras')).includes('parqueadero B'),'el NOC ya no habla del parqueadero B antiguo');
 const el=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');assert(el.includes('"camaras_lobby"')&&el.includes('"leo_grunido"'));
 c.room=5;
});
console.log(JSON.stringify({passed:tests.length,type:'Cinematicas 0.68 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
