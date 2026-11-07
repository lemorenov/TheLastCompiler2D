if(!tlc_simulacion() || vida<=0) {image_speed=0;exit;}
var _a=instance_find(obj_alan,0);if(!instance_exists(_a))exit;
if(enfriamiento>0)enfriamiento--;
if(aturdido>0) {aturdido--;image_speed=0;exit;}
var _dist=point_distance(x,y,_a.x,_a.y);
var _ve=tlc_enemy_detecta(id,_a);
if(_ve) {estado="perseguir";dest_x=_a.x;dest_y=_a.y;memoria=150;}
else if(estado=="perseguir") {memoria--;if(memoria<=0)estado="buscar";}
if(global.ruido.tiempo>0 && global.ruido.serial!=ruido_visto && !_ve) {
    ruido_visto=global.ruido.serial;
    if(tlc_enemy_oye(id)
       && !tlc_seguro(global.ruido.x,global.ruido.y)) {
        estado="investigar";dest_x=global.ruido.x;dest_y=global.ruido.y;memoria=150;replan=0;
    }
}
// Lejos del jugador y patrullando no recalcula ruta: en salas grandes no se ve en pantalla.
if(estado=="patrulla" && _dist>560){image_speed=0;exit;}
if(golpe>0) {
    golpe--;image_speed=0;
    if(golpe==0) {
        if(!global.oculto && _dist<22 && tlc_linea_libre(x,y,_a.x,_a.y))tlc_herir(14);
        enfriamiento=65;
    }
    exit;
}
if(_ve && _dist<19 && enfriamiento==0) {golpe=24;exit;}
if(point_distance(x,y,dest_x,dest_y)<10) {
    if(estado=="patrulla") {
        if(point_distance(dest_x,dest_y,inicio_x,inicio_y)<8) {dest_x=patrulla_x;dest_y=patrulla_y;}
        else {dest_x=inicio_x;dest_y=inicio_y;}
        replan=0;
    } else if(!_ve) {
        memoria--;
        if(memoria<=0) {estado="patrulla";dest_x=inicio_x;dest_y=inicio_y;replan=0;}
    }
}
replan--;
if(replan<=0) {
    replan=24;tlc_enemy_grid(id);
    if(mp_grid_path(nav,ruta,x,y,dest_x,dest_y,false))ruta_indice=1;
    else {path_clear_points(ruta);ruta_indice=0;}
}
if(ruta_indice>=path_get_number(ruta)) {image_speed=0;exit;}
var _tx=path_get_point_x(ruta,ruta_indice),_ty=path_get_point_y(ruta,ruta_indice);
var _angle=point_direction(x,y,_tx,_ty);
var _speeds=[0.65,0.85,0.95,1.05];var _speed=_speeds[global.super.dificultad]*(estado=="patrulla"?0.65:1);
_speed=min(_speed,point_distance(x,y,_tx,_ty));
var _dx=lengthdir_x(_speed,_angle),_dy=lengthdir_y(_speed,_angle);
var _oldx=x,_oldy=y;
var _p=instance_place(x+_dx,y,obj_puerta_alan);
if(!place_meeting(x+_dx,y,obj_pared) && (_p==noone || _p.abierta) && !tlc_seguro(x+_dx,y))x+=_dx;
_p=instance_place(x,y+_dy,obj_puerta_alan);
if(!place_meeting(x,y+_dy,obj_pared) && (_p==noone || _p.abierta) && !tlc_seguro(x,y+_dy))y+=_dy;
if(point_distance(x,y,_tx,_ty)<2)ruta_indice++;
var _moving=x!=_oldx || y!=_oldy;
if(_moving) {
    mirada=point_direction(_oldx,_oldy,x,y);
    if(abs(_dx)>abs(_dy))sprite_index=_dx>0?spr_alan_walk_right:spr_alan_walk_left;
    else sprite_index=_dy>0?spr_alan_walk_down:spr_alan_walk_up;
}
image_speed=_moving?0.7:0;depth=-y;
