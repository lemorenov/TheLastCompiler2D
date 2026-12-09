/// Mapas «La Torre» (v2): runtime de las rooms generadas por tools/generar_mapas.py.
/// Los datos viven en scr_tlc_mapa_datos. Las rooms antiguas siguen con su lógica propia.

function tlc_mapa_es_nombre(_nombre) {
    var _s=tlc_mapa_salas();
    for(var _i=0;_i<array_length(_s);_i++)if(_s[_i]==_nombre)return true;
    return false;
}
// Los datos se construyen una vez por room y se reutilizan (evita crear structs en Draw).
function tlc_mapa_get(_nombre) {
    if(!variable_global_exists("mapa_cache"))global.mapa_cache={};
    if(!variable_struct_exists(global.mapa_cache,_nombre)) {
        var _d=tlc_mapa_datos(_nombre);if(is_undefined(_d))return undefined;
        variable_struct_set(global.mapa_cache,_nombre,_d);
    }
    return variable_struct_get(global.mapa_cache,_nombre);
}
function tlc_mapa_cargar() {
    global.mapa_actual=tlc_mapa_get(room_get_name(room));
}
function tlc_mapa_activo() {
    return variable_global_exists("mapa_actual") && is_struct(global.mapa_actual);
}
function tlc_mapa_segura() {
    return tlc_mapa_activo() && global.mapa_actual.segura;
}
/// Rooms donde se puede guardar: las salas seguras del mapa v2.
function tlc_sala_guardado_valida(_nombre) {
    var _d=tlc_mapa_get(_nombre);
    return !is_undefined(_d) && _d.segura;
}
function tlc_mapa_tam(_nombre) {
    var _d=tlc_mapa_get(_nombre);
    return is_undefined(_d)?[640,352]:[_d.w,_d.h];
}

// ---------------------------------------------------------------------------
// Creación de instancias (Room Start)
// ---------------------------------------------------------------------------
function tlc_mapa_solido(_x,_y,_w,_h,_secreto) {
    var _o=instance_create_depth(_x,_y,0,obj_tlc_obstaculo);
    _o.image_xscale=_w/16;_o.image_yscale=_h/16;_o.visible=false;_o.secreto=_secreto;
    return _o;
}
function tlc_mapa_spawn() {
    if(!tlc_mapa_activo())return;
    var _d=global.mapa_actual;
    for(var _i=0;_i<array_length(_d.muros);_i++){var _m=_d.muros[_i];tlc_mapa_solido(_m[0],_m[1],_m[2],_m[3],"");}
    for(var _i=0;_i<array_length(_d.secretos);_i++) {
        var _s=_d.secretos[_i];
        if(!tlc_llave(_s[4]))tlc_mapa_solido(_s[0],_s[1],_s[2],_s[3],_s[4]);
    }
    for(var _i=0;_i<array_length(_d.muebles);_i++){var _m=_d.muebles[_i];if(_m[5])tlc_mapa_solido(_m[0],_m[1],_m[2],_m[3],"");}
    for(var _i=0;_i<array_length(_d.puertas);_i++) {
        var _p=_d.puertas[_i],_obj=obj_puerta_alan;
        if(_p[2]=="electronica")_obj=obj_puerta_electronica;
        if(_p[2]=="llave")_obj=obj_puerta_llave;
        // v1.1: sexto campo = puerta en muro vertical (tools/generar_puertas_v.py).
        instance_create_depth(_p[0],_p[1],-_p[1],_obj,{llave_req:_p[3],vertical:array_length(_p)>5 && _p[5]==1,
            presion:_p[2]=="electronica" && tlc_mapa_presion(_d,_p[4])});   // v1.1: hackeo con presion
    }
    for(var _i=0;_i<array_length(_d.objetos);_i++) {
        var _o=_d.objetos[_i],_idx=asset_get_index(_o[0]);
        if(_idx<0)continue;
        // Cuarto campo opcional: contenido del cajón, disponible antes de su Create.
        if(array_length(_o)>3)instance_create_depth(_o[1],_o[2],-_o[2],_idx,{contenido:_o[3]});
        else instance_create_depth(_o[1],_o[2],-_o[2],_idx);
    }
    for(var _i=0;_i<array_length(_d.elementos);_i++) {
        var _e=_d.elementos[_i];
        if(_e[1]=="pared_secreta" && tlc_llave(_e[0]))continue;
        var _inst=tlc_spawn_element(_e[0],_e[1],_e[2],_e[3],_e[4],_e[5],_e[6],_e[7],_e[8],_e[9]);
        if(_inst!=noone && _e[10]!="")_inst.requiere=_e[10];
        if(_inst!=noone && _e[11]!="")_inst.atajo=_e[11];   // se abre desde este lado al usarla
    }
    // La reserva AK depende del perfil, como en el refugio antiguo.
    if(_d.segura && global.perfil.ak)tlc_spawn_element("sec_balas_ak","pickup",248,152,"Recoger municion AK x60","balas_ak",60);
    for(var _i=0;_i<array_length(_d.enemigos);_i++){var _n=_d.enemigos[_i];tlc_spawn_enemy(_n[0],_n[1],_n[2],_n[3],_n[4]);}
    // 0.84: la noche avanza: en los pisos que Alan dejo atras aparecen infectados nuevos (tools/mapas/noche.py).
    if(variable_struct_exists(_d,"enemigos_tarde"))for(var _i=0;_i<array_length(_d.enemigos_tarde);_i++) {
        var _n=_d.enemigos_tarde[_i];
        if(tlc_etapa()>=_n[5])tlc_spawn_enemy(_n[0],_n[1],_n[2],_n[3],_n[4]);
    }
}

// ---------------------------------------------------------------------------
// Secretos
// ---------------------------------------------------------------------------
/// Salas secretas descubiertas, de las que existen en el mapa (tlc_mapa_secretos_lista, generada).
function tlc_mapa_secretos_total() {
    var _s=tlc_mapa_secretos_lista(),_n=0;
    for(var _i=0;_i<array_length(_s);_i++)if(tlc_llave(_s[_i]))_n++;
    return _n;
}
function tlc_mapa_secretos_max() {return array_length(tlc_mapa_secretos_lista());}
function tlc_mapa_revelar(_clave) {
    variable_struct_set(global.llaves,_clave,true);
    with(obj_tlc_obstaculo) if(variable_instance_exists(id,"secreto") && secreto==_clave) instance_destroy();
    tlc_sonido("puerta");
    tlc_aviso("Sala secreta descubierta. Salas secretas: "+string(tlc_mapa_secretos_total())+" / "+string(tlc_mapa_secretos_max()));
}
/// Visibilidad de lo oculto: linterna (como los Momo) y, si hace falta, haber leído la pista.
function tlc_elemento_oculto_visible(_o) {
    if(_o.tipo=="pared_secreta" && _o.requiere!="" && !tlc_llave(_o.requiere))return false;
    return tlc_f2_hidden_visible(_o);
}

// ---------------------------------------------------------------------------
// Zonas visitadas (plano estilo RE: rojo = quedan objetos, azul = vacía)
// ---------------------------------------------------------------------------
function tlc_mapa_zona_en(_d,_x,_y) {
    for(var _i=0;_i<array_length(_d.zonas);_i++) {
        var _z=_d.zonas[_i];
        if(_x>=_z[0] && _x<_z[0]+_z[2] && _y>=_z[1] && _y<_z[1]+_z[3])return _z;
    }
    return undefined;
}
function tlc_mapa_registrar_zona() {
    if(!tlc_mapa_activo())return;
    var _a=instance_find(obj_alan,0);if(!instance_exists(_a))return;
    var _z=tlc_mapa_zona_en(global.mapa_actual,_a.x,_a.y);
    if(!is_undefined(_z))variable_struct_set(global.zonas_vistas,room_get_name(room)+":"+_z[4],true);
}
function tlc_mapa_zona_pendiente(_d,_z) {
    for(var _i=0;_i<array_length(_d.elementos);_i++) {
        var _e=_d.elementos[_i];
        if(_e[1]!="pickup" || _e[5]=="momo")continue;
        if(_e[2]>=_z[0] && _e[2]<_z[0]+_z[2] && _e[3]>=_z[1] && _e[3]<_z[1]+_z[3]
           && !(variable_struct_exists(global.recogidos,_e[0]) && variable_struct_get(global.recogidos,_e[0])))return true;
    }
    return false;
}

// ---------------------------------------------------------------------------
// Dibujo del escenario (recortado a la cámara)
// ---------------------------------------------------------------------------
function tlc_mapa_suelo_color(_suelo) {
    switch(_suelo) {
        case "pasillo":return [44,52,56];
        case "moqueta_azul":return [34,45,62];
        case "moqueta_gris":return [52,55,58];
        case "moqueta_roja":return [62,34,36];
        case "madera":return [70,52,38];
        case "baldosa":return [74,80,80];
        case "vinilo":return [58,66,62];
        case "tecnico":return [40,48,54];
        case "hormigon":return [56,56,52];
        case "seguridad":return [36,62,56];
        case "exterior":return [34,38,40];
        case "marmol":return [72,72,76];
        case "rejilla":return [38,44,48];
        case "clinico":return [78,86,88];
        case "asfalto":return [40,42,44];
    }
    return [48,52,54];
}
function tlc_mapa_ve(_x,_y,_w,_h,_vx,_vy,_vw,_vh) {
    return _x<_vx+_vw && _x+_w>_vx && _y<_vy+_vh && _y+_h>_vy;
}
function tlc_mapa_draw() {
    if(!tlc_mapa_activo())return false;
    var _d=global.mapa_actual,_cam=view_camera[0];
    var _vx=camera_get_view_x(_cam)-32,_vy=camera_get_view_y(_cam)-32;
    var _vw=camera_get_view_width(_cam)+64,_vh=camera_get_view_height(_cam)+64;
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    // Suelo por zonas: losetas de 32 px con variación estable.
    for(var _i=0;_i<array_length(_d.zonas);_i++) {
        var _z=_d.zonas[_i];
        if(!tlc_mapa_ve(_z[0],_z[1],_z[2],_z[3],_vx,_vy,_vw,_vh))continue;
        if(_z[7]!="" && !tlc_llave(_z[7]))continue;
        var _c=tlc_mapa_suelo_color(_z[6]),_pas=_z[6]=="pasillo",_mad=_z[6]=="madera";
        var _x0=max(_z[0],floor(_vx/32)*32),_y0=max(_z[1],floor(_vy/32)*32);
        var _x1=min(_z[0]+_z[2],_vx+_vw),_y1=min(_z[1]+_z[3],_vy+_vh);
        for(var _yy=_y0;_yy<_y1;_yy+=32)for(var _xx=_x0;_xx<_x1;_xx+=32) {
            var _w=min(32,_z[0]+_z[2]-_xx),_h=min(32,_z[1]+_z[3]-_yy);
            var _v=((floor(_xx/32)*7+floor(_yy/32)*11) mod 5);
            // 0.80: textura del tipo de suelo (tools/generar_texturas.py), dos variantes alternas.
            var _tf=tlc_suelo_frame(_z[6]);
            if(_tf>=0){draw_sprite_part(spr_tlc_suelo,_tf+(_v mod 2),0,0,_w,_h,_xx,_yy);continue;}
            tlc_visual_rect(_xx,_yy,_w,_h,_c[0]+_v,_c[1]+_v,_c[2]+_v);
            draw_set_color(make_color_rgb(_c[0]-12,_c[1]-12,_c[2]-12));
            if(_mad)draw_line(_xx,_yy+15,_xx+_w-1,_yy+15);
            draw_line(_xx,_yy+_h-1,_xx+_w-1,_yy+_h-1);
            if(!_pas)draw_line(_xx+_w-1,_yy,_xx+_w-1,_yy+_h-1);
        }
        if(_pas) {
            // Cenefa del pasillo: guía visual hacia las puertas.
            draw_set_color(make_color_rgb(70,80,78));
            if(_z[2]>_z[3]){draw_line(_z[0],_z[1]+3,_z[0]+_z[2],_z[1]+3);draw_line(_z[0],_z[1]+_z[3]-4,_z[0]+_z[2],_z[1]+_z[3]-4);}
            else {draw_line(_z[0]+3,_z[1],_z[0]+3,_z[1]+_z[3]);draw_line(_z[0]+_z[2]-4,_z[1],_z[0]+_z[2]-4,_z[1]+_z[3]);}
        }
    }
    // 0.86: vegetacion que invade el suelo (tejido del Proyecto R.P.D.; tools/mapas/vegetacion.py).
    if(variable_struct_exists(_d,"veg"))for(var _i=0;_i<array_length(_d.veg);_i++) {
        var _g=_d.veg[_i];
        if(tlc_mapa_ve(_g[0],_g[1],32,32,_vx,_vy,_vw,_vh))draw_sprite(spr_tlc_veg,_g[2],_g[0],_g[1]);
    }
    // 0.67: decoracion generada (spr_tlc_deco); el decorado aleatorio antiguo queda para salas sin datos.
    if(variable_struct_exists(_d,"deco"))tlc_mapa_deco(_d,0,_vx,_vy,_vw,_vh);
    else tlc_mapa_decorado(_d,_vx,_vy,_vw,_vh);
    if(variable_struct_exists(_d,"plazas"))tlc_mapa_plazas(_d.plazas,_vx,_vy,_vw,_vh);   // v1.1: plazas del parqueadero
    for(var _i=0;_i<array_length(_d.muebles);_i++) {
        var _m=_d.muebles[_i];
        if(tlc_mueble_alto(_m))continue;   // 0.80: los objetos con volumen van despues de los muros
        if(tlc_mapa_ve(_m[0],_m[1],_m[2],_m[3],_vx,_vy,_vw,_vh))tlc_mapa_mueble(_m);
    }
    if(variable_struct_exists(_d,"deco"))tlc_mapa_deco(_d,1,_vx,_vy,_vw,_vh);
    for(var _i=0;_i<array_length(_d.muros);_i++) {
        var _m=_d.muros[_i];
        if(tlc_mapa_ve(_m[0],_m[1],_m[2],_m[3],_vx,_vy,_vw,_vh))tlc_mapa_muro(_m[0],_m[1],_m[2],_m[3]);
    }
    // 0.86: cara frontal de los muros que dan al suelo (vista 3/4): grietas, humedad y hiedra.
    if(variable_struct_exists(_d,"caras"))for(var _i=0;_i<array_length(_d.caras);_i++) {
        var _f=_d.caras[_i];
        if(tlc_mapa_ve(_f[0],_f[1],16,16,_vx,_vy,_vw,_vh))draw_sprite(spr_tlc_cara,_f[2],_f[0],_f[1]);
    }
    // 0.79: decoracion de pared (ventanas, cuadros, relojes, rejillas, sangre...) sobre la cara de los muros.
    if(variable_struct_exists(_d,"pared"))for(var _i=0;_i<array_length(_d.pared);_i++) {
        var _pa=_d.pared[_i];
        if(tlc_mapa_ve(_pa[0],_pa[1],16,16,_vx,_vy,_vw,_vh))draw_sprite(spr_tlc_pared,_pa[2],_pa[0],_pa[1]);
    }
    // 0.80: objetos con volumen (adaptados de las laminas del usuario) y coches: una baldosa mas altos que su
    // huella; se dibujan despues de los muros para que lo que se apoya en la pared la tape por abajo.
    for(var _i=0;_i<array_length(_d.muebles);_i++) {
        var _m=_d.muebles[_i];
        if(tlc_mueble_alto(_m) && tlc_mapa_ve(_m[0],_m[1]-16,_m[2],_m[3]+16,_vx,_vy,_vw,_vh))tlc_mueble_alto_draw(_m);
    }
    tlc_miedo_draw_mundo();   // 0.84: silueta que cruza al borde de la luz
    for(var _i=0;_i<array_length(_d.secretos);_i++) {
        var _s=_d.secretos[_i];
        if(!tlc_llave(_s[4]) && tlc_mapa_ve(_s[0],_s[1],_s[2],_s[3],_vx,_vy,_vw,_vh))tlc_mapa_muro(_s[0],_s[1],_s[2],_s[3]);
    }
    for(var _i=0;_i<array_length(_d.bloques);_i++) {
        var _b=_d.bloques[_i];
        if(tlc_mapa_ve(_b[0],_b[1],_b[2],_b[3],_vx,_vy,_vw,_vh))tlc_mapa_bloque(_b);
    }
    for(var _i=0;_i<array_length(_d.rotulos);_i++) {
        var _r=_d.rotulos[_i];
        if(tlc_mapa_ve(_r[0],_r[1],40,10,_vx,_vy,_vw,_vh))tlc_visual_rotulo(_r[0],_r[1],_r[2],make_color_rgb(190,170,110));
    }
    draw_set_alpha(1);draw_set_color(c_white);
    return true;
}
/// 0.80: objetos "ref_..." (spr_tlc_ref) y coches verticales del parqueadero (spr_tlc_auto).
function tlc_mueble_alto(_m) {
    return string_pos("ref_",_m[4])==1 || (_m[4]=="auto" && _m[3]>_m[2]) || tlc_mueble_unidades_altura(_m)>0;
}
/// 0.81: unidades del tipo (cacheadas): [[fotograma, ancho, alto], ...].
function tlc_mueble_unidades(_tipo) {
    if(!variable_global_exists("ref_unid_cache"))global.ref_unid_cache={};
    if(!variable_struct_exists(global.ref_unid_cache,_tipo))variable_struct_set(global.ref_unid_cache,_tipo,tlc_ref_unidades(_tipo));
    return variable_struct_get(global.ref_unid_cache,_tipo);
}
/// Alto (baldosas) de las filas con que se rellena el mueble, o 0 si ninguna unidad cabe.
function tlc_mueble_unidades_altura(_m) {
    var _u=tlc_mueble_unidades(_m[4]),_tw=round(_m[2]/16),_th=round(_m[3]/16),_bh=0;
    for(var _i=0;_i<array_length(_u);_i++)if(_u[_i][1]<=_tw && _u[_i][2]<=_th && _u[_i][2]>_bh)_bh=_u[_i][2];
    return _bh;
}
/// Rellena la huella fila a fila con unidades de ese alto: primero las mas anchas que quepan; variantes por posicion.
function tlc_mueble_unidades_draw(_m) {
    var _x=_m[0],_y=_m[1],_tw=round(_m[2]/16),_th=round(_m[3]/16),_u=tlc_mueble_unidades(_m[4]);
    var _bh=tlc_mueble_unidades_altura(_m),_filas=floor(_th/_bh),_oy=_y+((_th-_filas*_bh)*16) div 2;
    for(var _f=0;_f<_filas;_f++) {
        var _resto=_tw,_piezas=[],_k=floor(_x/16)*3+floor(_y/16)*5+_f*7;
        while(_resto>0) {
            var _mejor=0;
            for(var _i=0;_i<array_length(_u);_i++)if(_u[_i][2]==_bh && _u[_i][1]<=_resto && _u[_i][1]>_mejor)_mejor=_u[_i][1];
            if(_mejor==0)break;
            var _cand=[];
            for(var _i=0;_i<array_length(_u);_i++)if(_u[_i][2]==_bh && _u[_i][1]==_mejor)array_push(_cand,_u[_i][0]);
            array_push(_piezas,[_cand[(_k+array_length(_piezas)) mod array_length(_cand)],_mejor]);
            _resto-=_mejor;
        }
        var _cx=_x+(_resto*16) div 2,_fy=_oy+(_f+1)*_bh*16;
        for(var _i=0;_i<array_length(_piezas);_i++) {
            draw_sprite(spr_tlc_ref,_piezas[_i][0],_cx,_fy);
            _cx+=_piezas[_i][1]*16;
        }
    }
}
function tlc_mueble_alto_draw(_m) {
    var _x=_m[0],_y=_m[1],_w=_m[2],_h=_m[3];
    if(_m[5]){draw_set_alpha(0.32);draw_set_color(c_black);draw_rectangle(_x+2,_y+_h-6,_x+_w,_y+_h+1,false);draw_set_alpha(1);}
    if(string_pos("ref_",_m[4])!=1 && _m[4]!="auto"){tlc_mueble_unidades_draw(_m);draw_set_color(c_white);return;}
    if(_m[4]=="auto") {
        var _n=tlc_ref_autos();
        draw_sprite(spr_tlc_auto,(floor(_x/16)*3+floor(_y/16)*7) mod _n,_x,_y+_h);
    } else {
        var _f=tlc_ref_frame(_m[4]);
        if(_f>=0)draw_sprite(spr_tlc_ref,_f,_x,_y+_h);
    }
    draw_set_color(c_white);
}
function tlc_mapa_muro(_x,_y,_w,_h) {
    // 0.86: parte superior del muro clara (spr_tlc_muro), con un filo oscuro; la cara frontal la pone spr_tlc_cara.
    if(sprite_exists(spr_tlc_muro)) {
        for(var _yy=_y;_yy<_y+_h;_yy+=32)for(var _xx=_x;_xx<_x+_w;_xx+=32)
            draw_sprite_part(spr_tlc_muro,((floor(_xx/32)+floor(_yy/32)) mod 2),0,0,min(32,_x+_w-_xx),min(32,_y+_h-_yy),_xx,_yy);
        draw_set_color(make_color_rgb(74,92,88));draw_rectangle(_x,_y,_x+_w-1,_y+_h-1,true);
        return;
    }
    tlc_visual_rect(_x,_y,_w,_h,43,58,62);
    tlc_visual_rect(_x,_y,_w,min(3,_h),88,103,103);
    if(_h>4)tlc_visual_rect(_x,_y+_h-3,_w,3,24,34,39);
}
function tlc_mapa_bloque(_b) {
    var _x=_b[0],_y=_b[1],_w=_b[2],_h=_b[3];
    tlc_mapa_muro(_x,_y,_w,_h);
    if(_b[6]=="nucleo") {
        tlc_visual_rect(_x+8,_y+8,_w-16,_h-24,58,60,58);
        // Escalera de evacuación con humo y tres ascensores hacia el vestíbulo.
        for(var _i=0;_i<8;_i++)tlc_visual_rect(_x+16+_i*10,_y+16,8,_h-48,70+_i*3,72+_i*3,70+_i*3);
        draw_set_alpha(0.35);tlc_visual_rect(_x+12,_y+12,96,_h-40,150,150,150);draw_set_alpha(1);
        for(var _i=0;_i<3;_i++) {
            var _ax=_x+132+_i*64;
            tlc_visual_rect(_ax,_y+_h-30,44,28,96,104,104);tlc_visual_rect(_ax+21,_y+_h-30,2,28,40,46,48);
            tlc_visual_rect(_ax+16,_y+_h-40,12,6,30,30,30);tlc_visual_rect(_ax+19,_y+_h-39,6,4,150,40,40);
        }
        tlc_visual_rotulo(_x+14,_y+_h-46,"EVACUACION",make_color_rgb(200,120,90));
        tlc_visual_rotulo(_x+132,_y+_h-52,"ASCENSORES FUERA DE SERVICIO",make_color_rgb(180,170,140));
    } else if(_b[6]=="evacuacion") {
        // Escalera de evacuación: tramos, humo y puerta cortafuegos hacia el pasillo norte.
        tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,58,60,58);
        for(var _i=0;_i<floor((_h-16)/12);_i++)tlc_visual_rect(_x+8,_y+12+_i*12,_w-16,9,70+(_i mod 6)*4,72+(_i mod 6)*4,70+(_i mod 6)*4);
        draw_set_alpha(0.3);tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,150,150,150);draw_set_alpha(1);
        tlc_visual_rect(_x+_w/2-12,_y,24,6,150,60,50);
        tlc_visual_rect(_x+_w/2-8,_y+8,16,6,40,150,80);   // señal verde de salida de emergencia
    } else if(_b[6]=="ascensores_o" || _b[6]=="ascensores_e") {
        // Batería de tres ascensores con las puertas hacia el vestíbulo; uno quedó forzado.
        var _cara=_b[6]=="ascensores_o"?_x+_w-8:_x;
        for(var _i=0;_i<3;_i++) {
            var _ay=_y+16+_i*92;
            tlc_visual_rect(_cara,_ay,8,64,96,104,104);tlc_visual_rect(_cara,_ay+31,8,2,40,46,48);
            if(_i==1 && _b[6]=="ascensores_e")tlc_visual_rect(_cara+2,_ay+10,4,44,8,8,10);
            var _bx=_b[6]=="ascensores_o"?_cara-6:_cara+10;
            tlc_visual_rect(_bx,_ay+70,4,6,30,30,30);tlc_visual_rect(_bx+1,_ay+71,2,2,150,40,40);
        }
    } else if(_b[6]=="ascensores_n") {
        // 0.77: bateria de tres ascensores en el muro norte del vestibulo, puertas hacia el sur. Uno quedo forzado.
        for(var _i=0;_i<3;_i++) {
            var _ax=_x+16+_i*72,_ay=_y+_h-30;
            tlc_visual_rect(_ax-4,_ay-4,56,34,70,76,78);
            tlc_visual_rect(_ax,_ay,48,30,96,104,104);tlc_visual_rect(_ax+23,_ay,2,30,40,46,48);
            if(_i==2)tlc_visual_rect(_ax+20,_ay+2,8,28,8,8,10);
            tlc_visual_rect(_ax+18,_ay-12,12,6,30,30,30);tlc_visual_rect(_ax+21,_ay-11,6,4,150,40,40);
        }
        tlc_visual_rotulo(_x+16,_y+2,"ASCENSORES FUERA DE SERVICIO",make_color_rgb(180,170,140));
    } else if(_b[6]=="nucleo_2asc") {
        // v1.1 (plano del usuario): nucleo con dos ascensores centrados, indicadores azules apagados, librerias a los
        // lados y un aplique junto a cada puerta. Las puertas miran al sur, a la plaza del logo.
        tlc_visual_rect(_x,_y,_w,_h,34,36,42);tlc_visual_rect(_x+2,_y+2,_w-4,10,70,72,80);
        tlc_visual_rect(_x+4,_y+_h-46,_w-8,44,52,54,62);
        for(var _s=0;_s<2;_s++){var _lx=_s==0?_x+10:_x+_w-58;tlc_visual_rect(_lx,_y+_h-44,48,40,62,44,30);
            for(var _f=0;_f<3;_f++){tlc_visual_rect(_lx+3,_y+_h-41+_f*13,42,10,40,28,20);
                for(var _k=0;_k<7;_k++)tlc_visual_rect(_lx+5+_k*6,_y+_h-40+_f*13,4,8,90+(_k*37 mod 90),60+(_k*23 mod 60),50);}}
        var _cx=_x+_w/2;
        for(var _i=0;_i<2;_i++) {
            var _ax=_cx-50+_i*56;
            tlc_visual_rect(_ax-3,_y+_h-44,50,44,90,94,100);tlc_visual_rect(_ax,_y+_h-40,44,40,118,124,132);
            tlc_visual_rect(_ax+21,_y+_h-40,2,40,60,64,70);tlc_visual_rect(_ax+14,_y+_h-52,16,6,20,24,30);
            tlc_visual_rect(_ax+17,_y+_h-51,10,4,40,70,110);   // indicador sin corriente
        }
    } else if(_b[6]=="evacuacion_s") {
        // 0.77: escalera de evacuacion del nucleo superior; la puerta cortafuegos abre al pasillo norte (sur del bloque).
        tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,58,60,58);
        for(var _i=0;_i<floor((_h-16)/12);_i++)tlc_visual_rect(_x+8,_y+8+_i*12,_w-16,9,70+(_i mod 6)*4,72+(_i mod 6)*4,70+(_i mod 6)*4);
        draw_set_alpha(0.3);tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,150,150,150);draw_set_alpha(1);
        tlc_visual_rect(_x+_w/2-12,_y+_h-6,24,6,150,60,50);
        tlc_visual_rect(_x+_w/2-8,_y+_h-16,16,6,40,150,80);   // senal verde de salida de emergencia
    } else if(_b[6]=="despacho") {
        // 0.77: despacho del director. Muro de nogal con la puerta doble hacia la antesala (cara oeste).
        tlc_visual_rect(_x,_y+4,6,_h-8,74,52,36);
        var _py=_y+_h/2-28;
        tlc_visual_rect(_x,_py,10,56,96,64,40);tlc_visual_rect(_x+2,_py+2,6,25,120,82,52);tlc_visual_rect(_x+2,_py+29,6,25,120,82,52);
        tlc_visual_rect(_x+7,_py+22,2,4,200,170,90);tlc_visual_rect(_x+7,_py+30,2,4,200,170,90);
        tlc_visual_rotulo(_x+12,_py-12,"DIRECCION",make_color_rgb(200,170,110));
    } else if(_b[6]=="sala_segura" || _b[6]=="sala_segura_n") {
        // Puerta en la cara sur (por defecto) o en la norte (sala_segura_n).
        var _px=_x+_w/2-16,_dy=_b[6]=="sala_segura_n"?_y:_y+_h-30,_ry=_b[6]=="sala_segura_n"?_y+34:_y+_h-46;
        tlc_visual_rect(_px,_dy,32,30,52,78,70);tlc_visual_rect(_px+3,_dy+3,26,27,70,110,96);
        tlc_visual_rect(_px+22,_dy+14,3,3,190,220,180);
        tlc_visual_rect(_px+12,_ry+4,8,4,90,220,130);   // piloto verde junto a la puerta
    }
}
/// 0.78: mueble por modulos de 16 x 16 (spr_tlc_mueble, tools/generar_muebles.py): no se deforma con el tamano.
/// Esquinas, bordes y centro como un 9-slice; fila, columna o pieza suelta si mide una baldosa de ancho o alto.
/// Encima, accesorios deterministas (monitores, papeles, tazas...) segun el tipo.
function tlc_mueble_modular(_x,_y,_w,_h,_t,_b) {
    var _tw=max(1,round(_w/16)),_th=max(1,round(_h/16));
    draw_set_alpha(0.35);draw_set_color(c_black);draw_rectangle(_x+3,_y+3,_x+_w+2,_y+_h+2,false);draw_set_alpha(1);
    for(var _j=0;_j<_th;_j++)for(var _i=0;_i<_tw;_i++) {
        var _f;
        if(_tw==1 && _th==1)_f=15;
        else if(_th==1)_f=9+(_i==0?0:(_i==_tw-1?2:1));
        else if(_tw==1)_f=12+(_j==0?0:(_j==_th-1?2:1));
        else _f=(_j==0?0:(_j==_th-1?2:1))*3+(_i==0?0:(_i==_tw-1?2:1));
        draw_sprite(spr_tlc_mueble,_b+_f,_x+_i*16,_y+_j*16);
    }
    var _acc=tlc_mueble_accesorios(_t),_n=array_length(_acc);
    if(_n==0)return;
    var _jmax=_th==1?1:_th-1;
    for(var _j=0;_j<_jmax;_j++)for(var _i=0;_i<_tw;_i++) {
        var _hs=(floor(_x/16)+_i)*7+(floor(_y/16)+_j)*13;
        if((_hs mod 5)<2)draw_sprite(spr_tlc_accesorio,_acc[_hs mod _n],_x+_i*16+8,_y+_j*16+7);
    }
    draw_set_color(c_white);
}
/// v1.1 (parqueadero): plazas pintadas en el suelo, de 3 baldosas, con su numero. _p = [x, y, w, h, sentido, n0, paso]:
/// sentido "v", plazas en fila de oeste a este; "h", en columna de norte a sur.
function tlc_mapa_plazas(_ps,_vx,_vy,_vw,_vh) {
    draw_set_color(make_color_rgb(196,196,184));
    for(var _i=0;_i<array_length(_ps);_i++) {
        var _p=_ps[_i];
        if(!tlc_mapa_ve(_p[0],_p[1],_p[2],_p[3],_vx,_vy,_vw,_vh))continue;
        var _v=_p[4]=="v",_n=floor((_v?_p[2]:_p[3])/48);
        draw_set_alpha(0.45);
        for(var _k=0;_k<=_n;_k++) {
            if(_v)draw_rectangle(_p[0]+_k*48,_p[1]+2,_p[0]+_k*48+1,_p[1]+_p[3]-3,false);
            else draw_rectangle(_p[0]+2,_p[1]+_k*48,_p[0]+_p[2]-3,_p[1]+_k*48+1,false);
        }
        draw_set_alpha(0.6);
        for(var _k=0;_k<_n;_k++) {
            var _num=string(_p[5]+_p[6]*_k);
            if(_v)draw_text_transformed(_p[0]+_k*48+16,_p[1]+4,_num,0.5,0.5,0);
            else draw_text_transformed(_p[0]+4,_p[1]+_k*48+18,_num,0.5,0.5,0);
        }
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_mapa_mueble(_m) {
    var _x=_m[0],_y=_m[1],_w=_m[2],_h=_m[3],_t=_m[4];
    var _base=tlc_mueble_base(_t);
    if(_base>=0){tlc_mueble_modular(_x,_y,_w,_h,_t,_base);return;}
    // 0.79: objetos sueltos (spr_tlc_objeto, tools/generar_objetos.py): ocupan su huella y no sobresalen.
    var _ob=tlc_objeto_frame(_t);
    if(_ob>=0) {
        if(_m[5]){draw_set_alpha(0.3);draw_set_color(c_black);draw_rectangle(_x+2,_y+2,_x+_w+1,_y+_h+1,false);draw_set_alpha(1);}
        draw_sprite(spr_tlc_objeto,_ob,_x,_y);draw_set_color(c_white);return;
    }
    switch(_t) {
        case "logo_n":
            // v1.1 (plano del usuario): el logo N de LabGit grabado en el marmol de la plaza (octogono y la N).
            draw_set_color(make_color_rgb(120,116,110));
            var _ocx=_x+_w/2,_ocy=_y+_h/2,_or=min(_w,_h)/2-2;
            for(var _k=0;_k<8;_k++){var _a1=_k*45+22.5,_a2=_a1+45;
                draw_line_width(_ocx+lengthdir_x(_or,_a1),_ocy+lengthdir_y(_or,_a1),_ocx+lengthdir_x(_or,_a2),_ocy+lengthdir_y(_or,_a2),2);}
            var _n=_or*0.45;
            draw_line_width(_ocx-_n,_ocy+_n,_ocx-_n,_ocy-_n,4);draw_line_width(_ocx-_n,_ocy-_n,_ocx+_n,_ocy+_n,4);
            draw_line_width(_ocx+_n,_ocy+_n,_ocx+_n,_ocy-_n,4);
            draw_set_color(c_white);return;
        case "jardinera":
            // v1.1: jardinera de madera con planta (plaza y terraza del plano).
            tlc_visual_rect(_x+1,_y+_h-10,_w-2,10,92,62,40);tlc_visual_rect(_x+1,_y+_h-10,_w-2,2,128,90,58);
            for(var _k=0;_k<max(2,_w div 6);_k++){var _px=_x+4+_k*((_w-8)/max(1,(_w div 6)-1));
                draw_set_color(make_color_rgb(46,96,46));draw_circle(_px,_y+_h-14,6,false);
                draw_set_color(make_color_rgb(70,130,60));draw_circle(_px-1,_y+_h-16,4,false);}
            draw_set_color(c_white);return;
        case "mesa_redonda":
            // v1.1: mesa redonda de terraza con cuatro sillas.
            var _mx=_x+_w/2,_my=_y+_h/2;
            draw_set_color(make_color_rgb(60,40,28));
            draw_rectangle(_mx-3,_y,_mx+3,_y+5,false);draw_rectangle(_mx-3,_y+_h-5,_mx+3,_y+_h,false);
            draw_rectangle(_x,_my-3,_x+5,_my+3,false);draw_rectangle(_x+_w-5,_my-3,_x+_w,_my+3,false);
            draw_set_color(make_color_rgb(40,30,24));draw_circle(_mx,_my,min(_w,_h)/2-5,false);
            draw_set_color(make_color_rgb(120,96,70));draw_circle(_mx,_my-1,min(_w,_h)/2-6,false);
            draw_set_color(c_white);return;
        case "cubiculo":
            tlc_visual_rect(_x,_y,_w,_h,72,78,80);tlc_visual_rect(_x+2,_y+2,_w-4,_h-4,96,82,64);
            tlc_visual_rect(_x+_w/2-1,_y,2,_h,58,64,66);tlc_visual_rect(_x,_y+_h/2-1,_w,2,58,64,66);
            for(var _i=0;_i<2;_i++)for(var _j=0;_j<2;_j++) {
                tlc_visual_rect(_x+6+_i*(_w/2),_y+4+_j*(_h/2),12,8,26,30,34);
                tlc_visual_rect(_x+7+_i*(_w/2),_y+5+_j*(_h/2),10,5,60+(_i+_j)*20,110,120);
            }
            return;
        case "cabina":
            tlc_visual_rect(_x,_y,_w,_h,46,58,66);tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,90,120,130);
            tlc_visual_rect(_x+_w/2-8,_y+_h-4,16,4,30,36,40);return;
        case "futbolin":
            tlc_visual_rect(_x,_y,_w,_h,60,40,30);tlc_visual_rect(_x+4,_y+4,_w-8,_h-8,40,110,60);
            for(var _i=1;_i<6;_i++)tlc_visual_rect(_x+_i*_w/6,_y,1,_h,190,190,190);return;
        case "recreativa":
            tlc_visual_rect(_x,_y,_w,_h,30,30,60);tlc_visual_rect(_x+6,_y+4,_w-12,_h-14,20,80,40);
            tlc_visual_rect(_x+10,_y+8,4,4,220,200,60);return;
        case "lavabo":
            tlc_visual_rect(_x,_y,_w,_h,170,176,172);
            for(var _i=8;_i<_w;_i+=24)tlc_visual_rect(_x+_i,_y+3,12,8,120,150,160);return;
        case "inodoro":
            tlc_visual_rect(_x,_y,_w,_h,60,70,72);tlc_visual_rect(_x+8,_y+6,16,18,200,204,200);
            tlc_visual_rect(_x+10,_y+10,12,10,150,160,165);return;
        case "fotocopiadora":
            tlc_visual_rect(_x,_y,_w,_h,150,152,145);tlc_visual_rect(_x+6,_y+4,_w-12,10,70,80,82);
            tlc_visual_rect(_x+_w-14,_y+16,8,4,120,200,120);return;
        case "maniqui":
            tlc_visual_rect(_x+3,_y+4,10,_h-6,200,190,170);tlc_visual_rect(_x+4,_y,8,6,210,200,180);
            tlc_visual_rect(_x+1,_y+8,6,5,230,220,90);tlc_visual_rect(_x+9,_y+14,6,5,230,140,170);return;
        case "pizarra":
            tlc_visual_rect(_x,_y,_w,6,200,205,200);
            draw_set_color(make_color_rgb(60,90,140));
            for(var _i=8;_i<_w-8;_i+=22)draw_line(_x+_i,_y+2,_x+_i+12,_y+3);
            return;
        case "auto":
            // Auto aparcado (vertical u horizontal), con parabrisas y faros.
            tlc_visual_rect(_x+1,_y+1,_w-2,_h-2,60+(_x mod 3)*30,64,70+(_y mod 2)*40);
            if(_h>_w){tlc_visual_rect(_x+5,_y+8,_w-10,10,30,40,50);tlc_visual_rect(_x+5,_y+_h-14,_w-10,6,30,40,50);}
            else {tlc_visual_rect(_x+8,_y+5,10,_h-10,30,40,50);tlc_visual_rect(_x+_w-14,_y+5,6,_h-10,30,40,50);}
            return;
        case "lineas":
            draw_set_color(make_color_rgb(150,140,90));
            for(var _i=0;_i<_w;_i+=80)draw_line(_x+_i,_y,_x+_i,_y+_h);
            draw_line(_x,_y+_h/2,_x+_w,_y+_h/2);return;
        case "barrera":
            for(var _i=0;_i<_w;_i+=16){tlc_visual_rect(_x+_i,_y,8,_h,200,170,40);tlc_visual_rect(_x+_i+8,_y,8,_h,30,30,30);}
            return;
        case "rampa":
            for(var _i=0;_i<_h;_i+=12)tlc_visual_rect(_x,_y+_i,_w,2,60,62,58);
            return;
        case "plaza17":
            draw_set_color(make_color_rgb(190,180,120));draw_rectangle(_x,_y,_x+_w,_y+_h,true);
            tlc_visual_rotulo(_x+6,_y+4,"PLAZA 17",make_color_rgb(194,184,128));return;
        case "monumento":
            // El Primer Compilador: ranuras rojas (vacías), ámbar (módulo en tu poder) o verdes (activado).
            tlc_visual_rect(_x-4,_y-4,_w+8,_h+8,40,42,44);
            tlc_visual_rect(_x,_y,_w,_h,78,80,76);tlc_visual_rect(_x+6,_y+6,_w-12,_h-30,30,60,52);
            var _mods=["modulo_red","modulo_datos","modulo_logica"],_activo=tlc_llave("monumento_activado");
            for(var _i=0;_i<3;_i++) {
                var _c=_activo?make_color_rgb(90,220,130):(tlc_llave(_mods[_i])?make_color_rgb(220,170,60):make_color_rgb(190,40,40));
                draw_set_color(_c);draw_set_alpha(0.6+0.3*sin(current_time/300+_i));
                draw_rectangle(_x+16+_i*36,_y+_h-18,_x+36+_i*36,_y+_h-9,false);draw_set_alpha(1);
            }
            if(_activo)tlc_visual_rect(_x+_w/2-12,_y-3,24,6,10,10,12);
            return;
        case "columna":
            tlc_visual_rect(_x,_y,_w,_h,96,96,98);tlc_visual_rect(_x+2,_y+2,_w-4,_h-4,120,120,122);
            tlc_visual_rect(_x,_y+_h-4,_w,4,50,50,52);return;
        case "escalera_mecanica":
            tlc_visual_rect(_x,_y,_w,_h,46,50,54);
            for(var _i=6;_i<_h-4;_i+=6)tlc_visual_rect(_x+5,_y+_i,_w-10,3,110,114,112);
            tlc_visual_rect(_x,_y,4,_h,20,22,24);tlc_visual_rect(_x+_w-4,_y,4,_h,20,22,24);return;
        case "torniquete":
            for(var _i=0;_i<_w;_i+=16){tlc_visual_rect(_x+_i+2,_y,12,_h,120,124,126);tlc_visual_rect(_x+_i+4,_y+4,8,4,180,60,50);}
            return;
        case "fachada":
            // v1.1: la fachada de vidrio del lobby, de noche y con tormenta: lluvia en el cristal, montantes y, en el
            // centro, las puertas principales cerradas; con el relampago, el cristal se ilumina.
            tlc_visual_rect(_x,_y,_w,_h,14,20,30);
            draw_set_color(make_color_rgb(90,110,140));draw_set_alpha(0.55);
            for(var _i=0;_i<_w;_i+=7){var _ry=(current_time div 25+_i*5) mod max(1,_h);draw_line(_x+_i,_y+_ry,_x+_i-1,_y+min(_h,_ry+4));}
            draw_set_alpha(1);
            if(variable_global_exists("lluvia")){draw_set_alpha(0.6*global.lluvia.flash);tlc_visual_rect(_x,_y,_w,_h,190,205,255);draw_set_alpha(1);}
            for(var _i=0;_i<=_w;_i+=48)tlc_visual_rect(_x+_i,_y,3,_h,40,44,48);
            tlc_visual_rect(_x+_w/2-40,_y,80,_h,34,30,28);tlc_visual_rect(_x+_w/2-1,_y,2,_h,90,80,60);return;
        case "escenario":
            tlc_visual_rect(_x,_y,_w,_h,92,62,40);tlc_visual_rect(_x,_y+_h-4,_w,4,50,30,20);
            draw_set_alpha(0.4);tlc_visual_rect(_x,_y,_w,6,120,20,30);draw_set_alpha(1);return;
        case "espejo":
            draw_set_alpha(0.5);tlc_visual_rect(_x,_y,_w,_h,150,170,180);draw_set_alpha(1);return;
        case "vidrio":
            // Lucernario: vidrio sobre el atrio; abajo, a oscuras, brilla el monumento.
            tlc_visual_rect(_x,_y,_w,_h,10,13,16);
            draw_set_alpha(0.25);tlc_visual_rect(_x+_w/2-30,_y+_h/2-10,60,20,160,40,40);draw_set_alpha(1);
            draw_set_color(make_color_rgb(70,90,100));
            for(var _i=0;_i<=_w;_i+=48)draw_line(_x+_i,_y,_x+_i,_y+_h);
            draw_rectangle(_x,_y,_x+_w,_y+_h,true);
            draw_set_alpha(0.12);tlc_visual_rect(_x+4,_y+3,_w-8,4,200,220,230);draw_set_alpha(1);return;
        case "atrio":
            // Vacío del atrio con barandilla: el monumento y sus tres ranuras, tres pisos más abajo.
            tlc_visual_rect(_x,_y,_w,_h,8,10,12);
            var _cx=_x+_w/2,_cy=_y+_h/2;
            tlc_visual_rect(_cx-40,_cy-24,80,48,22,24,26);tlc_visual_rect(_cx-10,_cy-14,20,28,60,62,60);
            for(var _i=0;_i<3;_i++){draw_set_alpha(0.5+0.3*sin(current_time/400+_i));tlc_visual_rect(_cx-8+_i*6,_cy+6,4,4,190,40,40);}
            draw_set_alpha(1);
            tlc_visual_rect(_x-2,_y-2,_w+4,3,140,120,90);tlc_visual_rect(_x-2,_y+_h-1,_w+4,3,140,120,90);
            tlc_visual_rect(_x-2,_y,3,_h,140,120,90);tlc_visual_rect(_x+_w-1,_y,3,_h,140,120,90);return;
        case "charco":
            draw_set_alpha(0.35);tlc_visual_rect(_x,_y,_w,_h,60,90,110);draw_set_alpha(0.2);
            tlc_visual_rect(_x+8,_y+6,_w-24,3,180,200,210);draw_set_alpha(1);return;
        case "crac":
            tlc_visual_rect(_x,_y,_w,_h,150,156,154);
            for(var _i=0;_i<floor(_h/24);_i++){draw_set_color(make_color_rgb(60,66,70));draw_circle(_x+_w/2,_y+12+_i*24,min(_w,24)/2-3,false);}
            return;
        case "barricada":
            // v1.1: barricada (tools/mapas/barricadas.py): mesas volcadas, tablones cruzados clavados y cinta de
            // precaucion. Va por tramos de 32 px para que las largas no se estiren.
            draw_set_alpha(0.35);tlc_visual_rect(_x+2,_y+_h-5,_w,6,0,0,0);draw_set_alpha(1);
            tlc_visual_rect(_x,_y+1,_w,_h-2,62,44,30);
            for(var _i=0;_i<_w;_i+=10)tlc_visual_rect(_x+_i+1,_y+3,8,_h-7,92+((_i*7) mod 3)*8,66,42);
            draw_set_color(make_color_rgb(140,100,60));
            for(var _sx=0;_sx<_w;_sx+=32)for(var _sy=0;_sy<_h;_sy+=32) {
                var _ex=min(_w,_sx+32),_ey=min(_h,_sy+32);
                draw_line_width(_x+_sx+1,_y+_sy+2,_x+_ex-2,_y+_ey-3,3);draw_line_width(_x+_sx+1,_y+_ey-3,_x+_ex-2,_y+_sy+2,3);
                tlc_visual_rect(_x+(_sx+_ex)/2-1,_y+(_sy+_ey)/2-1,2,2,200,190,170);
            }
            if(_w>=_h) {
                tlc_visual_rect(_x,_y+4,_w,3,220,186,40);
                for(var _i=0;_i<_w;_i+=8)tlc_visual_rect(_x+_i,_y+4,3,3,20,20,20);
            } else {
                tlc_visual_rect(_x+4,_y,3,_h,220,186,40);
                for(var _i=0;_i<_h;_i+=8)tlc_visual_rect(_x+4,_y+_i,3,3,20,20,20);
            }
            return;
        case "barricada_hormigon":
            // v1.1 (parqueadero): barreras de hormigon tipo new jersey, con franjas amarillas y negras.
            draw_set_alpha(0.35);tlc_visual_rect(_x+2,_y+_h-4,_w,5,0,0,0);draw_set_alpha(1);
            for(var _i=0;_i<_w;_i+=32) {
                var _bw=min(30,_w-_i);
                tlc_visual_rect(_x+_i,_y,_bw,_h,128,128,124);tlc_visual_rect(_x+_i+2,_y+2,_bw-4,_h-6,156,156,150);
                for(var _k=4;_k<_bw-4;_k+=8)tlc_visual_rect(_x+_i+_k,_y+_h/2-2,4,4,210,170,30);
            }
            return;
        case "malla":
            // v1.1 (Piso 2): malla de la jaula de racks: se ve a traves (poste, travesanos y rombos).
            draw_set_alpha(0.75);draw_set_color(make_color_rgb(130,140,150));
            for(var _i=0;_i<=_w;_i+=4)draw_line(_x+_i,_y,_x+_i,_y+_h);
            for(var _i=0;_i<=_h;_i+=4)draw_line(_x,_y+_i,_x+_w,_y+_i);
            draw_set_alpha(1);tlc_visual_rect(_x,_y,_w,2,170,176,180);tlc_visual_rect(_x,_y+_h-2,_w,2,90,96,100);return;
        case "barandilla":
            tlc_visual_rect(_x,_y,_w,4,120,126,124);tlc_visual_rect(_x,_y+4,_w,3,30,34,36);
            for(var _i=4;_i<_w;_i+=12)tlc_visual_rect(_x+_i,_y,2,8,90,96,94);
            draw_set_alpha(0.35);tlc_visual_rect(_x,_y+8,_w,_h-8,200,90,40);draw_set_alpha(1);return;
        case "pantalla":
            tlc_visual_rect(_x,_y,_w,6,20,24,28);tlc_visual_rect(_x+3,_y+1,_w-6,4,80,120,140);return;
        case "ventanal":
            // Ventanal: la ciudad a oscuras bajo la lluvia, con algun edificio aun encendido.
            tlc_visual_rect(_x,_y,_w,_h,12,16,24);
            for(var _i=0;_i<_w;_i+=22) {
                var _bh=6+((_i*7) mod 9);tlc_visual_rect(_x+_i,_y+_h-_bh,18,_bh,22,26,34);
                if(((_i div 22) mod 3)==1)tlc_visual_rect(_x+_i+6,_y+_h-_bh+2,2,2,200,170,90);
            }
            draw_set_color(make_color_rgb(90,110,140));draw_set_alpha(0.5);
            for(var _i=0;_i<_w;_i+=9){var _ry=(current_time div 30+_i*5) mod _h;draw_line(_x+_i,_y+_ry,_x+_i-1,_y+_ry+3);}
            draw_set_alpha(1);
            for(var _i=0;_i<=_w;_i+=64)tlc_visual_rect(_x+_i,_y,2,_h,60,66,70);
            tlc_visual_rect(_x,_y+_h-2,_w,2,70,74,78);return;
        case "escritorio":
            // Escritorio ejecutivo: tablero de nogal, monitor, lampara verde y papeles revueltos.
            tlc_visual_rect(_x,_y,_w,_h,58,36,24);tlc_visual_rect(_x+2,_y+2,_w-4,_h-6,92,58,36);
            tlc_visual_rect(_x,_y+_h-4,_w,4,40,24,16);
            tlc_visual_rect(_x+_w/2-14,_y+5,28,16,22,26,30);tlc_visual_rect(_x+_w/2-12,_y+7,24,11,40,90,110);
            tlc_visual_rect(_x+12,_y+6,8,6,40,110,60);tlc_visual_rect(_x+14,_y+12,4,6,180,160,90);
            tlc_visual_rect(_x+_w-34,_y+10,12,9,210,205,190);tlc_visual_rect(_x+_w-26,_y+16,14,8,190,186,170);
            draw_set_alpha(0.7);tlc_visual_rect(_x+_w-40,_y+22,10,6,120,20,20);draw_set_alpha(1);return;
        case "sillon":
            tlc_visual_rect(_x+4,_y,_w-8,_h-6,40,22,20);tlc_visual_rect(_x,_y+8,_w,_h-12,58,30,26);
            tlc_visual_rect(_x+8,_y+4,_w-16,_h-14,74,40,34);return;
        case "retrato":
            // Retrato del director, rasgado en diagonal.
            tlc_visual_rect(_x-2,_y,_w+4,_h,120,96,50);tlc_visual_rect(_x,_y+4,_w,_h-8,40,34,30);
            tlc_visual_rect(_x+3,_y+16,_w-6,14,170,140,120);tlc_visual_rect(_x+2,_y+30,_w-4,_h-38,50,50,70);
            draw_set_color(make_color_rgb(10,8,8));draw_line(_x,_y+8,_x+_w,_y+_h-10);return;
        case "alfombra":
            tlc_visual_rect(_x,_y,_w,_h,86,24,26);
            draw_set_color(make_color_rgb(150,110,60));draw_rectangle(_x+4,_y+4,_x+_w-5,_y+_h-5,true);
            draw_rectangle(_x+10,_y+10,_x+_w-11,_y+_h-11,true);
            draw_set_alpha(0.6);tlc_visual_rect(_x+_w/2-20,_y+_h/2-10,30,18,60,10,12);draw_set_alpha(1);return;
        case "maqueta":
            // Maqueta de la torre de LabGit en su vitrina; el atrio del monumento brilla en rojo.
            tlc_visual_rect(_x,_y,_w,_h,40,42,46);tlc_visual_rect(_x+6,_y+6,_w-12,_h-12,150,156,160);
            for(var _i=0;_i<5;_i++)tlc_visual_rect(_x+8,_y+8+_i*6,_w-16,2,90,96,100);
            draw_set_alpha(0.5+0.3*sin(current_time/400));tlc_visual_rect(_x+_w/2-2,_y+_h-12,4,4,200,40,40);draw_set_alpha(1);
            draw_set_alpha(0.18);tlc_visual_rect(_x,_y,_w,6,220,230,240);draw_set_alpha(1);return;
        case "cristales":
            draw_set_color(make_color_rgb(170,190,200));
            for(var _i=0;_i<14;_i++){var _px=_x+((_i*37) mod _w),_py=_y+((_i*23) mod _h);draw_triangle(_px,_py,_px+3,_py+1,_px+1,_py+3,false);}
            return;
        case "puerta_doble":
            // 0.77: puerta doble de nogal (vertical) del despacho del director, con tiradores de laton.
            tlc_visual_rect(_x,_y,_w,_h,96,64,40);tlc_visual_rect(_x+2,_y+2,_w-4,_h/2-3,120,82,52);
            tlc_visual_rect(_x+2,_y+_h/2+1,_w-4,_h/2-3,120,82,52);
            tlc_visual_rect(_x+_w-5,_y+_h/2-6,2,4,200,170,90);tlc_visual_rect(_x+_w-5,_y+_h/2+2,2,4,200,170,90);return;
        case "ascensor_privado":
            tlc_visual_rect(_x,_y,_w,_h,60,52,40);tlc_visual_rect(_x+8,_y+2,_w-16,_h-2,170,140,80);
            tlc_visual_rect(_x+_w/2-1,_y+2,2,_h-2,90,70,40);
            tlc_visual_rect(_x+_w-6,_y+4,3,6,30,30,30);tlc_visual_rect(_x+_w-5,_y+5,1,2,200,60,50);return;
        case "auto_alan":
            // El auto de Alan: sedan gris con el maletero abierto y las luces de emergencia.
            tlc_visual_rect(_x+1,_y+1,_w-2,_h-2,96,102,110);tlc_visual_rect(_x+5,_y+8,_w-10,12,30,40,50);
            tlc_visual_rect(_x+5,_y+_h-16,_w-10,8,30,40,50);
            tlc_visual_rect(_x+4,_y+1,8,3,230,230,200);tlc_visual_rect(_x+_w-12,_y+1,8,3,230,230,200);
            var _on=((current_time div 450) mod 2)==0;
            tlc_visual_rect(_x+2,_y+_h-4,6,3,_on?255:90,_on?150:60,_on?30:20);
            tlc_visual_rect(_x+_w-8,_y+_h-4,6,3,_on?255:90,_on?150:60,_on?30:20);return;
        case "bidon_fuego":
            tlc_visual_rect(_x+2,_y+2,_w-4,_h-2,70,60,50);tlc_visual_rect(_x+2,_y+6,_w-4,2,40,34,30);
            for(var _i=0;_i<3;_i++) {
                var _fh=6+((current_time div 70+_i*5) mod 6);
                tlc_visual_rect(_x+4+_i*3,_y+2-_fh,3,_fh,255,120+_i*40,30);
            }
            return;
        case "baliza":
            tlc_visual_rect(_x+4,_y+2,8,6,40,40,44);
            var _b=max(0,sin(current_time/(is_undefined(tlc_jefe_activo())?200:120)));
            tlc_visual_rect(_x+5,_y,6,4,120+135*_b,20,20);return;
        case "rastro":
            draw_set_alpha(0.75);
            for(var _i=0;_i<_w;_i+=10)tlc_visual_rect(_x+_i,_y+4+((_i*13) mod 7),6+((_i*3) mod 5),3,110,14,16);
            draw_set_alpha(1);return;
        case "cinta":
            for(var _i=0;_i<_w;_i+=12){tlc_visual_rect(_x+_i,_y+6,6,3,220,190,40);tlc_visual_rect(_x+_i+6,_y+6,6,3,30,30,30);}
            return;
        case "escalera":
            for(var _i=0;_i<_h/16;_i++)tlc_visual_rect(_x,_y+_i*16,_w,14,74+_i*4,76+_i*4,72+_i*4);
            tlc_visual_rect(_x-4,_y,3,_h,150,140,100);tlc_visual_rect(_x+_w+1,_y,3,_h,150,140,100);
            return;
    }
    tlc_visual_mueble([_x,_y,_w,_h,_t=="mostrador"?"mesa":_t]);
}
/// Decoracion de la sala (tools/mapas/decoracion.py): [x, y, fotograma, angulo, escala, capa, secreto].
/// Capa 0: en el suelo, bajo los muebles. Capa 1: objetos, encima. Lo de una sala secreta, solo al descubrirla.
function tlc_mapa_deco(_d,_capa,_vx,_vy,_vw,_vh) {
    for(var _i=0;_i<array_length(_d.deco);_i++) {
        var _e=_d.deco[_i];
        if(_e[5]!=_capa || !tlc_mapa_ve(_e[0]-24,_e[1]-24,48,48,_vx,_vy,_vw,_vh))continue;
        if(_e[6]!="" && !tlc_llave(_e[6]))continue;
        draw_sprite_ext(spr_tlc_deco,_e[2],_e[0],_e[1],_e[4],_e[4],_e[3],c_white,_capa==0?0.92:1);
    }
}
/// Decorado determinista por zona: sangre, papeles y algún cadáver. Nunca bloquea.
function tlc_mapa_decorado(_d,_vx,_vy,_vw,_vh) {
    var _sprs=[spr_f2_sangre_charco,spr_f2_sangre_gotas,spr_f2_sangre_rastro,spr_f2_sangre_mano];
    for(var _i=0;_i<array_length(_d.zonas);_i++) {
        var _z=_d.zonas[_i];
        if(_d.segura || !tlc_mapa_ve(_z[0],_z[1],_z[2],_z[3],_vx,_vy,_vw,_vh))continue;
        if(_z[7]!="" && !tlc_llave(_z[7]))continue;
        var _n=1+floor(_z[2]*_z[3]/60000);
        for(var _k=0;_k<_n;_k++) {
            var _x=_z[0]+16+((_i*83+_k*137) mod max(1,_z[2]-32)),_y=_z[1]+16+((_i*29+_k*61) mod max(1,_z[3]-32));
            if(collision_point(_x,_y,obj_pared,false,true)!=noone)continue;
            var _sz=0.45+((_i+_k) mod 4)*0.15;
            if(_k==0 && (_i mod 5)==2)draw_sprite_ext(spr_f2_cadaver,0,_x,_y,0.6,0.6,0,c_white,0.9);
            draw_sprite_ext(_sprs[(_i+_k) mod 4],0,_x,_y,_sz,_sz,(_i*37+_k*53) mod 360,c_white,0.7);
            tlc_visual_rect(_x+18,_y-9,7,4,109,113,103);tlc_visual_rect(_x+27,_y-4,5,3,121,120,106);
        }
    }
}

// ---------------------------------------------------------------------------
// Plano del diario (M): planta dibujada con estados de sala
// ---------------------------------------------------------------------------
/// Módulos que faltan para activar el Primer Compilador (texto vacío si están los tres).
function tlc_monumento_faltan() {
    var _n=["modulo_red","modulo_datos","modulo_logica"],_t=["RED (Piso 3)","DATOS (Piso 2)","LOGICA (Piso 1)"],_s="";
    for(var _i=0;_i<3;_i++)if(!tlc_llave(_n[_i]))_s+=(_s==""?"":", ")+_t[_i];
    return _s;
}
/// Fluorescente dañado: casi siempre encendido, con ráfagas de parpadeo y algún tramo a oscuras.
/// Devuelve cuánta luz aporta la zona ahora mismo (0 = apagada). Cada zona tiene su propio ritmo.
function tlc_luz_rota(_semilla) {
    var _seg=current_time div 1800,_h=((_seg+_semilla*17)*7919+_semilla*131) mod 23;
    if(_h==0)return 0;
    if(_h<=4) {
        var _f=((current_time div 55)*31+_semilla*7) mod 7;
        return _f<3?0:(_f<5?0.25:0.6);
    }
    return 0.6;
}
/// v1.1 (fase 4): paleta del piso (tools/mapas/*.py, 'tinte'); multiplica todo el escenario en obj_tlc_luz.
function tlc_mapa_tinte() {
    var _d=global.mapa_actual;
    if(!tlc_mapa_activo() || !variable_struct_exists(_d,"tinte"))return make_color_rgb(196,228,214);
    return make_color_rgb(_d.tinte[0],_d.tinte[1],_d.tinte[2]);
}
/// v1.1 (como la v2): circulo de luz suave con el degradado spr_luz (radio 64 px a escala 1, origen al centro).
function tlc_luz_suave(_x,_y,_rx,_ry,_col,_alfa) {
    draw_sprite_ext(spr_luz,0,_x,_y,_rx/64,_ry/64,0,_col,_alfa);
}
/// Las fuentes con bateria o fuego propio no se apagan en los apagones (tlc_miedo_luz).
function tlc_luz_con_bateria(_tipo) {
    return _tipo=="relampago" || _tipo=="emergencia" || _tipo=="fuego" || _tipo=="piloto" || _tipo=="led";
}
/// Dentro de la superficie de oscuridad (blend de resta): ilumina las zonas con fluorescentes.
function tlc_mapa_luces(_cx,_cy,_sx,_sy) {
    if(!tlc_mapa_activo())return;
    var _d=global.mapa_actual;
    gpu_set_texfilter(true);
    if(variable_struct_exists(_d,"luces"))for(var _i=0;_i<array_length(_d.luces);_i++) {
        var _l=_d.luces[_i],_a=tlc_luz_fuente(_l[3],_i);
        if(!tlc_luz_con_bateria(_l[3]))_a*=tlc_miedo_luz();   // 0.84: apagon
        if(_a<=0)continue;
        var _lx=(_l[0]-_cx)*_sx,_ly=(_l[1]-_cy)*_sy;
        if(_l[3]=="relampago") {
            // El relampago entra por todo el ventanal: una franja ancha bajo la ventana.
            draw_set_alpha(_a*0.7);draw_rectangle(_lx-_l[2]*_sx,_ly-8*_sy,_lx+_l[2]*_sx,_ly+_l[2]*0.7*_sy,false);continue;
        }
        // v1.1: halo con degradado suave (antes, cuatro elipses con escalones).
        // Los pilotos abren poco la oscuridad: su luz es sobre todo el tinte rojo (tlc_mapa_resplandor).
        draw_set_alpha(1);tlc_luz_suave(_lx,_ly,_l[2]*_sx,_l[2]*_sy,c_white,min(1,_a*(_l[3]=="piloto"?0.6:1.1)));
    }
    gpu_set_texfilter(false);
    if(!variable_struct_exists(_d,"parpadeo")){draw_set_alpha(1);return;}
    for(var _i=0;_i<array_length(_d.parpadeo);_i++) {
        if(tlc_jefe_apagon(_d.parpadeo[_i]))continue;
        for(var _j=0;_j<array_length(_d.zonas);_j++) {
            var _z=_d.zonas[_j];
            if(_z[4]!=_d.parpadeo[_i])continue;
            var _a=tlc_luz_rota(_j)*tlc_miedo_luz();   // 0.84: apagon
            if(_a>0) {
                draw_set_alpha(_a);draw_set_color(c_white);
                draw_rectangle((_z[0]-_cx)*_sx,(_z[1]-_cy)*_sy,(_z[0]+_z[2]-_cx)*_sx,(_z[1]+_z[3]-_cy)*_sy,false);
            }
        }
    }
    draw_set_alpha(1);
}
/// Intensidad (0-1) de una fuente de luz fija segun su tipo. _i desfasa las fuentes iguales.
function tlc_luz_fuente(_tipo,_i) {
    var _t=current_time,_jefe=!is_undefined(tlc_jefe_activo());
    switch(_tipo) {
        case "calida":return 0.8;
        case "faro":return 0.9;
        case "pantalla":return 0.45+0.08*(((_t div 90)+_i*7) mod 3);
        case "fuego":return 0.55+0.18*sin(_t/90+_i)+0.1*sin(_t/37+_i*3);
        case "baliza":return (_jefe?0.4:0.2)+(_jefe?0.55:0.4)*max(0,sin(_t/(_jefe?120:200)+_i));
        case "intermitente":return (((_t div 450)+_i) mod 2)==0?0.55:0;
        case "relampago":
            // v1.1: los ventanales se encienden con el relampago de la tormenta (scr_tlc_lluvia).
            if(variable_global_exists("lluvia") && room!=rm_direccion)return global.lluvia.flash*0.95;
            // Destellos breves e irregulares; durante el combate con el director, mas seguidos.
            var _h=(((_t div 110)*7919)+_i*131) mod (_jefe?41:113);
            return _h==0?0.95:(_h==1?0.45:0);
        case "emergencia":return _jefe?0.35+0.25*sin(_t/260):0;
        // v1.1: piloto rojo de emergencia, tenue y con un latido lento; cada uno a su ritmo.
        case "piloto":return 0.32+0.12*sin(_t/700+_i*1.7);
        // v1.1: aplique de pared sin corriente (apagon): casi siempre apagado; cada pocos segundos chisporrotea
        // un instante, cada uno a su ritmo.
        // v1.1 (Piso 2): LED de los racks con energia de respaldo: tenues y titilando, cada rack a su ritmo.
        case "led":return 0.22+0.1*(((_t div 140)+_i*5) mod 3)+0.05*sin(_t/90+_i);
        // v1.1 (Piso 1): luz con sensor de presencia: se enciende cuando Alan se mueve cerca (tlc_sensor_step).
        case "sensor":return 0.9*tlc_sensor_nivel(_i);
        case "aplique":
            var _per=5000+((_i*977) mod 6000),_f=(_t+_i*1733) mod _per;
            if(_f>420)return 0;
            var _k=((_f div 60)*31+_i*7) mod 5;
            return _k<2?0:(_k==4?0.75:0.45);
    }
    return 0;
}
function tlc_luz_color(_tipo) {
    switch(_tipo) {
        case "calida":return make_color_rgb(255,186,110);
        case "faro":return make_color_rgb(200,200,170);
        case "pantalla":return make_color_rgb(80,160,215);
        case "fuego":return make_color_rgb(255,110,35);
        case "baliza":return make_color_rgb(235,30,25);
        case "intermitente":return make_color_rgb(255,150,30);
        case "relampago":return make_color_rgb(150,170,255);
        case "emergencia":return make_color_rgb(210,15,15);
        case "piloto":return make_color_rgb(225,28,22);
        case "aplique":return make_color_rgb(255,200,130);
        case "led":return make_color_rgb(70,150,255);
        case "sensor":return make_color_rgb(225,232,245);
    }
    return c_white;
}
/// Sobre la oscuridad ya dibujada (Draw GUI): tinte de color aditivo de cada fuente y pulso rojo del jefe.
function tlc_mapa_resplandor(_cx,_cy,_sx,_sy) {
    if(!tlc_mapa_activo() || !variable_struct_exists(global.mapa_actual,"luces"))return;
    var _d=global.mapa_actual;
    gpu_set_blendmode(bm_add);gpu_set_texfilter(true);
    for(var _i=0;_i<array_length(_d.luces);_i++) {
        var _l=_d.luces[_i],_a=tlc_luz_fuente(_l[3],_i);
        if(!tlc_luz_con_bateria(_l[3]))_a*=tlc_miedo_luz();   // v1.1: en el apagon tampoco queda el color
        if(_a<=0 || _l[3]=="relampago")continue;
        // v1.1: resplandor con el degradado suave; los pilotos y la emergencia tiñen de rojo su tramo de pasillo.
        var _k=_l[3]=="piloto"?1:(_l[3]=="emergencia"?0.55:0.36);
        tlc_luz_suave((_l[0]-_cx)*_sx,(_l[1]-_cy)*_sy,_l[2]*0.85*_sx,_l[2]*0.85*_sy,tlc_luz_color(_l[3]),_a*_k);
    }
    gpu_set_texfilter(false);draw_set_alpha(1);
    var _j=tlc_jefe_activo();
    if(!is_undefined(_j)) {
        var _p=0.5+0.5*sin(current_time/260);
        draw_set_color(make_color_rgb(34*_p,0,0));draw_rectangle(0,0,display_get_gui_width(),display_get_gui_height(),false);
    }
    gpu_set_blendmode(bm_normal);draw_set_color(c_white);draw_set_alpha(1);
}
/// Durante el combate con Leo se apagan los fluorescentes del parqueadero B: solo quedan fuego, faros y baliza.
function tlc_jefe_apagon(_zona) {
    return _zona=="PKN" && room==rm_sotano && !is_undefined(tlc_jefe_activo());   // v1.1: Leo espera en el carril norte
}
function tlc_mapa_es_numero(_s) {
    return string_length(_s)>0 && string_length(string_digits(_s))==string_length(_s);
}
function tlc_mapa_plano_draw() {
    var _d=global.mapa_actual,_nombre=room_get_name(room),_mx=-1,_my=-1;
    var _a=instance_find(obj_alan,0);
    if(instance_exists(_a)){_mx=_a.x;_my=_a.y;}
    if(_d.padre!="") {_nombre=_d.padre;_mx=_d.mx;_my=_d.my;_d=tlc_mapa_get(_d.padre);}
    var _s=min(560/_d.w,180/_d.h),_ox=40+(560-_d.w*_s)/2,_oy=92;
    draw_set_halign(fa_left);draw_set_valign(fa_top);draw_set_color(c_white);
    draw_text(40,66,"PLANO "+_d.nombre+"   |   MOMO "+string(tlc_momo_total())+"/20   |   SECRETOS "+string(tlc_mapa_secretos_total())+"/"+string(tlc_mapa_secretos_max()));
    tlc_visual_rect(_ox-3,_oy-3,_d.w*_s+6,_d.h*_s+6,16,24,26);
    var _aqui=undefined;
    for(var _i=0;_i<array_length(_d.zonas);_i++) {
        var _z=_d.zonas[_i];
        if(_z[7]!="" && !tlc_llave(_z[7]))continue;
        var _visto=variable_struct_exists(global.zonas_vistas,_nombre+":"+_z[4]);
        var _r=40,_g=48,_b=52;
        if(_visto) {
            if(tlc_mapa_zona_pendiente(_d,_z)){_r=150;_g=58;_b=52;} else {_r=52;_g=88;_b=140;}
        }
        if(_z[6]=="pasillo"){_r=_visto?92:56;_g=_visto?98:62;_b=_visto?96:64;}
        tlc_visual_rect(_ox+_z[0]*_s,_oy+_z[1]*_s,max(1,_z[2]*_s),max(1,_z[3]*_s),_r,_g,_b);
        draw_set_color(make_color_rgb(20,26,28));draw_rectangle(_ox+_z[0]*_s,_oy+_z[1]*_s,_ox+(_z[0]+_z[2])*_s,_oy+(_z[1]+_z[3])*_s,true);
        if(_z[6]!="pasillo" && _z[2]*_s>22 && tlc_mapa_es_numero(_z[4]))
            tlc_visual_rotulo(_ox+_z[0]*_s+2,_oy+_z[1]*_s+2,_z[4],c_white);
        if(_mx>=_z[0] && _mx<_z[0]+_z[2] && _my>=_z[1] && _my<_z[1]+_z[3])_aqui=_z;
    }
    for(var _i=0;_i<array_length(_d.bloques);_i++) {
        var _b=_d.bloques[_i];
        tlc_visual_rect(_ox+_b[0]*_s,_oy+_b[1]*_s,_b[2]*_s,_b[3]*_s,_b[6]=="sala_segura"?40:70,_b[6]=="sala_segura"?120:70,_b[6]=="sala_segura"?90:70);
    }
    if(_mx>=0 && (current_time div 300) mod 2==0) {
        draw_set_color(c_lime);draw_circle(_ox+_mx*_s,_oy+_my*_s,3,false);
    }
    draw_set_color(c_white);
    var _txt=is_undefined(_aqui)?"":"Estas en: "+(tlc_mapa_es_numero(_aqui[4])?_aqui[4]+" - ":"")+_aqui[5];
    if(room_get_name(room)!=_nombre)_txt="Estas en la sala segura (marca verde)";
    draw_text(40,_oy+_d.h*_s+8,_txt);
    draw_set_color(c_yellow);draw_text(40,_oy+_d.h*_s+28,tlc_objetivo().titulo);
    draw_set_color(c_gray);draw_text(40,328,"Rojo: quedan objetos | Azul: vacia | Gris: sin explorar | M/ESC: cerrar");
    draw_set_color(c_white);
}

// ---------------------------------------------------------------------------
// Baúl de suministros compartido entre salas seguras
// ---------------------------------------------------------------------------
function tlc_baul_add(_item,_n) {
    for(var _i=0;_i<24;_i++){var _s=global.baul[_i];if(!is_undefined(_s) && _s.item==_item && _s.n+_n<=99){_s.n+=_n;return true;}}
    for(var _i=0;_i<24;_i++)if(is_undefined(global.baul[_i])){global.baul[_i]={item:_item,n:_n};return true;}
    return false;
}
function tlc_baul_input() {
    if(keyboard_check_pressed(vk_left) || keyboard_check_pressed(vk_right)){global.baul_lado=1-global.baul_lado;global.baul_cursor=0;}
    var _max=global.baul_lado==0?12:24;
    if(keyboard_check_pressed(vk_up))global.baul_cursor=(global.baul_cursor+_max-1) mod _max;
    if(keyboard_check_pressed(vk_down))global.baul_cursor=(global.baul_cursor+1) mod _max;
    // Ratón (v1.1): tres columnas de 12 filas (x = 40 + col * 190, y = 104 + i * 14), como tlc_baul_draw.
    // Pasar por encima elige; clic en la casilla ya elegida la mueve (como ENTER).
    var _mover_raton=false;
    for(var _col=0;_col<3;_col++) {
        var _f=tlc_raton_fila(36+_col*190,103,220+_col*190,14,13,12);
        if(_f<0)continue;
        var _lado=_col==0?0:1,_idx=_col==2?_f+12:_f;
        if(tlc_raton_clic()){_mover_raton=(global.baul_lado==_lado && global.baul_cursor==_idx);global.baul_lado=_lado;global.baul_cursor=_idx;}
        else if(tlc_raton_movido()){global.baul_lado=_lado;global.baul_cursor=_idx;}
    }
    if(!keyboard_check_pressed(vk_enter) && !_mover_raton)return;
    if(global.baul_lado==0) {
        var _s=global.super.inv[global.baul_cursor];
        if(is_undefined(_s)){tlc_aviso("Casilla vacia.");return;}
        if(tlc_baul_add(_s.item,_s.n)){global.super.inv[global.baul_cursor]=undefined;tlc_aviso("Guardado en el baul: "+tlc_item_nombre(_s.item)+" x"+string(_s.n));}
        else tlc_aviso("El baul esta lleno.");
    } else {
        var _b=global.baul[global.baul_cursor];
        if(is_undefined(_b)){tlc_aviso("Casilla vacia.");return;}
        var _mover=min(_b.n,tlc_inv_capacidad(_b.item));
        if(_mover<=0){tlc_aviso("No cabe en la mochila.");return;}
        tlc_inv_add(_b.item,_mover);_b.n-=_mover;
        if(_b.n<=0)global.baul[global.baul_cursor]=undefined;
        tlc_aviso("A la mochila: "+tlc_item_nombre(_b.item)+" x"+string(_mover));
    }
}
function tlc_baul_draw() {
    draw_set_halign(fa_left);draw_set_valign(fa_top);
    draw_set_color(c_white);draw_text(40,64,"BAUL DE SUMINISTROS (compartido entre salas seguras)");
    for(var _col=0;_col<3;_col++) {
        var _x=40+_col*190,_lado=_col==0?0:1;
        draw_set_color(global.baul_lado==_lado?c_lime:c_gray);
        draw_text(_x,86,_col==0?"MOCHILA":(_col==1?"BAUL 1-12":"BAUL 13-24"));
        for(var _i=0;_i<12;_i++) {
            var _idx=_col==2?_i+12:_i,_s=_col==0?global.super.inv[_i]:global.baul[_idx];
            var _sel=global.baul_lado==_lado && global.baul_cursor==_idx;
            draw_set_color(_sel?c_lime:(is_undefined(_s)?make_color_rgb(70,80,80):c_white));
            draw_text(_x,104+_i*14,(_sel?"> ":"  ")+(is_undefined(_s)?"---":tlc_item_nombre(_s.item)+" x"+string(_s.n)));
        }
    }
    draw_set_color(c_gray);draw_text(40,276,"Izq/Der: mochila o baul | Arriba/Abajo o raton: elegir | ENTER o clic otra vez: mover");
    draw_text(40,294,"ESC o clic derecho: cerrar");
    draw_set_color(c_white);
}
/// v1.1: la puerta de esta zona se hackea con presion (lista "presion" del mapa).
function tlc_mapa_presion(_d,_zona) {
    if(!variable_struct_exists(_d,"presion"))return false;
    for(var _i=0;_i<array_length(_d.presion);_i++)if(_d.presion[_i]==_zona)return true;
    return false;
}
