// 0.70: Alan v2. Seleccion de sprite y fotograma, respiracion, brazos con armas y retratos. Primitivas simuladas; no GameMaker.
const assert=require('assert'),fs=require('fs');const c=require('./rig_harness.cjs')();
Object.assign(c,{mouse_x:200,mouse_y:100,obj_leo_jefe:101,obj_director:102,c_black:'#000000'});
require('./f2_harness.cjs')(c,['tlc_f2_alan_draw','tlc_f2_weapon']);
c.global.perfil={traje:'original',alan_v2:true};
const tests=[];function test(n,f){f();tests.push(n);}
const DIR={down:0,up:1,left:2,right:3};

test('Caminar: spr_alan2_<traje>_walk con fotograma direccion*4+paso en los tres trajes',()=>{
 for(const t of ['original','elegante','rpd'])for(const d in DIR)for(let p=0;p<4;p++){
  c.commands=[];assert(c.tlc_unarmed_draw(160,180,d,p+0.5,true,t,1,1));assert.equal(c.commands.length,1);
  assert.equal(c.commands[0].args[0],'spr_alan2_'+t+'_walk');assert.equal(c.commands[0].args[1],DIR[d]*4+p);
 }
});
test('Reposo: idle con respiracion (inspira 0,9 s de cada 2,4 s)',()=>{
 for(const [t,f] of [[0,1],[800,1],[1000,0],[2300,0],[2500,1]]){
  c.current_time=t;c.commands=[];c.tlc_unarmed_draw(160,180,'left',0,false,'rpd',1,1);
  assert.equal(c.commands[0].args[0],'spr_alan2_rpd_idle');assert.equal(c.commands[0].args[1],DIR.left*4+f,'t='+t);
 }
});
// 0.75: armas al estilo de los run and gun clasicos. Pose por direccion (8 sectores) en spr_alan2_<traje>_<arma>.
const fs2=require('fs');
c.global.combate_fx={disparo:0,cuchillo:false,retroceso:0,tajo:0,casquillos:[]};
const SECTOR={0:[0,1,'right'],1:[1,1,'right'],2:[2,1,'up'],3:[1,-1,'left'],4:[0,-1,'left'],5:[4,-1,'left'],6:[3,1,'down'],7:[4,1,'right']};
test('Con arma: capa de atras, cuerpo hacia el sector y capa de delante, con espejo a la izquierda',()=>{
 for(const arma of ['cuchillo','pistola','escopeta','mp5','magnum','ak'])for(const d8 in SECTOR){
  const [base,xs,cara]=SECTOR[d8];
  const a={x:160,y:180,facing:'down',aim_dir8:Number(d8),walk_phase:2,walk_moving:true,image_alpha:1};
  c.global.super.arma=arma;c.global.super[arma]=true;c.commands=[];c.tlc_f2_alan_draw(a);
  const s=c.commands.filter(x=>x.type==='sprite');
  assert.equal(s.length,3,arma+' '+d8);
  assert.equal(s[0].args[0],'spr_alan2_original_'+arma);assert.equal(s[0].args[1],15+base*3,'capa de atras');
  assert.equal(s[1].args[0],'spr_alan2_original_armado');assert.equal(s[1].args[1],DIR[cara]*4+2,'cuerpo hacia el sector, con su paso');
  assert.equal(s[2].args[1],base*3,'capa de delante');assert.equal(s[2].args[4],xs,'espejo');assert.equal(s[0].args[4],xs);
  assert.equal(s[2].args[3],180,'paso 2: sin cabeceo');
 }
});
test('Cabeceo: en los pasos 1 y 3 (y quieto) el arma sube 1 px con el torso',()=>{
 const a={x:160,y:180,facing:'down',aim_dir8:0,walk_phase:1,walk_moving:true,image_alpha:1};
 c.global.super.arma='ak';c.commands=[];c.tlc_f2_alan_draw(a);assert.equal(c.commands[2].args[3],179);
 a.walk_moving=false;c.commands=[];c.tlc_f2_alan_draw(a);assert.equal(c.commands[2].args[3],179,'quieto usa el paso 1');
});
test('Animacion: retroceso de 2 fotogramas al disparar y tajo en dos tiempos',()=>{
 c.global.super.arma='pistola';
 for(const [r,f] of [[0,0],[6,1],[4,1],[3,2],[1,2]]){c.global.combate_fx.retroceso=r;assert.equal(c.tlc_alan2_arma_anim(),f,'retroceso '+r);}
 c.global.combate_fx.retroceso=0;c.global.super.arma='cuchillo';
 for(const [t,f] of [[0,0],[10,1],[7,1],[6,2],[1,2]]){c.global.combate_fx.tajo=t;assert.equal(c.tlc_alan2_arma_anim(),f,'tajo '+t);}
 c.global.combate_fx.tajo=0;
});
test('Apuntado en 8 sectores desde el pecho, con histeresis y zona muerta (adios al "de espaldas")',()=>{
 const a={x:160,y:180,aim_angle:270,aim_facing:'down',aim_flip:1,aim_dir8:6};
 c.mouse_x=163;c.mouse_y=172;c.tlc_aim_update(a);assert.equal(a.aim_dir8,6,'cursor sobre Alan: no gira');
 c.mouse_x=240;c.mouse_y=166;c.tlc_aim_update(a);assert.equal(a.aim_dir8,0);assert.equal(a.aim_facing,'right','a la altura del cuerpo: de lado');
 for(const [ang,d] of [[45,1],[90,2],[135,3],[180,4],[225,5],[270,6],[315,7]]){c.mouse_x=160+100*Math.cos(ang*Math.PI/180);c.mouse_y=168-100*Math.sin(ang*Math.PI/180);c.tlc_aim_update(a);assert.equal(a.aim_dir8,d,'angulo '+ang);}
 c.mouse_x=160+100*Math.cos(340*Math.PI/180);c.mouse_y=168-100*Math.sin(340*Math.PI/180);c.tlc_aim_update(a);assert.equal(a.aim_dir8,7,'histeresis: 340 sigue en diag. abajo');
 c.mouse_x=160+100;c.mouse_y=168;c.tlc_aim_update(a);assert.equal(a.aim_dir8,0);
});
test('Boca del canon: punto de la pose, reflejado a la izquierda y con el angulo de la pose',()=>{
 c.global.super.arma='ak';
 const a={x:160,y:180,aim_dir8:0,walk_phase:2,walk_moving:true,image_alpha:1};
 const p=c.tlc_alan2_arma_punto(a,'boca');a.aim_dir8=4;const q=c.tlc_alan2_arma_punto(a,'boca');
 assert(p.x>172&&p.x-160===160-q.x&&p.y===q.y,'espejo exacto');assert.equal(p.angulo,0);assert.equal(q.angulo,180);
 a.aim_dir8=2;assert(c.tlc_alan2_arma_punto(a,'boca').y<150,'arriba: el canon asoma sobre la cabeza');assert.equal(c.tlc_alan2_arma_punto(a,'boca').angulo,90);
 a.aim_dir8=3;assert.equal(c.tlc_alan2_arma_punto(a,'boca').angulo,135);
});
test('Sin arma ("ninguna"): Alan camina con las manos libres (cuerpo normal)',()=>{
 const a={x:160,y:180,facing:'left',aim_dir8:0,walk_phase:0,walk_moving:true,image_alpha:1};
 c.global.super.arma='ninguna';c.global.super.ninguna=true;c.commands=[];c.tlc_f2_alan_draw(a);
 assert.equal(c.commands.length,1);assert.equal(c.commands[0].args[0],'spr_alan2_original_walk');assert.equal(c.commands[0].args[1],DIR.left*4);
});
test('Oculto o sin el arma: no hay brazos armados (cuerpo normal)',()=>{
 const a={x:160,y:180,facing:'down',aim_facing:'down',walk_phase:0,walk_moving:false,image_alpha:1};
 c.global.super.arma='magnum';c.global.super.magnum=false;c.commands=[];c.tlc_f2_alan_draw(a);
 assert(!c.commands.some(x=>x.args[0]==='spr_alan2_original_armado'));assert(c.commands.some(x=>x.args[0]==='spr_alan2_original_idle'));
 c.global.super.magnum=true;c.global.oculto=true;c.commands=[];c.tlc_f2_alan_draw(a);assert(!c.commands.some(x=>x.args[0]==='spr_alan2_original_magnum'));c.global.oculto=false;
});
test('Retratos de cinematicas: v2 si esta activo; clasico con Extras > V',()=>{
 c.commands=[];c.tlc_alan_pose('right',10,10,2.6);assert.equal(c.commands[0].args[0],'spr_alan2_original_idle');assert.equal(c.commands[0].args[1]%4<2,true);
 c.global.perfil.alan_v2=false;c.commands=[];c.tlc_alan_pose('right',10,10,2.6);assert.equal(c.commands[0].args[0],'spr_alan_idle_right');
 c.commands=[];c.tlc_unarmed_draw(160,180,'down',1,true,'original',1,1);assert.equal(c.commands[0].args[0],'spr_alan_walk_down');
 c.global.perfil.alan_v2=true;
});
test('Integracion: interruptor V en Extras, perfil valida el campo y las cinematicas usan tlc_alan_pose',()=>{
 const s=fs.readFileSync('work/objects/obj_gestor_partida/Step_1.gml','utf8');assert(s.includes('global.perfil.alan_v2=!global.perfil.alan_v2;tlc_perfil_guardar();'));
 const p=fs.readFileSync('work/scripts/scr_tlc_perfil/scr_tlc_perfil.gml','utf8');assert(p.includes('!is_bool(_p.alan_v2)')&&p.includes('global.perfil.alan_v2=true'));
 for(const f of ['scr_tlc_cine','scr_tlc_prologo'])assert(!fs.readFileSync(`work/scripts/${f}/${f}.gml`,'utf8').includes('spr_alan_idle_'),f);
 const yyp=fs.readFileSync('work/TheLastCompiler2D.yyp','utf8');for(const t of ['original','elegante','rpd'])for(const e of ['walk','idle','armado'])assert(yyp.includes(`sprites/spr_alan2_${t}_${e}/spr_alan2_${t}_${e}.yy`));
});
console.log(JSON.stringify({passed:tests.length,type:'Alan v2 0.70: dibujo sobre GML real; primitivas simuladas; no GameMaker',tests},null,1));
