// Datos propios del jefe, disponibles antes del Create heredado.
clave="leo_boss";patrulla_x=x;patrulla_y=y;restore=undefined;
event_inherited();
var _vidas=[180,240,300,360];
vida_maxima=_vidas[global.super.dificultad];vida=vida_maxima;
image_blend=make_color_rgb(186,94,91);
fase_leo="seguir";reloj_leo=150;direccion_carga=0;
combate_iniciado=false;   // v1.1: el combate empieza con un rugido breve
tlc_enemy_record(id);
