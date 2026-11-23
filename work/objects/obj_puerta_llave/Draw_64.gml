if(global.panel!="" || global.muerto || global.oculto)exit;
if (global.menu != "juego" || global.pausa || global.popup_objeto_activo) exit;
if (global.ui_owner != noone && global.ui_owner != id) exit;

// ========================================
// THE LAST COMPILER 2D
// OBJ_PUERTA_LLAVE - DRAW GUI
// PUERTA CON LLAVE FISICA
// ========================================

// Dimensiones de la GUI
var gw = display_get_gui_width();
var gh = display_get_gui_height();

// Configuracion de dibujo
draw_set_color(c_white);
draw_set_alpha(1);
draw_set_halign(fa_center);
draw_set_valign(fa_top);

// ========================================
// 1. MOSTRAR MENSAJE DE INTERACCION
// ========================================

if (jugador_cerca) {

    var mensaje = "";

    // ====================================
    // PUERTA BLOQUEADA
    // ====================================

    if (bloqueada) {

        // Comprobar si Alan tiene la llave
        var tiene_llave = false;

        if (variable_struct_exists(
            global.llaves,
            llave_necesaria
        )) {

            tiene_llave = variable_struct_get(
                global.llaves,
                llave_necesaria
            );
        }

        // Mensaje segun inventario
        if (tiene_llave) {

            mensaje = "E - Abrir con llave";

        }
        else {

            mensaje = "E - Examinar puerta";
        }

        // Aviso temporal si falta la llave
        if (aviso_frames > 0) {

            draw_set_color(c_yellow);

            mensaje = "Necesitas: " + tlc_f2_key_name(llave_necesaria);
            // v1.1 (fase 4): salas atrancadas desde fuera, con algo encerrado dentro. No tienen llave.
            if (llave_necesaria == "atrancada") mensaje = "Atrancada desde fuera. Algo respira al otro lado.";
        }
        else if (llave_necesaria == "atrancada") mensaje = "E - Examinar la barricada";
    }

    // ====================================
    // PUERTA DESBLOQUEADA Y ABIERTA
    // ====================================

    else if (abierta) {

        mensaje = "E - Cerrar puerta";
    }

    // ====================================
    // PUERTA DESBLOQUEADA Y CERRADA
    // ====================================

    else {

        mensaje = "E - Abrir puerta";
    }

    // ====================================
    // DIBUJAR MENSAJE
    // ====================================

    draw_text(
        gw / 2,
        gh - 30,
        mensaje
    );
}

// ========================================
// 2. RESTAURAR PROPIEDADES
// ========================================

draw_set_color(c_white);
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
