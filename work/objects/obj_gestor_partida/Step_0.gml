tlc_audio_step();
if(room!=rm_prologo && room!=rm_final)tlc_miedo_step();   // 0.84: miedo constante
if(room==rm_prologo || room==rm_final)exit;
if(global.aviso_tiempo>0)global.aviso_tiempo--;
if(!tlc_simulacion())exit;
if(variable_struct_exists(global.super,"tiempo"))global.super.tiempo++;   // v1.1: tiempo de juego para el rango
tlc_combate_fx_step();
tlc_mapa_registrar_zona();
tlc_leo_presagios_step();   // v1.1: Leo antes del final
tlc_hud_step();
if(global.invulnerable>0)global.invulnerable--;
if(global.ataque_cd>0)global.ataque_cd--;
if(global.trazo>0)global.trazo--;
if(global.ruido.tiempo>0)global.ruido.tiempo--;
tlc_recarga_step();
if(global.super.dificultad==3 && global.super.linterna && global.super.luz) {
    global.super.bateria=max(0,global.super.bateria-100/(60*180));
    if(global.super.bateria==0)global.super.luz=false;
}
