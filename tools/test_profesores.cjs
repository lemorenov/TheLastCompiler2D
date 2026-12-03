// 0.64: notas de los 14 profesores, clave por fragmentos, sala de profesores secreta y Compendio.
// GML real con primitivas simuladas: no es GameMaker.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
let avisos=[],sonidos=[],destruidos=0;
const c={global:{llaves:{},enemigos:{},visitados:{},perfil:{ak:false},menu:'juego',muerto:false,panel:'',super:{mapa:false}},
 noone:-4,string:String,ord:s=>s.charCodeAt(0),room:1,room_get_name:()=>'rm_lobby',obj_tlc_obstaculo:{secreto:'secreto_p1_profesores'},
 variable_struct_exists:(s,k)=>Object.hasOwn(s,k),variable_struct_get:(s,k)=>s[k],variable_struct_set:(s,k,v)=>s[k]=v,
 variable_instance_exists:(o,k)=>o!==undefined&&Object.hasOwn(o,k),min:Math.min,max:Math.max,
 tlc_aviso:t=>avisos.push(t),tlc_sonido:s=>sonidos.push(s),tlc_momo_total:()=>0,tlc_armadura_activa:()=>false};
c.array_length=a=>a.length;c.array_push=(a,...v)=>a.push(...v);c.string_pos=(q,s)=>s.indexOf(q)+1;
vm.createContext(c);require('./f2_harness.cjs')(c);
const leer=n=>fs.readFileSync('work/scripts/'+n+'/'+n+'.gml','utf8');
for(const n of ['scr_tlc_mundo','scr_tlc_diario','scr_tlc_mapa_datos','scr_tlc_banco'])vm.runInContext(leer(n).replace(/\bmod\b/g,'%'),c,{filename:n+'.gml'});
// En GML, with(obj) recorre las instancias; aqui la unica instancia es el muro secreto simulado.
c.instance_destroy=()=>destruidos++;
vm.runInContext('var id=obj_tlc_obstaculo;',c);
c.tlc_aviso=t=>avisos.push(t);c.tlc_sonido=s=>sonidos.push(s);
const tests=[];function test(n,f){f();tests.push(n);}
const PROFES={villegas:['rm_lobby','algoritmos'],bermon:['rm_piso3','ingsoft'],duque:['rm_piso1','sic'],morozco:['rm_piso1','estructuras'],
 uribe:['rm_piso2','so'],tabares:['rm_piso2','bd'],zapata:['rm_piso3','poo'],cardona:['rm_lobby','proyectos'],valencia:['rm_piso1','auditoria'],
 aristizabal:['rm_piso2','redes'],sepulveda:['rm_lobby','arquitectura'],montes:['rm_piso3','web'],aorozco:['rm_piso3','fundamentos'],palacios:['rm_piso2','tendencias']};
const zonaDe=(d,x,y)=>d.zonas.find(z=>x>=z[0]&&x<z[0]+z[2]&&y>=z[1]&&y<z[1]+z[3]);

test('Cada profesor tiene su nota en una oficina de su piso marcada en el plano',()=>{
 assert.deepEqual([...c.tlc_profesores()].sort(),Object.keys(PROFES).sort());
 for(const [k,[sala]] of Object.entries(PROFES)){
  const d=c.tlc_mapa_datos(sala),e=d.elementos.find(e=>e[0]==='prof_'+k);
  assert(e&&e[1]==='nota','nota de '+k+' en '+sala);
  const z=zonaDe(d,e[2],e[3]);assert(z&&z[5].includes('prof.'),k+': la zona del plano nombra al profesor ('+(z&&z[5])+')');
 }
});
test('Las puertas electronicas de las oficinas piden la materia de su profesor',()=>{
 const temas=[...c.tlc_banco_temas()];let n=0;
 for(const sala of ['rm_piso3','rm_piso2','rm_piso1','rm_lobby'])for(const p of c.tlc_mapa_datos(sala).puertas){
  if(p[2]!=='electronica'||p[3]==='')continue;
  assert(p[3].startsWith('tema_')&&temas.includes(p[3].slice(5)),p[3]);n++;
  const prof=Object.entries(PROFES).find(([,v])=>v[1]===p[3].slice(5));assert.equal(prof[1][0],sala,'la materia '+p[3]+' esta en el piso del profesor');
 }
 assert.equal(n,12);   // v1.1: Piso 3 (3), Piso 2 (4), Piso 1 (3) y lobby provisional (2)
});
test('Cada nota tiene titulo, texto y su fragmento; juntos forman COMPILA_Y_VIVE',()=>{
 const frag=[];
 for(const k of c.tlc_profesores()){
  c.tlc_nota_texto('prof_'+k);assert(c.global.nota_titulo.startsWith('PROF. '));
  const m=c.global.nota_texto.match(/Fragmento (\d+)\/14 de la clave: (.)$/);assert(m,k);frag[Number(m[1])-1]=m[2];
  assert(c.global.nota_texto.length<760,k+': la nota cabe en ARCHIVOS');assert(/^[\x00-\x7f]*$/.test(c.global.nota_texto),'ASCII');
 }
 assert.equal(frag.join(''),'COMPILA_Y_VIVE');
 const leidas=fs.readFileSync('work/scripts/scr_tlc_diario/scr_tlc_diario.gml','utf8');assert(leidas.includes('"prof_palacios","sot_tec"'));
});
test('Con 13 notas solo se cuenta; la 14a abre la sala de profesores una sola vez',()=>{
 const p=[...c.tlc_profesores()];
 for(const k of p.slice(0,13))c.tlc_nota_registrar('prof_'+k);
 assert.equal(c.tlc_profesores_leidos(),13);assert(!c.tlc_llave('secreto_p1_profesores'));assert(avisos.at(-1).includes('13 / 14'));
 c.tlc_nota_registrar('prof_'+p[13]);
 assert(c.tlc_llave('notas_profesores')&&c.tlc_llave('secreto_p1_profesores'));
 assert.deepEqual(sonidos,['secreto']);assert.equal(destruidos,1);assert(avisos.at(-1).includes('COMPILA_Y_VIVE'));
 c.tlc_nota_registrar('prof_'+p[0]);c.tlc_profesores_revisar();assert.deepEqual(sonidos,['secreto'],'releer no repite el sonido');
});
test('La sala de profesores de P1 es secreta y guarda el Compendio',()=>{
 const d=c.tlc_mapa_datos('rm_lobby'),z=d.zonas.find(z=>z[4]==='SPR');
 assert.equal(z[7],'secreto_p1_profesores');assert(d.secretos.some(s=>s[4]==='secreto_p1_profesores'));
 const libro=d.elementos.find(e=>e[5]==='libro_hackeos');assert.equal(zonaDe(d,libro[2],libro[3])[4],'SPR');
 const pared=d.elementos.find(e=>e[0]==='secreto_p1_profesores');assert.equal(pared[1],'pared_secreta');assert.equal(pared[10],'notas_profesores');
});
test('El Compendio es un objeto clave: no ocupa casilla, se presenta y muestra respuestas',()=>{
 const paso=fs.readFileSync('work/objects/obj_tlc_elemento/Step_0.gml','utf8');assert(paso.includes('case "libro_hackeos":variable_struct_set(global.llaves,"libro_hackeos",true)'));
 const f2=leer('scr_tlc_fase2');assert(f2.includes('_item=="libro_hackeos"')&&f2.includes('case "libro_hackeos":return "Compendio de los profesores"'));
 const hud=leer('scr_tlc_hud');assert(hud.includes('"modulo_logica","libro_hackeos"')&&hud.includes('Profesores "+string(tlc_profesores_leidos())'));
 const it=leer('scr_tlc_interaccion');assert(it.includes('tlc_llave("libro_hackeos")')&&it.includes('"COMPENDIO: "+tlc_hack_respuesta(reto_hack)'));
});
test('Sonido de puerta secreta registrado en el proyecto',()=>{
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');assert(yyp.includes('sounds/snd_tlc_secreto/snd_tlc_secreto.yy'));
 assert(fs.existsSync('work/sounds/snd_tlc_secreto/snd_tlc_secreto.wav'));
});
console.log(JSON.stringify({passed:tests.length,type:'Profesores y sala secreta 0.64 sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
