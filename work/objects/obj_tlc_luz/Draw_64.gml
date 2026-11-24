if(global.menu!="juego")exit;
var _a=instance_find(obj_alan,0);if(!instance_exists(_a))exit;
var _gw=display_get_gui_width(),_gh=display_get_gui_height();
if(surface_exists(sombra)) {
 if(surface_get_width(sombra)!=_gw || surface_get_height(sombra)!=_gh){surface_free(sombra);sombra=-1;}
}
if(!surface_exists(sombra))sombra=surface_create(_gw,_gh);
if(!surface_exists(sombra))exit;
var _cam=view_camera[0],_cx=camera_get_view_x(_cam),_cy=camera_get_view_y(_cam);
var _sx=_gw/camera_get_view_width(_cam),_sy=_gh/camera_get_view_height(_cam);
var _ox=_a.x,_oy=_a.y-8,_ax=(_ox-_cx)*_sx,_ay=(_oy-_cy)*_sy;
if(!surface_set_target(sombra))exit;
// 0.86: la oscuridad es verde azulada, no negra (ambiente de instalacion abandonada).
draw_clear_alpha(make_color_rgb(2,12,12),tlc_mapa_activo()?global.mapa_actual.oscuridad:0.72);
gpu_set_blendmode_ext(bm_zero,bm_inv_src_alpha);
draw_set_color(c_white);
// 0.86 / v1.1 (como la v2): circulo de luz tenue alrededor de Alan con el degradado spr_luz (se ve el suelo
// cercano aunque la linterna apunte a otro lado) y un nucleo pequeno junto al cuerpo. Sin escalones.
gpu_set_texfilter(true);draw_set_alpha(1);
tlc_luz_suave(_ax,_ay,96*_sx,82*_sy,c_white,0.9);
tlc_luz_suave(_ax,_ay,28*_sx,28*_sy,c_white,0.6);
gpu_set_texfilter(false);
tlc_mapa_luces(_cx,_cy,_sx,_sy);   // fluorescentes dañados del mapa v2
if(global.super.linterna && global.super.luz && !global.oculto && (global.super.dificultad!=3 || global.super.bateria>0)) {
 var _alc=(variable_struct_exists(global.super,"linterna_plus") && global.super.linterna_plus)?272:208;
 var _dir=point_direction(_ox,_oy,mouse_x,mouse_y),_rays=48,_px=[],_py=[],_strength=[],_distance=[];
 for(var _i=0;_i<=_rays;_i++) {
  var _angle=_dir-34+68*_i/_rays,_lo=0,_hi=_alc;
  // A blocked full ray is shortened with binary search, using the same closed-door rule as AI.
  if(tlc_linea_libre(_ox,_oy,_ox+lengthdir_x(_hi,_angle),_oy+lengthdir_y(_hi,_angle)))_lo=_hi;
  else for(var _j=0;_j<8;_j++) {
   var _mid=(_lo+_hi)*0.5;
   if(tlc_linea_libre(_ox,_oy,_ox+lengthdir_x(_mid,_angle),_oy+lengthdir_y(_mid,_angle)))_lo=_mid;else _hi=_mid;
  }
  _distance[_i]=_lo;
  _px[_i]=lengthdir_x(_lo,_angle)*_sx;_py[_i]=lengthdir_y(_lo,_angle)*_sy;
  _strength[_i]=power(max(0,1-abs(_i-_rays*0.5)/(_rays*0.5)),0.40)*tlc_miedo_linterna();   // 0.84: la linterna falla
 }
 draw_set_alpha(1);
 var _radius=[0,0.30,0.60,0.85,1];
 draw_primitive_begin(pr_trianglelist);
 for(var _band=0;_band<4;_band++)for(var _i=0;_i<_rays;_i++) {
  var _r0=_radius[_band],_r1=_radius[_band+1];
  var _a0=tlc_light_falloff(_distance[_i]*_r0,_alc),_a1=tlc_light_falloff(_distance[_i]*_r1,_alc);
  var _b0=tlc_light_falloff(_distance[_i+1]*_r0,_alc),_b1=tlc_light_falloff(_distance[_i+1]*_r1,_alc);
  draw_vertex_color(_ax+_px[_i]*_r0,_ay+_py[_i]*_r0,c_white,_a0*_strength[_i]);
  draw_vertex_color(_ax+_px[_i]*_r1,_ay+_py[_i]*_r1,c_white,_a1*_strength[_i]);
  draw_vertex_color(_ax+_px[_i+1]*_r1,_ay+_py[_i+1]*_r1,c_white,_b1*_strength[_i+1]);
  draw_vertex_color(_ax+_px[_i]*_r0,_ay+_py[_i]*_r0,c_white,_a0*_strength[_i]);
  draw_vertex_color(_ax+_px[_i+1]*_r1,_ay+_py[_i+1]*_r1,c_white,_b1*_strength[_i+1]);
  draw_vertex_color(_ax+_px[_i+1]*_r0,_ay+_py[_i+1]*_r0,c_white,_b0*_strength[_i+1]);
 }
 draw_primitive_end();
}
gpu_set_blendmode(bm_normal);surface_reset_target();
// 0.86: gradacion verde azulada de todo el escenario (multiplicar) antes de la oscuridad.
// v1.1: en las salas seguras, calida (lampara encendida): el contraste dice "aqui estas a salvo".
if(tlc_mapa_activo()){gpu_set_blendmode_ext(bm_dest_colour,bm_zero);draw_set_alpha(1);draw_set_color(tlc_mapa_segura()?make_color_rgb(255,226,188):tlc_mapa_tinte());draw_rectangle(0,0,_gw,_gh,false);gpu_set_blendmode(bm_normal);}
draw_set_alpha(1);draw_set_color(c_white);draw_surface(sombra,0,0);
tlc_mapa_resplandor(_cx,_cy,_sx,_sy);   // color de las fuentes de luz y pulso rojo del jefe
// v1.1: el relampago de la tormenta (scr_tlc_lluvia): luz fria que entra por los ventanales o, fuera, de lleno.
var _rel=tlc_lluvia_destello();
if(_rel>0){gpu_set_blendmode(bm_add);draw_set_alpha(_rel);draw_set_color(make_color_rgb(150,170,255));draw_rectangle(0,0,_gw,_gh,false);gpu_set_blendmode(bm_normal);draw_set_alpha(1);draw_set_color(c_white);}
tlc_miedo_draw_gui(_cx,_cy,_sx,_sy);   // 0.84: ojos de la silueta en la oscuridad
tlc_vista_draw_gui(_cx,_cy,_sx,_sy,_gw,_gh);   // v1.1: solo se ve la habitación en la que está Alan
