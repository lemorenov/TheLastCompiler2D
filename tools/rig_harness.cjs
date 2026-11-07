const vm=require('vm'),fs=require('fs');
module.exports=function(){
 const c={global:{oculto:false,muerto:false,perfil:{traje:'original'},super:{arma:'pistola'},recarga:0,trazo:0,combate_fx:{disparo:0,cuchillo:false}},c_white:'#ffffff',pi:Math.PI,
  abs:Math.abs,min:Math.min,max:Math.max,round:Math.round,floor:Math.floor,sin:Math.sin,cos:Math.cos,arccos:Math.acos,lerp:(a,b,t)=>a+(b-a)*t,
  clamp:(a,l,h)=>Math.min(h,Math.max(l,a)),radtodeg:r=>r*180/Math.PI,degtorad:d=>d*Math.PI/180,
  point_distance:(x,y,a,b)=>Math.hypot(x-a,y-b),point_direction:(x,y,a,b)=>(Math.atan2(y-b,a-x)*180/Math.PI+360)%360,
  lengthdir_x:(r,a)=>r*Math.cos(a*Math.PI/180),lengthdir_y:(r,a)=>-r*Math.sin(a*Math.PI/180),angle_difference:(a,b)=>(a-b+540)%360-180,
  is_undefined:v=>v===undefined,variable_global_exists:k=>k in c.global,variable_instance_exists:(o,k)=>k in o,current_time:0,variable_struct_exists:(s,k)=>k in s,variable_struct_get:(s,k)=>s[k],asset_get_index:n=>fs.existsSync('work/sprites/'+n+'/'+n+'.yy')?n:-1,
  make_color_rgb:(r,g,b)=>'#'+[r,g,b].map(v=>v.toString(16).padStart(2,'0')).join(''),alpha:1,colour:'#ffffff',commands:[]};
 c.draw_get_alpha=()=>c.alpha;c.draw_get_color=()=>c.colour;c.draw_set_alpha=a=>c.alpha=a;c.draw_set_color=a=>c.colour=a;
 c.assetNames=[];
 c.asset_get_index=n=>{if(!fs.existsSync('work/sprites/'+n+'/'+n+'.yy'))return -1;let i=c.assetNames.indexOf(n);if(i<0){i=c.assetNames.length;c.assetNames.push(n)}return i;};
 c.draw_sprite_ext=(...a)=>{a[0]=c.assetNames[a[0]]??a[0];c.commands.push({type:'sprite',args:a});};
 c.draw_sprite_part_ext=(...a)=>{a[0]=c.assetNames[a[0]]??a[0];c.commands.push({type:'part',args:a});};
 c.draw_rectangle=(...a)=>c.commands.push({type:'rect',args:a,color:c.colour});
 c.draw_line_width=(...a)=>c.commands.push({type:'line',args:a,color:c.colour,alpha:c.alpha});c.draw_circle=(...a)=>c.commands.push({type:'circle',args:a,color:c.colour,alpha:c.alpha});
 vm.createContext(c);
 const src=fs.readFileSync('work/scripts/scr_tlc_fase2/scr_tlc_fase2.gml','utf8');
 const names=[...src.matchAll(/function (tlc_(?:armed_\w+|aim_\w+|leg_sprite|unarmed_draw|alan2_\w+|alan_pose))\(/g)].map(m=>m[1]);
 require('./f2_harness.cjs')(c,['tlc_f2_sprite',...names]);
 // 0.75: puntos de las poses de armas (script generado por generar_armas.py).
 const datos='work/scripts/scr_tlc_armas_datos/scr_tlc_armas_datos.gml';if(fs.existsSync(datos))vm.runInContext(fs.readFileSync(datos,'utf8'),c);
 c.string ||= String;
 const survival=fs.readFileSync('work/scripts/scr_tlc_supervivencia/scr_tlc_supervivencia.gml','utf8');
 const begin=survival.indexOf('function tlc_arma_config('),end=survival.indexOf('\nfunction ',begin+1);
 vm.runInContext(survival.slice(begin,end<0?undefined:end),c);
 return c;
};
