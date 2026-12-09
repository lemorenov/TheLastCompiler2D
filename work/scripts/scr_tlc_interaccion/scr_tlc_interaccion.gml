/// Solo el gestor escribe la seleccion, en Begin Step.
function tlc_candidato(_inst, _alan) {
    if (_inst.object_index==obj_tlc_elemento) {
        if(_inst.tipo=="director" || _inst.tipo=="encuentro")return 1000000;   // 0.82: el jefe no se activa con E
        var _d=point_distance(_alan.x,_alan.y,_inst.x,_inst.y);
        if((_inst.item=="momo" || _inst.tipo=="secreto" || _inst.tipo=="pared_secreta") && (_d>18 || !tlc_elemento_oculto_visible(_inst)))return 1000000;
        return _d<=26 && tlc_linea_libre(_alan.x,_alan.y,_inst.x,_inst.y)?_d:1000000;
    }
    var _px = clamp(_alan.x, _inst.bbox_left, _inst.bbox_right);
    var _py = clamp(_alan.y, _inst.bbox_top, _inst.bbox_bottom);
    var _rango = 24;
    if (_inst.object_index == obj_pc_alan) {
        var _desk = instance_nearest(_inst.x, _inst.y, obj_escritorio_alan);
        if (!instance_exists(_desk)) return 1000000;
        _px = clamp(_alan.x, _desk.bbox_left, _desk.bbox_right);
        _py = _desk.bbox_bottom + 3;
        _rango = 20;
        if (_alan.y < _desk.bbox_bottom) return 1000000;
    }
    if (_inst.object_index == obj_cajon_llave) {
        _py = _inst.bbox_bottom + 3;
        if (_alan.y < _inst.bbox_bottom - 2) return 1000000;
    }
    var _dist = point_distance(_alan.x, _alan.y, _px, _py);
    if (_dist > _rango) return 1000000;
    if (collision_line(_alan.x, _alan.y, _px, _py, obj_pared, false, true) != noone)
        return 1000000;
    return _dist;
}

// ------------------------------------------------------------------------------------------
// 0.77: easter egg. En la sala de rayos sellada de P2 vaga un fantasma. Al acercarse, susurra y se
// desvanece; no vuelve a aparecer en la partida (llave "fantasma_p2").
// ------------------------------------------------------------------------------------------
function tlc_fantasma_step(_e) {
    if(tlc_llave("fantasma_p2")){instance_destroy(_e);return;}
    if(!variable_instance_exists(_e,"fase"))_e.fase=0;
    if(_e.fase>0) {
        _e.fase++;
        if(_e.fase>=90){variable_struct_set(global.llaves,"fantasma_p2",true);instance_destroy(_e);}
        return;
    }
    if(!tlc_simulacion() || !instance_exists(obj_alan))return;
    if(point_distance(obj_alan.x,obj_alan.y,_e.x,_e.y)<56) {
        _e.fase=1;tlc_sonido("secreto");
        tlc_aviso("Una figura palida flota junto a la camilla. Susurra: \"no fue un accidente\"... y se desvanece.");
    }
}
function tlc_fantasma_draw(_e) {
    if(tlc_llave("fantasma_p2"))return;
    var _f=variable_instance_exists(_e,"fase")?_e.fase:0;
    var _a=(_f>0?max(0,1-_f/90):1)*(0.45+0.15*sin(current_time/300));
    var _x=_e.x,_y=_e.y-10+2*sin(current_time/450);
    draw_set_alpha(_a);
    // Sabana: cabeza redonda, cuerpo y bajo ondulado; ojos huecos.
    draw_set_color(make_color_rgb(225,232,240));draw_circle(_x,_y-10,7,false);
    draw_rectangle(_x-7,_y-10,_x+7,_y+8,false);
    for(var _i=0;_i<4;_i++)draw_circle(_x-5+_i*3.4,_y+8+((_i+floor(current_time/200)) & 1),2,false);
    draw_set_color(make_color_rgb(20,24,30));draw_rectangle(_x-4,_y-12,_x-2,_y-9,false);draw_rectangle(_x+2,_y-12,_x+4,_y-9,false);
    draw_set_alpha(1);draw_set_color(c_white);
}

function tlc_take(_inst, _key) {
    if (global.panel!="" || global.muerto || global.oculto || global.cambio_room || global.entrada_usada || global.pausa || global.menu != "juego"
        || global.popup_objeto_activo) return false;
    if (global.ui_owner != noone && global.ui_owner != _inst) return false;
    if (global.ui_owner == noone && global.interaccion_objetivo != _inst) return false;
    if (!keyboard_check_pressed(_key)) return false;
    global.entrada_usada = true;
    return true;
}

function tlc_ui_open(_inst) {
    global.ui_owner = _inst;
    global.terminal_portatil_abierta = true;
    _inst.terminal_abierta = true;
    _inst.respuesta_hack="";keyboard_string="";
    if(!variable_instance_exists(_inst,"fallos")){_inst.fallos=0;_inst.ultimo_fallo=-100000;}
    global.input_locked = true;
}
function tlc_ui_close(_inst) {
    _inst.terminal_abierta = false;
    if (global.ui_owner == _inst) global.ui_owner = noone;
    global.terminal_portatil_abierta = false;
    global.input_locked = true; // No mover en el mismo frame de cierre.
}

function tlc_hack_modo(_reto) {
    return variable_struct_exists(_reto,"modo") ? _reto.modo : "seleccion";
}
/// Compara respuestas escritas con tolerancia: sin mayusculas ni tildes, espacios repetidos, espacios junto
/// a simbolos ni punto y coma final. Espejo de normalizar() en tools/generar_hackeos.py.
function tlc_hack_normalizar(_texto) {
    var _s=string_lower(string_trim(_texto));
    // Tildes y enes por su codigo Unicode (el archivo se mantiene en ASCII).
    var _tildes=[[chr(225),"a"],[chr(233),"e"],[chr(237),"i"],[chr(243),"o"],[chr(250),"u"],[chr(252),"u"],[chr(241),"n"],
        [chr(193),"a"],[chr(201),"e"],[chr(205),"i"],[chr(211),"o"],[chr(218),"u"],[chr(220),"u"],[chr(209),"n"]];
    for(var _i=0;_i<array_length(_tildes);_i++)_s=string_replace_all(_s,_tildes[_i][0],_tildes[_i][1]);
    _s=string_replace_all(_s,"\"","'");
    while(string_pos("  ",_s)>0) _s=string_replace_all(_s,"  "," ");
    var _simbolos=",;()=<>+-*/[]{}:!&|";
    for(var _i=1;_i<=string_length(_simbolos);_i++) {
        var _c=string_char_at(_simbolos,_i);
        _s=string_replace_all(string_replace_all(_s," "+_c,_c),_c+" ",_c);
    }
    while(string_length(_s)>0 && string_char_at(_s,string_length(_s))==";")_s=string_trim(string_copy(_s,1,string_length(_s)-1));
    return _s;
}
function tlc_hack_evaluar(_reto,_opcion,_texto) {
    var _modo=tlc_hack_modo(_reto);
    if(_modo=="seleccion")return _opcion==_reto.correcta;
    if(_modo=="orden")return _texto==_reto.solucion;
    var _t=tlc_hack_normalizar(_texto);
    if(_t==tlc_hack_normalizar(_reto.solucion))return true;
    if(variable_struct_exists(_reto,"acepta"))
        for(var _i=0;_i<array_length(_reto.acepta);_i++)if(_t==tlc_hack_normalizar(_reto.acepta[_i]))return true;
    return false;
}
/// Marco de la terminal (el mismo que dibuja tlc_hack_draw) y sus botones para el ratón (v1.1).
function tlc_hack_marco() {
    var _gw=display_get_gui_width(),_gh=display_get_gui_height();
    var _w=600,_h=336,_px=(_gw-_w)/2,_py=(_gh-_h)/2,_tx=_px+20,_tw=_w-40,_by=_py+304;
    return {px:_px,py:_py,tx:_tx,tw:_tw,
        principal:[_tx,_by,_tx+170,_by+22],   // ENTER: iniciar, validar o continuar
        kit:[_tx+180,_by,_tx+330,_by+22],      // K: kit de puenteo
        borrar:[_tx+340,_by,_tx+430,_by+22],   // Retroceso (ordenar)
        cerrar:[_tx+_tw-130,_by,_tx+_tw,_by+22]};
}
function tlc_hack_boton(_b) {return tlc_raton_boton(_b[0],_b[1],_b[2],_b[3]);}
function tlc_hack_step() {
    var _modo=tlc_hack_modo(reto_hack),_mc=tlc_hack_marco(),_raton_ok=false;
    // E pertenece al texto mientras se responde en la terminal.
    if (tlc_take(id, vk_escape) || tlc_raton_atras() || tlc_hack_boton(_mc.cerrar) || (!(_modo=="terminal" && pantalla_hack==1) && tlc_take(id,ord("E")))) {
        keyboard_string="";
        if(tlc_presion_en_curso(id)){tlc_presion_llega(id,112);tlc_aviso("Sales de la terminal... y los pasos siguen acercandose.");}   // v1.1
        tlc_ui_close(id);
        return;
    }
    if(tlc_presion_step(id))return;   // v1.1: hackeo con presion (si llega el infectado, se cierra la terminal)
    if (pantalla_hack == 1) {
        if(_modo=="terminal") {
            keyboard_string=string_copy(keyboard_string,1,96);
            respuesta_hack=keyboard_string;
        } else {
            // Ratón (v1.1): clic en una opción = su número; clic en la opción ya elegida = validar.
            var _fr=tlc_clic_opcion_hack(_mc,array_length(reto_hack.opciones));
            if(_fr>0 && _modo=="seleccion" && opcion_hack==_fr)_raton_ok=true;
            for (var _i = 1; _i <= array_length(reto_hack.opciones); _i++) {
                if (tlc_take(id, ord(string(_i))) || _fr==_i) {
                    if(_modo=="orden") {
                        if(string_pos(string(_i),respuesta_hack)==0)respuesta_hack+=string(_i);
                    } else if(!tlc_hack_descartada(reto_hack,_i)) opcion_hack=_i;
                    mensaje_hack="";
                }
            }
            if(_modo=="orden" && (tlc_take(id,vk_backspace) || tlc_hack_boton(_mc.borrar))) {
                respuesta_hack=string_copy(respuesta_hack,1,max(0,string_length(respuesta_hack)-1));
                mensaje_hack="";
            }
            respuesta_hack=tlc_hack_fijar(reto_hack,respuesta_hack);   // 0.76: pasos fijados por la ayuda
        }
    }
    // 0.76: kit de puenteo. Fuerza la cerradura sin responder (antes de empezar, o si no hay que escribir).
    if(pantalla_hack<2 && !(pantalla_hack==1 && _modo=="terminal") && tlc_inv_count("kit_puenteo")>0 && (tlc_take(id,ord("K")) || tlc_hack_boton(_mc.kit))) {
        tlc_inv_take("kit_puenteo",1);tlc_hack_registrar(reto_hack);reto_hack.puenteada=true;
        tlc_hack_abrir();tlc_aviso("Kit de puenteo usado. Quedan "+string(tlc_inv_count("kit_puenteo"))+".");
        return;
    }
    if(tlc_hack_boton(_mc.principal) || (pantalla_hack==2 && tlc_raton_clic()))_raton_ok=true;
    if (!tlc_take(id, vk_enter) && !_raton_ok) return;
    switch (pantalla_hack) {
        case 0:
            pantalla_hack=1;respuesta_hack=tlc_hack_fijar(reto_hack,"");keyboard_string="";opcion_hack=0;
            tlc_presion_iniciar(id);   // v1.1
            break;
        case 1:
            var _vacia=_modo=="seleccion" ? opcion_hack==0 : string_length(string_trim(respuesta_hack))==0;
            if(_vacia || (_modo=="orden" && string_length(respuesta_hack)!=array_length(reto_hack.opciones))) {
                mensaje_hack="Completa tu respuesta antes de validar.";
                return;
            }
            if (tlc_hack_evaluar(reto_hack,opcion_hack,respuesta_hack)) {
                tlc_hack_abrir();
            } else {
                // Los intentos viajan con el reto guardado en la puerta: las pistas no se reinician al cerrar.
                if(variable_struct_exists(reto_hack,"intentos"))reto_hack.intentos++;
                tlc_hack_registrar(reto_hack);   // 0.76: queda en ARCHIVOS para repasar
                mensaje_hack = tlc_hack_error(reto_hack,opcion_hack,respuesta_hack);
                if(variable_struct_exists(reto_hack,"intentos") && reto_hack.intentos==3) {
                    var _ayuda=tlc_hack_simplificar(reto_hack);
                    if(_ayuda!=""){mensaje_hack=_ayuda+(variable_struct_exists(reto_hack,"pista")?" Pista: "+reto_hack.pista:"");opcion_hack=0;respuesta_hack=tlc_hack_fijar(reto_hack,"");keyboard_string="";}
                }
                if(tlc_presion_en_curso(id)){presion_t=max(1,presion_t-5*game_get_speed(gamespeed_fps));mensaje_hack+=" El reloj pierde 5 s.";}   // v1.1
                if(current_time-ultimo_fallo>20000)fallos=0;
                fallos++;ultimo_fallo=current_time;tlc_sonido(fallos>=2?"alarma":"error");
                tlc_ruido(x,y,fallos>=2?240:96,fallos>=2?360:60);
                tlc_aviso(fallos>=2?"ALARMA: los infectados investigan. ESC para salir.":"Error: se ha emitido una senal de ruido.");
            }
            break;
        case 2: tlc_ui_close(id); break;
    }
}

/// Opción bajo un clic en la terminal (1..n), o 0. Filas de tlc_hack_draw: y = py + 154 + i * 19.
function tlc_clic_opcion_hack(_mc,_n) {
    if(!tlc_raton_clic())return 0;
    var _f=tlc_raton_fila(_mc.tx-6,_mc.py+152,_mc.tx+_mc.tw,19,18,_n);
    return _f+1;
}
// Interfaz comun para cerraduras y cajones. GUI de referencia: 640 x 360 (v1.1).
function tlc_hack_draw() {
    if(global.panel!="" || global.muerto || global.oculto || global.menu!="juego" || global.pausa || global.popup_objeto_activo)return;
    if(global.ui_owner!=noone && global.ui_owner!=id)return;
    draw_set_halign(fa_left);draw_set_valign(fa_top);draw_set_alpha(1);
    draw_set_color(c_white);
    if(!terminal_abierta) {
        if(jugador_cerca) {
            var _msg="E - Hackear cerradura";
            if(object_index==obj_cajon_llave) {
                var _cf=variable_instance_exists(id,"botin") && !is_undefined(botin) && botin.caja;
                _msg=_cf?(saqueado?"Caja fuerte vacia":(desbloqueado?"E - Abrir caja fuerte":"E - Hackear caja fuerte"))
                    :(saqueado?"Cajon vacio":(desbloqueado?"E - Revisar cajon":"E - Hackear cajon"));
            }
            else if(!bloqueada)_msg=abierta?"E - Cerrar puerta":"E - Abrir puerta";
            draw_set_halign(fa_center);
            draw_text(display_get_gui_width()/2,display_get_gui_height()-30,_msg);
        }
        draw_set_halign(fa_left);return;
    }
    var _gw=display_get_gui_width(),_gh=display_get_gui_height();
    var _w=600,_h=336,_px=(_gw-_w)/2,_py=(_gh-_h)/2,_tx=_px+20,_tw=_w-40;
    draw_set_color(c_black);draw_set_alpha(.65);draw_rectangle(0,0,_gw,_gh,false);draw_set_alpha(1);
    draw_set_color(make_color_rgb(7,15,17));draw_roundrect(_px,_py,_px+_w,_py+_h,false);
    draw_set_color(make_color_rgb(75,159,132));draw_roundrect(_px,_py,_px+_w,_py+_h,true);
    draw_set_color(c_lime);draw_text(_tx,_py+10,"ALAN_OS / ACCESO SEGURO");
    // v1.1: hackeo con presion: borde rojo que late y, en la cabecera, la barra de lo que tarda en llegar.
    if(tlc_presion_en_curso(id) && pantalla_hack==1) {
        var _f=presion_t/max(1,presion_total),_late=0.35+0.35*abs(sin(current_time/(120+280*_f)));
        draw_set_color(make_color_rgb(170,30,26));draw_set_alpha(_late);
        for(var _k=0;_k<4;_k++)draw_rectangle(_k,_k,_gw-1-_k,_gh-1-_k,true);
        draw_set_alpha(1);
        var _bx=_tx+232,_bw=_px+_w-80-_bx;
        draw_set_color(make_color_rgb(230,70,60));draw_text_transformed(_bx,_py+4,"ALGO SE ACERCA POR EL PASILLO",0.7,0.7,0);
        draw_set_color(make_color_rgb(150,30,26));draw_rectangle(_bx,_py+18,_bx+_bw,_py+25,true);
        tlc_visual_rect(_bx+1,_py+19,max(0,(_bw-2)*_f),6,200,40,34);
        draw_set_color(make_color_rgb(230,70,60));
        draw_text_transformed(_bx+_bw+6,_py+15,string(ceil(presion_t/max(1,game_get_speed(gamespeed_fps))))+" s",0.8,0.8,0);
    }
    var _tema=variable_struct_exists(reto_hack,"tema")?reto_hack.tema:"Logica";
    if(variable_struct_exists(reto_hack,"nivel"))_tema+="  |  "+tlc_hack_nivel_nombre(reto_hack.nivel);
    if(variable_struct_exists(reto_hack,"materia"))_tema+="  |  Sem. "+string(tlc_banco_semestre(reto_hack.materia));
    draw_set_color(c_white);
    if(pantalla_hack==0) {
        draw_text(_tx,_py+50,"Cerradura conectada");
        draw_set_color(c_aqua);draw_text_ext(_tx,_py+74,_tema,17,_tw);   // 0.73: nombres de la malla largos
        draw_set_color(c_white);
        draw_text_ext(_tx,_py+116,"Resuelve el diagnostico para desbloquear. Los errores emiten ruido y pueden atraer infectados.",17,_tw);
        draw_set_color(c_lime);draw_text(_tx,_py+230,"ENTER - Iniciar diagnostico");
        if(tlc_inv_count("kit_puenteo")>0){draw_set_color(make_color_rgb(225,200,120));draw_text(_tx,_py+254,"K - Usar kit de puenteo (tienes "+string(tlc_inv_count("kit_puenteo"))+")");}
    } else if(pantalla_hack==1) {
        var _modo=tlc_hack_modo(reto_hack),_n=array_length(reto_hack.opciones);
        var _etiqueta=_modo=="seleccion"?"Seleccion multiple":(_modo=="orden"?"Ordenar":"Respuesta escrita");
        // v1.1: el nombre de la materia puede ser largo: la modalidad va en la misma linea solo si cabe.
        var _cab=_tema+"  |  "+_etiqueta;
        if(string_width(_cab)>_tw)_cab=_tema;
        draw_set_color(c_aqua);draw_text(_tx,_py+32,_cab);
        draw_set_color(c_white);draw_text_ext(_tx,_py+52,reto_hack.pregunta,16,_tw);
        if(_modo=="terminal") {
            draw_set_color(make_color_rgb(22,43,39));draw_rectangle(_tx,_py+156,_tx+_tw,_py+206,false);
            draw_set_color(c_lime);
            var _visible=respuesta_hack;
            if(string_length(_visible)>130)_visible="..."+string_copy(_visible,string_length(_visible)-129,130);
            draw_text_ext(_tx+6,_py+162,"> "+_visible+"_",16,_tw-12);
            draw_set_color(c_white);draw_text(_tx,_py+214,"Escribe tu respuesta / Retroceso - Borrar");
        } else {
            var _sol=variable_struct_exists(reto_hack,"intentos") && reto_hack.intentos>=4;
            for(var _i=0;_i<_n;_i++) {
                var _desc=tlc_hack_descartada(reto_hack,_i+1);
                draw_set_color(_desc?make_color_rgb(70,80,78):((_modo=="seleccion" && opcion_hack==_i+1)?c_lime:c_white));
                draw_text(_tx,_py+154+_i*19,string(_i+1)+") "+reto_hack.opciones[_i]+(_desc?"   [descartada]":""));
                if(_sol && _modo=="seleccion" && _i+1==reto_hack.correcta){draw_set_color(make_color_rgb(225,200,120));draw_text(_tx-14,_py+154+_i*19,">");}
            }
            draw_set_color(c_aqua);
            draw_text(_tx,_py+232,_modo=="orden"?"Orden: "+respuesta_hack+"  | 1-"+string(_n)+" o clic, en orden | Retroceso borra":"1-"+string(_n)+" o clic - Seleccionar (clic otra vez: validar)");
            // v1.1: la opción bajo el ratón se resalta.
            var _fh=tlc_raton_fila(_tx-6,_py+152,_tx+_tw,19,18,_n);
            if(_fh>=0 && !tlc_hack_descartada(reto_hack,_fh+1)){draw_set_alpha(0.18);draw_set_color(c_lime);draw_rectangle(_tx-6,_py+152+_fh*19,_tx+_tw,_py+170+_fh*19,false);draw_set_alpha(1);}
        }
        // Compendio de los profesores (sala secreta de P1): muestra la solucion de cada cerradura.
        if(object_index!=obj_cajon_llave && tlc_llave("libro_hackeos")) {
            draw_set_color(make_color_rgb(225,200,120));draw_text_ext(_tx,_py+252,"COMPENDIO: "+tlc_hack_respuesta(reto_hack),16,_tw);
        }
        draw_set_color(c_yellow);draw_text_ext(_tx,_py+272,mensaje_hack,16,_tw);
    } else {
        draw_set_color(c_lime);draw_text(_tx,_py+60,"ACCESO AUTORIZADO");
        draw_set_color(c_white);
        if(variable_struct_exists(reto_hack,"puenteada") && reto_hack.puenteada)draw_text_ext(_tx,_py+92,"Cerradura puenteada. Respuesta: "+tlc_hack_respuesta(reto_hack)+" (guardada en ARCHIVOS).",17,_tw);
        else draw_text(_tx,_py+92,"Cerradura desbloqueada.");
        draw_text_ext(_tx,_py+124,tlc_hack_explicacion(reto_hack),17,_tw);
        draw_set_color(c_lime);draw_text(_tx,_py+250,"ENTER - Continuar");
    }
    // v1.1: el pie son botones (teclado o clic). Mismas cajas que tlc_hack_marco.
    var _mc=tlc_hack_marco();
    var _txt_principal=pantalla_hack==0?"ENTER - Iniciar":(pantalla_hack==1?"ENTER - Validar":"ENTER - Continuar");
    tlc_boton_dibujar(_mc.principal[0],_mc.principal[1],_mc.principal[2],_mc.principal[3],_txt_principal,tlc_raton_en(_mc.principal[0],_mc.principal[1],_mc.principal[2],_mc.principal[3]));
    if(pantalla_hack<2 && !(pantalla_hack==1 && tlc_hack_modo(reto_hack)=="terminal") && tlc_inv_count("kit_puenteo")>0)
        tlc_boton_dibujar(_mc.kit[0],_mc.kit[1],_mc.kit[2],_mc.kit[3],"K - Kit puenteo",tlc_raton_en(_mc.kit[0],_mc.kit[1],_mc.kit[2],_mc.kit[3]));
    if(pantalla_hack==1 && tlc_hack_modo(reto_hack)=="orden")
        tlc_boton_dibujar(_mc.borrar[0],_mc.borrar[1],_mc.borrar[2],_mc.borrar[3],"Borrar",tlc_raton_en(_mc.borrar[0],_mc.borrar[1],_mc.borrar[2],_mc.borrar[3]));
    tlc_boton_dibujar(_mc.cerrar[0],_mc.cerrar[1],_mc.cerrar[2],_mc.cerrar[3],"ESC - Cerrar",tlc_raton_en(_mc.cerrar[0],_mc.cerrar[1],_mc.cerrar[2],_mc.cerrar[3]));
    draw_set_color(c_white);draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
}

/// Cerradura o cajon abiertos (respuesta correcta o kit de puenteo).
function tlc_hack_abrir() {
    if (object_index == obj_cajon_llave) {
        desbloqueado = true;
        registro_contenedor.desbloqueado = true;
    } else {
        bloqueada = false;
        abierta = true;
        tlc_puerta_sync();
    }
    tlc_sonido("hack_ok");
    if(tlc_presion_en_curso(id)){tlc_presion_llega(id,128);tlc_aviso("La puerta se abre. Entra y cierrala: algo viene por el pasillo.");}   // v1.1
    pantalla_hack = 2;mensaje_hack="";keyboard_string="";
}
function tlc_puerta_step() {
    jugador_cerca = global.interaccion_objetivo == id;
    if (global.menu != "juego" || global.pausa || global.popup_objeto_activo) return;
    if (aviso_frames > 0) aviso_frames--;
    if (terminal_abierta) { tlc_hack_step(); return; }
    if (!tlc_take(id, ord("E"))) return;
    var _antes=abierta;
    if (bloqueada) {
        if (tipo_puerta == "electronica") {
            tlc_ui_open(id);
            pantalla_hack = 0;
            opcion_hack = 0;
            mensaje_hack = "";
        } else {
            var _tiene = variable_struct_exists(global.llaves, llave_necesaria);
            if (_tiene) _tiene = variable_struct_get(global.llaves, llave_necesaria);
            if (_tiene) { bloqueada = false; abierta = true; }
            else aviso_frames = 90;
        }
    } else if (!abierta) abierta = true;
    else if (!place_meeting(x, y, obj_alan)) abierta = false;
    tlc_puerta_sync();
    if(abierta!=_antes)tlc_sonido("puerta");
}

function tlc_hack_explicacion(_reto) {
    if(variable_struct_exists(_reto,"explicacion"))return _reto.explicacion;
    switch(_reto.pregunta) {
        case "Se requiere energia Y codigo.":return "AND (&&) exige que energia y codigo sean verdaderos. Una sola condicion no basta.";
        case "Basta tarjeta O PIN valido.":return "OR (||) acepta que al menos una condicion sea verdadera: tarjeta, PIN o ambas.";
        case "Abrir si NO hay alarma.":return "NOT (!) invierte el valor: !alarma es verdadero cuando la alarma esta apagada.";
        case "Comprobar si codigo es 1234.":return "== compara dos valores. = asigna un valor y != comprueba que sean distintos.";
        case "Carga minima requerida: 50.":return ">= incluye el limite: una carga de exactamente 50 tambien cumple el requisito.";
        case "El rol NO debe ser invitado.":return "!= comprueba desigualdad: permite continuar cuando el rol es distinto de invitado.";
    }
    return "Diagnostico correcto.";
}
function tlc_hack_error(_reto,_opcion,_respuesta) {
    var _modo=tlc_hack_modo(_reto);
    if(variable_struct_exists(_reto,"pista") && variable_struct_exists(_reto,"intentos")) {
        // 1er fallo: aviso; 2o: pista; 3o: pista y la pregunta se simplifica (tlc_hack_simplificar);
        // desde el 4o: la solucion explicada (aprender antes que bloquear).
        if(_reto.intentos>=4)return "Solucion: "+tlc_hack_respuesta(_reto)+". "+tlc_hack_explicacion(_reto);
        var _base="Respuesta incorrecta.";
        if(_modo=="orden")for(var _i=1;_i<=string_length(_reto.solucion);_i++)
            if(string_copy(_respuesta,_i,1)!=string_copy(_reto.solucion,_i,1)){_base="Revisa el paso "+string(_i)+".";break;}
        return _reto.intentos>=2?_base+" Pista: "+_reto.pista:_base;
    }
    if(_modo=="seleccion")return _reto.errores[_opcion-1];
    if(_modo=="orden") {
        for(var _i=1;_i<=3;_i++) {
            if(string_copy(_respuesta,_i,1)!=string_copy(_reto.solucion,_i,1))
                return "Revisa el paso "+string(_i)+". "+tlc_hack_explicacion(_reto);
        }
    }
    return tlc_hack_explicacion(_reto);
}
/// v1.1: hackeo con presion. Algunas puertas (lista "presion" del mapa) se hackean mientras un infectado se acerca por
/// el pasillo, a espaldas de Alan: el reloj arranca al iniciar el diagnostico y depende de la dificultad; cada error
/// quita 5 s. Si se acaba, la terminal se cierra y el infectado aparece detras de Alan. Si acierta, la puerta se abre y
/// el infectado aparece mas lejos, en el pasillo: hay tiempo de entrar y cerrar.
function tlc_presion_segundos() {
    var _s=[60,45,35,30];
    return _s[clamp(global.super.dificultad,0,3)];
}
function tlc_presion_en_curso(_inst) {
    return variable_instance_exists(_inst,"presion") && _inst.presion && variable_instance_exists(_inst,"presion_t") && _inst.presion_t>0;
}
function tlc_presion_iniciar(_inst) {
    if(!variable_instance_exists(_inst,"presion") || !_inst.presion || _inst.object_index==obj_cajon_llave)return;
    _inst.presion_total=tlc_presion_segundos()*game_get_speed(gamespeed_fps);
    _inst.presion_t=_inst.presion_total;_inst.presion_paso=30;_inst.presion_gemido=false;
    tlc_sonido_vol("paso",0.25);
}
/// Un paso del reloj. Devuelve true si el infectado ha llegado (la terminal ya se cerro).
function tlc_presion_step(_inst) {
    if(!tlc_presion_en_curso(_inst) || _inst.pantalla_hack!=1)return false;
    _inst.presion_t--;
    var _f=_inst.presion_t/max(1,_inst.presion_total),_fps=game_get_speed(gamespeed_fps);
    _inst.presion_paso--;
    if(_inst.presion_paso<=0){_inst.presion_paso=round(18+60*_f);tlc_sonido_vol("paso",0.25+0.6*(1-_f));}
    if(!_inst.presion_gemido && _inst.presion_t<8*_fps){_inst.presion_gemido=true;tlc_sonido_vol("gemido",0.7);}
    if(_inst.presion_t>0)return false;
    keyboard_string="";
    tlc_ui_close(_inst);
    tlc_presion_llega(_inst,40);
    tlc_aviso("Demasiado tarde: lo tienes encima.");
    return true;
}
/// Aparece el infectado a _dist px detras de Alan (en la direccion que va de la puerta a Alan), persiguiendolo.
function tlc_presion_llega(_inst,_dist) {
    _inst.presion_t=-1;
    var _a=instance_find(obj_alan,0);if(!instance_exists(_a))return undefined;
    var _base=point_direction(_inst.x,_inst.y,_a.x,_a.y),_giros=[0,30,-30,60,-60];
    for(var _d=_dist;_d>=24;_d-=16)for(var _k=0;_k<5;_k++) {
        var _ang=_base+_giros[_k],_x=_a.x+lengthdir_x(_d,_ang),_y=_a.y+lengthdir_y(_d,_ang);
        if(_x<24 || _y<24 || _x>room_width-24 || _y>room_height-24)continue;
        if(collision_rectangle(_x-6,_y-6,_x+6,_y+2,obj_pared,false,true)!=noone || tlc_seguro(_x,_y))continue;
        var _e=tlc_spawn_enemy("presion_"+room_get_name(room)+"_"+string(irandom(99999)),_x,_y,_a.x,_a.y);
        if(!is_undefined(_e) && instance_exists(_e)){_e.estado="perseguir";_e.dest_x=_a.x;_e.dest_y=_a.y;_e.memoria=360;}
        return _e;
    }
    return undefined;
}
