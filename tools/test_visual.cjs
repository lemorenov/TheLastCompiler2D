// Execute GML drawing functions with captured primitives. Not GameMaker rendering.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
let ops=[],color='#ffffff';// v1.1: las rooms antiguas se quitaron; todas las salas jugables son del mapa v2.
const rooms=['rm_piso3','rm_piso3_segura','rm_piso2','rm_piso2_segura','rm_piso1','rm_piso1_segura','rm_lobby','rm_sotano','rm_sotano_segura','rm_direccion'];
const c={room:rooms[0],array_length:a=>a.length,floor:Math.floor,string:String,
 lengthdir_x:(r,a)=>r*Math.cos(a*Math.PI/180),lengthdir_y:(r,a)=>-r*Math.sin(a*Math.PI/180),
 c_white:'#ffffff',c_silver:'#c0c0c0',draw_set_alpha:()=>{},draw_set_halign:()=>{},draw_set_valign:()=>{},fa_left:0,fa_top:0,
 make_color_rgb:(r,g,b)=>'#'+[r,g,b].map(x=>Math.round(x).toString(16).padStart(2,'0')).join(''),draw_set_color:v=>color=v,
 draw_rectangle:(x,y,x2,y2,outline)=>ops.push({type:'rect',x,y,x2,y2,outline,color}),
 draw_line:(x,y,x2,y2)=>ops.push({type:'line',x,y,x2,y2,color}),draw_point:(x,y)=>ops.push({type:'point',x,y,color}),
 draw_text_transformed:(x,y,text,sx,sy)=>ops.push({type:'text',x,y,text,sx,sy,color}),
 draw_circle:(x,y,r,outline)=>ops.push({type:'circle',x,y,r,outline,color}),draw_triangle:(x,y,x2,y2,x3,y3,outline)=>ops.push({type:'triangle',x,y,x2,y2,x3,y3,outline,color})};
for(const r of JSON.parse(fs.readFileSync('docs/fase2_manifest.json','utf8')).allrooms)c[r]=r;
for(const n of ['mesa','archivo','servidor','banco'])c['spr_f2_mueble_'+n]=n;
c.draw_sprite_stretched_ext=(spr,frame,x,y,w,h)=>ops.push({type:'sprite',spr,x,y,w,h});
for(const n of ['comedor','cocina','taquillas','banco_vest','estante','cajas','taller','cctv','camilla','capsula','reunion','sofa','planta','agua','cadaver','rejilla'])c['spr_f2_'+n]=n;c.min=Math.min;
c.room_get_name=r=>r;c.tlc_f2_blood=()=>{};
vm.createContext(c);require('./mapa_mocks.cjs')(c);require('./f2_harness.cjs')(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_visual/scr_tlc_visual.gml','utf8').replace(/\bmod\b/g,'%'),c);
const tests=[],previews=[];function test(n,f){f();tests.push(n);}
let dibujos=0;c.tlc_mapa_draw=()=>{dibujos++;return true;};
test('tlc_visual_suelo delega en el mapa v2 (sin dibujo de las rooms antiguas)',()=>{ops=[];c.tlc_visual_suelo();assert.equal(dibujos,1);assert.equal(ops.length,0);});
test('tlc_visual_pared dibuja un bloque de 16 px',()=>{ops=[];c.tlc_visual_pared(32,48);assert(ops.length>=3);assert(ops.every(o=>o.x>=32&&o.x<=48));});
{let k=1;for(const key of Object.keys(c))if(key.startsWith('spr_f2_'))c[key]=k++;}   // indices de sprite numericos
test('tlc_visual_mueble usa el sprite de cada tipo y dibuja algo para los demas',()=>{for(const n of ['mesa','archivo','servidor','banco','estante','camilla','cctv']){ops=[];c.tlc_visual_mueble([16,16,32,32,n]);assert(ops.some(o=>o.type==='sprite'),n);}ops=[];c.tlc_visual_mueble([16,16,32,32,'otro']);assert(ops.length>3);});
const leer=r=>JSON.parse(fs.readFileSync('work/rooms/'+r+'/'+r+'.yy','utf8').replace(/,(\s*[}\]])/g,'$1'));
for(const room of rooms){
 const data=leer(room);
 test(room+': exactly one floor artist (obj_sector_ambiente), behind the instances and in front of the background',()=>{
  const layers=data.layers.filter(l=>(l.instances||[]).some(i=>['obj_sector_ambiente','obj_oficina_ambiente'].includes(i.objectId.name)));
  assert.equal(layers.length,1);assert.equal(layers[0].depth,50);
  const fondo=data.layers.find(l=>l.name==='Background');assert(fondo.depth>layers[0].depth);
 });
}
const items=['cura','botiquin','bateria','mapa','linterna','llave_parqueadero','tarjeta_p3','pase_recepcion','fusible_p2','balas','cartuchos','balas_mp5','balas_magnum','balas_ak','cuchillo','pistola','escopeta','mp5','magnum','ak'];
test('All 20 equipment/item icons draw finite primitives and restore tint',()=>{for(const item of items){ops=[];c.tlc_visual_item(32,32,item);assert(ops.length>2);assert.equal(color,'#ffffff');for(const op of ops)for(const [k,v]of Object.entries(op))if(typeof v==='number')assert(Number.isFinite(v),item+': '+k);}});
test('Art scripts do not consume gameplay randomness',()=>{for(const path of ['work/scripts/scr_tlc_visual/scr_tlc_visual.gml','work/objects/obj_tlc_elemento/Draw_0.gml'])assert(!/\b(?:random|irandom|random_range|choose)\s*\(/.test(fs.readFileSync(path,'utf8')));});
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(previews));
console.log(JSON.stringify({type:'Captured native drawing functions and scene identity comparison, not engine',passed:tests.length,tests},null,2));
