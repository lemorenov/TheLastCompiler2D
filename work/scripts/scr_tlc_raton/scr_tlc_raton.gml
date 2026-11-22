// ========================================
// THE LAST COMPILER 2D
// scr_tlc_raton — el ratón en la interfaz (v1.1, como en la v2)
// Pasar el ratón por encima de una opción la resalta; el clic izquierdo la elige; el clic derecho es «volver»
// (como ESC). El teclado sigue funcionando igual: el resaltado solo cambia cuando el ratón se mueve, así que no
// pelea con W/S. Coordenadas en la GUI de 640 x 360 (obj_gestor_partida).
// ========================================

function tlc_raton_init() {
    if(!variable_global_exists("raton") || !is_struct(global.raton))global.raton={x:-1,y:-1,movido:false};
}
/// Una vez por fotograma, al principio (Begin Step de obj_gestor_partida): si el ratón se movió.
function tlc_raton_actualizar() {
    tlc_raton_init();
    var _x=device_mouse_x_to_gui(0),_y=device_mouse_y_to_gui(0);
    global.raton.movido=(_x!=global.raton.x || _y!=global.raton.y);
    global.raton.x=_x;global.raton.y=_y;
}
function tlc_raton_x() {return device_mouse_x_to_gui(0);}
function tlc_raton_y() {return device_mouse_y_to_gui(0);}
function tlc_raton_movido() {tlc_raton_init();return global.raton.movido;}
function tlc_raton_clic() {return mouse_check_button_pressed(mb_left);}
function tlc_raton_atras() {return mouse_check_button_pressed(mb_right);}
/// true si el ratón está dentro del rectángulo (GUI).
function tlc_raton_en(_x0,_y0,_x1,_y1) {
    var _x=tlc_raton_x(),_y=tlc_raton_y();
    return _x>=_x0 && _x<=_x1 && _y>=_y0 && _y<=_y1;
}
/// Clic izquierdo dentro del rectángulo.
function tlc_raton_boton(_x0,_y0,_x1,_y1) {
    return tlc_raton_clic() && tlc_raton_en(_x0,_y0,_x1,_y1);
}
/// Fila de una lista bajo el ratón: _n filas de _alto px, una cada _paso px desde _y0, entre _x0 y _x1. -1 si ninguna.
function tlc_raton_fila(_x0,_y0,_x1,_paso,_alto,_n) {
    var _x=tlc_raton_x(),_y=tlc_raton_y();
    if(_x<_x0 || _x>_x1)return -1;
    for(var _i=0;_i<_n;_i++)if(_y>=_y0+_i*_paso && _y<=_y0+_i*_paso+_alto)return _i;
    return -1;
}
/// Una lista con el ratón: al moverse resalta la fila de debajo y el clic la elige.
/// Devuelve {indice, elegir}: el índice resaltado (o el que había) y si se hizo clic en una fila.
function tlc_raton_lista(_indice,_x0,_y0,_x1,_paso,_alto,_n) {
    var _r={indice:_indice,elegir:false};
    var _f=tlc_raton_fila(_x0,_y0,_x1,_paso,_alto,_n);
    if(_f<0)return _r;
    if(tlc_raton_movido())_r.indice=_f;
    if(tlc_raton_clic()){_r.indice=_f;_r.elegir=true;}
    return _r;
}
/// Un botón de texto centrado: fondo oscuro y, con el ratón encima, resaltado (borde y texto claros).
function tlc_boton_dibujar(_x0,_y0,_x1,_y1,_texto,_encima) {
    draw_set_alpha(_encima?0.85:0.45);
    draw_set_color(_encima?make_color_rgb(70,20,20):c_black);draw_rectangle(_x0,_y0,_x1,_y1,false);
    draw_set_alpha(1);
    draw_set_color(_encima?make_color_rgb(235,225,190):make_color_rgb(90,86,78));draw_rectangle(_x0,_y0,_x1,_y1,true);
    draw_set_halign(fa_center);draw_set_valign(fa_middle);
    draw_set_color(_encima?make_color_rgb(235,225,190):c_white);
    draw_text((_x0+_x1)/2,(_y0+_y1)/2,_texto);
    draw_set_color(c_white);
}
/// Rueda del ratón: -1 hacia arriba, 1 hacia abajo, 0 sin moverla.
function tlc_raton_rueda() {return mouse_wheel_down()-mouse_wheel_up();}
