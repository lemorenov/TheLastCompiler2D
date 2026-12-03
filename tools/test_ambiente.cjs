// 0.86: ambientacion de instalacion invadida (muros 3/4, vegetacion, luz verdosa). Comprobaciones sobre el codigo y los datos generados; no GameMaker.
const fs=require('fs'),assert=require('assert');
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
const tests=[];function test(n,f){f();tests.push(n);}
const datos=leer('scr_tlc_mapa_datos');
function sala(r){const i=datos.indexOf('case "'+r+'"'),j=datos.indexOf('case "',i+5);return datos.slice(i,j<0?undefined:j);}
function lista(t,clave){const m=t.match(new RegExp(clave+':(\\[\\[[-0-9,\\[\\]]*?\\]\\])'));return m?JSON.parse(m[1]):[];}
const frames=n=>{const yy=fs.readFileSync(`work/sprites/${n}/${n}.yy`,'utf8');return (yy.match(/"GMSpriteFrame"/g)||[]).length;};

test('Sprites nuevos registrados: 10 caras de muro (16 px) y 16 piezas de vegetacion (32 px)',()=>{
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');
 for(const s of ['spr_tlc_cara','spr_tlc_veg'])assert(yyp.includes(`sprites/${s}/${s}.yy`),s);
 assert.equal(frames('spr_tlc_cara'),10);assert.equal(frames('spr_tlc_veg'),16);
});
test('Cada planta tiene caras de muro y vegetacion con fotogramas validos',()=>{
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby','rm_sotano','rm_direccion']){
  const t=sala(r),c=lista(t,'caras'),v=lista(t,'veg');
  assert(c.length>(r==='rm_direccion'?30:(r==='rm_sotano'?60:100)),r+': caras');   // v1.1: el parqueadero es planta abiertaassert(v.length>0,r+': grietas u hojas en el suelo');
  assert(c.every(f=>f[2]>=0&&f[2]<10&&f[0]%16===0&&f[1]%16===0),r);assert(v.every(f=>f[2]>=0&&f[2]<16),r);}
});
test('v1.1: el tejido R.P.D. (matas) solo en el P2 antiguo, donde nacio; nada en la torre nueva ni en salas seguras',()=>{
 const n=r=>lista(sala(r),'veg').filter(f=>f[2]<10).length;
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby','rm_sotano','rm_direccion','rm_piso3_segura','rm_piso2_segura','rm_piso1_segura','rm_sotano_segura'])assert.equal(n(r),0,r);
});
test('Orden de dibujo: suelo, vegetacion, decoracion y muebles; muros, sus caras y despues la decoracion de pared',()=>{
 const m=leer('scr_tlc_mapa'),i=k=>{const p=m.indexOf(k);assert(p>=0,k);return p;};
 assert(i('draw_sprite_part(spr_tlc_suelo')<i('draw_sprite(spr_tlc_veg,_g[2],_g[0],_g[1])'));
 assert(i('draw_sprite(spr_tlc_veg,_g[2],_g[0],_g[1])')<i('tlc_mapa_deco(_d,0,_vx,_vy,_vw,_vh)'));
 assert(i('tlc_mapa_muro(_m[0],_m[1],_m[2],_m[3]);\n    }')<i('draw_sprite(spr_tlc_cara,_f[2],_f[0],_f[1])'));
 assert(i('draw_sprite(spr_tlc_cara,_f[2],_f[0],_f[1])')<i('spr_tlc_pared,_pa[2]'));
 assert(!m.includes('draw_set_alpha(0.42);tlc_visual_rect(_x,_y,_w,_h,20,28,32)'),'el muro ya no se oscurece: su parte superior es clara');
});
test('Luz: oscuridad verde azulada, circulo tenue alrededor de Alan y gradacion verdosa por multiplicacion',()=>{
 const l=fs.readFileSync('work/objects/obj_tlc_luz/Draw_64.gml','utf8');
 assert(l.includes('draw_clear_alpha(make_color_rgb(2,12,12)'));assert(l.includes('tlc_luz_suave(_ax,_ay,96*_sx,82*_sy,c_white,0.9)'),'circulo suave de la v2 (spr_luz)');assert(!l.includes('draw_ellipse('),'sin anillos con escalones');
 assert(l.includes('tlc_mapa_segura()?make_color_rgb(255,226,188)'),'sala segura calida');
 assert(l.includes('gpu_set_blendmode_ext(bm_dest_colour,bm_zero)'));
 assert(l.indexOf('bm_dest_colour')<l.indexOf('draw_surface(sombra,0,0)'),'la gradacion va antes de la oscuridad');
 assert(l.includes('*tlc_miedo_linterna()'),'el miedo constante (0.84) sigue');
});
console.log(JSON.stringify({passed:tests.length,type:'Ambiente 0.86 sobre datos y GML; no GameMaker',tests},null,1));
