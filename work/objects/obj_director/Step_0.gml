if(vida<=0) {
 if(!recompensa_entregada){recompensa_entregada=true;tlc_momo_revisar();if(!tlc_cine_vista("director_final"))tlc_cine_iniciar("director_final");}
 image_speed=0;exit;
}
if(!tlc_simulacion() || !tlc_llave("combate_director")){image_speed=0;exit;}
var _a=instance_find(obj_alan,0);if(!instance_exists(_a))exit;
if(fase_director=="seguir") {
 estado="perseguir";dest_x=_a.x;dest_y=_a.y;memoria=150;
 event_inherited();reloj_director--;
 if(reloj_director<=0 && point_distance(x,y,_a.x,_a.y)<180 && tlc_linea_libre(x,y,_a.x,_a.y)) {
  fase_director="marca";tlc_sonido("jefe");reloj_director=48;golpe=0;
  area_x=_a.x;area_y=_a.y;dash_dir=point_direction(x,y,area_x,area_y);dash_hit=false;
 }
} else if(fase_director=="marca") {
 image_speed=0;reloj_director--;
 if(reloj_director<=0){fase_director="rafaga";reloj_director=18;mirada=dash_dir;}
} else if(fase_director=="rafaga") {
 // Swept one-pixel movement cannot tunnel through furniture or doors.
 image_speed=1.5;reloj_director--;
 for(var _i=0;_i<8;_i++) {
  var _nx=x+lengthdir_x(1,dash_dir),_ny=y+lengthdir_y(1,dash_dir);
  var _p=instance_place(_nx,_ny,obj_puerta_alan);
  if(place_meeting(_nx,_ny,obj_pared) || (_p!=noone && !_p.abierta)){reloj_director=0;break;}
  x=_nx;y=_ny;
  if(!dash_hit && !global.oculto && point_distance(x,y,_a.x,_a.y)<22 && tlc_linea_libre(x,y,_a.x,_a.y)){tlc_herir(26);dash_hit=true;}
 }
 depth=-y;
 if(reloj_director<=0){fase_director="recuperar";reloj_director=72;}
} else {
 image_speed=0;reloj_director--;
 if(reloj_director<=0){fase_director="seguir";reloj_director=vida<vida_maxima/2?65:100;replan=0;}
}
