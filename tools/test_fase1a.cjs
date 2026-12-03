// Ejecuta las funciones GML compatibles sintacticamente con JS con primitivas
// simuladas. NO es una compilacion GML ni una prueba de GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
// Variante: GameMaker devuelve pointer_null (simulado con un Symbol) por cada null de JSON.
const POINTER_NULL=Symbol('pointer_null');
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
 json_stringify:JSON.stringify,json_parse:s=>JSON.parse(s,(k,v)=>v===null?POINTER_NULL:v),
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
const read=p=>fs.readFileSync('work/'+p,'utf8');

test('P0-1: con pointer_null, guardar con casillas vacias funciona',()=>{reset();c.tlc_inv_add('balas',10);assert(c.tlc_guardar(1));const d=c.tlc_read_save(c.tlc_slot_file(1));assert(d);assert.equal(d.super.inv[0].n,10);for(let i=1;i<12;i++)assert.strictEqual(d.super.inv[i],undefined);});
test('P0-1: mochila vacia por completo tambien se guarda y carga',()=>{reset();assert(c.tlc_guardar(2));c.global.super.vida=3;assert(c.tlc_cargar(2));assert.equal(c.global.super.vida,100);assert.equal(c.global.super.inv.filter(v=>v!==undefined).length,0);});
test('P0-1: la normalizacion no acepta basura en la mochila',()=>{const d={super:{inv:[POINTER_NULL,'texto',{item:'balas',n:1}]}};c.tlc_save_normalizar(d);assert.strictEqual(d.super.inv[0],undefined);assert.equal(d.super.inv[1],'texto');c.tlc_save_normalizar(undefined);c.tlc_save_normalizar({super:5});});
test('P1-2: Room Start da margen solo si hay jugador',()=>{const s=read('objects/obj_gestor_partida/Other_4.gml');assert(/if\(instance_exists\(_alan\)\)global\.invulnerable=45;/.test(s));assert(s.indexOf('var _alan=')<s.indexOf('global.invulnerable=45'));});
test('P1-3: N tras morir conserva la dificultad',()=>{const hud=read('scripts/scr_tlc_hud/scr_tlc_hud.gml');const g={global:{menu:'juego',muerto:true,super:{dificultad:3}},ord:s=>s.charCodeAt(0),keyboard_check_pressed:k=>k===78,tlc_ranuras_input:()=>false,tlc_cargar:()=>false,tlc_ranuras_actualizar:()=>{},room_goto:()=>{}};g.tlc_nueva_partida=()=>{g.global.super={dificultad:1};g.global.muerto=false;};vm.createContext(g);vm.runInContext(hud.split(' mod ').join(' % '),g);assert(g.tlc_panel_input());assert.equal(g.global.super.dificultad,3);});
test('Textos de acceso senalan el lugar correcto',()=>{const m=read('scripts/scr_tlc_mundo/scr_tlc_mundo.gml');assert(!m.includes('tras la puerta del laboratorio'));assert(!m.includes('llave del archivo de recepcion'));assert(!m.includes('tarjeta de P4'));const d=read('scripts/scr_tlc_diario/scr_tlc_diario.gml');assert(d.includes('zona de estudio'));assert(d.includes('Las camaras de Vigilancia'));});   // v1.1: las pistas del mapa v2 estan en el diario
test('Menu Extras: ninguna linea a menos de 20 px de otra',()=>{const g=read('scripts/scr_tlc_titulo/scr_tlc_titulo.gml');const block=g.slice(g.indexOf('function tlc_menu_extras_draw'),g.indexOf('function tlc_menu_creditos_draw'));
 // 0.66: tres tarjetas (base + _i*paso, con lineas en _y+a) y lineas fijas draw_text(40,y).
 const [,base,paso]=block.match(/var _y=(\d+)\+_i\*(\d+)/).map(Number);const offs=[...block.matchAll(/draw_text(?:_transformed)?\(56,_y\+(\d+),/g)].map(m=>+m[1]);
 const ys=[];for(let i=0;i<4;i++)for(const o of offs)ys.push(base+i*paso+o);for(const m of block.matchAll(/draw_text(?:_transformed)?\(40,(\d+),/g))ys.push(+m[1]);ys.sort((a,b)=>a-b);
 assert(ys.length>=7);for(let i=1;i<ys.length;i++)assert(ys[i]-ys[i-1]>=20,ys.join(','));});
test('Version visible 0.57.1 en titulo y ejecutable',()=>{assert(/tlc_titulo_draw\("v1\.\d+"\)/.test(read('objects/obj_gestor_partida/Draw_64.gml')),'v1.1: la version del titulo es corta');const o=read('options/windows/options_windows.yy');assert(/"option_windows_version": "0\.\d+\.\d+\.0"/.test(o));assert(!o.includes('YoYo Games'));});
test('Prologo/epilogo: dibujar con global.prologo libre no falla',()=>{const p={global:{prologo:undefined},room:1,rm_final:2,is_undefined:v=>v===undefined};vm.createContext(p);vm.runInContext(read('scripts/scr_tlc_prologo/scr_tlc_prologo.gml').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),p);p.tlc_prologo_draw();});
console.log(JSON.stringify({tipo:'Fase 1a: regresiones del parche 0.57.1 en harness JS; no runtime GameMaker',passed:tests.length,tests},null,2));
