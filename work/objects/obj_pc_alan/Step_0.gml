jugador_cerca = global.interaccion_objetivo == id;
if (global.pausa || global.menu != "juego" || global.popup_objeto_activo) exit;
if (terminal_abierta) {
    // v1.1: clic derecho cierra; clic izquierdo lee el mensaje (como ENTER).
    if (tlc_take(id, ord("E")) || tlc_take(id, vk_escape) || tlc_raton_atras()) tlc_ui_close(id);
    else if (tlc_take(id, vk_enter) || tlc_raton_clic()) pantalla_terminal = 1;
} else if (tlc_take(id, ord("E"))) tlc_ui_open(id);
