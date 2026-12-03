// 0.63: inventario estilo RE con pestañas OBJETOS / ARCHIVOS / MAPA y fila de objetos clave.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),usados=[],ordenados=0,avisos=[],notas=['n1','n2','n3'];
const c={global:{llaves:{},enemigos:{},visitados:{},perfil:{ak:false},menu:'juego',muerto:false,panel:'',pausa:false,ui_owner:-4,
  popup_objeto_activo:false,oculto:false,inv_cursor:0,inv_tab:0,inv_archivo:0,super:{mapa:false,linterna_plus:false,inv:new Array(12).fill(undefined)}},
 noone:-4,vk_escape:27,vk_right:39,vk_left:37,vk_up:38,vk_down:40,vk_enter:13,vk_tab:9,string:String,ord:s=>s.charCodeAt(0),room:1,room_get_name:()=>'rm_piso3',
 variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 keyboard_check_pressed:k=>keys.has(k),min:Math.min,max:Math.max,clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),
 tlc_aviso:t=>avisos.push(t),tlc_momo_total:()=>0,tlc_armadura_activa:()=>false,tlc_ranuras_input:()=>false,
 tlc_usar_slot:i=>usados.push(i),tlc_inv_ordenar:()=>ordenados++,tlc_notas_leidas:()=>notas};
c.array_length=a=>a.length;c.array_push=(a,...v)=>a.push(...v);c.string_pos=(q,s)=>s.indexOf(q)+1;
c.variable_global_exists ||= k=>Object.hasOwn(c.global,k);c.is_array ||= Array.isArray;c.string_delete ||= (s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n);
vm.createContext(c);require('./f2_harness.cjs')(c);c.tlc_momo_id=n=>'momo_'+String(n).padStart(2,'0');
for(const name of ['scr_tlc_mundo','scr_tlc_diario','scr_tlc_hud'])vm.runInContext(fs.readFileSync('work/scripts/'+name+'/'+name+'.gml','utf8').replace(/\bmod\b/g,'%'),c);
// Los avisos y paneles se mockean después de cargar: los scripts reales no deben pisarlos.
c.tlc_usar_slot=i=>usados.push(i);c.tlc_inv_ordenar=()=>ordenados++;c.tlc_notas_leidas=()=>notas;c.tlc_aviso=t=>avisos.push(t);
const tests=[];function test(n,f){f();tests.push(n);}
function pulsar(...k){keys=new Set(k);const r=c.tlc_panel_input();keys=new Set();return r;}
const I=73,M=77,Q=81,E=69,O=79;
const hud=fs.readFileSync('work/scripts/scr_tlc_hud/scr_tlc_hud.gml','utf8');
const sup=fs.readFileSync('work/scripts/scr_tlc_supervivencia/scr_tlc_supervivencia.gml','utf8');

test('I abre el inventario en OBJETOS y M directamente en MAPA, sin aviso aunque falte el plano',()=>{
 assert(pulsar(I));assert.equal(c.global.panel,'inventario');assert.equal(c.global.inv_tab,0);
 pulsar(27);assert.equal(c.global.panel,'');
 assert(pulsar(M));assert.equal(c.global.panel,'inventario');assert.equal(c.global.inv_tab,2);assert.equal(avisos.length,0);
});
test('M cierra solo desde la pestana MAPA; I y ESC cierran desde cualquiera',()=>{
 pulsar(M);assert.equal(c.global.panel,'');
 pulsar(I);pulsar(M);assert.equal(c.global.panel,'inventario','M en OBJETOS no cierra');
 pulsar(I);assert.equal(c.global.panel,'');
 pulsar(I);pulsar(E);pulsar(27);assert.equal(c.global.panel,'');
});
test('Q / E / Tab recorren las tres pestanas en ciclo',()=>{
 pulsar(I);pulsar(E);assert.equal(c.global.inv_tab,1);pulsar(9);assert.equal(c.global.inv_tab,2);pulsar(E);assert.equal(c.global.inv_tab,0);
 pulsar(Q);assert.equal(c.global.inv_tab,2);pulsar(Q);assert.equal(c.global.inv_tab,1);pulsar(27);
});
test('Objetos clave: solo los que tienes, en orden fijo, con la linterna tactica al final',()=>{
 assert.deepEqual([...c.tlc_inv_claves()],[]);
 c.global.llaves={modulo_red:true,tarjeta_p3:true,llave_bloque:false,secreto_p5_panico:true};c.global.super.linterna_plus=true;
 assert.deepEqual([...c.tlc_inv_claves()],['tarjeta_p3','modulo_red','linterna_plus']);
});
test('Cuadricula 4x3 con salto a la fila de objetos clave y vuelta',()=>{
 pulsar(I);c.global.inv_cursor=9;pulsar(40);assert.equal(c.global.inv_cursor,12);
 pulsar(39);assert.equal(c.global.inv_cursor,13);pulsar(39);pulsar(39);assert.equal(c.global.inv_cursor,12,'derecha da la vuelta');
 pulsar(37);assert.equal(c.global.inv_cursor,14,'izquierda da la vuelta');
 pulsar(38);assert.equal(c.global.inv_cursor,8);
 c.global.inv_cursor=3;pulsar(37);assert.equal(c.global.inv_cursor,2);pulsar(38);assert.equal(c.global.inv_cursor,10);pulsar(27);
});
test('Sin objetos clave la cuadricula se comporta como la mochila antigua',()=>{
 c.global.llaves={};c.global.super.linterna_plus=false;pulsar(I);
 c.global.inv_cursor=9;pulsar(40);assert.equal(c.global.inv_cursor,1);
 c.global.inv_cursor=14;pulsar(39);assert(c.global.inv_cursor<12,'un cursor viejo en la fila clave vuelve a la mochila');pulsar(27);
});
test('ENTER y O actuan solo sobre la mochila, nunca sobre los objetos clave',()=>{
 c.global.llaves={tarjeta_p3:true};usados=[];ordenados=0;pulsar(I);
 c.global.inv_cursor=5;pulsar(13);pulsar(O);assert.deepEqual(usados,[5]);assert.equal(ordenados,1);
 c.global.inv_cursor=12;pulsar(13);pulsar(O);assert.deepEqual(usados,[5]);assert.equal(ordenados,1);
 pulsar(E);c.global.inv_cursor=5;pulsar(13);assert.deepEqual(usados,[5],'ENTER no usa objetos desde ARCHIVOS');pulsar(27);
});
test('ARCHIVOS: la seleccion de documento esta acotada',()=>{
 pulsar(I);pulsar(E);c.global.inv_archivo=0;for(let i=0;i<9;i++)pulsar(40);assert.equal(c.global.inv_archivo,2);
 for(let i=0;i<9;i++)pulsar(38);assert.equal(c.global.inv_archivo,0);
 notas=[];pulsar(40);assert.equal(c.global.inv_archivo,0);notas=['n1','n2','n3'];pulsar(27);
});
test('0.76: ARCHIVOS muestra los documentos y despues el REPASO de preguntas falladas',()=>{
 const antes=c.global.hack_registro;c.real ||= Number;c.string_upper ||= s=>s.toUpperCase();
 c.global.hack_registro=[{t:'Bases de datos I',p:'Que hace SELECT?',s:'Consulta filas',e:'SELECT lee datos.'}];
 const l=c.tlc_archivos_lista();assert.equal(l.at(-1),'repaso:0');assert.equal(l.length,notas.length+1);
 c.tlc_archivo_texto('repaso:0');assert.equal(c.global.nota_titulo,'REPASO / BASES DE DATOS I');
 assert(c.global.nota_texto.includes('Respuesta: Consulta filas')&&c.global.nota_texto.includes('SELECT lee datos.'));
 c.global.hack_registro=antes;
});
test('El dibujo usa el inventario nuevo y el estado inicial reinicia las pestanas',()=>{
 assert(hud.includes('case "inventario":tlc_inv_draw();break;'));
 assert(!hud.includes('"MOCHILA | MOMO'),'el panel de texto antiguo ya no existe');
 assert(!hud.includes('Busca el plano en Security Room'),'M ya no responde con un aviso');
 for(const f of ['tlc_inv_draw_objetos','tlc_inv_draw_archivos','tlc_inv_icono','matrix_build_identity'])assert(hud.includes(f),f);
 assert(/global\.inv_tab=0;global\.inv_archivo=0;/.test(sup));
});
console.log('test_inventario PASS ('+tests.length+')');
