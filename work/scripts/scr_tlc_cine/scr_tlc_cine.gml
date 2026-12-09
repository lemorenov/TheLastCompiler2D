// ========================================
// THE LAST COMPILER 2D
// scr_tlc_cine — cinematicas durante la partida (0.68)
// Escena ilustrada arriba (sprites reales de los personajes), franjas de cine y texto abajo.
// Mientras dura, global.panel=="cine": el mundo se detiene (tlc_simulacion) y la entrada es solo suya.
// ========================================

function tlc_cine_datos(_id) {
    switch(_id) {
        case "camaras":return {escena:"cctv",lugar:"NOC / CAMARA 17 - SOTANO, PLAZA 17",lineas:[
            {voz:"Sistema",texto:"Entre las doce pantallas, una parpadea: CAMARA 17, sotano, junto a la plaza 17. La hora marca las 15:52."},
            {voz:"Alan",texto:"Esa es la plaza diecisiete... mi carro. Y ese es... Leo."},
            {voz:"Sistema",texto:"Leo se apoya en el capo con las llaves que Alan le presto esta manana. Le cuesta respirar. Tose sangre."},
            {voz:"Alan",texto:"Leo! Aguanta, ya bajo por ti... No puede oirme."},
            {voz:"Sistema",texto:"Leo cae de rodillas. Su cuerpo se sacude contra el suelo, una y otra vez, hasta que se queda quieto."},
            {voz:"Sistema",texto:"Despues, muy despacio, se levanta. Gira la cabeza hacia la camara, como si supiera que alguien lo mira."},
            {voz:"Alan",texto:"No... Leo, no. Tu no."},
            {voz:"Sistema",texto:"SENAL PERDIDA. Alan apaga el monitor. El camino de salida pasa por esa plaza."}]};
        // v1.1 (lobby): Vigilancia muestra a Leo, ya transformado, esperando junto al carro.
        case "camaras_lobby":return {escena:"cctv_vigilancia",lugar:"VIGILANCIA / CAMARA 17 - SOTANO, PLAZA 17",lineas:[
            {voz:"Sistema",texto:"En el muro de Vigilancia, la camara 17 sigue grabando el sotano. La hora marca las 16:40."},
            {voz:"Alan",texto:"Ahi esta... sigue junto a mi carro."},
            {voz:"Sistema",texto:"Leo da vueltas alrededor del carro, despacio, una y otra vez. Ya no tose."},
            {voz:"Sistema",texto:"De pronto se detiene. Levanta la cabeza y mira a la camara."},
            {voz:"Alan",texto:"Ya voy, Leo. Esperame."},
            {voz:"Sistema",texto:"La imagen se llena de ruido. SIN SENAL."}]};
        case "director":return {escena:"director",lugar:"DESPACHO PRIVADO DEL DIRECTOR",lineas:[
            {voz:"Sistema",texto:"German Augusto Osorio sigue frente al muro de camaras, de espaldas. En las pantallas, LabGit se vacia piso por piso."},
            {voz:"Alan",texto:"Don German? Soy Alan. Gracias a Dios que esta vivo... Tenemos que salir de aqui."},
            {voz:"Director",texto:"Alan. Siempre el primero en llegar y el ultimo en irse. Por eso te contrate recien graduado, cuando nadie mas lo hizo."},
            {voz:"Director",texto:"El proyecto de I+D era mi apuesta. Firme cada permiso y apague cada alarma. Y el futuro de LabGit... se me metio en la sangre."},
            {voz:"Alan",texto:"Usted me enseno todo lo que se. Hay salida por el sotano. Venga conmigo, por favor."},
            {voz:"Director",texto:"No queda nada de mi que pueda salir de aqui. Si me ves cruzar esa puerta... no dudes, muchacho."},
            {voz:"Sistema",texto:"El director se vuelve. Sus ojos ya no son los de un hombre."}]};
        case "director_final":return {escena:"director_fin",lugar:"DESPACHO PRIVADO DEL DIRECTOR",lineas:[
            {voz:"Sistema",texto:"El director cae junto a su escritorio. Por un instante, su mirada vuelve a ser la de siempre."},
            {voz:"Director",texto:"Bien hecho... muchacho. En el despacho hay un arma... era mi seguro. Usala para salir."},
            {voz:"Alan",texto:"Usted me dio mi primera oportunidad, don German. No queria que terminara asi. Lo siento. Lo siento de verdad."},
            {voz:"Sistema",texto:"En el muro de camaras, una pantalla sigue encendida: el sotano. Alguien espera junto a la plaza diecisiete."}]};
        case "leo":return {escena:"leo",lugar:"SOTANO / PARQUEADERO, PLAZA 17",lineas:[
            {voz:"Sistema",texto:"El parqueadero B huele a gasolina y a humo. Junto a la plaza diecisiete, alguien se apoya en el carro de Alan."},
            {voz:"Alan",texto:"Leo... Soy yo. Te vi en las camaras."},
            {voz:"Leo",texto:"Alan... no te acerques. Queria traer el carro hasta la salida... ir por ayuda. Las llaves... no puedo soltarlas."},
            {voz:"Alan",texto:"Vamos a salir de aqui juntos. Sofia nos espera. Me debes un cafe, recuerdas?"},
            {voz:"Leo",texto:"Corre... Alan... corre..."},
            {voz:"Sistema",texto:"Leo levanta la cabeza. Ya no lo reconoce."}]};
        // 0.82: reintentos (tras morir o salir de la sala): escena corta, el jefe ya se ha vuelto.
        case "director_reintento":return {escena:"director",base:6,lugar:"DESPACHO PRIVADO DEL DIRECTOR",lineas:[
            {voz:"Sistema",texto:"El director espera en medio del despacho. A su espalda, las pantallas siguen parpadeando."},
            {voz:"Director",texto:"Volviste, muchacho... Esta vez no dudes."}]};
        case "leo_reintento":return {escena:"leo",base:4,lugar:"SOTANO / PARQUEADERO, PLAZA 17",lineas:[
            {voz:"Sistema",texto:"Leo vuelve a levantarse entre las columnas. Sigue apretando las llaves de tu carro."},
            {voz:"Alan",texto:"Otra vez, Leo... Perdoname."}]};
        case "leo_final":return {escena:"leo_fin",lugar:"SOTANO / PARQUEADERO, PLAZA 17",lineas:[
            {voz:"Sistema",texto:"Leo se desploma contra el carro. Su respiracion se vuelve lenta, casi tranquila."},
            {voz:"Leo",texto:"Al... an. Tus llaves... te las devuelvo. Te dije que... cuidaria tu carro."},
            {voz:"Leo",texto:"Dile a Sofia... que el cafe... lo pago yo."},
            {voz:"Alan",texto:"Leo... Leo, quedate conmigo. Leo..."},
            {voz:"Sistema",texto:"Las llaves del carro caen al suelo, junto a su credencial de LabGit. En la foto del primer dia, Leo sonrie."}]};
    }
    return undefined;
}

/// Empieza una cinematica. _despues: panel que se abre al terminar (por ejemplo, la eleccion de combate).
function tlc_cine_iniciar(_id,_despues="") {
    var _d=tlc_cine_datos(_id);
    if(is_undefined(_d))return false;
    global.cine={id:_id,escena:_d.escena,lugar:_d.lugar,lineas:_d.lineas,indice:0,letras:0,t:0,tl:0,despues:_despues,
        base:variable_struct_exists(_d,"base")?_d.base:0};
    global.panel="cine";global.input_locked=true;global.entrada_usada=true;
    tlc_sonido(string_pos("camaras",_id)==1?"error":"jefe");
    return true;
}
// v1.1: la cinematica cuenta como vista si consta en la partida o si ya se vio en esta sesion
// (cargar tras morir restaura global.llaves y borraria la marca; el reintento debe ser corto).
function tlc_cine_vista(_id) {
    if(tlc_llave("cine_"+_id))return true;
    return variable_global_exists("cines_sesion") && variable_struct_exists(global.cines_sesion,_id);
}
function tlc_cine_fin() {
    var _c=global.cine;
    global.cine=undefined;
    variable_struct_set(global.llaves,"cine_"+_c.id,true);
    if(!variable_global_exists("cines_sesion"))global.cines_sesion={};
    variable_struct_set(global.cines_sesion,_c.id,true);
    global.panel=_c.despues;global.input_locked=true;global.entrada_usada=true;
    // 0.82: "combate_leo" / "combate_director": al terminar la escena el combate empieza solo.
    if(string_pos("combate_",_c.despues)==1) {
        global.panel="";
        variable_struct_set(global.llaves,_c.despues,true);
        global.jefe_intro=current_time;tlc_sonido("jefe");
        tlc_aviso(_c.despues=="combate_director"
            ?"Las marcas violetas anuncian su ataque: sal del circulo y ataca cuando falle. La salida queda bloqueada."
            :"La linea roja anuncia su embestida: apartate y ataca cuando Leo se detenga.");
    }
}

/// 0.82: radio (px) alrededor del jefe a partir del cual empieza el encuentro, y el del aviso previo.
function tlc_jefe_radio(_tipo) {return _tipo=="director"?190:260;}
/// 0.82: el encuentro empieza solo al acercarse al jefe (con linea de vision): cinematica completa la primera vez,
/// corta en los reintentos, y despues combate. Antes de eso, un aviso para que Alan pueda prepararse o retirarse.
function tlc_jefe_disparador_step(_e) {
    if(!tlc_simulacion() || global.oculto || global.panel!="" || global.muerto || global.cambio_room || global.ui_owner!=noone)return false;
    var _dir=_e.tipo=="director";
    if(_dir) {if(tlc_director_derrotado() || tlc_llave("combate_director"))return false;}
    else if(tlc_leo_derrotado() || tlc_llave("combate_leo"))return false;
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a))return false;
    var _j=instance_find(_dir?obj_director:obj_leo_jefe,0);
    var _jx=instance_exists(_j)?_j.x:_e.x,_jy=instance_exists(_j)?_j.y:_e.y;
    var _d=point_distance(_a.x,_a.y,_jx,_jy),_r=tlc_jefe_radio(_e.tipo);
    if(_d>_r*1.7 || !tlc_linea_libre(_a.x,_a.y,_jx,_jy))return false;
    if(_d>_r) {
        if(!variable_instance_exists(_e,"jefe_avisado")) {
            _e.jefe_avisado=true;
            tlc_aviso(_dir?"El director esta de espaldas, frente a las camaras. Si te acercas, no habra vuelta atras."
                :"Entre las columnas, alguien arrastra los pies. Es Leo. Si te acercas mas, te vera.");
        }
        return false;
    }
    var _id=_dir?"director":"leo";
    tlc_cine_iniciar(tlc_cine_vista(_id)?_id+"_reintento":_id,"combate_"+_id);
    return true;
}
/// Entrada (desde tlc_panel_input): ENTER / ESPACIO avanza, TAB omite toda la escena.
function tlc_cine_step() {
    if(!variable_global_exists("cine") || is_undefined(global.cine)){global.panel="";return;}
    var _c=global.cine;
    _c.t++;_c.tl++;_c.letras+=0.7;
    if(keyboard_check_pressed(vk_tab)){tlc_cine_fin();return;}
    if(!keyboard_check_pressed(vk_enter) && !keyboard_check_pressed(vk_space) && !tlc_raton_clic())return;   // v1.1: o un clic
    var _l=_c.lineas[_c.indice];
    if(_c.letras<string_length(_l.texto))_c.letras=string_length(_l.texto);
    else if(_c.indice+1>=array_length(_c.lineas))tlc_cine_fin();
    else {_c.indice++;_c.letras=0;_c.tl=0;}
}

// ------------------------------------------------------------------------------------------
// Dibujo
// ------------------------------------------------------------------------------------------
function tlc_cine_spr(_spr,_x,_y,_esc,_ang,_alfa) {
    if(_spr<0)return;
    draw_sprite_ext(_spr,0,_x,_y,_esc,_esc,_ang,c_white,_alfa);
}
function tlc_cine_draw() {
    if(!variable_global_exists("cine") || is_undefined(global.cine))return;
    var _c=global.cine,_l=_c.lineas[_c.indice];
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    tlc_visual_rect(0,0,640,360,6,8,10);
    switch(_c.escena) {
        case "cctv":tlc_cine_escena_cctv(_c);break;
        case "cctv_vigilancia":tlc_cine_escena_cctv_vigilancia(_c);break;
        case "director":case "director_fin":tlc_cine_escena_director(_c);break;
        case "leo":case "leo_fin":tlc_cine_escena_leo(_c);break;
    }
    // Franjas de cine, rotulo de lugar y caja de texto.
    tlc_visual_rect(0,0,640,44,0,0,0);tlc_visual_rect(0,232,640,128,0,0,0);
    draw_set_color(make_color_rgb(150,30,26));draw_rectangle(22,30,22+string_width(_c.lugar),30,false);
    draw_set_color(make_color_rgb(190,182,160));draw_text(22,12,_c.lugar);
    draw_set_color(_l.voz=="Sistema"?make_color_rgb(150,150,140):make_color_rgb(225,214,170));draw_text(24,242,_l.voz=="Sistema"?"":_l.voz);
    draw_set_color(c_white);draw_text_ext(24,_l.voz=="Sistema"?248:264,string_copy(_l.texto,1,floor(_c.letras)),17,592);
    draw_set_color(make_color_rgb(110,106,96));
    draw_set_halign(fa_right);draw_text_transformed(616,330,"ENTER / ESPACIO: continuar    TAB: omitir",0.75,0.75,0);
    draw_set_halign(fa_left);
    // Entrada suave en la primera linea.
    if(_c.indice==0 && _c.t<40){draw_set_alpha(1-_c.t/40);tlc_visual_rect(0,0,640,360,0,0,0);draw_set_alpha(1);}
    draw_set_color(c_white);
}
/// Camara de seguridad: el parqueadero B en blanco y negro, con Leo junto al carro de Alan.
function tlc_cine_escena_cctv(_c) {
    var _i=_c.indice,_t=_c.t;
    tlc_visual_rect(40,44,560,188,20,22,22);
    tlc_visual_rect(52,52,536,172,46,52,50);
    // Suelo en perspectiva, lineas de plaza, columna y el carro de la plaza 17.
    tlc_visual_rect(52,120,536,104,38,42,40);
    draw_set_color(make_color_rgb(90,96,90));
    for(var _k=0;_k<6;_k++)draw_line(120+_k*90,120,80+_k*100,224);
    tlc_visual_rect(150,60,22,140,58,62,60);
    tlc_visual_rect(380,128,120,46,70,76,74);tlc_visual_rect(392,120,90,16,58,64,62);
    draw_set_color(make_color_rgb(150,150,140));draw_text_transformed(410,182,"17",0.8,0.8,0);
    // Leo: de pie, tose, cae, convulsiona, se levanta transformado y mira a la camara.
    var _x=330,_y=196,_j=(_i==2 || _i==4)?irandom_range(-2,2):0;
    if(_i<=1)tlc_cine_spr(spr_leo_humano_down,_x,_y,2.4,0,1);
    else if(_i==2)tlc_cine_spr(spr_leo_humano_down,_x+_j,_y,2.4,0,1);
    else if(_i==3)tlc_cine_spr(spr_leo_humano_down,_x,_y+10,2.4,0,1);
    else if(_i==4)tlc_cine_spr(spr_leo_humano_down,_x+_j,_y+6,2.4,90+sin(_t/3)*8,1);
    else if(_i<=6)tlc_cine_spr(spr_mutante_idle_down,_x,_y+4,_i==6?1.8:1.4,0,1);
    if(_i==2){draw_set_alpha(0.7);tlc_visual_rect(_x-6,_y+2,12,4,60,60,60);draw_set_alpha(1);}
    // Imagen de camara: lineas de barrido, ruido, REC y hora.
    draw_set_alpha(0.25);draw_set_color(c_black);
    for(var _y2=52;_y2<224;_y2+=3)draw_line(52,_y2,588,_y2);
    draw_set_alpha(1);
    var _ruido=_i>=7?220:30;
    for(var _k=0;_k<_ruido;_k++){var _g=irandom(255);tlc_visual_rect(52+irandom(532),52+irandom(168),2+irandom(3),1,_g,_g,_g);}
    if(_i>=7) {
        draw_set_halign(fa_center);draw_set_color(c_white);draw_text_transformed(320,128,"SIN SENAL",1.4,1.4,0);draw_set_halign(fa_left);
    } else {
        if(((_t div 30) mod 2)==0){draw_set_color(make_color_rgb(200,30,30));draw_circle(70,66,4,false);}
        draw_set_color(c_white);draw_text_transformed(80,60,"REC   CAM 17   SOTANO",0.75,0.75,0);
        draw_text_transformed(470,60,"15:52:"+(_t div 60<10?"0":"")+string(min(59,_t div 60)),0.75,0.75,0);
    }
    draw_set_color(make_color_rgb(10,10,10));draw_rectangle(40,44,600,232,true);draw_rectangle(41,45,599,231,true);
}
/// Despacho: el ventanal con lluvia, el muro de camaras y el director de espaldas o de frente.
function tlc_cine_escena_director(_c) {
    var _i=_c.indice+(variable_struct_exists(_c,"base")?_c.base:0),_t=_c.t,_fin=_c.escena=="director_fin";
    tlc_visual_rect(0,44,640,188,30,14,16);
    tlc_visual_rect(40,52,560,56,12,16,24);
    draw_set_color(make_color_rgb(90,110,140));draw_set_alpha(0.5);
    for(var _k=0;_k<70;_k++){var _rx=40+((_k*53+_t*3) mod 560),_ry=52+((_k*31+_t*6) mod 56);draw_line(_rx,_ry,_rx-2,_ry+5);}
    draw_set_alpha(1);
    if((((_t div 90)*7919) mod 37)==0){draw_set_alpha(0.4);tlc_visual_rect(0,44,640,188,170,180,220);draw_set_alpha(1);}
    // Muro de camaras con imagenes de los pisos.
    for(var _k=0;_k<6;_k++) {
        var _mx=170+_k*50;tlc_visual_rect(_mx,118,44,30,14,16,18);
        tlc_visual_rect(_mx+3,121,38,24,40+(_k*13 mod 30),70,90);
    }
    tlc_visual_rect(240,176,170,26,58,36,24);tlc_visual_rect(244,180,162,8,92,58,36);
    var _rojo=!_fin && _i>=6;
    if(_fin) {
        tlc_cine_spr(spr_director_idle_down,300,214,2.6,90,1);
        tlc_visual_rect(268,210,60,10,110,14,16);
        tlc_alan_pose("left",_i>=2?352:420,212,2.6);
    } else {
        tlc_cine_spr(_i>=6?spr_director_down:(_i>=2?spr_director_idle_down:spr_director_idle_up),325,170,2.6,0,1);
        if(_rojo){draw_set_color(c_red);draw_circle(320,141,2,false);draw_circle(330,141,2,false);}
        tlc_alan_pose("up",325,228,2.6);
    }
    if(_rojo){draw_set_alpha(0.12+0.08*sin(_t/10));tlc_visual_rect(0,44,640,188,200,0,0);draw_set_alpha(1);}
}
/// Parqueadero B: el carro de Alan, el fuego de los bidones y Leo.
function tlc_cine_escena_leo(_c) {
    var _i=_c.indice+(variable_struct_exists(_c,"base")?_c.base:0),_t=_c.t,_fin=_c.escena=="leo_fin";
    tlc_visual_rect(0,44,640,188,16,18,22);
    tlc_visual_rect(0,150,640,82,30,32,34);
    draw_set_color(make_color_rgb(150,140,90));for(var _k=0;_k<5;_k++)draw_line(60+_k*130,150,30+_k*140,232);
    // Bidon ardiendo y su resplandor.
    var _f=0.6+0.3*sin(_t/6);
    gpu_set_blendmode(bm_add);draw_circle_colour(120,170,90,make_color_rgb(90*_f,40*_f,10*_f),c_black,false);gpu_set_blendmode(bm_normal);
    tlc_visual_rect(110,166,20,24,70,60,50);
    for(var _k=0;_k<3;_k++)tlc_visual_rect(112+_k*6,150-((_t div 5+_k*3) mod 8),5,16,255,120+_k*40,30);
    // El carro de Alan con las luces de emergencia.
    tlc_visual_rect(390,150,170,56,96,102,110);tlc_visual_rect(410,136,120,24,30,40,50);
    var _on=((_t div 25) mod 2)==0;
    tlc_visual_rect(392,192,14,8,_on?255:90,_on?150:60,_on?30:20);tlc_visual_rect(544,192,14,8,_on?255:90,_on?150:60,_on?30:20);
    if(_fin) {
        tlc_cine_spr(spr_mutante_idle_down,372,220,1.6,80,1);
        if(_i>=4) {   // las llaves y la credencial en el suelo
            tlc_visual_rect(360,222,6,3,220,190,90);tlc_visual_rect(374,224,10,7,170,190,200);
        }
        tlc_alan_pose("right",_i>=3?300:240,224,2.6);
    } else {
        var _j=_i>=4?irandom_range(-1,1):0;
        tlc_cine_spr(spr_mutante_idle_left,388+_j,214,_i>=5?1.9:1.6,0,1);
        tlc_alan_pose("right",_i>=3?230:180,224,2.6);
        if(_i>=5){draw_set_alpha(0.1+0.08*sin(_t/8));tlc_visual_rect(0,44,640,188,200,0,0);draw_set_alpha(1);}
    }
}
/// v1.1 (lobby): la camara 17 vista desde Vigilancia. Leo, ya transformado, rodea el carro; se detiene, mira a la camara
/// y se acerca hasta que la imagen se pierde.
function tlc_cine_escena_cctv_vigilancia(_c) {
    var _i=_c.indice,_t=_c.t;
    tlc_visual_rect(40,44,560,188,20,22,22);tlc_visual_rect(52,52,536,172,40,46,44);
    tlc_visual_rect(52,120,536,104,34,38,36);
    draw_set_color(make_color_rgb(80,86,80));
    for(var _k=0;_k<6;_k++)draw_line(120+_k*90,120,80+_k*100,224);
    tlc_visual_rect(300,128,120,46,70,76,74);tlc_visual_rect(312,120,90,16,58,64,62);
    draw_set_color(make_color_rgb(150,150,140));draw_text_transformed(330,182,"17",0.8,0.8,0);
    if(((_t div 20) mod 2)==0){tlc_visual_rect(300,150,6,6,230,140,30);tlc_visual_rect(414,150,6,6,230,140,30);}   // intermitentes
    // Leo: rodea el carro (elipse); luego se queda quieto mirando a la camara y se acerca.
    if(_i<=2) {
        var _a=_t/45,_lx=360+cos(_a)*95,_ly=170+sin(_a)*34;
        var _s=abs(cos(_a))>abs(sin(_a))?(cos(_a)>0?spr_mutante_up:spr_mutante_down):(sin(_a)>0?spr_mutante_left:spr_mutante_right);
        tlc_cine_spr(_s,_lx,_ly+16,1.4,0,1);
    } else if(_i<=4) {
        var _e=_i==3?1.5:min(3,1.8+_t/60);
        tlc_cine_spr(spr_mutante_idle_down,440,210,_e,0,1);
    }
    draw_set_alpha(0.25);draw_set_color(c_black);
    for(var _y2=52;_y2<224;_y2+=3)draw_line(52,_y2,588,_y2);
    draw_set_alpha(1);
    var _ruido=_i>=5?240:(_i==4?80:30);
    for(var _k=0;_k<_ruido;_k++){var _g=irandom(255);tlc_visual_rect(52+irandom(532),52+irandom(168),2+irandom(3),1,_g,_g,_g);}
    if(_i>=5) {
        draw_set_halign(fa_center);draw_set_color(c_white);draw_text_transformed(320,128,"SIN SENAL",1.4,1.4,0);draw_set_halign(fa_left);
    } else {
        if(((_t div 30) mod 2)==0){draw_set_color(make_color_rgb(200,30,30));draw_circle(70,66,4,false);}
        draw_set_color(c_white);draw_text_transformed(80,60,"REC   CAM 17   SOTANO",0.75,0.75,0);
        draw_text_transformed(470,60,"16:40:"+(_t div 60<10?"0":"")+string(min(59,_t div 60)),0.75,0.75,0);
    }
    draw_set_color(make_color_rgb(10,10,10));draw_rectangle(40,44,600,232,true);draw_rectangle(41,45,599,231,true);
}
/// v1.1: Leo antes del final. Eventos de una sola vez por partida (llaves "leo_*"): el mensaje del Piso 3 al salir de la
/// oficina y el grito que sube por el hueco del ascensor del Piso 1. La camara del lobby y el grunido del monumento
/// estan en obj_tlc_elemento.
function tlc_leo_presagios_step() {
    if(!tlc_mapa_activo() || global.panel!="" || global.muerto)return;
    var _a=instance_find(obj_alan,0);if(!instance_exists(_a))return;
    if(room==rm_piso3 && !tlc_llave("leo_mensaje") && global.super.linterna) {
        var _z=tlc_mapa_zona_en(global.mapa_actual,_a.x,_a.y);
        if(!is_undefined(_z) && _z[4]!="OFA") {
            variable_struct_set(global.llaves,"leo_mensaje",true);tlc_nota_registrar("leo_mensaje");tlc_sonido("pitido");
            tlc_aviso("Mensaje de Leo: 'Baje por las escaleras. Tengo tus llaves, te espero en el carro. No me siento bien.'");
        }
    }
    if(room==rm_piso1 && !tlc_llave("leo_grito")) {
        var _el=global.mapa_actual.elementos;
        for(var _i=0;_i<array_length(_el);_i++)if(_el[_i][1]=="ascensor" && point_distance(_a.x,_a.y,_el[_i][2],_el[_i][3])<72) {
            variable_struct_set(global.llaves,"leo_grito",true);tlc_sonido_vol("leo_grito",0.85);
            tlc_aviso("Por el hueco del ascensor sube un grito desde el sotano. Es la voz de Leo.");break;
        }
    }
}
