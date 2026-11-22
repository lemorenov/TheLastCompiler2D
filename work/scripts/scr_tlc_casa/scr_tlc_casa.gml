function tlc_casa_iniciar() {
    return {activa:true,x:204,y:250,direccion:"down",anim:1,moviendo:false,hablo:false,llaves:false,cafe:false,
        dialogo:false,nota:"",objetivo:"",salida:false,siguiente:-1};   // siguiente: linea tras el dialogo con Sofia (0.85)
}
function tlc_casa_obstaculos() {
    return [[64,112,176,154],[384,80,568,110],[300,168,376,210],[64,224,128,248],[408,154,424,164]];
}
function tlc_casa_libre(_x,_y) {
    if(_x<48 || _x>592 || _y<100 || _y>294)return false;
    var _r=tlc_casa_obstaculos();
    for(var _i=0;_i<array_length(_r);_i++) {
        var _b=_r[_i];
        if(_x-7<=_b[2] && _x+7>=_b[0] && _y-5<=_b[3] && _y>=_b[1])return false;
    }
    return true;
}
function tlc_casa_objetivo(_c) {
    var _puntos=[["sofia",416,160],["llaves",96,222],["cafe",320,166],["salida",560,280],["tv",232,104]],_mejor="",_dist=43;
    for(var _i=0;_i<array_length(_puntos);_i++) {
        var _p=_puntos[_i];if((_p[0]=="llaves" && _c.llaves) || (_p[0]=="cafe" && _c.cafe))continue;
        var _d=point_distance(_c.x,_c.y,_p[1],_p[2]);
        if(_d<_dist){_dist=_d;_mejor=_p[0];}
    }
    return _mejor;
}
function tlc_casa_step(_p) {
    var _c=_p.casa;_c.moviendo=false;
    if(_c.nota!="") {
        if(keyboard_check_pressed(vk_enter) || keyboard_check_pressed(vk_space) || tlc_raton_clic())_c.nota="";
        return;
    }
    if(_c.dialogo) {
        // 0.85: el bloque "casa" del guion, con su eleccion; al salir del bloque termina la conversacion.
        var _sig=tlc_guion_leer(_p),_r=tlc_prologo_rango(_p,"casa");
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
        if(tlc_casa_libre(_c.x+_dx,_c.y))_c.x+=_dx;
        if(tlc_casa_libre(_c.x,_c.y+_dy))_c.y+=_dy;
        _c.moviendo=_c.x!=_ox || _c.y!=_oy;
        if(_c.moviendo) {
            if(abs(_c.x-_ox)>abs(_c.y-_oy)+0.001)_c.direccion=_c.x>_ox?"right":"left";
            else if(abs(_c.y-_oy)>abs(_c.x-_ox)+0.001)_c.direccion=_c.y>_oy?"down":"up";
        }
        if(_c.moviendo)_c.anim=tlc_walk_advance(_c.anim,point_distance(_ox,_oy,_c.x,_c.y),67.2);
    }
    // Keep gait phase across stops and direction changes.
    _c.objetivo=tlc_casa_objetivo(_c);
    if(!keyboard_check_pressed(ord("E")))return;
    switch(_c.objetivo) {
        case "sofia":
            if(!_c.hablo){_c.dialogo=true;_p.indice=tlc_prologo_rango(_p,"casa")[0];_p.letras=0;_p.espera=8;_p.opcion=0;}
            else _c.nota="Sofia: Nos vemos esta noche. Y recuerda: hoy cocinas tu.";
            break;
        case "llaves":_c.llaves=true;_c.nota="Alan recoge las llaves del carro. Plaza 17, como todos los dias.";break;
        case "cafe":_c.cafe=true;_c.nota="El cafe aun esta caliente. Por un momento, la manana parece normal.";break;
        case "tv":_c.nota="En la television, un reportero frente a un hospital del centro: 'Las autoridades piden calma'. Detras de el, ambulancias en fila y gente con mascarilla.";break;
        case "salida":
            if(!_c.hablo)_c.nota="Antes de salir, habla con Sofia junto a la cocina.";
            else if(!_c.llaves)_c.nota="Faltan las llaves del carro. Estan sobre la mesa junto al sofa.";
            else {_c.salida=true;_c.activa=false;tlc_prologo_ir(_p,_c.siguiente>=0?_c.siguiente:tlc_prologo_rango(_p,"casa")[1]+1);_p.espera=12;}
            break;
    }
}
function tlc_casa_alan(_c) {
    if(tlc_unarmed_draw(_c.x,_c.y,_c.direccion,_c.anim,_c.moviendo,global.perfil.traje,1,1.4))return;
    var _spr=spr_alan_idle_down;
    switch(_c.direccion) {
        case "up":_spr=_c.moviendo?spr_alan_walk_up:spr_alan_idle_up;break;
        case "down":_spr=_c.moviendo?spr_alan_walk_down:spr_alan_idle_down;break;
        case "left":_spr=_c.moviendo?spr_alan_walk_left:spr_alan_idle_left;break;
        case "right":_spr=_c.moviendo?spr_alan_walk_right:spr_alan_idle_right;break;
    }
    if(global.perfil.traje!="original")_spr=tlc_f2_sprite(global.perfil.traje,_c.direccion);
    draw_set_color(make_color_rgb(43,40,35));draw_ellipse(_c.x-12,_c.y-3,_c.x+12,_c.y+3,false);
    var _frame=_c.moviendo?floor(_c.anim):(global.perfil.traje=="original"?0:1);
    draw_sprite_ext(_spr,_frame,_c.x,_c.y,1.4,1.4,0,c_white,1);
}
function tlc_casa_sofia(_x,_y) {draw_sprite_ext(spr_sofia_down,0,_x,_y,1.4,1.4,0,c_white,1);}
function tlc_casa_draw(_p) {
    var _c=_p.casa;
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    tlc_visual_rect(0,0,640,360,23,27,31);
    tlc_visual_rect(32,64,576,244,92,76,59);
    for(var _y=80;_y<300;_y+=16) {
        draw_set_color(make_color_rgb(112,91,67));draw_line(33,_y,607,_y);
        for(var _x=48+((_y div 16) mod 2)*40;_x<608;_x+=80)draw_line(_x,_y,_x,_y+15);
    }
    tlc_visual_rect(32,64,576,16,145,134,107);tlc_visual_rect(32,64,12,244,125,114,92);
    tlc_visual_rect(596,64,12,244,125,114,92);tlc_visual_rect(32,300,576,8,60,56,49);
    tlc_visual_rect(80,67,104,10,175,205,192);
    tlc_visual_rect(130,67,4,10,102,133,127);
    // Sunlight is a flat floor decal, without collision.
    draw_set_alpha(0.13);draw_set_color(make_color_rgb(255,223,152));
    draw_triangle(80,81,184,81,235,240,false);draw_triangle(80,81,235,240,120,240,false);draw_set_alpha(1);
    tlc_visual_rect(212,66,42,26,24,24,28);tlc_visual_rect(215,69,36,19,60+((_p.reloj div 8) mod 3)*15,80,105);   // television (0.85)
    tlc_visual_rect(192,120,84,160,77,100,83);draw_set_color(make_color_rgb(144,152,111));draw_rectangle(196,124,272,276,true);
    // Sofa and side table: visible footprints match the movement rectangles.
    tlc_visual_rect(64,112,113,43,48,79,67);tlc_visual_rect(64,112,113,7,88,121,94);
    tlc_visual_rect(72,123,44,24,70,104,82);tlc_visual_rect(124,123,44,24,70,104,82);
    tlc_visual_rect(64,224,65,25,111,82,53);tlc_visual_rect(67,226,59,17,139,103,64);
    if(!_c.llaves)tlc_visual_item(96,238,"llave_parqueadero");
    tlc_visual_rect(384,80,185,31,75,94,90);tlc_visual_rect(384,80,185,7,180,176,151);
    for(var _i=390;_i<532;_i+=44){tlc_visual_rect(_i,91,37,17,107,123,107);tlc_visual_rect(_i+15,94,8,2,188,185,146);}
    tlc_visual_rect(518,82,30,4,53,81,89);
    tlc_visual_rect(300,168,77,43,91,66,44);tlc_visual_rect(302,170,73,34,151,112,69);
    if(!_c.cafe){tlc_visual_rect(315,175,9,9,222,216,183);tlc_visual_rect(317,176,5,4,80,52,36);}
    tlc_visual_rect(348,179,13,9,210,202,169);tlc_visual_rect(350,181,9,5,158,115,62);
    tlc_visual_rect(536,292,48,9,60,88,84);
    tlc_visual_rotulo(537,278,"SALIDA",make_color_rgb(205,214,181));
    // Draw people in feet order for their overlap, using Alan's original sprites.
    if(_c.y<160)tlc_casa_alan(_c);
    tlc_casa_sofia(416,160);
    if(_c.y>=160)tlc_casa_alan(_c);
    draw_set_color(c_white);draw_text(20,12,(_c.hablo?"07:04":"07:00")+" / CASA DE ALAN");
    draw_set_color(make_color_rgb(164,211,185));
    draw_text(20,34,!_c.hablo?"Acercate a Sofia y pulsa E para hablar.":(!_c.llaves?"Recoge las llaves del carro junto al sofa.":"Todo listo. Acercate a la salida y pulsa E."));
    tlc_visual_rect(0,310,640,50,12,24,27);
    draw_set_color(c_white);
    var _accion="WASD: moverse | E: interactuar | ESC: pausa | TAB: omitir";
    if(_c.objetivo=="sofia")_accion="E - Hablar con Sofia";
    if(_c.objetivo=="llaves")_accion="E - Recoger las llaves del carro";
    if(_c.objetivo=="cafe")_accion="E - Tomar el cafe";
    if(_c.objetivo=="salida")_accion="E - Salir hacia el carro";
    if(_c.objetivo=="tv")_accion="E - Mirar las noticias";
    draw_text(20,320,_accion);
    if(_c.dialogo || _c.nota!="") {
        tlc_visual_rect(12,222,616,120,12,24,27);
        draw_set_color(make_color_rgb(164,211,185));draw_text(24,231,_c.dialogo?(_p.lineas[_p.indice].voz=="Sistema"?"":_p.lineas[_p.indice].voz):"CASA / 07:04");
        draw_set_color(c_white);var _texto=_c.dialogo?string_copy(_p.lineas[_p.indice].texto,1,floor(_p.letras)):_c.nota;
        draw_text_ext(24,254,_texto,17,590);
        draw_set_color(c_gray);draw_text(24,320,"ENTER / ESPACIO - Continuar | ESC - Pausa");
    }
    if(_p.pausa || _p.saltar) {
        draw_set_alpha(.96);draw_set_color(c_black);draw_rectangle(64,112,576,226,false);draw_set_alpha(1);
        draw_set_color(c_white);draw_text(88,132,_p.saltar?"Omitir la introduccion e ir a la oficina?":"PAUSA");
        draw_text(88,176,_p.saltar?"ENTER - Omitir | ESC - Volver":"ESC - Reanudar | M - Titulo");
    }
    draw_set_alpha(1);draw_set_color(c_white);draw_set_halign(fa_left);draw_set_valign(fa_top);
}
