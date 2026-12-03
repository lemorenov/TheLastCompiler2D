// 0.84: miedo constante (scr_tlc_miedo). GML real con primitivas simuladas; no GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let sonidos=[],dib=[],azar=0.5,paredes=false,libre=true,etapa=0;
const alan={x:500,y:500},enemigos=[];
const c={global:{},noone:-4,obj_alan:'A',obj_infectado:'I',obj_pared:'P',room_width:2048,room_height:928,mouse_x:700,mouse_y:492,current_time:0,c_white:1,
 instance_find:(o,i)=>o==='A'?alan:enemigos[i],instance_exists:v=>!!v,instance_number:o=>o==='I'?enemigos.length:0,
 point_distance:(a,b,x,y)=>Math.hypot(x-a,y-b),point_direction:(a,b,x,y)=>(Math.atan2(-(y-b),x-a)*180/Math.PI+360)%360,
 lengthdir_x:(l,d)=>l*Math.cos(d*Math.PI/180),lengthdir_y:(l,d)=>-l*Math.sin(d*Math.PI/180),angle_difference:(a,b)=>((a-b+540)%360)-180,
 collision_point:()=>paredes?1:-4,tlc_linea_libre:()=>libre,
 irandom_range:(a,b)=>Math.round(a+(b-a)*azar),irandom:n=>Math.min(n,Math.floor((n+1)*azar)),random:n=>n*azar,choose:(...a)=>a[Math.min(a.length-1,Math.floor(a.length*azar))],
 round:Math.round,min:Math.min,max:Math.max,abs:Math.abs,clamp:(v,a,b)=>Math.min(Math.max(v,a),b),lerp:(a,b,t)=>a+(b-a)*t,sin:Math.sin,
 array_length:a=>a.length,array_push:(a,v)=>a.push(v),array_delete:(a,i,n)=>a.splice(i,n),is_struct:v=>v!==null&&typeof v==='object'&&!Array.isArray(v),
 is_undefined:v=>v===undefined,variable_global_exists:k=>Object.hasOwn(c.global,k),variable_struct_exists:(s,k)=>Object.hasOwn(s,k),
 make_color_rgb:(r,g,b)=>[r,g,b],draw_set_alpha:()=>{},draw_set_color:()=>{},draw_ellipse:(...a)=>dib.push(['elipse',...a]),
 draw_rectangle:(...a)=>dib.push(['rect',...a]),draw_line:(...a)=>dib.push(['linea',...a]),
 tlc_sonido_vol:(s,v)=>sonidos.push([s,v]),tlc_mapa_activo:()=>true,tlc_mapa_segura:()=>false,tlc_jefe_activo:()=>undefined,tlc_seguro:()=>false,tlc_etapa:()=>etapa};
vm.createContext(c);
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
vm.runInContext(leer('scr_tlc_miedo').replace(/\bmod\b/g,'%').replace(/\bdiv\b/g,'/'),c,{filename:'scr_tlc_miedo'});
function estado(extra={}){Object.assign(c.global,{menu:'juego',pausa:false,muerto:false,cambio_room:false,panel:'',ui_owner:-4,popup_objeto_activo:false,oculto:false,
 mapa_actual:{oscuridad:0.7,segura:false},super:{vida:100,maxima:100,linterna:true,luz:true}},extra);delete c.global.miedo;c.tlc_miedo_init();return c.global.miedo;}
const tests=[];function test(n,f){f();tests.push(n);}

test('Sin sustos en salas seguras, menus, pausa, paneles, hackeos, cambios de room ni con un jefe en pie',()=>{
 estado();assert(c.tlc_miedo_activo());
 for(const [k,v] of [['pausa',true],['muerto',true],['cambio_room',true],['panel','nota'],['ui_owner',7],['menu','titulo'],['popup_objeto_activo',true]]){
  estado({[k]:v});assert(!c.tlc_miedo_activo(),k);}
 estado();c.tlc_mapa_segura=()=>true;assert(!c.tlc_miedo_activo(),'sala segura');c.tlc_mapa_segura=()=>false;
 c.tlc_jefe_activo=()=>({nombre:'LEO'});assert(!c.tlc_miedo_activo(),'jefe');c.tlc_jefe_activo=()=>undefined;
 c.tlc_seguro=()=>true;assert(!c.tlc_miedo_activo(),'refugio antiguo');c.tlc_seguro=()=>false;
});
test('Primer susto tras casi un minuto; despues cada 40-75 s, y la noche los acerca hasta un 36 % menos',()=>{
 const m=estado();assert.equal(m.espera,3000);
 azar=0;etapa=0;assert.equal(c.tlc_miedo_intervalo(),2400);azar=1;assert.equal(c.tlc_miedo_intervalo(),4500);
 etapa=6;azar=0;assert.equal(c.tlc_miedo_intervalo(),Math.round(2400*0.64));etapa=9;assert.equal(c.tlc_miedo_intervalo(),Math.round(2400*0.64),'tope');
 etapa=0;azar=0.5;c.tlc_miedo_sala();assert(c.global.miedo.espera>=720,'al entrar en una room hay un respiro');
});
test('La tension sube con enemigos cerca, poca salud, oscuridad, linterna apagada y la noche',()=>{
 estado();enemigos.length=0;etapa=0;const base=c.tlc_miedo_tension();
 enemigos.push({x:540,y:500,vida:10});const cerca=c.tlc_miedo_tension();assert(cerca>base+0.4,'enemigo a 40 px');
 enemigos[0].vida=0;assert.equal(c.tlc_miedo_tension(),base,'los muertos no cuentan');enemigos.length=0;
 c.global.super.vida=20;assert(c.tlc_miedo_tension()>base);c.global.super.vida=100;
 c.global.super.luz=false;assert(c.tlc_miedo_tension()>base);c.global.super.luz=true;
 etapa=6;assert(c.tlc_miedo_tension()>base);etapa=0;
 enemigos.push({x:510,y:500,vida:5});c.global.super.vida=10;c.global.super.luz=false;etapa=6;assert(c.tlc_miedo_tension()<=1);enemigos.length=0;etapa=0;
});
test('Latido con tension alta, mas rapido cuanto mayor; respiracion con poca salud',()=>{
 const m=estado();m.espera=1e9;enemigos.length=0;enemigos.push({x:505,y:500,vida:5});sonidos=[];
 for(let i=0;i<300;i++)c.tlc_miedo_step();
 const lat=sonidos.filter(s=>s[0]==='latido');assert(lat.length>=3,'late');assert(lat.at(-1)[1]>0.4,'fuerte');
 enemigos.length=0;estado();c.global.miedo.espera=1e9;c.global.super.vida=20;sonidos=[];for(let i=0;i<200;i++)c.tlc_miedo_step();
 assert(sonidos.some(s=>s[0]==='respiracion'));
});
test('Cada susto: sonido lejano, pasos que se acercan y se detienen, apagon, linterna que falla y silueta; sin repetir el ultimo',()=>{
 let m=estado();sonidos=[];
 for(const s of ['golpes','arrastre','gemido','cristal','susurro','chirrido']){assert(c.tlc_miedo_evento(s));assert.equal(sonidos.at(-1)[0],s);}
 assert(!c.tlc_miedo_opciones().includes('chirrido'),'no repite el ultimo');
 m=estado();sonidos=[];c.tlc_miedo_evento('pasos');for(let i=0;i<120;i++)c.tlc_miedo_step();
 const p=sonidos.filter(s=>s[0]==='paso');assert.equal(p.length,5);assert(p.every((s,i)=>i===0||s[1]>p[i-1][1]),'cada vez mas cerca');
 m=estado();assert(c.tlc_miedo_evento('apagon'));assert.equal(c.tlc_miedo_luz(),0,'luces apagadas');
 const dura=m.apagon;for(let i=0;i<dura+5;i++)c.tlc_miedo_step();assert.equal(c.tlc_miedo_luz(),1,'vuelve la luz');
 m=estado();c.tlc_miedo_evento('linterna');const v=new Set();for(let t=0;t<2000;t+=70){c.current_time=t;v.add(c.tlc_miedo_linterna());}assert(v.has(0)&&v.size>=3,'parpadea');
 for(let i=0;i<200;i++)c.tlc_miedo_step();assert.equal(c.tlc_miedo_linterna(),1);
 estado();etapa=0;assert(!c.tlc_miedo_opciones().includes('susurro'),'susurros desde la etapa 2');etapa=2;assert(c.tlc_miedo_opciones().includes('susurro'));etapa=0;
 estado({oculto:true});assert(!c.tlc_miedo_opciones().includes('sombra'),'escondido: sin silueta');
 estado();c.global.super.luz=false;assert(!c.tlc_miedo_opciones().includes('linterna'));
});
test('La silueta aparece al borde de la luz, cruza, se desvanece si la linterna la alcanza y nunca dentro de un muro',()=>{
 let m=estado();azar=0.5;paredes=false;libre=true;assert(c.tlc_miedo_evento('sombra'));const s=m.sombra;
 const d=Math.hypot(s.x-alan.x,s.y-alan.y);assert(d>=150&&d<=210,'a 150-210 px');
 const mira=c.point_direction(alan.x,alan.y-8,c.mouse_x,c.mouse_y),ang=c.point_direction(alan.x,alan.y,s.x,s.y);
 assert(Math.abs(c.angle_difference(mira,ang))>=30,'al borde del haz, no en el centro');
 dib=[];c.tlc_miedo_draw_mundo();assert(dib.length>=4,'cuerpo dibujado');dib=[];c.tlc_miedo_draw_gui(0,0,1,1);assert.equal(dib.filter(x=>x[0]==='rect').length,2,'dos ojos');
 for(let i=0;i<100;i++)c.tlc_miedo_step();assert.equal(m.sombra,undefined,'se va');
 m=estado();paredes=true;assert(!c.tlc_miedo_evento('sombra'),'no cabe dentro de un muro');paredes=false;
 m=estado();libre=false;assert(!c.tlc_miedo_evento('sombra'),'sin linea de vision');libre=true;
 m=estado();c.tlc_miedo_evento('sombra');m.sombra.x=alan.x+120;m.sombra.y=alan.y-8;m.sombra.dx=0;m.sombra.dy=0;m.sombra.t=60;sonidos=[];
 c.tlc_miedo_step();assert(m.sombra.vista,'la linterna la ilumina');assert(m.sombra.t<=10);assert.equal(sonidos.at(-1)[0],'susurro');
});
test('El director lanza sustos solo, sin hacer dano, y se congela en pausa o con un panel abierto',()=>{
 const m=estado();m.espera=1;sonidos=[];azar=0.3;c.tlc_miedo_step();assert.equal(m.eventos,1);assert(m.espera>=2400*0.9);
 const v=c.global.super.vida;for(let i=0;i<5000;i++)c.tlc_miedo_step();assert.equal(c.global.super.vida,v,'nunca hace dano');
 const m2=estado();m2.espera=1;c.global.panel='nota';c.tlc_miedo_step();assert.equal(m2.eventos,0,'documento abierto: nada');
 c.tlc_miedo_evento('apagon');const a=m2.apagon;c.tlc_miedo_step();assert.equal(m2.apagon,a,'el apagon espera mientras lees');
});
test('Integracion: Step, Room Start, luces, linterna, ojos, vineta, ambiente y sonidos registrados; infectados de la noche',()=>{
 assert(fs.readFileSync('work/objects/obj_gestor_partida/Step_0.gml','utf8').includes('tlc_miedo_step();'));
 assert(fs.readFileSync('work/objects/obj_gestor_partida/Other_4.gml','utf8').includes('tlc_miedo_sala();'));
 const mapa=leer('scr_tlc_mapa');assert(mapa.includes('tlc_luz_rota(_j)*tlc_miedo_luz()')&&mapa.includes('_a*=tlc_miedo_luz();')&&mapa.includes('tlc_miedo_draw_mundo();'));
 assert(mapa.includes('if(tlc_etapa()>=_n[5])tlc_spawn_enemy(_n[0],_n[1],_n[2],_n[3],_n[4]);'));
 const luz=fs.readFileSync('work/objects/obj_tlc_luz/Draw_64.gml','utf8');assert(luz.includes('*tlc_miedo_linterna();')&&luz.includes('tlc_miedo_draw_gui(_cx,_cy,_sx,_sy);'));
 assert(leer('scr_tlc_hud').includes('global.miedo.tension'));assert(leer('scr_tlc_audio').includes('function tlc_sonido_vol(')&&leer('scr_tlc_audio').includes('tlc_etapa()/6'));
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');assert(yyp.includes('scripts/scr_tlc_miedo/scr_tlc_miedo.yy'));
 for(const s of ['golpes','arrastre','gemido','cristal','susurro','latido','respiracion','zumbido','chirrido'])assert(yyp.includes('sounds/snd_tlc_'+s+'/snd_tlc_'+s+'.yy'),s);
 const datos=leer('scr_tlc_mapa_datos');let n=0;
 for(const r of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby']){const i=datos.indexOf('case "'+r+'"'),j=datos.indexOf('case "',i+5),t=datos.slice(i,j);
  const m=t.match(/enemigos_tarde:\[(.*?)\]\]/);assert(m,r);n+=(m[1].match(/"tarde_/g)||[]).length;}
 assert.equal(n,7,'siete infectados de la noche en la torre (v1.1: sin el P2 antiguo)');
});
console.log(JSON.stringify({passed:tests.length,type:'Miedo constante 0.84 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
