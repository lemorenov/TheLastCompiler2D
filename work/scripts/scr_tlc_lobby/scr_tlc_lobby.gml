function tlc_lobby_iniciar() {
    return {activa:false,hecho:false,x:112,y:260,direccion:"up",anim:1,moviendo:false,hablo:false,dialogo:false,nota:"",objetivo:"",siguiente:-1};
}
function tlc_lobby_obstaculos() {
    return [[368,112,552,144],[64,112,176,144],[240,192,296,216],[320,174,336,184]];
}
function tlc_lobby_libre(_x,_y) {
    if(_x<48 || _x>592 || _y<100 || _y>294)return false;
    var _r=tlc_lobby_obstaculos();
    for(var _i=0;_i<array_length(_r);_i++) {
        var _b=_r[_i];
        if(_x-7<=_b[2] && _x+7>=_b[0] && _y-5<=_b[3] && _y>=_b[1])return false;
    }
    return true;
}
function tlc_lobby_objetivo(_c) {
    var _puntos=[["leo",328,180],["aviso",200,100],["recepcion",460,146],["ascensor",560,266]],_mejor="",_dist=43;
    for(var _i=0;_i<array_length(_puntos);_i++) {
        var _p=_puntos[_i],_d=point_distance(_c.x,_c.y,_p[1],_p[2]);
        if(_d<_dist){_dist=_d;_mejor=_p[0];}
    }
    return _mejor;
}
function tlc_lobby_step(_p) {
    var _c=_p.lobby;_c.moviendo=false;
    if(_c.nota!="") {
        if(keyboard_check_pressed(vk_enter) || keyboard_check_pressed(vk_space) || tlc_raton_clic())_c.nota="";
        return;
    }
    if(_c.dialogo) {
        // 0.85: el bloque "lobby" del guion; al salir del bloque termina la conversacion (Alan sigue en el lobby).
        var _sig=tlc_guion_leer(_p),_r=tlc_prologo_rango(_p,"lobby");
        if(_sig<0)return;
        if(_sig>=_r[0] && _sig<=_r[1]){_p.indice=_sig;_p.letras=0;_p.espera=8;}
        else {_c.hablo=true;_c.dialogo=false;_c.siguiente=_sig;_p.letras=0;_p.espera=8;}
        return;
    }
    var _h=keyboard_check(ord("D"))-keyboard_check(ord("A"));
    var _v=keyboard_check(ord("S"))-keyboard_check(ord("W"));
    var _l=point_distance(0,0,_h,_v);
    if(_l>0) {
        if(abs(_h)>0)_c.direccion=_h>0?"right":"left";else _c.direccion=_v>0?"down":"up";
        var _dx=_h/_l*2.5,_dy=_v/_l*2.5,_ox=_c.x,_oy=_c.y;
        // Axis separation allows sliding along furniture without crossing it.
        if(tlc_lobby_libre(_c.x+_dx,_c.y))_c.x+=_dx;
        if(tlc_lobby_libre(_c.x,_c.y+_dy))_c.y+=_dy;
        _c.moviendo=_c.x!=_ox || _c.y!=_oy;
        if(_c.moviendo) {
            if(abs(_c.x-_ox)>abs(_c.y-_oy)+0.001)_c.direccion=_c.x>_ox?"right":"left";
            else if(abs(_c.y-_oy)>abs(_c.x-_ox)+0.001)_c.direccion=_c.y>_oy?"down":"up";
        }
        if(_c.moviendo)_c.anim=tlc_walk_advance(_c.anim,point_distance(_ox,_oy,_c.x,_c.y),67.2);
    }
    // Keep gait phase across stops and direction changes.
    _c.objetivo=tlc_lobby_objetivo(_c);
    if(!keyboard_check_pressed(ord("E")))return;
    switch(_c.objetivo) {
        case "leo":
            if(!_c.hablo){_c.dialogo=true;_p.indice=tlc_prologo_rango(_p,"lobby")[0];_p.letras=0;_p.espera=8;_p.opcion=0;}
            else _c.nota="Leo: Tus llaves estan en buenas manos. Nos vemos al almuerzo... y no olvides mi cafe.";
            break;
        case "aviso":_c.nota="AVISO: los ascensores se desactivan durante una emergencia. Usa las escaleras de emergencia. Seguridad esta en el Piso 3.";break;
        case "recepcion":_c.nota="Registro de entrada: Alan Miller, Sistemas, piso 3. El turno comienza a las 08:00. Hay varias llamadas sin responder.";break;
        case "ascensor":
            if(!_c.hablo)_c.nota="Leo esta junto a la mesa del centro. Acercate a saludar antes de subir.";
            else {_c.hecho=true;_c.activa=false;tlc_prologo_ir(_p,_c.siguiente>=0?_c.siguiente:tlc_prologo_rango(_p,"lobby")[1]+1);_p.espera=12;}
            break;
    }
}
function tlc_lobby_leo(_x,_y) {draw_sprite_ext(spr_leo_humano_down,0,_x,_y,1.4,1.4,0,c_white,1);}
function tlc_lobby_draw(_p) {
    var _c=_p.lobby;draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    tlc_visual_rect(0,0,640,360,16,26,34);tlc_visual_rect(32,64,576,244,56,76,81);
    for(var _x=32;_x<608;_x+=32)for(var _y=80;_y<300;_y+=32) {
        draw_set_color(make_color_rgb(47,66,72));draw_rectangle(_x,_y,_x+31,_y+31,true);
    }
    tlc_visual_rect(32,64,576,16,110,132,133);tlc_visual_rect(32,64,12,244,75,99,105);
    tlc_visual_rect(596,64,12,244,75,99,105);tlc_visual_rect(32,300,576,8,33,50,59);
    tlc_visual_rect(80,68,104,8,164,201,204);tlc_visual_rect(432,68,104,8,164,201,204);
    tlc_visual_rect(64,112,113,33,47,74,79);tlc_visual_rect(68,116,48,23,69,104,104);tlc_visual_rect(124,116,48,23,69,104,104);
    tlc_visual_rect(368,112,185,33,92,83,64);tlc_visual_rect(368,112,185,5,158,156,131);
    tlc_visual_rect(440,117,30,13,28,49,59);tlc_visual_rect(443,119,24,7,81,141,144);
    tlc_visual_rotulo(416,152,"RECEPCION",c_silver);
    tlc_visual_rect(240,192,57,25,124,109,79);tlc_visual_rect(248,197,17,8,190,197,175);
    tlc_visual_rect(188,83,25,20,174,192,172);tlc_visual_rotulo(190,87,"AVISO",make_color_rgb(36,63,69));
    tlc_visual_rect(540,232,44,64,94,118,124);tlc_visual_rect(545,236,16,54,123,145,149);
    tlc_visual_rect(563,236,16,54,123,145,149);tlc_visual_rect(584,252,4,10,160,190,160);
    tlc_visual_rotulo(543,221,"PISO 3",c_silver);
    if(_c.y<180)tlc_casa_alan(_c);tlc_lobby_leo(328,180);if(_c.y>=180)tlc_casa_alan(_c);
    draw_set_color(c_white);draw_text(20,12,(_c.hablo?"07:43":"07:40")+" / LOBBY DE LA EMPRESA");
    draw_set_color(make_color_rgb(164,211,185));draw_text(20,34,_c.hablo?"Dirigete al ascensor y pulsa E para subir al Piso 3.":"Busca a Leo y pulsa E para saludar.");
    tlc_visual_rect(0,310,640,50,12,24,27);draw_set_color(c_white);
    var _accion="WASD: moverse | E: interactuar | ESC: pausa | TAB: omitir";
    if(_c.objetivo=="leo")_accion="E - Hablar con Leo";
    if(_c.objetivo=="aviso")_accion="E - Leer aviso de evacuacion";
    if(_c.objetivo=="recepcion")_accion="E - Revisar el registro de entrada";
    if(_c.objetivo=="ascensor")_accion="E - Subir a la oficina / Piso 3";
    draw_text(20,320,_accion);
    if(_c.dialogo || _c.nota!="") {
        tlc_visual_rect(12,222,616,120,12,24,27);draw_set_color(make_color_rgb(164,211,185));
        draw_text(24,231,_c.dialogo?(_p.lineas[_p.indice].voz=="Sistema"?"":_p.lineas[_p.indice].voz):"LOBBY / 07:40");
        draw_set_color(c_white);draw_text_ext(24,254,_c.dialogo?string_copy(_p.lineas[_p.indice].texto,1,floor(_p.letras)):_c.nota,17,590);
        draw_set_color(c_gray);draw_text(24,320,"ENTER / ESPACIO - Continuar | ESC - Pausa");
    }
    if(_p.pausa || _p.saltar) {
        draw_set_alpha(.96);draw_set_color(c_black);draw_rectangle(64,112,576,226,false);draw_set_alpha(1);
        draw_set_color(c_white);draw_text(88,132,_p.saltar?"Omitir la introduccion e ir a la oficina?":"PAUSA");
        draw_text(88,176,_p.saltar?"ENTER - Omitir | ESC - Volver":"ESC - Reanudar | M - Titulo");
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
