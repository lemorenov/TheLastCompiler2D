if(vida>0 && fase_director=="rafaga") {
 var _dir="right";if(dash_dir>=45 && dash_dir<135)_dir="up";else if(dash_dir>=135 && dash_dir<225)_dir="left";else if(dash_dir>=225 && dash_dir<315)_dir="down";
 var _spr=tlc_f2_sprite("director",_dir);
 for(var _i=3;_i>=1;_i--)draw_sprite_ext(_spr,walk_frame,x-lengthdir_x(_i*5,dash_dir),y-lengthdir_y(_i*5,dash_dir),1,1,0,make_color_rgb(155,120,220),0.12*(4-_i));
}
event_inherited();
if(vida<=0)exit;
draw_set_color(c_fuchsia);draw_circle(x,y-26,4,false);
if(fase_director=="marca") {
    draw_line_width(x,y,area_x,area_y,2);
    draw_circle(area_x,area_y,22,true);
    draw_circle(area_x,area_y,max(2,22*(48-reloj_director)/48),true);
    draw_line(area_x-5,area_y,area_x+5,area_y);
}
draw_set_color(c_white);
