const fs=require('fs'),assert=require('assert');const c=require('./rig_harness.cjs')();
const weapons=['cuchillo','pistola','magnum','escopeta','mp5','ak'],outfits=['original','elegante','rpd'];const tests=[];
const actor={x:32,y:44,aim_flip:1,aim_angle:0,aim_facing:'right',facing:'down',walk_moving:true,walk_frame:0,sprite_index:'spr_alan_walk_down',image_alpha:.7};
const close=(a,b)=>assert(Math.abs(a-b)<1e-7,`${a} != ${b}`);function test(n,f){f();tests.push(n)}
test('All weapon grips stay exactly attached through 360 degrees and action states',()=>{
 for(const w of weapons)for(const state of ['idle','fire','reload','slash'])for(let angle=0;angle<360;angle+=5){
  actor.aim_angle=angle;actor.aim_facing=angle>=45&&angle<135?'up':angle>=135&&angle<225?'left':angle>=225&&angle<315?'down':'right';actor.aim_flip=Math.cos(angle*Math.PI/180)<0?-1:1;c.global.recarga=state==='reload'?10:0;c.global.trazo=state==='slash'?3:0;c.global.combate_fx={disparo:state==='fire'?3:0,cuchillo:state==='slash'};
  const p=c.tlc_armed_pose(actor,w),hand=c.tlc_armed_point(p.origin.x,p.origin.y,p.cfg.gx-4,p.cfg.gy-8,p.angle,p.cfg.scale,p.flip);
  close(hand.x,p.right.x);close(hand.y,p.right.y);
  for(const [s,h,bend]of [[p.ls,p.left,1],[p.rs,p.right,-1]]){
   assert(c.point_distance(s.x,s.y,h.x,h.y)<=12.001,`${w} ${state} ${angle}: arm reach`);
   const e=c.tlc_armed_elbow(s,h,bend);for(const v of [e.x,e.y])assert(Number.isFinite(v));assert(c.point_distance(s.x,s.y,e.x,e.y)<=6.001);assert(c.point_distance(h.x,h.y,e.x,e.y)<=6.001);
  }
 }
});
test('Shotgun, MP5 and AK support hand binds the actual foregrip',()=>{
 c.global.recarga=0;c.global.trazo=0;c.global.combate_fx={disparo:0,cuchillo:false};
 for(const w of ['escopeta','mp5','ak'])for(let a=0;a<360;a+=15){actor.aim_angle=a;const p=c.tlc_armed_pose(actor,w);const h=c.tlc_armed_point(p.origin.x,p.origin.y,p.cfg.sx-4,p.cfg.sy-8,p.angle,p.cfg.scale,p.flip);close(h.x,p.left.x);close(h.y,p.left.y);}
});
test('All 18 outfit and weapon combinations draw one weapon, one core and complete legs',()=>{
 for(const outfit of outfits)for(const w of weapons)for(const dir of ['down','left','right','up']){
  c.global.perfil.traje=outfit;c.global.super.arma=w;c.global.super[w]=true;actor.aim_facing=dir;actor.aim_angle={down:270,left:180,right:0,up:90}[dir];c.commands=[];c.alpha=.35;c.colour='#123456';
  assert(c.tlc_armed_draw(actor));assert.equal(c.commands.filter(v=>v.type==='part').length,0);
  const all=c.commands.filter(v=>v.type==='sprite');assert.equal(all.length,3);const sprites=all.filter(v=>!v.args[0].startsWith('spr_legs_'));assert.equal(sprites.length,2);assert.equal(sprites.filter(v=>v.args[0]==='spr_f2_'+w).length,1);assert(sprites.some(v=>v.args[0]===`spr_core_${outfit}_${dir}`));
  assert.equal(c.alpha,.35);assert.equal(c.colour,'#123456');
  if(dir==='up')assert(sprites[0].args[0].startsWith('spr_f2_'));else assert(sprites[1].args[0].startsWith('spr_f2_'));
 }
});
test('Aiming never replaces the movement direction or gait phase, including strafing and idle',()=>{
 c.global.super.arma='pistola';c.global.super.pistola=true;
 for(const outfit of outfits)for(const direction of ['up','down','left','right'])for(const moving of [false,true]){
  c.global.perfil.traje=outfit;Object.assign(actor,{facing:direction,aim_facing:'right',aim_flip:1,aim_angle:0,walk_frame:3,walk_moving:moving,sprite_index:'spr_alan_'+(moving?'walk_':'idle_')+direction});
  const before=JSON.stringify(actor);c.commands=[];c.tlc_armed_draw(actor);const part=c.commands.find(v=>v.type==='sprite'&&v.args[0].startsWith('spr_legs_'));
  assert.equal(part.args[0],`spr_legs_${outfit}_${moving?'walk':'idle'}_${direction}`);assert.equal(part.args[1],moving?3:0);assert.equal(JSON.stringify(actor),before);
 }
});
test('Hiding, death, unowned or unknown equipment returns to existing body drawing',()=>{
 c.global.oculto=true;assert(!c.tlc_armed_draw(actor));c.global.oculto=false;c.global.muerto=true;assert(!c.tlc_armed_draw(actor));c.global.muerto=false;c.global.super.arma='pistola';c.global.super.pistola=false;assert(!c.tlc_armed_draw(actor));c.global.super.arma='invalid';c.global.super.invalid=true;assert(!c.tlc_armed_draw(actor));
});
test('Head hysteresis is stable around a diagonal and mouse at actor does not snap it',()=>{
 actor.x=0;actor.y=0;actor.aim_facing='right';actor.aim_angle=0;
 for(const angle of [44,46,44,47,52]){c.mouse_x=c.lengthdir_x(100,angle);c.mouse_y=c.lengthdir_y(100,angle);c.tlc_aim_update(actor);assert.equal(actor.aim_facing,'right');}
 c.mouse_x=c.lengthdir_x(100,54);c.mouse_y=c.lengthdir_y(100,54);c.tlc_aim_update(actor);assert.equal(actor.aim_facing,'up');
 const before=actor.aim_angle;c.mouse_x=0;c.mouse_y=0;c.tlc_aim_update(actor);assert.equal(actor.aim_angle,before);
});
console.log(JSON.stringify({type:'Production GML pose and draw functions with simulated engine primitives; no GameMaker runtime',passed:tests.length,tests},null,2));
