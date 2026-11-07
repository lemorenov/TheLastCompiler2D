// Execute the production GML helpers/events with simulated GameMaker primitives.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const c={point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),floor:Math.floor};
vm.createContext(c);require('./f2_harness.cjs')(c,['tlc_walk_advance','tlc_walk_step']);
const passed=[];function test(n,f){f();passed.push(n)}
function actor(){return {x:0,y:0,xprevious:0,yprevious:0,walk_phase:1,walk_frame:1,image_speed:1};}
function move(a,dx,dy,stride=48,active=true){a.xprevious=a.x;a.yprevious=a.y;a.x+=dx;a.y+=dy;c.tlc_walk_step(a,stride,active);}
const close=(a,b)=>assert(Math.abs(a-b)<1e-8,`${a} != ${b}`);
test('Equal distance has equal phase at different speeds and step partitions',()=>{
 const a=actor(),b=actor();for(let i=0;i<12;i++)move(a,2.5,0);for(let i=0;i<24;i++)move(b,1.25,0);close(a.walk_phase,b.walk_phase);
});
test('Normalized diagonal matches straight-line gait',()=>{
 const a=actor(),b=actor();for(let i=0;i<15;i++){move(a,2.5,0);move(b,2.5/Math.SQRT2,2.5/Math.SQRT2);}close(a.walk_phase,b.walk_phase);
});
test('Turning never restarts gait',()=>{
 const a=actor();move(a,2.5,0);const before=a.walk_phase;move(a,0,-2.5);close(a.walk_phase,before+2.5*4/48);
});
test('Collision stops feet; resume retains the other foot phase',()=>{
 const a=actor();move(a,15,0);const p=a.walk_phase;for(let i=0;i<90;i++)move(a,0,0);
 close(a.walk_phase,p);assert(!a.walk_moving);assert.equal(a.walk_frame,1);move(a,1,0);close(a.walk_phase,p+1/12);
});
test('Pause, stun or death does not advance phase even if actor is repositioned',()=>{
 const a=actor();move(a,5,0,48,false);assert.equal(a.walk_phase,1);assert.equal(a.image_speed,0);assert(!a.walk_moving);
});
test('Room transition or teleport is not a giant walking step',()=>{
 const a=actor();move(a,300,200);assert.equal(a.walk_phase,1);assert(!a.walk_moving);
});
test('Every loop stays inside four valid frames over long play',()=>{
 for(const stride of [32,48,64,67.2]){const a=actor();for(let i=0;i<10000;i++){move(a,.85,.13,stride);assert(a.walk_phase>=0&&a.walk_phase<4);assert(a.walk_frame>=0&&a.walk_frame<4);assert.equal(a.image_speed,0);}}
});
test('Small wall-slide displacement advances less than free movement',()=>{
 const a=actor(),b=actor();move(a,2.5,0);move(b,.3,0);assert(b.walk_phase<a.walk_phase);
});
test('Director dash holds one readable pose and End Step is inherited by both bosses',()=>{
 Object.assign(c,{id:null,object_index:2,obj_director:2,obj_leo_jefe:3,fase_director:'rafaga',vida:10,image_speed:1,x:8,y:0,tlc_simulacion:()=>true});
 Object.assign(c,actor());c.x=8;c.id=c;vm.runInContext(fs.readFileSync('work/objects/obj_infectado/Step_2.gml','utf8'),c);assert.equal(c.id.walk_frame,0);
 for(const obj of ['obj_director','obj_leo_jefe']){const d=JSON.parse(fs.readFileSync(`work/objects/${obj}/${obj}.yy`));assert.equal(d.parentObjectId.name,'obj_infectado');assert(!d.eventList.some(e=>e.eventType===3&&e.eventNum===2));}
});
// Full-frame rendering is now exercised by test_provisional057.cjs.
console.log(JSON.stringify({type:'Production GML helpers and inherited event model; not GameMaker execution',passed:passed.length,tests:passed},null,2));
