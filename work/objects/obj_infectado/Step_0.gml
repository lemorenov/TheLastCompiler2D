if(!tlc_simulacion() || vida<=0) {image_speed=0;exit;}
var _a=instance_find(obj_alan,0);if(!instance_exists(_a))exit;
if(enfriamiento>0)enfriamiento--;
if(arremetida_cd>0)arremetida_cd--;
// v1.1: mientras tiene agarrado a Alan, no se mueve (scr_tlc_supervivencia, tlc_agarre_*).
if(tlc_agarre_enemigo()==id){image_speed=0;exit;}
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
        // v1.1: lo agarra (hay que forcejear); si ya lo tiene otro, solo un zarpazo.
        if(!global.oculto && _dist<22 && tlc_linea_libre(x,y,_a.x,_a.y) && !tlc_agarre_iniciar(id))tlc_herir(14);
        enfriamiento=65;
    }
    exit;
}
if(_ve && _dist<19 && enfriamiento==0) {golpe=20;exit;}
// v1.1: la arremetida. A pocos pasos se lanza hacia Alan (2,6 px por fotograma durante 12 fotogramas).
if(arremetida>0) {
    arremetida--;
    var _lx=lengthdir_x(2.6,arremetida_dir),_ly=lengthdir_y(2.6,arremetida_dir);
    var _pa=instance_place(x+_lx,y,obj_puerta_alan);
    if(!place_meeting(x+_lx,y,obj_pared) && (_pa==noone || _pa.abierta) && !tlc_seguro(x+_lx,y))x+=_lx;
    _pa=instance_place(x,y+_ly,obj_puerta_alan);
    if(!place_meeting(x,y+_ly,obj_pared) && (_pa==noone || _pa.abierta) && !tlc_seguro(x,y+_ly))y+=_ly;
    mirada=arremetida_dir;image_speed=1;depth=-y;
    exit;
}
if(_ve && estado=="perseguir" && _dist<44 && _dist>=19 && enfriamiento==0 && arremetida_cd==0) {
    arremetida=12;arremetida_dir=point_direction(x,y,_a.x,_a.y);arremetida_cd=150;
    exit;
}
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
    else {
        // v1.1: sin ruta por la rejilla (su celda o la de destino rozan un mueble), no se queda clavado:
        // camina en linea recta hacia el destino, deslizandose por las paredes, y vuelve a intentarlo.
        path_clear_points(ruta);path_add_point(ruta,x,y,100);path_add_point(ruta,dest_x,dest_y,100);ruta_indice=1;
    }
}
if(ruta_indice>=path_get_number(ruta)) {image_speed=0;exit;}
var _tx=path_get_point_x(ruta,ruta_indice),_ty=path_get_point_y(ruta,ruta_indice);
var _angle=point_direction(x,y,_tx,_ty);
var _speed=tlc_enemy_velocidad(global.super.dificultad,estado);   // v1.1: persiguen casi tan rapido como Alan camina
if(tlc_mapa_activo() && variable_struct_exists(global.mapa_actual,"lentos"))_speed*=global.mapa_actual.lentos;   // v1.1: el lobby, mas lentos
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
