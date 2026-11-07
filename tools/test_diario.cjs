const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),current='rm_oficina_alan';
const c={global:{llaves:{},enemigos:{},visitados:{},perfil:{ak:false},menu:'juego',muerto:false,panel:'',pausa:false,ui_owner:-4,popup_objeto_activo:false,oculto:false,super:{mapa:false}},
 noone:-4,vk_escape:27,vk_right:39,vk_left:37,vk_up:38,vk_down:40,vk_enter:13,vk_tab:9,string:String,ord:s=>s.charCodeAt(0),room:1,room_get_name:()=>current,
 variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 keyboard_check_pressed:k=>keys.has(k),min:Math.min,max:Math.max,tlc_aviso:()=>{},tlc_momo_total:()=>0,tlc_armadura_activa:()=>false};
c.tlc_ranuras_input=()=>false;
c.array_length=a=>a.length;c.string_pos=(q,s)=>s.indexOf(q)+1;
vm.createContext(c);require('./f2_harness.cjs')(c);c.tlc_momo_id=n=>'momo_'+String(n).padStart(2,'0');
for(const name of ['scr_tlc_mundo','scr_tlc_diario','scr_tlc_hud'])vm.runInContext(fs.readFileSync('work/scripts/'+name+'/'+name+'.gml','utf8').replace(/\bmod\b/g,'%'),c);
const tests=[];function test(n,f){f();tests.push(n);}
test('Initial objective leads to service stairs, with office door guidance',()=>{assert.equal(c.tlc_etapa(),0);assert.equal(c.tlc_objetivo().destino,'rm_p4');assert(c.tlc_ruta_objetivo('rm_escaleras').includes('Hackea'));});
test('False visited/key flags do not advance progress',()=>{c.global.visitados.rm_escaleras=false;c.global.llaves.tarjeta_p3=false;assert.equal(c.tlc_etapa(),0);});
test('Discovering service stairs sets P4 card objective',()=>{c.global.visitados.rm_escaleras=true;assert.equal(c.tlc_etapa(),1);assert.equal(c.tlc_objetivo().destino,'rm_p4');});
test('Card, fuse, pass and parking key select corresponding goals',()=>{for(const [k,stage,dest] of [['tarjeta_p3',2,'rm_p3'],['fusible_p2',3,'rm_p2'],['pase_recepcion',4,'rm_p1'],['llave_parqueadero',5,'rm_sotano']]){c.global.llaves[k]=true;assert.equal(c.tlc_etapa(),stage);assert.equal(c.tlc_objetivo().destino,dest);}});
test('Living Leo never unlocks car objective',()=>{c.global.enemigos.leo_boss={vida:1};assert.equal(c.tlc_etapa(),5);});
test('Defeated Leo selects car and completed story selects finale',()=>{c.global.enemigos.leo_boss.vida=0;assert.equal(c.tlc_etapa(),6);c.global.llaves.campana_completada=true;assert.equal(c.tlc_etapa(),7);});
test('Loading an earlier snapshot recalculates instead of retaining completion',()=>{c.global.llaves={tarjeta_p3:true};c.global.enemigos={};assert.equal(c.tlc_etapa(),2);});
test('Director/profile rewards never advance the mandatory route',()=>{c.global.enemigos.director_boss={vida:0};c.global.perfil.ak=true;assert.equal(c.tlc_etapa(),2);current='rm_direccion';assert(c.tlc_ruta_objetivo('rm_datos').includes('opcional'));});
test('Stair directions match three actual access points',()=>{current='rm_escaleras';assert(c.tlc_ruta_objetivo('rm_infraestructura').includes('inferior derecha'));assert(c.tlc_ruta_objetivo('rm_datos').includes('superior derecha'));assert(c.tlc_ruta_objetivo('rm_laboratorio').includes('inferior izquierda'));});
test('Backtracking routes from every sector stay connected',()=>{for(const [r,d,word] of [['rm_infraestructura','rm_datos','escaleras'],['rm_datos','rm_recepcion','escaleras'],['rm_laboratorio','rm_recepcion','P1'],['rm_recepcion','rm_parqueadero','sureste'],['rm_parqueadero','rm_datos','P1'],['rm_security','rm_datos','pasillo'],['rm_pasillo','rm_datos','escalera']]){current=r;assert(c.tlc_ruta_objetivo(d).includes(word));}});
test('Destination room is recognized and reads are side effect free',()=>{current='rm_datos';const before=JSON.stringify(c.global);assert(c.tlc_ruta_objetivo('rm_datos').includes('Estas'));for(let i=0;i<20;i++)c.tlc_objetivo();assert.equal(JSON.stringify(c.global),before);});
test('J opens objective journal and H opens controls',()=>{keys=new Set([74]);assert(c.tlc_panel_input());assert.equal(c.global.panel,'diario');assert.equal(c.global.diario_pagina,0);assert(c.global.input_locked);c.global.panel='';keys=new Set([72]);assert(c.tlc_panel_input());assert.equal(c.global.diario_pagina,2);});
test('Page navigation is bounded and consumes input',()=>{keys=new Set([39]);for(let i=0;i<10;i++)c.tlc_panel_input();assert.equal(c.global.diario_pagina,4);keys=new Set([37]);for(let i=0;i<10;i++)c.tlc_panel_input();assert.equal(c.global.diario_pagina,0);assert(c.global.entrada_usada);});
test('Closing journal from pause preserves pause',()=>{c.global.pausa=true;keys=new Set([27]);assert(c.tlc_panel_input());assert.equal(c.global.panel,'');assert(c.global.pausa);c.global.pausa=false;});
test('Help cannot interrupt an active hack or hiding',()=>{keys=new Set([72]);c.global.ui_owner=77;assert.equal(c.tlc_panel_input(),false);assert.equal(c.global.panel,'');c.global.ui_owner=-4;c.global.oculto=true;c.tlc_panel_input();assert.equal(c.global.panel,'');c.global.oculto=false;});
test('Help cannot overwrite inventory, death or narrative menu',()=>{c.global.panel='inventario';c.tlc_panel_input();assert.equal(c.global.panel,'inventario');c.global.panel='';c.global.muerto=true;c.tlc_panel_input();assert.equal(c.global.panel,'');c.global.muerto=false;c.global.menu='principal';assert.equal(c.tlc_panel_input(),false);});

test('Map distinguishes current room, goal, visited and false flags',()=>{
 c.global.llaves={tarjeta_p3:true};c.global.enemigos={};c.global.visitados={rm_security:false,rm_pasillo:true};current='rm_escaleras';
 assert.equal(c.tlc_mapa_estado('rm_escaleras'),'ESTAS AQUI');
 assert.equal(c.tlc_mapa_estado('rm_p3'),'OBJETIVO');
 assert.equal(c.tlc_mapa_estado('rm_security'),'Sin explorar');
 assert.equal(c.tlc_mapa_estado('rm_pasillo'),'Visitado');
 current='rm_p3';assert.equal(c.tlc_mapa_estado('rm_p3'),'AQUI / OBJETIVO');
});
test('Map gives local hint on arrival and directions before arrival without mutations',()=>{
 const before=JSON.stringify(c.global);current='rm_p3';assert.equal(c.tlc_mapa_pista(),c.tlc_objetivo().pista);
 current='rm_p4';assert(c.tlc_mapa_pista().includes('406'));
 assert.equal(JSON.stringify(c.global),before);
});

test('Notice banner stays above panels and resets drawing state',()=>{
 let rects=[],texts=[],alpha,color;
 Object.assign(c,{c_white:1,c_yellow:2,fa_left:0,fa_top:0,make_color_rgb:()=>3,
 draw_set_alpha:v=>alpha=v,draw_set_color:v=>color=v,draw_set_halign:()=>{},draw_set_valign:()=>{},
 draw_rectangle:(...a)=>rects.push(a),draw_text_ext:(...a)=>texts.push(a)});
 c.global.aviso='Bateria reemplazada. Carga: 100%.';c.global.aviso_tiempo=180;c.global.panel='inventario';c.global.muerto=false;
 c.tlc_aviso_draw();assert.equal(rects[0][1],0);assert.equal(rects[0][3],46);assert.equal(texts[0][1],6);
 assert.equal(alpha,1);assert.equal(color,1);
 c.global.panel='';c.tlc_aviso_draw();assert.equal(rects[1][1],262);
 c.global.muerto=true;c.tlc_aviso_draw();assert.equal(rects[2][1],0);
 c.global.aviso_tiempo=0;c.tlc_aviso_draw();assert.equal(rects.length,3);
});

test('Final summary (0.69): explored rooms of the v2 map, secrets, Momo, professors, director and Leo, without side effects',()=>{
 c.array_length=a=>a.length;c.string_pos=(q,s)=>s.indexOf(q)+1;c.is_undefined=v=>v===undefined;c.global.super={vida:37,maxima:100,dificultad:3,semestre:6};c.tlc_hack_semestre=()=>c.global.super.semestre;
 // Dos salas: una normal (3 zonas: pasillo, oficina, secreta) y una sala segura que no cuenta.
 const salas={rm_p5:{segura:false,zonas:[[0,0,1,1,'PN','',  'pasillo',''],[0,0,1,1,'501','','moqueta',''],[0,0,1,1,'S1P','','tecnico','secreto_x']]},
  rm_p5_s1:{segura:true,zonas:[[0,0,1,1,'518','','seguridad','']]},rm_p4:{segura:false,zonas:[[0,0,1,1,'401','','tecnico','']]}};
 c.tlc_mapa_salas=()=>Object.keys(salas);c.tlc_mapa_get=n=>salas[n];
 c.global.zonas_vistas={'rm_p5:501':true,'rm_p5:PN':true,'rm_p5_s1:518':true};c.global.recogidos={f2_secreto_0:true,f2_secreto_3:true};
 c.tlc_mapa_secretos_total=()=>5;c.tlc_mapa_secretos_max=()=>12;c.tlc_momo_total=()=>7;c.global.enemigos={};c.global.llaves={};
 const before=JSON.stringify(c.global),rows=c.tlc_resumen_final();
 assert.equal(rows.length,5);assert(rows[0].includes('Profesional')&&rows[0].includes('Semestre: 6')&&rows[0].includes('37 / 100'));
 assert(rows[1].includes('1 / 2'),'pasillos, salas seguras y secretas no cuentan como salas');
 assert(rows[2].includes('5 / 12')&&rows[2].includes('2 / 6'));assert(rows[3].includes('7 / 20')&&rows[3].includes('0 / 14'));
 assert(rows[4].includes('sin enfrentar')&&rows[4].includes('no recogido'));
 assert.equal(JSON.stringify(c.global),before);
 c.global.enemigos.director_boss={vida:0};c.global.llaves.credencial_leo=true;assert.equal(c.tlc_resumen_final()[4],'Director: derrotado   |   Recuerdo de Leo: recogido');
});

test('Momo sector counts actual pickups, including false flags and optional empty sector',()=>{
 c.array_length=a=>a.length;c.string_pos=(q,s)=>s.indexOf(q)+1;c.global.recogidos={momo_01:true,momo_02:false,momo_08:true,momo_20:true,unrelated:true};
 const before=JSON.stringify(c.global);
 assert.equal(c.tlc_momo_sector('rm_oficina_alan').recogidos,1);
 assert.equal(c.tlc_momo_sector('rm_recepcion').recogidos,1);
 assert.equal(c.tlc_momo_sector('rm_parqueadero').total,1);
 assert.equal(c.tlc_momo_sector('rm_direccion').total,1);
 let total=0;for(const r of c.tlc_f2_rooms())total+=c.tlc_momo_sector(r).total;
 assert.equal(total,20);assert.equal(JSON.stringify(c.global),before);
});

test('Notes archive includes only read flags and restores shared note text',()=>{
 c.global.llaves={leida_pas_nota:true,leida_p3_guia:true,leida_dir_nota:false};
 assert.equal(c.tlc_notas_leidas().length,2);c.tlc_nota_texto('p3_guia');
 assert(c.global.nota_texto.includes('SELECT'));assert(c.global.nota_titulo.includes('SQL'));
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
