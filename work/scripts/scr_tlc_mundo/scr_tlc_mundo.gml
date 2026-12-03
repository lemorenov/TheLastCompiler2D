function tlc_llave(_clave) {
    return variable_struct_exists(global.llaves,_clave) && variable_struct_get(global.llaves,_clave)==true;
}
function tlc_spawn_element(_key,_tipo,_x,_y,_label,_item="",_n=1,_dest="",_dx=0,_dy=0) {
    if (_tipo=="pickup" && variable_struct_exists(global.recogidos,_key)) return noone;
    return instance_create_depth(_x,_y,-_y,obj_tlc_elemento,
        {clave:_key,tipo:_tipo,etiqueta:_label,item:_item,cantidad:_n,destino_room:_dest,destino_x:_dx,destino_y:_dy});
}
function tlc_world_spawn() {
    // v1.1: las 21 rooms antiguas (oficina, Security, pasillo, escaleras, P4-P1 de 640 x 352 y parqueadero) ya no
    // existen; todo el recorrido es el mapa v2 y sus objetos los crea tlc_mapa_spawn.
    if(room==rm_direccion) {
        // 0.65: el despacho es una sala del mapa v2; sus objetos los crea tlc_mapa_spawn.
        variable_struct_set(global.llaves,"combate_director",false);
        tlc_spawn_director();
    }
    // Sótano del mapa v2: el encuentro con Leo se reinicia al entrar.
    if(room==rm_sotano) {
        // v1.1: Leo espera donde dice el mapa (parqueadero: carril norte, junto a la plaza 17).
        var _leo=(tlc_mapa_activo() && variable_struct_exists(global.mapa_actual,"leo"))?global.mapa_actual.leo:[584,776];
        variable_struct_set(global.llaves,"combate_leo",false);tlc_spawn_leo(_leo[0],_leo[1]);
        // Si Leo ya cayo y no recogiste sus cosas, siguen donde cayo.
        if(tlc_leo_derrotado()) {
            var _l=variable_struct_exists(global.enemigos,"leo_boss")?variable_struct_get(global.enemigos,"leo_boss"):undefined;
            var _ok=!is_undefined(_l) && variable_struct_exists(_l,"x") && is_real(_l.x) && variable_struct_exists(_l,"room") && _l.room=="rm_sotano";
            tlc_leo_recompensa_spawn(_ok?_l.x:_leo[0],_ok?_l.y:_leo[1]);
        }
    }
    if (room!=rm_inicio) variable_struct_set(global.visitados,room_get_name(room),true);
}
function tlc_cambiar_room(_name,_x,_y) {
    var _room=asset_get_index(_name);
    // v1.1: solo salas del mapa v2 (las rooms antiguas se quitaron).
    if (!tlc_mapa_es_nombre(_name) && _room!=rm_direccion) {tlc_aviso("Destino no disponible.");return;}
    if(_room==rm_direccion && (!tlc_llave("llave_archivo") || !tlc_llave("tarjeta_p3"))) {
        tlc_aviso("Acceso reservado: requiere la llave del archivo de Alan y la tarjeta de mantenimiento.");return;
    }
    tlc_snapshot_enemies();
    global.destino={x:_x,y:_y};global.cambio_room=true;
    global.recarga=0;global.oculto=false;global.escondite=noone;
    room_goto(_room);
}
function tlc_spawn_enemy(_key,_x,_y,_px,_py) {
    var _r=undefined;
    if (variable_struct_exists(global.enemigos,_key)) _r=variable_struct_get(global.enemigos,_key);
    if (!is_undefined(_r)) {if (_r.vida<=0) return;}
    // Older saves may place a living enemy inside newly solid furniture.
    if(!is_undefined(_r) && (_r.x<16 || _r.y<16 || _r.x>room_width-16 || _r.y>room_height-16   // v1.1: mapa rediseñado
        || collision_rectangle(_r.x-4,_r.y-3,_r.x+3,_r.y,obj_pared,false,true)!=noone))
        _r={vida:_r.vida,x:_x,y:_y,room:room_get_name(room)};
    return instance_create_depth(_x,_y,-_y,obj_infectado,
        {clave:_key,patrulla_x:_px,patrulla_y:_py,restore:_r});
}
function tlc_enemy_record(_e) {
    variable_struct_set(global.enemigos,_e.clave,{vida:_e.vida,x:_e.x,y:_e.y,room:room_get_name(room)});
}
function tlc_snapshot_enemies() {
    for(var _i=0;_i<instance_number(obj_infectado);_i++) tlc_enemy_record(instance_find(obj_infectado,_i));
}
function tlc_visto() {
    var _a=instance_find(obj_alan,0);if(!instance_exists(_a)) return false;
    for(var _i=0;_i<instance_number(obj_infectado);_i++) {
        var _e=instance_find(obj_infectado,_i);
        if(_e.vida<=0)continue;
        if(_e.clave=="leo_boss" && !tlc_llave("combate_leo"))continue;
        if(_e.clave=="director_boss" && !tlc_llave("combate_director"))continue;
        if(tlc_enemy_detecta(_e,_a))return true;
        if(_e.estado=="perseguir" && point_distance(_a.x,_a.y,_e.x,_e.y)<160 && tlc_linea_libre(_a.x,_a.y,_e.x,_e.y))return true;
    }
    return false;
}
function tlc_enemy_grid(_e) {
    mp_grid_clear_all(_e.nav);
    for(var _i=0;_i<instance_number(obj_pared);_i++) {
        var _p=instance_find(obj_pared,_i);
        mp_grid_add_rectangle(_e.nav,_p.bbox_left-4,_p.bbox_top-3,_p.bbox_right+4,_p.bbox_bottom+3);
    }
    for(var _i=0;_i<instance_number(obj_puerta_alan);_i++) {
        var _p=instance_find(obj_puerta_alan,_i);
        if(!_p.abierta)mp_grid_add_rectangle(_e.nav,_p.bbox_left-4,_p.bbox_top-3,_p.bbox_right+4,_p.bbox_bottom+3);
    }
}

function tlc_leo_derrotado() {
    if(!variable_struct_exists(global.enemigos,"leo_boss"))return false;
    return variable_struct_get(global.enemigos,"leo_boss").vida<=0;
}
function tlc_spawn_leo(_x=480,_y=96) {
    if(tlc_leo_derrotado())return;
    // Un intento nuevo siempre comienza con salud completa; una derrota persiste.
    instance_create_depth(_x,_y,-_y,obj_leo_jefe);
}
/// Lo que Leo deja al caer: las llaves del carro de Alan (necesarias) y su credencial (recompensa).
function tlc_leo_recompensa_spawn(_x,_y) {
    tlc_spawn_element("leo_llaves","pickup",_x-10,_y,"Recoger las llaves de tu carro","llaves_auto",1);
    tlc_spawn_element("leo_credencial","pickup",_x+10,_y,"Recoger la credencial de Leo","credencial_leo",1);
}
/// Credencial de Leo: documento con la foto del primer dia y recuerdo permanente en Extras.
function tlc_leo_credencial() {
    variable_struct_set(global.llaves,"credencial_leo",true);
    variable_struct_set(global.llaves,"leida_leo_credencial",true);
    tlc_perfil_init();
    if(!global.perfil.leo){global.perfil.leo=true;tlc_perfil_guardar();}
}
function tlc_salir_auto() {
    if(!tlc_leo_derrotado()) {
        tlc_aviso("No puedes salir aun: Leo sigue entre las columnas, al oeste. Acercate y resuelve el encuentro.");return false;
    }
    if(room==rm_sotano && !tlc_llave("llaves_auto")) {
        tlc_aviso("El carro esta cerrado. Leo tenia tus llaves: recogelas donde cayo.");return false;
    }
    tlc_snapshot_enemies();
    variable_struct_set(global.llaves,"campana_completada",true);
    global.cambio_room=true;global.input_locked=true;
    room_goto(rm_final);return true;
}

function tlc_director_derrotado() {
    if(!variable_struct_exists(global.enemigos,"director_boss"))return false;
    return variable_struct_get(global.enemigos,"director_boss").vida<=0;
}
function tlc_spawn_director() {
    if(tlc_director_derrotado()){tlc_momo_revisar();return;}
    instance_create_depth(480,96,-96,obj_director);
}

// Percepcion compartida por IA y escondites. Distancias en pixeles del mundo.
function tlc_enemy_tipo(_key) {
    if(_key=="p4_tecnico_02" || _key=="p2_tecnico_02" || _key=="p5_openplan_02" || _key=="p5_terraza_01" || _key=="p4_dc_01" || _key=="p4_noc_01" || _key=="p2_gal_02" || _key=="p1_ves_02")return "luz";
    if(_key=="p3_operador_02" || _key=="p1_guardia_01" || _key=="p5_pasillo_02" || _key=="p4_luc_01" || _key=="p3_bal_02" || _key=="p3_dep_01" || _key=="p3_hem_01" || _key=="p2_cuar_01" || _key=="p1_com_01" || _key=="p1_com_02" || _key=="p1_com_03" || _key=="p1_com_04")return "oido";
    return "normal";
}
function tlc_enemy_detecta(_e,_a) {
    if(global.oculto || tlc_seguro(_a.x,_a.y))return false;
    var _d=point_distance(_e.x,_e.y,_a.x,_a.y);
    if(!tlc_linea_libre(_e.x,_e.y,_a.x,_a.y))return false;
    if(_d<28)return true;
    if(_e.sentido=="oido")return false;
    if(_e.sentido=="luz" && global.super.linterna && global.super.luz
       && (global.super.dificultad!=3 || global.super.bateria>0)) {
        var _dir=point_direction(_a.x,_a.y-8,mouse_x,mouse_y);
        if(point_distance(_a.x,_a.y-8,_e.x,_e.y)<144
           && abs(angle_difference(_dir,point_direction(_a.x,_a.y-8,_e.x,_e.y)))<28
           && tlc_linea_libre(_a.x,_a.y-8,_e.x,_e.y))return true;
    }
    // v1.1 (Piso 1): bajo una luz de sensor encendida, Alan se ve desde mas lejos y con mas angulo.
    var _sf=tlc_sensor_factor(_a.x,_a.y);
    return _d<(_e.sentido=="luz"?56:156)*(1+0.6*_sf)
        && abs(angle_difference(_e.mirada,point_direction(_e.x,_e.y,_a.x,_a.y)))<75+30*_sf;
}
function tlc_enemy_oye(_e) {
    var _radio=global.ruido.radio*(_e.sentido=="oido"?1.5:1);
    _radio*=1-0.5*tlc_zumbido_factor(_e.x,_e.y,0);   // v1.1 (Piso 2): entre los racks tampoco ellos oyen bien
    return point_distance(_e.x,_e.y,global.ruido.x,global.ruido.y)<=_radio;
}
/// v1.1 (la amenaza): velocidad de Alan en px por fotograma. Caminar 1,7; con Shift, sigilo 0,9 (sin ruido);
/// con Espacio, correr 2,6 (pasos que se oyen de lejos). Los infectados persiguen a 1,45 en Normal: caminando
/// se escapa a duras penas; corriendo, sí, pero atrae a los demás.
function tlc_alan_velocidad(_sigilo,_correr) {
    if(_sigilo)return 0.9;
    if(_correr)return 2.6;
    return 1.7;
}
/// Velocidad de un infectado según la dificultad (0-3) y lo que hace.
function tlc_enemy_velocidad(_dificultad,_estado) {
    var _persigue=[1.15,1.45,1.6,1.8];
    var _v=_persigue[clamp(_dificultad,0,3)];
    if(_estado=="patrulla")return _v*0.45;
    if(_estado=="perseguir")return _v;
    return _v*0.75;   // investigar un ruido o buscar a Alan
}
function tlc_pasos(_a,_moving,_sigilo,_correr=false) {
    if(!_moving || _sigilo){_a.paso_reloj=0;return;}
    _a.paso_reloj--;
    if(_a.paso_reloj>0)return;
    _a.paso_reloj=_correr?12:18;tlc_sonido("paso");
    if(room==rm_sotano)tlc_sonido_vol("paso_eco",_correr?0.4:0.25);   // v1.1: el hormigon del parqueadero devuelve el eco
    // Un paso no sustituye un disparo o una alarma todavia activos. Corriendo, el radio casi se dobla.
    var _radio=_correr?176:96;
    _radio*=1-0.65*tlc_zumbido_factor(_a.x,_a.y,64);   // v1.1 (Piso 2): el zumbido de los servidores tapa tus pasos
    if(global.ruido.tiempo<=0 || global.ruido.radio<=_radio)tlc_ruido(_a.x,_a.y,_radio,_correr?28:20);
}
