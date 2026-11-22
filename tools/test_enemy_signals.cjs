const fs=require('fs'),vm=require('vm'),assert=require('assert');
let rects=[],lines=[],color;
const c={vida:10,x:100,y:100,golpe:24,aturdido:0,sentido:'normal',c_white:1,c_red:2,
make_color_rgb:()=>3,clamp:(v,a,b)=>Math.max(a,Math.min(b,v)),
draw_self:()=>{},draw_set_color:v=>color=v,draw_rectangle:(...a)=>rects.push(a),
draw_line:(...a)=>lines.push(a),draw_ellipse:()=>{}};
c.draw_sprite_ext=()=>{};c.spr_f2_sangre_charco=4;c.id=1;c.tlc_f2_enemy_draw=()=>{};vm.createContext(c);
vm.runInContext('function draw(){'+fs.readFileSync('work/objects/obj_infectado/Draw_0.gml','utf8').replace(/\bexit;/g,'return;')+'}',c);
const tests=[];function test(n,f){rects=[];lines=[];f();tests.push(n);}
// v1.1: ya no hay barras ni iconos sobre la cabeza: el ataque se anuncia con el cuerpo (tlc_f2_enemy_draw).
let dibujado=0;c.tlc_f2_enemy_draw=()=>dibujado++;
test('Preparando un ataque: sin barra sobre la cabeza, solo el cuerpo',()=>{c.golpe=12;c.draw();assert.equal(rects.length,0);assert.equal(lines.length,0);assert.equal(dibujado,1);assert.equal(c.golpe,12);});
test('Aturdido o de cualquier tipo: sin iconos',()=>{c.golpe=0;for(const s of ['luz','oido','normal']){c.sentido=s;c.aturdido=8;c.draw();}assert.equal(rects.length,0);assert.equal(lines.length,0);assert.equal(c.aturdido,8);});
test('Los vencidos solo dejan el charco',()=>{c.vida=0;c.golpe=12;dibujado=0;c.draw();assert.equal(rects.length,0);assert.equal(dibujado,0);});
console.log(JSON.stringify({type:'Draw primitives with mocked APIs, not engine rendering',passed:tests.length,tests},null,2));
