// 0.83: documentos estilo survival horror clasico (scr_tlc_documento). GML real con primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let keys=new Set(),sonidos=[],dib=[];
const ANCHO_LETRA=6;   // string_width simulado: 6 px por caracter (la fuente por defecto ronda ese ancho)
const c={global:{llaves:{},panel:'',nota_titulo:'',nota_texto:''},
 vk_right:39,vk_left:37,vk_enter:13,vk_space:32,vk_escape:27,current_time:0,spr_tlc_documento:'DOC',c_black:0,c_white:1,fa_left:0,fa_top:0,fa_center:1,
 ord:s=>s.charCodeAt(0),string:String,string_length:s=>s.length,string_pos:(q,s)=>s.indexOf(q)+1,string_copy:(s,a,n)=>s.substr(a-1,n),
 string_delete:(s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n),string_char_at:(s,i)=>s.charAt(i-1),string_repeat:(s,n)=>s.repeat(n),
 string_width:s=>s.length*ANCHO_LETRA,array_length:a=>a.length,array_push:(a,v)=>a.push(v),floor:Math.floor,ceil:Math.ceil,max:Math.max,min:Math.min,
 clamp:(v,a,b)=>Math.min(Math.max(v,a),b),sin:Math.sin,is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),
 variable_global_exists:k=>Object.hasOwn(c.global,k),variable_struct_exists:(s,k)=>Object.hasOwn(s,k),
 keyboard_check_pressed:k=>keys.has(k),tlc_sonido:s=>sonidos.push(s),make_color_rgb:(r,g,b)=>[r,g,b],
 draw_set_alpha:()=>{},draw_set_color:()=>{},draw_set_halign:()=>{},draw_set_valign:()=>{},draw_line:()=>{},draw_rectangle:()=>{},
 draw_text:(x,y,t)=>dib.push({t:'txt',x,y,s:t}),draw_text_transformed:(x,y,t,sx)=>dib.push({t:'txt',x,y,s:t,esc:sx}),
 draw_sprite:(s,f,x,y)=>dib.push({t:'spr',s,f,x,y}),
 tlc_f2_secrets:()=>[0,1,2,3,4,5].map(i=>['rm_piso3',0,0,'EXPEDIENTE '+i,'Texto del expediente '+i]),tlc_monumento_faltan:()=>''};
c.tlc_llave=k=>c.global.llaves[k]===true;
vm.createContext(c);const raton=require("./raton_mock.cjs")(c);
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
for(const n of ['scr_tlc_documentos_datos','scr_tlc_documento','scr_tlc_diario'])vm.runInContext(leer(n).replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c,{filename:n});
const tests=[];function test(n,f){f();tests.push(n);}
const pulsar=k=>{keys=new Set([k]);c.tlc_doc_input();keys=new Set();};
const NOTAS=c.tlc_notas_leidas.toString().match(/\["leo_credencial"[^\]]*\]/)[0].match(/"[a-z0-9_]+"/g).map(s=>s.slice(1,-1));

test('Doce soportes con su fotograma, area de texto dentro del sprite y dos manchas de sangre',()=>{
 const s=['papel','cuaderno','postit','ficha','pantalla','placa','grabadora','movil','pizarra','diario','expediente','examen'];
 s.forEach((n,k)=>{const d=c.tlc_doc_soporte(n);assert.equal(d.length,12,n);assert.equal(d[0],n==='examen'?-1:k,n);
  assert(d[1]>=0&&d[2]>=0&&d[1]+d[3]<=320&&d[2]+d[4]<=272,n+': area dentro del sprite');assert(d[8]>=12&&d[9]>0,n);});
 assert.equal(c.tlc_doc_sangre_frame(1),12);assert.equal(c.tlc_doc_sangre_frame(2),13);
 const yy=fs.readFileSync('work/sprites/spr_tlc_documento/spr_tlc_documento.yy','utf8');
 assert(/"width":\s*320/.test(yy)&&/"height":\s*272/.test(yy));assert.equal((yy.match(/"GMSpriteFrame"/g)||[]).length,14);
});
test('Cada nota archivable tiene soporte conocido y texto ASCII; las conocidas no caen en el soporte por defecto sin querer',()=>{
 const validos=new Set(['papel','cuaderno','postit','ficha','pantalla','placa','grabadora','movil','pizarra','diario','expediente','examen']);
 for(const k of NOTAS){const m=c.tlc_doc_meta(k);assert(validos.has(m[0]),k);assert([0,1,2].includes(m[3]),k);
  c.tlc_nota_texto(k);assert.equal(c.global.nota_clave,k,'la clave del documento se fija al preparar su texto');
  assert(c.global.nota_titulo.length>0&&c.global.nota_texto.length>0,k);
  assert(/^[\x20-\x7e\n]+$/.test(c.global.nota_titulo+c.global.nota_texto+m[1]+m[2]),k+': solo ASCII (fuente por defecto)');}
 assert.equal(c.tlc_doc_meta('prof_villegas')[0],'cuaderno');assert.equal(c.tlc_doc_meta('f2_secreto_3')[0],'expediente');
 assert.equal(c.tlc_doc_meta('repaso:0')[0],'cuaderno');assert.equal(c.tlc_doc_meta('p1_sofia')[0],'movil');
 assert.equal(c.tlc_doc_meta('p3_ticket')[0],'pantalla');assert.equal(c.tlc_doc_meta('p5_pizarra')[0],'pizarra');
});
test('El ajuste de lineas respeta el ancho, los saltos de linea, las sangrias y no pierde palabras',()=>{
 const t='mientras (puerta cerrada) hacer\n    intentar diagnostico\n\nuna frase bastante larga que no cabe en un renglon estrecho de ningun modo posible';
 const l=c.tlc_doc_lineas(t,120,1);
 for(const x of l)assert(x.length*ANCHO_LETRA<=120||!x.includes(' '),x);
 assert(l.some(x=>x.startsWith('    intentar')),'la sangria se conserva');
 assert(l.includes(''),'linea en blanco entre parrafos');
 assert.equal(l.join(' ').split(/\s+/).filter(Boolean).join(' '),t.split(/\s+/).filter(Boolean).join(' '));
});
test('Fecha arriba y firma abajo; paginacion: todas las notas caben en pocas paginas',()=>{
 const p=c.tlc_doc_paginas('diario_tecnico_1',(c.tlc_nota_texto('diario_tecnico_1'),c.global.nota_texto));
 assert.equal(p.lineas[0],'2 de noviembre');assert(p.lineas.at(-1).startsWith('- Tomas R.'));
 for(const k of NOTAS){c.tlc_nota_texto(k);const q=c.tlc_doc_paginas(k,c.global.nota_texto);assert(q.total>=1&&q.total<=4,k+': '+q.total+' paginas');}
 c.tlc_nota_texto('p5_director');const a=c.tlc_doc_paginas('p5_director',c.global.nota_texto);assert(c.tlc_doc_paginas('p5_director',c.global.nota_texto)===a,'cacheada');
});
test('Paginas con D/derecha/ENTER y A/izquierda; ENTER en la ultima y ESC cierran; desde el diario se vuelve al diario',()=>{
 c.global.nota_titulo='LARGA';c.global.nota_texto=Array(60).fill('linea de texto bastante larga para llenar').join('\n');c.global.nota_clave='p4_cintas';
 c.global.panel='nota';sonidos=[];c.tlc_doc_abrir();assert.equal(c.global.nota_pagina,0);assert.equal(sonidos.at(-1),'papel');
 const tot=c.tlc_doc_paginas('p4_cintas',c.global.nota_texto).total;assert(tot>=3);
 pulsar(68);assert.equal(c.global.nota_pagina,1);assert.equal(sonidos.at(-1),'pagina');pulsar(37);assert.equal(c.global.nota_pagina,0);pulsar(37);assert.equal(c.global.nota_pagina,0);
 for(let i=0;i<10;i++)pulsar(39);assert.equal(c.global.nota_pagina,tot-1,'no pasa de la ultima');assert.equal(c.global.panel,'nota');
 pulsar(13);assert.equal(c.global.panel,'','ENTER en la ultima pagina cierra');
 c.global.panel='nota';c.tlc_doc_abrir();c.global.nota_volver='diario';pulsar(27);assert.equal(c.global.panel,'diario','ESC vuelve al diario');
 c.global.nota_clave='p4_noc';sonidos=[];c.tlc_doc_abrir();assert.equal(sonidos.at(-1),'pitido','pantallas: pitido');
});
test('Dibujo: soporte, sangre y renglones dentro del area, en la pagina pedida',()=>{
 c.tlc_nota_texto('diario_tecnico_4');dib=[];const tot=c.tlc_doc_draw(160,36,'diario_tecnico_4',c.global.nota_texto,0);
 const spr=dib.filter(d=>d.t==='spr');assert.deepEqual(spr.map(d=>d.f),[9,13],'diario y sangre 2');
 const s=c.tlc_doc_soporte('diario'),tx=dib.filter(d=>d.t==='txt');assert(tx.length>0);
 for(const d of tx){assert(d.x>=160+s[1]-2&&d.x<=160+s[1]+2,'margen');assert(d.y>=36+s[2]&&d.y<=36+s[2]+s[4],'dentro del area');}
 assert(tx[0].s.includes('5 de noviembre'));assert(tot>=1);
 dib=[];c.tlc_nota_texto('p1_puertas');c.tlc_doc_draw(0,0,'p1_puertas',c.global.nota_texto,0);assert.equal(dib.filter(d=>d.t==='spr').length,0,'examen: sin soporte');
});
test('El diario de Tomas: cuatro entradas en P4, P3 y P2, en orden de descenso, y la ultima degradada',()=>{
 const d=leer('scr_tlc_mapa_datos');
 for(const [k,r] of [['diario_tecnico_1','rm_piso2'],['diario_tecnico_2','rm_piso1'],['diario_tecnico_3','rm_piso1'],['diario_tecnico_4','rm_piso1']]){
  const i=d.indexOf('case "'+r+'"'),j=d.indexOf('case "',i+5);assert(d.slice(i,j).includes('"'+k+'","nota"'),k+' en '+r);assert(NOTAS.includes(k),k+' en ARCHIVOS');}
 c.tlc_nota_texto('diario_tecnico_4');assert.equal(c.global.nota_texto,c.global.nota_texto.toLowerCase(),'la ultima entrada ya no usa mayusculas');
 c.tlc_nota_texto('diario_tecnico_3');assert(c.global.nota_texto.includes('simulacro'));c.tlc_nota_texto('diario_tecnico_4');assert(c.global.nota_texto.includes('leo'));
});
test('Integracion: E abre el documento, el panel se dibuja a pantalla completa, ARCHIVOS y el diario lo usan; sonidos registrados',()=>{
 const e=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');assert(e.includes('tlc_nota_registrar(clave);\n        tlc_doc_abrir();'));
 const h=leer('scr_tlc_hud');assert(h.includes('if(global.panel=="nota" && !global.muerto){tlc_doc_panel_draw();return;}'));
 assert(h.includes('if(global.panel=="nota"){global.input_locked=true;global.entrada_usada=true;tlc_doc_input();return true;}'));
 assert(h.includes('tlc_doc_draw(272,46,global.nota_clave,global.nota_texto,global.inv_archivo_pagina);'));assert(!h.includes('draw_text_ext(48,114,global.nota_texto'));
 assert(leer('scr_tlc_diario').includes('global.nota_volver="diario";global.panel="nota"'));
 assert(leer('scr_tlc_fase2').includes('global.nota_clave=_clave;tlc_doc_abrir();global.panel="nota"'));
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');
 for(const r of ['scripts/scr_tlc_documento/scr_tlc_documento.yy','scripts/scr_tlc_documentos_datos/scr_tlc_documentos_datos.yy','sprites/spr_tlc_documento/spr_tlc_documento.yy',
  'sounds/snd_tlc_papel/snd_tlc_papel.yy','sounds/snd_tlc_pagina/snd_tlc_pagina.yy','sounds/snd_tlc_pitido/snd_tlc_pitido.yy'])assert(yyp.includes(r),r);
});
console.log(JSON.stringify({passed:tests.length,type:'Documentos estilo RE 0.83 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
