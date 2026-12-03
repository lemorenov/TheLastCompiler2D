const fs=require('fs'),vm=require('vm'),assert=require('assert');
let next=100,keys=new Set(),safe=false,saved=0;const voices=new Map();
const c={global:{perfil:{audio:{general:.7,efectos:.8,ambiente:.4,silencio:false}},ruido:{serial:7,radio:340},menu:'juego',pausa:false,muerto:false},
 room:1,rm_prologo:2,rm_final:3,obj_alan:4,snd_tlc_ambiente:5,
 variable_global_exists:k=>Object.hasOwn(c.global,k),asset_get_index:n=>n==='snd_tlc_missing'?-1:6,
 array_length:a=>a.length,array_push:(a,v)=>a.push(v),array_delete:(a,i,n)=>a.splice(i,n),
 audio_play_sound:(a,p,l,g)=>{const id=next++;voices.set(id,{asset:a,loop:l,gain:g,playing:true});return id;},
 audio_stop_sound:id=>{if(voices.has(id))voices.get(id).playing=false;},audio_is_playing:id=>voices.get(id)?.playing===true,
 audio_sound_gain:(id,g)=>voices.get(id).gain=g,lerp:(a,b,t)=>a+(b-a)*t,
 instance_find:()=>({x:10,y:20}),instance_exists:()=>true,tlc_seguro:()=>safe,
 vk_up:1,vk_down:2,vk_left:3,vk_right:4,vk_escape:5,vk_enter:6,keyboard_check_pressed:k=>keys.has(k),
 min:Math.min,max:Math.max,round:Math.round,clamp:(v,a,b)=>Math.max(a,Math.min(b,v)),
 variable_struct_set:(s,k,v)=>s[k]=v,variable_struct_get:(s,k)=>s[k],
 tlc_perfil_guardar:()=>{saved++;c.global.perfil_pendiente=false;return true;},tlc_aviso:()=>{}};
vm.createContext(c);const raton=require('./raton_mock.cjs')(c);vm.runInContext(fs.readFileSync('work/scripts/scr_tlc_audio/scr_tlc_audio.gml','utf8'),c);
c.tlc_etapa=()=>0;c.tlc_lluvia_step=()=>{};c.tlc_zumbido_step=()=>{};c.tlc_sensor_step=()=>{};c.tlc_goteo_step=()=>{};   // v1.1: la tormenta se prueba en test_lluvia.cjs
   // 0.84: el ambiente sube con la etapa (probado en test_miedo.cjs)
const tests=[];function test(n,f){f();tests.push(n);}
test('Initialization idempotent',()=>{c.tlc_audio_init();c.global.audio_fila=2;c.tlc_audio_init();assert.equal(c.global.audio_fila,2);});
test('Effect starts with requested gain and quiet footsteps',()=>{c.tlc_sonido('paso');const v=c.global.audio_voces[0];assert(Math.abs(voices.get(v.voz).gain-.168)<1e-8);assert(!voices.get(v.voz).loop);});
test('Missing asset does not allocate voice',()=>{const n=next;c.tlc_sonido('missing');assert.equal(next,n);});
test('Effect polyphony is bounded to 24 and evicts oldest',()=>{const first=c.global.audio_voces[0].voz;for(let i=0;i<30;i++)c.tlc_sonido('pistola');assert.equal(c.global.audio_voces.length,24);assert(!voices.get(first).playing);});
test('Muted playback allocates nothing and does not modify AI noise',()=>{const before=JSON.stringify(c.global.ruido),n=next;c.global.perfil.audio.silencio=true;c.tlc_sonido('alarma');c.tlc_audio_step();assert.equal(next,n);assert.equal(c.global.audio_voces.length,0);assert.equal(JSON.stringify(c.global.ruido),before);c.global.perfil.audio.silencio=false;});
test('Ambience reuses a single loop and fades toward target',()=>{c.tlc_audio_step();const id=c.global.audio_amb,n=next;for(let i=0;i<100;i++)c.tlc_audio_step();assert.equal(c.global.audio_amb,id);assert.equal(next,n);assert(voices.get(id).loop);assert(c.global.audio_nivel>.17);});
test('Refuge reduces ambience without starting another loop',()=>{const n=next,initial=c.global.audio_nivel;safe=true;for(let i=0;i<100;i++)c.tlc_audio_step();assert.equal(next,n);const target=.7*.4*.25;assert(Math.abs(c.global.audio_nivel-(target+(initial-target)*Math.pow(.95,100)))<1e-10);safe=false;});
test('Master zero stops all audio immediately',()=>{c.tlc_sonido('herida');c.global.perfil.audio.general=0;c.tlc_audio_step();assert.equal(c.global.audio_amb,-1);assert.equal(c.global.audio_voces.length,0);c.global.perfil.audio.general=.7;});
test('Pause stops effects and fades ambience, resuming restarts once',()=>{c.tlc_sonido('pistola');c.tlc_audio_step();c.global.pausa=true;for(let i=0;i<150;i++)c.tlc_audio_step();assert.equal(c.global.audio_amb,-1);assert.equal(c.global.audio_voces.length,0);c.global.pausa=false;c.tlc_audio_step();assert(c.global.audio_amb>=100);});
test('Narrative and title do not keep an ambience loop',()=>{for(const mode of ['prologo','titulo']){c.room=mode==='prologo'?2:1;c.global.menu=mode==='titulo'?'titulo':'juego';for(let i=0;i<160;i++)c.tlc_audio_step();assert.equal(c.global.audio_amb,-1);}c.room=1;c.global.menu='juego';});
test('Settings panel clamps gain, blocks input and saves on close',()=>{c.global.audio_panel=true;c.global.audio_fila=0;keys=new Set([c.vk_right]);for(let i=0;i<20;i++)c.tlc_audio_input();assert.equal(c.global.perfil.audio.general,1);assert(c.global.input_locked);keys=new Set([c.vk_left]);for(let i=0;i<20;i++)c.tlc_audio_input();assert.equal(c.global.perfil.audio.general,0);keys=new Set([c.vk_escape]);c.tlc_audio_input();assert(!c.global.audio_panel);assert.equal(saved,1);});
test('Mute toggle is independent of stored bus levels',()=>{c.global.audio_panel=true;c.global.audio_fila=3;keys=new Set([c.vk_enter]);const fx=c.global.perfil.audio.efectos;c.tlc_audio_input();assert(c.global.perfil.audio.silencio);assert.equal(c.global.perfil.audio.efectos,fx);});
console.log(JSON.stringify({type:'GML mixer simulation, no audio device or GameMaker runtime',passed:tests.length,tests},null,2));
