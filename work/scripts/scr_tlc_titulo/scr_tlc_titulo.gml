// ========================================
// THE LAST COMPILER 2D
// scr_tlc_titulo — pantalla de titulo y menus al estilo de los remakes de Resident Evil (0.66)
// Todo se dibuja por codigo en la GUI de 640 x 352: no hay sprites nuevos.
// ========================================

// ------------------------------------------------------------------------------------------
// Escena de fondo: la torre de LabGit de noche, bajo la lluvia
// ------------------------------------------------------------------------------------------
/// Relampago: 0 casi siempre; destellos breves e irregulares cada pocos segundos.
function tlc_titulo_relampago(_t) {
    var _h=(((_t div 90)*7919)+13) mod 97;
    return _h==0?1:(_h==1?0.5:(_h==3?0.7:0));
}
/// _osc: 0 = escena completa (titulo); 0.4-0.7 = de fondo para los menus.
function tlc_titulo_fondo(_osc) {
    var _t=current_time,_f=tlc_titulo_relampago(_t);
    draw_set_alpha(1);
    draw_rectangle_colour(0,0,640,360,make_color_rgb(6,8,14),make_color_rgb(6,8,14),make_color_rgb(24,18,24),make_color_rgb(24,18,24),false);
    // Ciudad lejana: siluetas deterministas con alguna ventana encendida.
    for(var _i=0;_i<24;_i++) {
        var _bx=_i*28-6,_bh=40+((_i*37) mod 70);
        tlc_visual_rect(_bx,300-_bh,26,_bh+52,12,14,20);
        if((_i mod 3)==1)tlc_visual_rect(_bx+8,308-_bh,3,3,120,100,60);
        if((_i mod 5)==2)tlc_visual_rect(_bx+16,320-_bh,3,3,90,80,60);
    }
    // La torre de LabGit: cinco plantas y el sotano; casi todo a oscuras.
    var _tx=392,_tw=120,_ty=46;
    tlc_visual_rect(_tx-6,_ty,_tw+12,360-_ty,10,12,16);
    tlc_visual_rect(_tx,_ty+6,_tw,360-_ty,18,20,26);
    tlc_visual_rect(_tx+_tw/2-1,_ty-26,2,26,40,40,44);
    if(((_t div 700) mod 2)==0)tlc_visual_rect(_tx+_tw/2-2,_ty-30,4,4,220,40,30);   // baliza de la antena
    for(var _p=0;_p<6;_p++) {
        var _py=_ty+18+_p*46;
        tlc_visual_rect(_tx,_py+38,_tw,2,30,32,38);
        for(var _w=0;_w<6;_w++) {
            var _wx=_tx+8+_w*19,_on=((_p*7+_w*3) mod 11)==0;
            tlc_visual_rect(_wx,_py,12,24,22,26,34);
            if(_on)tlc_visual_rect(_wx+1,_py+1,10,22,150,120,70);
        }
    }
    // P2, donde empezo todo: una ventana roja que parpadea.
    if(((_t div 160) mod 7)!=0)tlc_visual_rect(_tx+65,_ty+18+3*46+1,10,22,150,24,22);
    // Relampago: la escena se ilumina un instante.
    if(_f>0){draw_set_alpha(_f*0.35);tlc_visual_rect(0,0,640,360,170,180,220);draw_set_alpha(1);}
    // Lluvia oblicua.
    draw_set_color(make_color_rgb(110,125,150));draw_set_alpha(0.35);
    for(var _i=0;_i<110;_i++) {
        var _rx=((_i*97)+(_t div 6)*2) mod 680-20,_ry=((_i*53)+(_t div 4)*5) mod 372-10;
        draw_line(_rx,_ry,_rx-4,_ry+12);
    }
    // Niebla baja que se mueve despacio.
    draw_set_alpha(0.08);draw_set_color(make_color_rgb(150,150,160));
    for(var _i=0;_i<5;_i++) {
        var _nx=((_t/60+_i*170) mod 900)-200;
        draw_ellipse(_nx,280+_i*9,_nx+320,340+_i*6,false);
    }
    // Viñeta: bordes mas oscuros.
    draw_set_color(c_black);
    for(var _i=0;_i<6;_i++) {
        draw_set_alpha(0.12);
        draw_rectangle(0,0,640,10+_i*6,false);draw_rectangle(0,350-_i*6,640,360,false);
        draw_rectangle(0,0,12+_i*8,360,false);draw_rectangle(628-_i*8,0,640,360,false);
    }
    if(_osc>0){draw_set_alpha(_osc);draw_rectangle(0,0,640,360,false);}
    draw_set_alpha(1);draw_set_color(c_white);
}
/// Logo con un fallo de imagen ocasional (copias roja y cian desplazadas).
function tlc_titulo_logo(_x,_y,_s,_alin) {
    var _t=current_time,_g=((_t div 140) mod 23)==0;
    draw_set_halign(_alin);draw_set_valign(fa_middle);
    if(_g) {
        draw_set_alpha(0.6);draw_set_color(make_color_rgb(200,30,30));draw_text_transformed(_x+2,_y,"THE LAST COMPILER",_s,_s,0);
        draw_set_color(make_color_rgb(40,170,190));draw_text_transformed(_x-2,_y+1,"THE LAST COMPILER",_s,_s,0);
    }
    draw_set_alpha(1);draw_set_color(make_color_rgb(225,214,170));
    draw_text_transformed(_x+(_g?1:0),_y,"THE LAST COMPILER",_s,_s,0);
    var _ancho=string_width("THE LAST COMPILER")*_s,_x0=_alin==fa_center?_x-_ancho/2:_x;
    draw_set_color(make_color_rgb(150,30,26));draw_rectangle(_x0,_y+9*_s,_x0+_ancho,_y+9*_s+1,false);
    draw_set_color(make_color_rgb(150,140,120));
    draw_text_transformed(_alin==fa_center?_x:_x0,_y+14*_s,"L A B G I T   /   1 5 : 0 9",_s*0.32,_s*0.32,0);
    draw_set_halign(fa_left);draw_set_valign(fa_top);draw_set_color(c_white);
}
/// Fundido entre pantallas: se dibuja al final; tarda mas al llegar al titulo.
function tlc_menu_fundido() {
    if(!variable_global_exists("menu_previo") || global.menu_previo!=global.menu) {
        global.menu_previo=global.menu;global.menu_cambio=current_time;
    }
    var _d=global.menu=="titulo"?1200:260,_a=1-(current_time-global.menu_cambio)/_d;
    if(_a>0){draw_set_alpha(_a);draw_set_color(c_black);draw_rectangle(0,0,640,360,false);draw_set_alpha(1);}
}
function tlc_menu_pie(_texto) {
    draw_set_halign(fa_right);draw_set_valign(fa_top);draw_set_color(make_color_rgb(120,116,104));
    draw_text_transformed(616,343,_texto,0.75,0.75,0);draw_set_halign(fa_left);draw_set_color(c_white);
}
function tlc_menu_cabecera(_titulo) {
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(40,28,_titulo,1.3,1.3,0);
    draw_set_color(make_color_rgb(150,30,26));draw_rectangle(40,52,600,52,false);draw_set_color(c_white);
}

// ------------------------------------------------------------------------------------------
// Pantalla de titulo
// ------------------------------------------------------------------------------------------
function tlc_titulo_draw(_version) {
    tlc_titulo_fondo(0);
    tlc_titulo_logo(200,118,2.4,fa_center);
    var _p=0.45+0.45*sin(current_time/420);
    draw_set_halign(fa_center);draw_set_alpha(_p);draw_set_color(make_color_rgb(225,214,170));
    draw_text(200,236,"PRESIONA CUALQUIER TECLA O HAZ CLIC");draw_set_alpha(1);
    draw_set_halign(fa_left);draw_set_color(make_color_rgb(110,106,96));
    draw_text_transformed(24,330,"ASIGameStudios  |  Universidad Nacional de Colombia - Manizales",0.75,0.75,0);
    tlc_menu_pie(_version);
}

// ------------------------------------------------------------------------------------------
// Menu principal
// ------------------------------------------------------------------------------------------
/// Ranura de la partida mas reciente (0 si no hay ninguna cargable). Usa global.ranuras_info.
function tlc_continuar_ranura() {
    if(!variable_global_exists("ranuras_info"))return 0;
    var _mejor=0,_marca=-1;
    for(var _i=0;_i<array_length(global.ranuras_info);_i++) {
        var _r=global.ranuras_info[_i];
        if(!_r.cargable)continue;
        var _m=variable_struct_exists(_r,"marca")?_r.marca:0;
        if(_m>_marca){_marca=_m;_mejor=_i+1;}
    }
    return _mejor;
}
function tlc_menu_items() {
    var _c=tlc_continuar_ranura();
    return [
        {id:"continuar",nombre:"CONTINUAR",activo:_c>0,
            desc:_c>0?"Retoma la partida guardada mas reciente (ranura "+string(_c)+"): "+global.ranuras_info[_c-1].titulo:"No hay partidas guardadas."},
        {id:"nueva",nombre:"NUEVA PARTIDA",activo:true,desc:"Empieza desde el principio: 7:00 a. m., en casa de Alan y Sofia."},
        {id:"cargar",nombre:"CARGAR PARTIDA",activo:true,desc:"Elige una de las tres ranuras de guardado."},
        {id:"extras",nombre:"EXTRAS",activo:true,desc:"Trajes y recompensas desbloqueados: "+string(tlc_extras_desbloqueados())+" / 4."},
        {id:"opciones",nombre:"OPCIONES",activo:true,desc:"Volumen del sonido y pantalla completa (F11)."},
        {id:"creditos",nombre:"CREDITOS",activo:true,desc:"Equipo, universidad y agradecimientos."},
        {id:"salir",nombre:"SALIR",activo:true,desc:"Cierra el juego."}
    ];
}
/// Primera opcion disponible al entrar al menu: Continuar si hay partida; si no, Nueva partida.
function tlc_menu_entrar() {
    tlc_ranuras_actualizar();
    global.menu="principal";menu_aviso="";
    menu_indice=tlc_continuar_ranura()>0?0:1;
}
function tlc_menu_principal_input() {
    var _items=tlc_menu_items(),_n=array_length(_items);
    if(keyboard_check_pressed(vk_up) || keyboard_check_pressed(ord("W"))) {
        do {menu_indice=(menu_indice+_n-1) mod _n;} until(_items[menu_indice].activo);
    }
    if(keyboard_check_pressed(vk_down) || keyboard_check_pressed(ord("S"))) {
        do {menu_indice=(menu_indice+1) mod _n;} until(_items[menu_indice].activo);
    }
    // Ratón: las filas que dibuja tlc_menu_principal_draw (y = 112 + i * 26, de x 40 a 300).
    var _m=tlc_raton_lista(menu_indice,40,108,300,26,22,_n),_clic=false;
    if(_items[_m.indice].activo){menu_indice=_m.indice;_clic=_m.elegir;}
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){global.menu="titulo";return;}
    if(!keyboard_check_pressed(vk_enter) && !_clic)return;
    switch(_items[menu_indice].id) {
        case "continuar":
            var _s=tlc_continuar_ranura();
            if(_s>0 && !tlc_cargar(_s)){tlc_ranuras_actualizar();menu_aviso="No se pudo cargar la ranura "+string(_s)+". Prueba en Cargar partida.";}
            break;
        case "nueva":global.menu="dificultad";menu_indice=1;break;
        case "cargar":global.menu="cargar";global.pending_slot=0;global.aviso_tiempo=0;tlc_ranuras_actualizar();break;
        case "extras":global.menu="otros";break;
        case "opciones":global.audio_panel=true;break;
        case "creditos":global.menu="creditos";break;
        case "salir":game_end();break;
    }
}
function tlc_menu_principal_draw() {
    tlc_titulo_fondo(0.45);
    tlc_titulo_logo(40,52,1.6,fa_left);
    var _items=tlc_menu_items();
    for(var _i=0;_i<array_length(_items);_i++) {
        var _y=112+_i*26,_sel=_i==menu_indice,_it=_items[_i];
        if(_sel) {
            draw_set_alpha(0.55);draw_rectangle_colour(40,_y-4,300,_y+18,make_color_rgb(70,20,20),c_black,c_black,make_color_rgb(70,20,20),false);
            draw_set_alpha(1);tlc_visual_rect(40,_y-4,3,22,190,40,34);
        }
        draw_set_color(!_it.activo?make_color_rgb(70,70,70):(_sel?make_color_rgb(235,225,190):make_color_rgb(140,136,124)));
        draw_text(56,_y,_it.nombre);
    }
    draw_set_color(make_color_rgb(60,56,52));draw_rectangle(40,296,600,296,false);
    // Un aviso (por ejemplo, una carga fallida) ocupa el lugar de la descripcion.
    if(menu_aviso!=""){draw_set_color(c_yellow);draw_text_ext(40,302,menu_aviso,14,560);}
    else {draw_set_color(make_color_rgb(170,164,150));draw_text_ext(40,302,_items[menu_indice].desc,14,560);}
    tlc_menu_pie("W/S, flechas o raton: elegir    ENTER o clic: aceptar    ESC o clic derecho: titulo");
}

// ------------------------------------------------------------------------------------------
// Dificultad
// ------------------------------------------------------------------------------------------
function tlc_dificultad_info(_i) {
    switch(_i) {
        case 0:return {nombre:"FACIL",lema:"Para vivir la historia.",lineas:["Infectados lentos y debiles; reciben mas dano del que hacen.","Guardar en el portatil es libre.","Hackeos de nivel basico."]};
        case 1:return {nombre:"NORMAL",lema:"La experiencia recomendada.",lineas:["Infectados y recursos equilibrados.","Guardar en el portatil es libre.","Hackeos de nivel intermedio."]};
        case 2:return {nombre:"DIFICIL",lema:"Cada recurso cuenta.",lineas:["Infectados mas resistentes y rapidos; Leo embiste mas lejos.","Cada guardado consume un disco de respaldo.","Hackeos de nivel avanzado."]};
    }
    return {nombre:"PROFESIONAL",lema:"Para veteranos del survival horror.",lineas:["Infectados implacables y el dano mas alto.","La linterna gasta bateria y cada guardado consume un disco.","Hackeos de nivel experto."]};
}
function tlc_menu_dificultad_draw() {
    tlc_titulo_fondo(0.6);
    tlc_menu_cabecera("NUEVA PARTIDA / DIFICULTAD");
    for(var _i=0;_i<4;_i++) {
        var _y=96+_i*34,_sel=_i==menu_indice,_inf=tlc_dificultad_info(_i);
        if(_sel){draw_set_alpha(0.55);draw_rectangle_colour(40,_y-6,250,_y+20,make_color_rgb(70,20,20),c_black,c_black,make_color_rgb(70,20,20),false);draw_set_alpha(1);tlc_visual_rect(40,_y-6,3,26,190,40,34);}
        draw_set_color(_sel?make_color_rgb(235,225,190):make_color_rgb(140,136,124));draw_text(56,_y,_inf.nombre);
    }
    var _inf=tlc_dificultad_info(menu_indice);
    draw_set_alpha(0.6);draw_set_color(c_black);draw_rectangle(280,84,600,250,false);draw_set_alpha(1);
    draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(296,94,_inf.nombre,1.4,1.4,0);
    draw_set_color(make_color_rgb(190,60,50));draw_text(296,124,_inf.lema);
    draw_set_color(make_color_rgb(175,170,158));
    for(var _i=0;_i<array_length(_inf.lineas);_i++)draw_text_ext(296,152+_i*30,"- "+_inf.lineas[_i],14,290);
    tlc_menu_pie("W/S, flechas o raton: elegir    ENTER o clic: aceptar    ESC o clic derecho: volver");
}
function tlc_menu_dificultad_input() {
    if(keyboard_check_pressed(vk_up) || keyboard_check_pressed(ord("W")))menu_indice=(menu_indice+3) mod 4;
    if(keyboard_check_pressed(vk_down) || keyboard_check_pressed(ord("S")))menu_indice=(menu_indice+1) mod 4;
    var _m=tlc_raton_lista(menu_indice,40,90,250,34,26,4);menu_indice=_m.indice;   // filas de tlc_menu_dificultad_draw
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){global.menu="principal";menu_indice=1;}
    else if(keyboard_check_pressed(vk_enter) || _m.elegir) {global.menu_dificultad=menu_indice;global.menu="semestre";menu_indice=8;}
}

// ------------------------------------------------------------------------------------------
// Semestre (0.73): los hackeos usan las materias de la malla de los semestres 1..N
// ------------------------------------------------------------------------------------------
/// Materias que entran en ese semestre exacto (las de los anteriores tambien cuentan).
function tlc_semestre_materias(_sem) {
    var _t=tlc_banco_temas(),_r=[];
    for(var _i=0;_i<array_length(_t);_i++)if(tlc_banco_semestre(_t[_i])==_sem)array_push(_r,_t[_i]);
    return _r;
}
function tlc_semestre_total(_sem) {
    var _t=tlc_banco_temas(),_n=0;
    for(var _i=0;_i<array_length(_t);_i++)if(tlc_banco_semestre(_t[_i])<=_sem)_n++;
    return _n;
}
function tlc_menu_semestre_draw() {
    tlc_titulo_fondo(0.6);
    tlc_menu_cabecera("NUEVA PARTIDA / SEMESTRE");
    draw_set_color(make_color_rgb(150,146,134));
    draw_text_transformed(40,60,"En que semestre de Administracion de Sistemas Informaticos vas?",0.8,0.8,0);
    for(var _i=0;_i<9;_i++) {
        var _y=84+_i*24,_sel=_i==menu_indice;
        if(_sel){draw_set_alpha(0.55);draw_rectangle_colour(40,_y-4,200,_y+16,make_color_rgb(70,20,20),c_black,c_black,make_color_rgb(70,20,20),false);draw_set_alpha(1);tlc_visual_rect(40,_y-4,3,20,190,40,34);}
        draw_set_color(_sel?make_color_rgb(235,225,190):make_color_rgb(140,136,124));
        draw_text(56,_y,"SEMESTRE "+string(_i+1));
    }
    var _sem=menu_indice+1,_nuevas=tlc_semestre_materias(_sem);
    draw_set_alpha(0.6);draw_set_color(c_black);draw_rectangle(228,84,600,300,false);draw_set_alpha(1);
    draw_set_color(make_color_rgb(225,214,170));draw_text_transformed(244,92,"SEMESTRE "+string(_sem),1.3,1.3,0);
    draw_set_color(make_color_rgb(190,60,50));
    draw_text(244,118,_sem==1?"Solo las materias de primer semestre.":(_sem==9?"Todas las materias de la carrera.":"Materias de los semestres 1 a "+string(_sem)+"."));
    draw_set_color(make_color_rgb(175,170,158));
    draw_text(244,142,"Se suman en este semestre:");
    for(var _i=0;_i<array_length(_nuevas);_i++)draw_text_transformed(256,162+_i*18,"- "+tlc_banco_nombre(_nuevas[_i]),0.85,0.85,0);
    draw_set_color(make_color_rgb(150,146,134));
    draw_text_ext(244,232,"Materias en los hackeos: "+string(tlc_semestre_total(_sem))+" de "+string(array_length(tlc_banco_temas()))+". Dificultad: "+tlc_dificultad_info(global.menu_dificultad).nombre+".",14,344);
    tlc_menu_pie("W/S, flechas o raton: elegir    ENTER o clic: empezar    ESC o clic derecho: volver");
}
function tlc_menu_semestre_input() {
    if(keyboard_check_pressed(vk_up) || keyboard_check_pressed(ord("W")))menu_indice=(menu_indice+8) mod 9;
    if(keyboard_check_pressed(vk_down) || keyboard_check_pressed(ord("S")))menu_indice=(menu_indice+1) mod 9;
    var _m=tlc_raton_lista(menu_indice,40,80,200,24,20,9);menu_indice=_m.indice;   // filas de tlc_menu_semestre_draw
    if(keyboard_check_pressed(vk_escape) || tlc_raton_atras()){global.menu="dificultad";menu_indice=global.menu_dificultad;}
    else if(keyboard_check_pressed(vk_enter) || _m.elegir) {
        var _d=global.menu_dificultad,_s=menu_indice+1;
        tlc_nueva_partida();global.super.dificultad=_d;global.super.semestre=_s;
    }
}

// ------------------------------------------------------------------------------------------
// Cargar, extras y creditos
// ------------------------------------------------------------------------------------------
function tlc_menu_cargar_draw() {
    tlc_titulo_fondo(0.7);
    tlc_menu_cabecera("CARGAR PARTIDA");
    tlc_ranuras_draw(40,72,560);
    draw_set_color(make_color_rgb(150,144,130));
    draw_text_transformed(40,232,"COPIA indica que se recupero el respaldo de esa ranura.",0.8,0.8,0);
    if(global.aviso_tiempo>0){draw_set_color(c_yellow);draw_text(40,256,global.aviso);}
    tlc_menu_pie("1 / 2 / 3 o clic: elegir    ENTER o clic otra vez: cargar    R: actualizar    ESC: volver");
}
function tlc_menu_extras_draw() {
    tlc_titulo_fondo(0.7);
    tlc_menu_cabecera("EXTRAS  "+string(tlc_extras_desbloqueados())+" / 4");
    // Los extras no se revelan hasta conseguirlos: antes solo se ve «???».
    var _tiene=[global.perfil.rpd,tlc_armadura_activa(),global.perfil.ak,global.perfil.leo];
    var _nombres=[global.perfil.rpd?"Uniforme R.P.D.":"???",tlc_armadura_activa()?"Armadura Momo (-30% de dano)":"???",global.perfil.ak?"AK-47 y traje elegante":"???",global.perfil.leo?"Recuerdo de Leo":"???"];
    var _desc=[global.perfil.rpd?"Un uniforme de policia de otra ciudad que tambien tuvo una mala noche.":"Sigue explorando LabGit.",
        tlc_armadura_activa()?"Reduce el dano recibido en todas las partidas.":"Sigue explorando LabGit.",
        global.perfil.ak?"El arma del director y su traje, disponibles en cada partida.":"Sigue explorando LabGit.",
        global.perfil.leo?"La foto del primer dia en LabGit: Alan y Leo, con dos cafes.":"Sigue explorando LabGit."];
    for(var _i=0;_i<4;_i++) {
        var _y=62+_i*46,_ok=_tiene[_i];
        draw_set_alpha(0.55);draw_set_color(c_black);draw_rectangle(40,_y,600,_y+40,false);draw_set_alpha(1);
        tlc_visual_rect(40,_y,3,41,_ok?190:70,_ok?40:70,_ok?34:70);
        draw_set_color(_ok?make_color_rgb(235,225,190):make_color_rgb(110,106,96));draw_text(56,_y+3,_nombres[_i]);
        draw_set_color(make_color_rgb(150,144,130));draw_text_transformed(56,_y+23,_desc[_i],0.8,0.8,0);
    }
    draw_set_color(make_color_rgb(175,170,158));draw_text(40,252,"Traje actual: "+string_upper(global.perfil.traje));
    // v1.1: el mejor rango conseguido al terminar la campana.
    draw_set_halign(fa_right);
    draw_text(600,252,"Mejor rango: "+(global.perfil.mejor_rango==""?"---":global.perfil.mejor_rango+" ("+string(global.perfil.mejor_puntos)+" / 100)"));
    draw_set_halign(fa_left);
    draw_set_color(make_color_rgb(120,116,104));
    draw_text_transformed(40,274,(global.perfil.elegante || global.perfil.rpd)?"E o clic - Cambiar traje":"Explora LabGit para descubrirlos",0.85,0.85,0);
    draw_text_transformed(40,296,"(clic) "+"V - Animacion de Alan: "+(tlc_alan2_activo()?"NUEVA":"CLASICA"),0.85,0.85,0);
    tlc_alan_pose("down",560,300,2);
    if(global.perfil_pendiente){draw_set_color(c_yellow);draw_text(40,316,"Perfil sin guardar: reintenta en un refugio.");}
    tlc_menu_pie("E: cambiar traje    V: animacion    ESC o clic derecho: volver");
}
function tlc_menu_creditos_draw() {
    tlc_titulo_fondo(0.75);
    tlc_menu_cabecera("CREDITOS");
    draw_set_halign(fa_left);
    draw_set_color(make_color_rgb(190,60,50));draw_text_transformed(40,64,"DESARROLLO",0.8,0.8,0);
    draw_set_color(make_color_rgb(225,214,170));draw_text(40,80,"Leonardo Moreno Vargas  |  Jose David Lopez  |  Manuel Jose Restrepo");
    draw_set_color(make_color_rgb(190,60,50));draw_text_transformed(40,108,"UNIVERSIDAD NACIONAL DE COLOMBIA - SEDE MANIZALES",0.8,0.8,0);
    draw_set_color(make_color_rgb(175,170,158));
    draw_text_transformed(40,124,"Administracion de Sistemas Informaticos",0.85,0.85,0);
    draw_text_transformed(40,140,"Diseno y Desarrollo de Videojuegos  |  Ingenieria de Software I",0.85,0.85,0);
    draw_set_color(make_color_rgb(190,60,50));draw_text_transformed(40,166,"AGRADECIMIENTOS A LOS PROFESORES",0.8,0.8,0);
    var _p=["Eduardo Jose Villegas","Leonardo Bermon","Nestor Dario Duque","Mauricio Orozco","Ana Lorena Uribe","Valentina Tabares Morales",
        "Carlos Andres Zapata","Luz Stella Cardona","Francisco Javier Valencia","Luz Angela Aristizabal","Jheimer Julian Sepulveda",
        "Jose Albeiro Montes","Anyela Lorena Orozco","Cesar Augusto Palacios"];
    draw_set_color(make_color_rgb(175,170,158));
    for(var _i=0;_i<14;_i++)draw_text_transformed(40+(_i mod 2)*280,182+floor(_i/2)*15,_p[_i],0.8,0.8,0);
    draw_set_color(make_color_rgb(120,116,104));draw_text_transformed(40,296,"ASIGameStudios  |  LabGIT",0.85,0.85,0);
    tlc_menu_pie("ESC, ENTER o clic: volver");
}
