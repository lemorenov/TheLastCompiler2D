if(global.panel!="" || global.muerto || global.oculto)exit;
if (global.menu != "juego" || global.pausa || global.popup_objeto_activo) exit;
if (global.ui_owner != noone && global.ui_owner != id) exit;

// THE LAST COMPILER 2D
// obj_pc_alan - Draw GUI

var gw = display_get_gui_width();
var gh = display_get_gui_height();

draw_set_halign(fa_center);
draw_set_valign(fa_top);

// Mensaje de interacción
if (jugador_cerca && !terminal_abierta) {
    draw_set_color(c_white);
    draw_text(gw / 2, gh - 35, "Presiona E para usar el computador");
}

// Interfaz de la terminal
if (terminal_abierta) {

    var x1 = gw * 0.12;
    var y1 = gh * 0.18;
    var x2 = gw * 0.88;
    var y2 = gh * 0.82;

    // Fondo de la terminal
    draw_set_alpha(0.96);
    draw_set_color(make_color_rgb(8, 18, 16));
    draw_rectangle(x1, y1, x2, y2, false);
    draw_set_alpha(1);

    // Borde
    draw_set_color(make_color_rgb(65, 160, 110));
    draw_rectangle(x1, y1, x2, y2, true);

    draw_set_halign(fa_left);

    // Contenido
    draw_set_color(c_lime);
    draw_text(x1 + 20, y1 + 20, "THE LAST COMPILER");

    
if (pantalla_terminal == 0) {

    draw_set_color(c_white);

    draw_text(x1 + 20, y1 + 55,
        "> Usuario: Alan Miller");

    draw_text(x1 + 20, y1 + 80,
        "> Tienes 1 mensaje nuevo.");

    draw_set_color(c_lime);

    draw_text(x1 + 20, y1 + 115,
        "[ENTER o clic] Leer mensaje");

}
else if (pantalla_terminal == 1) {

    draw_set_color(c_lime);

    draw_text(x1 + 20, y1 + 45,
        "DE: Seguridad / 15:06");

    draw_set_color(c_white);

    draw_text(x1 + 20, y1 + 75,
        "Alan, el cierre es automatico.");

    draw_text(x1 + 20, y1 + 95,
        "Usa tu celular para liberarlo.");

    draw_text(x1 + 20, y1 + 125,
        "Busca el cuarto de seguridad.");

    draw_text(x1 + 20, y1 + 145,
        "Hay equipo y un punto de guardado.");

    draw_set_color(c_lime);

    draw_text(x1 + 20, y1 + 170,
        "> OBJETIVO: SALIR DE LA OFICINA");
}


    draw_set_color(c_gray);
    draw_text(x1 + 20, y2 - 35, "[E / ESC / clic derecho] Cerrar");
}

// Restaurar configuración
draw_set_color(c_white);
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
