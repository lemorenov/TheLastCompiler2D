function tlc_audio_valido(_v) {
    if(!is_struct(_v))return false;
    var _campos=["general","efectos","ambiente"];
    for(var _i=0;_i<3;_i++) {
        if(!variable_struct_exists(_v,_campos[_i]))return false;
        var _n=variable_struct_get(_v,_campos[_i]);
        if(!is_real(_n) || is_nan(_n) || is_infinity(_n) || _n<0 || _n>1)return false;
    }
    return variable_struct_exists(_v,"silencio") && is_bool(_v.silencio);
}
function tlc_audio_init() {
    if(variable_global_exists("audio_iniciado"))return;
    global.audio_iniciado=true;global.audio_voces=[];global.audio_amb=-1;
    global.audio_nivel=0;global.audio_panel=false;global.audio_fila=0;
}
function tlc_audio_ganancia(_ambiente) {
    var _v=global.perfil.audio;
    return _v.silencio?0:_v.general*(_ambiente?_v.ambiente:_v.efectos);
}
function tlc_sonido(_nombre) {
    if(!variable_global_exists("audio_iniciado"))return;
    var _gain=tlc_audio_ganancia(false);if(_gain<=0)return;
    var _asset=asset_get_index("snd_tlc_"+_nombre);if(_asset==-1)return;
    var _base=_nombre=="paso"?0.3:0.7;
    // Cap effects independently from the ambience voice.
    if(array_length(global.audio_voces)>=24) {
        audio_stop_sound(global.audio_voces[0].voz);array_delete(global.audio_voces,0,1);
    }
    var _voz=audio_play_sound(_asset,_nombre=="paso"?1:5,false,_gain*_base);
    array_push(global.audio_voces,{voz:_voz,base:_base});
}
/// 0.84: efecto con volumen propio (0-1), para sustos lejanos, latido y respiracion (scr_tlc_miedo).
function tlc_sonido_vol(_nombre,_vol) {
    if(!variable_global_exists("audio_iniciado"))return;
    var _gain=tlc_audio_ganancia(false);if(_gain<=0 || _vol<=0)return;
    var _asset=asset_get_index("snd_tlc_"+_nombre);if(_asset==-1)return;
    if(array_length(global.audio_voces)>=24) {
        audio_stop_sound(global.audio_voces[0].voz);array_delete(global.audio_voces,0,1);
    }
    var _base=clamp(_vol,0,1);
    var _voz=audio_play_sound(_asset,3,false,_gain*_base);
    array_push(global.audio_voces,{voz:_voz,base:_base});
}
function tlc_audio_step() {
    tlc_audio_init();
    tlc_lluvia_step();   // v1.1: la tormenta (scr_tlc_lluvia)
    tlc_zumbido_step();   // v1.1: el zumbido de los servidores del Piso 2
    tlc_sensor_step();    // v1.1: luces con sensor de presencia del Piso 1
    tlc_goteo_step();     // v1.1: goteo en el parqueadero
    var _fx=tlc_audio_ganancia(false);
    var _detener=global.pausa || global.muerto || global.menu!="juego" || room==rm_prologo || room==rm_final;
    for(var _i=array_length(global.audio_voces)-1;_i>=0;_i--) {
        var _v=global.audio_voces[_i];
        if(_fx<=0 || _detener)audio_stop_sound(_v.voz);
        if(!audio_is_playing(_v.voz))array_delete(global.audio_voces,_i,1);
        else audio_sound_gain(_v.voz,_fx*_v.base,0);
    }
    var _target=0;
    if(!_detener) {
        var _a=instance_find(obj_alan,0);
        if(instance_exists(_a))_target=tlc_audio_ganancia(true)*(tlc_seguro(_a.x,_a.y)?0.25:min(1,0.65*(1+0.25*min(1,tlc_etapa()/6))));   // 0.84: la noche pesa mas
    }
    if(global.perfil.audio.silencio || global.perfil.audio.general==0 || global.perfil.audio.ambiente==0)global.audio_nivel=0;
    else global.audio_nivel=lerp(global.audio_nivel,_target,0.05);
    if(global.audio_nivel<0.002 && _target==0) {
        if(global.audio_amb!=-1)audio_stop_sound(global.audio_amb);
        global.audio_amb=-1;global.audio_nivel=0;
    } else {
        if(global.audio_amb==-1 || !audio_is_playing(global.audio_amb))global.audio_amb=audio_play_sound(snd_tlc_ambiente,0,true,global.audio_nivel);
        else audio_sound_gain(global.audio_amb,global.audio_nivel,0);
    }
}
function tlc_audio_input() {
    if(!global.audio_panel)return false;
    global.input_locked=true;global.entrada_usada=true;
    // Ratón (v1.1): 5 filas en y = 105 + i * 30; botones < y > a los lados; el botón de volver en y = 312.
    var _m=tlc_raton_lista(global.audio_fila,180,91,460,30,28,5);global.audio_fila=_m.indice;
    var _rd=0;
    if(_m.elegir) {
        if(tlc_raton_x()<250)_rd=-1;
        else if(tlc_raton_x()>390)_rd=1;
        else if(global.audio_fila>=3)_rd=1;
    }
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras() || tlc_raton_boton(200,300,440,324)) {
        global.audio_panel=false;
        if(global.perfil_pendiente && !tlc_perfil_guardar())tlc_aviso("Audio activo. No se pudo guardar la configuracion.");
        return true;
    }
    if(keyboard_check_pressed(vk_up))global.audio_fila=max(0,global.audio_fila-1);
    if(keyboard_check_pressed(vk_down))global.audio_fila=min(4,global.audio_fila+1);
    var _delta=keyboard_check_pressed(vk_right)-keyboard_check_pressed(vk_left)+_rd;
    if(global.audio_fila<3 && _delta!=0) {
        var _campos=["general","efectos","ambiente"];var _campo=_campos[global.audio_fila];
        variable_struct_set(global.perfil.audio,_campo,clamp(round((variable_struct_get(global.perfil.audio,_campo)+_delta*0.1)*10)/10,0,1));
        global.perfil_pendiente=true;
    }
    if(global.audio_fila==3 && (_delta!=0 || keyboard_check_pressed(vk_enter))) {
        global.perfil.audio.silencio=!global.perfil.audio.silencio;global.perfil_pendiente=true;
    }
    if(global.audio_fila==4 && (_delta!=0 || keyboard_check_pressed(vk_enter)))tlc_pantalla_alternar();   // v1.1
    return true;
}
function tlc_audio_draw() {
    draw_set_alpha(1);draw_set_color(make_color_rgb(8,14,19));draw_rectangle(0,0,640,360,false);
    draw_set_halign(fa_center);draw_set_valign(fa_middle);draw_set_color(c_white);
    draw_text(320,55,"AJUSTES");
    var _labels=["General","Efectos","Ambiente","Silencio","Pantalla completa (F11)"];
    var _v=global.perfil.audio;
    var _values=[string(round(_v.general*100))+"%",string(round(_v.efectos*100))+"%",string(round(_v.ambiente*100))+"%",_v.silencio?"SI":"NO",(variable_struct_exists(global.perfil,"pantalla_completa") && global.perfil.pantalla_completa)?"SI":"NO"];
    for(var _i=0;_i<5;_i++) {
        draw_set_color(_i==global.audio_fila?c_lime:c_white);
        draw_text(320,105+_i*30,(_i==global.audio_fila?"> ":"")+_labels[_i]+": "+_values[_i]);
        // v1.1: botones para el ratón (clic en < o > ajusta; en Silencio, el clic cambia)
        if(_i<3){draw_set_color(tlc_raton_en(180,91+_i*30,250,119+_i*30)?c_lime:c_gray);draw_text(200,105+_i*30,"<");
            draw_set_color(tlc_raton_en(390,91+_i*30,460,119+_i*30)?c_lime:c_gray);draw_text(440,105+_i*30,">");}
    }
    draw_set_color(c_gray);draw_text(320,268,"Flechas o raton: elegir y ajustar");
    tlc_boton_dibujar(200,300,440,324,"ESC - Guardar ajustes y volver",tlc_raton_en(200,300,440,324));
    draw_set_halign(fa_center);draw_set_valign(fa_middle);
    draw_set_halign(fa_left);draw_set_valign(fa_top);draw_set_color(c_white);
}
