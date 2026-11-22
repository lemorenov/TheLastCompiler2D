if(vida<=0) {
    draw_sprite_ext(spr_f2_sangre_charco,0,x,y,0.65,0.5,0,c_white,0.8);draw_set_color(c_white);exit;
}
// v1.1: sin iconos ni barras sobre la cabeza. El ataque se anuncia con el cuerpo (tiembla antes de lanzarse) y
// cada tipo se distingue por su piel (tlc_f2_enemy_draw).
tlc_f2_enemy_draw(id);
