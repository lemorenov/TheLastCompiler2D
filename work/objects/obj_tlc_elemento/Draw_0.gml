if(tipo=="fantasma"){tlc_fantasma_draw(id);exit;}
if(tipo=="director" || tipo=="encuentro")exit;   // 0.82: disparador invisible del jefe (sin circulo amarillo)
if((item=="momo" || tipo=="secreto" || tipo=="pared_secreta") && !tlc_elemento_oculto_visible(id))exit;
// Iconos y mobiliario por codigo; conservan posicion y rango de interaccion.
var _color=make_color_rgb(127,186,166);
if(tipo=="salida")_color=make_color_rgb(120,165,220);
if(tipo=="guardar" || tipo=="sofa")_color=make_color_rgb(120,220,160);
if(tipo=="escondite")_color=make_color_rgb(138,120,90);
draw_set_color(_color);
if(tipo=="pickup" && item=="momo") {
    draw_set_color(make_color_rgb(215,159,85));draw_circle(x,y-7,6,false);
    draw_triangle(x-6,y-9,x-5,y-16,x-1,y-11,false);
    draw_triangle(x+6,y-9,x+5,y-16,x+1,y-11,false);
    draw_set_color(c_black);draw_circle(x-2,y-8,1,false);draw_circle(x+2,y-8,1,false);
} else if(tipo=="auto") {
    draw_set_color(make_color_rgb(45,110,132));draw_roundrect(x-26,y-22,x+26,y,false);
    draw_set_color(make_color_rgb(160,195,200));draw_rectangle(x-13,y-19,x+13,y-9,false);
} else if(tipo=="pickup") {
    if(string_pos("llave_",item)==1)draw_sprite(spr_f2_llave,0,x,y-6);else tlc_visual_item(x,y,item);
} else if(tipo=="guardar") {
    tlc_visual_rect(x-12,y-4,25,5,85,111,110);
    tlc_visual_rect(x-10,y-16,21,13,43,61,65);tlc_visual_rect(x-8,y-14,17,9,83,154,137);
    tlc_visual_rect(x-7,y-1,15,1,142,166,150);
} else if(tipo=="salida") {
    if(requiere!="" && !tlc_llave(requiere))draw_set_color(make_color_rgb(193,119,66));
    draw_rectangle(x-8,y-16,x+8,y,true);draw_line(x-5,y-7,x+5,y-7);draw_line(x+2,y-10,x+5,y-7);
} else if(tipo=="escondite") {
    tlc_visual_rect(x-12,y-28,25,29,70,86,85);tlc_visual_rect(x-10,y-26,21,24,96,109,101);
    tlc_visual_rect(x,y-26,1,24,43,61,62);tlc_visual_rect(x-3,y-14,1,4,192,184,143);
    for(var _i=0;_i<3;_i++)tlc_visual_rect(x-7,y-23+_i*3,12,1,48,68,68);
}
else if(tipo=="cuadro") {
    // v1.1: panel electrico de pared con su piloto: rojo sin fusible, verde con energia.
    tlc_visual_rect(x-9,y-26,19,24,58,62,66);tlc_visual_rect(x-7,y-24,15,20,82,88,94);
    for(var _i=0;_i<4;_i++)tlc_visual_rect(x-5+_i*3,y-20,2,8,40,44,48);
    if(tlc_llave("energia_servidores"))tlc_visual_rect(x-1,y-9,3,3,80,230,120);else tlc_visual_rect(x-1,y-9,3,3,220,60,50);
}
else if(tipo=="monumento") {
    // El dibujo es el propio monumento (mueble del mapa).
}
else if(tipo=="baul") {
    tlc_visual_rect(x-12,y-14,25,14,92,64,40);tlc_visual_rect(x-12,y-14,25,4,130,96,56);
    tlc_visual_rect(x-2,y-10,5,4,200,180,90);
}
else if(tipo=="pared_secreta") {
    // Grieta: solo se ve con la linterna (o muy de cerca).
    draw_set_color(make_color_rgb(200,190,150));
    draw_line(x-6,y-10,x-1,y-4);draw_line(x-1,y-4,x+4,y-9);draw_line(x+4,y-9,x+7,y-2);
}
else if(tipo=="ascensor") {
    // Botonera de llamada: placa metalica con dos pulsadores apagados.
    tlc_visual_rect(x-4,y-14,9,12,150,156,154);tlc_visual_rect(x-2,y-12,5,3,60,30,30);tlc_visual_rect(x-2,y-7,5,3,60,30,30);
}
else if(tipo=="sofa") {
    tlc_visual_rect(x-20,y-15,41,16,43,85,76);tlc_visual_rect(x-17,y-11,15,9,68,117,99);
    tlc_visual_rect(x+2,y-11,15,9,68,117,99);tlc_visual_rect(x-20,y-15,41,3,88,140,112);
}
else {
    tlc_visual_rect(x-5,y-12,11,13,186,192,166);
    for(var _i=0;_i<3;_i++)tlc_visual_rect(x-3,y-9+_i*3,7,1,81,106,101);
}
draw_set_color(c_white);

if(global.interaccion_objetivo==id && !global.oculto && global.panel=="" && global.ui_owner==noone) {
    draw_set_color(make_color_rgb(192,236,201));
    draw_line(x-16,y-18,x-16,y-12);draw_line(x-16,y-18,x-10,y-18);
    draw_line(x+16,y-18,x+16,y-12);draw_line(x+16,y-18,x+10,y-18);
    draw_set_color(c_white);
}

if(tipo=="nota" && tlc_nota_leida(clave)) {
    draw_set_color(c_white);
    draw_line(x+7,y-10,x+10,y-7);draw_line(x+10,y-7,x+15,y-13);
    draw_set_color(c_white);
}
