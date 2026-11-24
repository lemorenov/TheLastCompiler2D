tlc_raton_actualizar();   // v1.1: el ratón en la interfaz (scr_tlc_raton)
if(keyboard_check_pressed(vk_f11))tlc_pantalla_alternar();   // v1.1: pantalla completa
tlc_camara_step();   // v1.1: vista de habitación (scr_tlc_visual)
if(tlc_audio_input())exit;
if(room==rm_prologo || room==rm_final){tlc_prologo_step();exit;}
// Begin Step: seleccion unica y bloqueo independiente del orden de Step.
global.entrada_usada = false;
global.interaccion_objetivo = noone;
if (global.ui_owner != noone && !instance_exists(global.ui_owner)) {
    global.ui_owner = noone;
    global.terminal_portatil_abierta = false;
}
global.input_locked = global.muerto || global.oculto || global.panel!="" || global.cambio_room || global.menu != "juego" || global.pausa
    || global.ui_owner != noone || global.popup_objeto_activo || tlc_agarre_activo();

if(tlc_salida_input())exit;
if(tlc_panel_input())exit;

if (global.menu != "juego") {
    global.entrada_usada = true;
    logo_frames++;
    switch (global.menu) {
        case "logo_asi":
            if (logo_frames >= 120 || keyboard_check_pressed(vk_anykey) || tlc_raton_clic()) {
                global.menu = "logo_lab"; logo_frames = 0;
            }
            break;
        case "logo_lab":
            if (logo_frames >= 120 || keyboard_check_pressed(vk_anykey) || tlc_raton_clic()) {
                global.menu = "titulo"; logos_vistos = true;
            }
            break;
        case "titulo":
            if (keyboard_check_pressed(vk_anykey) || tlc_raton_clic()) tlc_menu_entrar();
            break;
        case "principal":tlc_menu_principal_input();break;
        case "dificultad":tlc_menu_dificultad_input();break;
        case "semestre":tlc_menu_semestre_input();break;
        case "cargar":
            if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){global.menu="principal";menu_indice=2;}
            else if(tlc_ranuras_input() && global.pending_slot>0) {if(!tlc_cargar(global.pending_slot))tlc_ranuras_actualizar();}
            break;
        case "otros":
            if(keyboard_check_pressed(ord("A"))){global.audio_panel=true;break;}
            if (keyboard_check_pressed(vk_escape) || tlc_raton_atras()) { global.menu = "principal"; menu_indice = 3; }
            else if (keyboard_check_pressed(ord("E")) || tlc_raton_boton(36,270,320,288)) tlc_traje_cambiar();
            else if (keyboard_check_pressed(ord("V")) || tlc_raton_boton(36,292,320,310)) {global.perfil.alan_v2=!global.perfil.alan_v2;tlc_perfil_guardar();}
            break;
        case "creditos":
            if (keyboard_check_pressed(vk_escape) || keyboard_check_pressed(vk_enter) || tlc_raton_clic() || tlc_raton_atras()) { global.menu = "principal"; menu_indice = 5; }
            break;
    }
    exit;
}
if (global.popup_objeto_activo) exit;
if (global.ui_owner != noone) exit;
var _pr = global.pausa ? tlc_pausa_raton() : -1;   // v1.1: clic en una opción de la pausa
if (keyboard_check_pressed(vk_escape) || _pr == 0 || (global.pausa && tlc_raton_atras())) {
    global.pausa = !global.pausa;
    global.input_locked = true;
    global.entrada_usada = true;
    exit;
}
if (global.pausa) {
    if(keyboard_check_pressed(ord("H")) || keyboard_check_pressed(ord("J")) || _pr == 3 || _pr == 4) {
        global.panel="diario";global.diario_pagina=(keyboard_check_pressed(ord("H")) || _pr == 3)?2:0;exit;
    }
    if(keyboard_check_pressed(ord("A")) || _pr == 2){global.audio_panel=true;exit;}
    if (keyboard_check_pressed(ord("M")) || _pr == 1) {
        global.entrada_usada = true;
        global.confirmar_titulo=true;
    }
    exit;
}
var _alan = instance_find(obj_alan, 0);
if (!instance_exists(_alan)) exit;
var _best = 1000000;
var _types = [obj_puerta_alan, obj_cajon_llave, obj_pc_alan, obj_tlc_elemento];
for (var _t = 0; _t < array_length(_types); _t++) {
    for (var _i = 0; _i < instance_number(_types[_t]); _i++) {
        var _inst = instance_find(_types[_t], _i);
        var _dist = tlc_candidato(_inst, _alan);
        if (_dist < _best) { _best = _dist; global.interaccion_objetivo = _inst; }
    }
}
// Abrir una interfaz bloquea movimiento ya desde Begin Step.
if (global.interaccion_objetivo != noone && keyboard_check_pressed(ord("E")))
    global.input_locked = true;
