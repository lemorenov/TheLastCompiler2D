if (global.popup_objeto_activo && !global.entrada_usada
    && (keyboard_check_pressed(vk_enter) || tlc_raton_clic())) {   // v1.1: o un clic
    global.popup_objeto_activo = false;
    global.entrada_usada = true;
    global.input_locked = true;
}
