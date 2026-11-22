// 0.66: titulo y menus estilo RE (scr_tlc_titulo). GML real con primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),cargadas=[],cargaOk=true,actualizadas=0,finJuego=0;
const c={global:{menu:'titulo',perfil:{rpd:false,ak:false,elegante:false,traje:'original'},audio_panel:false,pending_slot:0,aviso_tiempo:0},
 menu_indice:0,menu_aviso:'',vk_up:38,vk_down:40,vk_enter:13,vk_escape:27,ord:s=>s.charCodeAt(0),string:String,array_length:a=>a.length,
 variable_global_exists:k=>Object.hasOwn(c.global,k),variable_struct_exists:(s,k)=>Object.hasOwn(s,k),
 keyboard_check_pressed:k=>keys.has(k),tlc_extras_desbloqueados:()=>1,tlc_cargar:s=>{cargadas.push(s);return cargaOk;},
 tlc_ranuras_actualizar:()=>actualizadas++,game_end:()=>finJuego++,
 tlc_nueva_partida:()=>{c.global.super={dificultad:1};c.global.menu='juego';}};
vm.createContext(c);
const raton=require('./raton_mock.cjs')(c);   // v1.1: el ratón en la interfaz
vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_titulo/scr_tlc_titulo.gml','utf8').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/').replace(/do \{(.*?)\} until\((.*?)\);/g,'do {$1} while(!($2));'),c);
const tests=[];function test(n,f){f();tests.push(n);}
function pulsar(...k){keys=new Set(k);c.global.menu==='principal'?c.tlc_menu_principal_input():c.global.menu==='semestre'?c.tlc_menu_semestre_input():c.tlc_menu_dificultad_input();keys=new Set();}
const ranura=(cargable,marca,titulo='Sala segura / P4 | Normal | Salud 80')=>({cargable,marca,titulo,estado:cargable?'principal':'vacia'});

test('Continuar elige la partida mas reciente y omite las vacias',()=>{
 c.global.ranuras_info=[ranura(true,45000.2),ranura(false,0),ranura(true,45001.7)];assert.equal(c.tlc_continuar_ranura(),3);
 c.global.ranuras_info=[ranura(false,0),ranura(true,0),ranura(true,0)];assert.equal(c.tlc_continuar_ranura(),2,'partidas anteriores a 0.66 (sin marca) siguen disponibles');
 c.global.ranuras_info=[ranura(false,0),ranura(false,0),ranura(false,0)];assert.equal(c.tlc_continuar_ranura(),0);
});
test('Siete opciones; Continuar se apaga si no hay partidas',()=>{
 const sin=c.tlc_menu_items();assert.deepEqual(sin.map(i=>i.id),['continuar','nueva','cargar','extras','opciones','creditos','salir']);
 assert.equal(sin[0].activo,false);assert(sin[0].desc.includes('No hay'));
 c.global.ranuras_info=[ranura(true,1)];const con=c.tlc_menu_items();assert(con[0].activo&&con[0].desc.includes('ranura 1'));
 assert(con[3].desc.includes('1 / 4'));   // 0.68: cuatro extras
});
test('Al entrar al menu se actualizan las ranuras y el cursor empieza en Continuar o en Nueva partida',()=>{
 c.tlc_ranuras_actualizar=()=>{actualizadas++;c.global.ranuras_info=[ranura(false,0),ranura(false,0),ranura(false,0)];};
 c.tlc_menu_entrar();assert.equal(c.global.menu,'principal');assert.equal(c.menu_indice,1);assert.equal(actualizadas,1);
 c.tlc_ranuras_actualizar=()=>{actualizadas++;c.global.ranuras_info=[ranura(true,5),ranura(false,0),ranura(false,0)];};
 c.tlc_menu_entrar();assert.equal(c.menu_indice,0);
});
test('Sin partidas, la navegacion salta Continuar en los dos sentidos',()=>{
 c.global.ranuras_info=[ranura(false,0)];c.global.menu='principal';c.menu_indice=1;
 pulsar(38);assert.equal(c.menu_indice,6,'arriba desde Nueva partida va a Salir');pulsar(40);assert.equal(c.menu_indice,1,'abajo desde Salir vuelve a Nueva partida');
});
test('ENTER abre cada pantalla; ESC vuelve al titulo',()=>{
 c.global.ranuras_info=[ranura(true,2)];
 const abre=(i,menu)=>{c.global.menu='principal';c.menu_indice=i;pulsar(13);assert.equal(c.global.menu,menu);};
 abre(1,'dificultad');assert.equal(c.menu_indice,1,'Normal por defecto');abre(2,'cargar');abre(3,'otros');abre(5,'creditos');
 c.global.menu='principal';c.menu_indice=4;pulsar(13);assert(c.global.audio_panel);c.global.audio_panel=false;
 c.global.menu='principal';c.menu_indice=6;pulsar(13);assert.equal(finJuego,1);
 c.global.menu='principal';pulsar(27);assert.equal(c.global.menu,'titulo');
});
test('Continuar carga la ranura mas reciente; si falla, lo avisa y sigue en el menu',()=>{
 c.global.ranuras_info=[ranura(true,1),ranura(true,9)];c.global.menu='principal';c.menu_indice=0;cargadas=[];pulsar(13);assert.deepEqual(cargadas,[2]);
 cargaOk=false;c.global.menu='principal';c.menu_aviso='';pulsar(13);assert(c.menu_aviso.includes('ranura 2'));assert.equal(c.global.menu,'principal');cargaOk=true;
});
test('Dificultad: cuatro niveles con descripcion fiel al codigo; ENTER pasa al semestre y luego empieza',()=>{
 const n=[0,1,2,3].map(i=>c.tlc_dificultad_info(i));assert.deepEqual(n.map(x=>x.nombre),['FACIL','NORMAL','DIFICIL','PROFESIONAL']);
 n.forEach(x=>assert.equal(x.lineas.length,3));
 assert(n[2].lineas.join(' ').includes('disco')&&n[3].lineas.join(' ').includes('bateria')&&!n[1].lineas.join(' ').includes('disco'));
 assert(n.map(x=>x.lineas[2]).every((l,i)=>l.includes(['basico','intermedio','avanzado','experto'][i])),'nivel de hackeo de la 0.64');
 c.global.menu='dificultad';c.menu_indice=1;pulsar(40);pulsar(40);pulsar(13);
 assert.equal(c.global.menu,'semestre');assert.equal(c.menu_indice,8,'semestre 9 por defecto');assert.equal(c.global.menu_dificultad,3);
 pulsar(27);assert.equal(c.global.menu,'dificultad');assert.equal(c.menu_indice,3,'ESC vuelve a la dificultad elegida');
 pulsar(13);pulsar(38);pulsar(38);pulsar(38);pulsar(38);assert.equal(c.menu_indice,4);pulsar(13);
 assert.equal(c.global.menu,'juego');assert.equal(c.global.super.dificultad,3);assert.equal(c.global.super.semestre,5);
 c.global.menu='semestre';c.menu_indice=0;pulsar(38);assert.equal(c.menu_indice,8,'da la vuelta');
 c.global.menu='dificultad';pulsar(27);assert.equal(c.global.menu,'principal');
});
test('Relampagos breves: la escena casi siempre esta a oscuras',()=>{
 let n=0,v=new Set();for(let t=0;t<100000;t+=90){const f=c.tlc_titulo_relampago(t);v.add(f);if(f>0)n++;}
 assert(n>0&&n<60);for(const f of v)assert([0,0.5,0.7,1].includes(f));
});
test('Semestre: la pantalla lista las materias de la malla y el total que entra en los hackeos',()=>{
 const textos=[];const b={};vm.createContext(b);
 vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_banco/scr_tlc_banco.gml','utf8'),b);
 Object.assign(c,{tlc_banco_temas:b.tlc_banco_temas,tlc_banco_semestre:b.tlc_banco_semestre,tlc_banco_nombre:b.tlc_banco_nombre,
  array_push:(a,...v)=>a.push(...v),tlc_titulo_fondo:()=>{},tlc_visual_rect:()=>{},draw_set_alpha:()=>{},draw_set_color:()=>{},
  draw_rectangle:()=>{},draw_rectangle_colour:()=>{},make_color_rgb:()=>0,c_black:0,c_white:1,fa_left:0,fa_right:2,fa_top:0,
  draw_set_halign:()=>{},draw_set_valign:()=>{},draw_text:(x,y,t)=>textos.push(t),draw_text_transformed:(x,y,t)=>textos.push(t),draw_text_ext:(x,y,t)=>textos.push(t)});
 c.global.menu_dificultad=1;
 const total=[1,2,3,4,5,6,7,8,9].map(s=>{c.menu_indice=s-1;textos.length=0;c.tlc_menu_semestre_draw();return textos.join('|');});
 assert(total[0].includes('Materias en los hackeos: 1 de 23')&&total[0].includes('Fundamentos de programacion'));
 assert(total[4].includes('Materias en los hackeos: 13 de 23')&&total[4].includes('Administracion financiera'));
 assert(total[8].includes('Materias en los hackeos: 23 de 23')&&total[8].includes('Todas las materias'));
 assert(total[1].includes('Dificultad: NORMAL'));
});
test('Integracion: guardado con marca de tiempo, Draw y Step delegan en scr_tlc_titulo',()=>{
 const g=fs.readFileSync('work/scripts/scr_tlc_guardado/scr_tlc_guardado.gml','utf8');
 assert(g.includes('marca:date_current_datetime()')&&g.includes('cargable:true,marca:_marca'));
 const d=fs.readFileSync('work/objects/obj_gestor_partida/Draw_64.gml','utf8');
 assert(/case "titulo":tlc_titulo_draw\("2D \| Version \d+\.\d+ - Fase 1"\)/.test(d)&&d.includes('tlc_menu_fundido();'));
 const s=fs.readFileSync('work/objects/obj_gestor_partida/Step_1.gml','utf8');
 assert(s.includes('tlc_menu_entrar();')&&s.includes('case "principal":tlc_menu_principal_input();break;'));
 assert(fs.readFileSync('work/TheLastCompiler2D.yyp','utf8').includes('scripts/scr_tlc_titulo/scr_tlc_titulo.yy'));
});
test('v1.1: con el raton, pasar por encima resalta y el clic elige (como ENTER)',()=>{
 c.global.ranuras_info=[ranura(true,2)];c.global.menu='principal';c.menu_indice=0;
 raton.mover(100,112+1*26+4);c.tlc_menu_principal_input();assert.equal(c.menu_indice,1,'resalta Nueva partida');
 raton.clic=true;c.tlc_menu_principal_input();raton.clic=false;assert.equal(c.global.menu,'dificultad','el clic la elige');
 raton.mover(100,96+3*34);raton.clic=true;c.tlc_menu_dificultad_input();raton.clic=false;
 assert.equal(c.global.menu_dificultad,3,'clic en Profesional');assert.equal(c.global.menu,'semestre');
 raton.derecho=true;c.tlc_menu_semestre_input();raton.derecho=false;assert.equal(c.global.menu,'dificultad','clic derecho: volver');
});
test('v1.1: el raton no elige opciones apagadas ni actua fuera de la lista',()=>{
 c.global.ranuras_info=[ranura(false,0)];c.global.menu='principal';c.menu_indice=1;
 raton.mover(100,112+4);raton.clic=true;c.tlc_menu_principal_input();raton.clic=false;
 assert.equal(c.global.menu,'principal','Continuar apagado: no hace nada');assert.equal(c.menu_indice,1);
 raton.mover(500,40);raton.clic=true;c.tlc_menu_principal_input();raton.clic=false;assert.equal(c.global.menu,'principal');
 raton.mover(-1,-1);
});
console.log(JSON.stringify({passed:tests.length,type:'Titulo y menus 0.66 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
