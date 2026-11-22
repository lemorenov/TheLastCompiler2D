
// ========================================
// THE LAST COMPILER 2D
// OBJ_POPUP_OBJETO - DRAW GUI
// ========================================

if (!global.popup_objeto_activo) {
    exit;
}

var gw = display_get_gui_width();
var gh = display_get_gui_height();

draw_set_halign(fa_left);
draw_set_valign(fa_top);

// ========================================
// 1. FONDO OSCURO
// ========================================

draw_set_alpha(0.94);
draw_set_color(make_color_rgb(8, 11, 10));

draw_rectangle(
    0, 0, gw, gh, false
);

draw_set_alpha(1);

// Marco decorativo
draw_set_color(make_color_rgb(75, 86, 78));

draw_rectangle(
    8, 8,
    gw - 8, gh - 8,
    true
);

// ========================================
// 2. AREA DEL OBJETO
// ========================================

var icon_x = gw * 0.28;
var icon_y = gh * 0.46;

if (
    sprite_objeto != -1 &&
    sprite_exists(sprite_objeto)
) {

    // Ajustar sprite al espacio disponible
    var sw = sprite_get_width(sprite_objeto);
    var sh = sprite_get_height(sprite_objeto);

    var escala = min(
        (gw * 0.32) / max(1, sw),
        (gh * 0.58) / max(1, sh)
    );

    draw_set_color(c_white);

    // Dibujar centrado aunque el sprite tenga origen arriba/izquierda.
    var sx = icon_x - (sw * 0.5 - sprite_get_xoffset(sprite_objeto)) * escala;
    var sy = icon_y - (sh * 0.5 - sprite_get_yoffset(sprite_objeto)) * escala;

    draw_sprite_ext(
        sprite_objeto,
        0,
        sx,
        sy,
        escala,
        escala,
        0,
        c_white,
        1
    );

}
else {

    // Llave provisional dibujada con GML
    // Se reemplazara al importar su sprite

    draw_set_color(
        make_color_rgb(169, 158, 120)
    );

    // Cabeza de la llave
    draw_circle(
        icon_x,
        icon_y - 35,
        22,
        false
    );

    // Agujero de la cabeza
    draw_set_color(
        make_color_rgb(8, 11, 10)
    );

    draw_circle(
        icon_x,
        icon_y - 35,
        11,
        false
    );

    // Cuerpo de la llave
    draw_set_color(
        make_color_rgb(169, 158, 120)
    );

    draw_rectangle(
        icon_x - 6,
        icon_y - 14,
        icon_x + 6,
        icon_y + 72,
        false
    );

    // Dientes
    draw_rectangle(
        icon_x + 6,
        icon_y + 40,
        icon_x + 23,
        icon_y + 50,
        false
    );

    draw_rectangle(
        icon_x + 6,
        icon_y + 62,
        icon_x + 18,
        icon_y + 72,
        false
    );
}

// ========================================
// 3. INFORMACION DEL OBJETO
// ========================================

var tx = gw * 0.54;
var ancho_texto = gw * 0.39;

// Etiqueta
draw_set_color(
    make_color_rgb(135, 183, 147)
);

draw_text(
    tx,
    gh * 0.30,
    "OBJETO OBTENIDO"
);

// Linea superior
draw_line(
    tx,
    gh * 0.39,
    tx + ancho_texto,
    gh * 0.39
);

// Nombre del objeto
draw_set_color(c_white);

var escala_nombre = min(
    1.5,
    ancho_texto / max(
        1, string_width(nombre_objeto)
    )
);

draw_text_transformed(
    tx,
    gh * 0.45,
    nombre_objeto,
    escala_nombre,
    escala_nombre,
    0
);

// Linea inferior del titulo
draw_set_color(
    make_color_rgb(95, 115, 99)
);

draw_line(
    tx,
    gh * 0.56,
    tx + ancho_texto,
    gh * 0.56
);

// Descripcion
draw_set_color(
    make_color_rgb(194, 207, 196)
);

draw_text_ext(
    tx,
    gh * 0.62,
    descripcion_objeto,
    18,
    ancho_texto
);

// ========================================
// 4. INSTRUCCION PARA CONTINUAR
// ========================================

draw_set_color(
    make_color_rgb(155, 184, 161)
);

draw_set_halign(fa_right);

draw_text(
    gw - 25,
    gh - 35,
    "[ENTER o clic] Continuar"
);

// ========================================
// 5. RESTAURAR DIBUJO
// ========================================

draw_set_color(c_white);
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
