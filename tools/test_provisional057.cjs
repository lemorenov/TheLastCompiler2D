const assert=require('assert'),fs=require('fs');const c=require('./rig_harness.cjs')();
Object.assign(c,{mouse_x:200,mouse_y:100,obj_leo_jefe:101,obj_director:102,obj_infectado:100,choose:(...a)=>a[0],current_time:0,sin:Math.sin,round:Math.round});
// 0.70: esta prueba cubre los sprites clasicos (Extras > V); Alan v2 tiene su propia prueba (test_alan2.cjs).
c.global.perfil=Object.assign(c.global.perfil||{traje:'original'},{alan_v2:false});
require('./f2_harness.cjs')(c,['tlc_f2_alan_draw','tlc_f2_enemy_draw','tlc_f2_weapon']);
let cases=0;
for(const outfit of ['original','elegante','rpd'])for(const direction of ['down','up','left','right'])for(const moving of [false,true])for(let phase=0;phase<4;phase++){
 c.commands=[];assert(c.tlc_unarmed_draw(160,180,direction,phase,moving,outfit,1,1));assert.equal(c.commands.length,1);
 const d=c.commands[0];assert.equal(d.type,'sprite');assert.equal(d.args[0],'spr_'+(outfit==='original'?(moving?'alan_walk':'alan_idle'):outfit)+'_'+direction);assert.equal(d.args[1],moving?phase:(outfit==='original'?0:1));cases++;
}
for(const obj of [100,101,102])for(const angle of [0,90,180,270])for(const moving of [false,true]){
 c.commands=[];c.tlc_f2_enemy_draw({object_index:obj,mirada:angle,walk_moving:moving,walk_frame:2,x:100,y:100});assert.equal(c.commands.length,1);assert.equal(c.commands[0].type,'sprite');assert.equal(c.commands[0].args[1],moving?2:1);cases++;
}
const a={x:160,y:180,facing:'down',walk_phase:2,walk_moving:true,image_alpha:1};
for(const weapon of ['cuchillo','pistola','escopeta','mp5','magnum','ak']){
 c.global.super.arma=weapon;c.global.super[weapon]=true;c.commands=[];c.tlc_f2_alan_draw(a);assert.equal(c.commands.length,2);assert(c.commands.every(d=>d.type==='sprite'));
 for(const recarga of [0,15])for(const trazo of [0,2])for(const mx of [20,300]){
  c.mouse_x=mx;c.global.recarga=recarga;c.global.trazo=trazo;const tip=c.tlc_armed_tip(a);assert(Number.isFinite(tip.x)&&Number.isFinite(tip.y));cases++;
 }
}
const options=fs.readFileSync('work/options/main/options_main.yy','utf8');assert(options.includes('"option_remove_unused_assets":false'));
console.log(JSON.stringify({passed:cases,scope:'Full-frame draw selection, no limbs or mutant slicing, weapon effects finite; simulated APIs, not GameMaker'}));
