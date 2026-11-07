const assert=require('assert'),c=require('./rig_harness.cjs')();
let total=0;
for(const outfit of ['original','elegante','rpd'])for(const dir of ['down','left','right','up'])for(const scale of [1,1.4]){
 let resting;
 for(const phase of [0,1,2,3,3.9]){
 c.commands=[];c.alpha=.4;c.colour='#334455';assert(c.tlc_unarmed_draw(32,46,dir,phase,false,outfit,1,scale));
 const result=JSON.stringify(c.commands);if(resting)assert.equal(result,resting);resting=result;
 assert.equal(c.alpha,.4);assert.equal(c.colour,'#334455');total++;
 }
 const poses=[];
 for(let phase=0;phase<4;phase++){
 c.commands=[];assert(c.tlc_unarmed_draw(32,46,dir,phase,true,outfit,1,scale));poses.push(JSON.stringify(c.commands));
 for(const cmd of c.commands)for(const v of cmd.args)if(typeof v==='number')assert(Number.isFinite(v));
 assert.equal(c.commands[0].args[1],phase);total++;
 }
 assert(new Set(poses).size===4);
}
const a={x:0,y:0,aim_angle:85,aim_facing:'up',aim_flip:1};
for(const angle of [89,91,88,94]){c.mouse_x=c.lengthdir_x(100,angle);c.mouse_y=c.lengthdir_y(100,angle);c.tlc_aim_update(a);assert.equal(a.aim_flip,1);}
c.mouse_x=c.lengthdir_x(100,105);c.mouse_y=c.lengthdir_y(100,105);c.tlc_aim_update(a);assert.equal(a.aim_flip,-1);
console.log(JSON.stringify({passed:total+1,checks:'Idle independent of previous phase, finite walking draws at both scales, vertical aim stability; simulated GML'}));
