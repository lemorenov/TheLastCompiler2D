event_inherited();
if(vida<=0)exit;
draw_set_color(c_red);
draw_circle(x,y-26,4,false);
if(fase_leo=="aviso") {
    var _rango=0;
    for(var _i=4;_i<=112;_i+=4) {
        if(!tlc_linea_libre(x,y,x+lengthdir_x(_i,direccion_carga),y+lengthdir_y(_i,direccion_carga)))break;
        _rango=_i;
    }
    draw_line(x,y,x+lengthdir_x(_rango,direccion_carga),y+lengthdir_y(_rango,direccion_carga));
}
draw_set_color(c_white);
