mask_index=spr_alan_hitbox;
sprite_index=spr_alan_idle_down;
image_blend=make_color_rgb(115,170,106);
image_speed=0;
var _hp=[45,66,85,100];vida=_hp[global.super.dificultad];
if(!is_undefined(restore)) {vida=restore.vida;x=restore.x;y=restore.y;}
inicio_x=x;inicio_y=y;dest_x=patrulla_x;dest_y=patrulla_y;
estado="patrulla";mirada=0;memoria=0;golpe=0;enfriamiento=0;aturdido=0;
arremetida=0;arremetida_dir=0;arremetida_cd=0;   // v1.1: se lanza los ultimos pasos (obj_infectado/Step)
nav=mp_grid_create(0,0,ceil(room_width/8),ceil(room_height/8),8,8);
ruta=path_add();ruta_indice=0;replan=0;ruido_visto=-1;
tlc_enemy_record(id);

// Tipo derivado de la identidad estable: compatible con partidas anteriores.
sentido=tlc_enemy_tipo(clave);
if(sentido=="luz")image_blend=make_color_rgb(115,175,220);
if(sentido=="oido")image_blend=make_color_rgb(210,155,75);

walk_phase=1;walk_frame=1;walk_moving=false;
