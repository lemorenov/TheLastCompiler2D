// Deterministic native drawing: no randomness, collision changes or extra textures.
function tlc_visual_rect(_x,_y,_w,_h,_r,_g,_b) {
    draw_set_color(make_color_rgb(_r,_g,_b));draw_rectangle(_x,_y,_x+_w-1,_y+_h-1,false);
}
function tlc_visual_rotulo(_x,_y,_texto,_color) {
    draw_set_color(_color);draw_text_transformed(_x,_y,_texto,0.6,0.6,0);
}
function tlc_visual_mueble(_m) {
    var _x=_m[0],_y=_m[1],_w=_m[2],_h=_m[3],_tipo=_m[4];
    var _sp=-1;
    if(_tipo=="mesa" || _tipo=="mostrador")_sp=spr_f2_mueble_mesa;
    if(_tipo=="archivo")_sp=spr_f2_mueble_archivo;
    if(_tipo=="servidor")_sp=spr_f2_mueble_servidor;
    if(_tipo=="banco" || _tipo=="consola")_sp=spr_f2_mueble_banco;
    if(_tipo=="comedor")_sp=spr_f2_comedor;
    if(_tipo=="cocina")_sp=spr_f2_cocina;
    if(_tipo=="taquillas")_sp=spr_f2_taquillas;
    if(_tipo=="banco_vest")_sp=spr_f2_banco_vest;
    if(_tipo=="estante")_sp=spr_f2_estante;
    if(_tipo=="cajas")_sp=spr_f2_cajas;
    if(_tipo=="taller")_sp=spr_f2_taller;
    if(_tipo=="cctv")_sp=spr_f2_cctv;
    if(_tipo=="camilla")_sp=spr_f2_camilla;
    if(_tipo=="capsula")_sp=spr_f2_capsula;
    if(_tipo=="reunion")_sp=spr_f2_reunion;
    if(_tipo=="sofa")_sp=spr_f2_sofa;
    if(_tipo=="planta")_sp=spr_f2_planta;
    if(_tipo=="agua")_sp=spr_f2_agua;
    if(_tipo=="cadaver")_sp=spr_f2_cadaver;
    if(_tipo=="rejilla")_sp=spr_f2_rejilla;
    if(_sp>=0) {
        if((_tipo=="estante" || _tipo=="servidor" || _tipo=="archivo") && _h>_w*2) {
            for(var _off=0;_off<_h;_off+=32)draw_sprite_stretched_ext(_sp,0,_x,_y+_off,_w,min(32,_h-_off),c_white,1);
        } else draw_sprite_stretched_ext(_sp,0,_x,_y,_w,_h,c_white,1);
        return;
    }
    tlc_visual_rect(_x+3,_y+3,_w,_h,19,25,28);
    tlc_visual_rect(_x,_y,_w,_h,70,83,86);
    tlc_visual_rect(_x+1,_y+1,_w-2,2,121,133,128);
    tlc_visual_rect(_x,_y+_h-4,_w,4,35,46,50);
    if(_tipo=="mesa" || _tipo=="mostrador") {
        tlc_visual_rect(_x+2,_y+3,_w-4,_h-8,102,78,59);
        for(var _a=8;_a<_w-4;_a+=13)tlc_visual_rect(_x+_a,_y+4,1,_h-10,121,92,65);
        tlc_visual_rect(_x+_w-18,_y+4,11,6,184,187,167);
    } else if(_tipo=="servidor" || _tipo=="archivo") {
        for(var _a=4;_a<_w-8;_a+=16) {
            tlc_visual_rect(_x+_a,_y+5,12,_h-11,32,43,49);
            for(var _b=8;_b<_h-6;_b+=6) {
                tlc_visual_rect(_x+_a+2,_y+_b,8,1,100,116,120);
                if(_tipo=="servidor")tlc_visual_rect(_x+_a+9,_y+_b-1,1,2,96,198,153);
                else tlc_visual_rect(_x+_a+4,_y+_b-2,4,1,185,170,121);
            }
        }
    } else if(_tipo=="banco" || _tipo=="consola") {
        tlc_visual_rect(_x+3,_y+4,_w-6,_h-9,100,121,118);
        for(var _a=7;_a<_w-16;_a+=28) {
            tlc_visual_rect(_x+_a,_y+5,16,7,20,39,46);
            tlc_visual_rect(_x+_a+2,_y+6,12,3,75,142,145);
            if(_h>20)tlc_visual_rect(_x+_a+2,_y+16,13,3,38,59,61);
        }
    } else {
        tlc_visual_rect(_x+5,_y+5,_w-10,_h-12,91,96,92);
        for(var _a=2;_a<_w-5;_a+=12)tlc_visual_rect(_x+_a,_y+_h-9,6,4,183,153,70);
    }
}
/// v1.1: todas las salas son del mapa v2 (el dibujo de las 21 rooms antiguas se quito).
function tlc_visual_suelo() {
    tlc_mapa_draw();
}
function tlc_visual_pared(_x,_y) {
    tlc_visual_rect(_x,_y,16,16,43,58,62);
    tlc_visual_rect(_x,_y,16,3,88,103,103);
    tlc_visual_rect(_x,_y+13,16,3,24,34,39);
    draw_set_color(make_color_rgb(55,73,77));draw_line(_x+15,_y+3,_x+15,_y+12);
    draw_set_color(c_white);
}
function tlc_visual_item(_x,_y,_item) {
    tlc_visual_rect(_x-7,_y-1,15,2,22,30,32);
    if(_item=="cura" || _item=="botiquin") {
        tlc_visual_rect(_x-6,_y-10,13,10,175,178,157);
        tlc_visual_rect(_x-5,_y-9,11,7,218,217,187);
        tlc_visual_rect(_x-1,_y-8,3,6,164,65,59);tlc_visual_rect(_x-3,_y-6,7,2,164,65,59);
    } else if(_item=="bateria") {
        tlc_visual_rect(_x-3,_y-11,7,11,65,95,92);tlc_visual_rect(_x-1,_y-13,3,2,168,181,171);
        tlc_visual_rect(_x-2,_y-10,5,4,173,166,98);tlc_visual_rect(_x-1,_y-5,3,1,188,199,174);
    } else if(_item=="mapa") {
        tlc_visual_rect(_x-7,_y-11,15,11,184,192,166);
        draw_set_color(make_color_rgb(79,114,109));draw_line(_x-3,_y-10,_x-3,_y-2);draw_line(_x+2,_y-10,_x+2,_y-2);
        draw_line(_x-6,_y-6,_x+6,_y-6);
    } else if(_item=="kit_puenteo") {
        // Placa verde con dos pinzas de cocodrilo (cable rojo y negro).
        tlc_visual_rect(_x-6,_y-10,12,8,30,90,60);tlc_visual_rect(_x-4,_y-8,3,2,200,190,120);tlc_visual_rect(_x+1,_y-8,3,2,200,190,120);
        tlc_visual_rect(_x-5,_y-2,1,2,190,50,40);tlc_visual_rect(_x+4,_y-2,1,2,30,30,30);
        tlc_visual_rect(_x-6,_y,3,2,170,170,170);tlc_visual_rect(_x+3,_y,3,2,170,170,170);
    } else if(_item=="disco") {
        tlc_visual_rect(_x-6,_y-11,12,11,40,50,70);tlc_visual_rect(_x-4,_y-10,8,4,180,190,200);
        tlc_visual_rect(_x-1,_y-4,3,3,20,24,30);
    } else if(_item=="linterna" || _item=="linterna_plus") {
        tlc_visual_rect(_x-2,_y-9,5,9,99,116,119);tlc_visual_rect(_x-4,_y-12,9,4,153,177,171);
        tlc_visual_rect(_x-3,_y-12,7,1,217,219,168);
    } else if(_item=="credencial_leo") {
        tlc_visual_rect(_x-6,_y-12,12,12,190,196,200);tlc_visual_rect(_x-4,_y-10,5,5,170,140,120);
        tlc_visual_rect(_x+2,_y-9,3,1,40,120,110);tlc_visual_rect(_x+2,_y-6,3,1,60,60,60);
    } else if(_item=="llave_parqueadero" || _item=="llaves_auto") {
        draw_set_color(make_color_rgb(203,178,101));draw_circle(_x-3,_y-9,3,true);
        tlc_visual_rect(_x-1,_y-8,9,2,203,178,101);tlc_visual_rect(_x+4,_y-6,2,3,203,178,101);
    } else if(_item=="tarjeta_p3" || _item=="pase_recepcion") {
        tlc_visual_rect(_x-7,_y-10,15,10,161,194,185);tlc_visual_rect(_x-6,_y-8,13,2,44,88,105);
        tlc_visual_rect(_x-5,_y-4,4,2,204,211,183);
    } else if(_item=="libro_hackeos") {
        tlc_visual_rect(_x-6,_y-12,12,12,92,40,36);tlc_visual_rect(_x-5,_y-11,1,10,200,190,160);
        tlc_visual_rect(_x-2,_y-9,6,1,205,170,100);tlc_visual_rect(_x-2,_y-6,6,1,205,170,100);
    } else if(_item=="fusible_p2") {
        tlc_visual_rect(_x-3,_y-12,7,12,80,133,144);
        tlc_visual_rect(_x-4,_y-12,9,3,183,186,167);tlc_visual_rect(_x-4,_y-3,9,3,183,186,167);
        tlc_visual_rect(_x,_y-8,1,4,203,216,173);
    } else if(_item=="balas" || _item=="cartuchos" || _item=="balas_mp5" || _item=="balas_magnum" || _item=="balas_ak") {
        tlc_visual_rect(_x-7,_y-9,15,9,_item=="cartuchos"?125:81,77,55);
        for(var _i=0;_i<3;_i++){tlc_visual_rect(_x-5+_i*4,_y-7,2,5,197,170,100);tlc_visual_rect(_x-5+_i*4,_y-8,2,1,222,207,156);}
    } else {
        // Equipment silhouettes; no letters printed on generic boxes.
        if(_item=="cuchillo") {
            tlc_visual_rect(_x-7,_y-4,5,3,108,77,49);tlc_visual_rect(_x-2,_y-6,1,7,158,171,168);
            draw_set_color(make_color_rgb(184,204,201));draw_triangle(_x,_y-5,_x+10,_y-4,_x,_y-2,false);
        } else {
            var _long=_item=="pistola" || _item=="magnum"?12:20;
            tlc_visual_rect(_x-_long/2,_y-7,_long,4,136,156,156);
            tlc_visual_rect(_x-3,_y-3,4,5,80,71,60);
            if(_long>12){tlc_visual_rect(_x-10,_y-6,5,6,100,77,53);tlc_visual_rect(_x+1,_y-3,3,4,77,91,95);}
        }
    }
    draw_set_color(c_white);
}

function tlc_camara_centrar_sala_pequena() {
    var _cam=view_camera[0];
    var _vw=camera_get_view_width(_cam),_vh=camera_get_view_height(_cam);
    if(room_width>=_vw || room_height>=_vh) {
        // Sala grande: la cámara sigue a Alan. Hay que decirlo cada vez: GameMaker conserva el objetivo de la cámara
        // al cambiar de sala, y si la anterior era una sala segura centrada, se quedaría quieta.
        var _a=instance_find(obj_alan,0);
        if(instance_exists(_a) && view_get_visible(0)) {
            camera_set_view_target(_cam,_a);
            camera_set_view_border(_cam,floor(_vw/2),floor(_vh/2));
        }
        return false;
    }
    camera_set_view_target(_cam,noone);
    camera_set_view_pos(_cam,floor((room_width-_vw)/2),floor((room_height-_vh)/2));
    return true;
}
