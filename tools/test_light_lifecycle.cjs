const fs=require('fs'),vm=require('vm'),assert=require('assert');
const root='work/objects/obj_tlc_luz/';const create=fs.readFileSync(root+'Create_0.gml','utf8').replace(/\bexit;/g,'return;');const cleanup=fs.readFileSync(root+'CleanUp_0.gml','utf8');
function context(count){const live=new Set(),freed=[];const c={obj_tlc_luz:1,instance_number:()=>count,variable_instance_exists:(o,k)=>Object.hasOwn(o,k),surface_exists:v=>live.has(v),surface_free:v=>{assert(live.has(v));live.delete(v);freed.push(v);},destroyed:false};c.id=c;vm.createContext(c);vm.runInContext('function clean(){'+cleanup+'}\nfunction create(){'+create+'}',c);c.instance_destroy=()=>{c.destroyed=true;c.clean();};return {c,live,freed};}
const tests=[];function test(n,f){f();tests.push(n);}
test('Duplicate destroys itself during Create and immediately cleans up safely',()=>{const {c,freed}=context(2);c.create();assert(c.destroyed);assert.equal(c.sombra,-1);assert.equal(freed.length,0);});
test('Normal creation initializes the surface handle and remains persistent',()=>{const {c}=context(1);c.create();assert(!c.destroyed);assert(c.persistent);assert.equal(c.sombra,-1);});
test('Cleanup before initialization does not read an unset variable',()=>{const {c}=context(1);c.clean();assert(!Object.hasOwn(c,'sombra'));});
test('Cleanup releases a live surface once and clears the handle',()=>{const {c,live,freed}=context(1);c.create();c.sombra=42;live.add(42);c.clean();c.clean();assert.deepEqual(freed,[42]);assert.equal(c.sombra,-1);});
test('Cleanup accepts a surface already lost by the graphics device',()=>{const {c,freed}=context(1);c.create();c.sombra=91;c.clean();assert.equal(freed.length,0);assert.equal(c.sombra,-1);});
console.log(JSON.stringify({type:'Actual Create and Clean Up GML with immediate destruction simulation; not GameMaker',passed:tests.length,tests},null,2));
