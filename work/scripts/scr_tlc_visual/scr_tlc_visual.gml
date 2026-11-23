// Deterministic native drawing: no randomness, collision changes or extra textures.
function tlc_visual_rect(_x,_y,_w,_h,_r,_g,_b) {
    draw_set_color(make_color_rgb(_r,_g,_b));draw_rectangle(_x,_y,_x+_w-1,_y+_h-1,false);
}
function tlc_visual_rotulo(_x,_y,_texto,_color) {
    draw_set_color(_color);draw_text_transformed(_x,_y,_texto,0.6,0.6,0);
}
function tlc_visual_flecha(_x,_y,_dir) {
    draw_set_color(make_color_rgb(100,159,139));
    var _dx=lengthdir_x(14,_dir),_dy=lengthdir_y(14,_dir);
    draw_line(_x,_y,_x+_dx,_y+_dy);
    draw_line(_x+_dx,_y+_dy,_x+_dx+lengthdir_x(6,_dir+145),_y+_dy+lengthdir_y(6,_dir+145));
    draw_line(_x+_dx,_y+_dy,_x+_dx+lengthdir_x(6,_dir-145),_y+_dy+lengthdir_y(6,_dir-145));
}
function tlc_visual_muebles() {
 switch(room) {
case rm_cafeteria:return [[128, 96, 80, 32, "comedor"], [272, 96, 80, 32, "comedor"], [432, 64, 144, 32, "cocina"], [400, 224, 80, 32, "comedor"]];
case rm_vestuarios:return [[128, 64, 96, 32, "taquillas"], [320, 64, 96, 32, "taquillas"], [480, 64, 96, 32, "taquillas"], [176, 208, 128, 16, "banco_vest"], [416, 208, 128, 16, "banco_vest"]];
case rm_mantenimiento:return [[128, 64, 128, 32, "taller"], [432, 80, 112, 32, "cajas"], [176, 208, 96, 32, "taller"]];
case rm_almacen:return [[128, 80, 32, 160, "estante"], [256, 80, 32, 112, "estante"], [400, 112, 32, 144, "estante"], [528, 64, 32, 160, "estante"]];
case rm_hemeroteca:return [[128, 80, 128, 16, "estante"], [352, 80, 160, 16, "estante"], [224, 160, 128, 16, "estante"], [432, 240, 128, 16, "estante"]];
case rm_reuniones:return [[224, 128, 208, 64, "reunion"], [80, 64, 80, 32, "cctv"], [496, 208, 80, 32, "estante"]];
case rm_enfermeria:return [[128, 64, 64, 64, "camilla"], [304, 64, 64, 64, "camilla"], [480, 64, 64, 64, "camilla"], [192, 224, 128, 32, "banco"]];
case rm_cuarentena:return [[128, 80, 64, 64, "capsula"], [352, 80, 64, 64, "capsula"], [496, 208, 64, 64, "capsula"]];
case rm_pruebas:return [[128, 112, 96, 64, "capsula"], [352, 208, 96, 32, "consola"], [496, 64, 64, 96, "servidor"]];
case rm_vigilancia:return [[128, 64, 128, 32, "cctv"], [352, 64, 192, 32, "cctv"], [160, 208, 96, 32, "mesa"], [432, 208, 80, 32, "estante"]];

case rm_oficina_alan:return [[128, 64, 64, 32, "mesa"], [352, 64, 80, 32, "mesa"], [352, 224, 32, 48, "archivo"], [512, 176, 80, 32, "archivo"]];
case rm_security:return [[432, 160, 128, 16, "cctv"], [224, 64, 48, 32, "archivo"], [224, 224, 80, 32, "mesa"]];
case rm_pasillo:return [[64, 128, 96, 32, "mesa"], [272, 144, 64, 32, "archivo"], [464, 208, 80, 32, "archivo"]];
case rm_escaleras:return [[48, 192, 32, 32, "archivo"], [560, 128, 32, 32, "archivo"]];
case rm_infraestructura:return [[128, 128, 32, 96, "servidor"], [224, 144, 32, 64, "cctv"], [384, 112, 32, 112, "servidor"], [464, 112, 32, 112, "servidor"]];
case rm_datos:return [[96, 128, 96, 32, "mesa"], [128, 224, 64, 32, "mesa"], [384, 128, 144, 16, "estante"], [432, 208, 144, 16, "estante"]];
case rm_laboratorio:return [[112, 112, 64, 64, "banco"], [208, 192, 64, 32, "consola"], [384, 144, 64, 64, "banco"], [512, 160, 64, 32, "consola"]];
case rm_recepcion:return [[288, 128, 112, 16, "mostrador"], [240, 208, 48, 32, "mesa"], [368, 208, 48, 32, "mesa"], [512, 208, 80, 16, "archivo"]];
case rm_parqueadero:return [[240, 96, 64, 48, "pilar"], [400, 208, 64, 48, "pilar"], [208, 32, 80, 32, "taller"], [432, 32, 96, 32, "taller"]];
case rm_direccion:return [[240, 112, 96, 32, "reunion"], [400, 208, 64, 48, "archivo"], [144, 144, 48, 48, "reunion"], [528, 160, 64, 32, "archivo"]];
} return [];
}
function tlc_visual_es_mueble(_x,_y) {
    var _m=tlc_visual_muebles();
    for(var _i=0;_i<array_length(_m);_i++) {
        var _r=_m[_i];if(_x>=_r[0] && _x<_r[0]+_r[2] && _y>=_r[1] && _y<_r[1]+_r[3])return true;
    }
    return false;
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
function tlc_visual_suelo() {
    if(tlc_mapa_draw())return;
    draw_set_alpha(1);draw_set_halign(fa_left);draw_set_valign(fa_top);
    var _park=room==rm_parqueadero,_dir=room==rm_direccion;
    var _index=tlc_f2_room_index(room_get_name(room));
    var _clinical=room==rm_laboratorio || room==rm_enfermeria || room==rm_cuarentena || room==rm_pruebas;
    var _wood=_dir || room==rm_reuniones || room==rm_cafeteria;
    var _base=_park?27:(_clinical?52:38);
    // Staggered seams and restrained texture, stable across frames and saves.
    for(var _y=16;_y<336;_y+=32) {
        for(var _x=16;_x<624;_x+=32) {
            var _v=((floor(_x/32)*7+floor(_y/32)*11) mod 5);
            tlc_visual_rect(_x,_y,32,32,_base+_v,(_wood?35:_base+7)+_v,(_wood?31:_base+12)+_v);
            draw_set_color(_park?make_color_rgb(39,44,48):make_color_rgb(30,40,43));
            draw_line(_x,_y+31,_x+31,_y+31);
            if(!_park)draw_line(_x+31,_y,_x+31,_y+31);
            draw_set_color(make_color_rgb(_base+9,_base+12,_base+14));draw_point(_x+3+_v,_y+4);
        }
    }
    tlc_visual_areas();
    if(room==rm_oficina_alan || _dir) {
        var _rx=_dir?160:48,_ry=_dir?160:112,_rw=_dir?420:240,_rh=_dir?160:176;
        tlc_visual_rect(_rx,_ry,_rw,_rh,_dir?62:29,_dir?40:48,_dir?47:53);
        draw_set_color(make_color_rgb(111,103,88));draw_rectangle(_rx+4,_ry+4,_rx+_rw-5,_ry+_rh-5,true);
        draw_rectangle(_rx+7,_ry+7,_rx+_rw-8,_ry+_rh-8,true);
    }
    if(room==rm_security || room==rm_recepcion) {
        tlc_visual_rect(20,20,168,312,34,63,59);
        for(var _i=28;_i<184;_i+=8)tlc_visual_rect(_i,24,1,304,39,72,65);
        tlc_visual_rotulo(40,36,"REFUGIO / GUARDADO",make_color_rgb(163,220,179));
        tlc_visual_rect(22,148,3,44,125,191,147);
    }
    if(_park) {
        for(var _i=0;_i<5;_i++) {
            var _px=208+_i*80;
            tlc_visual_rect(_px,32,2,48,137,132,94);tlc_visual_rect(_px,280,2,44,137,132,94);
            tlc_visual_rotulo(_px+20,42,string(10+_i),make_color_rgb(127,127,107));
        }
        for(var _i=160;_i<600;_i+=48)tlc_visual_rect(_i,184,20,2,129,125,90);
        tlc_visual_rotulo(524,316,"PLAZA 17",make_color_rgb(194,184,128));
        tlc_visual_rotulo(32,32,"-1 / PARQUEADERO",make_color_rgb(181,183,164));
        tlc_visual_flecha(176,208,0);
    } else if(room==rm_escaleras) {
        for(var _i=0;_i<10;_i++) {
            tlc_visual_rect(128+_i*16,48,14,88,66+_i*2,73+_i*2,77+_i*2);
            tlc_visual_rect(352+_i*16,208,14,88,66+_i*2,73+_i*2,77+_i*2);
        }
        tlc_visual_rect(120,44,184,3,158,146,101);tlc_visual_rect(344,300,184,3,158,146,101);
        tlc_visual_rotulo(32,36,"P5 / PASILLO",c_silver);tlc_visual_rotulo(478,238,"P4",c_silver);
        tlc_visual_rotulo(464,60,"P3 / TARJETA",c_silver);tlc_visual_rotulo(28,244,"P2 / FUSIBLE",c_silver);
        tlc_visual_rotulo(468,176,"DIRECCION",c_silver);
    } else {
        var _titulo="P5 / OFICINAS",_acento=make_color_rgb(116,154,166);
        if(room==rm_security)_titulo="P5 / SEGURIDAD";
        if(room==rm_pasillo)_titulo="P5 / EVACUACION";
        if(room==rm_infraestructura)_titulo="P4 / INFRAESTRUCTURA";
        if(room==rm_datos)_titulo="P3 / CONSULTA Y ARCHIVO";
        if(room==rm_laboratorio)_titulo="P2 / DESARROLLO Y ENSAYOS";
        if(room==rm_recepcion)_titulo="P1 / ATRIO Y RECEPCION";
        if(_dir){_titulo="DIRECCION / RESERVADO";_acento=make_color_rgb(181,144,132);}
        if(tlc_f2_extra(room_get_name(room)))_titulo=tlc_f2_labels()[tlc_f2_room_index(room_get_name(room))];
        tlc_visual_rotulo(room==rm_security || room==rm_recepcion?228:40,36,_titulo,_acento);
        if(room==rm_oficina_alan)tlc_visual_rotulo(80,105,"ALAN MILLER / SISTEMAS",c_silver);
        if(room==rm_infraestructura || room==rm_datos || room==rm_laboratorio) {
            tlc_visual_rotulo(390,36,"ACCESO RESTRINGIDO",make_color_rgb(182,157,100));
            for(var _i=0;_i<8;_i++)tlc_visual_rect(296+_i*5,156,3,3,157,133,72);
        }
        if(room==rm_oficina_alan || room==rm_pasillo || room==rm_security)tlc_visual_flecha(400,264,270);
    }
    // Thin papers and scuffs are floor decals, not obstacles or pickups.
    tlc_visual_rect(268,60,7,4,109,113,103);tlc_visual_rect(279,66,5,3,121,120,106);
    tlc_visual_rect(266,61,3,1,56,71,72);
    tlc_visual_zonas();
    tlc_f2_blood();
    var _m=tlc_visual_muebles();for(var _i=0;_i<array_length(_m);_i++)tlc_visual_mueble(_m[_i]);
    draw_set_alpha(1);draw_set_color(c_white);
}
function tlc_visual_pared(_x,_y) {
    if(tlc_visual_es_mueble(_x,_y))return;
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

function tlc_visual_zonas() {
 switch(room) {
case rm_oficina_alan:
tlc_visual_rotulo(40,160,"DESPACHO ALAN",make_color_rgb(145,166,163));
tlc_visual_rotulo(352,48,"SALA DE REUNION",make_color_rgb(145,166,163));
tlc_visual_rotulo(352,212,"IMPRESION",make_color_rgb(145,166,163));
tlc_visual_rotulo(512,160,"ARCHIVO FISICO",make_color_rgb(145,166,163));
break;
case rm_security:
tlc_visual_rotulo(224,40,"CONTROL DE ACCESO",make_color_rgb(145,166,163));
tlc_visual_rotulo(432,144,"VIDEOVIGILANCIA",make_color_rgb(145,166,163));
tlc_visual_rotulo(224,208,"REVISION DE EQUIPO",make_color_rgb(145,166,163));
break;
case rm_pasillo:
tlc_visual_rotulo(48,112,"PAUSA / CAFE",make_color_rgb(145,166,163));
tlc_visual_rotulo(272,128,"SUMINISTROS",make_color_rgb(145,166,163));
tlc_visual_rotulo(464,192,"EVACUACION",make_color_rgb(145,166,163));
break;
case rm_escaleras:
tlc_visual_rotulo(32,176,"MANTENIMIENTO",make_color_rgb(145,166,163));
tlc_visual_rotulo(384,144,"DISTRIBUIDOR",make_color_rgb(145,166,163));
break;
case rm_infraestructura:
tlc_visual_rotulo(112,112,"UPS",make_color_rgb(145,166,163));
tlc_visual_rotulo(208,128,"DIAGNOSTICO",make_color_rgb(145,166,163));
tlc_visual_rotulo(368,96,"RACK A",make_color_rgb(145,166,163));
tlc_visual_rotulo(448,96,"RACK B",make_color_rgb(145,166,163));
tlc_visual_rotulo(368,240,"CUARTO TECNICO",make_color_rgb(145,166,163));
break;
case rm_datos:
tlc_visual_rotulo(80,112,"CONSULTA SQL",make_color_rgb(145,166,163));
tlc_visual_rotulo(112,208,"DIGITALIZACION",make_color_rgb(145,166,163));
tlc_visual_rotulo(384,112,"ARCHIVO A",make_color_rgb(145,166,163));
tlc_visual_rotulo(432,192,"ARCHIVO B",make_color_rgb(145,166,163));
break;
case rm_laboratorio:
tlc_visual_rotulo(96,96,"BANCO DE PRUEBAS",make_color_rgb(145,166,163));
tlc_visual_rotulo(192,176,"CONTROL",make_color_rgb(145,166,163));
tlc_visual_rotulo(368,128,"ENSAYOS",make_color_rgb(145,166,163));
tlc_visual_rotulo(496,144,"INSTRUMENTOS",make_color_rgb(145,166,163));
break;
case rm_recepcion:
tlc_visual_rotulo(272,112,"RECEPCION",make_color_rgb(145,166,163));
tlc_visual_rotulo(256,192,"SALA DE ESPERA",make_color_rgb(145,166,163));
tlc_visual_rotulo(512,192,"CONTROL VEHICULAR",make_color_rgb(145,166,163));
break;
case rm_parqueadero:
tlc_visual_rotulo(208,20,"FLOTA",make_color_rgb(145,166,163));
tlc_visual_rotulo(432,20,"CARGA",make_color_rgb(145,166,163));
tlc_visual_rotulo(304,256,"CARRIL DE SALIDA",make_color_rgb(145,166,163));
break;
case rm_direccion:
tlc_visual_rotulo(224,96,"DESPACHO",make_color_rgb(145,166,163));
tlc_visual_rotulo(128,128,"REUNION PRIVADA",make_color_rgb(145,166,163));
tlc_visual_rotulo(512,144,"DOCUMENTACION",make_color_rgb(145,166,163));
break;
}
}

function tlc_visual_areas() {
    switch(room) {
        case rm_oficina_alan:
            tlc_visual_rect(344,48,120,96,49,47,43);break;
        case rm_security:
            tlc_visual_rect(208,48,176,240,37,48,46);
            tlc_visual_rect(416,128,176,64,32,47,54);break;
        case rm_pasillo:
            tlc_visual_rect(32,104,160,80,51,45,39);
            tlc_visual_rect(240,208,144,112,33,39,43);break;
        case rm_infraestructura:
            tlc_visual_rect(352,80,240,160,24,37,46);
            for(var _i=360;_i<580;_i+=16)tlc_visual_rect(_i,236,8,2,130,111,59);
            tlc_visual_rect(176,112,32,144,50,65,65);break;
        case rm_datos:
            tlc_visual_rect(32,64,256,112,58,51,41);
            tlc_visual_rect(352,96,256,144,42,38,35);break;
        case rm_laboratorio:
            tlc_visual_rect(80,80,112,112,49,67,65);
            tlc_visual_rect(352,128,128,112,44,65,67);
            draw_set_color(make_color_rgb(102,128,119));draw_rectangle(356,132,476,236,true);break;
        case rm_recepcion:
            tlc_visual_rect(208,64,240,224,62,61,52);
            draw_set_color(make_color_rgb(118,112,87));draw_rectangle(216,72,440,280,true);
            draw_circle(328,184,22,true);
            tlc_visual_rotulo(312,180,"ASI",make_color_rgb(165,157,116));break;
        case rm_parqueadero:
            tlc_visual_rect(176,160,432,40,31,34,36);break;
        case rm_direccion:
            tlc_visual_rect(112,96,256,128,58,44,42);break;
    }
}

/// v1.1 (pantalla como la v2): si la sala es más pequeña que la vista en los dos ejes (las salas seguras, de
/// 320 x 176), la cámara no sigue a Alan y la sala queda centrada. Devuelve true si la centró.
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
