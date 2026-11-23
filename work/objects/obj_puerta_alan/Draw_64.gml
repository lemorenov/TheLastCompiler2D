if(global.panel!="" || global.muerto || global.oculto || tlc_agarre_activo())exit;   // v1.1: ni durante el agarre
if (global.menu != "juego" || global.pausa || global.popup_objeto_activo) exit;
if (global.ui_owner != noone && global.ui_owner != id) exit;

// ========================================
// OBJ_PUERTA_ALAN - DRAW GUI
// ========================================

if (jugador_cerca) {

    var gw = display_get_gui_width();
    var gh = display_get_gui_height();

    draw_set_color(c_white);
    draw_set_halign(fa_center);
    draw_set_valign(fa_middle);

    if (!abierta) {

        draw_text(
            gw / 2,
            gh - 30,
            "Presiona E para abrir la puerta"
        );

    }
    else {

        draw_text(
            gw / 2,
            gh - 30,
            "Presiona E para cerrar la puerta"
        );
    }

    // Restaurar propiedades
    draw_set_halign(fa_left);
    draw_set_valign(fa_top);
    draw_set_color(c_white);
}
