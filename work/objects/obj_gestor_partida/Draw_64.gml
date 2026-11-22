if(global.audio_panel){tlc_audio_draw();exit;}
if(global.pausa && global.panel=="diario"){tlc_diario_draw();exit;}
if(room==rm_prologo || room==rm_final){tlc_prologo_draw();exit;}
if (global.menu == "juego" && !global.pausa) {tlc_hud();exit;}
var _gw = display_get_gui_width();
var _gh = display_get_gui_height();
draw_set_alpha(global.pausa ? 0.9 : 1);
draw_set_color(make_color_rgb(8, 14, 19));
draw_rectangle(0, 0, _gw, _gh, false);
draw_set_alpha(1);
draw_set_halign(fa_center);
draw_set_valign(fa_middle);
draw_set_color(c_white);
if (global.pausa) {
    if(global.confirmar_titulo) {
        draw_text(_gw/2,100,"VOLVER AL TITULO");
        draw_text(_gw/2,155,"El progreso desde el ultimo guardado se perdera.");
        draw_text(_gw/2,185,"Tus partidas guardadas se conservan.");
        tlc_boton_dibujar(140,233,300,257,"ENTER - Salir",tlc_raton_en(140,233,300,257));
        tlc_boton_dibujar(340,233,500,257,"ESC - Seguir en pausa",tlc_raton_en(340,233,500,257));
        draw_set_color(c_white);draw_set_alpha(1);
        draw_set_halign(fa_left);draw_set_valign(fa_top);exit;
    }
    draw_text(_gw / 2, 100, "PAUSA");
    // v1.1: una opción por fila; con el ratón encima se resalta y el clic la elige (tlc_pausa_raton).
    var _op=tlc_pausa_opciones();
    for(var _i=0;_i<array_length(_op);_i++)tlc_boton_dibujar(200,148+_i*28,440,172+_i*28,_op[_i],tlc_raton_en(200,148+_i*28,440,172+_i*28));
    draw_set_halign(fa_center);draw_set_valign(fa_middle);
    draw_set_color(c_gray);
    draw_text(_gw / 2, 300, "Guarda en las salas seguras: 518 (P5), 418 (P4), 211 (P2) y garita S4.");
} else if (global.menu == "logo_asi" || global.menu == "logo_lab") {
    var _spr = global.menu == "logo_asi" ? spr_logo_asi : spr_logo_lab;
    var _scale = min((_gw - 80) / sprite_get_width(_spr), (_gh - 70) / sprite_get_height(_spr));
    draw_sprite_ext(_spr, 0, (_gw - sprite_get_width(_spr) * _scale) / 2,
        (_gh - sprite_get_height(_spr) * _scale) / 2, _scale, _scale, 0, c_white, 1);
} else {
    // 0.66: titulo y menus al estilo de los remakes de Resident Evil (scr_tlc_titulo).
    switch (global.menu) {
        case "titulo":tlc_titulo_draw("2D | Version 0.85 - Fase 1");break;
        case "principal":tlc_menu_principal_draw();break;
        case "dificultad":tlc_menu_dificultad_draw();break;
        case "semestre":tlc_menu_semestre_draw();break;
        case "cargar":tlc_menu_cargar_draw();break;
        case "otros":tlc_menu_extras_draw();break;
        case "creditos":tlc_menu_creditos_draw();break;
    }
    tlc_menu_fundido();
}
draw_set_color(c_white);
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
