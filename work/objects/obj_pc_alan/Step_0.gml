jugador_cerca = global.interaccion_objetivo == id;
if (global.pausa || global.menu != "juego" || global.popup_objeto_activo) exit;
if (terminal_abierta) {
    if (tlc_take(id, ord("E")) || tlc_take(id, vk_escape)) tlc_ui_close(id);
    else if (tlc_take(id, vk_enter)) pantalla_terminal = 1;
} else if (tlc_take(id, ord("E"))) tlc_ui_open(id);
