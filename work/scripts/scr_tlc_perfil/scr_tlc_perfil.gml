function tlc_perfil_valido(_p) {
    if(!is_struct(_p) || !variable_struct_exists(_p,"version") || !is_real(_p.version) || _p.version!=1
        || !variable_struct_exists(_p,"armadura") || !is_bool(_p.armadura))return false;
    if(variable_struct_exists(_p,"audio") && !tlc_audio_valido(_p.audio))return false;
    if(variable_struct_exists(_p,"rpd") && !is_bool(_p.rpd))return false;
    if(variable_struct_exists(_p,"leo") && !is_bool(_p.leo))return false;
    if(variable_struct_exists(_p,"alan_v2") && !is_bool(_p.alan_v2))return false;
    if(variable_struct_exists(_p,"pantalla_completa") && !is_bool(_p.pantalla_completa))return false;
    if(variable_struct_exists(_p,"mejor_rango") && !(is_string(_p.mejor_rango) && string_length(_p.mejor_rango)<=1))return false;
    if(variable_struct_exists(_p,"mejor_puntos") && !is_real(_p.mejor_puntos))return false;
    var _a=variable_struct_exists(_p,"ak"),_e=variable_struct_exists(_p,"elegante"),_t=variable_struct_exists(_p,"traje");
    if(_a!=_e || _a!=_t)return false;
    if(!_a)return true;
    return is_bool(_p.ak) && is_bool(_p.elegante) && (_p.traje=="original" || (_p.traje=="elegante" && _p.elegante) || (_p.traje=="rpd" && variable_struct_exists(_p,"rpd") && _p.rpd));
}
function tlc_perfil_leer(_file) {
    if(!file_exists(_file))return undefined;
    var _h=-1;
    try {
        _h=file_text_open_read(_file);if(_h<0)return undefined;
        var _texto="";
        while(!file_text_eof(_h)) {
            _texto+=file_text_read_string(_h);file_text_readln(_h);
            if(string_length(_texto)>4096){file_text_close(_h);return undefined;}
        }
        file_text_close(_h);_h=-1;
        var _p=json_parse(_texto);return tlc_perfil_valido(_p)?_p:undefined;
    }catch(_error){if(_h>=0)file_text_close(_h);return undefined;}
}
function tlc_perfil_init() {
    if(variable_global_exists("perfil"))return;
    var _p=tlc_perfil_leer("tlc_perfil_v1.json");
    if(is_undefined(_p))_p=tlc_perfil_leer("tlc_perfil_v1.json.bak");
    global.perfil=is_undefined(_p)?{version:1,armadura:false}:_p;
    if(!variable_struct_exists(global.perfil,"ak")){global.perfil.ak=false;global.perfil.elegante=false;global.perfil.traje="original";}
    if(!variable_struct_exists(global.perfil,"audio"))global.perfil.audio={general:0.7,efectos:0.8,ambiente:0.4,silencio:false};
    if(!variable_struct_exists(global.perfil,"rpd"))global.perfil.rpd=false;
    if(!variable_struct_exists(global.perfil,"leo"))global.perfil.leo=false;
    if(!variable_struct_exists(global.perfil,"alan_v2"))global.perfil.alan_v2=true;
    if(!variable_struct_exists(global.perfil,"pantalla_completa"))global.perfil.pantalla_completa=false;
    if(!variable_struct_exists(global.perfil,"mejor_rango")){global.perfil.mejor_rango="";global.perfil.mejor_puntos=-1;}   // v1.1
    global.perfil_pendiente=false;
    if(global.perfil.pantalla_completa)window_set_fullscreen(true);   // v1.1: se recuerda entre partidas
}
/// v1.1: pantalla completa (F11 en cualquier momento, o en Opciones). Se guarda en el perfil.
function tlc_pantalla_alternar() {
    tlc_perfil_init();
    global.perfil.pantalla_completa=!global.perfil.pantalla_completa;
    window_set_fullscreen(global.perfil.pantalla_completa);
    global.perfil_pendiente=true;
    if(!tlc_perfil_guardar())tlc_aviso("Pantalla cambiada. No se pudo guardar la preferencia.");
}
function tlc_perfil_guardar() {
    var _file="tlc_perfil_v1.json",_tmp=_file+".tmp",_bak=_file+".bak",_h=-1;
    try {
        _h=file_text_open_write(_tmp);if(_h<0)throw "perfil";
        file_text_write_string(_h,json_stringify(global.perfil));file_text_close(_h);_h=-1;
        if(is_undefined(tlc_perfil_leer(_tmp)))throw "perfil invalido";
        if(file_exists(_file)) {
            if(is_undefined(tlc_perfil_leer(_file))) {
                // No reemplazar una copia valida con un principal corrupto.
                file_delete(_file);
            } else {
                if(file_exists(_bak))file_delete(_bak);
                if(!file_rename(_file,_bak))throw "copia perfil";
            }
        }
        if(!file_rename(_tmp,_file)) {
            if(file_exists(_bak))file_rename(_bak,_file);
            throw "instalar perfil";
        }
        if(!file_exists(_bak)) {
            _h=file_text_open_write(_bak);if(_h<0)throw "copia inicial";
            file_text_write_string(_h,json_stringify(global.perfil));file_text_close(_h);_h=-1;
            if(is_undefined(tlc_perfil_leer(_bak)))throw "copia inicial invalida";
        }
        global.perfil_pendiente=false;return true;
    }catch(_error){if(_h>=0)file_text_close(_h);global.perfil_pendiente=true;return false;}
}
function tlc_momo_id(_n) {return "momo_"+(_n<10?"0":"")+string(_n);}
function tlc_momo_total() {
    var _total=0;
    for(var _n=1;_n<=20;_n++) {
        var _key=tlc_momo_id(_n);
        if(variable_struct_exists(global.recogidos,_key) && variable_struct_get(global.recogidos,_key)==true)_total++;
    }
    return _total;
}
function tlc_momo_revisar() {
    tlc_perfil_init();
    var _nueva_armadura=false;var _nuevo_director=false;
    if(tlc_momo_total()==20 && !global.perfil.armadura) {
        global.perfil.armadura=true;global.perfil_pendiente=true;_nueva_armadura=true;
    }
    if(variable_struct_exists(global.enemigos,"director_boss")) {
        var _d=variable_struct_get(global.enemigos,"director_boss");
        if(_d.vida<=0 && (!global.perfil.ak || !global.perfil.elegante)) {
            global.perfil.ak=true;global.perfil.elegante=true;global.perfil_pendiente=true;_nuevo_director=true;
        }
    }
    tlc_perfil_aplicar();
    if(global.perfil_pendiente) {
        if(!tlc_perfil_guardar()) {
            tlc_aviso("Recompensa activa. No se pudo guardar el perfil; reintenta en un refugio.");return;
        }
        tlc_aviso(_nuevo_director?"AK y traje elegante desbloqueados. Recoge municion; el traje se elige en Otros.":(_nueva_armadura?"20 MOMO: armadura permanente desbloqueada. Dano recibido reducido un 30%.":"Perfil guardado: recompensas y traje conservados."));
    }
}
function tlc_perfil_aplicar() {
    tlc_perfil_init();
    if(global.perfil.ak)global.super.ak=true;
}
function tlc_traje_cambiar() {
 tlc_perfil_init();var _t=["original"];if(global.perfil.elegante)array_push(_t,"elegante");if(global.perfil.rpd)array_push(_t,"rpd");
 if(array_length(_t)==1)return false;var _idx=0;for(var _i=0;_i<array_length(_t);_i++)if(_t[_i]==global.perfil.traje)_idx=_i;
 global.perfil.traje=_t[(_idx+1) mod array_length(_t)];global.perfil_pendiente=true;return tlc_perfil_guardar();
}
function tlc_extras_desbloqueados() {
    tlc_perfil_init();
    return (global.perfil.rpd?1:0)+(global.perfil.armadura?1:0)+(global.perfil.ak?1:0)+(global.perfil.leo?1:0);
}
function tlc_armadura_activa() {
    return variable_global_exists("perfil") && global.perfil.armadura;
}

function tlc_traje_dibujar(_a) {
    if(global.perfil.traje!="elegante")return;
    // Chaqueta provisional sobre el torso: conserva cabeza y animacion originales.
    var _yy=_a.y-13;
    if(_a.image_speed>0 && floor(_a.image_index)==1)_yy++;
    draw_set_alpha(_a.image_alpha);draw_set_color(make_color_rgb(23,28,37));
    draw_rectangle(_a.x-4,_yy,_a.x+4,_yy+7,false);
    if(_a.sprite_index!=spr_alan_idle_up && _a.sprite_index!=spr_alan_walk_up) {
        var _dx=0;
        if(_a.sprite_index==spr_alan_idle_left || _a.sprite_index==spr_alan_walk_left)_dx=-3;
        if(_a.sprite_index==spr_alan_idle_right || _a.sprite_index==spr_alan_walk_right)_dx=3;
        draw_set_color(c_white);draw_line(_a.x+_dx,_yy,_a.x+_dx,_yy+4);
        draw_set_color(make_color_rgb(135,35,46));draw_point(_a.x+_dx,_yy+5);
    }
    draw_set_alpha(1);draw_set_color(c_white);
}
