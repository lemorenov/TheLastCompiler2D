draw_clear(make_color_rgb(23,30,39));
draw_set_color(make_color_rgb(42,53,64));
for(var _gx=16;_gx<=304;_gx+=16)draw_line(_gx,80,_gx,280);
for(var _gy=80;_gy<=280;_gy+=16)draw_line(16,_gy,304,_gy);
draw_set_color(make_color_rgb(100,126,142));draw_rectangle(16,80,304,280,true);
draw_line(350,280,620,280);
draw_set_color(c_white);
draw_text(16,14,"FASE 1 / ALAN ORIGINAL / SIN ARMAS / 0.57");
draw_text(16,40,"WASD mover | SHIFT lento | TAB ciclo automatico");
draw_text(16,56,"ESPACIO pausa | N paso fino | flechas girar en pausa | R reiniciar");
var _visible=tlc_unarmed_draw(px,py,facing,phase,moving,"original",1,1);
tlc_unarmed_draw(480,280,facing,phase,moving,"original",1,6);
draw_set_color(c_white);draw_text(24,290,"Tamano real / limite de movimiento");draw_text(380,290,"Ampliacion x6 / mismo dibujo");
draw_text(16,318,"Direccion: "+facing+" | fase: "+string_format(phase,1,2)+" | "+(moving?"CAMINAR":"REPOSO")+(paused?" / PAUSA":""));

if(!_visible) {
    draw_set_color(c_white);
    draw_text(24,110,"ERROR: faltan sprites de Alan");
    draw_text(24,130,"Direccion: "+facing);
    draw_text(24,150,"Sprite: "+string(tlc_f2_sprite(moving?"alan_walk":"alan_idle",facing)));
    draw_text(24,170,"Modo provisional: cuerpo completo");
    draw_text(24,210,"Desactiva Remove unused assets");
    draw_text(24,230,"y limpia la compilacion.");
}
