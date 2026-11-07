if(global.oculto)image_alpha=0.3;
else if(global.invulnerable>0)image_alpha=(global.invulnerable div 5) mod 2==0?0.4:1;
else image_alpha=1;
tlc_f2_alan_draw(id);
if(global.trazo>0 && !global.muerto) {
    var _tip=tlc_armed_tip(id);
    draw_set_color(global.super.arma!="cuchillo"?c_yellow:c_white);
    if(array_length(global.trazo_rayos)>0) {
        draw_set_color(c_yellow);
        for(var _i=0;_i<array_length(global.trazo_rayos);_i++)draw_line(_tip.x,_tip.y,global.trazo_rayos[_i].x,global.trazo_rayos[_i].y);
    } else draw_line(_tip.x,_tip.y,global.trazo_x,global.trazo_y);
    draw_set_color(c_white);
}

tlc_combate_fx_draw(id);
