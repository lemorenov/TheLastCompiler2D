function tlc_panel_input() {
    if(global.menu!="juego")return false;
    if(global.muerto) {
        global.input_locked=true;global.entrada_usada=true;
        if(tlc_ranuras_input()) {
            if(!tlc_cargar(global.pending_slot))tlc_ranuras_actualizar();
            return true;
        }
        // v1.1: también con los botones que dibuja tlc_hud (y = 283).
        if(keyboard_check_pressed(ord("N")) || tlc_raton_boton(48,283,248,303)) {
            var _d=global.super.dificultad;tlc_nueva_partida();global.super.dificultad=_d;
        }
        else if(keyboard_check_pressed(ord("M")) || tlc_raton_boton(260,283,420,303))room_goto(rm_inicio);
        // v1.1 (HU-19, SCRUM-24): C o el boton: reaparecer en la ultima sala segura conservando el avance.
        else if(keyboard_check_pressed(ord("C")) || tlc_raton_boton(432,283,612,303)) {
            if(!tlc_reaparecer())tlc_aviso("Aun no hay un punto donde reaparecer: carga una ranura o empieza de nuevo.");
        }
        return true;
    }
    if(tlc_diario_input())return true;
    if(global.panel=="cine"){global.input_locked=true;global.entrada_usada=true;tlc_cine_step();return true;}
    if(global.panel=="nota"){global.input_locked=true;global.entrada_usada=true;tlc_doc_input();return true;}   // 0.83: paginas del documento
    if(global.panel!="") {
        global.input_locked=true;global.entrada_usada=true;
        if(keyboard_check_pressed(vk_escape) || tlc_raton_atras() || (global.panel=="inventario" && tlc_raton_boton(532,8,632,30))
            || (global.panel=="inventario" && keyboard_check_pressed(ord("I")))
            || (global.panel=="mapa" && keyboard_check_pressed(ord("M")))
            || (global.panel=="inventario" && global.inv_tab==2 && keyboard_check_pressed(ord("M")))) {global.panel="";return true;}
        if(global.panel=="hallazgo" && (keyboard_check_pressed(vk_enter) || tlc_raton_clic())){global.panel="";return true;}
        if(global.panel=="inventario") {
            tlc_inv_input();
        } else if(global.panel=="baul") {
            tlc_baul_input();
        } else if(global.panel=="guardar") {
            if(tlc_ranuras_input() && global.pending_slot>0) {
                if(tlc_guardar(global.pending_slot))global.panel="";
                else tlc_ranuras_actualizar();
            }
        }
        return true;
    }
    if(global.pausa || global.ui_owner!=noone || global.popup_objeto_activo)return false;
    if(global.oculto) {
        global.input_locked=true;global.entrada_usada=true;
        if(keyboard_check_pressed(ord("E")) || tlc_raton_atras()){global.oculto=false;global.escondite=noone;}   // v1.1: o clic derecho
        return true;
    }
    if(keyboard_check_pressed(ord("J")) || keyboard_check_pressed(ord("H"))) {
        global.diario_pagina=keyboard_check_pressed(ord("H"))?2:0;global.panel="diario";
        global.input_locked=true;global.entrada_usada=true;return true;
    }
    // I abre el inventario en la pestaña de objetos; M, directamente en la del mapa.
    if(keyboard_check_pressed(ord("I"))) {global.panel="inventario";global.inv_tab=0;global.input_locked=true;global.entrada_usada=true;return true;}
    if(keyboard_check_pressed(ord("M"))) {global.panel="inventario";global.inv_tab=2;global.input_locked=true;global.entrada_usada=true;return true;}
    return false;
}
function tlc_hud() {
    // HUD de terror: casi nada en pantalla; la informacion aparece solo cuando importa.
    tlc_hud_vineta();
    tlc_combate_fx_hud();
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    var _gw=display_get_gui_width(),_gh=display_get_gui_height();
    var _libre=global.panel=="" && !global.muerto && global.ui_owner==noone && !global.popup_objeto_activo;
    // Estado de salud tipo electrocardiograma: visible tras un cambio o con la salud baja.
    var _v=global.super.vida/global.super.maxima;
    if(_libre && (_v<=0.6 || global.hud_vida_reloj>0))
        tlc_hud_ecg(14,_gh-36,_v,_v<=0.6?0.85:min(0.85,global.hud_vida_reloj/60));
    if(_libre && keyboard_check(vk_shift) && !global.input_locked) {
        draw_set_alpha(0.45);draw_set_color(c_silver);draw_text_transformed(14,_gh-54,"sigilo",0.7,0.7,0);draw_set_alpha(1);
    }
    // Arma: solo al usarla, cambiarla, recargarla o quedarse sin balas.
    var _cfg=tlc_arma_config(global.super.arma);
    if(_libre && !global.oculto && !is_undefined(_cfg) && variable_struct_get(global.super,global.super.arma)) {
        var _carg=variable_struct_get(global.super,_cfg.campo);
        if(global.hud_arma_reloj>0 || _carg==0 || global.recarga>0) {
            var _txt=string_upper(global.super.arma)+"  "+string(_carg)+" | "+string(tlc_inv_count(_cfg.municion));
            draw_set_alpha((_carg==0 || global.recarga>0)?0.9:min(0.8,global.hud_arma_reloj/60));draw_set_halign(fa_right);
            draw_set_color(c_black);draw_text(_gw-13,_gh-31,_txt);
            draw_set_color(_carg==0?make_color_rgb(200,80,70):make_color_rgb(200,196,180));draw_text(_gw-14,_gh-32,_txt);
            var _est=tlc_arma_estado();
            if(_est!=""){draw_set_color(make_color_rgb(200,170,90));draw_text_transformed(_gw-14,_gh-46,_est,0.7,0.7,0);}
            if(global.recarga>0){draw_set_color(make_color_rgb(200,196,180));draw_rectangle(_gw-94,_gh-14,_gw-94+80*(1-global.recarga/_cfg.recarga),_gh-13,false);}
            draw_set_halign(fa_left);draw_set_alpha(1);
        }
    }
    // Bateria (solo Profesional) cuando se agota.
    if(_libre && global.super.dificultad==3 && global.super.linterna && global.super.bateria<35) {
        draw_set_alpha(0.5+0.3*sin(current_time/300));draw_set_color(make_color_rgb(200,170,90));
        draw_text_transformed(14,_gh-70,"bateria "+string(floor(global.super.bateria))+"%",0.7,0.7,0);draw_set_alpha(1);
    }
    if(global.oculto)tlc_hud_prompt(_gw/2,_gh-30,"oculto     [E / clic derecho] salir");
    else if(instance_exists(global.interaccion_objetivo) && global.panel=="" && global.ui_owner==noone) {
        var _o=global.interaccion_objetivo;
        if(_o.object_index==obj_tlc_elemento)tlc_hud_prompt(_gw/2,_gh-30,"[E]  "+_o.etiqueta);
    }
    tlc_jefe_hud();
    tlc_agarre_hud();   // v1.1
    tlc_objetivo_hud();
    if(global.panel=="cine"){tlc_cine_draw();return;}
    if(global.panel=="diario"){tlc_diario_draw();return;}
    if(global.panel=="nota" && !global.muerto){tlc_doc_panel_draw();return;}   // 0.83: documento estilo RE
    if(global.panel!="" || global.muerto) {
        draw_set_alpha(0.97);draw_set_color(make_color_rgb(10,23,25));draw_rectangle(20,58,620,330,false);draw_set_alpha(1);
        draw_set_halign(fa_left);draw_set_color(c_white);
        if(global.muerto) {
            draw_text(48,84,"ALAN NO SOBREVIVIO");
            tlc_ranuras_draw(40,108,560);
            draw_text(48,262,"1/2/3 o clic: elegir | ENTER o 2 clics: cargar | R: actualizar");
            tlc_boton_dibujar(48,283,248,303,"N - Nueva partida",tlc_raton_en(48,283,248,303));
            tlc_boton_dibujar(260,283,420,303,"M - Titulo",tlc_raton_en(260,283,420,303));
            // v1.1 (HU-19): reaparecer conservando el avance de la sesion.
            if(tlc_recuperacion_hay())tlc_boton_dibujar(432,283,612,303,"C - Reaparecer",tlc_raton_en(432,283,612,303));
            draw_set_halign(fa_left);draw_set_valign(fa_top);
            draw_text(48,308,tlc_recuperacion_hay()?"C: vuelves a "+tlc_recuperacion_lugar()+" con tu avance":"Tu ultimo guardado se conserva. Guardar es manual.");
        } else switch(global.panel) {
            case "inventario":tlc_inv_draw();break;
            case "guardar":
                draw_text(48,80,"PORTATIL - Guardar partida");
                tlc_ranuras_draw(40,105,560);
                draw_text(48,270,global.pending_slot>0?"ENTER o clic otra vez: escribir ranura "+string(global.pending_slot)+" (reemplaza su contenido)":"1 / 2 / 3 o clic: seleccionar ranura");
                draw_text(48,296,"ESC o clic derecho: cancelar | R: actualizar | Queda copia");
                if(global.super.dificultad>=2){draw_set_color(c_yellow);draw_text(48,314,"Dificultad alta: cada guardado consume 1 disco de respaldo (tienes "+string(tlc_inv_count("disco"))+").");draw_set_color(c_white);}
                break;
            case "baul":tlc_baul_draw();break;
            case "mapa":tlc_f2_map_draw();break;
            case "hallazgo":tlc_f2_present_draw();break;
            case "descanso":
                draw_text(48,80,"UN MOMENTO DE SILENCIO");
                var _objetivo=tlc_objetivo();
                draw_text_ext(48,125,_objetivo.pista+"\n\nEl descanso no genera recursos. Consulta J al levantarte para ver la ruta.",20,530);
                draw_text(48,260,"ESC o clic derecho - Levantarse");break;
        }
    }
    tlc_aviso_draw();
    draw_set_color(c_white);draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
}

function tlc_aviso_draw() {
    if(global.aviso_tiempo<=0 || global.aviso=="")return;
    // Aviso discreto: franja translucida que se desvanece; arriba si hay un panel abierto
    // o si un infectado agarra a Alan (v1.1: no tapa el recuadro de forcejeo, que ocupa la misma franja).
    var _panel=global.panel!="" || global.muerto || tlc_agarre_activo();
    var _y=_panel?0:262,_a=min(1,global.aviso_tiempo/30);
    draw_set_alpha(0.7*_a);draw_set_color(make_color_rgb(4,6,7));
    draw_rectangle(60,_y,580,_y+46,false);
    draw_set_alpha(_a);draw_set_halign(fa_left);draw_set_valign(fa_top);
    draw_set_color(make_color_rgb(226,214,170));draw_text_ext(72,_y+6,global.aviso,14,496);
    draw_set_color(c_white);draw_set_alpha(1);
}

function tlc_hud_step() {
    if(global.super.vida!=global.hud_vida_prev){global.hud_vida_prev=global.super.vida;global.hud_vida_reloj=240;}
    if(global.super.arma!=global.hud_arma_prev || global.combate_fx.disparo>0 || global.recarga>0 || global.combate_fx.vacio>0) {
        global.hud_arma_prev=global.super.arma;global.hud_arma_reloj=240;
    }
    var _e=tlc_etapa();
    if(_e!=global.objetivo_etapa_vista){global.objetivo_etapa_vista=_e;global.objetivo_reloj=360;}
    if(global.hud_vida_reloj>0)global.hud_vida_reloj--;
    if(global.hud_arma_reloj>0)global.hud_arma_reloj--;
    if(global.objetivo_reloj>0)global.objetivo_reloj--;
}
/// Viñeta permanente; con la salud en peligro late en rojo.
function tlc_hud_vineta() {
    var _gw=display_get_gui_width(),_gh=display_get_gui_height();
    var _peligro=global.super.vida<=global.super.maxima*0.25;
    draw_set_color(_peligro?make_color_rgb(80,0,0):c_black);
    // 0.84: con tension (enemigos cerca, oscuridad...) los bordes se cierran y laten.
    var _ten=(variable_global_exists("miedo") && is_struct(global.miedo))?global.miedo.tension:0;
    draw_set_alpha((_peligro?0.07+0.04*sin(current_time/200):0.06)+_ten*(0.05+0.025*sin(current_time/(160-60*_ten))));
    for(var _i=1;_i<=6;_i++) {
        var _m=_i*9;
        draw_rectangle(0,0,_gw,_m,false);draw_rectangle(0,_gh-_m,_gw,_gh,false);
        draw_rectangle(0,0,_m*1.4,_gh,false);draw_rectangle(_gw-_m*1.4,0,_gw,_gh,false);
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
/// Electrocardiograma: verde BIEN, ambar PRECAUCION, rojo PELIGRO; late mas rapido al empeorar.
function tlc_hud_ecg(_x,_y,_v,_a) {
    var _col=_v>0.6?make_color_rgb(110,190,130):(_v>0.25?make_color_rgb(215,170,80):make_color_rgb(210,70,60));
    var _txt=_v>0.6?"BIEN":(_v>0.25?"PRECAUCION":"PELIGRO");
    var _t=floor(current_time/(_v>0.6?90:(_v>0.25?60:38)));
    draw_set_alpha(_a*0.35);draw_set_color(c_black);draw_rectangle(_x-4,_y-6,_x+90,_y+24,false);
    draw_set_alpha(_a);draw_set_color(_col);
    var _px=_x,_py=_y+8;
    for(var _i=1;_i<=56;_i++) {
        var _f=(_i+_t) mod 28,_dy=0;
        if(_f==10)_dy=-2;
        if(_f==12)_dy=-9;
        if(_f==13)_dy=7;
        if(_f==14)_dy=-3;
        var _nx=_x+_i*1.5,_ny=_y+8+_dy;
        draw_line(_px,_py,_nx,_ny);_px=_nx;_py=_ny;
    }
    draw_text_transformed(_x,_y+14,_txt,0.6,0.6,0);
    draw_set_alpha(1);draw_set_color(c_white);
}
// ------------------------------------------------------------------------------------------
// Inventario (estilo RE): pestañas OBJETOS / ARCHIVOS / MAPA.
// inv_cursor 0-11: mochila; 12 en adelante: objetos clave. Q / E / Tab cambian de pestaña.
// ------------------------------------------------------------------------------------------
function tlc_inv_claves() {
    var _todas=["llave_archivo","tarjeta_p3","llave_numeral","llave_hemeroteca","fusible_p2","llave_estudio",
        "pase_recepcion","llave_vigilancia","llave_punto_coma","llave_bloque","llave_parqueadero",
        "modulo_red","modulo_datos","modulo_logica","libro_hackeos","llaves_auto","credencial_leo"],_r=[];
    for(var _i=0;_i<array_length(_todas);_i++)if(tlc_llave(_todas[_i]))array_push(_r,_todas[_i]);
    if(variable_struct_exists(global.super,"linterna_plus") && global.super.linterna_plus)array_push(_r,"linterna_plus");
    return _r;
}
function tlc_inv_input() {
    if(keyboard_check_pressed(ord("Q")))global.inv_tab=(global.inv_tab+2) mod 3;
    if(keyboard_check_pressed(ord("E")) || keyboard_check_pressed(vk_tab))global.inv_tab=(global.inv_tab+1) mod 3;
    // Ratón (v1.1): clic en una pestaña (las que dibuja tlc_inv_draw, x = 24 + i * 120).
    if(tlc_raton_clic())for(var _t=0;_t<3;_t++)if(tlc_raton_en(20+_t*120,8,124+_t*120,32))global.inv_tab=_t;
    if(global.inv_tab==1) {
        var _n=array_length(tlc_archivos_lista());
        var _antes=global.inv_archivo;
        if(keyboard_check_pressed(vk_down))global.inv_archivo=min(max(0,_n-1),global.inv_archivo+1);
        if(keyboard_check_pressed(vk_up))global.inv_archivo=max(0,global.inv_archivo-1);
        // Ratón: la rueda recorre la lista; clic en un título lo abre; clic en el documento pasa página.
        global.inv_archivo=clamp(global.inv_archivo+tlc_raton_rueda(),0,max(0,_n-1));
        var _ini=clamp(global.inv_archivo-8,0,max(0,_n-17));
        var _f=tlc_raton_fila(20,62,264,15,14,min(17,_n-_ini));
        if(_f>=0 && tlc_raton_clic())global.inv_archivo=_ini+_f;
        if(!variable_global_exists("inv_archivo_pagina") || _antes!=global.inv_archivo)global.inv_archivo_pagina=0;
        if(keyboard_check_pressed(vk_right) || tlc_raton_boton(444,46,632,330))global.inv_archivo_pagina++;
        if(keyboard_check_pressed(vk_left) || tlc_raton_boton(272,46,443,330))global.inv_archivo_pagina=max(0,global.inv_archivo_pagina-1);
        return;
    }
    if(global.inv_tab!=0)return;
    var _claves=array_length(tlc_inv_claves()),_c=global.inv_cursor;
    if(_c>=12 && _claves==0)_c=8;
    if(_c<12) {
        if(keyboard_check_pressed(vk_left))_c=(_c+11) mod 12;
        if(keyboard_check_pressed(vk_right))_c=(_c+1) mod 12;
        if(keyboard_check_pressed(vk_up))_c=(_c+8) mod 12;
        if(keyboard_check_pressed(vk_down))_c=(_c>=8 && _claves>0)?12:(_c+4) mod 12;
    } else {
        var _k=min(_c-12,_claves-1);
        if(keyboard_check_pressed(vk_left))_k=(_k+_claves-1) mod _claves;
        if(keyboard_check_pressed(vk_right))_k=(_k+1) mod _claves;
        _c=keyboard_check_pressed(vk_up)?8:12+_k;
    }
    // Ratón (v1.1): pasar por encima de una casilla la elige; clic en la casilla ya elegida la usa (como ENTER).
    var _usar=false,_rc=tlc_inv_casilla_raton(_claves);
    if(_rc>=0) {
        if(tlc_raton_clic()){_usar=(_rc==_c);_c=_rc;}
        else if(tlc_raton_movido())_c=_rc;
    }
    global.inv_cursor=_c;
    if(global.inv_cursor<12) {
        if(keyboard_check_pressed(vk_enter) || _usar)tlc_usar_slot(global.inv_cursor);
        if(keyboard_check_pressed(ord("O")))tlc_inv_ordenar();
    }
}
/// Casilla bajo el ratón (v1.1): 0-11 la mochila, 12+ los objetos clave; -1 ninguna. Las mismas cajas que dibuja
/// tlc_inv_draw_objetos.
function tlc_inv_casilla_raton(_claves) {
    for(var _i=0;_i<12;_i++) {
        var _x=24+(_i mod 4)*76,_y=46+floor(_i/4)*62;
        if(tlc_raton_en(_x,_y,_x+70,_y+56))return _i;
    }
    for(var _k=0;_k<_claves;_k++) {
        var _x=24+(_k mod 8)*38,_y=250+floor(_k/8)*38;
        if(tlc_raton_en(_x,_y,_x+34,_y+34))return 12+_k;
    }
    return -1;
}
/// Icono de objeto a escala, con los mismos dibujos que en el suelo (matrix_world escala el trazo).
function tlc_inv_icono(_x,_y,_item,_s) {
    matrix_set(matrix_world,matrix_build(_x,_y,0,0,0,0,_s,_s,1));
    if(string_pos("llave_",_item)==1)draw_sprite(spr_f2_llave,0,0,-6);
    else if(string_pos("modulo_",_item)==1) {
        var _c=_item=="modulo_red"?make_color_rgb(80,150,220):(_item=="modulo_datos"?make_color_rgb(220,170,60):make_color_rgb(120,210,120));
        tlc_visual_rect(-7,-13,14,11,30,36,40);draw_set_color(_c);draw_rectangle(-5,-11,4,-5,false);
        for(var _i=-6;_i<=5;_i+=3)tlc_visual_rect(_i,-2,1,2,190,190,150);
    } else tlc_visual_item(0,0,_item=="linterna_plus"?"linterna":_item);
    matrix_set(matrix_world,matrix_build_identity());
}
function tlc_inv_casilla(_x,_y,_w,_h,_sel) {
    draw_set_color(_sel?make_color_rgb(40,52,50):make_color_rgb(16,20,22));draw_rectangle(_x,_y,_x+_w,_y+_h,false);
    draw_set_color(_sel?make_color_rgb(225,214,170):make_color_rgb(50,58,60));draw_rectangle(_x,_y,_x+_w,_y+_h,true);
}
function tlc_inv_draw() {
    draw_set_alpha(0.96);draw_set_color(make_color_rgb(6,9,10));draw_rectangle(0,0,640,360,false);draw_set_alpha(1);
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    var _tabs=["OBJETOS","ARCHIVOS","MAPA"];
    for(var _i=0;_i<3;_i++) {
        var _x=24+_i*120,_act=global.inv_tab==_i;
        draw_set_color(_act?make_color_rgb(225,214,170):make_color_rgb(90,96,96));draw_text(_x,12,_tabs[_i]);
        if(_act){draw_set_color(make_color_rgb(190,160,90));draw_rectangle(_x,30,_x+string_width(_tabs[_i]),31,false);}
    }
    draw_set_halign(fa_right);draw_set_color(make_color_rgb(90,96,96));
    draw_text_transformed(520,14,"Q / E o clic: pestana",0.8,0.8,0);draw_set_halign(fa_left);
    tlc_boton_dibujar(532,8,632,30,"CERRAR",tlc_raton_en(532,8,632,30));draw_set_halign(fa_left);draw_set_valign(fa_top);
    draw_set_color(make_color_rgb(40,46,48));draw_line(16,36,624,36);
    if(global.inv_tab==0)tlc_inv_draw_objetos();
    else if(global.inv_tab==1)tlc_inv_draw_archivos();
    else if(global.super.mapa)tlc_f2_map_draw();
    else {
        draw_set_halign(fa_center);draw_set_color(make_color_rgb(150,150,140));
        draw_text(320,170,"No tienes el plano. Buscalo en la sala segura.");draw_set_halign(fa_left);
    }
    draw_set_color(c_white);draw_set_alpha(1);
}
function tlc_inv_draw_objetos() {
    for(var _i=0;_i<12;_i++) {
        var _x=24+(_i mod 4)*76,_y=46+floor(_i/4)*62,_s=global.super.inv[_i];
        tlc_inv_casilla(_x,_y,70,56,global.inv_cursor==_i);
        if(!is_undefined(_s)) {
            tlc_inv_icono(_x+35,_y+44,_s.item,3);
            draw_set_halign(fa_right);draw_set_color(make_color_rgb(225,214,170));
            draw_text_transformed(_x+67,_y+40,string(_s.n),0.8,0.8,0);draw_set_halign(fa_left);
        }
    }
    var _claves=tlc_inv_claves();
    draw_set_color(make_color_rgb(150,190,175));draw_text_transformed(24,236,"OBJETOS CLAVE",0.7,0.7,0);
    for(var _k=0;_k<array_length(_claves);_k++) {
        var _x=24+(_k mod 8)*38,_y=250+floor(_k/8)*38;
        tlc_inv_casilla(_x,_y,34,34,global.inv_cursor==12+_k);
        tlc_inv_icono(_x+17,_y+28,_claves[_k],2);
    }
    if(array_length(_claves)==0){draw_set_color(make_color_rgb(70,76,76));draw_text_transformed(24,254,"Ninguno todavia",0.8,0.8,0);}
    // Panel derecho: estado, arma equipada, armas y detalle de la casilla.
    var _px=340;
    draw_set_color(make_color_rgb(16,20,22));draw_rectangle(_px,46,616,326,false);
    tlc_hud_ecg(_px+12,58,global.super.vida/global.super.maxima,1);
    if(global.super.linterna){draw_set_color(make_color_rgb(150,160,150));draw_text_transformed(_px+120,62,"Bateria "+string(floor(global.super.bateria))+"%",0.8,0.8,0);}
    var _arma=global.super.arma,_cfg=tlc_arma_config(_arma);
    if(_arma!="ninguna" && variable_struct_get(global.super,_arma)) {
        var _spr=asset_get_index("spr_f2_"+_arma);
        if(_spr>=0)draw_sprite_ext(_spr,0,_px+24,110,2,2,0,c_white,1);
        draw_set_color(make_color_rgb(225,214,170));draw_text(_px+120,96,string_upper(_arma));
        if(!is_undefined(_cfg)) {
            draw_set_color(make_color_rgb(150,160,150));
            draw_text_transformed(_px+120,116,string(variable_struct_get(global.super,_cfg.campo))+" | "+string(tlc_inv_count(_cfg.municion)),0.9,0.9,0);
        }
    } else {draw_set_color(make_color_rgb(90,96,96));draw_text_transformed(_px+12,102,"Sin arma equipada",0.8,0.8,0);}
    var _armas=["cuchillo","pistola","escopeta","mp5","magnum","ak"],_ax=_px+12;
    for(var _i=0;_i<6;_i++) {
        if(!variable_struct_get(global.super,_armas[_i]))continue;
        var _spr=asset_get_index("spr_f2_"+_armas[_i]);
        if(_spr>=0)draw_sprite_ext(_spr,0,_ax,146,1,1,0,c_white,_armas[_i]==_arma?1:0.45);
        draw_set_color(make_color_rgb(90,96,96));draw_text_transformed(_ax,158,string(_i+1),0.6,0.6,0);
        _ax+=44;
    }
    draw_set_color(make_color_rgb(40,46,48));draw_line(_px+8,176,608,176);
    var _nombre="",_texto="";
    if(global.inv_cursor<12) {
        var _s=global.super.inv[global.inv_cursor];
        _nombre=is_undefined(_s)?"Casilla vacia":tlc_item_nombre(_s.item)+(_s.n>1?"  x"+string(_s.n):"");
        _texto=tlc_inv_detalle(global.inv_cursor);
    } else {
        var _k=global.inv_cursor-12;
        if(_k<array_length(_claves)){_nombre=tlc_f2_key_name(_claves[_k]);_texto=tlc_f2_key_hint(_claves[_k]);}
    }
    draw_set_color(make_color_rgb(225,214,170));draw_text(_px+12,186,_nombre);
    draw_set_color(make_color_rgb(170,176,170));draw_text_ext(_px+12,208,_texto,15,256);
    draw_set_color(make_color_rgb(90,96,96));
    draw_text_transformed(_px+12,304,"Momo "+string(tlc_momo_total())+"/20  Secretos "+string(tlc_mapa_secretos_total())+"/"+string(tlc_mapa_secretos_max())+"  Profesores "+string(tlc_profesores_leidos())+"/14",0.7,0.7,0);
    draw_text_transformed(24,334,"Flechas o raton: elegir   ENTER o 2 clics: usar   O: ordenar   Clic dcho.: cerrar",0.8,0.8,0);
}
/// 0.76: ARCHIVOS = documentos leidos + REPASO (preguntas falladas o puenteadas, con respuesta y explicacion).
function tlc_archivos_lista() {
    var _r=tlc_notas_leidas(),_l=[];
    for(var _i=0;_i<array_length(_r);_i++)array_push(_l,_r[_i]);
    if(variable_global_exists("hack_registro") && is_array(global.hack_registro))
        for(var _i=0;_i<array_length(global.hack_registro);_i++)array_push(_l,"repaso:"+string(_i));
    return _l;
}
function tlc_archivo_texto(_id) {
    if(string_pos("repaso:",_id)!=1){tlc_nota_texto(_id);return;}
    global.nota_clave=_id;
    var _e=global.hack_registro[real(string_delete(_id,1,7))];
    global.nota_titulo="REPASO / "+string_upper(_e.t);
    global.nota_texto=_e.p+"\n\nRespuesta: "+_e.s+"\n\n"+_e.e;
}
function tlc_inv_draw_archivos() {
    var _n=tlc_archivos_lista(),_tot=array_length(_n);
    var _rep=variable_global_exists("hack_registro")?array_length(global.hack_registro):0;
    draw_set_color(make_color_rgb(150,190,175));draw_text_transformed(24,44,"DOCUMENTOS  "+string(_tot-_rep)+"   REPASO  "+string(_rep),0.8,0.8,0);
    if(_tot==0) {
        draw_set_color(make_color_rgb(90,96,96));draw_text(24,70,"Aun no has leido documentos. Examina notas con E.");return;
    }
    global.inv_archivo=clamp(global.inv_archivo,0,_tot-1);
    var _ini=clamp(global.inv_archivo-8,0,max(0,_tot-17));
    for(var _i=_ini;_i<min(_tot,_ini+17);_i++) {
        tlc_archivo_texto(_n[_i]);
        var _sel=_i==global.inv_archivo;
        draw_set_color(_sel?make_color_rgb(225,214,170):make_color_rgb(120,126,124));
        draw_text_transformed(24,62+(_i-_ini)*15,(_sel?"> ":"  ")+string_copy(global.nota_titulo,1,24),0.75,0.75,0);
    }
    tlc_archivo_texto(_n[global.inv_archivo]);
    // 0.83: el documento sobre su soporte, como al leerlo.
    if(!variable_global_exists("inv_archivo_pagina"))global.inv_archivo_pagina=0;
    var _tot=tlc_doc_paginas(global.nota_clave,global.nota_texto).total;
    global.inv_archivo_pagina=clamp(global.inv_archivo_pagina,0,_tot-1);
    tlc_doc_draw(272,46,global.nota_clave,global.nota_texto,global.inv_archivo_pagina);
    draw_set_color(make_color_rgb(90,96,96));
    draw_text_transformed(24,334,"Arriba / abajo, rueda o clic: elegir documento"+(_tot>1?"    Izq. / der. o clic en la hoja: pagina "+string(global.inv_archivo_pagina+1)+" / "+string(_tot):""),0.8,0.8,0);
}
/// Jefe en combate en esta sala: {nombre, titulo, inst, color} o undefined.
function tlc_jefe_activo() {
    if(global.muerto)return undefined;
    if(room==rm_sotano && tlc_llave("combate_leo")) {
        var _l=instance_find(obj_leo_jefe,0);
        if(instance_exists(_l) && _l.vida>0)return {nombre:"LEO",titulo:"Tu mejor amigo. Ya no te reconoce.",inst:_l,color:make_color_rgb(170,40,36)};
    }
    if(room==rm_direccion && tlc_llave("combate_director")) {
        var _d=instance_find(obj_director,0);
        if(instance_exists(_d) && _d.vida>0)return {nombre:"GERMAN AUGUSTO OSORIO",titulo:"Director general de LabGit",inst:_d,color:make_color_rgb(130,80,160)};
    }
    return undefined;
}
/// Presentacion del jefe al empezar (como en los survival horror) y su barra de salud.
function tlc_jefe_hud() {
    var _j=tlc_jefe_activo();
    if(is_undefined(_j) || global.panel!="")return;
    var _t=variable_global_exists("jefe_intro")?current_time-global.jefe_intro:100000;
    if(_t<2600) {
        var _a=min(1,_t/400)*min(1,(2600-_t)/600);
        draw_set_alpha(_a*0.6);draw_set_color(c_black);draw_rectangle(0,128,640,214,false);
        draw_set_halign(fa_center);draw_set_alpha(_a);draw_set_color(make_color_rgb(225,214,170));
        draw_text_transformed(320,144,_j.nombre,2,2,0);
        draw_set_color(make_color_rgb(170,160,150));draw_text_transformed(320,188,_j.titulo,0.9,0.9,0);
        draw_set_alpha(1);draw_set_halign(fa_left);
    }
    var _v=clamp(_j.inst.vida/_j.inst.vida_maxima,0,1);
    draw_set_halign(fa_center);draw_set_alpha(0.85);draw_set_color(make_color_rgb(200,190,170));
    draw_text_transformed(320,12,_j.nombre,0.8,0.8,0);draw_set_alpha(1);draw_set_halign(fa_left);
    draw_set_color(make_color_rgb(40,10,10));draw_rectangle(200,30,440,33,false);
    draw_set_color(_j.color);draw_rectangle(200,30,200+240*_v,33,false);
    draw_set_color(make_color_rgb(90,80,70));draw_rectangle(199,29,441,34,true);
    draw_set_color(c_white);
}
function tlc_si(_llave) {return tlc_llave(_llave)?"SI":"--";}
function tlc_hud_prompt(_x,_y,_texto) {
    draw_set_halign(fa_center);draw_set_valign(fa_top);draw_set_alpha(0.85);
    draw_set_color(c_black);draw_text(_x+1,_y+1,_texto);
    draw_set_color(make_color_rgb(225,222,205));draw_text(_x,_y,_texto);
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_color(c_white);
}

function tlc_salida_input() {
    if(!global.confirmar_titulo)return false;
    global.input_locked=true;global.entrada_usada=true;
    // Ratón (v1.1): los dos botones que dibuja obj_gestor_partida/Draw_64 (y = 245).
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras() || tlc_raton_boton(340,233,500,257))global.confirmar_titulo=false;
    else if(keyboard_check_pressed(vk_enter) || tlc_raton_boton(140,233,300,257)) {
        global.confirmar_titulo=false;
        room_goto(rm_inicio);
    }
    return true;
}
/// Pausa (v1.1): las opciones que dibuja obj_gestor_partida/Draw_64, una por fila (y = 160 + i * 28).
function tlc_pausa_opciones() {return ["ESC - Reanudar","M - Volver al titulo","A - Audio","H - Ayuda","J - Diario"];}
function tlc_pausa_raton() {
    var _f=tlc_raton_fila(200,148,440,28,24,5);
    if(_f<0 || !tlc_raton_clic())return -1;
    return _f;
}
