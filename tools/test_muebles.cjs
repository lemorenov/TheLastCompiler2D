// 0.78: muebles modulares, puertas con estados y botin de contenedores. GML real, primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const dib=[];
const glob={};
const c={global:glob,variable_global_exists:n=>n in glob,variable_struct_exists:(o,k)=>k in o,variable_struct_get:(o,k)=>o[k],
 variable_struct_set:(o,k,v)=>{o[k]=v;},array_push:(a,v)=>a.push(v),spr_tlc_ref:'R',spr_tlc_mueble:'M',spr_tlc_accesorio:'A',c_black:0,c_white:1,floor:Math.floor,round:Math.round,max:Math.max,real:Number,
 array_length:a=>a.length,string_pos:(q,s)=>s.indexOf(q)+1,string_delete:(s,a,n)=>s.slice(0,a-1)+s.slice(a-1+n),
 string_copy:(s,a,n)=>s.substr(a-1,n),is_undefined:v=>v===undefined,
 draw_set_alpha:()=>{},draw_set_color:()=>{},draw_rectangle:(...a)=>dib.push({t:'rect',a}),draw_sprite:(s,f,x,y)=>dib.push({t:'spr',s,f,x,y})};
vm.createContext(c);
const func=(file,name)=>{const t=fs.readFileSync(file,'utf8'),i=t.indexOf('function '+name+'(');let k=t.indexOf('{',i)+1,n=1;
 for(;n;k++){if(t[k]==='{')n++;if(t[k]==='}')n--;}return t.slice(i,k).replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/');};
vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_muebles_datos/scr_tlc_muebles_datos.gml','utf8'),c);
vm.runInContext(func('work/scripts/scr_tlc_mapa/scr_tlc_mapa.gml','tlc_mueble_modular'),c);
vm.runInContext(func('work/scripts/scr_generar_hackeo/scr_generar_hackeo.gml','tlc_botin'),c);
const tests=[];function test(n,f){f();tests.push(n);}
const modulos=(x,y,w,h,t)=>{dib.length=0;c.tlc_mueble_modular(x,y,w,h,t,c.tlc_mueble_base(t));return dib.filter(d=>d.s==='M').map(d=>d.f-c.tlc_mueble_base(t));};

test('Cada tipo modular tiene 16 modulos propios; los demas tipos siguen con su dibujo',()=>{
 const tipos=['mesa','mostrador','archivo','servidor','banco','consola','comedor','cocina','taquillas','banco_vest','estante','cajas','taller','cctv','camilla','capsula','reunion','sofa','planta','agua'];
 tipos.forEach((t,k)=>assert.equal(c.tlc_mueble_base(t),k*16,t));
 for(const t of ['cubiculo','monumento','escalera','vidrio'])assert.equal(c.tlc_mueble_base(t),-1,t);
});
test('9-slice sin deformar: esquinas, bordes y centro repetido en un bloque de 6 x 3',()=>{
 const f=modulos(0,0,96,48,'reunion');assert.equal(f.length,18,'una pieza de 16 px por baldosa');
 assert.deepEqual(f.slice(0,6),[0,1,1,1,1,2]);assert.deepEqual(f.slice(6,12),[3,4,4,4,4,5]);assert.deepEqual(f.slice(12),[6,7,7,7,7,8]);
 assert(dib.filter(d=>d.s==='M').every(d=>d.x%16===0&&d.y%16===0),'alineado a la rejilla');
});
test('Fila (1 de alto), columna (1 de ancho) y pieza suelta',()=>{
 assert.deepEqual(modulos(0,0,64,16,'archivo'),[9,10,10,11]);
 assert.deepEqual(modulos(0,0,16,144,'estante'),[12,13,13,13,13,13,13,13,14],'la estanteria de 1 x 9 ya no se aplasta');
 assert.deepEqual(modulos(0,0,16,16,'planta'),[15]);
});
test('Sombra y accesorios deterministas solo sobre la tapa (nunca en la cara frontal)',()=>{
 dib.length=0;c.tlc_mueble_modular(160,320,96,32,'mesa',c.tlc_mueble_base('mesa'));
 assert.equal(dib[0].t,'rect','la sombra va primero');
 const acc=dib.filter(d=>d.s==='A');assert(acc.length>0,'hay accesorios');assert(acc.every(a=>a.y<320+16),'solo en la fila de arriba (la de abajo es el frente)');
 const otra=JSON.stringify(acc);dib.length=0;c.tlc_mueble_modular(160,320,96,32,'mesa',c.tlc_mueble_base('mesa'));
 assert.equal(JSON.stringify(dib.filter(d=>d.s==='A')),otra,'mismo resultado en cada cuadro');
 dib.length=0;c.tlc_mueble_modular(0,0,64,16,'servidor',c.tlc_mueble_base('servidor'));assert.equal(dib.filter(d=>d.s==='A').length,0,'los racks no llevan accesorios');
});
test('Botin: "cajon:item:n" y "caja:item:n"; el contenido de los tutoriales no es botin',()=>{
 assert.deepEqual({...c.tlc_botin('caja:balas_magnum:6')},{item:'balas_magnum',n:6,caja:true});
 assert.deepEqual({...c.tlc_botin('cajon:cura:2')},{item:'cura',n:2,caja:false});
 assert.deepEqual({...c.tlc_botin('cajon:bateria')},{item:'bateria',n:1,caja:false});
 for(const t of ['linterna','cuchillo','llave_archivo'])assert.equal(c.tlc_botin(t),undefined);
});
test('Integracion: puertas con sprite por tipo, mascara provisional y tres estados; contenedores en todos los pisos',()=>{
 const est=fs.readFileSync('work/scripts/scr_tlc_estado/scr_tlc_estado.gml','utf8');
 assert(est.includes('mask_index = spr_puerta_h_mascara;')&&est.includes('spr_tlc_puerta_electronica')&&est.includes('image_index = abierta ? 2 : (bloqueada ? 0 : 1);'));
 // v1.1: la mascara de la puerta horizontal ocupa solo el hueco del muro (2 x 1 baldosas, filas 24-39 del sprite 32x56):
 // cerrada no invade el pasillo ni la sala de al lado.
 const masc=fs.readFileSync('work/sprites/spr_puerta_h_mascara/spr_puerta_h_mascara.yy','utf8');
 for(const [k,v] of [['bboxMode',2],['bbox_left',0],['bbox_right',31],['bbox_top',24],['bbox_bottom',39]])assert(new RegExp('"'+k+'": *'+v+',').test(masc),k);
 assert(!/image_alpha = abierta \? 0/.test(est),'la puerta abierta ya no desaparece');
 const datos=fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8');
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby','rm_sotano']){
  const bloque=datos.slice(datos.indexOf('case "'+r+'"'),datos.indexOf('case "',datos.indexOf('case "'+r+'"')+5));
  assert(/"caja:[a-z0-9_]+:\d+"/.test(bloque),r+': caja fuerte');
 }
 const caj=fs.readFileSync('work/objects/obj_cajon_llave/Create_0.gml','utf8');assert(caj.includes('mask_index = spr_archivador_alan'),'la caja fuerte conserva la colision del archivador');
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');
 for(const s of ['spr_tlc_mueble','spr_tlc_accesorio','spr_tlc_puerta_normal','spr_tlc_puerta_electronica','spr_tlc_puerta_llave','spr_tlc_caja_fuerte','scr_tlc_muebles_datos'])assert(yyp.includes(s),s);
});
test('0.79: objetos sueltos y decoracion de pared: indices generados, dibujo en su huella y capa de pared en todas las plantas',()=>{
 vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_objetos_datos/scr_tlc_objetos_datos.gml','utf8'),c);
 assert.equal(c.tlc_objeto_frame('silla_oficina'),0);assert(c.tlc_objeto_frame('expendedora_refresco')>0);assert.equal(c.tlc_objeto_frame('mesa'),-1);
 assert.equal(c.tlc_pared_frame('ventana_i'),0);assert(c.tlc_pared_frame('sangre_pared')>0);
 const mapa=fs.readFileSync('work/scripts/scr_tlc_mapa/scr_tlc_mapa.gml','utf8');
 assert(mapa.includes('draw_sprite(spr_tlc_objeto,_ob,_x,_y)')&&mapa.includes('draw_sprite(spr_tlc_pared,_pa[2],_pa[0],_pa[1])'));
 assert(mapa.indexOf('spr_tlc_pared')>mapa.indexOf('tlc_mapa_muro(_m[0],_m[1],_m[2],_m[3])'),'la pared se dibuja despues de los muros');
 const datos=fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8');
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby','rm_sotano']){const i=datos.indexOf('case "'+r+'"'),j=datos.indexOf('case "',i+5);assert(/pared:\[\[/.test(datos.slice(i,j)),r+': decoracion de pared');}
 const p5=datos.slice(datos.indexOf('case "rm_piso3"'),datos.indexOf('case "rm_piso3_segura"'));
 // v1.1: el P5 sigue el plano del usuario: logo de la plaza, jardineras, mesas de la terraza, juntas y banos.
 for(const t of ['logo_n','jardinera','mesa_redonda','inodoro','lavabo','barandilla','nucleo_2asc'])assert(p5.includes('"'+t+'"'),'P5: '+t);
});
test('0.80: objetos adaptados con volumen, coches, suelos y muros con textura',()=>{
 vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_ref_datos/scr_tlc_ref_datos.gml','utf8'),c);
 vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_texturas_datos/scr_tlc_texturas_datos.gml','utf8'),c);
 assert(c.tlc_ref_frame('ref_planta')>=0&&c.tlc_ref_frame('ref_contenedor_verde')>=0);assert.equal(c.tlc_ref_frame('mesa'),-1);assert(c.tlc_ref_autos()>=5);
 for(const t of ['pasillo','madera','marmol','asfalto','clinico'])assert(c.tlc_suelo_frame(t)>=0&&c.tlc_suelo_frame(t)%2===0,t);
 for(const f of ['tlc_mueble_alto','tlc_mueble_unidades','tlc_mueble_unidades_altura','tlc_mueble_unidades_draw'])
  vm.runInContext(func('work/scripts/scr_tlc_mapa/scr_tlc_mapa.gml',f),c);
 assert(c.tlc_mueble_alto([0,0,16,16,'ref_planta',true]));assert(c.tlc_mueble_alto([0,0,48,80,'auto',true]),'coche vertical');
 assert(!c.tlc_mueble_alto([0,0,80,48,'auto',true]),'el coche horizontal sigue con su dibujo');assert(!c.tlc_mueble_alto([0,0,48,32,'banco',true]),'sin unidades sigue modular');
 const mapa=fs.readFileSync('work/scripts/scr_tlc_mapa/scr_tlc_mapa.gml','utf8');
 assert(mapa.indexOf('tlc_mueble_alto_draw(_m)')>mapa.indexOf('spr_tlc_pared,_pa[2]'),'los objetos altos van despues de muros y pared');
 assert(mapa.includes('draw_sprite_part(spr_tlc_suelo')&&mapa.includes('draw_sprite_part(spr_tlc_muro'));
 const datos=fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8');
 // v1.1: los pisos de la torre van vacios a peticion del usuario (rehara la decoracion); el catalogo de objetos
 // adaptados sigue disponible (tlc_ref_frame, arriba) aunque casi no se use en los mapas.
 assert((datos.match(/"ref_[a-z_]+"/g)||[]).length>=1,'quedan objetos adaptados en uso');
});
test('0.81: muebles grandes rellenados con objetos adaptados (unidades), sin salirse de su huella',()=>{
 for(const t of ['mesa','archivo','estante','sofa','camilla','reunion','consola','taquillas','cajas','inodoro']){
  const u=c.tlc_ref_unidades(t);assert(u.length>0,t);
  for(const [f,w,h] of u)assert(f>=0&&w>=1&&h>=1,t);
 }
 assert.deepEqual(c.tlc_ref_unidades('banco'),[]);
 assert(c.tlc_mueble_alto([0,0,48,32,'mesa',true]),'una mesa 3x2 se dibuja con unidades');
 assert.equal(c.tlc_mueble_unidades_altura([0,0,16,16,'mesa',true]),0,'una mesa 1x1 no admite unidades de 2 de ancho');
 for(const m of [[64,32,96,32,'mesa',true],[160,96,48,48,'archivo',true],[32,32,80,16,'estante',true],[0,0,64,32,'reunion',true],[16,48,32,48,'camilla',true]]){
  dib.length=0;c.tlc_mueble_unidades_draw(m);const s=dib.filter(d=>d.s==='R');assert(s.length>0,m[4]);
  const bh=c.tlc_mueble_unidades_altura(m),u=c.tlc_ref_unidades(m[4]);let ancho=0;
  for(const d of s){const un=u.find(v=>v[0]===d.f);assert(un&&un[2]===bh,'unidad de la altura de fila '+m[4]);
   assert(d.x>=m[0]&&d.x+un[1]*16<=m[0]+m[2],'dentro en x '+m[4]);assert(d.y-un[2]*16>=m[1]&&d.y<=m[1]+m[3],'dentro en y '+m[4]);ancho+=un[1];}
  assert(ancho<=Math.floor(m[2]/16)*Math.floor(m[3]/16/bh),m[4]);
 }
 const datos=fs.readFileSync('work/scripts/scr_tlc_mapa_datos/scr_tlc_mapa_datos.gml','utf8');
 // v1.1: los pisos nuevos van vacios a peticion del usuario (rehara la decoracion); quedan los del sotano y la direccion.
 assert((new Set(datos.match(/"ref_[a-z0-9_]+"/g)||[])).size>=1,'el mapa usa objetos adaptados');
 assert(!/"(silla_oficina|papelera|lampara_pie|sillon_club|nevera_mini|cafetera|impresora)"/.test(datos),'los objetos de la 0.79 se sustituyeron por los adaptados');
 const p5=fs.readFileSync('tools/mapas/p5.py','utf8');
 const caj=[...p5.matchAll(/\('obj_cajon_llave', (\d+), (\d+), '(linterna|cuchillo|llave_archivo)'\)/g)].map(m=>+m[1]).sort((a,b)=>a-b);
 assert.equal(caj.length,3);assert(caj[1]-caj[0]>=24&&caj[2]-caj[1]>=24,'los cajones de Alan no se solapan (sprite de 24 px)');
});
console.log(JSON.stringify({passed:tests.length,type:'Muebles modulares, puertas y botin 0.78 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
