function tlc_super_reset() {
    tlc_combate_fx_reset();
    global.super = {vida:100, maxima:100, inv:array_create(12, undefined),
        arma:"ninguna", ninguna:true, cargador:0, linterna:false, luz:false, mapa:false,
        cuchillo:false, pistola:false, escopeta:false, cartuchos_cargados:0, linterna_plus:false,
        ak:false, cargador_ak:0, mp5:false, cargador_mp5:0, magnum:false, cargador_magnum:0, bateria:100, dificultad:1, semestre:9,
        tiempo:0, guardados:0};   // v1.1: para el rango del final (fotogramas jugados y partidas guardadas)
    global.recogidos = {};
    global.enemigos = {};
    global.visitados = {};
    global.ruido = {x:0, y:0, radio:0, tiempo:0, serial:0};
    global.panel = "";
    global.diario_pagina=0;global.diario_nota=0;
    global.oculto = false;
    global.escondite = noone;
    global.muerto = false;
    global.inv_cursor = 0;
    global.aviso = "";
    global.aviso_tiempo = 0;
    global.destino = undefined;
    global.invulnerable = 0;
    global.ataque_cd = 0;
    global.recarga = 0;
    global.trazo = 0;
    global.trazo_rayos=[];
    global.trazo_x = 0;
    global.trazo_y = 0;
    global.ultima_ranura = 0;
    global.cambio_room = false;
    global.pending_slot=0;global.confirmar_titulo=false;
    global.nota_titulo="";global.nota_texto="";global.nota_clave="";global.nota_pagina=0;global.inv_archivo_pagina=0;
    global.baul=array_create(24,undefined);global.baul_lado=0;global.baul_cursor=0;
    global.zonas_vistas={};
    global.inv_tab=0;global.inv_archivo=0;
    global.hud_vida_prev=100;global.hud_vida_reloj=0;global.hud_arma_prev="";global.hud_arma_reloj=0;
    global.objetivo_reloj=0;global.objetivo_etapa_vista=-1;
    global.punto_recuperacion=undefined;   // v1.1 (HU-19, SCRUM-24): donde reaparece Alan al morir
}
function tlc_combate_fx_reset() {
    global.combate_fx={impactos:[],herida:0,vacio:0,vacio_cd:0,disparo:0,angulo:0,cuchillo:false,retroceso:0,tajo:0,casquillos:[]};
}
function tlc_impacto(_x,_y,_fatal) {
    var _fx=global.combate_fx;
    // Shotgun pellets at one target share a marker, including its final state.
    for(var _i=0;_i<array_length(_fx.impactos);_i++) {
        var _p=_fx.impactos[_i];
        if(_p.x==_x && _p.y==_y){_p.t=10;_p.fatal=_p.fatal||_fatal;return;}
    }
    if(array_length(_fx.impactos)>=12) {
        for(var _i=1;_i<array_length(_fx.impactos);_i++)_fx.impactos[_i-1]=_fx.impactos[_i];
        array_resize(_fx.impactos,11);
    }
    _fx.impactos[array_length(_fx.impactos)]={x:_x,y:_y,t:10,fatal:_fatal};
}
function tlc_combate_fx_step() {
    var _fx=global.combate_fx;
    _fx.herida=max(0,_fx.herida-1);_fx.vacio=max(0,_fx.vacio-1);
    _fx.vacio_cd=max(0,_fx.vacio_cd-1);_fx.disparo=max(0,_fx.disparo-1);
    // 0.75: retroceso y tajo de las poses; casquillos que saltan, caen y rebotan.
    if(variable_struct_exists(_fx,"retroceso")){_fx.retroceso=max(0,_fx.retroceso-1);_fx.tajo=max(0,_fx.tajo-1);tlc_casquillos_step(_fx);}
    var _n=0;
    for(var _i=0;_i<array_length(_fx.impactos);_i++) {
        var _p=_fx.impactos[_i];_p.t--;
        if(_p.t>0){_fx.impactos[_n]=_p;_n++;}
    }
    array_resize(_fx.impactos,_n);
}
function tlc_arma_estado() {
    var _cfg=tlc_arma_config(global.super.arma);
    if(is_undefined(_cfg) || !variable_struct_get(global.super,global.super.arma))return "";
    if(global.recarga>0)return "Recargando...";
    if(variable_struct_get(global.super,_cfg.campo)>0)return "";
    return tlc_inv_count(_cfg.municion)>0?"VACIA - R recarga":"SIN MUNICION";
}
function tlc_arma_vacia() {
    if(global.combate_fx.vacio_cd>0)return;
    global.combate_fx.vacio=45;global.combate_fx.vacio_cd=30;
    var _cfg=tlc_arma_config(global.super.arma);
    tlc_aviso(!is_undefined(_cfg) && tlc_inv_count(_cfg.municion)>0?"Cargador vacio. Pulsa R para recargar.":"Sin municion compatible. Cambia de arma con Q.");
    // Audible feedback only: no AI noise, damage, ammunition or cooldown mutation.
    tlc_sonido("error");
}
/// 0.75: casquillo expulsado por el arma (en coordenadas del mundo).
function tlc_casquillo(_x,_y,_xs) {
    var _fx=global.combate_fx;
    if(!variable_struct_exists(_fx,"casquillos"))return;
    if(array_length(_fx.casquillos)>=16)array_delete(_fx.casquillos,0,1);
    array_push(_fx.casquillos,{x:_x,y:_y,vx:-_xs*(0.6+random(0.6)),vy:-1.4-random(0.6),suelo:_y+8+irandom(4),t:40});
}
function tlc_casquillos_step(_fx) {
    var _n=0;
    for(var _i=0;_i<array_length(_fx.casquillos);_i++) {
        var _c=_fx.casquillos[_i];_c.t--;
        _c.vy+=0.18;_c.x+=_c.vx;_c.y+=_c.vy;
        if(_c.y>_c.suelo){_c.y=_c.suelo;_c.vy=-_c.vy*0.35;_c.vx*=0.5;}
        if(_c.t>0){_fx.casquillos[_n]=_c;_n++;}
    }
    array_resize(_fx.casquillos,_n);
}
/// Efectos del disparo de Alan v2: fogonazo grande en la boca del canon, en el angulo de la pose.
function tlc_fogonazo_draw(_a) {
    var _fx=global.combate_fx;
    if(_fx.disparo<=0 || _fx.cuchillo)return;
    var _p=tlc_alan2_arma_punto(_a,"boca"),_arma=global.super.arma;
    var _e=(_arma=="escopeta" || _arma=="ak" || _arma=="magnum")?1.3:1;
    draw_sprite_ext(spr_tlc_fogonazo,clamp(3-_fx.disparo,0,2),_p.x,_p.y,_e,_e,_p.angulo,c_white,1);
}
function tlc_combate_fx_draw(_a) {
    if(global.panel!="" || global.ui_owner!=noone || global.popup_objeto_activo || global.pausa || global.oculto || global.muerto)return;
    var _fx=global.combate_fx;
    if(variable_struct_exists(_fx,"casquillos")) {
        draw_set_color(make_color_rgb(214,170,72));
        for(var _i=0;_i<array_length(_fx.casquillos);_i++){var _c=_fx.casquillos[_i];draw_rectangle(round(_c.x),round(_c.y),round(_c.x)+1,round(_c.y),false);}
    }
    var _v2=tlc_alan2_activo() && tlc_alan2_armado_visible(_a);
    if(_v2)tlc_fogonazo_draw(_a);   // el tajo del cuchillo ya va dibujado en la pose
    if(_fx.disparo>0 && !_v2) {
        draw_set_color(_fx.cuchillo?c_silver:c_yellow);
        var _tip=tlc_armed_tip(_a),_x=_tip.x,_y=_tip.y;
        if(_fx.cuchillo) {
            draw_line(_a.x+lengthdir_x(17,_fx.angulo-30),_a.y-15+lengthdir_y(17,_fx.angulo-30),_x,_y);
            draw_line(_x,_y,_a.x+lengthdir_x(17,_fx.angulo+30),_a.y-15+lengthdir_y(17,_fx.angulo+30));
        } else {
            draw_line(_x-3,_y,_x+3,_y);draw_line(_x,_y-3,_x,_y+3);
        }
    }
    for(var _i=0;_i<array_length(_fx.impactos);_i++) {
        var _p=_fx.impactos[_i],_yy=_p.y-10;
        draw_set_alpha(_p.t/10);draw_set_color(_p.fatal?make_color_rgb(227,143,88):make_color_rgb(222,223,182));
        draw_line(_p.x-4,_yy-4,_p.x-1,_yy-1);draw_line(_p.x+1,_yy+1,_p.x+4,_yy+4);
        draw_line(_p.x-4,_yy+4,_p.x-1,_yy+1);draw_line(_p.x+1,_yy-1,_p.x+4,_yy-4);
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_combate_fx_hud() {
    if(global.panel!="" || global.pausa || global.muerto)return;
    var _t=global.combate_fx.herida;
    if(_t>0) {
        draw_set_color(make_color_rgb(158,48,43));draw_set_alpha(0.45*_t/18);
        draw_rectangle(0,0,5,360,false);draw_rectangle(634,0,640,360,false);
        draw_rectangle(0,354,640,360,false);
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_aviso(_texto) { global.aviso = _texto; global.aviso_tiempo = 180; }
function tlc_item_nombre(_item) {
    switch (_item) {
        case "ak": return "AK";
        case "balas_ak": return "Municion AK";
        case "mp5": return "MP5";
        case "magnum": return "Magnum";
        case "escopeta": return "Escopeta";
        case "pistola": return "Pistola";
        case "cuchillo": return "Cuchillo";
        case "mapa": return "Plano del edificio";
        case "linterna": return "Linterna";
        case "tarjeta_p3": return "Tarjeta de mantenimiento";
        case "fusible_p2": return "Fusible de emergencia";
        case "pase_recepcion": return "Pase de recepcion";
        case "llave_parqueadero": return "Llave del parqueadero";
        case "cura": return "Venda";
        case "botiquin": return "Botiquin";
        case "balas": return "Municion pistola";
        case "cartuchos": return "Cartuchos escopeta";
        case "balas_mp5": return "Municion MP5";
        case "balas_magnum": return "Municion Magnum";
        case "bateria": return "Bateria";
        case "disco": return "Disco de respaldo";
        case "kit_puenteo": return "Kit de puenteo";
        case "linterna_plus": return "Linterna tactica";
        case "libro_hackeos": return "Compendio de los profesores";
        case "llaves_auto": return "Llaves de tu carro";
        case "credencial_leo": return "Credencial de Leo";
        // v1.1: llaves y modulos de la campana (mismos nombres que tlc_f2_key_name)
        case "llave_archivo": return "Llave del archivo";
        case "llave_punto_coma": return "Llave ;";
        case "llave_bloque": return "Llave { }";
        case "llave_numeral": return "Llave #";
        case "llave_hemeroteca": return "Llave del archivo general";
        case "llave_estudio": return "Llave de la zona de estudio";
        case "modulo_red": return "Modulo de nucleo RED";
        case "modulo_datos": return "Modulo de nucleo DATOS";
        case "modulo_logica": return "Modulo de nucleo LOGICA";
    }
    // v1.1: llaves sueltas de tlc_f2_keys con su nombre (antes salia "Obtenido: llave_vigilancia"). Sin llamar a
    // tlc_f2_key_name, que a su vez cae aqui: seria una recursion infinita.
    var _k=tlc_f2_keys();for(var _i=0;_i<array_length(_k);_i++)if(_k[_i][1]==_item)return _k[_i][4];
    return _item;
}
function tlc_item_limite(_item) {
    switch (_item) { case "balas": return 24; case "cartuchos": return 8; case "balas_ak": return 60; case "balas_mp5": return 48; case "balas_magnum": return 6; case "cura": return 3; case "disco": return 5; case "kit_puenteo": return 3; default: return 2; }
}
// Operacion atomica: comprobar capacidad completa antes de tocar las pilas.
function tlc_inv_add(_item, _cantidad) {
    var _max = tlc_item_limite(_item), _espacio = 0;
    for (var _i=0; _i<12; _i++) {
        var _slot=global.super.inv[_i];
        if (is_undefined(_slot)) _espacio+=_max;
        else if (_slot.item==_item) _espacio+=_max-_slot.n;
    }
    if (_espacio<_cantidad) return false;
    for (var _pass=0; _pass<2; _pass++) {
        for (var _i=0; _i<12 && _cantidad>0; _i++) {
            var _slot=global.super.inv[_i];
            if (_pass==0 && !is_undefined(_slot)) {
                if (_slot.item==_item) {
                    var _n=min(_cantidad,_max-_slot.n); _slot.n+=_n; _cantidad-=_n;
                }
            } else if (_pass==1 && is_undefined(_slot)) {
                var _n=min(_cantidad,_max);
                global.super.inv[_i]={item:_item,n:_n};_cantidad-=_n;
            }
        }
    }
    return true;
}
function tlc_inv_count(_item) {
    var _n=0;
    for (var _i=0; _i<12; _i++) {
        var _s=global.super.inv[_i];
        if (!is_undefined(_s)) { if (_s.item==_item) _n+=_s.n; }
    }
    return _n;
}
function tlc_inv_take(_item,_cantidad) {
    if (tlc_inv_count(_item)<_cantidad) return false;
    for (var _i=0; _i<12 && _cantidad>0; _i++) {
        var _s=global.super.inv[_i];
        if (!is_undefined(_s)) {
            if (_s.item==_item) {
                var _n=min(_cantidad,_s.n);_s.n-=_n;_cantidad-=_n;
                if (_s.n==0) global.super.inv[_i]=undefined;
            }
        }
    }
    return true;
}
function tlc_usar_slot(_i) {
    var _s=global.super.inv[_i]; if (is_undefined(_s)) {tlc_aviso("Esta casilla esta vacia.");return;}
    var _vida_antes=global.super.vida;
    if (_s.item=="cura" || _s.item=="botiquin") {
        if (global.super.vida>=global.super.maxima) {tlc_aviso("Ya tienes toda la salud.");return;}
        global.super.vida=min(global.super.maxima,global.super.vida+(_s.item=="cura"?ceil(global.super.maxima/3):global.super.maxima));
        tlc_aviso(tlc_item_nombre(_s.item)+": +"+string(global.super.vida-_vida_antes)+" salud. Salud actual: "+string(global.super.vida)+".");
    } else if (_s.item=="bateria") {
        if (!global.super.linterna) {tlc_aviso("Necesitas encontrar la linterna. Bateria conservada.");return;}
        if(global.super.bateria>=100) {tlc_aviso("La bateria ya esta completa. Objeto conservado.");return;}
        global.super.bateria=100;
        tlc_aviso("Bateria reemplazada. Carga: 100%.");
    } else if (_s.item=="disco") {tlc_aviso("Se consume al guardar en un portatil (Dificil y Profesional).");return;
    } else if (_s.item=="kit_puenteo") {tlc_aviso("Usalo en una cerradura electronica: pulsa K en la terminal.");return;
    } else {tlc_aviso("R recarga el arma equipada fuera del inventario.");return;}
    _s.n--;if (_s.n==0) global.super.inv[_i]=undefined;
}
function tlc_simulacion() {
    return global.menu=="juego" && !global.pausa && !global.muerto
        && global.panel=="" && !global.popup_objeto_activo && !global.cambio_room;
}
function tlc_seguro(_x,_y) { return tlc_mapa_segura(); }
function tlc_linea_libre(_x1,_y1,_x2,_y2) {
    if (collision_line(_x1,_y1,_x2,_y2,obj_pared,false,true)!=noone) return false;
    for (var _i=0;_i<instance_number(obj_puerta_alan);_i++) {
        var _p=instance_find(obj_puerta_alan,_i);
        if (!_p.abierta && collision_line(_x1,_y1,_x2,_y2,_p,false,true)!=noone) return false;
    }
    return true;
}
function tlc_ruido(_x,_y,_radio,_duracion) {
    global.ruido={x:_x,y:_y,radio:_radio,tiempo:_duracion,serial:global.ruido.serial+1};
}
function tlc_herir(_cantidad) {
    var _a=instance_find(obj_alan,0);
    if (!instance_exists(_a) || global.invulnerable>0 || global.muerto || tlc_seguro(_a.x,_a.y)) return;
    var _factor=[0.6,1,1.35,1.65];
    global.super.vida=max(0,global.super.vida-ceil(_cantidad*_factor[global.super.dificultad]*(tlc_armadura_activa()?0.7:1)));
    global.invulnerable=60;global.combate_fx.herida=18;tlc_sonido("herida");
    if (global.super.vida==0) {
        global.muerto=true;global.input_locked=true;global.recarga=0;
        global.pending_slot=0;tlc_ranuras_actualizar();
        if (instance_exists(global.ui_owner)) global.ui_owner.terminal_abierta=false;
        global.ui_owner=noone;global.terminal_portatil_abierta=false;
    }
}
// ---------------------------------------------------------------------------
// v1.1 (HU-19, SCRUM-24): reaparecer en un punto seguro conservando el avance de la sesion.
// El punto es la ultima sala segura en la que entro Alan (o donde se cargo la partida); antes de llegar a la
// primera, su oficina del Piso 3. Al reaparecer se conservan llaves, puertas, objetos y objetivos; solo se
// recupera parte de la salud. Cargar una ranura sigue disponible en la pantalla de muerte.
// ---------------------------------------------------------------------------
function tlc_recuperacion_salud() {return 50;}
/// Room Start: recuerda el punto de recuperacion (llamado despues de colocar a Alan).
function tlc_recuperacion_registrar(_a,_nombre,_segura) {
    if(!instance_exists(_a))return false;
    var _sin_punto=!variable_global_exists("punto_recuperacion") || is_undefined(global.punto_recuperacion);
    if(!_segura && !(_sin_punto && _nombre=="rm_piso3"))return false;
    global.punto_recuperacion={room:_nombre,x:_a.x,y:_a.y};
    return true;
}
function tlc_recuperacion_hay() {
    return variable_global_exists("punto_recuperacion") && !is_undefined(global.punto_recuperacion);
}
/// Nombre legible del punto ("Sala segura / Piso 2", "Garita del parqueadero", "tu oficina del Piso 3").
function tlc_recuperacion_lugar() {
    if(!tlc_recuperacion_hay())return "";
    var _n=global.punto_recuperacion.room;
    if(_n=="rm_piso3")return "tu oficina del Piso 3";
    var _d=tlc_mapa_get(_n);
    return tlc_ranura_lugar(_n,is_undefined(_d)?"":_d.piso);
}
/// Pantalla de muerte, tecla C: vuelve al punto de recuperacion sin perder el avance.
function tlc_reaparecer() {
    if(!global.muerto || !tlc_recuperacion_hay())return false;
    var _p=global.punto_recuperacion,_r=asset_get_index(_p.room);
    if(_r<0)return false;
    tlc_snapshot_enemies();   // los infectados siguen donde estaban; los jefes vuelven con salud completa al entrar
    global.super.vida=tlc_recuperacion_salud();
    global.muerto=false;global.agarre=undefined;global.oculto=false;global.escondite=noone;
    global.recarga=0;global.panel="";global.pending_slot=0;
    global.destino={x:_p.x,y:_p.y};global.cambio_room=true;global.input_locked=true;global.entrada_usada=true;
    tlc_aviso("Reapareces en "+tlc_recuperacion_lugar()+". Conservas tu avance; salud "+string(tlc_recuperacion_salud())+".");
    if(_r==room)room_restart(); else room_goto(_r);   // morir en el Piso 3 antes de la primera sala segura
    return true;
}
function tlc_combate(_a) {
    if (global.input_locked || global.oculto) return;
    if (keyboard_check_pressed(ord("F")) && global.super.linterna) global.super.luz=!global.super.luz;
    if(keyboard_check_pressed(ord("Q")))tlc_siguiente_arma();
    if(keyboard_check_pressed(ord("0"))){global.super.arma="ninguna";global.recarga=0;}   // 0.75: guardar el arma
    var _accesos=["cuchillo","pistola","escopeta","mp5","magnum","ak"];
    for(var _slot=0;_slot<6;_slot++) {
        if(keyboard_check_pressed(ord(string(_slot+1))) && variable_struct_get(global.super,_accesos[_slot])) {
            global.super.arma=_accesos[_slot];global.recarga=0;
        }
    }
    if(global.super.arma=="ninguna")return;   // 0.75: sin arma no se ataca (solo se camina)
    if(keyboard_check_pressed(ord("R")))tlc_recarga_iniciar();
    if(global.super.arma=="escopeta" && mouse_check_button_pressed(mb_left) && global.ataque_cd<=0) {
        if(global.super.cartuchos_cargados>0)tlc_escopeta_disparar(_a,point_direction(_a.x,_a.y,mouse_x,mouse_y));
        else if(global.recarga<=0)tlc_arma_vacia();
        return;
    }
    var _disparo=(global.super.arma=="mp5" || global.super.arma=="ak")?mouse_check_button(mb_left):mouse_check_button_pressed(mb_left);
    if (!_disparo || global.ataque_cd>0 || global.recarga>0) return;
    if(global.super.arma=="escopeta")return;
    global.trazo_rayos=[];
    var _cfg=tlc_arma_config(global.super.arma);
    var _gun=!is_undefined(_cfg);
    if(!variable_struct_get(global.super,global.super.arma))return;
    if(_gun && variable_struct_get(global.super,_cfg.campo)<=0) {
        if(mouse_check_button_pressed(mb_left))tlc_arma_vacia();
        return;
    }
    var _dir=point_direction(_a.x,_a.y,mouse_x,mouse_y);
    var _range=_gun?_cfg.alcance:27;
    var _hit=noone,_nearest=_range+1;
    for (var _i=0;_i<instance_number(obj_infectado);_i++) {
        var _e=instance_find(obj_infectado,_i);
        if (_e.vida<=0) continue;
        if(_e.object_index==obj_leo_jefe && !tlc_llave("combate_leo"))continue;
        if(_e.object_index==obj_director && !tlc_llave("combate_director"))continue;
        var _dist=point_distance(_a.x,_a.y,_e.x,_e.y);
        var _angle=abs(angle_difference(_dir,point_direction(_a.x,_a.y,_e.x,_e.y)));
        var _arc=_gun?max(3,radtodeg(arctan2(7,max(1,_dist)))):45;
        if (_dist<=_range && _dist<_nearest && _angle<=_arc && tlc_linea_libre(_a.x,_a.y,_e.x,_e.y)) {_hit=_e;_nearest=_dist;}
    }
    if (_gun) {variable_struct_set(global.super,_cfg.campo,variable_struct_get(global.super,_cfg.campo)-1);tlc_ruido(_a.x,_a.y,_cfg.ruido,90);}
    else tlc_ruido(_a.x,_a.y,60,20);
    tlc_sonido(_gun?(global.super.arma=="magnum"?"magnum":"pistola"):"cuchillo");
    global.combate_fx.disparo=3;global.combate_fx.angulo=_dir;global.combate_fx.cuchillo=!_gun;
    global.ataque_cd=_gun?_cfg.intervalo:32;
    tlc_pose_disparo(_a,_gun);
    // Trazo acotado por la primera pared, sin dibujar a traves de obstaculos.
    var _end=0;
    for (var _r=4;_r<=min(_range,_nearest);_r+=4) {
        if (!tlc_linea_libre(_a.x,_a.y,_a.x+lengthdir_x(_r,_dir),_a.y+lengthdir_y(_r,_dir))) break;
        _end=_r;
    }
    global.trazo=6;global.trazo_x=_a.x+lengthdir_x(_end,_dir);global.trazo_y=_a.y+lengthdir_y(_end,_dir);
    if (instance_exists(_hit)) {
        _hit.vida=max(0,_hit.vida-(_gun?_cfg.dano:22));_hit.aturdido=_gun?_cfg.aturdir:18;
        _hit.dest_x=_a.x;_hit.dest_y=_a.y;_hit.estado="perseguir";
        if (_hit.vida==0) {_hit.estado="derrotado";_hit.image_speed=0;}
        tlc_impacto(_hit.x,_hit.y,_hit.vida<=0);
        tlc_enemy_record(_hit);
    }
}

/// 0.75: arranca la animacion de la pose (retroceso o tajo) y suelta un casquillo.
function tlc_pose_disparo(_a,_gun) {
    var _fx=global.combate_fx;
    if(!variable_struct_exists(_fx,"retroceso"))return;
    if(!_gun){_fx.tajo=10;return;}
    _fx.retroceso=6;
    if(global.super.arma=="magnum" || !tlc_alan2_activo() || !tlc_alan2_armado_visible(_a))return;   // el revolver no expulsa
    var _p=tlc_alan2_arma_punto(_a,"casquillo");
    tlc_casquillo(_p.x,_p.y,_p.angulo>90 && _p.angulo<270?-1:1);
}
function tlc_siguiente_arma() {
    // 0.75: Q recorre tambien "sin arma" (manos libres).
    var _armas=["ninguna","cuchillo","pistola","escopeta","mp5","magnum","ak"];
    var _tiene=[true,global.super.cuchillo,global.super.pistola,global.super.escopeta,global.super.mp5,global.super.magnum,global.super.ak];
    var _actual=0;
    for(var _i=0;_i<7;_i++)if(_armas[_i]==global.super.arma)_actual=_i;
    for(var _j=1;_j<=7;_j++) {
        var _idx=_actual+_j;if(_idx>=7)_idx-=7;
        if(_tiene[_idx]){global.super.arma=_armas[_idx];global.recarga=0;return;}
    }
}
function tlc_recarga_iniciar() {
    if(global.recarga>0)return;
    var _c=tlc_arma_config(global.super.arma);
    if(is_undefined(_c) || !variable_struct_get(global.super,global.super.arma))return;
    if(variable_struct_get(global.super,_c.campo)<_c.capacidad && tlc_inv_count(_c.municion)>0)global.recarga=_c.recarga;
}
function tlc_recarga_step() {
    if(global.recarga<=0)return;
    global.recarga--;
    if(global.recarga>0)return;
    var _c=tlc_arma_config(global.super.arma);
    if(is_undefined(_c) || !variable_struct_get(global.super,global.super.arma))return;
    var _actual=variable_struct_get(global.super,_c.campo);
    var _n=min(_c.capacidad-_actual,tlc_inv_count(_c.municion));
    if(global.super.arma=="escopeta")_n=min(1,_n);
    if(_n>0 && tlc_inv_take(_c.municion,_n)){variable_struct_set(global.super,_c.campo,_actual+_n);tlc_sonido("recarga");}
    if(global.super.arma=="escopeta" && _actual+_n<_c.capacidad && tlc_inv_count(_c.municion)>0)global.recarga=_c.recarga;
}
function tlc_escopeta_dano(_distancia) {return max(6,round(18*(1-_distancia/160)));}
function tlc_escopeta_disparar(_a,_dir) {
    if(!global.super.escopeta || global.super.cartuchos_cargados<=0 || global.ataque_cd>0)return false;
    global.recarga=0;global.super.cartuchos_cargados--;
    global.combate_fx.disparo=3;global.combate_fx.angulo=_dir;global.combate_fx.cuchillo=false;
    global.ataque_cd=52;global.trazo=7;global.trazo_rayos=[];
    tlc_pose_disparo(_a,true);
    tlc_ruido(_a.x,_a.y,340,120);tlc_sonido("escopeta");
    // Cinco rayos: cada perdigon golpea al primer enemigo visible en su trayectoria.
    for(var _pellet=0;_pellet<5;_pellet++) {
        var _angulo=_dir+(_pellet-2)*6,_hit=noone,_distancia=113;
        for(var _i=0;_i<instance_number(obj_infectado);_i++) {
            var _e=instance_find(obj_infectado,_i);
            if(_e.vida<=0)continue;
            if(_e.object_index==obj_leo_jefe && !tlc_llave("combate_leo"))continue;
        if(_e.object_index==obj_director && !tlc_llave("combate_director"))continue;
            var _d=point_distance(_a.x,_a.y,_e.x,_e.y);
            var _arc=max(3,radtodeg(arctan2(7,max(1,_d))));
            if(_d<=112 && _d<_distancia && abs(angle_difference(_angulo,point_direction(_a.x,_a.y,_e.x,_e.y)))<=_arc
                && tlc_linea_libre(_a.x,_a.y,_e.x,_e.y)) {_hit=_e;_distancia=_d;}
        }
        var _fin=0;
        for(var _r=4;_r<=min(112,_distancia);_r+=4) {
            if(!tlc_linea_libre(_a.x,_a.y,_a.x+lengthdir_x(_r,_angulo),_a.y+lengthdir_y(_r,_angulo)))break;
            _fin=_r;
        }
        global.trazo_rayos[_pellet]={x:_a.x+lengthdir_x(_fin,_angulo),y:_a.y+lengthdir_y(_fin,_angulo)};
        if(instance_exists(_hit)) {
            _hit.vida=max(0,_hit.vida-tlc_escopeta_dano(_distancia));_hit.aturdido=24;
            _hit.dest_x=_a.x;_hit.dest_y=_a.y;_hit.estado="perseguir";
            if(_hit.vida==0){_hit.estado="derrotado";_hit.image_speed=0;}
            tlc_impacto(_hit.x,_hit.y,_hit.vida<=0);
        tlc_enemy_record(_hit);
        }
    }
    return true;
}

function tlc_arma_config(_arma) {
    switch(_arma) {
        case "pistola":return {campo:"cargador",municion:"balas",capacidad:8,recarga:70,dano:34,intervalo:20,alcance:200,aturdir:18,ruido:280};
        case "escopeta":return {campo:"cartuchos_cargados",municion:"cartuchos",capacidad:5,recarga:36,dano:0,intervalo:52,alcance:112,aturdir:24,ruido:340};
        case "ak":return {campo:"cargador_ak",municion:"balas_ak",capacidad:30,recarga:100,dano:15,intervalo:8,alcance:208,aturdir:3,ruido:340};
        case "mp5":return {campo:"cargador_mp5",municion:"balas_mp5",capacidad:24,recarga:95,dano:8,intervalo:6,alcance:176,aturdir:2,ruido:300};
        case "magnum":return {campo:"cargador_magnum",municion:"balas_magnum",capacidad:6,recarga:105,dano:75,intervalo:70,alcance:224,aturdir:20,ruido:360};
    }
    return undefined;
}
function tlc_arma_hud() {
    var _arma=global.super.arma,_c=tlc_arma_config(_arma);
    if(_arma=="ninguna")return "SIN ARMA";
    if(is_undefined(_c))return "CUCHILLO";
    return string_upper(_arma)+" "+string(variable_struct_get(global.super,_c.campo))+" / "+string(tlc_inv_count(_c.municion));
}

function tlc_inv_ordenar() {
    var _seleccion=global.super.inv[global.inv_cursor];
    var _new=array_create(12,undefined),_n=0,_antes=0;
    for(var _i=0;_i<12;_i++) {
        var _s=global.super.inv[_i];
        if(is_undefined(_s))continue;
        _antes++;
        var _resto=_s.n,_limite=tlc_item_limite(_s.item);
        for(var _j=0;_j<_n && _resto>0;_j++) {
            if(_new[_j].item!=_s.item)continue;
            var _mover=min(_resto,_limite-_new[_j].n);
            _new[_j].n+=_mover;_resto-=_mover;
        }
        if(_resto>0){_new[_n]={item:_s.item,n:_resto};_n++;}
    }
    global.super.inv=_new;
    // A merged stack no longer has its own slot: select the same item type.
    if(!is_undefined(_seleccion)) {
        for(var _i=0;_i<_n;_i++) {
            if(_new[_i].item==_seleccion.item){global.inv_cursor=_i;break;}
        }
    }
    tlc_aviso("Mochila organizada. Casillas libres: "+string(12-_n)+" / 12. Liberadas: "+string(_antes-_n)+".");
}
function tlc_inv_detalle(_i) {
    var _s=global.super.inv[_i];
    if(is_undefined(_s))return "Espacio libre para objetos.";
    if(_s.item=="cura" || _s.item=="botiquin") {
        var _recupera=min(global.super.maxima-global.super.vida,_s.item=="cura"?ceil(global.super.maxima/3):global.super.maxima);
        return _recupera<=0?"Salud completa: se conserva el objeto.":"ENTER: recuperar "+string(_recupera)+" de salud.";
    }
    if(_s.item=="disco")return "Disco de respaldo: se consume al guardar en Dificil o Profesional.";
    if(_s.item=="kit_puenteo")return "Kit de puenteo: fuerza una cerradura electronica sin responder (K en la terminal). La respuesta queda en ARCHIVOS.";
    if(_s.item=="bateria")return !global.super.linterna?"Necesitas encontrar la linterna.":(global.super.bateria>=100?"Bateria completa: se conserva el objeto.":"ENTER: restaurar la bateria al 100%.");
    switch(_s.item) {
        case "balas":return "Pistola: equipa el arma y pulsa R fuera de la mochila.";
        case "cartuchos":return "Escopeta: recarga cartuchos uno a uno con R.";
        case "balas_mp5":return "MP5: equipa el arma y pulsa R fuera de la mochila.";
        case "balas_magnum":return "Magnum: equipa el arma y pulsa R fuera de la mochila.";
        case "balas_ak":return "AK: equipa el arma y pulsa R fuera de la mochila.";
    }
    return tlc_item_nombre(_s.item);
}

function tlc_inv_capacidad(_item) {
    var _limite=tlc_item_limite(_item),_total=0;
    for(var _i=0;_i<12;_i++) {
        var _s=global.super.inv[_i];
        if(is_undefined(_s))_total+=_limite;
        else if(_s.item==_item)_total+=max(0,_limite-_s.n);
    }
    return _total;
}
function tlc_recogida_aviso(_item,_cantidad,_ok) {
    if(_ok)return "Obtenido: "+tlc_item_nombre(_item)+(_cantidad>1?" x"+string(_cantidad):"");
    return "No cabe el lote de "+string(_cantidad)+". Capacidad para este objeto: "+string(tlc_inv_capacidad(_item))+". Sigue en el suelo.";
}

function tlc_refugio_mensaje(_x,_y) {
    if(!tlc_seguro(_x,_y))return "";
    if(tlc_mapa_segura())return global.mapa_actual.nombre+" | E: portatil y baul";
    return "SALA SEGURA | Guarda en el portatil con E";
}

// ========================================
// v1.1 (la amenaza): el agarre
// Un infectado que alcanza a Alan lo sujeta. Alan no puede moverse ni disparar: tiene unos segundos para soltarse
// pulsando E, Espacio o el clic varias veces. Si se suelta, el infectado queda aturdido y Alan solo recibe un
// arañazo; si no, lo muerde. global.agarre: undefined o {enemigo, f (fotogramas que quedan), fuerza, necesaria}.
// ========================================
function tlc_agarre_init() {if(!variable_global_exists("agarre"))global.agarre=undefined;}
function tlc_agarre_activo() {tlc_agarre_init();return !is_undefined(global.agarre);}
function tlc_agarre_enemigo() {return tlc_agarre_activo()?global.agarre.enemigo:noone;}
/// Lo que hace falta para soltarse según la dificultad: [pulsaciones, fotogramas].
function tlc_agarre_reglas(_dificultad) {
    var _p=[4,6,8,9],_f=[100,80,70,60],_d=clamp(_dificultad,0,3);
    return [_p[_d],_f[_d]];
}
/// El infectado _e alcanza a Alan. Devuelve false si no puede agarrarlo (ya está agarrado, invulnerable o muerto).
function tlc_agarre_iniciar(_e) {
    tlc_agarre_init();
    if(!is_undefined(global.agarre) || global.invulnerable>0 || global.muerto)return false;
    var _r=tlc_agarre_reglas(global.super.dificultad);
    global.agarre={enemigo:_e,f:_r[1],fuerza:0,necesaria:_r[0]};
    tlc_sonido("herida");
    return true;
}
/// Un fotograma del agarre (obj_alan). _empuje: pulsó E, Espacio o clic. Devuelve "suelto", "mordido" o "".
function tlc_agarre_paso(_empuje) {
    if(!tlc_agarre_activo())return "";
    var _g=global.agarre;
    if(_empuje)_g.fuerza++;
    _g.f--;
    if(_g.fuerza>=_g.necesaria){tlc_agarre_soltar(true);return "suelto";}
    if(_g.f<=0){tlc_agarre_soltar(false);return "mordido";}
    return "";
}
/// Termina el agarre: _libre, Alan se soltó (arañazo de 6); si no, mordisco de 28. El infectado queda aturdido.
function tlc_agarre_soltar(_libre) {
    var _g=global.agarre;
    global.agarre=undefined;
    if(is_undefined(_g))return;
    tlc_herir(_libre?6:28);
    if(instance_exists(_g.enemigo)) {
        // Retrocede y tarda en volver: da tiempo a huir (sin esto, un Alan quieto encadenaba mordiscos).
        _g.enemigo.aturdido=_libre?70:50;
        _g.enemigo.enfriamiento=150;
        _g.enemigo.arremetida_cd=180;
        _g.enemigo.golpe=0;
        _g.enemigo.arremetida=0;
    }
    global.invulnerable=max(global.invulnerable,90);
}
/// Aviso en pantalla mientras dura el agarre: qué pulsar y cuánto falta.
function tlc_agarre_hud() {
    if(!tlc_agarre_activo())return;
    var _g=global.agarre,_gw=display_get_gui_width(),_gh=display_get_gui_height();
    var _t=floor(current_time/120)%2;
    draw_set_halign(fa_center);draw_set_valign(fa_top);
    draw_set_alpha(0.75);draw_set_color(c_black);draw_rectangle(_gw/2-150,_gh-96,_gw/2+150,_gh-50,false);draw_set_alpha(1);
    draw_set_color(_t==0?make_color_rgb(230,70,60):make_color_rgb(255,200,190));
    draw_text(_gw/2,_gh-92,"TE TIENE AGARRADO");
    draw_set_color(make_color_rgb(225,214,170));
    draw_text_transformed(_gw/2,_gh-76,"Pulsa E, Espacio o clic sin parar",0.8,0.8,0);
    var _w=200,_x0=_gw/2-_w/2;
    draw_set_color(make_color_rgb(60,20,20));draw_rectangle(_x0,_gh-60,_x0+_w,_gh-55,false);
    draw_set_color(make_color_rgb(200,190,160));draw_rectangle(_x0,_gh-60,_x0+_w*min(1,_g.fuerza/_g.necesaria),_gh-55,false);
    draw_set_halign(fa_left);draw_set_color(c_white);
}
