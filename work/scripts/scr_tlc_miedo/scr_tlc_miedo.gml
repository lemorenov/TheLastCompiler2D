// ========================================
// THE LAST COMPILER 2D
// scr_tlc_miedo — miedo constante (0.84)
// Un "director" vigila la tension (enemigos cerca, salud, oscuridad, avance de la noche) y, cada cierto
// tiempo, lanza un susto que no hace dano: golpes, arrastres, gemidos, cristales, susurros, pasos que se
// acercan y se detienen, un apagon, la linterna que falla o una silueta que cruza al borde de la luz.
// Con tension alta se oye el latido de Alan; con poca salud, su respiracion.
// Nunca en salas seguras, durante un jefe, una cinematica, un documento, un hackeo o en el primer minuto.
// ========================================

function tlc_miedo_init() {
    if(variable_global_exists("miedo") && is_struct(global.miedo))return;
    global.miedo={espera:60*50,ultimo:"",cola:[],apagon:0,linterna:0,sombra:undefined,latido:0,respiro:0,tension:0,eventos:0};
}
/// Al cambiar de room: se cancela lo pendiente y hay un respiro antes del siguiente susto.
function tlc_miedo_sala() {
    tlc_miedo_init();
    var _m=global.miedo;
    _m.cola=[];_m.apagon=0;_m.linterna=0;_m.sombra=undefined;_m.reales=0;
    _m.espera=max(_m.espera,60*12);
}
/// Puede haber sustos ahora mismo.
function tlc_miedo_activo() {
    if(global.menu!="juego" || global.pausa || global.muerto || global.cambio_room || global.panel!="" || global.ui_owner!=noone)return false;
    if(global.popup_objeto_activo || !tlc_mapa_activo() || tlc_mapa_segura() || !is_undefined(tlc_jefe_activo()))return false;
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a) || tlc_seguro(_a.x,_a.y))return false;
    return true;
}
/// Tension 0-1: enemigos vivos cerca, salud, oscuridad de la planta, linterna apagada y avance de la noche.
function tlc_miedo_tension() {
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a))return 0;
    var _t=0,_cerca=0;
    for(var _i=0;_i<instance_number(obj_infectado);_i++) {
        var _e=instance_find(obj_infectado,_i);
        if(_e.vida<=0)continue;
        var _d=point_distance(_a.x,_a.y,_e.x,_e.y);
        if(_d<220)_cerca=max(_cerca,1-_d/220);
    }
    _t+=_cerca*0.6;
    if(global.super.vida<=global.super.maxima*0.35)_t+=0.25;
    if(tlc_mapa_activo())_t+=global.mapa_actual.oscuridad*0.15;
    if(!(global.super.linterna && global.super.luz))_t+=0.1;
    _t+=min(1,tlc_etapa()/6)*0.15;
    return clamp(_t,0,1);
}
/// Frames hasta el siguiente susto: entre 40 y 75 s al principio; la noche los acerca (hasta un 36 % menos).
function tlc_miedo_intervalo() {
    return round(irandom_range(40,75)*60*(1-0.06*min(6,tlc_etapa())));
}
/// Sustos posibles ahora (sin repetir el ultimo).
function tlc_miedo_opciones() {
    var _o=["golpes","arrastre","gemido","cristal","pasos","apagon","chirrido"];
    if(tlc_etapa()>=2)array_push(_o,"susurro");
    if(global.super.linterna && global.super.luz)array_push(_o,"linterna");
    if(!global.oculto)array_push(_o,"sombra");
    var _r=[];
    for(var _i=0;_i<array_length(_o);_i++)if(_o[_i]!=global.miedo.ultimo)array_push(_r,_o[_i]);
    return _r;
}
/// Sitio para la silueta: a 150-210 px, con linea de vision, al borde del haz de la linterna (o donde mira Alan).
function tlc_miedo_sitio_sombra() {
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a))return undefined;
    var _dir=point_direction(_a.x,_a.y-8,mouse_x,mouse_y);
    for(var _k=0;_k<12;_k++) {
        var _ang=_dir+choose(-1,1)*irandom_range(36,70),_dist=irandom_range(150,210);
        var _x=_a.x+lengthdir_x(_dist,_ang),_y=_a.y+lengthdir_y(_dist,_ang);
        if(_x<16 || _y<16 || _x>room_width-16 || _y>room_height-16)continue;
        if(collision_point(_x,_y,obj_pared,false,true)!=noone || !tlc_linea_libre(_a.x,_a.y-8,_x,_y))continue;
        // Cruza en perpendicular a la mirada de Alan, de un lado al otro.
        var _cruce=_ang+90*choose(-1,1);
        return {x:_x,y:_y,dx:lengthdir_x(0.7,_cruce),dy:lengthdir_y(0.7,_cruce),t:80,tmax:80,vista:false};
    }
    return undefined;
}
/// Lanza un susto. Devuelve true si se lanzo.
function tlc_miedo_evento(_tipo) {
    var _m=global.miedo;
    switch(_tipo) {
        case "golpes":case "arrastre":case "gemido":case "cristal":case "susurro":case "chirrido":
            tlc_sonido_vol(_tipo,_tipo=="susurro"?0.55:0.45+random(0.2));break;
        case "pasos":   // cinco pasos que se acercan por detras... y se detienen
            for(var _i=0;_i<5;_i++)array_push(_m.cola,{t:_i*24,s:"paso",v:0.18+_i*0.07});
            break;
        case "apagon":
            _m.apagon=irandom_range(90,180);_m.linterna=max(_m.linterna,40);
            tlc_sonido_vol("zumbido",0.6);array_push(_m.cola,{t:_m.apagon,s:"zumbido",v:0.4});
            break;
        case "linterna":
            _m.linterna=irandom_range(70,110);tlc_sonido_vol("zumbido",0.3);break;
        case "sombra":
            var _s=tlc_miedo_sitio_sombra();
            if(is_undefined(_s))return false;
            _m.sombra=_s;break;
        default:return false;
    }
    _m.ultimo=_tipo;_m.eventos++;
    tlc_miedo_consecuencia(_tipo);   // v1.1: a veces, el ruido era alguien
    return true;
}

// v1.1 (la amenaza): sustos con consecuencia. Si ningún susto hace nada, el jugador aprende a ignorarlos. Uno de
// cada cuatro golpes, arrastres, gemidos, pasos o apagones trae a un infectado de verdad: aparece fuera de la vista
// de Alan, a la vuelta de una esquina, y va hacia donde está él. Como mucho dos por visita a cada sala.
function tlc_miedo_trae_infectado(_tipo,_azar,_ya) {
    if(_ya>=2)return false;
    if(_tipo!="golpes" && _tipo!="arrastre" && _tipo!="gemido" && _tipo!="pasos" && _tipo!="apagon")return false;
    return _azar<0.25;
}
/// Sitio para el infectado que trae un susto: a 180-280 px de Alan, sobre suelo libre, fuera de su línea de visión
/// y fuera de las salas seguras. undefined si no hay ninguno.
function tlc_miedo_sitio_real(_ax,_ay) {
    for(var _k=0;_k<24;_k++) {
        var _ang=random(360),_dist=irandom_range(180,280);
        var _x=_ax+lengthdir_x(_dist,_ang),_y=_ay+lengthdir_y(_dist,_ang);
        if(_x<24 || _y<24 || _x>room_width-24 || _y>room_height-24)continue;
        if(collision_rectangle(_x-6,_y-6,_x+6,_y+2,obj_pared,false,true)!=noone)continue;
        if(tlc_seguro(_x,_y) || tlc_linea_libre(_ax,_ay-8,_x,_y))continue;
        return [_x,_y];
    }
    return undefined;
}
function tlc_miedo_consecuencia(_tipo) {
    var _m=global.miedo;
    if(!variable_struct_exists(_m,"reales"))_m.reales=0;
    if(!tlc_miedo_trae_infectado(_tipo,random(1),_m.reales))return false;
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a))return false;
    var _s=tlc_miedo_sitio_real(_a.x,_a.y);
    if(is_undefined(_s))return false;
    _m.reales++;
    // Su ronda va hacia donde estaba Alan: aunque no lo vea, camina hacia él (lo oyó).
    var _e=tlc_spawn_enemy("miedo_"+room_get_name(room)+"_"+string(_m.eventos)+"_"+string(irandom(9999)),_s[0],_s[1],_a.x,_a.y);
    if(!is_undefined(_e) && instance_exists(_e)){_e.estado="investigar";_e.dest_x=_a.x;_e.dest_y=_a.y;_e.memoria=240;}
    return true;
}
/// Paso del director (desde obj_gestor_partida, Step).
function tlc_miedo_step() {
    tlc_miedo_init();
    var _m=global.miedo;
    var _congelado=global.pausa || global.panel!="" || global.menu!="juego";
    if(!_congelado) {
        if(_m.apagon>0)_m.apagon--;
        if(_m.linterna>0)_m.linterna--;
        // Sonidos programados (pasos, vuelta de la luz).
        for(var _i=array_length(_m.cola)-1;_i>=0;_i--) {
            var _c=_m.cola[_i];_c.t--;
            if(_c.t<=0){tlc_sonido_vol(_c.s,_c.v);array_delete(_m.cola,_i,1);}
        }
        // La silueta cruza; si la linterna la ilumina, se desvanece enseguida.
        if(!is_undefined(_m.sombra)) {
            var _s=_m.sombra;_s.x+=_s.dx;_s.y+=_s.dy;_s.t--;
            if(!_s.vista && _s.t<_s.tmax-15 && tlc_miedo_iluminado(_s.x,_s.y)){_s.vista=true;_s.t=min(_s.t,10);tlc_sonido_vol("susurro",0.35);}
            if(_s.t<=0 || collision_point(_s.x,_s.y,obj_pared,false,true)!=noone)_m.sombra=undefined;
        }
    }
    if(!tlc_miedo_activo()){_m.tension=lerp(_m.tension,0,0.05);return;}
    _m.tension=lerp(_m.tension,tlc_miedo_tension(),0.03);
    // Latido de Alan: mas fuerte y mas rapido cuanto mayor es la tension.
    if(_m.tension>0.42) {
        _m.latido--;
        if(_m.latido<=0){tlc_sonido_vol("latido",0.2+0.5*_m.tension);_m.latido=round(72-38*_m.tension);}
    } else _m.latido=0;
    // Respiracion con poca salud.
    if(global.super.vida<=global.super.maxima*0.35) {
        _m.respiro--;
        if(_m.respiro<=0){tlc_sonido_vol("respiracion",0.35);_m.respiro=150;}
    }
    _m.espera--;
    if(_m.espera<=0) {
        var _o=tlc_miedo_opciones(),_ok=false;
        for(var _k=0;_k<3 && !_ok;_k++)_ok=tlc_miedo_evento(_o[irandom(array_length(_o)-1)]);
        _m.espera=tlc_miedo_intervalo();
    }
}
/// La linterna ilumina el punto (mismo cono que el dibujo de la luz: 34 grados a cada lado).
function tlc_miedo_iluminado(_x,_y) {
    if(!(global.super.linterna && global.super.luz) || tlc_miedo_linterna()<0.5)return false;
    var _a=instance_find(obj_alan,0);
    if(!instance_exists(_a))return false;
    var _alc=(variable_struct_exists(global.super,"linterna_plus") && global.super.linterna_plus)?272:208;
    if(point_distance(_a.x,_a.y-8,_x,_y)>_alc)return false;
    var _dif=abs(angle_difference(point_direction(_a.x,_a.y-8,mouse_x,mouse_y),point_direction(_a.x,_a.y-8,_x,_y)));
    return _dif<34 && tlc_linea_libre(_a.x,_a.y-8,_x,_y);
}
/// Multiplicador de las luces fijas de la planta (0 durante un apagon, con un ultimo chispazo).
function tlc_miedo_luz() {
    if(!variable_global_exists("miedo") || !is_struct(global.miedo) || global.miedo.apagon<=0)return 1;
    var _a=global.miedo.apagon;
    if(_a<12)return ((_a div 3) mod 2)==0?0.6:0;   // vuelve parpadeando
    return 0;
}
/// Multiplicador de la linterna: parpadea mientras falla.
function tlc_miedo_linterna() {
    if(!variable_global_exists("miedo") || !is_struct(global.miedo) || global.miedo.linterna<=0)return 1;
    var _f=((current_time div 70)*7919+global.miedo.linterna*13) mod 5;
    return _f==0?0:(_f==1?0.25:(_f==2?0.7:1));
}
/// Silueta en el mundo (desde tlc_mapa_draw): solo se distingue donde hay luz.
function tlc_miedo_draw_mundo() {
    if(!variable_global_exists("miedo") || !is_struct(global.miedo) || is_undefined(global.miedo.sombra))return;
    var _s=global.miedo.sombra,_a=min(1,(_s.tmax-_s.t)/12)*min(1,_s.t/14)*0.85;
    draw_set_alpha(_a);draw_set_color(make_color_rgb(8,8,10));
    draw_ellipse(_s.x-4,_s.y-30,_s.x+4,_s.y-21,false);          // cabeza
    draw_rectangle(_s.x-6,_s.y-22,_s.x+6,_s.y-6,false);          // torso encorvado
    draw_rectangle(_s.x-5,_s.y-6,_s.x-2,_s.y,false);draw_rectangle(_s.x+2,_s.y-6,_s.x+5,_s.y,false);
    draw_line(_s.x+6,_s.y-20,_s.x+10,_s.y-8);                  // brazo colgando
    draw_set_alpha(1);draw_set_color(c_white);
}
/// Ojos de la silueta sobre la oscuridad (desde obj_tlc_luz, Draw GUI): dos puntos rojos que brillan.
function tlc_miedo_draw_gui(_cx,_cy,_sx,_sy) {
    if(!variable_global_exists("miedo") || !is_struct(global.miedo) || is_undefined(global.miedo.sombra))return;
    var _s=global.miedo.sombra,_a=min(1,(_s.tmax-_s.t)/12)*min(1,_s.t/14);
    var _gx=(_s.x-_cx)*_sx,_gy=(_s.y-27-_cy)*_sy;
    draw_set_alpha(_a*0.9);draw_set_color(make_color_rgb(200,24,20));
    draw_rectangle(_gx-3*_sx,_gy,_gx-2*_sx,_gy+_sy,false);draw_rectangle(_gx+2*_sx,_gy,_gx+3*_sx,_gy+_sy,false);
    draw_set_alpha(1);draw_set_color(c_white);
}
