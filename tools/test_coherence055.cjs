const assert=require('assert'),c=require('./rig_harness.cjs')();let checks=0;
const a={x:32,y:46,aim_flip:1,aim_angle:0,aim_facing:'right',facing:'right',walk_phase:0,walk_frame:0,walk_moving:false,image_alpha:1};
const near=(x,y)=>assert(Math.abs(x-y)<1e-6);
for(const outfit of ['original','elegante','rpd'])for(const dir of ['down','left','right','up'])for(const moving of [false,true])for(let frame=0;frame<4;frame++){
 Object.assign(a,{aim_facing:dir,facing:dir,walk_frame:frame,walk_phase:frame,walk_moving:moving,aim_angle:{down:270,left:180,right:0,up:90}[dir]});
 c.global.perfil.traje=outfit;c.commands=[];c.tlc_unarmed_draw(a.x,a.y,dir,frame,moving,outfit,1,1);
 const unarmed=c.commands.filter(v=>v.type==='sprite').map(v=>v.args);
 for(const w of ['cuchillo','pistola','magnum','escopeta','mp5','ak']){
  c.global.super.arma=w;c.global.super[w]=true;c.commands=[];c.tlc_armed_draw(a);
  const body=c.commands.filter(v=>v.type==='sprite'&&!v.args[0].startsWith('spr_f2_')).map(v=>v.args);
  assert.deepEqual(body,unarmed,'equipping must not change core, legs, scale or ground');checks++;
 }
}
for(const w of ['pistola','magnum','escopeta','mp5','ak']){
 c.global.super.arma=w;const duration=c.tlc_arma_config(w).recarga;
 for(const dir of ['down','left','right','up']){
  a.aim_facing=dir;a.aim_angle={down:270,left:180,right:0,up:90}[dir];a.aim_flip=dir==='left'?-1:1;
  c.global.recarga=0;const idle=c.tlc_armed_pose(a,w);
  c.global.recarga=duration;const first=c.tlc_armed_pose(a,w);near(first.angle,idle.angle);near(first.right.x,idle.right.x);near(first.right.y,idle.right.y);
  let prev=first;
  for(let t=duration-1;t>=0;t--){c.global.recarga=t;const pose=c.tlc_armed_pose(a,w);assert(c.point_distance(prev.right.x,prev.right.y,pose.right.x,pose.right.y)<3);assert(c.point_distance(prev.left.x,prev.left.y,pose.left.x,pose.left.y)<3);prev=pose;checks++;}
 }
}
c.global.recarga=0;
for(const dir of ['down','left','right','up'])for(const w of ['cuchillo','pistola','magnum','escopeta','mp5','ak']){
 const centre={down:270,left:180,right:0,up:90}[dir];a.aim_facing=dir;let shoulders;
 for(let offset=-53;offset<=53;offset++){
 a.aim_angle=(centre+offset+360)%360;a.aim_flip=Math.cos(a.aim_angle*Math.PI/180)<0?-1:1;c.global.super.arma=w;
 const p=c.tlc_armed_pose(a,w),pair=JSON.stringify([p.ls,p.rs]);if(shoulders)assert.equal(pair,shoulders);shoulders=pair;
 for(const [s,h] of [[p.ls,p.left],[p.rs,p.right]])assert(c.point_distance(s.x,s.y,h.x,h.y)<=10.501);
 const tip=c.tlc_armed_tip(a);assert(Number.isFinite(tip.x)&&Number.isFinite(tip.y));checks++;
 }
}
console.log(JSON.stringify({passed:checks,checks:'Same skeleton across all equips, fixed anatomical shoulders within view sectors, full reload start/end and every timer step, bounded arm reach and finite muzzle positions. Simulated GML, not engine rendering.'}));
