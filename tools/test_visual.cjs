// Execute GML drawing functions with captured primitives. Not GameMaker rendering.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
let ops=[],color='#ffffff';const rooms=['rm_oficina_alan','rm_security','rm_pasillo','rm_escaleras','rm_infraestructura','rm_datos','rm_laboratorio','rm_recepcion','rm_parqueadero'];  // 0.65: rm_direccion ya es del mapa v2 (ver test_jefes)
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
for(const room of rooms){
 c.room=room;const data=JSON.parse(fs.readFileSync('work/rooms/'+room+'/'+room+'.yy','utf8'));
 const instances=data.layers.flatMap(l=>l.instances||[]),blocks=instances.filter(i=>i.objectId.name==='obj_tlc_bloque');
 test(room+': every furniture cell covers an existing solid block',()=>{for(const m of c.tlc_visual_muebles())for(let y=m[1];y<m[1]+m[3];y+=16)for(let x=m[0];x<m[0]+m[2];x+=16)assert(blocks.some(b=>b.x===x&&b.y===y),room+': '+x+','+y);});
 test(room+': deterministic backdrop under 1800 primitives',()=>{ops=[];c.tlc_visual_suelo();const first=JSON.stringify(ops);assert(ops.length<1800);ops=[];c.tlc_visual_suelo();assert.equal(JSON.stringify(ops),first);});
 for(const b of blocks)c.tlc_visual_pared(b.x,b.y);
 previews.push({room,ops:JSON.parse(JSON.stringify(ops))});
 test(room+': preserved campaign instances and their creation order',()=>{
  const old=JSON.parse(fs.readFileSync('docs/baseline_campaign.json','utf8'))[room];
  const filter=d=>d.layers.flatMap(l=>l.instances||[]).filter(i=>!['obj_sector_ambiente','obj_oficina_ambiente','obj_tlc_bloque','obj_tlc_obstaculo'].includes(i.objectId.name));
  assert.deepEqual(filter(data),filter(old));
  const oldNames=new Set(filter(old).map(i=>i.name));assert.deepEqual(data.instanceCreationOrder.filter(i=>oldNames.has(i.name)),old.instanceCreationOrder.filter(i=>oldNames.has(i.name)));
 });
 test(room+': exactly one floor artist below collision layer',()=>{
  const layers=data.layers.filter(l=>(l.instances||[]).some(i=>['obj_sector_ambiente','obj_oficina_ambiente'].includes(i.objectId.name)));
  assert.equal(layers.length,1);assert.equal(layers[0].depth,50);
 });
}
const items=['cura','botiquin','bateria','mapa','linterna','llave_parqueadero','tarjeta_p3','pase_recepcion','fusible_p2','balas','cartuchos','balas_mp5','balas_magnum','balas_ak','cuchillo','pistola','escopeta','mp5','magnum','ak'];
test('All 20 equipment/item icons draw finite primitives and restore tint',()=>{for(const item of items){ops=[];c.tlc_visual_item(32,32,item);assert(ops.length>2);assert.equal(color,'#ffffff');for(const op of ops)for(const [k,v]of Object.entries(op))if(typeof v==='number')assert(Number.isFinite(v),item+': '+k);}});
test('Art scripts do not consume gameplay randomness',()=>{for(const path of ['work/scripts/scr_tlc_visual/scr_tlc_visual.gml','work/objects/obj_tlc_elemento/Draw_0.gml'])assert(!/\b(?:random|irandom|random_range|choose)\s*\(/.test(fs.readFileSync(path,'utf8')));});
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(previews));
console.log(JSON.stringify({type:'Captured native drawing functions and scene identity comparison, not engine',passed:tests.length,tests},null,2));
