function tlc_llave(_clave) {
    return variable_struct_exists(global.llaves,_clave) && variable_struct_get(global.llaves,_clave)==true;
}
function tlc_spawn_element(_key,_tipo,_x,_y,_label,_item="",_n=1,_dest="",_dx=0,_dy=0) {
    if (_tipo=="pickup" && variable_struct_exists(global.recogidos,_key)) return noone;
    return instance_create_depth(_x,_y,-_y,obj_tlc_elemento,
        {clave:_key,tipo:_tipo,etiqueta:_label,item:_item,cantidad:_n,destino_room:_dest,destino_x:_dx,destino_y:_dy});
}
function tlc_world_spawn() {
    if (room==rm_oficina_alan) {
        tlc_spawn_element("p5_oficina_salida","salida",416,304,"Ir a Security Room","",1,"rm_security",64,272);
    } else if (room==rm_security) {
        if(global.perfil.ak)tlc_spawn_element("sec_balas_ak","pickup",144,304,"Recoger municion AK x60","balas_ak",60);
        tlc_spawn_element("sec_volver","salida",48,304,"Volver a oficina","",1,"rm_oficina_alan",416,272);
        tlc_spawn_element("sec_pasillo","salida",592,288,"Ir al pasillo","",1,"rm_pasillo",48,272);
        tlc_spawn_element("sec_linterna","pickup",56,96,"Recoger linterna","linterna");
        tlc_spawn_element("sec_cuchillo","pickup",112,96,"Recoger cuchillo","cuchillo");
        tlc_spawn_element("sec_mapa","pickup",160,96,"Recoger plano del sector","mapa");
        tlc_spawn_element("sec_vendas","pickup",64,152,"Recoger vendas x3","cura",3);
        tlc_spawn_element("sec_guardar","guardar",112,208,"Guardar partida");
        tlc_spawn_element("sec_sofa","sofa",64,224,"Descansar / revisar objetivo");
        tlc_spawn_element("sec_ocultar","escondite",320,112,"Ocultarse en armario");
        tlc_spawn_element("sec_pistola","pickup",544,96,"Recoger pistola","pistola");
        tlc_spawn_element("sec_municion","pickup",496,112,"Recoger municion x16","balas",16);
        tlc_spawn_element("sec_bateria","pickup",128,152,"Recoger bateria","bateria");
        tlc_spawn_enemy("sec_infectado_01",416,240,560,240);
    } else if (room==rm_pasillo) {
        tlc_spawn_element("pas_volver","salida",48,304,"Volver a Security Room","",1,"rm_security",560,288);
        tlc_spawn_element("pas_ocultar","escondite",304,272,"Ocultarse tras estanteria");
        tlc_spawn_element("pas_botiquin","pickup",528,80,"Recoger botiquin","botiquin");
        tlc_spawn_element("pas_balas","pickup",528,288,"Recoger municion x16","balas",16);
        tlc_spawn_element("pas_nota","nota",576,160,"Leer nota de evacuacion");
        tlc_spawn_enemy("pas_infectado_01",288,96,496,96);
        tlc_spawn_enemy("pas_infectado_02",448,272,560,272);
        tlc_spawn_element("pas_escalera","salida",592,288,"Entrar a las escaleras","",1,"rm_escaleras",64,112);
    } else if(room==rm_escaleras) {
        tlc_spawn_element("esc_p5","salida",48,80,"Subir a P5 (escalera de servicio)","",1,"rm_p5",1608,856);
        tlc_spawn_element("esc_p4","salida",552,272,"Bajar a infraestructura P4","",1,"rm_infraestructura",64,272);
        tlc_spawn_element("esc_p3","salida",552,96,"Acceso P3 - Tarjeta de mantenimiento","",1,"rm_datos",64,272);
        tlc_spawn_element("esc_p2","salida",48,272,"Instalar fusible / Bajar a P2","",1,"rm_laboratorio",64,272);
        tlc_spawn_element("esc_director","salida",552,208,"Acceso reservado - Direccion","",1,"rm_direccion",64,272);
        tlc_spawn_element("esc_nota","nota",288,96,"Leer aviso de mantenimiento");
    } else if(room==rm_infraestructura) {
        tlc_spawn_element("p4_volver","salida",48,304,"Volver a las escaleras","",1,"rm_escaleras",528,272);
        tlc_spawn_element("p4_armario","escondite",64,208,"Ocultarse en armario");
        tlc_spawn_element("p4_vendas","pickup",240,288,"Recoger vendas x2","cura",2);
        tlc_spawn_element("p4_municion","pickup",80,80,"Recoger municion x8","balas",8);
        tlc_spawn_element("p4_tarjeta","pickup",560,80,"Recoger tarjeta de mantenimiento","tarjeta_p3");
        tlc_spawn_element("p4_bateria","pickup",560,208,"Recoger bateria","bateria");
        tlc_spawn_element("p4_informe","nota",560,288,"Leer informe de contencion");
        tlc_spawn_element("p4_ocultar","escondite",400,288,"Ocultarse tras equipo");
        tlc_spawn_enemy("p4_tecnico_01",224,96,256,272);
        tlc_spawn_enemy("p4_tecnico_02",560,256,400,80);
    } else if(room==rm_datos) {
        tlc_spawn_element("p3_volver","salida",48,304,"Volver a la escalera de servicio","",1,"rm_escaleras",528,96);
        tlc_spawn_element("p3_ocultar_o","escondite",64,208,"Ocultarse en archivo");
        tlc_spawn_element("p3_ocultar_e","escondite",400,288,"Ocultarse tras servidores");
        tlc_spawn_element("p3_balas","pickup",80,80,"Recoger municion x16","balas",16);
        tlc_spawn_element("p3_cura","pickup",240,288,"Recoger botiquin","botiquin");
        tlc_spawn_element("p3_escopeta","pickup",400,80,"Recoger escopeta","escopeta");
        tlc_spawn_element("p3_cartuchos","pickup",400,112,"Recoger cartuchos x8","cartuchos",8);

        tlc_spawn_element("p3_informe","nota",560,288,"Leer registro de incidentes");
        tlc_spawn_element("p3_guia","nota",240,96,"Leer ayuda SQL del administrador");
        tlc_spawn_enemy("p3_operador_01",256,128,256,272);
        tlc_spawn_enemy("p3_operador_02",592,240,400,80);
    } else if(room==rm_laboratorio) {
        tlc_spawn_element("p2_volver","salida",48,304,"Subir a P3 (escalera de servicio)","",1,"rm_p3",1592,760);
        tlc_spawn_element("p2_p1","salida",560,288,"Bajar a recepcion P1","",1,"rm_recepcion",64,272);
        tlc_spawn_element("p2_mp5","pickup",448,272,"Recoger MP5","mp5");
        tlc_spawn_element("p2_balas_mp5","pickup",432,304,"Recoger municion MP5 x48","balas_mp5",48);

        tlc_spawn_element("p2_balas","pickup",80,80,"Recoger municion x16","balas",16);
        tlc_spawn_element("p2_vendas","pickup",240,288,"Recoger vendas x2","cura",2);
        tlc_spawn_element("p2_cartuchos","pickup",560,224,"Recoger cartuchos x4","cartuchos",4);
        tlc_spawn_element("p2_bateria","pickup",400,80,"Recoger bateria","bateria");
        tlc_spawn_element("p2_escondite_o","escondite",64,208,"Ocultarse en armario");
        tlc_spawn_element("p2_escondite_e","escondite",400,288,"Ocultarse tras equipos");
        tlc_spawn_element("p2_nota","nota",240,96,"Leer protocolo de cierre");
        tlc_spawn_element("p2_llave_bloque","pickup",240,176,"Recoger llave { }","llave_bloque");
        tlc_spawn_enemy("p2_tecnico_01",256,112,256,272);
        tlc_spawn_enemy("p2_tecnico_02",592,240,400,80);
    } else if(room==rm_recepcion) {
        tlc_spawn_element("p1_volver","salida",48,304,"Subir al laboratorio P2","",1,"rm_laboratorio",560,272);
        tlc_spawn_element("p1_guardar","guardar",80,208,"Guardar en refugio de recepcion");
        tlc_spawn_element("p1_sofa","sofa",80,144,"Descansar / revisar objetivo");
        tlc_spawn_element("p1_cartuchos","pickup",112,112,"Recoger cartuchos x4","cartuchos",4);
        tlc_spawn_element("p1_cura","pickup",80,80,"Recoger botiquin","botiquin");
        tlc_spawn_element("p1_municion","pickup",240,288,"Recoger municion x16","balas",16);
        tlc_spawn_element("p1_magnum","pickup",560,112,"Recoger Magnum","magnum");
        tlc_spawn_element("p1_balas_magnum","pickup",560,144,"Recoger municion Magnum x6","balas_magnum",6);
        tlc_spawn_element("p1_balas_mp5","pickup",112,176,"Recoger municion MP5 x24","balas_mp5",24);

        tlc_spawn_element("p1_escondite","escondite",432,272,"Ocultarse tras el mostrador");
        tlc_spawn_element("p1_informe","nota",560,288,"Leer ultimo mensaje de Leo");
        tlc_spawn_element("p1_parking","salida",592,288,"Bajar al parqueadero","",1,"rm_parqueadero",64,272);
        tlc_spawn_element("p1_sofia","nota",144,80,"Leer mensaje de Sofia");
        tlc_spawn_element("p1_llave_punto_coma","pickup",144,144,"Recoger llave ;","llave_punto_coma");
        tlc_spawn_enemy("p1_guardia_01",256,80,432,80);
        tlc_spawn_enemy("p1_guardia_02",560,256,560,112);
    } else if(room==rm_parqueadero) {
        variable_struct_set(global.llaves,"combate_leo",false);
        tlc_spawn_element("park_volver","salida",48,304,"Subir al vestibulo (P1)","",1,"rm_p1",568,408);
        tlc_spawn_element("park_cuchillo","pickup",64,80,"Recoger cuchillo de emergencia","cuchillo");
        tlc_spawn_element("park_pistola","pickup",112,80,"Recoger pistola de seguridad","pistola");
        tlc_spawn_element("park_balas","pickup",80,128,"Recoger municion x48","balas",48);
        tlc_spawn_element("park_balas_mp5","pickup",144,128,"Recoger municion MP5 x24","balas_mp5",24);
        tlc_spawn_element("park_balas_magnum","pickup",144,176,"Recoger municion Magnum x3","balas_magnum",3);
        tlc_spawn_element("park_cura","pickup",80,176,"Recoger botiquin","botiquin");
        tlc_spawn_element("park_leo","encuentro",192,272,"Llamar a Leo");
        tlc_spawn_element("park_auto","auto",560,288,"Subir al carro / Plaza 17");
        tlc_spawn_leo();
    } else if(room==rm_direccion) {
        // 0.65: el despacho es una sala del mapa v2; sus objetos los crea tlc_mapa_spawn.
        variable_struct_set(global.llaves,"combate_director",false);
        tlc_spawn_director();
    }
    // Sótano del mapa v2: el encuentro se reinicia al entrar, igual que en el parqueadero antiguo.
    if(room==rm_sotano) {
        variable_struct_set(global.llaves,"combate_leo",false);tlc_spawn_leo(584,776);
        // Si Leo ya cayo y no recogiste sus cosas, siguen donde cayo.
        if(tlc_leo_derrotado()) {
            var _l=variable_struct_exists(global.enemigos,"leo_boss")?variable_struct_get(global.enemigos,"leo_boss"):undefined;
            var _ok=!is_undefined(_l) && variable_struct_exists(_l,"x") && is_real(_l.x) && variable_struct_exists(_l,"room") && _l.room=="rm_sotano";
            tlc_leo_recompensa_spawn(_ok?_l.x:1800,_ok?_l.y:840);
        }
    }
    tlc_momo_spawn();
    if (room!=rm_inicio) variable_struct_set(global.visitados,room_get_name(room),true);
}
function tlc_cambiar_room(_name,_x,_y) {
    var _room=asset_get_index(_name);
    if (!tlc_f2_extra(_name) && !tlc_mapa_es_nombre(_name) && _room!=rm_oficina_alan && _room!=rm_security && _room!=rm_pasillo && _room!=rm_escaleras && _room!=rm_infraestructura && _room!=rm_datos && _room!=rm_laboratorio && _room!=rm_recepcion && _room!=rm_parqueadero && _room!=rm_direccion) {tlc_aviso("Destino no disponible.");return;}
    if(tlc_f2_extra(_name)) {
        var _ix=tlc_f2_room_index(_name);
        if(_ix>=16 && !tlc_llave("fusible_p2")){tlc_aviso("Primero restaura la energia de P2.");return;}
        if(_name=="rm_hemeroteca" && !tlc_llave("tarjeta_p3")){tlc_aviso("Necesitas la tarjeta de P3.");return;}
        if(_name=="rm_vigilancia" && !tlc_llave("pase_recepcion")){tlc_aviso("Necesitas el pase de recepcion.");return;}
    }
    if(_room==rm_datos && !tlc_llave("tarjeta_p3")) {
        tlc_aviso("Acceso P3 bloqueado. Busca la tarjeta en el ala este de P4.");return;
    }
    if(_room==rm_laboratorio && !tlc_llave("fusible_p2")) {
        tlc_aviso("P2 sin alimentacion. Recupera el fusible del archivo P3.");return;
    }
    if(_room==rm_recepcion && !tlc_llave("pase_recepcion")) {
        tlc_aviso("Necesitas el pase de recepcion. Esta en cuarentena: laboratorio > enfermeria > cuarentena.");return;
    }
    if(_room==rm_parqueadero && !tlc_llave("llave_parqueadero") && !tlc_llave("monumento_activado")) {
        tlc_aviso("Necesitas la llave del parqueadero. Esta en vigilancia, al este de recepcion.");return;
    }
    if(_room==rm_direccion && (!tlc_llave("llave_archivo") || !tlc_llave("tarjeta_p3"))) {
        tlc_aviso("Acceso reservado: requiere la llave del archivo de Alan y la tarjeta de mantenimiento.");return;
    }
    if(_room==rm_laboratorio)variable_struct_set(global.llaves,"energia_p2",true);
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
    if(!is_undefined(_r) && collision_rectangle(_r.x-4,_r.y-3,_r.x+3,_r.y,obj_pared,false,true)!=noone)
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
    if(room==rm_security || room==rm_recepcion)mp_grid_add_rectangle(_e.nav,0,0,191,room_height-1);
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
    return _d<(_e.sentido=="luz"?56:156)
        && abs(angle_difference(_e.mirada,point_direction(_e.x,_e.y,_a.x,_a.y)))<75;
}
function tlc_enemy_oye(_e) {
    var _radio=global.ruido.radio*(_e.sentido=="oido"?1.5:1);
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
    // Un paso no sustituye un disparo o una alarma todavia activos. Corriendo, el radio casi se dobla.
    var _radio=_correr?176:96;
    if(global.ruido.tiempo<=0 || global.ruido.radio<=_radio)tlc_ruido(_a.x,_a.y,_radio,_correr?28:20);
}
