const assert=require('assert'),c=require('./rig_harness.cjs')();
// GameMaker asset indices are numeric; string names do not satisfy GML >= 0 checks in JS.
const fs=require('fs'),ids=new Map();
c.asset_get_index=n=>{if(!fs.existsSync(`work/sprites/${n}/${n}.yy`))return -1;if(!ids.has(n))ids.set(n,ids.size+100);return ids.get(n);};
c.obj_director=2;c.obj_leo_jefe=3;
require('./f2_harness.cjs')(c,['tlc_f2_enemy_draw']);
c.spr_mutante_idle_down=c.asset_get_index('spr_mutante_idle_down');let count=0;
for(const [id,prefix]of [[1,'infectado'],[2,'director'],[3,'mutante']])for(const [dir,angle]of [['down',270],['left',180],['right',0],['up',90]])for(const moving of [false,true])for(let frame=0;frame<4;frame++){
 c.commands=[];c.tlc_f2_enemy_draw({object_index:id,mirada:angle,walk_moving:moving,walk_frame:frame,x:32,y:46});
 if(prefix==='mutante'&&dir==='down'&&moving&&frame>0){assert.equal(c.commands.length,4);assert(c.commands.every(v=>v.type==='part'));assert.equal(c.commands[3].args[8],frame===2?-1:1);count++;continue;}
 assert.equal(c.commands.length,1);const a=c.commands[0].args;assert.equal(a[0],c.asset_get_index(`spr_${prefix}_${moving?'':'idle_'}${dir}`));assert.equal(a[1],moving?frame:0);count++;
}
for(const outfit of ['original','elegante','rpd'])for(const dir of ['down','left','right','up'])for(const moving of [false,true]){
 c.commands=[];c.tlc_unarmed_draw(32,46,dir,2,moving,outfit,1,1);
 const prefix=outfit==='original'?(moving?'alan_walk':'alan_idle'):outfit+(moving?'':'_idle');
 assert.equal(c.commands[0].args[0],c.asset_get_index(`spr_legs_${outfit}_${moving?'walk':'idle'}_${dir}`));assert(c.commands.some(v=>v.type==='sprite'&&v.args[0]===c.asset_get_index(`spr_core_${outfit}_${dir}`)));count++;
}
console.log(JSON.stringify({passed:count,checks:'Actual enemy and unarmed draw functions select the approved replacement resources in all directions and movement states; simulated engine'}));
