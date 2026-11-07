if(vida<=0) {
    draw_sprite_ext(spr_f2_sangre_charco,0,x,y,0.65,0.5,0,c_white,0.8);draw_set_color(c_white);exit;
}
tlc_f2_enemy_draw(id);
if(golpe>0) {
    draw_set_color(make_color_rgb(45,25,25));draw_rectangle(x-8,y-38,x+8,y-35,false);
    draw_set_color(c_red);draw_rectangle(x-8,y-38,x-8+16*clamp(1-golpe/24,0,1),y-35,false);
    // Outline remains readable without relying only on the red fill.
    draw_set_color(c_white);draw_rectangle(x-8,y-38,x+8,y-35,true);
}
if(aturdido>0) {
    draw_set_color(c_white);
    draw_line(x-3,y-42,x,y-45);draw_line(x,y-45,x+3,y-42);
    draw_line(x+3,y-42,x,y-39);draw_line(x,y-39,x-3,y-42);
}

if(sentido!="normal") {
    draw_set_color(c_white);
    if(sentido=="luz")draw_circle(x,y-19,2,true);
    else {draw_line(x-3,y-21,x-3,y-17);draw_line(x+3,y-21,x+3,y-17);}
    draw_set_color(c_white);
}
