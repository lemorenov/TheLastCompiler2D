clave="director_boss";patrulla_x=x;patrulla_y=y;restore=undefined;
event_inherited();
var _vidas=[220,300,380,460];vida_maxima=_vidas[global.super.dificultad];vida=vida_maxima;
image_blend=make_color_rgb(145,118,174);
fase_director="seguir";reloj_director=100;area_x=x;area_y=y;recompensa_entregada=false;
tlc_enemy_record(id);
dash_dir=0;dash_hit=false;
