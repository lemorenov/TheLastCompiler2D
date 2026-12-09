const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),current='rm_piso3';
const c={global:{llaves:{},enemigos:{},visitados:{},perfil:{ak:false},menu:'juego',muerto:false,panel:'',pausa:false,ui_owner:-4,popup_objeto_activo:false,oculto:false,super:{mapa:false}},
 noone:-4,vk_escape:27,vk_right:39,vk_left:37,vk_up:38,vk_down:40,vk_enter:13,vk_tab:9,string:String,ord:s=>s.charCodeAt(0),room:1,room_get_name:()=>current,
 variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 keyboard_check_pressed:k=>keys.has(k),min:Math.min,max:Math.max,tlc_aviso:()=>{},tlc_momo_total:()=>0,tlc_armadura_activa:()=>false};
c.tlc_ranuras_input=()=>false;c.tlc_monumento_faltan=()=>'RED (P4)';c.tlc_leo_derrotado=c.tlc_leo_derrotado||(()=>false);
c.array_length=a=>a.length;c.string_pos=(q,s)=>s.indexOf(q)+1;
vm.createContext(c);require('./f2_harness.cjs')(c);c.tlc_momo_id=n=>'momo_'+String(n).padStart(2,'0');
for(const name of ['scr_tlc_mundo','scr_tlc_diario','scr_tlc_hud'])vm.runInContext(fs.readFileSync('work/scripts/'+name+'/'+name+'.gml','utf8').replace(/\bmod\b/g,'%'),c);
const tests=[];function test(n,f){f();tests.push(n);}
test('Initial objective leads to service stairs, starting with the office drawers',()=>{assert.equal(c.tlc_etapa(),0);assert.equal(c.tlc_objetivo().destino,'rm_piso2');assert(c.tlc_ruta_objetivo('rm_piso2').includes('cajones'));});
test('False visited/key flags do not advance progress',()=>{c.global.visitados.rm_piso2=false;c.global.llaves.tarjeta_p3=false;assert.equal(c.tlc_etapa(),0);});
test('Reaching P4 sets the maintenance card objective',()=>{c.global.visitados.rm_piso2=true;assert.equal(c.tlc_etapa(),1);assert.equal(c.tlc_objetivo().destino,'rm_piso2');});
test('Card, fuse, pass and parking key select corresponding goals',()=>{for(const [k,stage,dest] of [['tarjeta_p3',2,'rm_piso1'],['llave_estudio',3,'rm_piso1'],['pase_recepcion',4,'rm_lobby'],['llave_parqueadero',5,'rm_sotano']]){c.global.llaves[k]=true;assert.equal(c.tlc_etapa(),stage);assert.equal(c.tlc_objetivo().destino,dest);}});
test('Living Leo never unlocks car objective',()=>{c.global.enemigos.leo_boss={vida:1};assert.equal(c.tlc_etapa(),5);});
test('Defeated Leo selects car and completed story selects finale',()=>{c.global.enemigos.leo_boss.vida=0;assert.equal(c.tlc_etapa(),6);c.global.llaves.campana_completada=true;assert.equal(c.tlc_etapa(),7);});
test('Loading an earlier snapshot recalculates instead of retaining completion',()=>{c.global.llaves={tarjeta_p3:true};c.global.enemigos={};assert.equal(c.tlc_etapa(),2);});
test('Director/profile rewards never advance the mandatory route',()=>{c.global.enemigos.director_boss={vida:0};c.global.perfil.ak=true;assert.equal(c.tlc_etapa(),2);current='rm_direccion';assert(c.tlc_ruta_objetivo('rm_piso1').includes('opcional'));});
test('Piso 2: las pistas siguen la cadena taller, almacen, archivo, cuadro y servidores',()=>{current='rm_piso2';c.global.llaves={};assert(c.tlc_ruta_objetivo('rm_p4x').includes('Taller'));c.global.llaves={llave_numeral:true};assert(c.tlc_ruta_objetivo('rm_p4x').includes('Almacen'));c.global.llaves={llave_numeral:true,llave_hemeroteca:true,fusible_p2:true};assert(c.tlc_ruta_objetivo('rm_p4x').includes('Cuadro'));c.global.llaves={llave_numeral:true,llave_hemeroteca:true,fusible_p2:true,energia_servidores:true,tarjeta_p3:true};assert(c.tlc_ruta_objetivo('rm_p4x').includes('escaleras'));c.global.llaves={tarjeta_p3:true};});
test('Every room of the v2 map has its own directions',()=>{for(const r of ['rm_piso3','rm_piso3_segura','rm_piso2','rm_piso2_segura','rm_piso1','rm_piso1_segura','rm_lobby','rm_sotano','rm_sotano_segura','rm_direccion']){current=r;assert(!c.tlc_ruta_objetivo('rm_final').includes('Consulta el plano'),r);}});
test('Destination room is recognized and reads are side effect free',()=>{current='rm_piso1';const before=JSON.stringify(c.global);assert(c.tlc_ruta_objetivo('rm_piso1').includes('Estas'));for(let i=0;i<20;i++)c.tlc_objetivo();assert.equal(JSON.stringify(c.global),before);});
test('J opens objective journal and H opens controls',()=>{keys=new Set([74]);assert(c.tlc_panel_input());assert.equal(c.global.panel,'diario');assert.equal(c.global.diario_pagina,0);assert(c.global.input_locked);c.global.panel='';keys=new Set([72]);assert(c.tlc_panel_input());assert.equal(c.global.diario_pagina,2);});
test('Page navigation is bounded and consumes input',()=>{keys=new Set([39]);for(let i=0;i<10;i++)c.tlc_panel_input();assert.equal(c.global.diario_pagina,4);keys=new Set([37]);for(let i=0;i<10;i++)c.tlc_panel_input();assert.equal(c.global.diario_pagina,0);assert(c.global.entrada_usada);});
test('Closing journal from pause preserves pause',()=>{c.global.pausa=true;keys=new Set([27]);assert(c.tlc_panel_input());assert.equal(c.global.panel,'');assert(c.global.pausa);c.global.pausa=false;});
test('Help cannot interrupt an active hack or hiding',()=>{keys=new Set([72]);c.global.ui_owner=77;assert.equal(c.tlc_panel_input(),false);assert.equal(c.global.panel,'');c.global.ui_owner=-4;c.global.oculto=true;c.tlc_panel_input();assert.equal(c.global.panel,'');c.global.oculto=false;});
test('Help cannot overwrite inventory, death or narrative menu',()=>{c.global.panel='inventario';c.tlc_panel_input();assert.equal(c.global.panel,'inventario');c.global.panel='';c.global.muerto=true;c.tlc_panel_input();assert.equal(c.global.panel,'');c.global.muerto=false;c.global.menu='principal';assert.equal(c.tlc_panel_input(),false);});

test('Map distinguishes current room, goal, visited and false flags',()=>{
 c.global.llaves={tarjeta_p3:true};c.global.enemigos={};c.global.visitados={rm_piso2_segura:false,rm_piso3_segura:true};current='rm_piso2';
 assert.equal(c.tlc_mapa_estado('rm_piso2'),'ESTAS AQUI');
 assert.equal(c.tlc_mapa_estado('rm_piso1'),'OBJETIVO');
 assert.equal(c.tlc_mapa_estado('rm_piso2_segura'),'Sin explorar');
 assert.equal(c.tlc_mapa_estado('rm_piso3_segura'),'Visitado');
 current='rm_piso1';assert.equal(c.tlc_mapa_estado('rm_piso1'),'AQUI / OBJETIVO');
});
test('Map gives local hint on arrival and directions before arrival without mutations',()=>{
 const before=JSON.stringify(c.global);current='rm_piso1';assert.equal(c.tlc_mapa_pista(),c.tlc_objetivo().pista);
 current='rm_piso2';assert(c.tlc_mapa_pista().includes('Taller'));   // v1.1: Piso 2
 assert.equal(JSON.stringify(c.global),before);
});

test('Notice banner stays above panels and resets drawing state',()=>{
 let rects=[],texts=[],alpha,color;
 Object.assign(c,{c_white:1,c_yellow:2,fa_left:0,fa_top:0,make_color_rgb:()=>3,
 draw_set_alpha:v=>alpha=v,draw_set_color:v=>color=v,draw_set_halign:()=>{},draw_set_valign:()=>{},
 draw_rectangle:(...a)=>rects.push(a),draw_text_ext:(...a)=>texts.push(a),tlc_agarre_activo:()=>agarrado});
 let agarrado=false;
 c.global.aviso='Bateria reemplazada. Carga: 100%.';c.global.aviso_tiempo=180;c.global.panel='inventario';c.global.muerto=false;
 c.tlc_aviso_draw();assert.equal(rects[0][1],0);assert.equal(rects[0][3],46);assert.equal(texts[0][1],6);
 assert.equal(alpha,1);assert.equal(color,1);
 c.global.panel='';c.tlc_aviso_draw();assert.equal(rects[1][1],262);
 c.global.muerto=true;c.tlc_aviso_draw();assert.equal(rects[2][1],0);
 c.global.muerto=false;agarrado=true;c.tlc_aviso_draw();assert.equal(rects[3][1],0,'agarrado: arriba, sin tapar el forcejeo');agarrado=false;
 c.global.aviso_tiempo=0;c.tlc_aviso_draw();assert.equal(rects.length,4);
});

test('Final summary (0.69; v1.1: pares etiqueta-valor con tiempo, guardados y hackeos), without side effects',()=>{
 c.array_length=a=>a.length;c.string_pos=(q,s)=>s.indexOf(q)+1;c.is_undefined=v=>v===undefined;c.tlc_hack_semestre=()=>c.global.super.semestre;
 Object.assign(c,{round:Math.round,floor:Math.floor,max:Math.max,game_get_speed:()=>60,gamespeed_fps:0,is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),variable_struct_get_names:Object.keys});
 c.global.super={vida:37,maxima:100,dificultad:3,semestre:6,tiempo:60*(3600+12*60+34),guardados:6};
 c.global.estado_puertas={a:{desbloqueada:true,reto:{intentos:0}},b:{desbloqueada:true,reto:{intentos:3}},c:{desbloqueada:true,reto:{puenteada:true}},d:{desbloqueada:false,reto:{intentos:0}}};
 c.global.estado_contenedores={e:{desbloqueado:true,reto:{intentos:1}}};
 // Dos salas: una normal (3 zonas: pasillo, oficina, secreta) y una sala segura que no cuenta.
 const salas={rm_piso3:{segura:false,zonas:[[0,0,1,1,'PN','',  'pasillo',''],[0,0,1,1,'501','','moqueta',''],[0,0,1,1,'S1P','','tecnico','secreto_x']]},
  rm_piso3_segura:{segura:true,zonas:[[0,0,1,1,'518','','seguridad','']]},rm_piso2:{segura:false,zonas:[[0,0,1,1,'401','','tecnico','']]}};
 c.tlc_mapa_salas=()=>Object.keys(salas);c.tlc_mapa_get=n=>salas[n];
 c.global.zonas_vistas={'rm_piso3:501':true,'rm_piso3:PN':true,'rm_piso3_segura:518':true};c.global.recogidos={f2_secreto_0:true,f2_secreto_3:true};
 c.tlc_mapa_secretos_total=()=>2;c.tlc_mapa_secretos_max=()=>4;c.tlc_momo_total=()=>7;c.global.enemigos={};c.global.llaves={};
 const before=JSON.stringify(c.global),rows=c.tlc_resumen_final();
 assert.equal(rows.length,7);assert(rows[0][1].includes('Profesional')&&rows[0][1].includes('Semestre 6'));
 assert.equal(rows[1][1],'1:12:34');assert.equal(rows[2][0],'Guardados');assert.equal(rows[2][1],'6 veces');
 assert.equal(rows[3][1],'4 resueltos: 2 sin ayuda, 1 con pistas, 1 con kit','la puerta sin abrir no cuenta; el cajon si');
 assert(rows[4][1].includes('salas 1/2'),'pasillos, salas seguras y secretas no cuentan como salas');
 assert(rows[4][1].includes('secretas 2/4')&&rows[4][1].includes('expedientes 2/6'));assert(rows[5][1].includes('Momo 7/20')&&rows[5][1].includes('profesores 0/14'));
 assert(rows[6][1].includes('sin enfrentar')&&rows[6][1].includes('no recogido'));
 assert.equal(JSON.stringify(c.global),before);
 // Rango: hackeos round(40*(2+0.5)/4)=25; 1:12 -> 15; 6 guardados -> 8; coleccion round(20*(0.5+2/6+0.35+0)/4)=6 -> 54 -> C.
 const r=c.tlc_rango();assert.deepEqual([r.hack,r.tiempo,r.guardados,r.coleccion,r.total,r.letra],[25,15,8,6,54,'C']);assert.equal(r.titulo,'Practicante');
 c.global.super.tiempo=60*1800;c.global.super.guardados=3;c.global.estado_puertas={a:{desbloqueada:true,reto:{}}};c.global.estado_contenedores={};
 c.tlc_momo_total=()=>20;c.tlc_mapa_secretos_total=()=>4;c.global.recogidos={f2_secreto_0:true,f2_secreto_1:true,f2_secreto_2:true,f2_secreto_3:true,f2_secreto_4:true,f2_secreto_5:true};
 const a=c.tlc_rango();assert(a.total>=80&&a.letra==='A','rapido, pocos guardados y sin ayuda: A ('+a.total+')');
 c.global.estado_puertas={};c.global.super.tiempo=60*9000;c.global.super.guardados=20;c.tlc_momo_total=()=>0;c.tlc_mapa_secretos_total=()=>0;c.global.recogidos={};
 assert.equal(c.tlc_rango().letra,'D');
 c.global.enemigos.director_boss={vida:0};c.global.llaves.credencial_leo=true;
 assert.equal(c.tlc_resumen_final()[6][1],'derrotado | recuerdo de Leo: recogido');
});

// v1.1: las figuras Momo viven en el mapa v2 (una por id, momo_01 a momo_20): lo comprueba test_mapa_v2.py.

test('Notes archive includes only read flags and restores shared note text',()=>{
 c.global.llaves={leida_pas_nota:true,leida_p4_sysadmin:true,leida_dir_nota:false};
 assert.equal(c.tlc_notas_leidas().length,2);c.tlc_nota_texto('prof_tabares');
 assert(c.global.nota_texto.includes('SELECT'));assert(c.global.nota_titulo.includes('BASES DE DATOS'));
 c.global.llaves={};assert.equal(c.tlc_notas_leidas().length,0);
});

test('Exit confirmation blocks input, cancels to pause and exits only on Enter',()=>{
 let exits=0;c.rm_inicio=99;c.room_goto=r=>{assert.equal(r,99);exits++;};
 c.global.confirmar_titulo=false;assert.equal(c.tlc_salida_input(),false);
 c.global.confirmar_titulo=true;c.global.pausa=true;keys=new Set([77,74]);
 assert(c.tlc_salida_input());assert.equal(exits,0);assert(c.global.input_locked);
 keys=new Set([27]);c.tlc_salida_input();assert(!c.global.confirmar_titulo);assert(c.global.pausa);
 c.global.confirmar_titulo=true;keys=new Set([13]);c.tlc_salida_input();
 assert.equal(exits,1);assert(!c.global.confirmar_titulo);
});
console.log(JSON.stringify({type:'Derived objectives and actual panel input in JS simulation; not engine',passed:tests.length,tests},null,2));
