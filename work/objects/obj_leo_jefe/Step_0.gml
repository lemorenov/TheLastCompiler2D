if(vida<=0) {
    if(!tlc_llave("leo_derrotado")) {
        variable_struct_set(global.llaves,"leo_derrotado",true);
        tlc_leo_recompensa_spawn(x,y);
        tlc_cine_iniciar("leo_final");
        tlc_aviso("Leo ha caido. Recoge las llaves de tu carro.");
    }
    image_speed=0;exit;
}
if(!tlc_simulacion() || !tlc_llave("combate_leo")){image_speed=0;exit;}
// v1.1: al empezar el combate (tambien en cada reintento) Leo ruge un segundo sin moverse:
// el encuentro se dispara al quedar a la vista y Alan necesita margen para apartarse o apuntar.
if(!combate_iniciado){combate_iniciado=true;fase_leo="recuperar";reloj_leo=60;}
var _a=instance_find(obj_alan,0);if(!instance_exists(_a))exit;
if(fase_leo=="seguir") {
    estado="perseguir";dest_x=_a.x;dest_y=_a.y;memoria=150;
    event_inherited();
    reloj_leo--;
    var _dist=point_distance(x,y,_a.x,_a.y);
    if(reloj_leo<=0 && _dist>48 && _dist<210 && tlc_linea_libre(x,y,_a.x,_a.y)) {
        fase_leo="aviso";tlc_sonido("jefe");reloj_leo=45;golpe=0;
        direccion_carga=point_direction(x,y,_a.x,_a.y);
    }
} else if(fase_leo=="aviso") {
    image_speed=0;reloj_leo--;
    if(reloj_leo<=0){fase_leo="carga";reloj_leo=28;mirada=direccion_carga;}
} else if(fase_leo=="carga") {
    // Pasos de un pixel: nunca atravesar los coches/paredes durante la carga.
    var _pasos=global.super.dificultad>=2?4:3;
    for(var _i=0;_i<_pasos;_i++) {
        var _nx=x+lengthdir_x(1,direccion_carga),_ny=y+lengthdir_y(1,direccion_carga);
        if(place_meeting(_nx,_ny,obj_pared)) {reloj_leo=0;break;}
        x=_nx;y=_ny;
        if(point_distance(x,y,_a.x,_a.y)<21)tlc_herir(22);
    }
    depth=-y;image_speed=1;reloj_leo--;
    if(reloj_leo<=0){fase_leo="recuperar";reloj_leo=75;}
} else {
    image_speed=0;reloj_leo--;
    if(reloj_leo<=0){fase_leo="seguir";reloj_leo=vida<vida_maxima/2?100:150;replan=0;}
}
